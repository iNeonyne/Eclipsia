extends AutoworkTest
## Chapter 1 dialogue trigger coverage (logic): every main/side
## sequence has a writer trigger + rule and working flag gating.
## NOTE 2026-12-27: 2D Main integrator deleted (3D pivot); literal
## call-site coverage in the integrator is OWED again when the 3D
## integrator lands — unwired dialogue must not regress silently.
## Conditional Second Bowl bundles go through select_*_line() +
## start_line; finishes route through on_dialogue_finished.



func test_every_main_sequence_has_trigger_and_rule() -> void:
	var registry := DialogueTriggerRegistry.new()
	var main_ids := registry.main_sequence_ids()
	assert_eq(main_ids.size(), 15)
	for seq_id_v: Variant in main_ids:
		var seq_id := String(seq_id_v)
		assert_true(registry.trigger_for_sequence(seq_id) != "",
			"no trigger label for " + seq_id)
		assert_false(registry.rule_for_sequence(seq_id).is_empty(),
			"no trigger rule for " + seq_id)


func test_registry_validates_with_main_rules() -> void:
	var registry := DialogueTriggerRegistry.new()
	var result := registry.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(int((result["counts"] as Dictionary)["main_sequences"]), 15)


func test_main_chain_gating_order() -> void:
	var registry := DialogueTriggerRegistry.new()
	# Wake needs nothing; first fight needs wake; sanctuary needs found.
	assert_true(bool(registry.can_fire_main_sequence(
		"ch1_wake", [], {})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence(
		"ch1_first_fight", [], {})["ok"]))
	assert_true(bool(registry.can_fire_main_sequence("ch1_first_fight",
		["ch1_wake"], {"flag_ch1_wake_done": true})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence("ch1_sanctuary",
		[], {"flag_ch1_first_fight_done": true})["ok"]))
	assert_true(bool(registry.can_fire_main_sequence("ch1_sanctuary",
		[], {"flag_ch1_found_done": true})["ok"]))
	# Naming only after resonance; boss intro only after naming.
	assert_false(bool(registry.can_fire_main_sequence(
		"ch1_naming", [], {})["ok"]))
	assert_true(bool(registry.can_fire_main_sequence("ch1_naming", [],
		{"flag_dawnbrand_resonance_done": true})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence("ch1_boss_intro",
		[], {"flag_dawnbrand_resonance_done": true})["ok"]))
	# Meal needs boss outro; close needs meal. Once-only via seen.
	assert_false(bool(registry.can_fire_main_sequence("ch1_briarford",
		[], {"flag_remnant_boss_defeated": true})["ok"]))
	assert_true(bool(registry.can_fire_main_sequence("ch1_briarford",
		[], {"flag_remnant_boss_outro_done": true})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence("ch1_close",
		[], {"flag_remnant_boss_outro_done": true})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence("ch1_wake",
		["ch1_wake"], {})["ok"]))
	# Early variants: solo before found, escort after found/pre-meal.
	assert_true(bool(registry.can_fire_main_sequence(
		"ch1_early_millow_solo", [], {"flag_ch1_wake_done": true})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence(
		"ch1_early_millow_solo", [],
		{"flag_ch1_wake_done": true, "flag_ch1_found_done": true})["ok"]))
	assert_true(bool(registry.can_fire_main_sequence(
		"ch1_early_veywatch_escort", [],
		{"flag_ch1_found_done": true})["ok"]))
	assert_false(bool(registry.can_fire_main_sequence(
		"ch1_early_briarford_escort", [],
		{"flag_ch1_found_done": true,
			"flag_first_meal_done": true})["ok"]))


func test_sets_on_finish_chain_flags() -> void:
	var registry := DialogueTriggerRegistry.new()
	assert_true(registry.sets_on_finish("ch1_sanctuary").has(
		"flag_dawnbrand_resonance_done"))
	assert_true(registry.sets_on_finish("ch1_briarford").has(
		"flag_first_meal_done"))
	# West-open is the meal beat's own flag (trigger contract +
	# SecondBowlQuest finish applier), never a boss-outro flag.
	assert_false(registry.sets_on_finish("ch1_boss_outro").has(
		"flag_region_west_open"))
	assert_true(registry.sets_on_finish("ch1_briarford").has(
		"flag_region_west_open"))



func test_every_side_sequence_has_trigger_and_rule() -> void:
	var registry := DialogueTriggerRegistry.new()
	# Side sequences = every registered sequence that is not main.
	var main_ids := registry.main_sequence_ids()
	var side_ids: Array[String] = []
	for seq_id_v: Variant in registry.sequence_ids():
		var seq_id := String(seq_id_v)
		if not main_ids.has(seq_id):
			side_ids.append(seq_id)
	assert_eq(side_ids.size(), 12)
	for seq_id: String in side_ids:
		assert_true(registry.trigger_for_sequence(seq_id) != "",
			"no trigger label for " + seq_id)
		assert_false(registry.rule_for_sequence(seq_id).is_empty(),
			"no trigger rule for " + seq_id)



func test_registry_can_fire_side_gating_and_conditional_refusal() -> void:
	var registry := DialogueTriggerRegistry.new()
	var open_flags := {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	# Conditional bundles never fire as whole sequences, flags or not.
	for trigger: String in ["second_bowl_progress",
			"second_bowl_abandon_reaccept"]:
		var verdict := registry.can_fire(trigger,
			{"seen_dialogue": [], "flags": open_flags,
				"quest_state": "active"})
		assert_false(bool(verdict["ok"]), trigger)
		assert_eq(String(verdict["reason"]),
			"conditional_bundle_start_line_only")
	# Offer needs both flags; each alone stays locked.
	assert_false(bool(registry.can_fire("second_bowl_offer",
		{"seen_dialogue": [], "flags": {}})["ok"]))
	assert_false(bool(registry.can_fire("second_bowl_offer",
		{"seen_dialogue": [],
			"flags": {"flag_first_meal_done": true}})["ok"]))
	assert_true(bool(registry.can_fire("second_bowl_offer",
		{"seen_dialogue": [], "flags": open_flags,
			"quest_state": "not_offered"})["ok"]))
	# Quest-state gate: no re-offer while active/complete, no
	# delivery/cart/complete before accept or after completion.
	assert_false(bool(registry.can_fire("second_bowl_offer",
		{"seen_dialogue": [], "flags": open_flags,
			"quest_state": "active"})["ok"]))
	for trigger: String in ["second_bowl_millow_delivery",
			"second_bowl_ford_delivery", "second_bowl_cart_push",
			"second_bowl_complete"]:
		assert_false(bool(registry.can_fire(trigger,
			{"seen_dialogue": [], "flags": open_flags,
				"quest_state": "not_offered"})["ok"]), trigger)
		assert_true(bool(registry.can_fire(trigger,
			{"seen_dialogue": [], "flags": open_flags,
				"quest_state": "active"})["ok"]), trigger)


func test_dialogue_box_refuses_conditional_bundles_and_ledger_holds() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data())
	# Bundles are start_line only at the DialogueBox itself, not just
	# by caller discipline; single selected lines still resolve.
	for seq: String in DialogueBox.CONDITIONAL_SEQUENCES:
		assert_false(dlg.start_sequence(seq), seq)
		assert_false(dlg.is_active())
	assert_false(dlg.get_line(
		"dlg_sq_west_second_bowl_prog_00a").is_empty())
	# Ledger 2/2 across sequences + barks + journal, reward codex/
	# shared-table only, no duplicate sequence ids (validate_data).
	var result := dlg.validate_data()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(int((result["counts"] as Dictionary)["sequences"]), 27)
	# Tomas/Vey never speak in Ch.1: no such speaker anywhere.
	for seq_id_v: Variant in dlg.sequence_ids():
		for speaker_v: Variant in DialogueTriggerRegistry.new() \
				.speakers_for_sequence(String(seq_id_v)):
			assert_false(String(speaker_v) in ["tomas", "vey"],
				String(seq_id_v))
	dlg.free()


func test_side_can_fire_requires_quest_state_fail_closed() -> void:
	var registry := DialogueTriggerRegistry.new()
	var open_flags := {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	# Omitting quest_state must not bypass the quest-state gate for
	# any playable side sequence, even with both open flags set.
	for trigger: String in ["second_bowl_offer",
			"second_bowl_millow_delivery", "second_bowl_ford_delivery",
			"second_bowl_cart_push", "second_bowl_complete"]:
		var omitted := registry.can_fire(trigger,
			{"seen_dialogue": [], "flags": open_flags})
		assert_false(bool(omitted["ok"]), trigger)
		assert_eq(String(omitted["reason"]), "quest_state_required",
			trigger)
		# Empty, bogus and non-string quest_state fail closed too.
		for bad: Variant in ["", "bogus", 42, true, ["active"]]:
			var verdict := registry.can_fire(trigger,
				{"seen_dialogue": [], "flags": open_flags,
					"quest_state": bad})
			assert_false(bool(verdict["ok"]), trigger + " " + str(bad))
			assert_eq(String(verdict["reason"]),
				"quest_state_required", trigger)
	# Supplying a known quest_state still works per state.
	assert_true(bool(registry.can_fire("second_bowl_offer",
		{"seen_dialogue": [], "flags": open_flags,
			"quest_state": "offered"})["ok"]))
	assert_false(bool(registry.can_fire("second_bowl_complete",
		{"seen_dialogue": [], "flags": open_flags,
			"quest_state": "abandoned"})["ok"]))
	# Main-sequence path is unaffected: no quest_state needed.
	assert_true(bool(registry.can_fire("game_start",
		{"seen_dialogue": [], "flags": {}})["ok"]))
	assert_false(bool(registry.can_fire("game_start",
		{"seen_dialogue": ["ch1_wake"], "flags": {}})["ok"]))
