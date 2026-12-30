class_name SaveSystem
extends RefCounted
## Eclipsia save slots (demo lane, candidate — not integrated into main scene).
##
## Versioned JSON under user:// (schema v1), 3 slots, atomic write:
## write `<slot>.json.tmp`, flush, rotate current to `<slot>.json.bak`,
## rename tmp into place. Load falls back to `.bak` if the main file is
## missing/corrupt/invalid, so a crash mid-write never loses the last save.
## Save DATA only (scene id, position, yaw, flags) — never node paths.
##
## Every call returns a Dictionary: {ok: bool, error: String, ...}.
## Corrupt/invalid saves fail closed with ok=false; nothing crashes and a
## rejected save never touches the existing slot file.
##
## Usage:
##   var saves := SaveSystem.new()                 # user://saves
##   saves.save_slot(0, SaveSystem.make_state(marker.position, yaw, flags))
##   var r := saves.load_slot(0)
##   if r.ok: apply(SaveSystem.state_position(r.data), r.data.flags)
##   saves.reset_slot(0)                           # delete slot + backup

const SAVE_VERSION := 1
const SLOT_COUNT := 3
const DEFAULT_BASE_DIR := "user://saves"
const DEFAULT_SCENE_ID := "briarford_entry"

var base_dir: String


func _init(dir: String = DEFAULT_BASE_DIR) -> void:
	base_dir = dir


# ---------------------------------------------------------------- state shape

static func default_state() -> Dictionary:
	return {
		"version": SAVE_VERSION,
		"scene_id": DEFAULT_SCENE_ID,
		"player_position": [0.0, 0.0, 0.0],
		"player_yaw": 0.0,
		"flags": {},
		"playtime_seconds": 0,
		"saved_at_unix": 0,
	}


static func make_state(
		position: Vector3, yaw: float, flags: Dictionary,
		scene_id: String = DEFAULT_SCENE_ID, playtime_seconds: int = 0) -> Dictionary:
	var s := default_state()
	s["scene_id"] = scene_id
	s["player_position"] = [position.x, position.y, position.z]
	s["player_yaw"] = yaw
	s["flags"] = flags.duplicate(true)
	s["playtime_seconds"] = playtime_seconds
	return s


static func state_position(data: Dictionary) -> Vector3:
	var p: Array = data.get("player_position", [0.0, 0.0, 0.0])
	return Vector3(float(p[0]), float(p[1]), float(p[2]))


# ------------------------------------------------------------------ slot paths

func slot_path(slot: int) -> String:
	return base_dir.path_join("slot_%d.json" % slot)


func _abs(path: String) -> String:
	return ProjectSettings.globalize_path(path)


static func _valid_slot(slot: int) -> bool:
	return slot >= 0 and slot < SLOT_COUNT


func has_save(slot: int) -> bool:
	if not _valid_slot(slot):
		return false
	return FileAccess.file_exists(slot_path(slot)) \
			or FileAccess.file_exists(slot_path(slot) + ".bak")


## Metadata for a slot-picker UI. {exists:false} for an empty slot;
## {exists:true, ok:false, error} if the file is there but unreadable.
func slot_info(slot: int) -> Dictionary:
	if not _valid_slot(slot):
		return {"exists": false, "ok": false, "error": "invalid slot %d" % slot}
	if not has_save(slot):
		return {"exists": false, "ok": true, "error": ""}
	var r := load_slot(slot)
	if not r["ok"]:
		return {"exists": true, "ok": false, "error": r["error"]}
	var d: Dictionary = r["data"]
	return {
		"exists": true, "ok": true, "error": "",
		"scene_id": d["scene_id"],
		"saved_at_unix": d["saved_at_unix"],
		"playtime_seconds": d["playtime_seconds"],
		"flags_set": _flags_set_count(d["flags"]),
		"recovered_from_backup": r["recovered_from_backup"],
	}


func list_slots() -> Array:
	var out: Array = []
	for slot in SLOT_COUNT:
		out.append(slot_info(slot))
	return out


static func _flags_set_count(flags: Dictionary) -> int:
	var n := 0
	for k in flags:
		if flags[k] is bool and flags[k]:
			n += 1
	return n


# ------------------------------------------------------------------ save/load

# gdlint: disable=max-returns
func save_slot(slot: int, state: Dictionary) -> Dictionary:
	if not _valid_slot(slot):
		return {"ok": false, "error": "invalid slot %d (0..%d)" % [slot, SLOT_COUNT - 1]}
	var norm := _normalize(state)
	if not norm["ok"]:
		return {"ok": false, "error": norm["error"]}
	var data: Dictionary = norm["data"]
	if int(data["saved_at_unix"]) <= 0:
		data["saved_at_unix"] = int(Time.get_unix_time_from_system())

	var path := slot_path(slot)
	var err := DirAccess.make_dir_recursive_absolute(_abs(base_dir))
	if err != OK and err != ERR_ALREADY_EXISTS:
		return {"ok": false, "error": "cannot create %s (err %d)" % [base_dir, err]}

	var tmp := path + ".tmp"
	var f := FileAccess.open(tmp, FileAccess.WRITE)
	if f == null:
		return {"ok": false, "error": "cannot open %s (err %d)" % [tmp, FileAccess.get_open_error()]}
	f.store_string(JSON.stringify(data, "\t"))
	f.flush()
	f.close()

	# Rotate current -> .bak, then tmp -> current. Restore .bak on failure.
	var bak := path + ".bak"
	if FileAccess.file_exists(path):
		if FileAccess.file_exists(bak):
			DirAccess.remove_absolute(_abs(bak))
		err = DirAccess.rename_absolute(_abs(path), _abs(bak))
		if err != OK:
			DirAccess.remove_absolute(_abs(tmp))
			return {"ok": false, "error": "backup rotate failed (err %d)" % err}
	err = DirAccess.rename_absolute(_abs(tmp), _abs(path))
	if err != OK:
		if FileAccess.file_exists(bak) and not FileAccess.file_exists(path):
			DirAccess.rename_absolute(_abs(bak), _abs(path))
		return {"ok": false, "error": "rename into place failed (err %d)" % err}
	return {"ok": true, "error": "", "path": path, "data": data}


func load_slot(slot: int) -> Dictionary:
	if not _valid_slot(slot):
		return {"ok": false, "error": "invalid slot %d (0..%d)" % [slot, SLOT_COUNT - 1],
				"data": {}, "recovered_from_backup": false}
	var path := slot_path(slot)
	var main := _read_save(path)
	if main["ok"]:
		return {"ok": true, "error": "", "data": main["data"],
				"recovered_from_backup": false}
	var bak := _read_save(path + ".bak")
	if bak["ok"]:
		return {"ok": true, "error": "", "data": bak["data"],
				"recovered_from_backup": true}
	if not FileAccess.file_exists(path) and not FileAccess.file_exists(path + ".bak"):
		return {"ok": false, "error": "slot %d is empty" % slot,
				"data": {}, "recovered_from_backup": false}
	return {"ok": false,
			"error": "slot %d unreadable: %s; backup: %s" % [slot, main["error"], bak["error"]],
			"data": {}, "recovered_from_backup": false}


## Delete a slot (main + backup + stray tmp). Resetting an empty slot is ok.
func reset_slot(slot: int) -> Dictionary:
	if not _valid_slot(slot):
		return {"ok": false, "error": "invalid slot %d (0..%d)" % [slot, SLOT_COUNT - 1],
				"existed": false}
	var path := slot_path(slot)
	var existed := has_save(slot)
	for p in [path, path + ".bak", path + ".tmp"]:
		if FileAccess.file_exists(p):
			var err := DirAccess.remove_absolute(_abs(p))
			if err != OK:
				return {"ok": false, "error": "cannot delete %s (err %d)" % [p, err],
						"existed": existed}
	return {"ok": true, "error": "", "existed": existed}


# ------------------------------------------------------------------- internal

func _read_save(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {"ok": false, "error": "missing"}
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK:
		return {"ok": false, "error": "invalid JSON: " + json.get_error_message()}
	var parsed: Variant = json.data
	if not (parsed is Dictionary):
		return {"ok": false, "error": "not a JSON object"}
	return _normalize(parsed)


## Validate + migrate to schema v1. v0 = pre-version saves shaped
## {pos:{x,y,z}|position:[x,y,z], flags:{...}} with no "version" field.
# gdlint: disable=max-returns
static func _normalize(raw: Dictionary) -> Dictionary:
	var data := default_state()
	var version := int(raw.get("version", 0))
	if version > SAVE_VERSION:
		return {"ok": false, "error": "save version %d newer than supported %d" % [version, SAVE_VERSION]}
	if version < 0:
		return {"ok": false, "error": "negative save version %d" % version}

	var scene_id := str(raw.get("scene_id", DEFAULT_SCENE_ID))
	if scene_id.strip_edges() == "":
		return {"ok": false, "error": "empty scene_id"}
	data["scene_id"] = scene_id

	var pos: Variant = raw.get("player_position", null)
	if pos == null and version == 0:
		pos = raw.get("position", null)
		if pos == null and raw.get("pos") is Dictionary:
			var d: Dictionary = raw["pos"]
			pos = [d.get("x", 0.0), d.get("y", 0.0), d.get("z", 0.0)]
	if pos == null:
		pos = [0.0, 0.0, 0.0]
	if not (pos is Array) or (pos as Array).size() != 3:
		return {"ok": false, "error": "player_position must be [x, y, z]"}
	for i in 3:
		if not _is_finite_number(pos[i]):
			return {"ok": false, "error": "player_position[%d] is not a finite number" % i}
	data["player_position"] = [float(pos[0]), float(pos[1]), float(pos[2])]

	var yaw: Variant = raw.get("player_yaw", 0.0)
	if not _is_finite_number(yaw):
		return {"ok": false, "error": "player_yaw is not a finite number"}
	data["player_yaw"] = float(yaw)

	var flags: Variant = raw.get("flags", {})
	if not (flags is Dictionary):
		return {"ok": false, "error": "flags must be an object"}
	for k in flags:
		var v: Variant = flags[k]
		if not (v is bool or v is int or v is float or v is String):
			return {"ok": false, "error": "flag '%s' has unsupported value type" % str(k)}
		if v is float and not is_finite(v):
			return {"ok": false, "error": "flag '%s' is not finite" % str(k)}
	data["flags"] = (flags as Dictionary).duplicate(true)

	var playtime: Variant = raw.get("playtime_seconds", 0)
	if not _is_finite_number(playtime) or float(playtime) < 0.0:
		return {"ok": false, "error": "playtime_seconds must be >= 0"}
	data["playtime_seconds"] = int(playtime)

	var saved_at: Variant = raw.get("saved_at_unix", 0)
	if not _is_finite_number(saved_at) or float(saved_at) < 0.0:
		return {"ok": false, "error": "saved_at_unix must be >= 0"}
	data["saved_at_unix"] = int(saved_at)
	data["version"] = SAVE_VERSION
	return {"ok": true, "error": "", "data": data}


static func _is_finite_number(v: Variant) -> bool:
	return (v is int or v is float) and is_finite(float(v))
