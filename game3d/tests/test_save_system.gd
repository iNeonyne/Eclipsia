extends SceneTree
## Headless tests for SaveSystem (scripts/save/save_system.gd).
## Run: blazium --headless --path game3d --script res://tests/test_save_system.gd
## Uses an isolated user://test_saves_save_lane dir, cleaned before/after.
## Exit code 0 = all PASS, 1 = any FAIL. Logic only — not a playable proof.

const TEST_DIR := "user://test_saves_save_lane"

var failures := 0
var checks := 0


func check(name: String, cond: bool, detail: String = "") -> void:
	checks += 1
	print(("PASS  " if cond else "FAIL  ") + name + (("  (" + detail + ")") if detail else ""))
	if not cond:
		failures += 1


func _wipe() -> void:
	var abs_dir := ProjectSettings.globalize_path(TEST_DIR)
	var d := DirAccess.open(abs_dir)
	if d:
		for f in d.get_files():
			DirAccess.remove_absolute(abs_dir.path_join(f))


func _write_raw(path: String, text: String) -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(TEST_DIR))
	var f := FileAccess.open(path, FileAccess.WRITE)
	f.store_string(text)
	f.close()


func _init() -> void:
	_wipe()
	var saves := SaveSystem.new(TEST_DIR)

	# Empty slot fails closed, does not crash.
	var r := saves.load_slot(0)
	check("empty slot load fails closed", not r["ok"] and "empty" in r["error"], r["error"])
	check("empty slot has_save=false", not saves.has_save(0))
	check("empty slot_info exists=false", saves.slot_info(0)["exists"] == false)

	# Roundtrip: position / yaw / flags / scene / playtime.
	var flags := {"gate_open": true, "shrine_lit": false, "bridge_crossed": true,
			"reward_count": 2, "last_npc": "alba"}
	var state := SaveSystem.make_state(
			Vector3(3.25, 1.5, -7.75), 1.25, flags, "briarford_market", 642)
	state["saved_at_unix"] = 1767130000
	r = saves.save_slot(1, state)
	check("save slot 1 ok", r["ok"], r["error"])
	check("no .tmp left behind", not FileAccess.file_exists(saves.slot_path(1) + ".tmp"))
	r = saves.load_slot(1)
	check("load slot 1 ok, not from backup", r["ok"] and not r["recovered_from_backup"], r["error"])
	var d: Dictionary = r["data"]
	check("position roundtrip", SaveSystem.state_position(d) == Vector3(3.25, 1.5, -7.75),
			str(d.get("player_position")))
	check("yaw roundtrip", is_equal_approx(float(d["player_yaw"]), 1.25))
	check("flags roundtrip (bool/int/string)",
			d["flags"]["gate_open"] == true and d["flags"]["shrine_lit"] == false
			and int(d["flags"]["reward_count"]) == 2 and d["flags"]["last_npc"] == "alba",
			str(d["flags"]))
	check("scene/playtime/saved_at/version roundtrip",
			d["scene_id"] == "briarford_market" and int(d["playtime_seconds"]) == 642
			and int(d["saved_at_unix"]) == 1767130000 and int(d["version"]) == SaveSystem.SAVE_VERSION)
	var info := saves.slot_info(1)
	check("slot_info metadata", info["exists"] and info["ok"]
			and info["scene_id"] == "briarford_market" and int(info["flags_set"]) == 2,
			str(info))

	# Slot isolation.
	check("slot 0 still empty after slot 1 save", not saves.has_save(0))
	r = saves.save_slot(0, SaveSystem.make_state(Vector3(-1, 0, 2), 0.0, {"gate_open": false}))
	check("save slot 0 ok", r["ok"], r["error"])
	check("slots isolated", SaveSystem.state_position(saves.load_slot(0)["data"]) == Vector3(-1, 0, 2)
			and SaveSystem.state_position(saves.load_slot(1)["data"]) == Vector3(3.25, 1.5, -7.75))
	check("list_slots size = SLOT_COUNT", saves.list_slots().size() == SaveSystem.SLOT_COUNT)

	# Overwrite rotates .bak; corrupt main recovers previous save from .bak.
	r = saves.save_slot(1, SaveSystem.make_state(Vector3(9, 0, 9), 3.0, {"gate_open": false}))
	check("overwrite slot 1 ok + .bak exists",
			r["ok"] and FileAccess.file_exists(saves.slot_path(1) + ".bak"))
	_write_raw(saves.slot_path(1), "{corrupt json!!")
	r = saves.load_slot(1)
	check("corrupt main recovers from .bak",
			r["ok"] and r["recovered_from_backup"]
			and SaveSystem.state_position(r["data"]) == Vector3(3.25, 1.5, -7.75),
			r["error"])

	# Both corrupt -> fail closed, no crash.
	_write_raw(saves.slot_path(1) + ".bak", "also not json")
	r = saves.load_slot(1)
	check("main+bak corrupt fails closed", not r["ok"] and "unreadable" in r["error"], r["error"])
	check("slot_info reports unreadable", saves.slot_info(1)["exists"]
			and not saves.slot_info(1)["ok"])

	# Invalid saves rejected, existing slot untouched.
	var before := FileAccess.get_file_as_string(saves.slot_path(0))
	var bad := SaveSystem.make_state(Vector3.ZERO, 0.0, {"nested": {"x": 1}})
	r = saves.save_slot(0, bad)
	check("flag with dict value rejected", not r["ok"], r["error"])
	bad = SaveSystem.default_state()
	bad["player_position"] = [1.0, 2.0]
	r = saves.save_slot(0, bad)
	check("2-element position rejected", not r["ok"], r["error"])
	bad = SaveSystem.default_state()
	bad["version"] = SaveSystem.SAVE_VERSION + 1
	r = saves.save_slot(0, bad)
	check("future schema version rejected", not r["ok"], r["error"])
	check("rejected saves left slot 0 untouched",
			FileAccess.get_file_as_string(saves.slot_path(0)) == before
			and saves.load_slot(0)["ok"])

	# Invalid slot indices.
	check("slot -1 rejected", not saves.save_slot(-1, SaveSystem.default_state())["ok"]
			and not saves.load_slot(-1)["ok"] and not saves.reset_slot(-1)["ok"])
	check("slot SLOT_COUNT rejected",
			not saves.save_slot(SaveSystem.SLOT_COUNT, SaveSystem.default_state())["ok"]
			and not saves.load_slot(SaveSystem.SLOT_COUNT)["ok"])

	# v0 migration (no version field, pos dict).
	_write_raw(saves.slot_path(2),
			JSON.stringify({"pos": {"x": 4.5, "y": 0.0, "z": -2.0},
					"flags": {"gate_open": true}}))
	r = saves.load_slot(2)
	check("v0 save migrates to v1",
			r["ok"] and int(r["data"]["version"]) == SaveSystem.SAVE_VERSION
			and SaveSystem.state_position(r["data"]) == Vector3(4.5, 0, -2)
			and r["data"]["flags"]["gate_open"] == true, r["error"])

	# Reset: deletes main+bak, load empty again, second reset still ok.
	saves.save_slot(2, SaveSystem.make_state(Vector3(1, 1, 1), 0.0, {}))  # creates .bak
	r = saves.reset_slot(2)
	check("reset existing slot ok + existed", r["ok"] and r["existed"])
	check("reset removed main and .bak", not saves.has_save(2)
			and not FileAccess.file_exists(saves.slot_path(2))
			and not FileAccess.file_exists(saves.slot_path(2) + ".bak"))
	r = saves.load_slot(2)
	check("load after reset is empty", not r["ok"] and "empty" in r["error"], r["error"])
	r = saves.reset_slot(2)
	check("reset empty slot still ok", r["ok"] and not r["existed"])
	check("reset did not touch other slots", saves.load_slot(0)["ok"])

	_wipe()
	print("SAVE-TEST checks=", checks, " failures=", failures)
	quit(1 if failures else 0)
