class_name SecondBowlQuest
extends RefCounted
## Second Bowl (canon s31) quest logic: pure functions over a SaveGame
## state Dictionary. No nodes, no UI, no main.gd dependency.
##
## INTEGRATION POINT (integrator, not edited here): connect
## DialogueBox.dialogue_finished -> on_dialogue_finished(save.state,
## sequence_id, skipped), then persist; connect choice_made ->
## apply_choice_sets(save.state, sets). on_dialogue_finished applies
## the trigger contract's sets_on_finish for main-chain sequences
## (data/dialogue/triggers_ch1.json, loaded not hardcoded: wake/
## fight/found/resonance/naming/boss/meal+west-open/close+chapter2/
## early variants), delivery/cart/complete state, journal+codex
## unlocks and the once-only reward, and marks seen itself. If
## result.retry is true (meal skipped before first viewing) do not
## persist seen; re-offer the meal interact. Start gating stays with
## the registry (requires/forbids) + can_start_sequence() for side
## sequences; conditional bundles go through select_*_line() +
## start_line(id). Pot interact calls take_pot()/return_pot();
## barks come from eligible_barks(state, DialogueBox barks).
## D12 milestone beats: an authored crystal-milestone beat grants
## via grant_milestone_beat(state, beat_id) (or declares
## grants_milestone_beats in its trigger rule, applied by
## on_dialogue_finished), then the integrator persists and re-syncs
## unlocks (story_unlocks -> apply_story_unlocks). No other caller
## may grant S2/S3.

const PLAY_WINDOW_CHAPTER := 1
## Legacy conditional bundles. New bundles declare conditional:true
## (+ start_lines) in dialogue data and conditional:true in their
## trigger rule; conditional_sequences() unions both, so adding a
## bundle is a data edit, never a guard edit (cycle2 Lane C).
const CONDITIONAL_SEQUENCES: Array[String] = [
	"sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept"]
## Sequences startable as whole scenes; anything else (main-chain ids,
## typos, line ids) is refused by can_start_sequence, never waved through.
const PLAYABLE_SEQUENCES: Array[String] = [
	"sq_second_bowl_offer", "sq_second_bowl_millow", "sq_second_bowl_ford",
	"sq_second_bowl_cart", "sq_second_bowl_complete"]
## Main-chain sequences (dialogue_ch1_main.json). The integrator
## routes EVERY dialogue finish through on_dialogue_finished, which
## applies each sequence's sets_on_finish from the trigger contract.
## Anything outside PLAYABLE + story_sequences() (line ids from
## start_line, barks, typos) is refused and never marks seen.
## story_sequences() = MAIN + trigger rules declaring kind main or
## branch (e.g. dialogue_ch1_branches.json gate/shrine/graves/
## corruption): new story sequences wire in by data alone, but a
## sequence with no trigger rule still fails closed.
const MAIN_SEQUENCES: Array[String] = [
	"ch1_wake", "ch1_first_fight", "ch1_found", "ch1_sanctuary",
	"ch1_naming", "ch1_boss_intro", "ch1_boss_outro", "ch1_briarford",
	"ch1_close", "ch1_early_briarford_solo", "ch1_early_briarford_escort",
	"ch1_early_millow_solo", "ch1_early_millow_escort",
	"ch1_early_veywatch_solo", "ch1_early_veywatch_escort"]
const JOURNAL_ACCEPT: Array[String] = [
	"jrnl_sq_west_second_bowl_title_accept", "jrnl_sq_west_second_bowl_accept"]
## Branch flag readers (cycle2 Lane C): the named later reader for
## every gate/shrine/graves choice flag. Ordered for sequential
## playback at the meal (Alba graves, Maren banner, Nia gate);
## banner/gate lines also fit road staging. Exclusive pairs list
## the positive side first: a corrupt save carrying both sides
## reads deterministically instead of speaking both variants.
## Returns [{flag, line_id, speaker, context}]; integrator plays
## each via DialogueBox.start_line, never the bundle whole.
const BRANCH_READERS: Array = [
	{"pair": ["flag_graves_tended", "flag_graves_witnessed"],
		"lines": ["ch1_reader_graves_tended",
			"ch1_reader_graves_witnessed"],
		"speaker": "alba", "contexts": ["meal"]},
	{"pair": ["flag_banner_raised", "flag_banner_left_resting"],
		"lines": ["ch1_reader_banner_raised", "ch1_reader_banner_left"],
		"speaker": "maren", "contexts": ["meal", "road"]},
	{"pair": ["flag_gate_opened_by_resonance",
			"flag_gate_opened_by_crank"],
		"lines": ["ch1_reader_gate_resonance", "ch1_reader_gate_crank"],
		"speaker": "nia", "contexts": ["meal", "road"]},
]
const OBJ_POT := "obj_sq_west_second_bowl_00_pot"
const OBJ_MILLOW := "obj_sq_west_second_bowl_01_millow"
const OBJ_FORD := "obj_sq_west_second_bowl_02_ford"
const OBJ_CART := "obj_sq_west_second_bowl_03_cart"
const OBJ_SIT := "obj_sq_west_second_bowl_04_sit"
## Trigger contract (requires/forbids/sets_on_finish per sequence).
## Loaded from data so flag wiring cannot drift from the writer
## contract; MAIN_SEQUENCES above is only the known-id guard.
const TRIGGER_RULES_PATH := "res://data/dialogue/triggers_ch1.json"
## Closed objective types (Playbook 98): no new type without a scope
## decision. Second Bowl is reach/talk/deliver/collect only; protect
## is taught in Ch.2. No timers, no hidden fail states.
const OBJECTIVE_TYPES: Array[String] = ["reach", "talk", "collect",
	"deliver", "defeat", "protect", "defend-point", "survive", "cleanse"]
const OBJECTIVE_CONTRACTS := {
	OBJ_POT: {"type": "collect", "failure": "retry_in_place",
		"retry": "pot_stays_in_kitchen_until_taken", "timer_visible": false},
	OBJ_MILLOW: {"type": "deliver", "failure": "retry_in_place",
		"retry": "pot_and_deliveries_persist", "timer_visible": false},
	OBJ_FORD: {"type": "deliver", "failure": "retry_in_place",
		"retry": "pot_and_deliveries_persist", "timer_visible": false},
	OBJ_CART: {"type": "deliver", "failure": "retry_in_place",
		"retry": "cart_waits_no_timer_no_fail", "timer_visible": false},
	OBJ_SIT: {"type": "reach", "failure": "retry_in_place",
		"retry": "table_waits_speakers_staged", "timer_visible": false},
}
static var _trigger_rules: Dictionary = {} ## sequence id -> rule dict
static var _trigger_rules_loaded := false


## Trigger rules by sequence id ({} when the contract is missing;
## main finishes then refuse rather than fake flags).
static func trigger_rules() -> Dictionary:
	if _trigger_rules_loaded:
		return _trigger_rules
	_trigger_rules_loaded = true
	if FileAccess.file_exists(TRIGGER_RULES_PATH):
		var json := JSON.new()
		if json.parse(FileAccess.get_file_as_string(TRIGGER_RULES_PATH)) == OK \
				and typeof(json.data) == TYPE_DICTIONARY:
			for rule_v: Variant in (json.data as Dictionary).get("sequences", []):
				if typeof(rule_v) == TYPE_DICTIONARY:
					var rule: Dictionary = rule_v
					_trigger_rules[String(rule.get("sequence_id", ""))] = rule
	return _trigger_rules


static func sets_on_finish(sequence_id: String) -> Array:
	var rule: Dictionary = trigger_rules().get(sequence_id, {})
	var out: Array = []
	for flag_v: Variant in rule.get("sets_on_finish", []):
		out.append(String(flag_v))
	return out


## Story sequences the start/finish guards accept: the authored
## main chain plus every trigger rule declaring kind main/branch.
## A dialogue sequence with no rule (or kind conditional/side) is
## not story-startable here, however it was loaded.
static func story_sequences() -> Array[String]:
	var out: Array[String] = []
	out.append_array(MAIN_SEQUENCES)
	for seq_id: String in trigger_rules():
		var rule: Dictionary = trigger_rules()[seq_id]
		if String(rule.get("kind", "")) in ["main", "branch"] \
				and seq_id not in out:
			out.append(seq_id)
	return out


static func is_story_sequence(sequence_id: String) -> bool:
	return sequence_id in story_sequences()


## Conditional bundles (start_line only): legacy const plus every
## trigger rule declaring conditional:true.
static func conditional_sequences() -> Array[String]:
	var out: Array[String] = []
	out.append_array(CONDITIONAL_SEQUENCES)
	for seq_id: String in trigger_rules():
		var rule: Dictionary = trigger_rules()[seq_id]
		if bool(rule.get("conditional", false)) and seq_id not in out:
			out.append(seq_id)
	return out


static func is_conditional_sequence(sequence_id: String) -> bool:
	return sequence_id in conditional_sequences()


## Flags a dialogue choice may set/clear: only those a trigger rule
## declares in choice_sets. Undeclared flag_* sets refuse, so data
## drift can never invent save state (fail closed, cycle2 Lane C).
static func declared_choice_flags() -> Array[String]:
	var out: Array[String] = []
	for seq_id: String in trigger_rules():
		var rule: Dictionary = trigger_rules()[seq_id]
		for flag_v: Variant in rule.get("choice_sets", []):
			if String(flag_v) not in out:
				out.append(String(flag_v))
	return out


## Choice flags that must land before a sequence may mark seen
## (rule choice_required_flags_any; empty = no such requirement).
static func _choice_required_any(sequence_id: String) -> Array:
	var rule: Dictionary = trigger_rules().get(sequence_id, {})
	var out: Array = []
	for flag_v: Variant in rule.get("choice_required_flags_any", []):
		out.append(String(flag_v))
	return out


static func _choice_landed(state: Dictionary, sequence_id: String) -> bool:
	var required := _choice_required_any(sequence_id)
	if required.is_empty():
		return true
	var flags := _flags(state)
	for flag_v: Variant in required:
		if bool(flags.get(String(flag_v), false)):
			return true
	return false


static func objective_contract(objective_id: String) -> Dictionary:
	var c: Dictionary = OBJECTIVE_CONTRACTS.get(objective_id, {})
	var out := c.duplicate()
	out["objective_id"] = objective_id
	return out


## Contracts for the objectives currently displayed (derived, 66 s7).
static func displayed_objective_contracts(state: Dictionary) -> Array:
	var out: Array = []
	for oid: String in displayed_objectives(state):
		out.append(objective_contract(oid))
	return out


## Objective failure (98/92): retry in place from objective start.
## Story flags, deliveries and the carried pot are never touched;
## death-to-sanctuary is SaveGame.respawn_at_sanctuary, not this.
static func fail_objective(state: Dictionary, objective_id: String,
		cause: String = "") -> Dictionary:
	if objective_id not in displayed_objectives(state):
		return {"ok": false, "reason": "objective_not_current",
			"retry": false}
	var c := objective_contract(objective_id)
	return {"ok": true, "reason": "", "retry": true,
		"objective_id": objective_id, "type": String(c.get("type", "")),
		"failure": String(c.get("failure", "retry_in_place")),
		"retry_rule": String(c.get("retry", "")),
		"cause": cause, "story_flags_changed": false}


## Main-chain start gate from the trigger contract (66 s6/s8):
## requires all set, forbids all unset. The finish hook enforces the
## same gate, so a fresh save can never skip to meal/close by firing
## a finish out of order (registry trust alone was a soft-skip hole).
static func can_start_main_sequence(state: Dictionary,
		sequence_id: String) -> Dictionary:
	if is_conditional_sequence(sequence_id):
		return {"ok": false,
			"reason": "conditional_bundle_start_line_only",
			"missing": [], "forbidden": []}
	if not is_story_sequence(sequence_id):
		return {"ok": false, "reason": "not_main_sequence",
			"missing": [], "forbidden": []}
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1",
			"missing": [], "forbidden": []}
	var rule: Dictionary = trigger_rules().get(sequence_id, {})
	if rule.is_empty():
		return {"ok": false, "reason": "trigger_rule_missing",
			"missing": [], "forbidden": []}
	# repeat=once beats: the seen list is the once-only record
	# (flags alone cannot enforce it for ch1_boss_intro, which sets
	# no flag of its own). Two exemptions, both anti-soft-lock:
	# repeat_until_resolved sequences (corruption pocket) re-fire
	# until their forbids flag lands; and a choice beat seen
	# without its choice landing (skipped/legacy save) re-offers
	# instead of locking the gate/shrine/graves choice forever.
	var seen: Variant = state.get("seen_dialogue", [])
	if String(rule.get("repeat", "once")) == "once" \
			and typeof(seen) == TYPE_ARRAY \
			and (seen as Array).has(sequence_id) \
			and _choice_landed(state, sequence_id):
		return {"ok": false, "reason": "already_seen",
			"missing": [], "forbidden": []}
	var flags := _flags(state)
	var missing: Array[String] = []
	for f_v: Variant in rule.get("requires_flags", []):
		if not bool(flags.get(String(f_v), false)):
			missing.append(String(f_v))
	var forbidden: Array[String] = []
	for f_v: Variant in rule.get("forbids_flags", []):
		if bool(flags.get(String(f_v), false)):
			forbidden.append(String(f_v))
	if not missing.is_empty():
		return {"ok": false, "reason": "requires_flags_missing",
			"missing": missing, "forbidden": forbidden}
	if not forbidden.is_empty():
		return {"ok": false, "reason": "forbids_flags_present",
			"missing": missing, "forbidden": forbidden}
	return {"ok": true, "reason": "", "missing": missing,
		"forbidden": forbidden}


static func is_retired(state: Dictionary) -> bool:
	return int(state.get("chapter", 1)) != PLAY_WINDOW_CHAPTER


## Story unlock derivation (canon unlock order, inventory PH-CODE-06):
## Dual Blades from spawn, Dawnbrand Arc (Dual S1) only at the
## sanctuary resonance flag, Sword Ch.2, Scythe Ch.4, ultimates
## Ch.8. Pure over save state so any combat path can gate
## form/skill/ultimate input on the same truth. S2/S3 read the
## save's skill_milestones tiers (systems cycle2: 1 = S2, 2 = S3;
## SaveGame.skill_milestone sanitises corrupt tiers to locked).
## A milestone earned before its form/S1 unlock stays recorded in
## the save but reports 0 slots here: skill_slots is a contiguous
## count, so reporting S2 early would also unlock Dawnbrand Arc
## (Dual slot 0, resonance-only) as a side effect.
const FORM_IDS: Array[String] = ["dual_blades", "sword", "scythe"]
const FORM_UNLOCK_CHAPTER := {"dual_blades": 1, "sword": 2, "scythe": 4}
const ULTIMATE_UNLOCK_CHAPTER := 8


static func story_unlocks(state: Dictionary) -> Dictionary:
	var chapter := int(state.get("chapter", 1))
	var resonance := bool(_flags(state).get(
		"flag_dawnbrand_resonance_done", false))
	var forms: Array[String] = []
	for form_id: String in FORM_IDS:
		if chapter >= int(FORM_UNLOCK_CHAPTER[form_id]):
			forms.append(form_id)
	var slots: Dictionary = {}
	for form_id: String in FORM_IDS:
		var s1 := resonance if form_id == "dual_blades" \
				else chapter >= int(FORM_UNLOCK_CHAPTER[form_id])
		slots[form_id] = mini(3, 1 + SaveGame.skill_milestone(
				state, form_id)) if s1 else 0
	return {
		"chapter": chapter,
		"forms": forms,
		"dawnbrand_arc": resonance,
		"skill_slots": slots,
		"ultimate": chapter >= ULTIMATE_UNLOCK_CHAPTER,
	}


static func can_use_form(state: Dictionary, form_id: String) -> bool:
	return form_id in (story_unlocks(state)["forms"] as Array)


static func can_use_skill(state: Dictionary, form_id: String,
		slot: int) -> bool:
	if slot < 0 or slot > 2 or not can_use_form(state, form_id):
		return false
	var slots: Dictionary = story_unlocks(state)["skill_slots"]
	return slot < int(slots.get(form_id, 0))


static func can_use_ultimate(state: Dictionary) -> bool:
	return bool(story_unlocks(state)["ultimate"])


## D12 S2/S3 crystal-milestone beats (proposal B, user-approved
## 2026-12-28). Canon: Skill 2/3 unlock by crystal upgrade /
## skill-tree milestones in the same arc as the form, player-paced
## with resonance flavour only, never scripted story beats
## (gdd s27.2/s28.1; exact nodes = progression ticket, still owed).
## Beat ids are stable generic placeholders (code/tests only, never
## player-facing text) until canon names the nodes; renaming an id
## after saves carry its mirror flag would orphan that flag, so ids
## are append-only. skill_milestones tier is the unlock source of
## truth; the mirror flag exists only so dialogue/bark gating can
## read the beat like any other story flag — derivation never reads
## it, so a flag without the tier unlocks nothing.
const MILESTONE_BEATS := {
	"milestone_dual_blades_s2": {"form_id": "dual_blades", "tier": 1,
		"flag": "flag_milestone_dual_blades_s2_done"},
	"milestone_dual_blades_s3": {"form_id": "dual_blades", "tier": 2,
		"flag": "flag_milestone_dual_blades_s3_done"},
	"milestone_sword_s2": {"form_id": "sword", "tier": 1,
		"flag": "flag_milestone_sword_s2_done"},
	"milestone_sword_s3": {"form_id": "sword", "tier": 2,
		"flag": "flag_milestone_sword_s3_done"},
	"milestone_scythe_s2": {"form_id": "scythe", "tier": 1,
		"flag": "flag_milestone_scythe_s2_done"},
	"milestone_scythe_s3": {"form_id": "scythe", "tier": 2,
		"flag": "flag_milestone_scythe_s3_done"},
}


static func milestone_beat(beat_id: String) -> Dictionary:
	return (MILESTONE_BEATS.get(beat_id, {}) as Dictionary).duplicate()


## Milestone beats a main-chain dialogue sequence grants on finish,
## from its trigger rule (grants_milestone_beats; side sequences
## grant via grant_milestone_beat directly). No Ch.1 rule declares
## any: Ch.1 stays Dual + Dawnbrand by design.
static func grants_on_finish(sequence_id: String) -> Array:
	var rule: Dictionary = trigger_rules().get(sequence_id, {})
	var out: Array = []
	for beat_v: Variant in rule.get("grants_milestone_beats", []):
		out.append(String(beat_v))
	return out


## The only S2/S3 grant path: authored milestone beat -> here ->
## save tier + mirror flag. Idempotent and once-only: replaying a
## landed beat is a no-op success (granted=false), so unlock
## presentation keyed on granted fires exactly once. S3 before S2
## refuses and records nothing (one verb at a time, s27.2); unknown
## beat ids fail closed. A beat earned before its form/S1 unlock
## still records — story_unlocks hides it until S1 lands, so it can
## never leak Dawnbrand Arc. Returns {ok, reason, granted, beat_id,
## form_id, tier, flag}; the caller logs/persists (pure logic here).
static func grant_milestone_beat(state: Dictionary,
		beat_id: String) -> Dictionary:
	var beat := milestone_beat(beat_id)
	if beat.is_empty():
		return {"ok": false, "reason": "unknown_milestone_beat",
			"granted": false, "beat_id": beat_id}
	var form_id := String(beat["form_id"])
	var tier := int(beat["tier"])
	var current := SaveGame.skill_milestone(state, form_id)
	if tier == 2 and current < 1:
		return {"ok": false, "reason": "requires_s2_milestone_first",
			"granted": false, "beat_id": beat_id,
			"form_id": form_id, "tier": tier}
	var rose := SaveGame.grant_skill_milestone(state, form_id, tier)
	# Mirror flag reconciles even on replay (tier landed via an
	# older save path): flag follows tier, never the reverse.
	_flags(state)[String(beat["flag"])] = true
	return {"ok": true, "reason": "" if rose else "already_granted",
		"granted": rose, "beat_id": beat_id, "form_id": form_id,
		"tier": SaveGame.skill_milestone(state, form_id),
		"flag": String(beat["flag"])}


static func quest(state: Dictionary) -> Dictionary:
	return (state.get("quests", {}) as Dictionary).get(
		SaveGame.QUEST_ID_SECOND_BOWL, {})


static func _flags(state: Dictionary) -> Dictionary:
	if typeof(state.get("quest_flags")) != TYPE_DICTIONARY:
		state["quest_flags"] = {}
	return state["quest_flags"]


static func _write_quest(state: Dictionary, q: Dictionary) -> void:
	if typeof(state.get("quests")) != TYPE_DICTIONARY:
		state["quests"] = {}
	(state["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = \
		SaveGame._validate_quest(q)


static func _unlock(state: Dictionary, key: String, entry_id: String) -> bool:
	if typeof(state.get(key)) != TYPE_ARRAY:
		state[key] = []
	var ids: Array = state[key]
	if ids.has(entry_id):
		return false
	ids.append(entry_id)
	return true


static func can_offer(state: Dictionary) -> bool:
	var flags := _flags(state)
	return not is_retired(state) \
		and bool(flags.get("flag_first_meal_done", false)) \
		and bool(flags.get("flag_region_west_open", false)) \
		and String(quest(state).get("state", "not_offered")) in ["not_offered", "offered"]


## Gate for DialogueBox.start_sequence. Conditional bundles are refused:
## their lines are mutually exclusive and must be selected singly.
static func can_start_sequence(state: Dictionary, sequence_id: String) -> Dictionary:
	if is_conditional_sequence(sequence_id):
		return {"ok": false, "reason": "conditional_bundle_start_line_only"}
	if is_story_sequence(sequence_id):
		# Main/branch story beats share the trigger-contract gate,
		# whichever entry point the integrator calls.
		return can_start_main_sequence(state, sequence_id)
	if sequence_id not in PLAYABLE_SEQUENCES:
		return {"ok": false, "reason": "not_second_bowl_sequence"}
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1"}
	var q := quest(state)
	var qstate := String(q.get("state", "not_offered"))
	match sequence_id:
		"sq_second_bowl_offer":
			if not can_offer(state):
				return {"ok": false, "reason": "offer_gate_closed"}
		"sq_second_bowl_millow", "sq_second_bowl_ford":
			if qstate != "active" or String(q.get("pot", "")) != "carried":
				return {"ok": false, "reason": "delivery_requires_active_carried_pot"}
			# repeat=once (trigger contract): a fed door never
			# replays its delivery scene while the pot is carried
			# on to the other door.
			var delivered_key := "delivered_millow" \
				if sequence_id.ends_with("millow") else "delivered_ford"
			if bool(q.get(delivered_key, false)):
				return {"ok": false, "reason": "already_delivered"}
		"sq_second_bowl_cart":
			if qstate != "active" or not bool(q.get("delivered_millow", false)) \
					or not bool(q.get("delivered_ford", false)):
				return {"ok": false, "reason": "cart_requires_both_deliveries"}
			if bool(q.get("cart_home", false)):
				return {"ok": false, "reason": "cart_already_home"}
		"sq_second_bowl_complete":
			if qstate == "complete":
				return {"ok": false, "reason": "already_complete"}
			if qstate != "active" or not bool(q.get("cart_home", false)):
				return {"ok": false, "reason": "complete_requires_cart_home"}
			# Staging (quest data): both speakers physically at
			# Briarford, no teleporting. SaveGame backfills both
			# when cart_home lands, so this only refuses raw states
			# where arrival was never recorded.
			if not bool(q.get("npc_trader_at_briarford", false)) \
					or not bool(q.get("npc_repairer_at_briarford", false)):
				return {"ok": false,
					"reason": "complete_requires_npcs_at_briarford"}
	return {"ok": true, "reason": ""}


## Displayed objectives, derived from delivered_* bools: both pending
## deliveries show together, in either order. Never objective_index.
static func displayed_objectives(state: Dictionary) -> Array[String]:
	var out: Array[String] = []
	var q := quest(state)
	if String(q.get("state", "")) != "active" or is_retired(state):
		return out
	if bool(q.get("cart_home", false)):
		out.append(OBJ_SIT)
	elif bool(q.get("delivered_millow", false)) and bool(q.get("delivered_ford", false)):
		out.append(OBJ_CART)
	elif String(q.get("pot", "kitchen")) != "carried":
		out.append(OBJ_POT)
	else:
		if not bool(q.get("delivered_millow", false)):
			out.append(OBJ_MILLOW)
		if not bool(q.get("delivered_ford", false)):
			out.append(OBJ_FORD)
	return out


## Pot interact (quest data transition take_pot_interact): the only
## writer of pot=carried. Refuses unless active with pot in kitchen.
static func take_pot(state: Dictionary) -> Dictionary:
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1"}
	var q := quest(state).duplicate()
	if String(q.get("state", "")) != "active":
		return {"ok": false, "reason": "pot_requires_active_quest"}
	if String(q.get("pot", "kitchen")) != "kitchen":
		return {"ok": false, "reason": "pot_not_in_kitchen"}
	q["pot"] = "carried"
	_write_quest(state, q)
	return {"ok": true, "reason": ""}


## Leaving/dropping returns the pot to the kitchen, never deletes
## it (deliveries persist). No-op refusal when not carried.
static func return_pot(state: Dictionary) -> Dictionary:
	if is_retired(state):
		# Retirement (s31.3): quest/table/cart state persists
		# untouched in ch2+, pot included.
		return {"ok": false, "reason": "play_window_retired_ch1"}
	var q := quest(state).duplicate()
	if String(q.get("pot", "")) != "carried" \
			or String(q.get("state", "")) == "complete":
		return {"ok": false, "reason": "pot_not_carried"}
	q["pot"] = "kitchen"
	_write_quest(state, q)
	return {"ok": true, "reason": ""}


## DialogueBox.choice_made sets applier. Authored set kinds:
## {quest_state: active|offered} (Second Bowl offer, routed through
## accept()/defer() so journal unlocks and the opens-after gate
## always apply), objective_index 0, and boolean flag_* sets a
## trigger rule declares in choice_sets (gate/shrine/graves/
## corruption choices; false clears an exclusive sibling or a
## stale engaged/marked state). Everything is validated before
## anything applies, and the quest transition runs before flag
## writes, so a refused choice never half-lands. Unknown
## keys/values refuse (fail closed).
static func apply_choice_sets(state: Dictionary, sets: Dictionary) -> Dictionary:
	if sets.is_empty():
		return {"ok": true, "reason": "no_sets"}
	var declared := declared_choice_flags()
	var flag_sets: Dictionary = {}
	for key: String in sets:
		if key in ["quest_state", "objective_index"]:
			continue
		if key in declared and typeof(sets[key]) == TYPE_BOOL:
			flag_sets[key] = bool(sets[key])
		else:
			return {"ok": false, "reason": "unknown_choice_set",
				"key": key}
	if not flag_sets.is_empty() and is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1"}
	# The only authored objective_index set is 0 (offer accept).
	# Anything else is data drift: refuse instead of silently
	# ignoring it while applying the quest_state half.
	if sets.has("objective_index"):
		var oi: Variant = sets["objective_index"]
		if (typeof(oi) != TYPE_INT and typeof(oi) != TYPE_FLOAT) \
				or float(oi) != 0.0:
			return {"ok": false,
				"reason": "unknown_objective_index_set",
				"value": oi}
	var quest_result: Dictionary = {"ok": true, "reason": ""}
	match String(sets.get("quest_state", "")):
		"active":
			quest_result = accept(state)
		"offered":
			quest_result = defer(state)
		"":
			quest_result = {"ok": true, "reason": "no_quest_state_set"}
		_:
			return {"ok": false, "reason": "unknown_quest_state_set",
				"value": String(sets.get("quest_state", ""))}
	if not bool(quest_result.get("ok", false)):
		return quest_result
	var applied: Array[String] = []
	for flag: String in flag_sets:
		_flags(state)[flag] = bool(flag_sets[flag])
		applied.append(flag)
	quest_result["applied_flags"] = applied
	return quest_result


## Machine-readable bark eligibility (data gate fields, not the
## prose `gate` string): requires_flags all set, quest state in
## quest_states, pot match when declared. Returns eligible bark
## ids in authored order; rotation/cooldown is session state for
## the integrator. Retired chapter: no Ch.1 barks, ever.
static func eligible_barks(state: Dictionary, barks: Array) -> Array[String]:
	var out: Array[String] = []
	if is_retired(state):
		return out
	var flags := _flags(state)
	var q := quest(state)
	for bark_v: Variant in barks:
		if typeof(bark_v) != TYPE_DICTIONARY:
			continue
		var bark: Dictionary = bark_v
		var eligible := true
		for flag_v: Variant in bark.get("requires_flags", []):
			if not bool(flags.get(String(flag_v), false)):
				eligible = false
		var states: Array = bark.get("quest_states", [])
		if not states.is_empty() \
				and String(q.get("state", "not_offered")) not in states:
			eligible = false
		if bark.has("pot") and String(q.get("pot", "kitchen")) != String(bark["pot"]):
			eligible = false
		if eligible and String(bark.get("id", "")) != "":
			out.append(String(bark["id"]))
	return out


static func accept(state: Dictionary) -> Dictionary:
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1"}
	var q := quest(state).duplicate()
	if String(q.get("state", "")) not in ["not_offered", "offered"]:
		return {"ok": false, "reason": "not_offerable"}
	# Same opens-after gate as the offer itself (canon s31.1): accept
	# must never activate the quest before the first meal + west open,
	# even if a choice signal fires out of sequence.
	if not can_offer(state):
		return {"ok": false, "reason": "offer_gate_closed"}
	q["state"] = "active"
	_write_quest(state, q)
	for jid: String in JOURNAL_ACCEPT:
		_unlock(state, "journal_unlocked", jid)
	return {"ok": true, "reason": ""}


static func defer(state: Dictionary) -> Dictionary:
	var q := quest(state).duplicate()
	if String(q.get("state", "")) in ["not_offered", "offered"] and can_offer(state):
		q["state"] = "offered"
		_write_quest(state, q)
		return {"ok": true, "reason": "deferred"}
	return {"ok": false, "reason": "not_offerable"}


static func abandon(state: Dictionary) -> Dictionary:
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1"}
	var q := quest(state).duplicate()
	if String(q.get("state", "")) != "active":
		return {"ok": false, "reason": "not_active"}
	q["state"] = "abandoned"
	q["pot"] = "kitchen" # deliveries/cart persist; pot never deletes
	_write_quest(state, q)
	_unlock(state, "journal_unlocked", "jrnl_sq_west_second_bowl_abandon")
	return {"ok": true, "reason": ""}


static func reaccept(state: Dictionary) -> Dictionary:
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1"}
	var q := quest(state).duplicate()
	if String(q.get("state", "")) != "abandoned":
		return {"ok": false, "reason": "not_abandoned"}
	# Same opens-after gate as accept(): a raw abandoned state
	# must never activate the quest before meal + west-open.
	var flags := _flags(state)
	if not bool(flags.get("flag_first_meal_done", false)) \
			or not bool(flags.get("flag_region_west_open", false)):
		return {"ok": false, "reason": "offer_gate_closed"}
	q["state"] = "active"
	_write_quest(state, q)
	return {"ok": true, "reason": "", "line_id": select_reaccept_line(state)}


## One progress line for Alba talk, or "" when none applies.
static func select_progress_line(state: Dictionary) -> String:
	if is_retired(state):
		return ""
	var q := quest(state)
	var delivered := int(bool(q.get("delivered_millow", false))) \
		+ int(bool(q.get("delivered_ford", false)))
	match String(q.get("state", "")):
		"offered":
			return "dlg_sq_west_second_bowl_reoffer_01"
		"active":
			if bool(q.get("cart_home", false)):
				return "dlg_sq_west_second_bowl_prog_03a"
			if delivered == 2:
				return "dlg_sq_west_second_bowl_prog_02a"
			if delivered == 1:
				return "dlg_sq_west_second_bowl_prog_01a"
			return "dlg_sq_west_second_bowl_prog_00a" \
				if String(q.get("pot", "")) == "carried" \
				else "dlg_sq_west_second_bowl_prog_00b"
	return ""


static func select_abandon_line(state: Dictionary) -> String:
	if is_retired(state) or String(quest(state).get("state", "")) != "abandoned":
		return ""
	var q := quest(state)
	var delivered := int(bool(q.get("delivered_millow", false))) \
		+ int(bool(q.get("delivered_ford", false)))
	return ["dlg_sq_west_second_bowl_abandon_00",
		"dlg_sq_west_second_bowl_abandon_01",
		"dlg_sq_west_second_bowl_abandon_02"][delivered]


static func select_reaccept_line(state: Dictionary) -> String:
	if is_retired(state):
		return ""
	var q := quest(state)
	# Preview while abandoned, line to play once reaccept() has
	# flipped the quest active; never for not-offered/complete.
	if String(q.get("state", "")) not in ["abandoned", "active"]:
		return ""
	if bool(q.get("cart_home", false)):
		return "dlg_sq_west_second_bowl_reaccept_03"
	var delivered := int(bool(q.get("delivered_millow", false))) \
		+ int(bool(q.get("delivered_ford", false)))
	return ["dlg_sq_west_second_bowl_reaccept_00",
		"dlg_sq_west_second_bowl_reaccept_01",
		"dlg_sq_west_second_bowl_reaccept_02"][delivered]



static func branch_reader_lines(state: Dictionary,
		context: String = "meal") -> Array:
	var out: Array = []
	if is_retired(state):
		return out
	var flags := _flags(state)
	for reader_v: Variant in BRANCH_READERS:
		var reader: Dictionary = reader_v
		if context not in (reader["contexts"] as Array):
			continue
		var pair: Array = reader["pair"]
		for i: int in pair.size():
			if bool(flags.get(String(pair[i]), false)):
				out.append({"flag": String(pair[i]),
					"line_id": String((reader["lines"] as Array)[i]),
					"speaker": String(reader["speaker"]),
					"context": context})
				break # one side per pair, ever
	return out


## Remnant entry variant from the resonance-gate method (reader
## for flag_resonance_gate_open + method flags). Resonance wins a
## corrupt both-set save (the Remnant heard her: alerted).
## gate_not_opened = gate beat not landed yet; staging must not
## fake a method. World staging of alerted/quiet is integrator.
static func boss_entry_variant(state: Dictionary) -> Dictionary:
	var flags := _flags(state)
	if bool(flags.get("flag_gate_opened_by_resonance", false)):
		return {"variant": "alerted", "gate_open": true,
			"method": "resonance"}
	if bool(flags.get("flag_gate_opened_by_crank", false)):
		return {"variant": "quiet", "gate_open": true,
			"method": "crank"}
	return {"variant": "gate_not_opened",
		"gate_open": bool(flags.get("flag_resonance_gate_open", false)),
		"method": ""}


## Corruption pocket state (single authored Ch1 pocket; reader
## for engaged/marked/cleansed). Precedence cleansed > engaged >
## marked > untouched, so stale lower states never mask progress.
static func corruption_pocket_state(state: Dictionary) -> String:
	var flags := _flags(state)
	if bool(flags.get("flag_corruption_pocket_cleansed", false)):
		return "cleansed"
	if bool(flags.get("flag_corruption_pocket_engaged", false)):
		return "engaged"
	if bool(flags.get("flag_corruption_pocket_marked", false)):
		return "marked"
	return "untouched"


## Pocket fight outcome, called by combat/integrator. Win:
## cleansed lands, engaged/marked clear. Lose/flee: engaged
## clears only — the pocket stays retryable in place, no timer,
## no penalty, never retry-locked. Refuses when not engaged, so
## a stray outcome can never fake a cleanse.
static func resolve_corruption_pocket(state: Dictionary,
		cleansed: bool) -> Dictionary:
	if is_retired(state):
		return {"ok": false, "reason": "play_window_retired_ch1",
			"pocket_state": corruption_pocket_state(state)}
	if corruption_pocket_state(state) != "engaged":
		return {"ok": false, "reason": "pocket_not_engaged",
			"pocket_state": corruption_pocket_state(state)}
	var flags := _flags(state)
	flags["flag_corruption_pocket_engaged"] = false
	if cleansed:
		flags["flag_corruption_pocket_cleansed"] = true
		flags["flag_corruption_pocket_marked"] = false
	return {"ok": true, "reason": "",
		"pocket_state": corruption_pocket_state(state),
		"retry": not cleansed}


## Dialogue-completion hook (data-side sets_on_finish). Skip-safe:
## offer skip = defer; delivery/cart/complete skip still applies the
## physical beat already interacted with; meal skip before first viewing
## applies nothing and asks for retry so the gate flag is never faked.
## Main-chain ids apply sets_on_finish; unknown/line ids refuse.
## Returns {ok, reason, retry, applied:Array[String]}.
static func on_dialogue_finished(state: Dictionary, sequence_id: String,
		skipped: bool) -> Dictionary:
	var applied: Array[String] = []
	if is_conditional_sequence(sequence_id):
		return {"ok": false, "reason": "conditional_bundle_start_line_only",
			"retry": false, "applied": applied}
	if sequence_id not in PLAYABLE_SEQUENCES \
			and not is_story_sequence(sequence_id):
		# Unknown/line/bark id: refuse, never pollute seen_dialogue
		# (a start_line finish reports its line id here).
		return {"ok": false, "reason": "unknown_sequence",
			"retry": false, "applied": applied}
	if is_retired(state):
		# s31.3: ch1 text/reward/journal/codex never unlock late. Quest
		# state, table and cart persist untouched for an aged pass.
		return {"ok": false, "reason": "play_window_retired_ch1",
			"retry": false, "applied": applied}
	if typeof(state.get("seen_dialogue")) != TYPE_ARRAY:
		state["seen_dialogue"] = []
	var seen: Array = state["seen_dialogue"]
	var q := quest(state).duplicate()
	if is_story_sequence(sequence_id):
		var gate := can_start_main_sequence(state, sequence_id)
		if not bool(gate["ok"]):
			# Choice beats set their forbids flags mid-sequence
			# (choice_made fires before dialogue_finished), so at
			# finish the gate sees its own choice as forbidden.
			# That is the landed beat, not an out-of-order finish:
			# proceed to mark seen when nothing is missing and
			# every forbidden flag is this sequence's own declared
			# choice set. (Main beats set flags on finish, so
			# their forbids are still unset at this check.)
			var rule: Dictionary = trigger_rules().get(sequence_id, {})
			var own_choice: Array = rule.get("choice_sets", [])
			var own_forbidden_only := not _choice_required_any(
				sequence_id).is_empty() \
				and _choice_landed(state, sequence_id) \
				and (gate["missing"] as Array).is_empty()
			for f_v: Variant in gate["forbidden"]:
				if String(f_v) not in own_choice:
					own_forbidden_only = false
			if not own_forbidden_only:
				# Idempotent replay of a landed beat is a no-op
				# success; anything else out of order refuses and
				# changes nothing (no flags, no seen pollution, no
				# chapter advance).
				var landed := seen.has(sequence_id) \
					and _choice_landed(state, sequence_id)
				for f_v: Variant in sets_on_finish(sequence_id):
					landed = landed and bool(
						_flags(state).get(String(f_v), false))
				if landed:
					return {"ok": true, "reason": "already_done",
						"retry": false, "applied": applied}
				return {"ok": false, "reason": String(gate["reason"]),
					"retry": false, "applied": applied,
					"missing": gate["missing"],
					"forbidden": gate["forbidden"]}
		if not _choice_landed(state, sequence_id):
			# Choice beat finished without its choice landing
			# (skipped past the choice, or UI/data drift): never
			# mark seen, never fake the flag — re-offer the beat.
			# Same anti-soft-lock rule as the meal skip below.
			return {"ok": false,
				"reason": "choice_not_landed_retry",
				"retry": true, "applied": applied}
	# D12 grants declared by the trigger rule are pre-validated
	# before anything applies: an unknown beat id or an S3 without
	# its S2 (counting grants earlier in the same list) refuses the
	# whole finish atomically — data drift must never half-land a
	# beat or silently lock a skill. Replay of a landed sequence
	# returned above, so a grant added to data later never backfills
	# an already-seen beat (backfill policy: none).
	var milestone_grants: Array = grants_on_finish(sequence_id) \
		if is_story_sequence(sequence_id) else []
	if not milestone_grants.is_empty():
		var sim_tiers: Dictionary = {}
		for form_id: String in FORM_IDS:
			sim_tiers[form_id] = SaveGame.skill_milestone(state, form_id)
		for beat_v: Variant in milestone_grants:
			var beat := milestone_beat(String(beat_v))
			if beat.is_empty():
				return {"ok": false, "reason": "unknown_milestone_beat",
					"retry": false, "applied": applied}
			var beat_form := String(beat["form_id"])
			if int(beat["tier"]) == 2 and int(sim_tiers[beat_form]) < 1:
				return {"ok": false,
					"reason": "requires_s2_milestone_first",
					"retry": false, "applied": applied}
			sim_tiers[beat_form] = maxi(int(sim_tiers[beat_form]),
				int(beat["tier"]))

	match sequence_id:
		"ch1_briarford":
			if skipped and not seen.has(sequence_id):
				return {"ok": false, "reason": "meal_skipped_before_first_viewing",
					"retry": true, "applied": applied}
			_flags(state)["flag_first_meal_done"] = true
			applied.append("flag_first_meal_done")
			# First meal opens the West atomically (§36); boss/outro never sets this.
			_flags(state)["flag_region_west_open"] = true
			applied.append("flag_region_west_open")
		"sq_second_bowl_offer":
			if skipped:
				var d := defer(state)
				if bool(d["ok"]):
					applied.append("quest_deferred_skip_as_defer")
				else:
					return {"ok": false, "reason": String(d["reason"]),
						"retry": false, "applied": applied}
			elif String(q.get("state", "")) in ["not_offered", "offered"]:
				# Watched to the end without accept/defer landing (or a
				# finish fired out of sequence): only a gate-open offer
				# may mark seen / move to offered. Refusing keeps the
				# Alba talk re-offerable instead of faking the beat.
				if not can_offer(state):
					return {"ok": false, "reason": "offer_gate_closed",
						"retry": false, "applied": applied}
				if String(q.get("state", "")) == "not_offered":
					q["state"] = "offered"
					_write_quest(state, q)
					applied.append("quest_offered")
			elif String(q.get("state", "")) != "active":
				# Accept lands during the sequence, so an active quest
				# finishing the offer scene is the normal path; an
				# abandoned/complete quest finishing it is out of order.
				return {"ok": false, "reason": "offer_not_offerable",
					"retry": false, "applied": applied}
		"sq_second_bowl_millow", "sq_second_bowl_ford":
			var key := "delivered_millow" if sequence_id.ends_with("millow") \
				else "delivered_ford"
			if String(q.get("state", "")) != "active":
				return {"ok": false, "reason": "delivery_not_active",
					"retry": false, "applied": applied}
			# Mirror can_start_sequence at finish time: a pending door
			# is only fed while the pot is actually carried (abandon /
			# pot-return between start and finish must not fake it).
			# An already-fed door re-finishing stays a harmless no-op.
			if not bool(q.get(key, false)) \
					and String(q.get("pot", "")) != "carried":
				return {"ok": false,
					"reason": "delivery_requires_carried_pot",
					"retry": false, "applied": applied}
			if not bool(q.get(key, false)):
				var first_errand := not bool(q.get("delivered_millow", false)) \
						and not bool(q.get("delivered_ford", false))
				q[key] = true
				_write_quest(state, q)
				if first_errand:
					# Canon s36.2 Seraphine trace: first errand only,
					# journal records only "unknown" (no reveal).
					_unlock(state, "journal_unlocked",
							"jrnl_sq_west_second_bowl_sanctuary_light")
				_unlock(state, "journal_unlocked",
					"jrnl_sq_west_second_bowl_millow" if key == "delivered_millow"
					else "jrnl_sq_west_second_bowl_ford")
				applied.append(key)
		"sq_second_bowl_cart":
			if String(q.get("state", "")) != "active" \
					or not bool(q.get("delivered_millow", false)) \
					or not bool(q.get("delivered_ford", false)):
				return {"ok": false, "reason": "cart_requires_both_deliveries",
					"retry": false, "applied": applied}
			if not bool(q.get("cart_home", false)):
				q["cart_home"] = true
				# Trader travels WITH the cart; repairer arrival is
				# backfilled by SaveGame._validate_quest on write.
				q["npc_trader_at_briarford"] = true
				_write_quest(state, q)
				_unlock(state, "journal_unlocked", "jrnl_sq_west_second_bowl_cart")
				applied.append("cart_home")
		"sq_second_bowl_complete":
			if String(q.get("state", "")) == "complete" \
					and bool(q.get("reward_granted", false)):
				applied.append("reward_already_granted_noop")
			elif String(q.get("state", "")) != "active" \
					or not bool(q.get("cart_home", false)):
				return {"ok": false, "reason": "complete_requires_cart_home",
					"retry": false, "applied": applied}
			elif not bool(q.get("npc_trader_at_briarford", false)) \
					or not bool(q.get("npc_repairer_at_briarford", false)):
				# Speakers must be staged at Briarford (quest data);
				# cart finish + save backfill record arrival, so a
				# raw state missing them never fakes the scene.
				return {"ok": false,
					"reason": "complete_requires_npcs_at_briarford",
					"retry": false, "applied": applied}
			else:
				q["state"] = "complete"
				q["pot"] = "returned"
				q["reward_granted"] = true
				_write_quest(state, q)
				_flags(state)[SaveGame.COMPLETION_FLAG_SECOND_BOWL] = true
				_flags(state)["flag_shared_table_set"] = true
				_unlock(state, "journal_unlocked",
					SaveGame.JOURNAL_SECOND_BOWL_TITLE_COMPLETE)
				_unlock(state, "journal_unlocked",
					SaveGame.JOURNAL_SECOND_BOWL_COMPLETE)
				_unlock(state, "codex_unlocked", SaveGame.CODEX_SECOND_BOWL)
				applied.append("quest_complete_reward_granted_once")
		_:
			# Main chain + early variants: apply the trigger
			# contract's sets_on_finish (loaded data, not a second
			# hardcoded copy). Requires/forbids were enforced above
			# by can_start_main_sequence; the registry gates start too.
			# Skip applies too (skip visibility is UI policy,
			# allowed_after_first_viewing) except the meal retry
			# above. Missing contract = refuse, never fake flags.
			if not trigger_rules().has(sequence_id):
				return {"ok": false, "reason": "trigger_rule_missing",
					"retry": false, "applied": applied}
			for flag_v: Variant in sets_on_finish(sequence_id):
				var flag := String(flag_v)
				if not bool(_flags(state).get(flag, false)):
					_flags(state)[flag] = true
					applied.append(flag)
			if sequence_id == "ch1_close" \
					and int(state.get("chapter", 1)) == PLAY_WINDOW_CHAPTER:
				# Chapter advance is part of the close beat;
				# SaveGame.validate re-derives it for legacy saves.
				state["chapter"] = PLAY_WINDOW_CHAPTER + 1
				applied.append("chapter_advanced_to_2")

	# Pre-validated D12 grants land with the beat (skip follows the
	# same policy as sets_on_finish). applied carries the beat id
	# only when the tier actually rose: that entry is the caller's
	# once-only unlock-presentation/log token.
	for beat_v: Variant in milestone_grants:
		var grant := grant_milestone_beat(state, String(beat_v))
		if bool(grant["granted"]):
			applied.append(String(beat_v))

	if not seen.has(sequence_id):
		seen.append(sequence_id)
	return {"ok": true, "reason": "", "retry": false, "applied": applied}
