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


## Closed objective types (98). Protect-Nia failure is a retry,
## never a canon death; her canon death is authored Ch.3 story.
const OBJECTIVE_TYPES: Array[String] = ["reach", "talk", "collect",
	"deliver", "defeat", "protect", "defend-point", "survive", "cleanse"]
const EVENT_CONTRACTS := {
	"enter_millow_route": {"type": "reach"},
	"enter_aldenmere_ruin": {"type": "reach"},
	"masonry_threat": {"type": "survive"},
	"protect_nia_choice": {"type": "protect"},
	"cinder_halo_shield_succeeds": {"type": "protect"},
	"gate_widow_defeated": {"type": "defeat"},
	"ch2_close": {"type": "reach"},
}
const DIALOGUE_DATA_PATH := "res://data/quests/ch2_cinder_halo.json"
static var _dialogue_beats: Array = []
static var _dialogue_loaded := false


static func objective_contract(event: String) -> Dictionary:
	if not EVENTS.has(event):
		return {}
	var c: Dictionary = (EVENT_CONTRACTS.get(event, {}) as Dictionary).duplicate()
	c["event"] = event
	c["objective_id"] = String(OBJECTIVES.get(String(EVENTS[event]), ""))
	c["failure"] = "retry_in_place_from_objective_start"
	c["retry"] = "story_flags_unchanged_no_canon_death"
	c["timer_visible"] = false
	return c


static func current_contract(state: Dictionary) -> Dictionary:
	var nxt := next_flag(state)
	for event: String in EVENTS:
		if String(EVENTS[event]) == nxt:
			return objective_contract(event)
	return {}


## Objective failure (98): retry the current objective in place.
## No story flag moves; attempts are plain quest data so they
## survive save/load (SaveGame preserves unknown quest dicts).
static func fail_current_objective(state: Dictionary,
		cause: String = "") -> Dictionary:
	if int(state.get("chapter", 1)) != PLAY_WINDOW_CHAPTER:
		return {"ok": false, "reason": "outside_play_window_ch2",
			"retry": false}
	var c := current_contract(state)
	if c.is_empty():
		return {"ok": false, "reason": "no_current_objective",
			"retry": false}
	if typeof(state.get("quests")) != TYPE_DICTIONARY:
		state["quests"] = {}
	var quests: Dictionary = state["quests"]
	var q: Dictionary = quests.get("ch2_cinder_halo", {})
	if typeof(q.get("attempts")) != TYPE_DICTIONARY:
		q["attempts"] = {}
	var event := String(c["event"])
	q["attempts"][event] = int(q["attempts"].get(event, 0)) + 1
	q["last_failure_cause"] = cause.substr(0, 64)
	quests["ch2_cinder_halo"] = q
	return {"ok": true, "reason": "", "retry": true,
		"retry_event": event, "type": String(c["type"]),
		"objective_id": String(c["objective_id"]),
		"attempts": int(q["attempts"][event]),
		"canon_death": false, "story_flags_changed": false}


## Ch.2 dialogue wiring: beats are declared in the quest JSON, but
## no dialogue lines are authorised/written yet (sequence_id null).
## This surfaces that gap mechanically instead of inventing canon:
## can_start_dialogue refuses until a writer pack lands sequence ids
## and the index lists the file.
static func dialogue_beats() -> Array:
	if _dialogue_loaded:
		return _dialogue_beats.duplicate(true)
	_dialogue_loaded = true
	if FileAccess.file_exists(DIALOGUE_DATA_PATH):
		var json := JSON.new()
		if json.parse(FileAccess.get_file_as_string(
				DIALOGUE_DATA_PATH)) == OK \
				and typeof(json.data) == TYPE_DICTIONARY:
			var dlg_v: Variant = (json.data as Dictionary).get(
				"dialogue", {})
			var beats_v: Variant = (dlg_v as Dictionary).get(
				"beats", []) if typeof(dlg_v) == TYPE_DICTIONARY else []
			_dialogue_beats = beats_v if typeof(beats_v) == TYPE_ARRAY \
				else []
	return _dialogue_beats.duplicate(true)


static func can_start_dialogue(state: Dictionary,
		event: String) -> Dictionary:
	if not EVENTS.has(event):
		return {"ok": false, "reason": "unknown_event"}
	for beat_v: Variant in dialogue_beats():
		var beat: Dictionary = beat_v
		if String(beat.get("event", "")) == event:
			var seq_v: Variant = beat.get("sequence_id", "")
			var seq := String(seq_v) if typeof(seq_v) == TYPE_STRING else ""
			if seq == "":
				return {"ok": false,
					"reason": "ch2_dialogue_missing_not_authorised",
					"event": event, "sequence_id": ""}
			if int(state.get("chapter", 1)) != PLAY_WINDOW_CHAPTER:
				return {"ok": false,
					"reason": "outside_play_window_ch2",
					"event": event, "sequence_id": seq}
			return {"ok": true, "reason": "", "sequence_id": seq}
	return {"ok": false, "reason": "ch2_dialogue_beat_undeclared",
		"event": event}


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
