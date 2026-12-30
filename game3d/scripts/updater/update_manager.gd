class_name UpdateManager
extends Node
## Network + boot side of the signed updater (spec §5-§6).
## Never auto-downloads: emits update_available(version, size) and waits
## for download_pending() (player consent showing size). Downloads land
## in staging/, are verified (signature+hash) there, only then moved to
## pack-<vc>.pck and marked pending for next boot. Partial staging files
## are never loadable.

signal update_available(version_code: int, size_bytes: int, version: String)
signal update_downloaded(version_code: int)
signal update_failed(reason: String)
signal update_progress(downloaded: int, total: int)

const MANIFEST_URL := "https://github.com/iNeonyne/Eclipsia/releases/download/updater-preview/manifest-preview.json"

var state: Dictionary = UpdateClient.default_state()
var _http: HTTPRequest
var _envelope: Dictionary = {}
var _downloading := false


## Boot: decide + verify-every-boot + load. Returns loaded version_code
## (0 = bundled content). Call before main scene resources load.
func boot_load(trusted_keys: Dictionary = UpdateClient.TRUSTED_KEYS) -> int:
	state = UpdateClient.load_state()
	var decision := UpdateClient.begin_boot(state)
	state = decision["state"]
	UpdateClient.save_state(state)  # persist boot_attempts BEFORE loading
	var vc := int(decision["version_code"])
	if vc <= 0:
		return 0
	var env := _read_envelope(UpdateClient.envelope_path(vc))
	# installed_version_code = vc-1: re-verify authenticity/hash every boot
	# without tripping the downgrade check against itself.
	var result := UpdateClient.verify(env, UpdateClient.pack_path(vc),
		trusted_keys, UpdateClient.BASE_VERSION_CODE,
		UpdateClient.CHANNEL, vc - 1)
	if not result["ok"]:
		push_warning("Updater: pack %d rejected at boot: %s" % [vc, result["reason"]])
		_rollback(vc)
		return boot_load(trusted_keys) if int(state["active"]) > 0 else 0
	if not ProjectSettings.load_resource_pack(UpdateClient.pack_path(vc), false):
		push_warning("Updater: load_resource_pack failed for %d" % vc)
		_rollback(vc)
		return 0
	print("Updater: loaded pack version_code=%d" % vc)
	return vc


func _rollback(bad_vc: int) -> void:
	var bl: Array = state.get("blacklist", [])
	if bad_vc not in bl:
		bl.append(bad_vc)
	state["blacklist"] = bl
	if int(state.get("pending", 0)) == bad_vc:
		state["pending"] = 0
	if int(state.get("active", 0)) == bad_vc:
		state["active"] = int(state.get("previous", 0))
		state["previous"] = 0
	state["boot_attempts"] = 0
	UpdateClient.save_state(state)


func mark_boot_ok() -> void:
	state = UpdateClient.mark_boot_ok(state)
	UpdateClient.save_state(state)
	_prune()


func _prune() -> void:
	# Keep exactly active + previous (+ staging during a download).
	var keep := [int(state.get("active", 0)), int(state.get("previous", 0)),
		int(state.get("pending", 0))]
	var dir := DirAccess.open(UpdateClient.UPDATES_DIR)
	if dir == null:
		return
	for name in dir.get_files():
		if name.begins_with("pack-"):
			var vc := int(name.trim_prefix("pack-").split(".")[0])
			if vc not in keep:
				dir.remove(name)


func _read_envelope(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {}
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
	return parsed if parsed is Dictionary else {}


# --- Check / download -------------------------------------------------------

func check_for_update(manifest_url: String = MANIFEST_URL) -> void:
	if _downloading or is_instance_valid(_http):
		return
	_http = HTTPRequest.new()
	_http.timeout = 30.0
	add_child(_http)
	_http.request_completed.connect(_on_manifest_completed)
	if _http.request(manifest_url) != OK:
		_fail("manifest request could not start")


func _on_manifest_completed(result: int, code: int,
		_headers: PackedStringArray, body: PackedByteArray) -> void:
	_http.queue_free()
	_http = null
	if result != HTTPRequest.RESULT_SUCCESS or code != 200:
		_fail("manifest download failed (result %d, HTTP %d)" % [result, code])
		return
	var parsed: Variant = JSON.parse_string(body.get_string_from_utf8())
	if not (parsed is Dictionary):
		_fail("manifest is not JSON")
		return
	_envelope = parsed
	var manifest: Dictionary = _envelope.get("manifest", {})
	# Signature checked at download-verify time too; here only decide
	# whether to offer (never offer blacklisted / not-newer).
	if not UpdateClient.is_offerable(manifest, state):
		print("Updater: up to date / not offerable")
		return
	update_available.emit(int(manifest.get("version_code", 0)),
		int(manifest.get("pck", {}).get("size_bytes", 0)),
		String(manifest.get("version", "")))


## Player consented (size was shown). Download to staging, verify, install.
func download_pending(trusted_keys: Dictionary = UpdateClient.TRUSTED_KEYS) -> void:
	if _envelope.is_empty() or _downloading:
		return
	var manifest: Dictionary = _envelope["manifest"]
	var vc := int(manifest["version_code"])
	var staging := UpdateClient.UPDATES_DIR.path_join("staging")
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(staging))
	var part := staging.path_join("pack-%d.pck.part" % vc)
	_downloading = true
	_http = HTTPRequest.new()
	_http.timeout = 600.0
	_http.download_file = part
	add_child(_http)
	_http.request_completed.connect(
		_on_pack_completed.bind(part, vc, trusted_keys))
	if _http.request(String(manifest["pck"]["url"])) != OK:
		_downloading = false
		_fail("pack request could not start")


func _process(_delta: float) -> void:
	if _downloading and is_instance_valid(_http):
		update_progress.emit(_http.get_downloaded_bytes(), _http.get_body_size())


func _on_pack_completed(result: int, code: int, _headers: PackedStringArray,
		_body: PackedByteArray, part: String, vc: int,
		trusted_keys: Dictionary) -> void:
	_http.queue_free()
	_http = null
	_downloading = false
	if result != HTTPRequest.RESULT_SUCCESS or code != 200:
		DirAccess.remove_absolute(ProjectSettings.globalize_path(part))
		_fail("pack download failed (result %d, HTTP %d); staging discarded" % [result, code])
		return
	var check := UpdateClient.verify(_envelope, part, trusted_keys,
		UpdateClient.BASE_VERSION_CODE, UpdateClient.CHANNEL,
		int(state.get("active", 0)))
	if not check["ok"]:
		DirAccess.remove_absolute(ProjectSettings.globalize_path(part))
		_fail("pack rejected: " + String(check["reason"]))
		return
	var rename_err := DirAccess.rename_absolute(
		ProjectSettings.globalize_path(part),
		ProjectSettings.globalize_path(UpdateClient.pack_path(vc)))
	if rename_err != OK:
		_fail("could not install pack (rename error %d)" % rename_err)
		return
	var f := FileAccess.open(UpdateClient.envelope_path(vc), FileAccess.WRITE)
	f.store_string(JSON.stringify(_envelope, "\t"))
	f.close()
	state["pending"] = vc
	state["boot_attempts"] = 0
	UpdateClient.save_state(state)
	_prune()
	update_downloaded.emit(vc)


func _fail(reason: String) -> void:
	push_warning("Updater: " + reason)
	update_failed.emit(reason)
