extends AutoworkTest
## Second Bowl (canon s31): either-order, skip-safe, once-only, retirement.

func _open_state() -> Dictionary:
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_first_meal_done": true, "flag_region_west_open": true}
	return s


func _active_carried() -> Dictionary:
	var s := _open_state()
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	var q: Dictionary = SecondBowlQuest.quest(s).duplicate()
	q["pot"] = "carried"
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	return s


func _finish_quest(s: Dictionary, first: String) -> void:
	var second := "sq_second_bowl_ford" if first.ends_with("millow") \
		else "sq_second_bowl_millow"
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(s, first, false)["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(s, second, true)["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_cart", false)["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_complete", true)["ok"]))


func test_meal_flag_set_on_finish_not_on_first_skip() -> void:
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_remnant_boss_outro_done": true}
	var r := SecondBowlQuest.on_dialogue_finished(s, "ch1_briarford", true)
	assert_false(bool(r["ok"]))
	assert_true(bool(r["retry"]))
	assert_false(bool((s["quest_flags"] as Dictionary).get("flag_first_meal_done", false)))
	assert_false((s["seen_dialogue"] as Array).has("ch1_briarford"))
	r = SecondBowlQuest.on_dialogue_finished(s, "ch1_briarford", false)
	assert_true(bool(r["ok"]))
	assert_true(bool((s["quest_flags"] as Dictionary)["flag_first_meal_done"]))


func test_offer_skip_defers_never_strands() -> void:
	var s := _open_state()
	assert_true(SecondBowlQuest.can_offer(s))
	var r := SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_offer", true)
	assert_true(bool(r["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s)["state"]), "offered")
	assert_eq(SecondBowlQuest.select_progress_line(s),
		"dlg_sq_west_second_bowl_reoffer_01")
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))


func test_either_order_deliveries_both_displayed() -> void:
	for first: String in ["sq_second_bowl_millow", "sq_second_bowl_ford"]:
		var s := _active_carried()
		var shown := SecondBowlQuest.displayed_objectives(s)
		assert_eq(shown.size(), 2) # both pending, either order
		assert_true(shown.has(SecondBowlQuest.OBJ_MILLOW))
		assert_true(shown.has(SecondBowlQuest.OBJ_FORD))
		_finish_quest(s, first)
		var q := SecondBowlQuest.quest(s)
		assert_eq(String(q["state"]), "complete")
		assert_true(bool(q["delivered_millow"]) and bool(q["delivered_ford"]))
		assert_eq(int(q["objective_index"]), 4)


func test_reward_and_codex_once_only() -> void:
	var s := _active_carried()
	_finish_quest(s, "sq_second_bowl_ford")
	assert_true((s["codex_unlocked"] as Array).has(SaveGame.CODEX_SECOND_BOWL))
	assert_true((s["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_COMPLETE))
	assert_true(bool((s["quest_flags"] as Dictionary)[
		SaveGame.COMPLETION_FLAG_SECOND_BOWL]))
	var journal_size := (s["journal_unlocked"] as Array).size()
	var r := SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_complete", false)
	assert_true(bool(r["ok"])) # repeat finish is a no-op, not a re-grant
	assert_eq((s["journal_unlocked"] as Array).size(), journal_size)
	assert_eq((s["codex_unlocked"] as Array).size(), 1)
	# Persistence: journal/codex survive validate (save/load shape).
	var v := SaveGame.validate(s)
	assert_true(bool(v["ok"]))
	assert_true((v["state"]["codex_unlocked"] as Array).has(SaveGame.CODEX_SECOND_BOWL))
	assert_true(bool(v["state"]["quests"][SaveGame.QUEST_ID_SECOND_BOWL]["reward_granted"]))


func test_conditional_bundles_refused_selector_picks_one() -> void:
	var s := _active_carried()
	for seq: String in SecondBowlQuest.CONDITIONAL_SEQUENCES:
		assert_false(bool(SecondBowlQuest.can_start_sequence(s, seq)["ok"]))
		assert_false(bool(SecondBowlQuest.on_dialogue_finished(s, seq, false)["ok"]))
	assert_eq(SecondBowlQuest.select_progress_line(s),
		"dlg_sq_west_second_bowl_prog_00a")
	assert_true(bool(SecondBowlQuest.abandon(s)["ok"]))
	assert_eq(SecondBowlQuest.select_abandon_line(s),
		"dlg_sq_west_second_bowl_abandon_00")
	assert_true(bool(SecondBowlQuest.reaccept(s)["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s)["state"]), "active")


func test_retirement_ch2_no_late_unlock_unlocked_persists() -> void:
	var s := _active_carried()
	SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_millow", false)
	SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_ford", false)
	SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_cart", false)
	s["chapter"] = 2
	assert_true(SecondBowlQuest.is_retired(s))
	assert_false(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_complete")["ok"]))
	var r := SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_complete", false)
	assert_false(bool(r["ok"]))
	assert_false((s["codex_unlocked"] as Array).has(SaveGame.CODEX_SECOND_BOWL))
	assert_eq(SecondBowlQuest.displayed_objectives(s).size(), 0)
	# Already-unlocked journal stays readable after chapter close.
	var v := SaveGame.validate(s)
	assert_true((v["state"]["journal_unlocked"] as Array).has(
		"jrnl_sq_west_second_bowl_millow"))
	# A ch1 completion's codex also persists into ch2 via validate.
	var done := _active_carried()
	_finish_quest(done, "sq_second_bowl_millow")
	done["chapter"] = 2
	v = SaveGame.validate(done)
	assert_true((v["state"]["codex_unlocked"] as Array).has(SaveGame.CODEX_SECOND_BOWL))


func test_accept_and_offer_finish_require_both_open_flags() -> void:
	# Neither flag, then each flag alone: accept must not activate and
	# an offer finish must not mark seen or move state (no fake beat,
	# Alba talk stays re-offerable once the gate truly opens).
	for flags: Dictionary in [{},
			{"flag_first_meal_done": true},
			{"flag_region_west_open": true}]:
		var s := SaveGame.default_state()
		s["quest_flags"] = flags.duplicate()
		assert_false(SecondBowlQuest.can_offer(s))
		assert_false(bool(SecondBowlQuest.accept(s)["ok"]))
		assert_false(bool(SecondBowlQuest.defer(s)["ok"]))
		var r := SecondBowlQuest.on_dialogue_finished(
			s, "sq_second_bowl_offer", false)
		assert_false(bool(r["ok"]))
		assert_false((s["seen_dialogue"] as Array).has("sq_second_bowl_offer"))
		assert_eq(String(SecondBowlQuest.quest(s).get("state", "not_offered")),
			"not_offered")
	# Both flags (meal set by ch1_briarford finish, west open after):
	# the same calls succeed — gate is the flags, not a soft-lock.
	var s := _open_state()
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_offer", false)["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s)["state"]), "offered")
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	# Offer scene finishing after the accept choice is the normal path.
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_offer", false)["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s)["state"]), "active")


func test_sequence_order_gates_and_unknown_ids_refused() -> void:
	var s := _open_state()
	# Unknown ids are not waved through any gate.
	for seq: String in ["sq_second_bowl_nope", ""]:
		assert_false(bool(SecondBowlQuest.can_start_sequence(s, seq)["ok"]))
	# Main-chain ids share the trigger-contract gate (cycle2 Lane C):
	# ch1_wake is startable in a fresh state, refused once seen/done.
	assert_true(bool(SecondBowlQuest.can_start_sequence(
			SaveGame.default_state(), "ch1_wake")["ok"]))
	var woken := SaveGame.default_state()
	woken["quest_flags"] = {"flag_ch1_wake_done": true}
	woken["seen_dialogue"] = ["ch1_wake"]
	assert_false(bool(SecondBowlQuest.can_start_sequence(
			woken, "ch1_wake")["ok"]))
	# Out of order: deliveries/cart/complete refuse before accept.
	for seq: String in ["sq_second_bowl_millow", "sq_second_bowl_ford",
			"sq_second_bowl_cart", "sq_second_bowl_complete"]:
		assert_false(bool(SecondBowlQuest.can_start_sequence(s, seq)["ok"]),
			seq)
	assert_true(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_offer")["ok"]))
	# Active but pot still in kitchen: deliveries refuse at start AND
	# at finish, and the refused finish marks nothing seen.
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	assert_false(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_millow")["ok"]))
	var r := SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_millow", false)
	assert_false(bool(r["ok"]))
	assert_false(bool(SecondBowlQuest.quest(s).get("delivered_millow", false)))
	assert_false((s["seen_dialogue"] as Array).has("sq_second_bowl_millow"))
	# Cart/complete finishes refuse before their prerequisites, too.
	assert_false(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_cart", false)["ok"]))
	assert_false(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_complete", false)["ok"]))
	assert_false((s["codex_unlocked"] as Array).has(SaveGame.CODEX_SECOND_BOWL))


func test_meal_flag_consumed_by_offer_gate_no_soft_lock() -> void:
	# Full flag chain: meal skip retries (no flags), meal watched
	# sets flag_first_meal_done AND flag_region_west_open atomically
	# (trigger contract), so the offer gate opens with no second
	# writer needed. Each flag alone still keeps the gate shut
	# (covered in test_accept_and_offer_finish_require_both_open_flags).
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_remnant_boss_outro_done": true}
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_briarford", true)["retry"]))
	assert_false(SecondBowlQuest.can_offer(s))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_briarford", false)["ok"]))
	assert_true(bool((s["quest_flags"] as Dictionary)["flag_first_meal_done"]))
	assert_true(bool((s["quest_flags"] as Dictionary)["flag_region_west_open"]))
	assert_true(SecondBowlQuest.can_offer(s))
	# Reward shape: codex + shared table only, no gear/XP anywhere.
	var done := _active_carried()
	_finish_quest(done, "sq_second_bowl_millow")
	assert_true(bool((done["quest_flags"] as Dictionary).get(
		"flag_shared_table_set", false)))
	for key: String in done:
		assert_false(key.to_lower().contains("gear"), key)
		assert_false(key.to_lower() == "xp", key)


func test_unknown_and_line_ids_refused_seen_not_polluted() -> void:
	var s := _open_state()
	# Unknown ids, line ids (start_line finishes report the line id),
	# bark ids and empty id: refused, nothing marked seen, no flags.
	for seq: String in ["sq_second_bowl_nope", "ch1_nope", "",
			"dlg_sq_west_second_bowl_prog_00a",
			"dlg_sq_west_second_bowl_offer_01", "bark_alba_01"]:
		var r := SecondBowlQuest.on_dialogue_finished(s, seq, false)
		assert_false(bool(r["ok"]), seq)
		assert_eq(String(r["reason"]), "unknown_sequence", seq)
		assert_false(bool(r["retry"]), seq)
		assert_false((s["seen_dialogue"] as Array).has(seq), seq)
	assert_true((s["seen_dialogue"] as Array).is_empty())
	assert_eq(String(SecondBowlQuest.quest(s).get("state", "not_offered")),
		"not_offered")
	# Skipped unknown ids refuse too (no skip-as-anything fall-through).
	assert_false(bool(SecondBowlQuest.on_dialogue_finished(
		s, "dlg_whatever", true)["ok"]))
	assert_true((s["seen_dialogue"] as Array).is_empty())


func test_main_chain_finish_passes_through_seen_only() -> void:
	# Integrator routes every finish through this hook: known
	# main-chain ids succeed, apply their sets_on_finish flags from
	# the trigger contract, and touch no quest state. The known-id
	# list must stay in sync with the registry (data drift guard).
	var registry := DialogueTriggerRegistry.new()
	var main_ids := registry.main_sequence_ids()
	main_ids.sort()
	var known: Array = []
	known.append_array(SecondBowlQuest.MAIN_SEQUENCES)
	known.sort()
	assert_eq(known, main_ids)
	var s := SaveGame.default_state()
	var r := SecondBowlQuest.on_dialogue_finished(s, "ch1_wake", true)
	assert_true(bool(r["ok"]))
	assert_true((s["seen_dialogue"] as Array).has("ch1_wake"))
	assert_true((r["applied"] as Array).has("flag_ch1_wake_done"))
	assert_true(bool((s["quest_flags"] as Dictionary)["flag_ch1_wake_done"]))
	assert_eq(String(SecondBowlQuest.quest(s).get("state", "not_offered")),
		"not_offered")
	assert_false(bool((s["quest_flags"] as Dictionary).get(
		"flag_first_meal_done", false)))
