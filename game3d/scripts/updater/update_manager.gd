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
signal update_progress_detail(info: Dictionary)
signal update_required(version_code: int, size_bytes: int, version: String, reason: String)
signal update_metered_warning(version_code: int, size_bytes: int, reason: String)
signal repair_report(report: Dictionary)

var state: Dictionary = UpdateClient.default_state()
var channel: String = UpdateClient.CHANNEL
var _http: HTTPRequest
var _envelope: Dictionary = {}
var _downloading := false
var _resume_offset := 0
var _total_size := 0
var _dl_started_msec := 0
var _last_progress_msec := 0
var _trusted_keys: Dictionary = UpdateClient.TRUSTED_KEYS
# Platform layer sets this ("wifi"|"metered"|"unknown"); Godot has no
# reliable metered API, unknown only warns on huge downloads.
var connection_type: String = "unknown"
var telemetry_url: String = UpdateClient.TELEMETRY_URL


func _init() -> void:
	state = UpdateClient.ensure_install_id(UpdateClient.load_state())
	channel = String(state.get("channel", UpdateClient.CHANNEL))
	UpdateClient.save_state(state)


func _telemetry(kind: String, manifest: Dictionary, result: String = "",
		bytes: int = 0, error_code: String = "") -> void:
	UpdateClient.append_telemetry(UpdateClient.telemetry_event(
		kind, manifest, state, result, bytes, error_code))


## Send queued telemetry if an endpoint is configured; queue is kept
## offline / on failure. Empty URL = local queue only (never sent).
func flush_telemetry() -> void:
	if telemetry_url.is_empty():
		return
	var queue := UpdateClient.load_telemetry_queue()
	if queue.is_empty() or is_instance_valid(_http):
		return
	_http = HTTPRequest.new()
	_http.timeout = 15.0
	add_child(_http)
	_http.request_completed.connect(_on_telemetry_completed)
	var err := _http.request(telemetry_url,
		PackedStringArray(["Content-Type: application/json"]),
		HTTPClient.METHOD_POST, JSON.stringify({"events": queue}))
	if err != OK:
		_http.queue_free()
		_http = null


func _on_telemetry_completed(result: int, code: int,
		_headers: PackedStringArray, _body: PackedByteArray) -> void:
	_http.queue_free()
	_http = null
	if result == HTTPRequest.RESULT_SUCCESS and code >= 200 and code < 300:
		UpdateClient.clear_telemetry_queue()


## Beta/internal builds may switch channel; version codes stay monotonic,
## so switching beta->stable simply waits for a newer stable build.
func set_channel(new_channel: String) -> bool:
	if not UpdateClient.ALLOW_CHANNEL_SWITCH \
			or not UpdateClient.valid_channel(new_channel):
		return false
	channel = new_channel
	state["channel"] = new_channel
	UpdateClient.save_state(state)
	_envelope = {}
	return true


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
	var pack_key := String(UpdateClient.load_inventory(vc).get("pack_key", "pck"))
	var result := UpdateClient.verify(env, UpdateClient.pack_path(vc),
		trusted_keys, UpdateClient.BASE_VERSION_CODE,
		channel, vc - 1, pack_key)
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
	_telemetry("rollback", {"version_code": bad_vc, "channel": channel},
		"rolled_back", 0, "pack %d blacklisted" % bad_vc)


func mark_boot_ok() -> void:
	var was_pending := int(state.get("pending", 0))
	state = UpdateClient.mark_boot_ok(state)
	UpdateClient.save_state(state)
	if was_pending > 0:
		_telemetry("boot_ok",
			_read_envelope(UpdateClient.envelope_path(was_pending))
				.get("manifest", {"version_code": was_pending}), "ok")
		flush_telemetry()
	_prune()


## Repair/verify: active pack re-verified (signature+hash); inventory
## files hashed where readable. Corrupt pack -> rollback. Content-file
## mismatches are reported (re-download set), never silently deleted.
## Note: exported builds remap some res:// paths (.gdc/.import), so
## content mismatches there are advisory; pack hash is the hard gate.
func verify_install(
		trusted_keys: Dictionary = UpdateClient.TRUSTED_KEYS) -> Dictionary:
	var vc := int(state.get("active", 0))
	var report := {"ok": true, "version_code": vc, "pack_ok": true,
		"missing": [], "mismatched": [], "redownload_bytes": 0,
		"checked": 0, "reason": ""}
	if vc > 0:
		var env := _read_envelope(UpdateClient.envelope_path(vc))
		var pack_key := String(UpdateClient.load_inventory(vc)
			.get("pack_key", "pck"))
		var check := UpdateClient.verify(env, UpdateClient.pack_path(vc),
			trusted_keys, UpdateClient.BASE_VERSION_CODE, channel,
			vc - 1, pack_key)
		report["pack_ok"] = bool(check["ok"])
		if not check["ok"]:
			report["ok"] = false
			report["reason"] = "pack corrupt: " + String(check["reason"])
			_telemetry("repair", {"version_code": vc, "channel": channel},
				"pack_corrupt", 0, String(check["reason"]))
			_rollback(vc)
			repair_report.emit(report)
			return report
	var inventory := UpdateClient.load_inventory(vc)
	var actual := {}
	for e in inventory.get("files", []):
		var path := String(e.get("path", ""))
		var res_path := "res://" + path
		if FileAccess.file_exists(res_path):
			actual[path] = FileAccess.get_sha256(res_path)
	var plan := UpdateClient.repair_plan(inventory.get("files", []), actual)
	report.merge(plan, true)
	report["ok"] = bool(plan["ok"]) and bool(report["pack_ok"])
	_telemetry("repair", {"version_code": vc, "channel": channel},
		"ok" if report["ok"] else "mismatch",
		int(plan["redownload_bytes"]),
		"" if report["ok"] else "missing %d mismatched %d"
			% [plan["missing"].size(), plan["mismatched"].size()])
	repair_report.emit(report)
	return report


func _prune() -> void:
	# Keep exactly active + previous (+ staging during a download).
	var keep := [int(state.get("active", 0)), int(state.get("previous", 0)),
		int(state.get("pending", 0))]
	var dir := DirAccess.open(UpdateClient.UPDATES_DIR)
	if dir == null:
		return
	for name in dir.get_files():
		if name.begins_with("pack-") or name.begins_with("inventory-"):
			var vc := int(name.trim_prefix("pack-").trim_prefix("inventory-").split(".")[0])
			if vc not in keep:
				dir.remove(name)


func _read_envelope(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {}
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
	return parsed if parsed is Dictionary else {}


# --- Check / download -------------------------------------------------------

func check_for_update(manifest_url: String = "",
		trusted_keys: Dictionary = UpdateClient.TRUSTED_KEYS) -> void:
	if _downloading or is_instance_valid(_http):
		return
	if manifest_url.is_empty():
		manifest_url = UpdateClient.manifest_url(channel)
	_trusted_keys = trusted_keys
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
	# Signature FIRST: nothing in the manifest (incl. mandatory) is
	# trusted until it verifies against a pinned key.
	var sig_check := UpdateClient.verify_signature(_envelope, _trusted_keys)
	if not sig_check["ok"]:
		_fail("manifest rejected: " + String(sig_check["reason"]))
		return
	var manifest: Dictionary = sig_check["manifest"]
	if String(manifest.get("channel", "")) != channel:
		_fail("channel mismatch: %s != %s" % [manifest.get("channel"), channel])
		return
	var decision := UpdateClient.offer_decision(manifest, state)
	if not decision["offerable"]:
		print("Updater: not offered: " + String(decision["reason"]))
		_telemetry("check", manifest, "not_offered", 0,
			String(decision["reason"]))
		return
	var pack_key := UpdateClient.choose_pack(manifest, int(state.get("active", 0)))
	if pack_key.is_empty():
		_fail("delta update needs full pack (skipped version); none offered")
		return
	var vc := int(manifest.get("version_code", 0))
	var size_bytes := int(manifest.get(pack_key, {}).get("size_bytes", 0))
	var req := UpdateClient.update_requirement(manifest, state)
	if req["forced"]:
		# Forced: block play, download without consent prompt (size shown).
		update_required.emit(vc, size_bytes,
			String(manifest.get("version", "")), String(req["reason"]))
		download_pending(_trusted_keys)
		return
	update_available.emit(vc, size_bytes, String(manifest.get("version", "")))


## Player consented (size was shown), or forced update. Resumes an
## interrupted download: bytes land in a segment file via HTTP Range,
## then append to the .part; final size+SHA-256 verification gates
## install, so a bad resume can never load. Failure keeps the .part.
func download_pending(trusted_keys: Dictionary = UpdateClient.TRUSTED_KEYS,
		metered_consent: bool = false) -> void:
	if _envelope.is_empty() or _downloading:
		return
	var manifest: Dictionary = _envelope["manifest"]
	var vc := int(manifest["version_code"])
	var pack_key := UpdateClient.choose_pack(manifest, int(state.get("active", 0)))
	if pack_key.is_empty():
		_fail("delta update needs full pack (skipped version); none offered")
		return
	var pack: Dictionary = manifest[pack_key]
	_total_size = int(pack.get("size_bytes", 0))
	var staging := UpdateClient.UPDATES_DIR.path_join("staging")
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(staging))
	var part := staging.path_join("pack-%d.pck.part" % vc)
	var part_size := 0
	if FileAccess.file_exists(part):
		var pf := FileAccess.open(part, FileAccess.READ)
		part_size = pf.get_length()
		pf.close()
	# A .part only resumes against the exact signed pack it came from.
	if part_size > 0 and not UpdateClient.part_matches(
			UpdateClient.load_download_state(), vc,
			String(pack.get("sha256", "")), _total_size, channel):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(part))
		part_size = 0
	var plan := UpdateClient.resume_plan(part_size, _total_size)
	if plan["action"] == "restart":
		DirAccess.remove_absolute(ProjectSettings.globalize_path(part))
		part_size = 0
		plan = UpdateClient.resume_plan(0, _total_size)
	_resume_offset = int(plan["offset"])
	# Metered/storage gate: storage always blocks; metered warns and
	# waits for consent unless this is a forced update.
	var free_bytes := -1
	var user_dir := DirAccess.open("user://")
	if user_dir != null:
		free_bytes = user_dir.get_space_left()
	var forced := bool(UpdateClient.update_requirement(manifest, state)["forced"])
	var gate := UpdateClient.download_gate(_total_size, connection_type,
		metered_consent or forced, free_bytes, part_size)
	if gate["action"] == "blocked_storage":
		_telemetry("download", manifest, "blocked_storage", _total_size,
			String(gate["reason"]))
		_fail(String(gate["reason"]))
		return
	if gate["action"] == "warn_metered":
		_telemetry("download", manifest, "metered_warning", _total_size,
			String(gate["reason"]))
		update_metered_warning.emit(vc, _total_size, String(gate["reason"]))
		return
	UpdateClient.save_download_state({"version_code": vc,
		"sha256": String(pack.get("sha256", "")), "size_bytes": _total_size,
		"channel": channel, "pack_key": pack_key,
		"url": String(pack.get("url", ""))})
	if plan["action"] == "complete":
		_finish_download(part, vc, trusted_keys, pack_key)
		return
	var segment := part + ".seg"
	if FileAccess.file_exists(segment):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(segment))
	_downloading = true
	_dl_started_msec = Time.get_ticks_msec()
	_http = HTTPRequest.new()
	_http.timeout = 600.0
	_http.download_file = segment
	add_child(_http)
	_http.request_completed.connect(
		_on_pack_completed.bind(part, segment, vc, trusted_keys, pack_key))
	var headers := PackedStringArray()
	if plan["action"] == "resume":
		headers.append(String(plan["range_header"]))
		print("Updater: resuming pack %d at %d/%d bytes" % [vc, _resume_offset, _total_size])
	if _http.request(String(pack["url"]), headers) != OK:
		_downloading = false
		_fail("pack request could not start (partial kept for resume)")


func _process(_delta: float) -> void:
	if _downloading and is_instance_valid(_http):
		var now := Time.get_ticks_msec()
		if now - _last_progress_msec < 200:
			return
		_last_progress_msec = now
		var session := _http.get_downloaded_bytes()
		var downloaded := _resume_offset + session
		update_progress.emit(downloaded, _total_size)
		update_progress_detail.emit(UpdateClient.progress_info(
			downloaded, _total_size, session,
			(now - _dl_started_msec) / 1000.0))


func _append_segment(part: String, segment: String, replace: bool) -> void:
	if not FileAccess.file_exists(segment):
		return
	var seg := FileAccess.get_file_as_bytes(segment)
	if seg.is_empty():
		return
	var mode := FileAccess.WRITE if replace else FileAccess.READ_WRITE
	var f := FileAccess.open(part, mode)
	if f == null:
		return
	if not replace:
		f.seek_end()
	f.store_buffer(seg)
	f.close()


func _on_pack_completed(result: int, code: int, _headers: PackedStringArray,
		_body: PackedByteArray, part: String, segment: String, vc: int,
		trusted_keys: Dictionary, pack_key: String = "pck") -> void:
	_http.queue_free()
	_http = null
	_downloading = false
	if code == 206:
		_append_segment(part, segment, false)  # range honoured: append
	elif code == 200:
		_append_segment(part, segment, true)  # range ignored: full body
	if FileAccess.file_exists(segment):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(segment))
	if result != HTTPRequest.RESULT_SUCCESS or code not in [200, 206]:
		# Keep .part + download state: next attempt resumes from here.
		_fail("pack download interrupted (result %d, HTTP %d); partial kept, will resume" % [result, code])
		return
	var have := 0
	if FileAccess.file_exists(part):
		var pf := FileAccess.open(part, FileAccess.READ)
		have = pf.get_length()
		pf.close()
	if have < _total_size:
		_fail("pack download short (%d/%d); partial kept, will resume" % [have, _total_size])
		return
	_finish_download(part, vc, trusted_keys, pack_key)


func _finish_download(part: String, vc: int,
		trusted_keys: Dictionary, pack_key: String) -> void:
	var manifest: Dictionary = _envelope.get("manifest", {})
	var check := UpdateClient.verify(_envelope, part, trusted_keys,
		UpdateClient.BASE_VERSION_CODE, channel,
		int(state.get("active", 0)), pack_key)
	if not check["ok"]:
		# Complete but unverifiable: bytes are wrong, resume cannot fix.
		DirAccess.remove_absolute(ProjectSettings.globalize_path(part))
		UpdateClient.clear_download_state()
		_fail("pack rejected: " + String(check["reason"]))
		return
	var rename_err := DirAccess.rename_absolute(
		ProjectSettings.globalize_path(part),
		ProjectSettings.globalize_path(UpdateClient.pack_path(vc)))
	if rename_err != OK:
		_fail("could not install pack (rename error %d)" % rename_err)
		return
	UpdateClient.clear_download_state()
	var f := FileAccess.open(UpdateClient.envelope_path(vc), FileAccess.WRITE)
	f.store_string(JSON.stringify(_envelope, "\t"))
	f.close()
	if int(manifest.get("schema", 1)) == 2:
		UpdateClient.save_inventory(vc, manifest, pack_key)
	state["pending"] = vc
	state["boot_attempts"] = 0
	UpdateClient.save_state(state)
	_prune()
	_telemetry("download", manifest, "ok", _total_size)
	update_progress.emit(_total_size, _total_size)
	update_downloaded.emit(vc)


func _fail(reason: String) -> void:
	push_warning("Updater: " + reason)
	update_failed.emit(reason)
