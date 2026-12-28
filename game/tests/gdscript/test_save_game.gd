extends AutoworkTest
## Blazium Autowork unit tests — save schema validation / corrupt fallback.

const PATH := "user://eclipsia_save_game_test.json"


func _cleanup() -> void:
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(PATH + suffix):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(PATH + suffix))


func test_default_state_valid() -> void:
	var r: Dictionary = SaveGame.validate(SaveGame.default_state())
	assert_true(r["ok"])
	assert_eq(r["state"]["chapter"], 1)
	assert_eq(r["state"]["form"], "dual_blades")


func test_corrupt_non_dict_rejected_with_default() -> void:
	var r: Dictionary = SaveGame.validate("garbage")
	assert_false(r["ok"])
	assert_eq(r["state"]["schema_version"], SaveGame.SCHEMA_VERSION)


func test_second_bowl_quest_present() -> void:
	var s: Dictionary = SaveGame.default_state()
	assert_has(s["quests"], SaveGame.QUEST_ID_SECOND_BOWL)
	assert_eq(s["quests"][SaveGame.QUEST_ID_SECOND_BOWL]["state"], "not_offered")


func test_ch1_flag_trio_persists_through_file() -> void:
	_cleanup()
	var s: Dictionary = SaveGame.default_state()
	s["quest_flags"] = {SaveGame.FLAG_FIRST_MEAL_DONE: true,
		SaveGame.FLAG_REGION_WEST_OPEN: true,
		SaveGame.FLAG_DAWNBRAND_RESONANCE_DONE: true}
	assert_true(SaveGame.save_state(s, PATH)["ok"])
	var flags: Dictionary = SaveGame.load_state(PATH)["state"]["quest_flags"]
	assert_true(flags[SaveGame.FLAG_FIRST_MEAL_DONE])
	assert_true(flags[SaveGame.FLAG_REGION_WEST_OPEN])
	assert_true(flags[SaveGame.FLAG_DAWNBRAND_RESONANCE_DONE])
	_cleanup()


func test_discovered_sanctuaries_persist_and_respawn_invariant() -> void:
	_cleanup()
	var save := SaveGame.new()
	save.set_respawn_sanctuary("briarford", Vector2(2920.0, 696.0))
	assert_true(save.is_sanctuary_discovered("briarford"))
	assert_true(save.discover_sanctuary("western_shrine"))
	assert_false(save.discover_sanctuary("western_shrine")) # once-only
	assert_true(save.save_now(PATH)["ok"])
	var loaded: Dictionary = SaveGame.load_state(PATH)["state"]
	assert_eq(loaded["sanctuary_id"], "briarford")
	assert_eq((loaded["discovered_sanctuaries"] as Array).size(), 2)
	assert_true((loaded["discovered_sanctuaries"] as Array).has("briarford"))
	save.free()
	_cleanup()


func test_legacy_save_without_discovered_key_seeds_respawn() -> void:
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 1, "sanctuary_id": "briarford"})
	assert_eq(r["state"]["discovered_sanctuaries"], ["briarford"])


func test_fresh_default_has_no_discovered_sanctuary() -> void:
	var r: Dictionary = SaveGame.validate(SaveGame.default_state())
	assert_true((r["state"]["discovered_sanctuaries"] as Array).is_empty())


func test_world_deltas_persist_bounded_and_sanitised() -> void:
	var save := SaveGame.new()
	assert_true(save.set_world_delta("cell_1_0", {"cleansed": true}))
	assert_eq(save.get_world_delta("cell_1_0")["cleansed"], true)
	var r: Dictionary = SaveGame.validate({"schema_version": 1,
		"world_deltas": {"ok": {"n": 1}, "bad": "nope", "": {"n": 2}}})
	assert_true(r["state"]["world_deltas"].has("ok"))
	assert_false(r["state"]["world_deltas"].has("bad"))
	save.free()


func test_hostile_types_sanitise_never_crash() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1,
		"hp": {"x": 1}, "max_hp": "lots", "chapter": [3],
		"sanctuary_id": 42, "sanctuary_pos": ["a", null],
		"form": ["sword"], "playtime_sec": "forever",
		"quests": {SaveGame.QUEST_ID_SECOND_BOWL: {"state": "active",
			"delivered_millow": "false", "pot": 7}}})
	assert_true(r["ok"])
	assert_eq(float(r["state"]["hp"]), 100.0)
	assert_eq(r["state"]["sanctuary_id"], "western_awakening")
	var q: Dictionary = r["state"]["quests"][SaveGame.QUEST_ID_SECOND_BOWL]
	assert_false(q["delivered_millow"]) # bool("false") trap
	assert_eq(q["pot"], "kitchen")


func test_unknown_quest_preserved_not_mangled() -> void:
	var r: Dictionary = SaveGame.validate({"schema_version": 1, "quests": {
		"sq_future": {"state": "active", "custom": 3}}})
	assert_eq(r["state"]["quests"]["sq_future"]["custom"], 3)
	assert_has(r["state"]["quests"], SaveGame.QUEST_ID_SECOND_BOWL)


func test_sanctuary_fast_travel_pure_logic() -> void:
	var ordered := ["western_shrine", "briarford"]
	var discovered := ["western_shrine", "briarford"]
	assert_true(Sanctuary.can_fast_travel_to("briarford", "western_shrine", discovered))
	assert_false(Sanctuary.can_fast_travel_to("western_shrine", "western_shrine", discovered))
	assert_false(Sanctuary.can_fast_travel_to("briarford", "western_shrine", ["western_shrine"]))
	assert_eq(Sanctuary.next_fast_travel_target(ordered, "western_shrine", discovered), "briarford")
	assert_eq(Sanctuary.next_fast_travel_target(ordered, "briarford", discovered), "western_shrine")
	assert_eq(Sanctuary.next_fast_travel_target(ordered, "western_shrine", ["western_shrine"]), "")
	assert_eq(Sanctuary.next_fast_travel_target([], "western_shrine", discovered), "")


func test_chapter_strict_integer_never_truncates() -> void:
	# 1.9 is corrupt: must not truncate to 1 and pass as valid ch1.
	var r: Dictionary = SaveGame.validate(
		{"schema_version": 1, "chapter": 1.9})
	assert_eq(r["state"]["chapter"], 1)
	assert_false((r["errors"] as Array).is_empty())
	r = SaveGame.validate({"schema_version": 1, "chapter": 2.9})
	assert_eq(r["state"]["chapter"], 1) # not 2
	# Integral JSON floats and ints are fine; strings/bools are not.
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": 2.0})["state"]["chapter"], 2)
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": 3})["state"]["chapter"], 3)
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": "2"})["state"]["chapter"], 1)
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": true})["state"]["chapter"], 1)
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": INF})["state"]["chapter"], 1)
	# Integral but out of range still clamps.
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": 1000})["state"]["chapter"], 99)
	assert_eq(SaveGame.validate(
		{"schema_version": 1, "chapter": 0})["state"]["chapter"], 1)


func test_sanctuary_pos_finite_and_bounded() -> void:
	var fallback: Array = SaveGame.default_state()["sanctuary_pos"]
	for bad: Variant in [[1e308, 0.0], [0.0, -1e308], [INF, 0.0],
			[NAN, 0.0], [100001.0, 0.0], [0.0, -100001.0],
			["292", 416], [292.0], [292.0, 416.0, 1.0]]:
		var r: Dictionary = SaveGame.validate(
			{"schema_version": 1, "sanctuary_pos": bad})
		assert_eq(r["state"]["sanctuary_pos"], fallback, str(bad))
	# In-bounds positions (incl. the bound itself) survive.
	var ok: Dictionary = SaveGame.validate({"schema_version": 1,
		"sanctuary_pos": [2920.0, 696.0]})
	assert_eq(ok["state"]["sanctuary_pos"], [2920.0, 696.0])
	ok = SaveGame.validate({"schema_version": 1,
		"sanctuary_pos": [SaveGame.MAX_SANCTUARY_POS,
			-SaveGame.MAX_SANCTUARY_POS]})
	assert_eq(ok["state"]["sanctuary_pos"],
		[SaveGame.MAX_SANCTUARY_POS, -SaveGame.MAX_SANCTUARY_POS])
	# Live API refuses out-of-bounds respawn positions too.
	# Cycle2 QC-B: re-anchoring to a different sanctuary with no
	# valid pos clears sanctuary_pos instead of pairing the old
	# anchor's coordinates (the fallback) with the new id.
	var save := SaveGame.new()
	save.set_respawn_sanctuary("briarford", Vector2(1e20, 0.0))
	assert_eq(save.state["sanctuary_pos"], [],
		"old anchor pos must not follow the new sanctuary_id")
	# Explicit [] survives validate (no default resurrection).
	assert_eq(SaveGame.validate({"schema_version": 1,
		"sanctuary_id": "briarford",
		"sanctuary_pos": []})["state"]["sanctuary_pos"], [])
	save.set_respawn_sanctuary("briarford", Vector2(10.0, 20.0))
	assert_eq(save.state["sanctuary_pos"], [10.0, 20.0])
	save.free()


func test_breadth_caps_on_lists_dicts_and_plain_data() -> void:
	var many_ids: Array = []
	var many_flags := {}
	var many_quests := {}
	var many_deltas := {}
	for i in 5000:
		many_ids.append("id_%d" % i)
		many_flags["flag_%d" % i] = true
		many_quests["quest_%d" % i] = {"state": "active"}
		many_deltas["delta_%d" % i] = {"n": i}
	many_quests[SaveGame.QUEST_ID_SECOND_BOWL] = {"state": "complete"}
	var r: Dictionary = SaveGame.validate({"schema_version": 1,
		"sanctuary_id": "briarford",
		"seen_dialogue": many_ids.duplicate(),
		"journal_unlocked": many_ids.duplicate(),
		"codex_unlocked": many_ids.duplicate(),
		"discovered_sanctuaries": many_ids.duplicate(),
		"quest_flags": many_flags, "quests": many_quests,
		"world_deltas": many_deltas,
		"playtime_sec": 1e308, "saved_at_unix": 1.9})
	var s: Dictionary = r["state"]
	assert_true((s["seen_dialogue"] as Array).size()
		<= SaveGame.MAX_ID_LIST)
	assert_true((s["journal_unlocked"] as Array).size()
		<= SaveGame.MAX_ID_LIST)
	assert_true((s["codex_unlocked"] as Array).size()
		<= SaveGame.MAX_ID_LIST)
	assert_true((s["discovered_sanctuaries"] as Array).size()
		<= SaveGame.MAX_ID_LIST)
	assert_true((s["discovered_sanctuaries"] as Array).has("briarford"))
	assert_true((s["quest_flags"] as Dictionary).size()
		<= SaveGame.MAX_QUEST_FLAGS)
	assert_true((s["quests"] as Dictionary).size()
		<= SaveGame.MAX_QUESTS)
	# Breadth capping never evicts the Second Bowl quest, and its
	# completion backfill still lands within the caps.
	assert_eq(s["quests"][SaveGame.QUEST_ID_SECOND_BOWL]["state"],
		"complete")
	assert_true((s["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_COMPLETE))
	assert_true((s["codex_unlocked"] as Array).has(
		SaveGame.CODEX_SECOND_BOWL))
	assert_true((s["world_deltas"] as Dictionary).size()
		<= SaveGame.MAX_WORLD_DELTAS)
	assert_eq(float(s["playtime_sec"]), SaveGame.MAX_PLAYTIME_SEC)
	assert_eq(int(s["saved_at_unix"]), 0) # fractional: not truncated
	# Plain-data breadth: wide arrays/dicts inside a delta cap too.
	var wide := {"list": many_ids.duplicate(), "dict": many_flags}
	r = SaveGame.validate({"schema_version": 1,
		"world_deltas": {"cell_0_0": wide}})
	var delta: Dictionary = r["state"]["world_deltas"]["cell_0_0"]
	assert_true((delta["list"] as Array).size()
		<= SaveGame.MAX_PLAIN_BREADTH)
	assert_true((delta["dict"] as Dictionary).size()
		<= SaveGame.MAX_PLAIN_BREADTH)
	# Oversized ids are dropped, normal ids kept.
	r = SaveGame.validate({"schema_version": 1,
		"seen_dialogue": ["ch1_wake", "x".repeat(1000)],
		"sanctuary_id": "y".repeat(1000)})
	assert_eq(r["state"]["seen_dialogue"], ["ch1_wake"])
	assert_eq(r["state"]["sanctuary_id"], "western_awakening")
