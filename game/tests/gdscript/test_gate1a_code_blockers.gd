extends AutoworkTest
## Gate 1A code blockers (maker tests, independent QC owed):
## main-path telegraph token cap, unknown-sanctuary respawn fallback,
## telegraph rim readability floor, 200 ms buffer clock guard,
## 3-form/9-skill scope, quest-chain data completeness, placeholder
## inventory presence. Persist off: no real save touched.

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	main.boot_front_end = false
	add_child(main)
	main._ready()
	main._bind_hud()
	_main = main
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


## Same-tick windup starts in main must respect the 3-token budget
## (major bruiser = 2): before the fix the counter never incremented,
## so every aggroed enemy could start a telegraph on one tick.
func test_main_telegraph_token_cap_same_tick() -> void:
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	_main.player.global_position = Vector3.ZERO
	_main.player.hp = Combat3DPlayerProto.MAX_HP
	var staged := 0
	for entry: Dictionary in _main.region_enemies:
		var enemy: Combat3DRemnantDummy = entry["node"]
		if staged < 6:
			# 3 majors (token 2) + 3 minors (token 1), all in range.
			enemy.configure("bruiser" if staged < 3 else "frontline")
			enemy.global_position = Vector3(1.0, 0.0, float(staged) * 0.1)
			entry["home"] = enemy.global_position
			entry["aggro_radius"] = 30.0
			entry["leash_radius"] = 40.0
			staged += 1
		else:
			enemy.global_position = Vector3(200.0, 0.0, 200.0)
			entry["home"] = enemy.global_position
		entry["cooldown"] = 0.0
		entry["telegraph_left"] = 0.0
	assert_eq(staged, 6)
	for tick in 4:
		# 0.31 s steps: grant spacing (0.3 s) expires between ticks,
		# so later ticks may grant more — cap must still hold.
		_main._tick_enemy(0.31 if tick > 0 else 1.0 / 60.0)
		var active := 0
		for entry: Dictionary in _main.region_enemies:
			if float(entry["telegraph_left"]) > 0.0:
				active += 1
				if tick == 0:
					assert_true(float(entry["telegraph_left"]) >= 0.45,
							"windup floor 0.45 s at grant")
		assert_true(active <= RegionAuthoring.MAX_TELEGRAPHS,
				"active telegraphs %d <= 3 (tick %d)" % [active, tick])
		assert_true(_main._telegraph_tokens_used()
				<= RegionAuthoring.MAX_TELEGRAPHS,
				"tokens %d <= 3 (tick %d)"
				% [_main._telegraph_tokens_used(), tick])
	assert_true(_main._telegraph_tokens_used() > 0,
			"telegraphs actually started (test is not vacuous)")
	_free_main()


## Unknown/stale sanctuary anchor: respawn must fall back to a known
## sanctuary, never heal in place where Elyra died.
func test_respawn_unknown_sanctuary_falls_back() -> void:
	var state := SaveGame.default_state()
	state["sanctuary_id"] = "sanctuary_banner_road"
	state["discovered_sanctuaries"] = ["sanctuary_banner_road", "briarford"]
	state["hp"] = 0.0
	var r := SaveGame.respawn_at_sanctuary(state, "corrupted_remnant",
			["western_shrine", "briarford", "western_awakening"])
	assert_true(bool(r["ok"]))
	assert_true(bool(r["sanctuary_fallback"]))
	assert_eq(String(r["original_sanctuary_id"]), "sanctuary_banner_road")
	assert_eq(String(r["sanctuary_id"]), "western_shrine")
	assert_eq(String(state["sanctuary_id"]), "western_shrine",
			"state re-anchored, next death wakes at a real sanctuary")
	assert_false((state["discovered_sanctuaries"] as Array)
			.has("sanctuary_banner_road"),
			"unknown id dropped from discovered set")
	assert_true((state["discovered_sanctuaries"] as Array)
			.has("western_shrine"))
	assert_eq(float(state["hp"]), float(state["max_hp"]))
	# Known anchor: no fallback, anchor preserved.
	var known := SaveGame.default_state()
	known["sanctuary_id"] = "briarford"
	var r2 := SaveGame.respawn_at_sanctuary(known, "fall",
			["western_shrine", "briarford", "western_awakening"])
	assert_false(bool(r2["sanctuary_fallback"]))
	assert_eq(String(r2["sanctuary_id"]), "briarford")


func test_main_death_unknown_sanctuary_teleports_to_fallback() -> void:
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "sanctuary_banner_road"
	state["discovered_sanctuaries"] = ["sanctuary_banner_road"]
	_main.player.global_position = Vector3(9.0, 1.0, 9.0)
	_main.player.hp = 5.0
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(50.0))
	assert_true(bool(_main.last_respawn.get("ok", false)))
	assert_true(bool(_main.last_respawn.get("sanctuary_fallback", false)))
	assert_true(_main.player.global_position.distance_to(
			Vector3(-15.0, 2.2, -10.6)) < 0.01,
			"wakes at western_shrine fallback, not at death spot")
	_free_main()


## Rim stroke floor for phone-size readability; drawn extent still
## never exceeds strike extent, incl. thin ring safe-centre case.
func test_telegraph_marker_rim_floor_and_extent() -> void:
	assert_true(TelegraphMarker3D.rim_thickness(1.4) >= 0.10)
	assert_true(TelegraphMarker3D.rim_thickness(3.0)
			> TelegraphMarker3D.rim_thickness(1.4))
	var marker := TelegraphMarker3D.new()
	add_child(marker)
	marker.configure(TelegraphMarker3D.Shape.RING, 1.4, 1.0, 70.0, 0.95)
	for mi in [marker._fill, marker._edge]:
		var verts: PackedVector3Array = \
				mi.mesh.surface_get_arrays(0)[Mesh.ARRAY_VERTEX]
		for v in verts:
			assert_true(Vector2(v.x, v.z).length() <= 1.401,
					"ring rim never overdraws strike radius")
	marker.free()


func test_input_buffer_200ms_and_clock_guard() -> void:
	var buffer := Combat3DInputBuffer.new()
	buffer.push(&"attack", 1000)
	assert_true(buffer.has(&"attack", 1200), "exactly 200 ms still valid")
	assert_false(buffer.has(&"attack", 1201), "201 ms expired")
	buffer.push(&"dash", 5000)
	assert_false(buffer.consume(&"dash", 4000),
			"future-stamped press never valid")
	assert_false(buffer.has(&"dash", 5000),
			"future-stamped press dropped, not held")


## Combat scope: 3 forms / 9 skills / 12 shards / ult floor 1 HP.
func test_combat_scope_three_forms_nine_skills() -> void:
	assert_eq(Combat3DFormKit.FORM_NAMES.size(), 3)
	var ids := {}
	for form in 3:
		assert_eq(Combat3DFormKit.allocation_sum(form), 12,
				"shard allocation sums to 12")
		for slot in 3:
			var skill := Combat3DFormKit.skill(form, slot)
			assert_false(skill.is_empty())
			ids[String(skill["id"])] = true
	assert_eq(ids.size(), 9, "9 unique proto skill ids")
	assert_eq(ShardForms.FORMS.size(), 3)
	var canon_ids := {}
	for form_data: Dictionary in ShardForms.FORMS:
		assert_eq((form_data["skills"] as Array).size(), 3)
		for skill: Dictionary in form_data["skills"]:
			canon_ids[String(skill["id"])] = true
	assert_eq(canon_ids.size(), 9, "9 unique canon skill ids")
	assert_true(canon_ids.has("dawnbrand_arc"),
			"save-pinned dawnbrand_arc is the canon Dual S1 id")
	assert_eq(ShardForms.hp_after_ultimate(5.0, 100.0), 1.0,
			"ultimate self-damage floors at 1 HP")
	assert_eq(SaveGame.MAX_SLOTS, 3)


## Quest chain data completeness: main chain links requires->sets in
## order, every sequence exists in dialogue data, objective flags in
## main follow the same order. Early-kill boss restage is pinned by
## the naming finish reviving the ford dummy as boss.
func test_quest_chain_data_completeness() -> void:
	var triggers: Dictionary = JSON.parse_string(
			FileAccess.get_file_as_string(
					"res://data/dialogue/triggers_ch1.json"))
	var by_id := {}
	for seq: Dictionary in triggers["sequences"]:
		by_id[String(seq["sequence_id"])] = seq
	var chain := ["ch1_wake", "ch1_first_fight", "ch1_found",
			"ch1_sanctuary", "ch1_naming", "ch1_boss_outro",
			"ch1_briarford", "ch1_close"]
	var dialogue_text := FileAccess.get_file_as_string(
			"res://data/dialogue_ch1_main.json")
	var available := {}
	for seq_id in chain:
		assert_true(by_id.has(seq_id), "trigger exists: " + seq_id)
		assert_true(dialogue_text.contains(seq_id),
				"dialogue exists: " + seq_id)
		for req: String in by_id[seq_id].get("requires_flags", []):
			assert_true(available.has(req),
					"%s requires %s set earlier in chain" % [seq_id, req])
		for flag: String in by_id[seq_id].get("sets_on_finish", []):
			available[flag] = true
	assert_true(available.has("flag_first_meal_done"))
	assert_true(available.has("flag_region_west_open"))
	assert_true(available.has("flag_ch1_close_done"))


func test_boss_restages_at_naming_after_early_kill() -> void:
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	# Ford dummy killed before naming: outro gate refuses, but naming
	# must restage it as a live boss or the chain soft-locks.
	_main._dummy.hp = 0.0
	_main._dummy.alive = false
	var state: Dictionary = _main.save.get("state")
	state["quest_flags"] = {
		"flag_ch1_wake_done": true,
		"flag_ch1_first_fight_done": true,
		"flag_ch1_found_done": true,
		"flag_dawnbrand_resonance_done": true,
	}
	_main._on_dialogue_finished("ch1_naming", false)
	assert_true(_main._flag("flag_elyra_named"))
	assert_true(_main._dummy.is_boss and _main._dummy.alive,
			"boss restaged live at naming after early kill")
	assert_true(_main._dummy.hp > 0.0)
	_free_main()


## Placeholder inventory exists, lists every PH-CODE entry, and the
## code files it names are real (inventory cannot drift silently).
func test_placeholder_inventory_present() -> void:
	var path := "res://docs/GATE1A-CODE-INVENTORY.md"
	assert_true(FileAccess.file_exists(path))
	var text := FileAccess.get_file_as_string(path)
	for i in range(1, 11):
		assert_true(text.contains("PH-CODE-%02d" % i),
				"inventory lists PH-CODE-%02d" % i)
	for ref in ["scripts/combat3d/player_proto.gd",
			"scripts/combat3d/remnant_dummy.gd",
			"scripts/shard_forms.gd", "scripts/save_game.gd"]:
		assert_true(text.contains(ref), "inventory names " + ref)
		assert_true(FileAccess.file_exists("res://" + ref), ref)
	assert_true(text.contains("3 forms / 9 skills"))
	assert_true(text.contains("NOT RUN"),
			"inventory keeps unrun gates honest")
