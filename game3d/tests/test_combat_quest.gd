extends GdUnitTestSuite
## Lane D gdUnit4: greybox combat frame data, quest/reward flags,
## dialogue-flag prerequisites, save round-trip, audio map, HUD state.
## Logic only — POCO touch/feel/listening NOT RUN, candidate != done.

const TEST_DIR := "user://test_combat_quest_gdunit"


func _run(combat: CombatGreybox, seconds: float) -> Array:
	var events: Array = []
	var steps := int(round(seconds / 0.01))
	for i in steps:
		events.append_array(combat.tick(0.01))
	return events


func test_frame_data_totals_and_red_telegraph() -> void:
	assert_float(CombatGreybox.move_total("light1")).is_equal_approx(0.40, 0.001)
	assert_float(CombatGreybox.move_total("enemy_swipe")) \
			.is_equal_approx(1.37, 0.001)
	# Telegraph lead must exceed perfect window + a human reaction beat.
	assert_float(float(CombatGreybox.FRAME_DATA["enemy_swipe"]["telegraph"])) \
			.is_greater(0.50)
	assert_bool(CombatGreybox.TELEGRAPH_COLOR == Color(1, 0, 0)).is_true()


func test_shards_only_during_attack_active() -> void:
	var combat := CombatGreybox.new({})
	assert_bool(combat.shards_visible()).is_false()  # idle: no crystals
	combat.press("atk")
	assert_bool(combat.shards_visible()).is_false()  # startup
	_run(combat, 0.12)
	assert_str(combat.phase()).is_equal("active")
	assert_bool(combat.shards_visible()).is_true()
	_run(combat, 0.15)
	assert_bool(combat.shards_visible()).is_false()  # recovery


func test_three_hit_combo_damage_and_buffer() -> void:
	var combat := CombatGreybox.new({})
	combat.press("atk")
	_run(combat, 0.30)
	assert_array(combat.press("atk")).is_equal(["buffered"])
	var events := _run(combat, 0.60)
	assert_bool("move_started:light2" in events).is_true()
	assert_int(combat.enemy_hp).is_equal(90 - 6 - 6)
	combat.press("atk")
	_run(combat, 0.60)
	assert_int(combat.enemy_hp).is_equal(90 - 6 - 6 - 10)


func test_whiff_and_heavy_stagger_break() -> void:
	var combat := CombatGreybox.new({})
	combat.enemy_in_range = false
	combat.press("atk")
	assert_bool("whiff" in _run(combat, 0.50)).is_true()
	assert_int(combat.enemy_hp).is_equal(90)
	combat.enemy_in_range = true
	for i in 3:
		combat.press("heavy")
		_run(combat, 0.90)
	assert_bool(combat.enemy_broken_t > 0.0).is_true()
	var hp_before := combat.enemy_hp
	combat.press("atk")
	_run(combat, 0.50)
	assert_int(hp_before - combat.enemy_hp).is_equal(9)  # 6 x 1.5 broken


func test_telegraph_then_hurt_and_dodge_iframes() -> void:
	var combat := CombatGreybox.new({})
	assert_array(combat.enemy_attack()).is_equal(["telegraph_started"])
	assert_bool(combat.telegraph_active()).is_true()
	_run(combat, 0.60)
	assert_int(combat.player_hp).is_equal(60)  # telegraph never harms
	var events := _run(combat, 0.30)
	assert_bool("player_hurt:12" in events).is_true()
	assert_int(combat.player_hp).is_equal(48)
	_run(combat, 0.60)
	combat.enemy_attack()
	_run(combat, 0.55)
	combat.press("dodge")
	events = _run(combat, 0.40)
	assert_bool("dodged" in events or "perfect_dodge" in events).is_true()
	assert_int(combat.player_hp).is_equal(48)


func test_rewards_gate_shard_dash_and_parry_counter() -> void:
	var flags := {}
	var combat := CombatGreybox.new(flags)
	assert_array(combat.press("shard_dash")) \
			.is_equal(["rejected:reward_locked:shard_dash"])
	# Guard without Halo Parry: blocks, no counter window.
	combat.enemy_attack()
	_run(combat, 0.60)
	combat.press("guard")
	var events := _run(combat, 0.30)
	assert_bool("blocked" in events).is_true()
	assert_float(combat.counter_window_t).is_equal(0.0)
	_run(combat, 1.0)
	# With both rewards: dash works, perfect parry opens counter.
	var quest := QuestState.new(flags)
	assert_bool(quest.grant_reward("shard_dash")).is_true()
	assert_bool(quest.grant_reward("halo_parry")).is_true()
	assert_array(combat.press("shard_dash")) \
			.is_equal(["move_started:shard_dash"])
	_run(combat, 0.60)
	combat.enemy_attack()
	_run(combat, 0.67)
	combat.press("guard")
	events = _run(combat, 0.20)
	assert_bool("perfect_parry" in events).is_true()
	assert_bool(combat.counter_window_t > 0.0).is_true()


func test_exactly_two_rewards_no_tree() -> void:
	var quest := QuestState.new({})
	assert_int(QuestState.REWARDS.size()).is_equal(2)
	assert_bool(quest.grant_reward("skill_points")).is_false()
	assert_bool(quest.grant_reward("third_reward")).is_false()
	assert_bool(quest.grant_reward("shard_dash")).is_true()
	assert_bool(quest.grant_reward("shard_dash")).is_false()  # idempotent
	assert_int(quest.reward_count()).is_equal(1)
	assert_int(int(quest.flags["reward_count"])).is_equal(1)


func test_quest_flow_dialogue_prereqs_and_objective() -> void:
	var flags := {}
	var quest := QuestState.new(flags)
	assert_str(quest.quest_state("main_ford")).is_equal("locked")
	assert_bool(quest.start_quest("main_ford")).is_false()
	assert_bool(quest.start_quest("bogus")).is_false()
	# DialogueState writes this allowlisted flag in the real flow.
	flags["met_alba"] = "Go in"
	assert_str(quest.quest_state("main_ford")).is_equal("available")
	assert_bool(quest.start_quest("main_ford")).is_true()
	assert_str(quest.objective_text()).is_equal("Cross the west ford")
	assert_bool(quest.mark_ready("main_ford")).is_true()
	assert_bool(quest.complete_quest("main_ford")).is_true()
	assert_bool(quest.complete_quest("main_ford")).is_true()  # idempotent
	assert_str(quest.quest_state("main_remnant")).is_equal("available")
	# Optional side quest never gates the main chain.
	assert_str(quest.quest_state("side_well_ribbon")).is_equal("locked")


func test_quest_reward_flags_survive_save_roundtrip() -> void:
	var flags := {"met_alba": "Go in", "read_signpost": "Head to the market"}
	var quest := QuestState.new(flags)
	quest.start_quest("main_ford")
	quest.complete_quest("main_ford")
	quest.grant_reward("shard_dash")
	quest.grant_reward("halo_parry")
	var saves := SaveSystem.new(TEST_DIR)
	saves.reset_slot(0)
	var r := saves.save_slot(0, SaveSystem.make_state(
			Vector3(1, 0, 2), 0.5, flags, "briarford_demo", 300))
	assert_bool(r["ok"]).is_true()
	r = saves.load_slot(0)
	assert_bool(r["ok"]).is_true()
	var loaded: Dictionary = r["data"]["flags"]
	var quest2 := QuestState.new(loaded)
	assert_str(quest2.quest_state("main_ford")).is_equal("complete")
	assert_int(quest2.reward_count()).is_equal(2)
	var combat := CombatGreybox.new(loaded)
	assert_array(combat.press("shard_dash")) \
			.is_equal(["move_started:shard_dash"])
	saves.reset_slot(0)


func test_audio_map_known_and_unknown_events() -> void:
	assert_str(CombatAudioMap.sfx_for("telegraph_started")) \
			.is_equal("sfx_enemy_frontline_telegraph")
	assert_str(CombatAudioMap.sfx_for("hit:6")).is_equal("hit")
	assert_str(CombatAudioMap.sfx_for("move_started:dodge")).is_equal("dash")
	assert_str(CombatAudioMap.sfx_for("nonsense")).is_equal("")
	assert_str(CombatAudioMap.music_for("field_fight")).is_equal("combat")
	assert_str(CombatAudioMap.music_for("remnant_boss")).is_equal("boss")
	assert_str(CombatAudioMap.music_for("hearth")).is_equal("sanctuary")
	assert_str(CombatAudioMap.music_for("???")).is_equal("")


func test_hud_builds_buttons_and_reflects_telegraph() -> void:
	var hud := CombatHud.new()
	add_child(hud)
	await get_tree().process_frame
	assert_int(hud.buttons.size()).is_equal(4)
	for key in hud.buttons:
		var b: Button = hud.buttons[key]
		assert_bool(b.custom_minimum_size.x >= 64.0).is_true()
	var seen: Array[String] = []
	hud.atk_pressed.connect(func() -> void: seen.append("atk"))
	(hud.buttons["ATK"] as Button).pressed.emit()
	assert_array(seen).is_equal(["atk"])
	var flags := {"met_alba": "Go in"}
	var quest := QuestState.new(flags)
	quest.start_quest("main_ford")
	var combat := CombatGreybox.new(flags)
	combat.enemy_attack()
	hud.update_from(combat, quest)
	assert_str(hud._status.text).contains("TELEGRAPH")
	assert_str(hud._objective.text).is_equal("Cross the west ford")
	# Immersive HUD: enemy plate contextual, status banner labelled.
	assert_bool(hud._enemy_plate.visible).is_true()
	assert_bool(hud._status_plate.visible).is_true()
	combat.reset_encounter()
	hud.update_from(combat, quest)
	assert_bool(hud._enemy_plate.visible).is_false()
	assert_bool(hud._status_plate.visible).is_false()
	hud.queue_free()


func test_enemy_whiff_out_of_range_no_damage_no_perfect_slow() -> void:
	var combat := CombatGreybox.new({})
	combat.enemy_can_hit = false  # player outside the swipe sector
	combat.enemy_attack()
	_run(combat, 0.60)
	combat.press("dodge")  # would be a perfect dodge if it could connect
	var events := _run(combat, 0.25)
	assert_bool("enemy_whiff" in events).is_true()
	assert_bool("perfect_dodge" in events).is_false()
	assert_int(combat.player_hp).is_equal(60)
	assert_float(combat.slow_time_t).is_equal(0.0)


func test_reset_encounter_restores_and_optional_heal() -> void:
	var combat := CombatGreybox.new({})
	combat.press("atk")
	_run(combat, 0.50)
	combat.enemy_attack()
	_run(combat, 0.90)
	assert_int(combat.enemy_hp).is_equal(90 - 6)
	assert_int(combat.player_hp).is_equal(60 - 12)
	combat.enemy_stagger = 55.0
	combat.enemy_broken_t = 2.0
	combat.slow_time_t = 0.4
	combat.enemy_can_hit = false
	combat.press("atk")  # player move in flight at reset time
	combat.reset_encounter(false)
	assert_int(combat.enemy_hp).is_equal(90)
	assert_float(combat.enemy_stagger).is_equal(0.0)
	assert_float(combat.enemy_broken_t).is_equal(0.0)
	assert_str(combat.enemy_phase()).is_equal("idle")
	assert_bool(combat.enemy_can_hit).is_true()
	assert_str(combat.current_move()).is_equal("")
	assert_float(combat.slow_time_t).is_equal(0.0)
	assert_int(combat.player_hp).is_equal(48)  # heal_player=false keeps HP
	combat.reset_encounter()
	assert_int(combat.player_hp).is_equal(60)  # default heals
