extends AutoworkTest
## QUEST-01 content lint (Playbooks 114, 66 s4/s6.1/s8/s12, 13 s7):
## Ch.1 dialogue/quest flag matrix, early-visit seen-only rule,
## speaker/actor staging, counts, and a dialogue-walk subset.
## Ch.2 dialogue is NOT authorised: nothing here loads or invents it.
## Seeded-error drill (114 CL4): the matrix helper below must catch
## read-never-set / set-never-read / requires+forbids on synthetic
## rules, so a broken reference fails lint, not a player's save.

const TRIGGERS_PATH := "res://data/dialogue/triggers_ch1.json"
const INDEX_PATH := "res://data/dialogue_index.json"
const LEDGER_SPEAKERS: Array[String] = [
	"elyra", "nia", "maren", "alba", "repairer", "trader", "stage"]


func _load_json(path: String) -> Dictionary:
	var json := JSON.new()
	assert_eq(json.parse(FileAccess.get_file_as_string(path)), OK, path)
	return json.data


## Pure matrix check over trigger rules; returns failure strings.
## Mirrors DialogueTriggerRegistry.validate() so the seeded drill
## can run it on mutated copies without touching shipped data.
func _matrix_failures(rules: Array) -> Array[String]:
	var failures: Array[String] = []
	var writers: Dictionary = {}
	var readers: Dictionary = {}
	var waived: Dictionary = {}
	for rule_v: Variant in rules:
		var rule: Dictionary = rule_v
		var seq_id := String(rule.get("sequence_id", ""))
		for flag_v: Variant in rule.get("requires_flags", []):
			if (rule.get("forbids_flags", []) as Array).has(flag_v):
				failures.append("requires+forbids " + String(flag_v)
					+ " in " + seq_id)
			readers[String(flag_v)] = true
		for flag_v: Variant in rule.get("forbids_flags", []):
			readers[String(flag_v)] = true
		for flag_v: Variant in rule.get("sets_on_finish", []):
			writers[String(flag_v)] = true
		# Choice/resolution writers + named flag readers mirror
		# DialogueTriggerRegistry.validate() (cycle2 Lane C).
		for flag_v: Variant in rule.get("choice_sets", []):
			writers[String(flag_v)] = true
		for flag_v: Variant in rule.get("resolution_sets", []):
			writers[String(flag_v)] = true
		var flag_readers: Dictionary = rule.get("flag_readers", {}) \
			if typeof(rule.get("flag_readers", {})) == TYPE_DICTIONARY \
			else {}
		for flag_v: Variant in flag_readers:
			readers[String(flag_v)] = true
		var waivers: Dictionary = rule.get("flag_reader_waivers", {}) \
			if typeof(rule.get("flag_reader_waivers", {})) \
				== TYPE_DICTIONARY else {}
		for flag_v: Variant in waivers:
			waived[String(flag_v)] = true
		if seq_id.begins_with("ch1_early_"):
			var sets: Array = rule.get("sets_on_finish", [])
			if sets.size() != 1 or not String(sets[0]).begins_with(
					"flag_early_") or not String(sets[0]).ends_with(
					"_seen"):
				failures.append("early not seen-only: " + seq_id)
	for flag_v: Variant in readers:
		if not writers.has(String(flag_v)):
			failures.append("read-never-set: " + String(flag_v))
	for flag_v: Variant in writers:
		if not readers.has(String(flag_v)) \
				and not waived.has(String(flag_v)):
			failures.append("set-never-read: " + String(flag_v))
	return failures


func test_registry_lint_passes_on_shipped_ch1_data() -> void:
	var registry := DialogueTriggerRegistry.new()
	var result := registry.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(int((result["counts"] as Dictionary)["sequences"]), 27)
	assert_eq(int((result["counts"] as Dictionary)["main_sequences"]), 15)
	var rules: Array = _load_json(TRIGGERS_PATH)["sequences"]
	assert_eq(rules.size(), 27)
	assert_true(_matrix_failures(rules).is_empty(),
		str(_matrix_failures(rules)))


func test_seeded_broken_references_fail_lint() -> void:
	var rules: Array = (_load_json(TRIGGERS_PATH)["sequences"] \
		as Array).duplicate(true)
	# Read-never-set: require a flag nothing writes.
	(rules[0] as Dictionary)["requires_flags"] = ["flag_never_written"]
	assert_false(_matrix_failures(rules).is_empty(),
		"seeded read-never-set must fail")
	# Set-never-read (dead flag), no waiver.
	rules = (_load_json(TRIGGERS_PATH)["sequences"] \
		as Array).duplicate(true)
	((rules[0] as Dictionary)["sets_on_finish"] as Array).append(
		"flag_dead_seeded")
	assert_false(_matrix_failures(rules).is_empty(),
		"seeded dead flag must fail")
	# Early visit setting a main-chain flag.
	rules = (_load_json(TRIGGERS_PATH)["sequences"] \
		as Array).duplicate(true)
	for rule_v: Variant in rules:
		if String((rule_v as Dictionary)["sequence_id"]) \
				== "ch1_early_millow_solo":
			(rule_v as Dictionary)["sets_on_finish"] = [
				"flag_ch1_found_done"]
	assert_false(_matrix_failures(rules).is_empty(),
		"seeded early main-flag set must fail")


func test_speakers_lines_and_counts() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	var result := dlg.validate_data()
	assert_true(bool(result["ok"]), str(result["failures"]))
	var registry := DialogueTriggerRegistry.new()
	for seq_id_v: Variant in registry.sequence_ids():
		var seq_id := String(seq_id_v)
		var seq := dlg.get_sequence(seq_id)
		assert_false((seq.get("lines", []) as Array).is_empty(), seq_id)
		for line_v: Variant in seq.get("lines", []):
			var line: Dictionary = line_v
			if String(line.get("type", "")) == "choice":
				var opts: Array = line.get("options", [])
				# <2 options only with a declared waiver (66 V5).
				assert_true(opts.size() >= 2 or String(
					line.get("choice_waiver", "")) != "",
					"unwaived single-option choice " + String(line["id"]))
				for opt_v: Variant in opts:
					assert_true(LEDGER_SPEAKERS.has(String(
						(opt_v as Dictionary).get("speaker", ""))),
						String((opt_v as Dictionary).get("id", "")))
					assert_false(String(
						(opt_v as Dictionary).get("text", "")) == "")
			else:
				assert_true(LEDGER_SPEAKERS.has(
					String(line.get("speaker", ""))),
					String(line.get("id", "")))
				assert_false(String(line.get("text", "")).strip_edges()
					== "", String(line.get("id", "")))
	# Index counts = spoken lines; entries = spoken + choice nodes.
	var counts: Dictionary = _load_json(INDEX_PATH)["counts"]
	assert_eq(int(counts["main_sequences"]), 15)
	assert_eq(int(counts["side_sequences"]), 7)
	dlg.free()


func test_dialogue_walk_subset_main_chain_and_early() -> void:
	# Walk the authored main chain in order through the registry
	# gate, applying sets_on_finish; every beat must be fireable
	# exactly when reached and refused before its requires land.
	var registry := DialogueTriggerRegistry.new()
	var chain: Array[String] = [
		"ch1_wake", "ch1_first_fight", "ch1_found", "ch1_sanctuary",
		"ch1_naming", "ch1_boss_intro", "ch1_boss_outro",
		"ch1_briarford", "ch1_close"]
	var flags: Dictionary = {}
	var seen: Array = []
	# Early solo after wake, before found: sets only its seen flag.
	for seq_id: String in chain:
		assert_true(bool(registry.can_fire_main_sequence(
			seq_id, seen, flags)["ok"]),
			seq_id + " must fire in authored order")
		if seq_id == "ch1_first_fight":
			assert_true(bool(registry.can_fire_main_sequence(
				"ch1_early_briarford_solo", seen, flags)["ok"]))
			for flag_v: Variant in registry.sets_on_finish(
					"ch1_early_briarford_solo"):
				flags[String(flag_v)] = true
			seen.append("ch1_early_briarford_solo")
			assert_false(bool(flags.get("flag_ch1_found_done", false)),
				"early visit must not set main flags")
			# Escort variant refused before found.
			assert_false(bool(registry.can_fire_main_sequence(
				"ch1_early_briarford_escort", seen, flags)["ok"]))
		for flag_v: Variant in registry.sets_on_finish(seq_id):
			flags[String(flag_v)] = true
		seen.append(seq_id)
		# Once-only: immediate re-fire refused.
		assert_false(bool(registry.can_fire_main_sequence(
			seq_id, seen, flags)["ok"]), seq_id + " re-fire")
	assert_true(bool(flags.get("flag_region_west_open", false)),
		"meal opens the West (Second Bowl gate)")
	assert_true(bool(flags.get("flag_ch1_close_done", false)))


func test_second_bowl_gate_and_conditional_refusal() -> void:
	var registry := DialogueTriggerRegistry.new()
	# Locked before meal+west-open, whatever the quest state.
	assert_false(bool(registry.can_fire("second_bowl_offer", {
		"seen_dialogue": [], "flags": {},
		"quest_state": "not_offered"})["ok"]))
	var open_flags := {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	assert_true(bool(registry.can_fire("second_bowl_offer", {
		"seen_dialogue": [], "flags": open_flags,
		"quest_state": "not_offered"})["ok"]))
	# Conditional bundles never fire as whole sequences.
	for trigger: String in ["second_bowl_progress",
			"second_bowl_abandon_reaccept"]:
		var verdict := registry.can_fire(trigger, {
			"seen_dialogue": [], "flags": open_flags,
			"quest_state": "active"})
		assert_false(bool(verdict["ok"]), trigger)
		assert_eq(String(verdict["reason"]),
			"conditional_bundle_start_line_only")
	# Unknown trigger / missing quest state fail closed.
	assert_false(bool(registry.can_fire("no_such_trigger", {})["ok"]))
	assert_false(bool(registry.can_fire("second_bowl_millow", {
		"seen_dialogue": [], "flags": open_flags})["ok"]))


func test_npc_prompt_disabled_never_fires() -> void:
	var registry := DialogueTriggerRegistry.new()
	var npc := NpcDialogueTrigger.new()
	npc.setup("nia", "meet_nia_maren", registry)
	npc.set_player_position(npc.global_position)
	assert_true(npc.is_player_near())
	npc.prompt_enabled = false
	assert_false(npc.is_prompt_visible(),
		"disabled prompt must not show while near")
	var verdict := npc.try_interact({
		"seen_dialogue": [],
		"flags": {"flag_ch1_first_fight_done": true}})
	assert_false(bool(verdict["ok"]))
	assert_eq(String(verdict["reason"]), "prompt_disabled")
	npc.free()
