class_name ArenaUpdater
extends Node
## Eclipsia arena patch updater (2026-12-29, Blazium).
##
## Model: a base APK is installed once. Content/code fixes ship as a
## downloadable PCK patch pack hosted as a GitHub Release asset. This
## autoload, before the main scene loads:
##   1. mounts any already-downloaded patch pack from user://updates/
##      (ProjectSettings.load_resource_pack, replace_files=true), so
##      patched res:// files override the base APK's copies;
##   2. after boot (never in the editor / tests), checks a small JSON
##      manifest on GitHub, and if a newer patch exists for this base
##      version, downloads ONLY that pack, verifies its SHA-256 and
##      size against the manifest, then asks the player to restart.
##
## Honest limits:
## - A patch cannot change the engine, native libraries, Android
##   manifest/permissions, or this updater's own boot behaviour before
##   the pack mounts; those still need a new APK.
## - Restart uses OS.set_restart_on_exit; if the platform refuses,
##   the player reopens the game manually and the patch applies then.
## - The manifest URL is a fixed GitHub Release tag ("updates") so
##   publishing a patch = replacing manifest + pack assets there.

signal update_available(patch_version: int, size_bytes: int)
signal update_downloaded(patch_version: int)
signal update_failed(reason: String)
signal update_progress(downloaded: int, total: int)

const BASE_VERSION := "0.1.0-arena-preview.2"
const MANIFEST_URL := "https://github.com/iNeonyne/Eclipsia/releases/download/arena-updates/update_manifest.json"
const UPDATES_DIR := "user://updates"
const STATE_PATH := "user://updates/state.json"

var current_patch_version: int = 0
var _http: HTTPRequest
var _pending: Dictionary = {}
var _downloading: bool = false


func _enter_tree() -> void:
	# Mount before the main scene's resources load.
	_mount_installed_patch()


func _ready() -> void:
	if OS.has_feature("editor"):
		return  # never self-update inside the editor / test runs
	# Defer so first frame / front-end is up before any network UI.
	check_for_update.call_deferred()


# --- Boot mounting -----------------------------------------------------

func _mount_installed_patch() -> void:
	# Never mount into editor/test runs (dev contamination); the
	# mount proof sets ECLIPSIA_UPDATER_MOUNT_IN_EDITOR=1 explicitly.
	if OS.has_feature("editor") and OS.get_environment("ECLIPSIA_UPDATER_MOUNT_IN_EDITOR") != "1":
		return
	var state := read_state()
	if state.is_empty():
		return
	# A patch built for another base APK must never mount over this
	# one (e.g. after installing a newer APK over an old install).
	if String(state.get("base_version", "")) != BASE_VERSION:
		push_warning("Updater: installed patch is for a different base version, ignoring")
		return
	var version := int(state.get("patch_version", 0))
	var file_name := String(state.get("file", ""))
	if version <= 0 or file_name.is_empty():
		return
	if not file_name.ends_with(".pck") or file_name.contains("/") \
			or file_name.contains("\\") or file_name.contains(".."):
		push_warning("Updater: installed patch file name invalid, ignoring")
		return
	var path := UPDATES_DIR.path_join(file_name)
	# Re-verify hash+size every boot: download-time verification does
	# not cover later corruption/tampering of the installed pack.
	if not verify_file(path, String(state.get("sha256", "")), int(state.get("size", 0))):
		push_warning("Updater: installed patch failed hash/size verification, ignoring " + path)
		return
	if ProjectSettings.load_resource_pack(path, true):
		current_patch_version = version
		print("Updater: mounted patch v%d (%s)" % [version, file_name])
	else:
		push_warning("Updater: failed to mount patch pack " + path)


static func read_state() -> Dictionary:
	if not FileAccess.file_exists(STATE_PATH):
		return {}
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(STATE_PATH)) != OK:
		return {}
	return json.data if json.data is Dictionary else {}


static func write_state(state: Dictionary) -> bool:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(UPDATES_DIR))
	var f := FileAccess.open(STATE_PATH, FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify(state, "\t"))
	f.close()
	return true


# --- Manifest logic (pure, unit-tested) --------------------------------

## Returns {} when the manifest is unusable, else a normalised dict:
## {patch_version:int, file:String, url:String, sha256:String, size:int}
static func parse_manifest(text: String, base_version: String) -> Dictionary:
	var json := JSON.new()
	if json.parse(text) != OK or not (json.data is Dictionary):
		return {}
	var m: Dictionary = json.data
	if int(m.get("schema", 0)) != 1:
		return {}
	if String(m.get("base_version", "")) != base_version:
		return {}  # patch built for a different base APK
	var pck: Variant = m.get("pck", {})
	if not (pck is Dictionary):
		return {}
	var version := int(m.get("patch_version", 0))
	var file_name := String(pck.get("file", ""))
	var url := String(pck.get("url", ""))
	var sha := String(pck.get("sha256", "")).to_lower()
	var size := int(pck.get("size", 0))
	if version <= 0 or size <= 0 or sha.length() != 64:
		return {}
	if not file_name.ends_with(".pck") or file_name.contains("/") or file_name.contains(".."):
		return {}
	if not url.begins_with("https://github.com/iNeonyne/Eclipsia/releases/download/arena-updates/"):
		return {}
	return {
		"patch_version": version,
		"file": file_name,
		"url": url,
		"sha256": sha,
		"size": size,
		"notes": String(m.get("notes", "")),
	}


static func should_update(manifest: Dictionary, installed_patch: int) -> bool:
	return not manifest.is_empty() and int(manifest.get("patch_version", 0)) > installed_patch


static func verify_file(path: String, expected_sha256: String, expected_size: int) -> bool:
	if not FileAccess.file_exists(path):
		return false
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null:
		return false
	var length := f.get_length()
	f.close()
	if expected_size > 0 and length != expected_size:
		return false
	return FileAccess.get_sha256(path).to_lower() == expected_sha256.to_lower()


# --- Network flow ------------------------------------------------------

func check_for_update() -> void:
	if _downloading or is_instance_valid(_http):
		return
	_http = HTTPRequest.new()
	_http.timeout = 30.0
	add_child(_http)
	_http.request_completed.connect(_on_manifest_completed)
	var err := _http.request(MANIFEST_URL)
	if err != OK:
		_fail("manifest request error %d" % err)


func _on_manifest_completed(result: int, code: int, _headers: PackedStringArray, body: PackedByteArray) -> void:
	_http.queue_free()
	if result != HTTPRequest.RESULT_SUCCESS or code != 200:
		_fail("manifest download failed (result %d, HTTP %d)" % [result, code])
		return
	var manifest := parse_manifest(body.get_string_from_utf8(), BASE_VERSION)
	if manifest.is_empty():
		_fail("manifest invalid or for a different base version")
		return
	if not should_update(manifest, current_patch_version):
		print("Updater: up to date (patch v%d)" % current_patch_version)
		return
	_pending = manifest
	update_available.emit(int(manifest["patch_version"]), int(manifest["size"]))
	_show_prompt(manifest)


func download_pending() -> void:
	if _pending.is_empty() or _downloading:
		return
	_downloading = true
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(UPDATES_DIR))
	var part_path := UPDATES_DIR.path_join(String(_pending["file"]) + ".part")
	_http = HTTPRequest.new()
	_http.timeout = 600.0
	add_child(_http)
	_http.download_file = part_path
	_http.request_completed.connect(_on_pack_completed.bind(part_path))
	var err := _http.request(String(_pending["url"]))
	if err != OK:
		_downloading = false
		_fail("pack request error %d" % err)


func _process(_delta: float) -> void:
	if _downloading and is_instance_valid(_http):
		update_progress.emit(_http.get_downloaded_bytes(), _http.get_body_size())


func _on_pack_completed(result: int, code: int, _headers: PackedStringArray,
		_body: PackedByteArray, part_path: String) -> void:
	_http.queue_free()
	_downloading = false
	if result != HTTPRequest.RESULT_SUCCESS or code != 200:
		_fail("pack download failed (result %d, HTTP %d)" % [result, code])
		return
	if not verify_file(part_path, String(_pending["sha256"]), int(_pending["size"])):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(part_path))
		_fail("pack hash/size verification failed; discarded")
		return
	var final_path := UPDATES_DIR.path_join(String(_pending["file"]))
	var rename_err := DirAccess.rename_absolute(
		ProjectSettings.globalize_path(part_path),
		ProjectSettings.globalize_path(final_path))
	if rename_err != OK:
		_fail("could not install pack (rename error %d)" % rename_err)
		return
	var state := {
		"patch_version": int(_pending["patch_version"]),
		"file": String(_pending["file"]),
		"sha256": String(_pending["sha256"]),
		"size": int(_pending["size"]),
		"base_version": BASE_VERSION,
	}
	if not write_state(state):
		_fail("could not write update state")
		return
	_prune_old_packs(String(_pending["file"]))
	update_downloaded.emit(int(_pending["patch_version"]))
	_show_restart_prompt(int(_pending["patch_version"]))


func _prune_old_packs(keep_file: String) -> void:
	var dir := DirAccess.open(UPDATES_DIR)
	if dir == null:
		return
	for name in dir.get_files():
		if name.ends_with(".pck") and name != keep_file:
			dir.remove(name)


func restart_game() -> void:
	# Applies the mounted-on-next-boot patch. Platforms that refuse
	# restart-on-exit simply exit; reopening applies the patch too.
	OS.set_restart_on_exit(true)
	get_tree().quit()


func _fail(reason: String) -> void:
	push_warning("Updater: " + reason)
	update_failed.emit(reason)


# --- Minimal in-game prompt ---------------------------------------------

var _layer: CanvasLayer
var _label: Label


func _ensure_ui() -> void:
	if is_instance_valid(_layer):
		return
	_layer = CanvasLayer.new()
	_layer.layer = 128
	add_child(_layer)
	var panel := PanelContainer.new()
	panel.set_anchors_preset(Control.PRESET_CENTER)
	panel.position = Vector2(-260, -90)
	panel.size = Vector2(520, 180)
	_layer.add_child(panel)
	var box := VBoxContainer.new()
	panel.add_child(box)
	_label = Label.new()
	_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	box.add_child(_label)
	var row := HBoxContainer.new()
	box.add_child(row)
	var yes := Button.new()
	yes.name = "YesButton"
	yes.text = "Download"
	yes.pressed.connect(func() -> void:
		_label.text = "Downloading update..."
		download_pending())
	row.add_child(yes)
	var later := Button.new()
	later.text = "Later"
	later.pressed.connect(func() -> void: _layer.queue_free())
	row.add_child(later)


func _show_prompt(manifest: Dictionary) -> void:
	_ensure_ui()
	var kb := float(int(manifest["size"])) / 1024.0
	_label.text = "Update v%d available (%.0f KB). Download only the changed pack?" % [
		int(manifest["patch_version"]), kb]


func _show_restart_prompt(version: int) -> void:
	_ensure_ui()
	_label.text = "Update v%d installed. Restart to apply it?" % version
	var yes := _layer.find_child("YesButton", true, false) as Button
	if yes:
		yes.text = "Restart now"
		for c in yes.pressed.get_connections():
			yes.pressed.disconnect(c["callable"])
		yes.pressed.connect(restart_game)
