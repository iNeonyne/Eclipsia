extends AutoworkTest
## Headless Ch.1 dialogue walk (Playbook 66 §12-13): index-driven
## loader, every sequence/choice branch reachable, conditional
## selector lines, full main->Second Bowl flag chain through the
## real finish applier, and save/rehydrate of unlocks. No UI tree
## needed except one off-tree playback chain check.


func test_loader_is_index_driven_and_data_validates() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	# Paths come from data/dialogue_index.json files[], in order.
	assert_eq(dlg.loaded_paths.size(), 3)
	assert_eq(dlg.loaded_paths[0], "res://data/dialogue_ch1_main.json")
	assert_eq(dlg.loaded_paths[1],
		"res://data/dialogue_sq_west_second_bowl.json")
	assert_eq(dlg.loaded_paths[2],
		"res://data/dialogue_ch1_branches.json")
	var result := dlg.validate_data()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(int((result["counts"] as Dictionary)["sequences"]), 27)
	# Every authored line reachable (orphan/cycle/forbidden lint
	# inside validate_data): reachable == total spoken+choice lines.
	assert_true(int((result["counts"] as Dictionary)["reachable_lines"]) > 0)
	dlg.free()


func test_walk_every_sequence_and_choice_branch() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	for seq_id_v: Variant in dlg.sequence_ids():
		var seq_id := String(seq_id_v)
		var seq := dlg.get_sequence(seq_id)
		var all_ids: Array[String] = []
		for line_v: Variant in seq.get("lines", []):
			all_ids.append(String((line_v as Dictionary).get("id", "")))
		# Graph reachability covers every line, conditional or not.
		var reached := dlg.reachable_line_ids(seq_id)
		for lid: String in all_ids:
			assert_true(reached.has(lid), seq_id + " orphan " + lid)
		if dlg.is_conditional_sequence(seq_id):
			# Selector entry lines are declared in data.
			assert_false(dlg.entry_line_ids(seq_id).is_empty(), seq_id)
			continue
		# Walk default branch + every choice option branch; the
		# union of visited lines must be the whole sequence.
		var visited_union: Dictionary = {}
		var walks: Array = [[]]
		for line_v: Variant in seq.get("lines", []):
			var line: Dictionary = line_v
			if String(line.get("type", "")) == "choice":
				for opt_v: Variant in line.get("options", []):
					walks.append([String((opt_v as Dictionary).get("id", ""))])
		for choice_ids: Array in walks:
			var walk := dlg.walk_sequence(seq_id, choice_ids)
			assert_true(bool(walk["ok"]),
				seq_id + " " + str(choice_ids) + " " + String(walk["reason"]))
			for lid_v: Variant in walk["visited"]:
				visited_union[String(lid_v)] = true
		for lid: String in all_ids:
			assert_true(visited_union.has(lid),
				seq_id + " never walked " + lid)
	dlg.free()


func test_conditional_selector_lines_all_exist_and_play() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	# Every selector outcome across quest states resolves to a line.
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	var picked: Array[String] = []
	assert_true(bool(SecondBowlQuest.defer(s)["ok"]))
	picked.append(SecondBowlQuest.select_progress_line(s))
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	picked.append(SecondBowlQuest.select_progress_line(s)) # pot kitchen
	assert_true(bool(SecondBowlQuest.take_pot(s)["ok"]))
	picked.append(SecondBowlQuest.select_progress_line(s)) # carried
	SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_millow", false)
	picked.append(SecondBowlQuest.select_progress_line(s)) # one done
	SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_ford", false)
	picked.append(SecondBowlQuest.select_progress_line(s)) # both done
	SecondBowlQuest.on_dialogue_finished(s, "sq_second_bowl_cart", false)
	picked.append(SecondBowlQuest.select_progress_line(s)) # cart home
	for lid: String in picked:
		assert_false(lid == "", "selector returned empty")
		assert_false(dlg.get_line(lid).is_empty(), "missing line " + lid)
	# Abandon/reaccept selectors at each delivery count.
	var a := SaveGame.default_state()
	a["quest_flags"] = {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	assert_true(bool(SecondBowlQuest.accept(a)["ok"]))
	for delivered: int in [0, 1, 2]:
		var q: Dictionary = SecondBowlQuest.quest(a).duplicate()
		q["delivered_millow"] = delivered >= 1
		q["delivered_ford"] = delivered >= 2
		(a["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
		assert_true(bool(SecondBowlQuest.abandon(a)["ok"]))
		var abandon_line := SecondBowlQuest.select_abandon_line(a)
		assert_false(dlg.get_line(abandon_line).is_empty(), abandon_line)
		var re := SecondBowlQuest.reaccept(a)
		assert_true(bool(re["ok"]))
		assert_false(dlg.get_line(String(re["line_id"])).is_empty(),
			String(re["line_id"]))
	# Playback: prog_01a chains into Elyra's reply prog_01b (was an
	# orphan), then ends. Off-tree DialogueBox, advance past reveal.
	assert_true(dlg.start_line("dlg_sq_west_second_bowl_prog_01a"))
	var played: Array[String] = []
	var guard := 0
	while dlg.is_active() and guard < 10:
		played.append(dlg.current_line_id())
		dlg.advance() # complete typewriter reveal
		dlg.advance() # move to next / finish
		guard += 1
	assert_eq(played.size(), 2)
	assert_eq(played[0], "dlg_sq_west_second_bowl_prog_01a")
	assert_eq(played[1], "dlg_sq_west_second_bowl_prog_01b")
	assert_false(dlg.is_active())
	dlg.free()


func test_full_ch1_chain_flags_quest_and_save_roundtrip() -> void:
	var s := SaveGame.default_state()
	var flags := func() -> Dictionary: return s["quest_flags"]
	# Main chain in authored order; each finish applies its flags.
	for seq: String in ["ch1_wake", "ch1_first_fight", "ch1_found",
			"ch1_sanctuary", "ch1_naming", "ch1_boss_intro",
			"ch1_boss_outro"]:
		var r := SecondBowlQuest.on_dialogue_finished(s, seq, false)
		assert_true(bool(r["ok"]), seq + " " + String(r["reason"]))
	assert_true(bool(flags.call().get("flag_elyra_named", false)))
	assert_true(bool(flags.call().get("flag_remnant_boss_outro_done", false)))
	# Boss outro never opens the West; the meal does, atomically.
	assert_false(bool(flags.call().get("flag_region_west_open", false)))
	assert_false(SecondBowlQuest.can_offer(s))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_briarford", false)["ok"]))
	assert_true(bool(flags.call().get("flag_first_meal_done", false)))
	assert_true(bool(flags.call().get("flag_region_west_open", false)))
	assert_true(SecondBowlQuest.can_offer(s))
	# Offer choice sets route through accept (journal unlocks land).
	var choice := SecondBowlQuest.apply_choice_sets(s,
		{"quest_state": "active", "objective_index": 0})
	assert_true(bool(choice["ok"]), String(choice["reason"]))
	assert_true((s["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_ACCEPT))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_offer", false)["ok"]))
	# Pot writer + either-order deliveries (ford first here).
	assert_false(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_ford")["ok"])) # pot still in kitchen
	assert_true(bool(SecondBowlQuest.take_pot(s)["ok"]))
	assert_true(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_ford")["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_ford", false)["ok"]))
	# Save/load round-trip mid-quest preserves flags/quest/unlocks.
	var path := "user://eclipsia_dialogue_walk_test_%d.json" \
			% OS.get_process_id() # parallel-suite isolation
	assert_true(bool(SaveGame.save_state(s, path)["ok"]))
	var loaded := SaveGame.load_state(path)
	assert_true(bool(loaded["ok"]), str(loaded["errors"]))
	s = loaded["state"]
	assert_true(bool((s["quest_flags"] as Dictionary).get(
		"flag_region_west_open", false)))
	assert_true(bool(SecondBowlQuest.quest(s).get("delivered_ford", false)))
	assert_true((s["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_FORD))
	assert_true((s["seen_dialogue"] as Array).has("ch1_briarford"))
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(path + suffix):
			DirAccess.remove_absolute(
				ProjectSettings.globalize_path(path + suffix))
	# Finish the quest: millow, cart (NPC staging), complete.
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_millow", true)["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_cart", false)["ok"]))
	var q := SecondBowlQuest.quest(s)
	assert_true(bool(q.get("npc_trader_at_briarford", false)))
	assert_true(bool(q.get("npc_repairer_at_briarford", false)))
	assert_true(bool(SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_complete")["ok"]))
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_complete", false)["ok"]))
	assert_true((s["codex_unlocked"] as Array).has(
		SaveGame.CODEX_SECOND_BOWL))
	assert_true(bool((s["quest_flags"] as Dictionary).get(
		SaveGame.FLAG_SHARED_TABLE_SET, false)))
	# Close advances the chapter and retires Ch.1 content.
	assert_true(bool(SecondBowlQuest.on_dialogue_finished(
		s, "ch1_close", false)["ok"]))
	assert_eq(int(s["chapter"]), 2)
	assert_true(SecondBowlQuest.is_retired(s))
	assert_false(SecondBowlQuest.can_offer(s))
	assert_false(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_complete", false)["ok"]))


func test_pot_choice_bark_and_staging_gates() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	var barks: Array = dlg.side_quest_data().get("barks", [])
	assert_eq(barks.size(), 8)
	var s := SaveGame.default_state()
	# No barks before the meal; pre-offer barks after it.
	assert_true(SecondBowlQuest.eligible_barks(s, barks).is_empty())
	s["quest_flags"] = {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	var pre := SecondBowlQuest.eligible_barks(s, barks)
	assert_eq(pre.size(), 2)
	assert_true(pre.has("bark_sq_west_second_bowl_alba_pre_01"))
	# Unknown choice sets refuse, nothing half-applied.
	assert_false(bool(SecondBowlQuest.apply_choice_sets(s,
		{"quest_state": "complete"})["ok"]))
	assert_false(bool(SecondBowlQuest.apply_choice_sets(s,
		{"hp": 999})["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s).get("state", "")),
		"not_offered")
	# Defer via choice sets, then accept; pot bark only while carried.
	assert_true(bool(SecondBowlQuest.apply_choice_sets(s,
		{"quest_state": "offered"})["ok"]))
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	assert_false(SecondBowlQuest.eligible_barks(s, barks).has(
		"bark_sq_west_second_bowl_elyra_pot"))
	assert_true(bool(SecondBowlQuest.take_pot(s)["ok"]))
	assert_false(bool(SecondBowlQuest.take_pot(s)["ok"])) # already carried
	assert_true(SecondBowlQuest.eligible_barks(s, barks).has(
		"bark_sq_west_second_bowl_elyra_pot"))
	assert_true(bool(SecondBowlQuest.return_pot(s)["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s).get("pot", "")), "kitchen")
	# Complete refuses when NPC staging was never recorded.
	var q: Dictionary = SecondBowlQuest.quest(s).duplicate()
	q["delivered_millow"] = true
	q["delivered_ford"] = true
	q["cart_home"] = true
	q["npc_trader_at_briarford"] = false
	q["npc_repairer_at_briarford"] = false
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	var verdict := SecondBowlQuest.can_start_sequence(
		s, "sq_second_bowl_complete")
	assert_false(bool(verdict["ok"]))
	assert_eq(String(verdict["reason"]),
		"complete_requires_npcs_at_briarford")
	assert_false(bool(SecondBowlQuest.on_dialogue_finished(
		s, "sq_second_bowl_complete", false)["ok"]))
	dlg.free()


func test_save_rehydrates_unlocks_and_mirrors() -> void:
	# Legacy save: meal flag only, unlock lists lost, quest progress
	# present. Validate re-derives west-open, seen, journal.
	var legacy := SaveGame.default_state()
	legacy["quest_flags"] = {"flag_first_meal_done": true,
		"flag_ch1_wake_done": true}
	legacy["journal_unlocked"] = []
	legacy["seen_dialogue"] = []
	var q: Dictionary = (legacy["quests"] as Dictionary)[
		SaveGame.QUEST_ID_SECOND_BOWL].duplicate()
	q["state"] = "active"
	q["delivered_millow"] = true
	q["pot"] = "carried"
	(legacy["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	var v := SaveGame.validate(legacy)
	assert_true(bool(v["ok"]), str(v["errors"]))
	var state: Dictionary = v["state"]
	assert_true(bool((state["quest_flags"] as Dictionary).get(
		"flag_region_west_open", false)))
	assert_true((state["seen_dialogue"] as Array).has("ch1_wake"))
	assert_true((state["seen_dialogue"] as Array).has("ch1_briarford"))
	assert_true((state["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_ACCEPT))
	assert_true((state["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_MILLOW))
	# No late journal unlocks in Ch.2 (play-window retirement), but
	# world mirrors still re-derive.
	legacy["chapter"] = 2
	v = SaveGame.validate(legacy)
	state = v["state"]
	assert_false((state["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_MILLOW))
	assert_true(bool((state["quest_flags"] as Dictionary).get(
		"flag_region_west_open", false)))
