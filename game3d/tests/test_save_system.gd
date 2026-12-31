extends GdUnitTestSuite
## gdUnit4 tests for SaveSystem (scripts/save/save_system.gd).
## Converted 2026-12-31 from the plain SceneTree runner, same checks.
## Isolated user://test_saves_gdunit dir, wiped before/after each test.
## Logic only — not a playable/device proof (POCO NOT RUN).

const TEST_DIR := "user://test_saves_gdunit"

var saves: SaveSystem


func before_test() -> void:
	_wipe()
	saves = SaveSystem.new(TEST_DIR)


func after_test() -> void:
	_wipe()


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


func test_empty_slot_fails_closed() -> void:
	var r := saves.load_slot(0)
	assert_bool(r["ok"]).is_false()
	assert_str(r["error"]).contains("empty")
	assert_bool(saves.has_save(0)).is_false()
	assert_bool(saves.slot_info(0)["exists"]).is_false()


func test_roundtrip_position_yaw_flags_scene_playtime() -> void:
	var flags := {"gate_open": true, "shrine_lit": false, "bridge_crossed": true,
			"reward_count": 2, "last_npc": "alba"}
	var state := SaveSystem.make_state(
			Vector3(3.25, 1.5, -7.75), 1.25, flags, "briarford_market", 642)
	state["saved_at_unix"] = 1767130000
	var r := saves.save_slot(1, state)
	assert_bool(r["ok"]).is_true()
	assert_bool(FileAccess.file_exists(saves.slot_path(1) + ".tmp")).is_false()
	r = saves.load_slot(1)
	assert_bool(r["ok"]).is_true()
	assert_bool(r["recovered_from_backup"]).is_false()
	var d: Dictionary = r["data"]
	assert_vector(SaveSystem.state_position(d)).is_equal(Vector3(3.25, 1.5, -7.75))
	assert_float(float(d["player_yaw"])).is_equal_approx(1.25, 0.0001)
	assert_bool(d["flags"]["gate_open"]).is_true()
	assert_bool(d["flags"]["shrine_lit"]).is_false()
	assert_int(int(d["flags"]["reward_count"])).is_equal(2)
	assert_str(d["flags"]["last_npc"]).is_equal("alba")
	assert_str(d["scene_id"]).is_equal("briarford_market")
	assert_int(int(d["playtime_seconds"])).is_equal(642)
	assert_int(int(d["saved_at_unix"])).is_equal(1767130000)
	assert_int(int(d["version"])).is_equal(SaveSystem.SAVE_VERSION)
	var info := saves.slot_info(1)
	assert_bool(info["exists"] and info["ok"]).is_true()
	assert_int(int(info["flags_set"])).is_equal(2)


func test_slot_isolation() -> void:
	saves.save_slot(1, SaveSystem.make_state(Vector3(3, 0, 3), 0.0, {}))
	assert_bool(saves.has_save(0)).is_false()
	assert_bool(saves.save_slot(0, SaveSystem.make_state(
			Vector3(-1, 0, 2), 0.0, {"gate_open": false}))["ok"]).is_true()
	assert_vector(SaveSystem.state_position(saves.load_slot(0)["data"])) \
			.is_equal(Vector3(-1, 0, 2))
	assert_vector(SaveSystem.state_position(saves.load_slot(1)["data"])) \
			.is_equal(Vector3(3, 0, 3))
	assert_int(saves.list_slots().size()).is_equal(SaveSystem.SLOT_COUNT)


func test_corrupt_main_recovers_from_backup() -> void:
	saves.save_slot(1, SaveSystem.make_state(Vector3(3.25, 1.5, -7.75), 0.0, {}))
	var r := saves.save_slot(1, SaveSystem.make_state(Vector3(9, 0, 9), 3.0, {}))
	assert_bool(r["ok"]).is_true()
	assert_bool(FileAccess.file_exists(saves.slot_path(1) + ".bak")).is_true()
	_write_raw(saves.slot_path(1), "{corrupt json!!")
	r = saves.load_slot(1)
	assert_bool(r["ok"] and r["recovered_from_backup"]).is_true()
	assert_vector(SaveSystem.state_position(r["data"])) \
			.is_equal(Vector3(3.25, 1.5, -7.75))


func test_main_and_backup_corrupt_fails_closed() -> void:
	saves.save_slot(1, SaveSystem.make_state(Vector3.ZERO, 0.0, {}))
	saves.save_slot(1, SaveSystem.make_state(Vector3.ONE, 0.0, {}))
	_write_raw(saves.slot_path(1), "not json")
	_write_raw(saves.slot_path(1) + ".bak", "also not json")
	var r := saves.load_slot(1)
	assert_bool(r["ok"]).is_false()
	assert_str(r["error"]).contains("unreadable")
	assert_bool(saves.slot_info(1)["exists"]).is_true()
	assert_bool(saves.slot_info(1)["ok"]).is_false()


func test_invalid_saves_rejected_and_slot_untouched() -> void:
	saves.save_slot(0, SaveSystem.make_state(Vector3(-1, 0, 2), 0.0, {}))
	var before := FileAccess.get_file_as_string(saves.slot_path(0))
	var bad := SaveSystem.make_state(Vector3.ZERO, 0.0, {"nested": {"x": 1}})
	assert_bool(saves.save_slot(0, bad)["ok"]).is_false()
	bad = SaveSystem.default_state()
	bad["player_position"] = [1.0, 2.0]
	assert_bool(saves.save_slot(0, bad)["ok"]).is_false()
	bad = SaveSystem.default_state()
	bad["version"] = SaveSystem.SAVE_VERSION + 1
	assert_bool(saves.save_slot(0, bad)["ok"]).is_false()
	assert_str(FileAccess.get_file_as_string(saves.slot_path(0))).is_equal(before)
	assert_bool(saves.load_slot(0)["ok"]).is_true()


func test_invalid_slot_indices_rejected() -> void:
	assert_bool(saves.save_slot(-1, SaveSystem.default_state())["ok"]).is_false()
	assert_bool(saves.load_slot(-1)["ok"]).is_false()
	assert_bool(saves.reset_slot(-1)["ok"]).is_false()
	assert_bool(saves.save_slot(
			SaveSystem.SLOT_COUNT, SaveSystem.default_state())["ok"]).is_false()
	assert_bool(saves.load_slot(SaveSystem.SLOT_COUNT)["ok"]).is_false()


func test_v0_save_migrates_to_v1() -> void:
	_write_raw(saves.slot_path(2),
			JSON.stringify({"pos": {"x": 4.5, "y": 0.0, "z": -2.0},
					"flags": {"gate_open": true}}))
	var r := saves.load_slot(2)
	assert_bool(r["ok"]).is_true()
	assert_int(int(r["data"]["version"])).is_equal(SaveSystem.SAVE_VERSION)
	assert_vector(SaveSystem.state_position(r["data"])).is_equal(Vector3(4.5, 0, -2))
	assert_bool(r["data"]["flags"]["gate_open"]).is_true()


func test_reset_deletes_main_and_backup() -> void:
	saves.save_slot(2, SaveSystem.make_state(Vector3.ZERO, 0.0, {}))
	saves.save_slot(0, SaveSystem.make_state(Vector3.ONE, 0.0, {}))
	saves.save_slot(2, SaveSystem.make_state(Vector3(1, 1, 1), 0.0, {}))
	var r := saves.reset_slot(2)
	assert_bool(r["ok"] and r["existed"]).is_true()
	assert_bool(saves.has_save(2)).is_false()
	assert_bool(FileAccess.file_exists(saves.slot_path(2) + ".bak")).is_false()
	r = saves.load_slot(2)
	assert_bool(r["ok"]).is_false()
	assert_str(r["error"]).contains("empty")
	r = saves.reset_slot(2)
	assert_bool(r["ok"]).is_true()
	assert_bool(r["existed"]).is_false()
	assert_bool(saves.load_slot(0)["ok"]).is_true()
