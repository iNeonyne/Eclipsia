class_name DialogueTriggerRegistry
extends RefCounted
## Cycle 8 Q4: NPC dialogue trigger wiring over the writer's existing
## Chapter 1 data (res://data/dialogue_*.json, candidate text). This
## registry only *reads* that data: trigger id -> sequence id, sequence
## speakers, and pure gating rules. It never writes flags or save state;
## the integrator applies choice `sets` / seen-dialogue on the existing
## DialogueBox signals, exactly as Main already does for ch1_wake.

## Dialogue documents come from data/dialogue_index.json files[]
## (same contract as DialogueBox), so a new chapter/branch file
## wires in by data edit. Legacy pair only when no index ships.
const INDEX_PATH := "res://data/dialogue_index.json"
const DATA_DIR := "res://data/"
const LEGACY_DATA_PATHS: Array[String] = [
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
## SecondBowlQuest.select_*_line()/branch_reader_lines() +
## DialogueBox.start_line(). Firing one as a whole sequence would
## play every variant back to back. Legacy ids; new bundles declare
## conditional:true in dialogue data + trigger rule (cycle2 Lane C).
const CONDITIONAL_SEQUENCES: Array[String] = [
	"sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept",
]
const OBJECTIVE_TYPES: Array[String] = ["reach", "talk", "collect",
	"deliver", "defeat", "protect", "defend-point", "survive", "cleanse"]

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
	for path: String in _data_paths():
		ok = _load_file(path) and ok
	ok = _load_rules() and ok
	return ok


func _data_paths() -> Array[String]:
	if not FileAccess.file_exists(INDEX_PATH):
		return LEGACY_DATA_PATHS.duplicate()
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(INDEX_PATH)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + INDEX_PATH)
		return []
	var paths: Array[String] = []
	for entry_v: Variant in (json.data as Dictionary).get("files", []):
		var entry := String(entry_v)
		paths.append(entry if entry.begins_with("res://")
			else DATA_DIR + entry)
	if paths.is_empty():
		load_errors.append("dialogue index files[] empty")
	return paths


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
		var choice_set_keys: Array[String] = []
		for line_v: Variant in seq.get("lines", []):
			var line: Dictionary = line_v
			var line_speakers: Array = [String(line.get("speaker", ""))]
			for opt_v: Variant in line.get("options", []):
				var opt: Dictionary = opt_v
				line_speakers.append(String(opt.get("speaker", "")))
				var opt_sets: Dictionary = opt.get("sets", {}) \
					if typeof(opt.get("sets", {})) == TYPE_DICTIONARY \
					else {}
				for set_key: String in opt_sets:
					if set_key.begins_with("flag_") \
							and set_key not in choice_set_keys:
						choice_set_keys.append(set_key)
			for speaker_v: Variant in line_speakers:
				var speaker := String(speaker_v)
				if speaker != "" and speaker != "stage" \
						and not speakers.has(speaker):
					speakers.append(speaker)
		_by_sequence[seq_id] = {"trigger": trigger, "speakers": speakers,
			"conditional": seq_id in CONDITIONAL_SEQUENCES
				or bool(seq.get("conditional", false))
				or (seq.get("start_lines", []) as Array).size() > 1,
			"choice_set_keys": choice_set_keys}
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


func is_conditional_sequence(sequence_id: String) -> bool:
	return bool((_by_sequence.get(sequence_id, {}) as Dictionary) \
		.get("conditional", false)) \
		or bool((_rules.get(sequence_id, {}) as Dictionary) \
			.get("conditional", false))


## Story sequences: authored main chain plus rules declaring kind
## main/branch (branch dialogue file). Everything else needs its
## own gate contract or fails closed in can_fire().
func is_story_sequence(sequence_id: String) -> bool:
	if _main_sequence_ids.has(sequence_id):
		return true
	var rule: Dictionary = _rules.get(sequence_id, {})
	return String(rule.get("kind", "")) in ["main", "branch"]


## Pure story gating from the writer trigger contract
## (triggers_ch1.json): repeat policy, requires_flags all set,
## forbids_flags all unset. Returns {ok, reason, sequence_id}.
func can_fire_main_sequence(sequence_id: String, seen: Array,
		flags: Dictionary) -> Dictionary:
	if is_conditional_sequence(sequence_id):
		return {"ok": false,
			"reason": "conditional_bundle_start_line_only",
			"sequence_id": sequence_id}
	if not is_story_sequence(sequence_id):
		return {"ok": false, "reason": "not_main_sequence",
			"sequence_id": sequence_id}
	var rule: Dictionary = _rules.get(sequence_id, {})
	if rule.is_empty():
		return {"ok": false, "reason": "missing_trigger_rule",
			"sequence_id": sequence_id}
	# Seen blocks once-only beats, except repeat_until_resolved
	# (corruption retry) and choice beats whose choice never
	# landed (skip/legacy save must re-offer, never soft-lock).
	if seen.has(sequence_id) \
			and String(rule.get("repeat", "once")) == "once":
		var required_any: Array = rule.get(
			"choice_required_flags_any", [])
		var choice_landed := required_any.is_empty()
		for flag_v: Variant in required_any:
			if bool(flags.get(String(flag_v), false)):
				choice_landed = true
		if choice_landed:
			return {"ok": false, "reason": "already_seen",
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
	# Story sequences (main + declared branch): full
	# requires/forbids gating, never the loose path.
	if is_story_sequence(seq_id):
		var main_flags: Dictionary = state.get("flags", {}) \
			if typeof(state.get("flags", {})) == TYPE_DICTIONARY else {}
		return can_fire_main_sequence(seq_id, seen, main_flags)
	if is_conditional_sequence(seq_id):
		return {"ok": false,
			"reason": "conditional_bundle_start_line_only",
			"sequence_id": seq_id}
	if not trigger.begins_with("second_bowl_"):
		# Fail closed: a sequence that is neither story nor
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
		# Choice/resolution writers and named non-gate readers are
		# part of the same matrix (cycle2 Lane C): a flag written
		# only by a dialogue choice or a combat resolution, or read
		# only by a selector/staging API, is neither dead nor
		# read-never-set when declared here.
		var choice_sets: Array = rule.get("choice_sets", [])
		var resolution_sets: Array = rule.get("resolution_sets", [])
		var flag_readers: Dictionary = rule.get("flag_readers", {}) \
			if typeof(rule.get("flag_readers", {})) == TYPE_DICTIONARY \
			else {}
		for flag_v: Variant in requires + forbids + sets \
				+ choice_sets + resolution_sets:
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
		for flag_v: Variant in sets + choice_sets + resolution_sets:
			if not writers.has(String(flag_v)):
				writers[String(flag_v)] = []
			(writers[String(flag_v)] as Array).append(seq_id)
		for flag_v: Variant in flag_readers:
			if String(flag_readers[flag_v]).strip_edges() == "":
				failures.append("flag reader without named reader: "
					+ String(flag_v) + " in " + seq_id)
			if not readers.has(String(flag_v)):
				readers[String(flag_v)] = []
			(readers[String(flag_v)] as Array).append(seq_id)
		# Declared choice_sets must match the dialogue options'
		# authored flag sets exactly: undeclared authored sets are
		# refused by the runner, declared-but-unauthored is drift.
		var authored: Array = (_by_sequence.get(seq_id, {}) \
			as Dictionary).get("choice_set_keys", [])
		for flag_v: Variant in authored:
			if String(flag_v) not in choice_sets:
				failures.append("authored choice set undeclared: "
					+ String(flag_v) + " in " + seq_id)
		for flag_v: Variant in choice_sets:
			if String(flag_v) not in authored:
				failures.append("declared choice set unauthored: "
					+ String(flag_v) + " in " + seq_id)
		# Objective contract, when declared: closed type list,
		# failure/retry present, no hidden timers.
		if rule.has("objective"):
			var objective: Dictionary = rule["objective"] \
				if typeof(rule["objective"]) == TYPE_DICTIONARY else {}
			if String(objective.get("type", "")) not in OBJECTIVE_TYPES \
					or String(objective.get("failure", "")) == "" \
					or String(objective.get("retry", "")) == "":
				failures.append("objective contract invalid: " + seq_id)
		var kind := String(rule.get("kind", ""))
		if kind != "" and kind not in ["main", "branch", "side",
				"conditional"]:
			failures.append("rule kind outside closed list: " + seq_id)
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
		# Conditional bundles must be declared consistently in
		# dialogue data and trigger rule (legacy ids count as
		# declared in both).
		var data_conditional := bool((_by_sequence.get(seq_id, {}) \
			as Dictionary).get("conditional", false))
		var declared_conditional := bool(rule.get("conditional", false)) \
			or seq_id in CONDITIONAL_SEQUENCES
		if declared_conditional != data_conditional:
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
	var branch_count := 0
	for seq_id: String in _rules:
		if String((_rules[seq_id] as Dictionary).get("kind", "")) \
				in ["main", "branch"] \
				and seq_id not in _main_sequence_ids:
			branch_count += 1
	return {"ok": failures.is_empty(), "failures": failures,
		"counts": {"sequences": _by_sequence.size(),
			"triggers": _by_trigger.size(),
			"main_sequences": _main_sequence_ids.size(),
			"branch_sequences": branch_count}}
