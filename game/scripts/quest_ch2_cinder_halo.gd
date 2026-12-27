class_name Ch2CinderHaloQuest
extends RefCounted
## PROTO/PREP ONLY (roadmap doc06: Ch2 prep, no gate claim, Ch2 dialogue
## not authorised). Pure flag machine over a SaveGame state Dictionary;
## no nodes/UI/dialogue text. Canon beat: Ch2 Aldenmere Marble Ruin,
## Cinder Halo first protection choice for Nia, falling masonry, succeeds
## (brief/local/anticipated). Integrator (later, disjoint) calls
## on_event() from zone triggers and persists; chapter advance stays
## SaveGame.advance_chapter(2) at close, never done here.

const PLAY_WINDOW_CHAPTER := 2
const FLAG_MILLOW_SEEN := "flag_ch2_millow_route_seen"
const FLAG_RUIN_ENTERED := "flag_ch2_aldenmere_ruin_entered"
const FLAG_MASONRY_THREAT := "flag_ch2_masonry_threat_seen"
const FLAG_PROTECT_CHOICE := "flag_ch2_protect_nia_choice_done"
const FLAG_CINDER_HALO := "flag_ch2_cinder_halo_unlocked"
const FLAG_GATE_WIDOW := "flag_ch2_gate_widow_defeated"
const FLAG_CLOSE := "flag_ch2_close_done"
## Ordered main beats; early/out-of-order events are refused, never queued.
const ORDER: Array[String] = [FLAG_MILLOW_SEEN, FLAG_RUIN_ENTERED,
	FLAG_MASONRY_THREAT, FLAG_PROTECT_CHOICE, FLAG_CINDER_HALO,
	FLAG_GATE_WIDOW, FLAG_CLOSE]
const EVENTS := {
	"enter_millow_route": FLAG_MILLOW_SEEN,
	"enter_aldenmere_ruin": FLAG_RUIN_ENTERED,
	"masonry_threat": FLAG_MASONRY_THREAT,
	"protect_nia_choice": FLAG_PROTECT_CHOICE,
	"cinder_halo_shield_succeeds": FLAG_CINDER_HALO,
	"gate_widow_defeated": FLAG_GATE_WIDOW,
	"ch2_close": FLAG_CLOSE,
}
const OBJECTIVES := {
	FLAG_MILLOW_SEEN: "obj_ch2_00_millow_route",
	FLAG_RUIN_ENTERED: "obj_ch2_01_aldenmere_ruin",
	FLAG_MASONRY_THREAT: "obj_ch2_02_masonry_threat",
	FLAG_PROTECT_CHOICE: "obj_ch2_03_protect_nia",
	FLAG_CINDER_HALO: "obj_ch2_04_cinder_halo",
	FLAG_GATE_WIDOW: "obj_ch2_05_gate_widow",
	FLAG_CLOSE: "obj_ch2_06_close",
}


static func _flags(state: Dictionary) -> Dictionary:
	if typeof(state.get("quest_flags")) != TYPE_DICTIONARY:
		state["quest_flags"] = {}
	return state["quest_flags"]


static func has(state: Dictionary, flag: String) -> bool:
	return bool(_flags(state).get(flag, false))


static func next_flag(state: Dictionary) -> String:
	for flag in ORDER:
		if not has(state, flag):
			return flag
	return ""


static func current_objective(state: Dictionary) -> String:
	if int(state.get("chapter", 1)) != PLAY_WINDOW_CHAPTER:
		return ""
	var nxt := next_flag(state)
	return String(OBJECTIVES.get(nxt, ""))


## Idempotent: replaying a done beat is ok/already_done. Refuses wrong
## chapter (early Ch1 visit = exploration only), unknown and out-of-order.
static func on_event(state: Dictionary, event: String) -> Dictionary:
	if not EVENTS.has(event):
		return {"ok": false, "reason": "unknown_event"}
	if int(state.get("chapter", 1)) != PLAY_WINDOW_CHAPTER:
		return {"ok": false, "reason": "outside_play_window_ch2"}
	var flag := String(EVENTS[event])
	if has(state, flag):
		return {"ok": true, "already_done": true, "flag": flag}
	if next_flag(state) != flag:
		return {"ok": false, "reason": "out_of_order",
			"expected": next_flag(state)}
	_flags(state)[flag] = true
	return {"ok": true, "already_done": false, "flag": flag,
		"objective": current_objective(state)}
