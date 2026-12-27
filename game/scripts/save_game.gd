class_name SaveGame
extends Node
## Versioned JSON save: sanctuary, HP, crystal form, quest flags/state.
##
## Integrity rules (ui-systems-specs): atomic write via temp file, last
## good save kept as .bak, load tries primary -> backup -> fresh default
## and reports which source won; a newer-schema save is refused, never
## half-loaded; older saves migrate one version at a time; everything is
## validated/sanitised before it can touch live state. Plain data only:
## stable string IDs, numbers, bools. No node paths, no live objects.
##
## Use (instance): var save := SaveGame.new(); add_child(save)
##   var result := save.load_now()      # {ok, source, recovered, state}
##   save.set_flag("flag_first_meal_done", true)
##   save.state["sanctuary_id"] = "western_awakening"; save.save_now()
## Or statelessly: SaveGame.save_state(state) / SaveGame.load_state().

signal saved(path: String)
signal loaded(source: String, recovered: bool)

const SCHEMA_VERSION := 1
const SAVE_PATH := "user://eclipsia_save.json"
const FORMS: Array[String] = ["dual_blades", "sword", "scythe"]
const QUEST_ID_SECOND_BOWL := "sq_west_second_bowl"
const QUEST_STATES: Array[String] = ["not_offered", "offered", "active", "abandoned", "complete"]
const POT_STATES: Array[String] = ["kitchen", "carried", "returned"]

var state: Dictionary = default_state()
var last_load_source := "" ## "primary" | "backup" | "default" after load_now().


static func default_state() -> Dictionary:
	return {
		"schema_version": SCHEMA_VERSION,
		"chapter": 1,
		"sanctuary_id": "western_awakening",
		"sanctuary_pos": [292.0, 416.0], ## beside the shrine; integrator may override
		"hp": 100.0,
		"max_hp": 100.0,
		"form": "dual_blades", ## Chapter 1 form; sword/scythe unlock later
		"quest_flags": {}, ## String -> bool, e.g. flag_first_meal_done
		"quests": {QUEST_ID_SECOND_BOWL: {
			"state": "not_offered", "objective_index": 0,
			"delivered_millow": false, "delivered_ford": false,
			"cart_home": false, "pot": "kitchen",
		}},
		"seen_dialogue": [], ## sequence ids already viewed (skip gating)
		"playtime_sec": 0.0,
		"saved_at_unix": 0,
	}


# ------------------------------------------------------------ validation

## Returns {ok, errors, state}: state is a sanitised copy (unknown keys
## dropped, numbers clamped, wrong types replaced by defaults). ok=false
## only for unrecoverable shape problems (not a dict, bad/newer version).
static func validate(raw: Variant) -> Dictionary:
	if typeof(raw) != TYPE_DICTIONARY:
		return {"ok": false, "errors": ["save is not a JSON object"], "state": default_state()}
	var src: Dictionary = raw
	var version := int(src.get("schema_version", -1))
	if version < 0:
		return {"ok": false, "errors": ["missing schema_version"], "state": default_state()}
	if version > SCHEMA_VERSION:
		return {"ok": false, "errors": ["save schema v%d is newer than this build v%d; refused" % [version, SCHEMA_VERSION]], "state": default_state()}
	var migrated := _migrate(src.duplicate(true), version)
	var out := default_state()
	var errors: Array[String] = []

	out["chapter"] = clampi(int(migrated.get("chapter", 1)), 1, 99)
	var sanctuary := String(migrated.get("sanctuary_id", "")).strip_edges()
	if sanctuary != "":
		out["sanctuary_id"] = sanctuary
	else:
		errors.append("sanctuary_id empty; default kept")
	var pos: Variant = migrated.get("sanctuary_pos", [])
	if typeof(pos) == TYPE_ARRAY and (pos as Array).size() == 2:
		out["sanctuary_pos"] = [float((pos as Array)[0]), float((pos as Array)[1])]
	out["max_hp"] = clampf(float(migrated.get("max_hp", 100.0)), 1.0, 100000.0)
	out["hp"] = clampf(float(migrated.get("hp", out["max_hp"])), 0.0, float(out["max_hp"]))
	var form := String(migrated.get("form", "dual_blades"))
	if form in FORMS:
		out["form"] = form
	else:
		errors.append("unknown form '%s'; dual_blades kept" % form)

	var flags: Dictionary = {}
	var raw_flags: Variant = migrated.get("quest_flags", {})
	if typeof(raw_flags) == TYPE_DICTIONARY:
		for key: Variant in (raw_flags as Dictionary):
			var value: Variant = (raw_flags as Dictionary)[key]
			if typeof(value) == TYPE_BOOL:
				flags[String(key)] = value
	out["quest_flags"] = flags

	var quests: Dictionary = (out["quests"] as Dictionary).duplicate(true)
	var raw_quests: Variant = migrated.get("quests", {})
	if typeof(raw_quests) == TYPE_DICTIONARY:
		for qid: Variant in (raw_quests as Dictionary):
			var q: Variant = (raw_quests as Dictionary)[qid]
			if typeof(q) == TYPE_DICTIONARY:
				quests[String(qid)] = _validate_quest(q)
	out["quests"] = quests

	var seen: Array = []
	var raw_seen: Variant = migrated.get("seen_dialogue", [])
	if typeof(raw_seen) == TYPE_ARRAY:
		for item: Variant in raw_seen:
			if typeof(item) == TYPE_STRING and not seen.has(item):
				seen.append(item)
	out["seen_dialogue"] = seen
	out["playtime_sec"] = maxf(float(migrated.get("playtime_sec", 0.0)), 0.0)
	out["saved_at_unix"] = int(migrated.get("saved_at_unix", 0))
	return {"ok": true, "errors": errors, "state": out}


static func _validate_quest(q: Dictionary) -> Dictionary:
	var base: Dictionary = (default_state()["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL]
	var out := base.duplicate()
	var qstate := String(q.get("state", "not_offered"))
	out["state"] = qstate if qstate in QUEST_STATES else "not_offered"
	out["objective_index"] = clampi(int(q.get("objective_index", 0)), 0, 4)
	for key: String in ["delivered_millow", "delivered_ford", "cart_home"]:
		out[key] = bool(q.get(key, false))
	var pot := String(q.get("pot", "kitchen"))
	out["pot"] = pot if pot in POT_STATES else "kitchen"
	# Cross-field sanity: completion implies the cart came home.
	if out["state"] == "complete":
		out["cart_home"] = true
		out["delivered_millow"] = true
		out["delivered_ford"] = true
	return out


## Ordered one-step migrations, kept forever. v0 was a pre-release shape
## with flat "flags"; add v1->v2 here when SCHEMA_VERSION moves.
static func _migrate(src: Dictionary, from_version: int) -> Dictionary:
	var version := from_version
	var out := src
	while version < SCHEMA_VERSION:
		match version:
			0:
				if not out.has("quest_flags") and out.has("flags"):
					out["quest_flags"] = out["flags"]
				out.erase("flags")
				if not out.has("form"):
					out["form"] = "dual_blades"
			_:
				break
		version += 1
		out["schema_version"] = version
	return out


# --------------------------------------------------------------- save IO

## Atomic: write .tmp, copy current primary to .bak, rename tmp into
## place. On any failure the previous primary/backup is left intact.
## Returns {ok, error, path}.
static func save_state(raw_state: Dictionary, path: String = SAVE_PATH) -> Dictionary:
	var checked := validate(raw_state)
	if not bool(checked["ok"]):
		return {"ok": false, "error": str(checked["errors"]), "path": path}
	var to_write: Dictionary = checked["state"]
	to_write["saved_at_unix"] = int(Time.get_unix_time_from_system())
	var tmp_path := path + ".tmp"
	var bak_path := path + ".bak"
	var file := FileAccess.open(tmp_path, FileAccess.WRITE)
	if file == null:
		return {"ok": false, "error": "cannot open temp save: " + str(FileAccess.get_open_error()), "path": path}
	file.store_string(JSON.stringify(to_write, "\t"))
	file.flush()
	file.close()
	if FileAccess.file_exists(path):
		var copy_err := DirAccess.copy_absolute(
			ProjectSettings.globalize_path(path), ProjectSettings.globalize_path(bak_path))
		if copy_err != OK:
			DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp_path))
			return {"ok": false, "error": "backup copy failed: " + str(copy_err), "path": path}
		DirAccess.remove_absolute(ProjectSettings.globalize_path(path))
	var rename_err := DirAccess.rename_absolute(
		ProjectSettings.globalize_path(tmp_path), ProjectSettings.globalize_path(path))
	if rename_err != OK:
		# Restore last good save so a failed write never loses progress.
		if FileAccess.file_exists(bak_path) and not FileAccess.file_exists(path):
			DirAccess.copy_absolute(ProjectSettings.globalize_path(bak_path),
				ProjectSettings.globalize_path(path))
		return {"ok": false, "error": "rename into place failed: " + str(rename_err), "path": path}
	return {"ok": true, "error": "", "path": path}


## Load primary, fall back to .bak, then to a fresh default. Corrupt,
## truncated or newer-schema files never half-apply.
## Returns {ok, source, recovered, errors, state}. ok=false only when
## even the default had to be used (no usable save existed).
static func load_state(path: String = SAVE_PATH) -> Dictionary:
	var errors: Array[String] = []
	for candidate: Array in [[path, "primary"], [path + ".bak", "backup"]]:
		var candidate_path: String = candidate[0]
		if not FileAccess.file_exists(candidate_path):
			errors.append(candidate[1] + ": no file")
			continue
		var json := JSON.new() # JSON.new().parse stays quiet on corrupt saves
		if json.parse(FileAccess.get_file_as_string(candidate_path)) != OK:
			errors.append(candidate[1] + ": corrupt JSON")
			continue
		var checked := validate(json.data)
		if not bool(checked["ok"]):
			errors.append_array(checked["errors"])
			continue
		errors.append_array(checked["errors"])
		return {"ok": true, "source": candidate[1],
			"recovered": candidate[1] != "primary",
			"errors": errors, "state": checked["state"]}
	return {"ok": false, "source": "default", "recovered": true,
		"errors": errors, "state": default_state()}


# ---------------------------------------------------------- instance API

func load_now(path: String = SAVE_PATH) -> Dictionary:
	var result := load_state(path)
	state = result["state"]
	last_load_source = String(result["source"])
	loaded.emit(last_load_source, bool(result["recovered"]))
	return result


func save_now(path: String = SAVE_PATH) -> Dictionary:
	var result := save_state(state, path)
	if bool(result["ok"]):
		saved.emit(path)
	return result


func get_flag(flag: String, fallback: bool = false) -> bool:
	return bool((state.get("quest_flags", {}) as Dictionary).get(flag, fallback))


func set_flag(flag: String, value: bool = true) -> void:
	var flags: Dictionary = state.get("quest_flags", {})
	flags[flag] = value
	state["quest_flags"] = flags


func quest_state(quest_id: String = QUEST_ID_SECOND_BOWL) -> Dictionary:
	return (state.get("quests", {}) as Dictionary).get(quest_id, {})


func set_quest_state(quest: Dictionary, quest_id: String = QUEST_ID_SECOND_BOWL) -> void:
	var quests: Dictionary = state.get("quests", {})
	quests[quest_id] = _validate_quest(quest)
	state["quests"] = quests


# -------------------------------------------------------------- self-test

## Round-trip + corrupt-primary backup fallback + both-corrupt default +
## newer-schema refusal + v0 migration + sanitisation. Uses its own
## user:// files and cleans them up. Returns {ok, failures, checks}.
static func self_test() -> Dictionary:
	var failures: Array[String] = []
	var checks := 0
	var path := "user://eclipsia_save_selftest.json"
	_cleanup(path)

	var original := default_state()
	original["sanctuary_id"] = "briarford"
	original["hp"] = 42.0
	original["quest_flags"] = {"flag_first_meal_done": true}
	(original["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL] = {
		"state": "active", "objective_index": 2, "delivered_millow": true,
		"delivered_ford": false, "cart_home": false, "pot": "carried"}
	checks += 1
	if not bool(save_state(original, path)["ok"]):
		failures.append("initial save failed")
	# Second save so .bak holds the first good state.
	var second := original.duplicate(true)
	second["hp"] = 77.0
	checks += 1
	if not bool(save_state(second, path)["ok"]):
		failures.append("second save failed")
	var loaded := load_state(path)
	checks += 1
	if String(loaded["source"]) != "primary" or float((loaded["state"] as Dictionary)["hp"]) != 77.0:
		failures.append("round-trip mismatch: " + str(loaded["source"]))
	checks += 1
	var flags: Dictionary = (loaded["state"] as Dictionary)["quest_flags"]
	var quest: Dictionary = ((loaded["state"] as Dictionary)["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL]
	if not bool(flags.get("flag_first_meal_done", false)) or String(quest["pot"]) != "carried":
		failures.append("flags/quest state did not round-trip")

	_write_raw(path, "{ truncated corrupt")
	loaded = load_state(path)
	checks += 1
	if String(loaded["source"]) != "backup" or not bool(loaded["recovered"]) \
			or float((loaded["state"] as Dictionary)["hp"]) != 42.0:
		failures.append("corrupt primary did not fall back to backup")

	_write_raw(path + ".bak", "not json at all")
	loaded = load_state(path)
	checks += 1
	if String(loaded["source"]) != "default" or bool(loaded["ok"]):
		failures.append("both corrupt did not yield fresh default")

	_cleanup(path)
	var future := default_state()
	future["schema_version"] = SCHEMA_VERSION + 1
	_write_raw(path, JSON.stringify(future))
	loaded = load_state(path)
	checks += 1
	if String(loaded["source"]) != "default":
		failures.append("newer-schema save was not refused")

	_write_raw(path, JSON.stringify({"schema_version": 0, "hp": 5.0,
		"flags": {"flag_region_west_open": true}}))
	loaded = load_state(path)
	checks += 1
	var migrated_flags: Dictionary = (loaded["state"] as Dictionary)["quest_flags"]
	if not bool(migrated_flags.get("flag_region_west_open", false)) \
			or String((loaded["state"] as Dictionary)["form"]) != "dual_blades":
		failures.append("v0 migration failed")

	var dirty := validate({"schema_version": SCHEMA_VERSION, "hp": 99999.0,
		"max_hp": 100.0, "form": "laser", "sanctuary_id": "",
		"quest_flags": {"good": true, "bad": "yes"}})
	checks += 1
	var clean: Dictionary = dirty["state"]
	if float(clean["hp"]) != 100.0 or String(clean["form"]) != "dual_blades" \
			or (clean["quest_flags"] as Dictionary).has("bad"):
		failures.append("sanitisation failed")

	_cleanup(path)
	return {"ok": failures.is_empty(), "failures": failures, "checks": checks}


static func _write_raw(path: String, content: String) -> void:
	var file := FileAccess.open(path, FileAccess.WRITE)
	file.store_string(content)
	file.close()


static func _cleanup(path: String) -> void:
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(path + suffix):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path + suffix))
