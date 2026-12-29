extends SceneTree
## Cycle2 Lane C headless story simulation: crater -> sanctuary/
## Dawnbrand -> resonance gate -> Remnant -> Briarford meal/close,
## with shrine/graves/corruption branches and flag readers, through
## the real DialogueBox walk + SecondBowlQuest guards/appliers.
## Run: Blazium --headless --path game -s <this file>
## Maker self-check only; independent QC / playtest NOT RUN.

var _fails: Array[String] = []
var _checks := 0
var _dlg: DialogueBox


func _check(cond: bool, label: String) -> void:
	_checks += 1
	if cond:
		print("ok   ", label)
	else:
		_fails.append(label)
		print("FAIL ", label)


func _flags(state: Dictionary) -> Dictionary:
	return state.get("quest_flags", {})


## Play one sequence the way the integrator does: guard, walk the
## authored graph taking option_id, apply its authored sets, finish.
func _play(state: Dictionary, seq_id: String,
		option_id: String = "") -> Dictionary:
	var gate := SecondBowlQuest.can_start_main_sequence(state, seq_id)
	_check(bool(gate["ok"]), "guard open " + seq_id + " " + str(gate))
	var walk := _dlg.walk_sequence(seq_id,
		[option_id] if option_id != "" else [])
	_check(bool(walk["ok"]), "walk " + seq_id + " " + str(walk["reason"]))
	if option_id != "":
		var sets: Dictionary = {}
		for line_v: Variant in _dlg.get_sequence(seq_id).get("lines", []):
			for opt_v: Variant in (line_v as Dictionary).get("options", []):
				if String((opt_v as Dictionary).get("id", "")) == option_id:
					sets = (opt_v as Dictionary).get("sets", {})
		var applied := SecondBowlQuest.apply_choice_sets(state, sets)
		_check(bool(applied["ok"]),
			"choice sets " + option_id + " " + str(applied))
	var fin := SecondBowlQuest.on_dialogue_finished(state, seq_id, false)
	_check(bool(fin["ok"]), "finish " + seq_id + " " + str(fin))
	return fin


func _spine_to_naming(state: Dictionary) -> void:
	_play(state, "ch1_wake")
	_play(state, "ch1_first_fight")
	_play(state, "ch1_found")
	_play(state, "ch1_sanctuary")
	_check(bool(SecondBowlQuest.story_unlocks(state)["dawnbrand_arc"]),
		"Dawnbrand resonance unlock after sanctuary")
	_play(state, "ch1_naming", "ch1_naming_choice_accept")


func _init() -> void:
	_dlg = DialogueBox.new()
	_check(_dlg.load_data(), "dialogue index loads " + str(_dlg.load_errors))
	var validation := _dlg.validate_data()
	_check(bool(validation["ok"]),
		"DialogueBox.validate_data " + str(validation["failures"]))
	_check(int((validation["counts"] as Dictionary)["sequences"]) == 27,
		"27 sequences loaded")
	var registry := DialogueTriggerRegistry.new()
	var reg := registry.validate()
	_check(bool(reg["ok"]), "registry validate " + str(reg["failures"]))
	_check(not _dlg.start_sequence("ch1_branch_readers"),
		"conditional readers bundle refused whole")
	_check(not _dlg.get_line("ch1_reader_graves_tended").is_empty(),
		"reader line addressable singly")

	# --- Run A: resonate + raise + tend + corruption retry loop ---
	var s := SaveGame.default_state()
	# Negatives on a fresh save.
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_resonance_gate")["ok"]), "gate refused before naming")
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_banner_shrine")["ok"]),
		"shrine refused pre-found (companion staging)")
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_graves")["ok"]), "graves refused pre-found")
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_corruption_pocket")["ok"]),
		"corruption refused before Dawnbrand")
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_nope")["ok"]), "unknown sequence refused")
	_check(not bool(SecondBowlQuest.apply_choice_sets(s,
		{"flag_invented": true})["ok"]), "undeclared flag set refused")
	var atomic := SecondBowlQuest.apply_choice_sets(s,
		{"flag_banner_raised": true, "hp": 999})
	_check(not bool(atomic["ok"])
		and not bool(_flags(s).get("flag_banner_raised", false)),
		"mixed invalid sets refused atomically")

	_play(s, "ch1_wake")
	_play(s, "ch1_first_fight")
	_play(s, "ch1_found")
	_play(s, "ch1_banner_shrine", "ch1_banner_choice_raise")
	_play(s, "ch1_graves", "ch1_graves_choice_tend")
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_banner_shrine")["ok"]), "shrine once-only after choice")
	_play(s, "ch1_sanctuary")
	# Corruption: mark -> return -> cleanse -> lose -> retry -> win.
	_play(s, "ch1_corruption_pocket", "ch1_corrupt_choice_mark")
	_check(SecondBowlQuest.corruption_pocket_state(s) == "marked",
		"pocket marked")
	_play(s, "ch1_corruption_pocket", "ch1_corrupt_choice_cleanse")
	_check(SecondBowlQuest.corruption_pocket_state(s) == "engaged"
		and not bool(_flags(s).get("flag_corruption_pocket_marked", true)),
		"pocket engaged, mark cleared")
	var lose := SecondBowlQuest.resolve_corruption_pocket(s, false)
	_check(bool(lose["ok"]) and bool(lose["retry"])
		and SecondBowlQuest.corruption_pocket_state(s) == "untouched",
		"pocket loss retryable, not locked")
	_play(s, "ch1_corruption_pocket", "ch1_corrupt_choice_cleanse")
	var win := SecondBowlQuest.resolve_corruption_pocket(s, true)
	_check(bool(win["ok"])
		and SecondBowlQuest.corruption_pocket_state(s) == "cleansed",
		"pocket cleansed on retry win")
	_check(not bool(SecondBowlQuest.can_start_main_sequence(
		s, "ch1_corruption_pocket")["ok"]), "cleansed pocket retired")
	_check(not bool(SecondBowlQuest.resolve_corruption_pocket(
		s, true)["ok"]), "stray resolution refused")

	_play(s, "ch1_naming", "ch1_naming_choice_accept")
	# Gate skip before choice must re-offer, never soft-lock.
	var skip := SecondBowlQuest.on_dialogue_finished(
		s, "ch1_resonance_gate", true)
	_check(not bool(skip["ok"]) and bool(skip["retry"])
		and not (s["seen_dialogue"] as Array).has("ch1_resonance_gate"),
		"gate skip-before-choice retries, no seen pollution")
	_play(s, "ch1_resonance_gate", "ch1_gate_choice_resonate")
	_check(String(SecondBowlQuest.boss_entry_variant(s)["variant"])
		== "alerted", "resonance gate -> boss alerted")
	_play(s, "ch1_boss_intro")
	_play(s, "ch1_boss_outro")
	# Meal skip before first viewing retries (existing rule).
	var meal_skip := SecondBowlQuest.on_dialogue_finished(
		s, "ch1_briarford", true)
	_check(bool(meal_skip["retry"]), "meal skip retries")
	_play(s, "ch1_briarford")
	_check(bool(_flags(s).get("flag_first_meal_done", false))
		and bool(_flags(s).get("flag_region_west_open", false)),
		"meal + west open")
	var readers := SecondBowlQuest.branch_reader_lines(s, "meal")
	var reader_ids: Array[String] = []
	for r_v: Variant in readers:
		reader_ids.append(String((r_v as Dictionary)["line_id"]))
	_check(reader_ids == ["ch1_reader_graves_tended",
		"ch1_reader_banner_raised", "ch1_reader_gate_resonance"],
		"meal readers ordered graves/banner/gate: " + str(reader_ids))
	_play(s, "ch1_close")
	_check(int(s["chapter"]) == 2
		and SecondBowlQuest.branch_reader_lines(s, "meal").is_empty(),
		"close advances chapter, Ch1 readers retire")

	# --- Run B: crank + leave + witness (quiet entry) ---
	var b := SaveGame.default_state()
	_spine_to_naming(b)
	_play(b, "ch1_banner_shrine", "ch1_banner_choice_leave")
	_play(b, "ch1_graves", "ch1_graves_choice_witness")
	_play(b, "ch1_resonance_gate", "ch1_gate_choice_crank")
	_check(String(SecondBowlQuest.boss_entry_variant(b)["variant"])
		== "quiet", "crank gate -> boss quiet")
	_play(b, "ch1_boss_intro")
	_play(b, "ch1_boss_outro")
	_play(b, "ch1_briarford")
	var b_ids: Array[String] = []
	for r_v: Variant in SecondBowlQuest.branch_reader_lines(b, "meal"):
		b_ids.append(String((r_v as Dictionary)["line_id"]))
	_check(b_ids == ["ch1_reader_graves_witnessed",
		"ch1_reader_banner_left", "ch1_reader_gate_crank"],
		"run B readers: " + str(b_ids))

	# Corrupt both-set save reads one side deterministically.
	var c := SaveGame.default_state()
	c["quest_flags"] = {"flag_banner_raised": true,
		"flag_banner_left_resting": true,
		"flag_gate_opened_by_resonance": true,
		"flag_gate_opened_by_crank": true}
	_check(SecondBowlQuest.branch_reader_lines(c, "meal").size() == 2,
		"both-set pairs speak one reader each")
	_check(String(SecondBowlQuest.boss_entry_variant(c)["variant"])
		== "alerted", "both-set gate reads alerted")

	_dlg.free()
	print("checks=", _checks, " fails=", _fails.size())
	if _fails.is_empty():
		print("SIMULATION PASS (maker self-check; QC/playtest NOT RUN)")
		quit(0)
	else:
		print("SIMULATION FAIL: ", _fails)
		quit(1)
