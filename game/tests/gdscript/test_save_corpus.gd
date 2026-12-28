extends AutoworkTest
## Q-14 Blazium-native save corpus slice (Cycle 8). The 44-case Unity-era
## corpus of record stays history/candidate; these cases run in Blazium
## Autowork (AUTOTEST rung) against the live SaveGame schema v1.
## D4 pin: sanctuary IDs are preserved verbatim — never alias
## millow_shrine; sanctuary_banner_road resolution is owed at seeding.

## Pid-unique: parallel Autowork processes share user:// (suitefix-cycle3).
var PATH := "user://eclipsia_save_corpus_test_%d.json" % OS.get_process_id()


func _cleanup() -> void:
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(PATH + suffix):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(PATH + suffix))


func _write_raw(content: String) -> void:
	var f := FileAccess.open(PATH, FileAccess.WRITE)
	f.store_string(content)
	f.close()


func test_newer_schema_refused() -> void:
	var s: Dictionary = SaveGame.default_state()
	s["schema_version"] = SaveGame.SCHEMA_VERSION + 1
	assert_false(SaveGame.validate(s)["ok"])


func test_missing_schema_refused() -> void:
	assert_false(SaveGame.validate({"hp": 5.0})["ok"])


func test_v0_migration_flags_and_form() -> void:
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 0, "flags": {"flag_region_west_open": true}})
	assert_true(r["ok"])
	assert_true(r["state"]["quest_flags"]["flag_region_west_open"])
	assert_eq(r["state"]["form"], "dual_blades")


func test_hp_clamped_to_max() -> void:
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 1, "hp": 99999.0, "max_hp": 100.0})
	assert_eq(float(r["state"]["hp"]), 100.0)


func test_unknown_form_sanitised() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1, "form": "laser"})
	assert_eq(r["state"]["form"], "dual_blades")


func test_non_bool_flags_dropped() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1,
		"quest_flags": {"good": true, "bad": "yes"}})
	assert_true(r["state"]["quest_flags"].has("good"))
	assert_false(r["state"]["quest_flags"].has("bad"))


func test_unknown_keys_dropped() -> void:
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 1, "cheat_gold": 9999})
	assert_false(r["state"].has("cheat_gold"))


func test_seen_dialogue_deduped_and_typed() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1,
		"seen_dialogue": ["ch1_wake", "ch1_wake", 42]})
	assert_eq((r["state"]["seen_dialogue"] as Array).size(), 1)


func test_quest_complete_implies_deliveries() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1, "quests": {
		SaveGame.QUEST_ID_SECOND_BOWL: {"state": "complete"}}})
	var q: Dictionary = r["state"]["quests"][SaveGame.QUEST_ID_SECOND_BOWL]
	assert_true(q["cart_home"])
	assert_true(q["delivered_millow"])
	assert_true(q["delivered_ford"])


func test_quest_bad_state_and_pot_sanitised() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1, "quests": {
		SaveGame.QUEST_ID_SECOND_BOWL: {"state": "bogus", "pot": "moon",
			"objective_index": 99}}})
	var q: Dictionary = r["state"]["quests"][SaveGame.QUEST_ID_SECOND_BOWL]
	assert_eq(q["state"], "not_offered")
	assert_eq(q["pot"], "kitchen")
	# objective_index is derived (either-order deliveries), stored 99 ignored.
	assert_eq(int(q["objective_index"]), 0)


func test_sanctuary_id_preserved_verbatim_d4() -> void:
	# D4: no aliasing. Whatever ID seeding decides, validate must not
	# silently rewrite it (millow_shrine is test-only, never a real node).
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 1, "sanctuary_id": "sanctuary_banner_road"})
	assert_eq(r["state"]["sanctuary_id"], "sanctuary_banner_road")


func test_empty_sanctuary_keeps_default() -> void:
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 1, "sanctuary_id": "  "})
	assert_eq(r["state"]["sanctuary_id"], "western_awakening")


func test_roundtrip_primary() -> void:
	_cleanup()
	var s: Dictionary = SaveGame.default_state()
	s["hp"] = 42.0
	assert_true(SaveGame.save_state(s, PATH)["ok"])
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_eq(loaded["source"], "primary")
	assert_eq(float(loaded["state"]["hp"]), 42.0)
	_cleanup()


func test_corrupt_primary_falls_back_to_backup() -> void:
	_cleanup()
	var s: Dictionary = SaveGame.default_state()
	s["hp"] = 42.0
	SaveGame.save_state(s, PATH)
	s["hp"] = 77.0
	SaveGame.save_state(s, PATH) # .bak now holds hp=42
	_write_raw("{ truncated")
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_eq(loaded["source"], "backup")
	assert_true(loaded["recovered"])
	assert_eq(float(loaded["state"]["hp"]), 42.0)
	_cleanup()


func test_both_corrupt_yields_default_not_ok() -> void:
	_cleanup()
	_write_raw("not json")
	var f := FileAccess.open(PATH + ".bak", FileAccess.WRITE)
	f.store_string("also not json")
	f.close()
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_eq(loaded["source"], "default")
	assert_false(loaded["ok"])
	_cleanup()


func test_no_save_yields_default() -> void:
	_cleanup()
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_eq(loaded["source"], "default")
	assert_false(loaded["ok"])


func test_self_test_green() -> void:
	var r: Dictionary = SaveGame.self_test()
	assert_true(r["ok"])
	assert_true(int(r["checks"]) >= 10)


# Q-14 stale-pin guards: if any of these change, the corpus (and the
# dialogue data / Main flag readers) must be updated in the same
# change — these asserts fail loudly instead of drifting silently.
func test_q14_pins_schema_and_flag_ids() -> void:
	assert_eq(SaveGame.SCHEMA_VERSION, 1)
	assert_eq(SaveGame.FLAG_FIRST_MEAL_DONE, "flag_first_meal_done")
	assert_eq(SaveGame.FLAG_REGION_WEST_OPEN, "flag_region_west_open")
	assert_eq(SaveGame.FLAG_DAWNBRAND_RESONANCE_DONE,
		"flag_dawnbrand_resonance_done")
	assert_eq(SaveGame.default_state()["sanctuary_id"], "western_awakening")
	assert_eq(SaveGame.default_state()["form"], "dual_blades")


func test_corpus_root_array_and_null_fields() -> void:
	assert_false(SaveGame.validate([1, 2])["ok"])
	assert_false(SaveGame.validate(null)["ok"])
	var r: Dictionary = SaveGame.validate({"schema_version": 1,
		"hp": null, "quest_flags": null, "quests": null,
		"seen_dialogue": null, "discovered_sanctuaries": null,
		"world_deltas": null})
	assert_true(r["ok"])
	assert_eq(float(r["state"]["hp"]), 100.0)
	assert_true((r["state"]["quest_flags"] as Dictionary).is_empty())


func test_corpus_fractional_and_string_schema_refused() -> void:
	assert_false(SaveGame.validate({"schema_version": 1.5})["ok"])
	assert_false(SaveGame.validate({"schema_version": "1"})["ok"])
	assert_false(SaveGame.validate({"schema_version": true})["ok"])


func test_corpus_corrupt_primary_types_fall_back_to_backup() -> void:
	_cleanup()
	var s: Dictionary = SaveGame.default_state()
	s["hp"] = 42.0
	SaveGame.save_state(s, PATH)
	s["hp"] = 77.0
	SaveGame.save_state(s, PATH)
	_write_raw("[\"valid json, wrong shape\"]")
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_eq(loaded["source"], "backup")
	assert_eq(float(loaded["state"]["hp"]), 42.0)
	_cleanup()
