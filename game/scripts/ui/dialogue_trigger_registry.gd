class_name DialogueTriggerRegistry
extends RefCounted
## Cycle 8 Q4: NPC dialogue trigger wiring over the writer's existing
## Chapter 1 data (res://data/dialogue_*.json, candidate text). This
## registry only *reads* that data: trigger id -> sequence id, sequence
## speakers, and pure gating rules. It never writes flags or save state;
## the integrator applies choice `sets` / seen-dialogue on the existing
## DialogueBox signals, exactly as Main already does for ch1_wake.

const DATA_PATHS: Array[String] = [
	"res://data/dialogue_ch1_main.json",
	"res://data/dialogue_sq_west_second_bowl.json",
]
const MAIN_PATH := "res://data/dialogue_ch1_main.json"
## Writer trigger contract: requires/forbids/sets_on_finish per sequence.
const TRIGGER_RULES_PATH := "res://data/dialogue/triggers_ch1.json"
## Sequences that must never be re-fired by walking into an NPC again.
const ONE_SHOT_TRIGGERS: Array[String] = [
	"game_start", "first_combat", "meet_nia_maren", "sanctuary_resonance",
	"name_accept", "remnant_boss_intro", "remnant_boss_outro",
	"first_meal", "chapter1_close",
	"early_briarford_solo", "early_briarford_escort",
	"early_millow_solo", "early_millow_escort",
	"early_veywatch_solo", "early_veywatch_escort",
]
## Side quest opens only after these flags (data/README contract).
const SECOND_BOWL_FLAGS: Array[String] = [
	"flag_first_meal_done", "flag_region_west_open",
]
## Conditional bundles: mutually exclusive lines, selected singly via
## SecondBowlQuest.select_*_line() + DialogueBox.start_line(). Firing
## one as a whole sequence would play every variant back to back.
const CONDITIONAL_SEQUENCES: Array[String] = [
	"sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept",
]

var _by_trigger: Dictionary = {} ## trigger -> sequence id
var _by_sequence: Dictionary = {} ## sequence id -> {trigger, speakers}
var _main_sequence_ids: Array[String] = [] ## dialogue_ch1_main.json only
var _rules: Dictionary = {} ## sequence id -> trigger-contract rule dict
var load_errors: Array[String] = []


func _init() -> void:
	reload()


func reload() -> bool:
	_by_trigger.clear()
	_by_sequence.clear()
	_main_sequence_ids.clear()
	_rules.clear()
	load_errors.clear()
	var ok := true
	for path: String in DATA_PATHS:
		ok = _load_file(path) and ok
	ok = _load_rules() and ok
	return ok


func _load_file(path: String) -> bool:
	if not FileAccess.file_exists(path):
		load_errors.append("missing " + path)
		return false
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + path)
		return false
	for seq_v: Variant in (json.data as Dictionary).get("sequences", []):
		var seq: Dictionary = seq_v
		var seq_id := String(seq.get("id", ""))
		var trigger := String(seq.get("trigger", ""))
		if seq_id == "" or trigger == "":
			load_errors.append("sequence without id/trigger in " + path)
			continue
		if _by_sequence.has(seq_id):
			load_errors.append("duplicate sequence id " + seq_id)
			continue
		if _by_trigger.has(trigger):
			load_errors.append("duplicate trigger " + trigger)
			continue
		_by_trigger[trigger] = seq_id
		var speakers: Array[String] = []
		for line_v: Variant in seq.get("lines", []):
			var line: Dictionary = line_v
			var line_speakers: Array = [String(line.get("speaker", ""))]
			for opt_v: Variant in line.get("options", []):
				line_speakers.append(
					String((opt_v as Dictionary).get("speaker", "")))
			for speaker_v: Variant in line_speakers:
				var speaker := String(speaker_v)
				if speaker != "" and speaker != "stage" \
						and not speakers.has(speaker):
					speakers.append(speaker)
		_by_sequence[seq_id] = {"trigger": trigger, "speakers": speakers}
		if path == MAIN_PATH:
			_main_sequence_ids.append(seq_id)
	return true


func _load_rules() -> bool:
	if not FileAccess.file_exists(TRIGGER_RULES_PATH):
		load_errors.append("missing " + TRIGGER_RULES_PATH)
		return false
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(TRIGGER_RULES_PATH)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + TRIGGER_RULES_PATH)
		return false
	for rule_v: Variant in (json.data as Dictionary).get("sequences", []):
		var rule: Dictionary = rule_v
		var seq_id := String(rule.get("sequence_id", ""))
		if seq_id == "":
			load_errors.append("trigger rule without sequence_id")
		elif _rules.has(seq_id):
			load_errors.append("duplicate trigger rule " + seq_id)
		else:
			_rules[seq_id] = rule
	return true


func sequence_for_trigger(trigger: String) -> String:
	return String(_by_trigger.get(trigger, ""))


func trigger_for_sequence(sequence_id: String) -> String:
	return String((_by_sequence.get(sequence_id, {}) as Dictionary) \
		.get("trigger", ""))


func speakers_for_sequence(sequence_id: String) -> Array:
	return ((_by_sequence.get(sequence_id, {}) as Dictionary) \
		.get("speakers", []) as Array).duplicate()


func triggers() -> Array:
	var keys := _by_trigger.keys()
	keys.sort()
	return keys


func sequence_ids() -> Array:
	var keys := _by_sequence.keys()
	keys.sort()
	return keys


## Main-chain (dialogue_ch1_main.json) sequence ids, authored order.
func main_sequence_ids() -> Array:
	return _main_sequence_ids.duplicate()


func rule_for_sequence(sequence_id: String) -> Dictionary:
	return (_rules.get(sequence_id, {}) as Dictionary).duplicate()


## Flags the integrator sets when this sequence finishes (incl. skip,
## so skipping can never soft-lock the authored chain).
func sets_on_finish(sequence_id: String) -> Array:
	return ((_rules.get(sequence_id, {}) as Dictionary) \
		.get("sets_on_finish", []) as Array).duplicate()


## Pure main-chain gating from the writer trigger contract
## (triggers_ch1.json): once-only, requires_flags all set,
## forbids_flags all unset. Returns {ok, reason, sequence_id}.
func can_fire_main_sequence(sequence_id: String, seen: Array,
		flags: Dictionary) -> Dictionary:
	if not _main_sequence_ids.has(sequence_id):
		return {"ok": false, "reason": "not_main_sequence",
			"sequence_id": sequence_id}
	if seen.has(sequence_id):
		return {"ok": false, "reason": "already_seen",
			"sequence_id": sequence_id}
	var rule: Dictionary = _rules.get(sequence_id, {})
	if rule.is_empty():
		return {"ok": false, "reason": "missing_trigger_rule",
			"sequence_id": sequence_id}
	for flag_v: Variant in rule.get("requires_flags", []):
		if not bool(flags.get(String(flag_v), false)):
			return {"ok": false, "reason": "requires:" + String(flag_v),
				"sequence_id": sequence_id}
	for flag_v: Variant in rule.get("forbids_flags", []):
		if bool(flags.get(String(flag_v), false)):
			return {"ok": false, "reason": "forbids:" + String(flag_v),
				"sequence_id": sequence_id}
	return {"ok": true, "reason": "", "sequence_id": sequence_id}


## Pure gating: may `trigger` fire given integrator-owned state?
## state = {seen_dialogue: Array, flags: Dictionary, quest_state: String}
## Returns {ok: bool, reason: String, sequence_id: String}.
func can_fire(trigger: String, state: Dictionary) -> Dictionary:
	var seq_id := sequence_for_trigger(trigger)
	if seq_id == "":
		return {"ok": false, "reason": "unknown_trigger", "sequence_id": ""}
	var seen: Array = state.get("seen_dialogue", []) \
		if typeof(state.get("seen_dialogue", [])) == TYPE_ARRAY else []
	# Main sequences: full requires/forbids gating, never the loose path.
	if _main_sequence_ids.has(seq_id):
		var main_flags: Dictionary = state.get("flags", {}) \
			if typeof(state.get("flags", {})) == TYPE_DICTIONARY else {}
		return can_fire_main_sequence(seq_id, seen, main_flags)
	if not trigger.begins_with("second_bowl_"):
		# Fail closed: a sequence that is neither main-chain nor
		# Second Bowl has no gate contract here (66 s8/114).
		return {"ok": false, "reason": "ungated_sequence",
			"sequence_id": seq_id}
	if ONE_SHOT_TRIGGERS.has(trigger) and seen.has(seq_id):
		return {"ok": false, "reason": "already_seen", "sequence_id": seq_id}
	if trigger.begins_with("second_bowl_"):
		if seq_id in CONDITIONAL_SEQUENCES:
			return {"ok": false,
				"reason": "conditional_bundle_start_line_only",
				"sequence_id": seq_id}
		var flags: Dictionary = state.get("flags", {}) \
			if typeof(state.get("flags", {})) == TYPE_DICTIONARY else {}
		for flag: String in SECOND_BOWL_FLAGS:
			if not bool(flags.get(flag, false)):
				return {"ok": false, "reason": "quest_locked:" + flag,
					"sequence_id": seq_id}
		# Quest-state gate, fail closed: side sequences REQUIRE a
		# known quest_state. Omitting it (or a bogus/non-string
		# value) must never bypass the gate. The offer only before
		# accept, deliveries/cart/complete only while active.
		# (Pot/delivery detail stays SecondBowlQuest's gate. Main
		# sequences returned above and never need quest_state.)
		var raw_quest_state: Variant = state.get("quest_state", null)
		var quest_state := String(raw_quest_state) \
			if typeof(raw_quest_state) == TYPE_STRING else ""
		if quest_state not in ["not_offered", "offered", "active",
				"abandoned", "complete"]:
			return {"ok": false, "reason": "quest_state_required",
				"sequence_id": seq_id}
		if seq_id == "sq_second_bowl_offer" \
				and quest_state not in ["not_offered", "offered"]:
			return {"ok": false, "reason": "quest_not_offerable",
				"sequence_id": seq_id}
		if seq_id != "sq_second_bowl_offer" and quest_state != "active":
			return {"ok": false, "reason": "quest_not_active",
				"sequence_id": seq_id}
	return {"ok": true, "reason": "", "sequence_id": seq_id}


func validate() -> Dictionary:
	var failures: Array[String] = []
	failures.append_array(load_errors)
	if _by_sequence.is_empty():
		failures.append("no sequences loaded")
	for seq_id: String in _by_sequence:
		if trigger_for_sequence(seq_id) == "":
			failures.append("sequence without trigger: " + seq_id)
	for seq_id: String in _main_sequence_ids:
		if not _rules.has(seq_id):
			failures.append("main sequence without trigger rule: " + seq_id)
	# Every sequence (main + side) needs a rule whose source_trigger
	# matches the dialogue data, and every rule must name a real
	# sequence — a drifted trigger contract cannot pass silently.
	for seq_id: String in _by_sequence:
		if not _rules.has(seq_id):
			failures.append("sequence without trigger rule: " + seq_id)
		elif String((_rules[seq_id] as Dictionary).get(
				"source_trigger", "")) != trigger_for_sequence(seq_id):
			failures.append("trigger rule source_trigger mismatch: " + seq_id)
	for seq_id: String in _rules:
		if not _by_sequence.has(seq_id):
			failures.append("trigger rule for unknown sequence: " + seq_id)
	# QUEST-01 content lint (114 / 66 s4,s6.1,s8,s12 V3-V6): flag
	# writers/readers matrix, early-visit seen-only, speaker staging.
	var writers: Dictionary = {} ## flag -> [sequence_id]
	var readers: Dictionary = {} ## flag -> [sequence_id]
	var waived: Dictionary = {} ## flag -> waiver reason (declared)
	for seq_id: String in _rules:
		var rule: Dictionary = _rules[seq_id]
		if String(rule.get("play_window", "")) != "ch1":
			failures.append("rule play_window not ch1: " + seq_id)
		var requires: Array = rule.get("requires_flags", [])
		var forbids: Array = rule.get("forbids_flags", [])
		var sets: Array = rule.get("sets_on_finish", [])
		for flag_v: Variant in requires + forbids + sets:
			var flag := String(flag_v)
			if not (flag.begins_with("flag_")
					or flag.begins_with("state_")):
				failures.append("flag grammar: " + flag + " in " + seq_id)
		for flag_v: Variant in requires:
			if forbids.has(flag_v):
				failures.append("requires and forbids " + String(flag_v)
					+ ": " + seq_id)
			if not readers.has(String(flag_v)):
				readers[String(flag_v)] = []
			(readers[String(flag_v)] as Array).append(seq_id)
		for flag_v: Variant in forbids:
			if not readers.has(String(flag_v)):
				readers[String(flag_v)] = []
			(readers[String(flag_v)] as Array).append(seq_id)
		for flag_v: Variant in sets:
			if not writers.has(String(flag_v)):
				writers[String(flag_v)] = []
			(writers[String(flag_v)] as Array).append(seq_id)
		var waivers: Dictionary = rule.get("flag_reader_waivers", {}) \
			if typeof(rule.get("flag_reader_waivers", {})) \
				== TYPE_DICTIONARY else {}
		for flag_v: Variant in waivers:
			waived[String(flag_v)] = String(waivers[flag_v])
		# Early visits set ONLY their seen flag (66 s6.1): never a
		# main-chain or quest flag, never nothing (repeat guard).
		if seq_id.begins_with("ch1_early_"):
			if sets.size() != 1 or not String(sets[0]).begins_with(
					"flag_early_") or not String(sets[0]).ends_with(
					"_seen"):
				failures.append("early visit not seen-only: " + seq_id)
		# Conditional bundles must be declared as such in data.
		var declared_conditional := bool(rule.get("conditional", false))
		if declared_conditional != (seq_id in CONDITIONAL_SEQUENCES):
			failures.append("conditional declaration mismatch: " + seq_id)
		# Second Bowl pot/delivery/cart/staging guards are not
		# flag-expressible: the rule must name the quest machine
		# as authoritative instead of implying flags suffice.
		if seq_id.begins_with("sq_second_bowl_") \
				and String(rule.get("quest_guard", "")) == "":
			failures.append("second bowl rule without quest_guard: "
				+ seq_id)
		# Every speaker (incl. choice options) must be staged.
		var actors: Array = rule.get("actors_present", [])
		for speaker_v: Variant in speakers_for_sequence(seq_id):
			if not actors.has(speaker_v):
				failures.append("speaker not in actors_present: "
					+ String(speaker_v) + " in " + seq_id)
	for flag_v: Variant in readers:
		if not writers.has(String(flag_v)):
			failures.append("flag read-never-set: " + String(flag_v))
	for flag_v: Variant in writers:
		if not readers.has(String(flag_v)) \
				and not waived.has(String(flag_v)):
			failures.append("flag set-never-read (dead): "
				+ String(flag_v))
	return {"ok": failures.is_empty(), "failures": failures,
		"counts": {"sequences": _by_sequence.size(),
			"triggers": _by_trigger.size(),
			"main_sequences": _main_sequence_ids.size()}}
