extends AutoworkTest
## Playbooks 98/92/95/66: main-chain order enforcement from a fresh
## save, objective contracts + failure retry, sanctuary respawn,
## save-slot isolation, Ch.2 dialogue-data gap flagged not invented.


func _cleanup(path: String) -> void:
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(path + suffix):
			DirAccess.remove_absolute(
				ProjectSettings.globalize_path(path + suffix))


func test_fresh_save_cannot_skip_main_chain() -> void:
	var s := SaveGame.default_state()
	for seq: String in ["ch1_close", "ch1_briarford", "ch1_naming",
			"ch1_boss_outro", "ch1_found"]:
		var r := SecondBowlQuest.on_dialogue_finished(s, seq, false)
		assert_false(bool(r["ok"]), seq + " must refuse out of order")
		assert_false((s["seen_dialogue"] as Array).has(seq), seq)
	assert_eq(int(s["chapter"]), 1)
	assert_true((s["quest_flags"] as Dictionary).is_empty())
	var gate := SecondBowlQuest.can_start_main_sequence(s, "ch1_close")
	assert_false(bool(gate["ok"]))
	assert_true((gate["missing"] as Array).has("flag_first_meal_done"))
	# In order works; replay of a landed beat is a no-op success.
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_wake", false)["ok"]))
	var replay := SecondBowlQuest.on_dialogue_finished(s, "ch1_wake", false)
	assert_true(bool(replay["ok"]))
	assert_eq(String(replay["reason"]), "already_done")


func test_fresh_save_chain_to_second_bowl_close_and_contracts() -> void:
	var s := SaveGame.default_state()
	for seq: String in ["ch1_wake", "ch1_first_fight", "ch1_found",
			"ch1_sanctuary", "ch1_naming", "ch1_boss_intro",
			"ch1_boss_outro", "ch1_briarford"]:
		assert_true(bool(SecondBowlQuest.on_dialogue_finished(
			s, seq, false)["ok"]), seq)
	assert_true(bool(SecondBowlQuest.apply_choice_sets(s,
		{"quest_state": "active"})["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_offer", false)["ok"]))
	# Objective contract: closed type, declared failure/retry, no timer.
	var contracts := SecondBowlQuest.displayed_objective_contracts(s)
	assert_eq(contracts.size(), 1)
	assert_eq(String(contracts[0]["type"]), "collect")
	assert_true(String(contracts[0]["type"]) in
		SecondBowlQuest.OBJECTIVE_TYPES)
	assert_false(bool(contracts[0]["timer_visible"]))
	assert_true(bool(SecondBowlQuest.take_pot(s)["ok"]))
	# Failure retries in place: pot/deliveries/flags untouched.
	var flags_before: Dictionary = (s["quest_flags"] as Dictionary).duplicate()
	var fail := SecondBowlQuest.fail_objective(s,
		SecondBowlQuest.OBJ_MILLOW, "dropped_pot")
	assert_true(bool(fail["ok"]) and bool(fail["retry"]))
	assert_eq(s["quest_flags"], flags_before)
	assert_eq(String(SecondBowlQuest.quest(s).get("pot", "")), "carried")
	assert_false(bool(SecondBowlQuest.fail_objective(s,
		SecondBowlQuest.OBJ_SIT)["ok"])) # not current
	for seq: String in ["sq_second_bowl_ford", "sq_second_bowl_millow",
			"sq_second_bowl_cart", "sq_second_bowl_complete"]:
		assert_true(bool(SecondBowlQuest.on_dialogue_finished(
			s, seq, false)["ok"]), seq)
	assert_eq(String(SecondBowlQuest.quest(s).get("state", "")), "complete")
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_close", false)["ok"]))
	assert_eq(int(s["chapter"]), 2)


func test_respawn_preserves_story_and_logs_cause_hint() -> void:
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	s["hp"] = 0.0
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	assert_true(bool(SecondBowlQuest.take_pot(s)["ok"]))
	for i: int in 3:
		s["hp"] = 0.0
		var r := SaveGame.respawn_at_sanctuary(s, "remnant_boss")
		assert_true(bool(r["ok"]))
		assert_eq(float(r["hp"]), float(s["max_hp"]))
		assert_eq(bool(r["hint"]), i == 2)
	assert_eq(String(SecondBowlQuest.quest(s).get("pot", "")), "carried")
	assert_true(bool((s["quest_flags"] as Dictionary).get(
		"flag_first_meal_done", false)))
	assert_true((s["discovered_sanctuaries"] as Array).has(
		String(s["sanctuary_id"])))
	# Death log survives validate; hostile entries are dropped/capped.
	s["death_log"] = [{"cause": "x", "sanctuary_id": "briarford"},
		{"cause": 7}, "junk"]
	var v := SaveGame.validate(s)
	assert_eq((v["state"]["death_log"] as Array).size(), 1)


func test_save_slots_isolated_from_corruption() -> void:
	assert_eq(SaveGame.slot_path(-1), "")
	assert_eq(SaveGame.slot_path(SaveGame.MAX_SLOTS), "")
	var a := SaveGame.default_state()
	a["chapter"] = 2
	var b := SaveGame.default_state()
	b["hp"] = 33.0
	assert_true(bool(SaveGame.save_slot(a, 1)["ok"]))
	assert_true(bool(SaveGame.save_slot(b, 2)["ok"]))
	# Corrupt slot 1 primary+backup; slot 2 must be untouched.
	for suffix: String in ["", ".bak"]:
		var f := FileAccess.open(SaveGame.slot_path(1) + suffix,
			FileAccess.WRITE)
		f.store_string("{corrupt")
		f.close()
	assert_false(bool(SaveGame.load_slot(1)["ok"]))
	var loaded_b := SaveGame.load_slot(2)
	assert_true(bool(loaded_b["ok"]))
	assert_eq(float(loaded_b["state"]["hp"]), 33.0)
	assert_eq(int(SaveGame.slot_summary(2)["chapter"]), 1)
	_cleanup(SaveGame.slot_path(1))
	_cleanup(SaveGame.slot_path(2))


func test_ch2_protect_retry_and_dialogue_gap_flagged() -> void:
	var s := SaveGame.default_state()
	s["chapter"] = 2
	for event: String in ["enter_millow_route", "enter_aldenmere_ruin",
			"masonry_threat", "protect_nia_choice"]:
		assert_true(bool(Ch2CinderHaloQuest.on_event(s, event)["ok"]), event)
	var c := Ch2CinderHaloQuest.current_contract(s)
	assert_eq(String(c["type"]), "protect")
	var fail := Ch2CinderHaloQuest.fail_current_objective(s, "masonry_hit")
	assert_true(bool(fail["ok"]) and bool(fail["retry"]))
	assert_false(bool(fail["canon_death"])) # retry, never canon death
	assert_false(Ch2CinderHaloQuest.has(s,
		Ch2CinderHaloQuest.FLAG_CINDER_HALO))
	# Attempts persist through save validate (unknown-quest plain data).
	var v := SaveGame.validate(s)
	var q: Dictionary = v["state"]["quests"]["ch2_cinder_halo"]
	assert_eq(int(q["attempts"]["cinder_halo_shield_succeeds"]), 1)
	# Dialogue beats declared in data, lines missing: flagged, refused.
	assert_eq(Ch2CinderHaloQuest.dialogue_beats().size(), 7)
	var dlg := Ch2CinderHaloQuest.can_start_dialogue(s,
		"protect_nia_choice")
	assert_false(bool(dlg["ok"]))
	assert_eq(String(dlg["reason"]),
		"ch2_dialogue_missing_not_authorised")
	for event: String in ["cinder_halo_shield_succeeds",
			"gate_widow_defeated", "ch2_close"]:
		assert_true(bool(Ch2CinderHaloQuest.on_event(s, event)["ok"]), event)


func test_ch3_contracts_authored_beat_not_failable() -> void:
	var s := SaveGame.default_state()
	s["chapter"] = 3
	assert_eq(String(Chapter3Quest.objective_contract(
		Chapter3Quest.F_CLEANSED)["type"]), "cleanse")
	assert_eq(String(Chapter3Quest.objective_contract(
		Chapter3Quest.F_SURVIVED)["type"]), "survive")
	for flag: String in [Chapter3Quest.F_SCOUTS, Chapter3Quest.F_SEVERANCE,
			Chapter3Quest.F_CLEANSED, Chapter3Quest.F_ARENA]:
		assert_true(bool(Chapter3Quest.advance(s, flag)["ok"]), flag)
	var fail := Chapter3Quest.fail_current_objective(s, "ashwing")
	assert_false(bool(fail["ok"])) # authored Nia beat, no objective fail
	assert_false(bool((s["quest_flags"] as Dictionary).get(
		Chapter3Quest.F_NIA, false)))
