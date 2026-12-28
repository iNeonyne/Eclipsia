extends AutoworkTest
## Quest/dialogue/combat data-completeness lane (2026-12-28):
## once-only main/side beats, Second Bowl gate hardening, story
## unlock derivation, dialogue fail-closed playback + skip guard,
## sanctuary fail-closed services, remnant pre-tree boss stats.


func _open_state() -> Dictionary:
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	return s


func test_boss_intro_is_once_only() -> void:
	# ch1_boss_intro sets no flag of its own; the seen list must
	# stop its gate re-opening on every arena entry pre-defeat.
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_elyra_named": true}
	assert_true(bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_boss_intro")["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_boss_intro", false)["ok"]))
	var gate := SecondBowlQuest.can_start_main_sequence(s, "ch1_boss_intro")
	assert_false(bool(gate["ok"]))
	assert_eq(String(gate["reason"]), "already_seen")
	# Idempotent finish replay still succeeds as a no-op.
	var replay := SecondBowlQuest.on_dialogue_finished(
		s, "ch1_boss_intro", false)
	assert_true(bool(replay["ok"]))
	assert_eq(String(replay["reason"]), "already_done")


func test_delivery_and_cart_scenes_are_once_only() -> void:
	var s := _open_state()
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	assert_true(bool(SecondBowlQuest.take_pot(s)["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_millow", false)["ok"]))
	# Pot still carried on to the ford: fed door must not replay.
	var gate := SecondBowlQuest.can_start_sequence(s, "sq_second_bowl_millow")
	assert_false(bool(gate["ok"]))
	assert_eq(String(gate["reason"]), "already_delivered")
	assert_true(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_ford")["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_ford", false)["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_cart", false)["ok"]))
	gate = SecondBowlQuest.can_start_sequence(s, "sq_second_bowl_cart")
	assert_false(bool(gate["ok"]))
	assert_eq(String(gate["reason"]), "cart_already_home")


func test_second_bowl_gate_hardening() -> void:
	# Raw abandoned state before meal/west-open cannot reaccept.
	var s := SaveGame.default_state()
	var q: Dictionary = SecondBowlQuest.quest(s).duplicate()
	q["state"] = "abandoned"
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	assert_false(bool(SecondBowlQuest.reaccept(s)["ok"]))
	assert_eq(SecondBowlQuest.select_reaccept_line(s),
		"dlg_sq_west_second_bowl_reaccept_00")
	# Selector refuses states with no reaccept line.
	q["state"] = "complete"
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	assert_eq(SecondBowlQuest.select_reaccept_line(s), "")
	# Choice sets: only objective_index 0 is authored.
	var open := _open_state()
	assert_false(bool(SecondBowlQuest.apply_choice_sets(open,
		{"quest_state": "active", "objective_index": 3})["ok"]))
	assert_eq(String(SecondBowlQuest.quest(open).get("state", "")),
		"not_offered")
	assert_true(bool(SecondBowlQuest.apply_choice_sets(open,
		{"quest_state": "active", "objective_index": 0})["ok"]))
	# Retirement: pot state persists untouched in ch2+.
	assert_true(bool(SecondBowlQuest.take_pot(open)["ok"]))
	open["chapter"] = 2
	assert_false(bool(SecondBowlQuest.return_pot(open)["ok"]))
	assert_eq(String(SecondBowlQuest.quest(open).get("pot", "")), "carried")


func test_barks_require_opens_after_flags() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	var barks: Array = dlg.side_quest_data().get("barks", [])
	assert_eq(barks.size(), 8)
	for bark_v: Variant in barks:
		var req: Array = (bark_v as Dictionary).get("requires_flags", [])
		assert_true(req.has("flag_first_meal_done"), str(bark_v))
		assert_true(req.has("flag_region_west_open"), str(bark_v))
	# Raw active quest before the meal: no barks leak.
	var s := SaveGame.default_state()
	var q: Dictionary = SecondBowlQuest.quest(s).duplicate()
	q["state"] = "active"
	q["pot"] = "carried"
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	assert_true(SecondBowlQuest.eligible_barks(s, barks).is_empty())
	dlg.free()


func test_story_unlock_derivation() -> void:
	var s := SaveGame.default_state()
	# Spawn: Dual only, Dawnbrand locked until resonance.
	assert_true(SecondBowlQuest.can_use_form(s, "dual_blades"))
	assert_false(SecondBowlQuest.can_use_form(s, "sword"))
	assert_false(SecondBowlQuest.can_use_form(s, "scythe"))
	assert_false(SecondBowlQuest.can_use_skill(s, "dual_blades", 0))
	assert_false(SecondBowlQuest.can_use_ultimate(s))
	s["quest_flags"] = {"flag_dawnbrand_resonance_done": true}
	assert_true(SecondBowlQuest.can_use_skill(s, "dual_blades", 0))
	# S2/S3 milestones are not in save state: locked, not invented.
	assert_false(SecondBowlQuest.can_use_skill(s, "dual_blades", 1))
	s["chapter"] = 2
	assert_true(SecondBowlQuest.can_use_form(s, "sword"))
	assert_true(SecondBowlQuest.can_use_skill(s, "sword", 0))
	assert_false(SecondBowlQuest.can_use_form(s, "scythe"))
	s["chapter"] = 4
	assert_true(SecondBowlQuest.can_use_form(s, "scythe"))
	assert_false(SecondBowlQuest.can_use_ultimate(s))
	s["chapter"] = 8
	assert_true(SecondBowlQuest.can_use_ultimate(s))
	assert_false(SecondBowlQuest.can_use_form(s, "not_a_form"))
	assert_false(SecondBowlQuest.can_use_skill(s, "sword", 3))


func test_dialogue_fail_closed_and_skip_guard() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	assert_true(bool(dlg.validate_data()["ok"]),
		str(dlg.validate_data()["failures"]))
	# Unknown start line refuses instead of replaying from line 1.
	assert_false(dlg.start_sequence("ch1_wake", "no_such_line"))
	assert_false(dlg.is_active())
	# First-viewing skip guard (opt-in): unseen cannot skip,
	# seen can; default unguarded behaviour unchanged.
	dlg.first_viewing_skip_guard = true
	assert_true(dlg.start_sequence("ch1_wake"))
	assert_false(dlg.can_skip_current())
	dlg.skip()
	assert_true(dlg.is_active(), "guarded skip refused")
	dlg.set_seen_sequences(["ch1_wake"])
	assert_true(dlg.can_skip_current())
	dlg.skip()
	assert_false(dlg.is_active())
	dlg.first_viewing_skip_guard = false
	assert_true(dlg.start_sequence("ch1_first_fight"))
	assert_true(dlg.can_skip_current())
	dlg.skip()
	assert_false(dlg.is_active())
	dlg.free()


func test_sanctuary_services_fail_closed() -> void:
	assert_true(Sanctuary.services_for(&"not_a_kind").is_empty())
	assert_false(Sanctuary.is_service_allowed(&"not_a_kind", "fast_travel"))
	assert_eq(Sanctuary.services_for(Sanctuary.KIND_SHRINE),
		Sanctuary.SHRINE_SERVICES)
	assert_false(Sanctuary.is_service_allowed(
		Sanctuary.KIND_SHRINE, "fast_travel"))
	assert_false(Sanctuary.is_service_allowed(
		Sanctuary.KIND_SHRINE, "respawn_anchor"))
	var shrine := Sanctuary.new()
	shrine.node_kind = Sanctuary.KIND_SHRINE
	assert_false(shrine.mark_discovered())
	assert_false(shrine.can_use_service("rest_heal"))
	assert_true(shrine.can_use_service("examine"))
	assert_false(bool(shrine.rest()["ok"]))
	shrine.free()


func test_remnant_pre_tree_boss_stats_and_revive() -> void:
	var boss := CorruptedRemnant.new()
	boss.is_boss = true
	# Damage before entering the tree uses boss HP, not normal HP.
	assert_true(boss.take_damage(42.0))
	assert_eq(boss.max_hp, CorruptedRemnant.BOSS_MAX_HP)
	assert_almost_eq(boss.hp, CorruptedRemnant.BOSS_MAX_HP - 42.0, 0.001)
	# Demoted revive resets to normal stats, never sticky boss.
	boss.is_boss = false
	boss.revive(Vector2(10.0, 10.0))
	assert_eq(boss.max_hp, CorruptedRemnant.MAX_HP)
	assert_eq(boss.hp, CorruptedRemnant.MAX_HP)
	assert_eq(boss.aggro_range, CorruptedRemnant.AGGRO_RANGE)
	boss.free()


func test_ch2_dialogue_gap_stays_flagged() -> void:
	var s := SaveGame.default_state()
	s["chapter"] = 2
	var verdict := Ch2CinderHaloQuest.can_start_dialogue(
		s, "enter_millow_route")
	assert_false(bool(verdict["ok"]))
	assert_eq(String(verdict["reason"]),
		"ch2_dialogue_missing_not_authorised")
	assert_false(Ch2CinderHaloQuest.dialogue_beats().is_empty())
