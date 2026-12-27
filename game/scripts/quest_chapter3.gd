class_name Chapter3Quest
extends RefCounted
## PROTO Ch3 "What the Dead Leave" (roadmap doc06 C3, OUTLINE-ONLY):
## pure flag wiring over SaveGame state. No dialogue/canon text, no models.
## Ordered chain (doc06 §30.2): scouts name Elyra -> Corruption Severance
## limit shown (playable before death) -> corrupted sanctuary cleansed
## (existing West sanctuary, C3 adds 0 new) -> Ashwing arena -> Nia dies
## shielding Elyra -> entity notices/crystals destabilise -> survive
## Ashwing (it SURVIVES, optional Ch9 return; never "defeated") -> close.
## Vey accusation staging must never confirm creator; Maren silent:
## enforced here only as no creator-confirmation flag exists in this chain.

const CHAPTER := 3
const F_SCOUTS := "flag_ch3_scouts_named_elyra"
const F_SEVERANCE := "flag_ch3_severance_limit_shown"
const F_CLEANSED := "flag_ch3_sanctuary_cleansed"
const F_ARENA := "flag_ch3_ashwing_arena_entered"
const F_NIA := "flag_ch3_nia_shield_death"
const F_ENTITY := "flag_ch3_entity_noticed_crystals_destabilised"
const F_SURVIVED := "flag_ch3_ashwing_survived"
const F_CLOSE := "flag_ch3_close_done"
const ORDER: Array[String] = [F_SCOUTS, F_SEVERANCE, F_CLEANSED, F_ARENA,
	F_NIA, F_ENTITY, F_SURVIVED, F_CLOSE]
## World-delta key: cleansing must persist through streaming/save (C3 gate).
const DELTA_SANCTUARY := "ch3_corrupted_sanctuary"

static func _flags(state: Dictionary) -> Dictionary:
	if typeof(state.get("quest_flags")) != TYPE_DICTIONARY:
		state["quest_flags"] = {}
	return state["quest_flags"]

static func next_flag(state: Dictionary) -> String:
	var f := _flags(state)
	for flag in ORDER:
		if not bool(f.get(flag, false)):
			return flag
	return ""

## Idempotent, order-enforced. Refuses wrong chapter / skipping ahead.
static func advance(state: Dictionary, flag: String) -> Dictionary:
	if flag not in ORDER:
		return {"ok": false, "reason": "unknown_ch3_flag"}
	if bool(_flags(state).get(flag, false)):
		return {"ok": true, "reason": "already_set"}
	if int(state.get("chapter", 1)) != CHAPTER:
		return {"ok": false, "reason": "not_chapter_3"}
	if next_flag(state) != flag:
		return {"ok": false, "reason": "out_of_order_expected_" + next_flag(state)}
	_flags(state)[flag] = true
	if flag == F_CLEANSED:
		if typeof(state.get("world_deltas")) != TYPE_DICTIONARY:
			state["world_deltas"] = {}
		(state["world_deltas"] as Dictionary)[DELTA_SANCTUARY] = {"cleansed": true}
	if flag == F_CLOSE:
		state["chapter"] = 4
	return {"ok": true, "reason": ""}
