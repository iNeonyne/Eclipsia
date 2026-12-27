class_name SecondBowlQuest
extends RefCounted
## Second Bowl (canon s31) quest logic: pure functions over a SaveGame
## state Dictionary. No nodes, no UI, no main.gd dependency.
##
## INTEGRATION POINT (main.gd, not edited here): in _on_dialogue_finished,
## call SecondBowlQuest.on_dialogue_finished(save_game.state, sequence_id,
## skipped) INSTEAD of unconditionally marking seen_dialogue, then persist.
## It sets flag_first_meal_done on ch1_briarford finish, applies delivery/
## cart/complete state, journal+codex unlocks and the once-only reward,
## and marks seen itself. If result.retry is true (meal skipped before
## first viewing) do not persist seen; re-offer the meal interact.
## Before DialogueBox.start_sequence(id), gate on can_start_sequence();
## conditional bundles must go through select_*_line() + start_line(id).
## Choice accept/defer `sets` may still use Main.apply_choice_sets, or
## accept()/defer() here (accept also unlocks the accept journal lines).

const PLAY_WINDOW_CHAPTER := 1
const CONDITIONAL_SEQUENCES: Array[String] = [
	"sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept"]
## Sequences startable as whole scenes; anything else (main-chain ids,
## typos, line ids) is refused by can_start_sequence, never waved through.
const PLAYABLE_SEQUENCES: Array[String] = [
	"sq_second_bowl_offer", "sq_second_bowl_millow", "sq_second_bowl_ford",
	"sq_second_bowl_cart", "sq_second_bowl_complete"]
## Main-chain sequences (dialogue_ch1_main.json). Main routes EVERY
## dialogue finish through on_dialogue_finished, so these are known
## pass-throughs: mark seen, apply no quest state, and let Main apply
## sets_on_finish. Anything outside PLAYABLE + MAIN (line ids from
## start_line, barks, typos) is refused and never marks seen.
const MAIN_SEQUENCES: Array[String] = [
	"ch1_wake", "ch1_first_fight", "ch1_found", "ch1_sanctuary",
	"ch1_naming", "ch1_boss_intro", "ch1_boss_outro", "ch1_briarford",
	"ch1_close", "ch1_early_briarford_solo", "ch1_early_briarford_escort",
	"ch1_early_millow_solo", "ch1_early_millow_escort",
	"ch1_early_veywatch_solo", "ch1_early_veywatch_escort"]
const JOURNAL_ACCEPT: Array[String] = [
	"jrnl_sq_west_second_bowl_title_accept", "jrnl_sq_west_second_bowl_accept"]
const OBJ_POT := "obj_sq_west_second_bowl_00_pot"
const OBJ_MILLOW := "obj_sq_west_second_bowl_01_millow"
const OBJ_FORD := "obj_sq_west_second_bowl_02_ford"
const OBJ_CART := "obj_sq_west_second_bowl_03_cart"
const OBJ_SIT := "obj_sq_west_second_bowl_04_sit"


static func is_retired(state: Dictionary) -> bool:
	return int(state.get("chapter", 1)) != PLAY_WINDOW_CHAPTER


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
	if sequence_id in CONDITIONAL_SEQUENCES:
		return {"ok": false, "reason": "conditional_bundle_start_line_only"}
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
		"sq_second_bowl_cart":
			if qstate != "active" or not bool(q.get("delivered_millow", false)) \
					or not bool(q.get("delivered_ford", false)):
				return {"ok": false, "reason": "cart_requires_both_deliveries"}
		"sq_second_bowl_complete":
			if qstate == "complete":
				return {"ok": false, "reason": "already_complete"}
			if qstate != "active" or not bool(q.get("cart_home", false)):
				return {"ok": false, "reason": "complete_requires_cart_home"}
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
	if bool(q.get("cart_home", false)):
		return "dlg_sq_west_second_bowl_reaccept_03"
	var delivered := int(bool(q.get("delivered_millow", false))) \
		+ int(bool(q.get("delivered_ford", false)))
	return ["dlg_sq_west_second_bowl_reaccept_00",
		"dlg_sq_west_second_bowl_reaccept_01",
		"dlg_sq_west_second_bowl_reaccept_02"][delivered]


## Dialogue-completion hook (data-side sets_on_finish). Skip-safe:
## offer skip = defer; delivery/cart/complete skip still applies the
## physical beat already interacted with; meal skip before first viewing
## applies nothing and asks for retry so the gate flag is never faked.
## Main-chain ids pass through (seen only); unknown/line ids refuse.
## Returns {ok, reason, retry, applied:Array[String]}.
static func on_dialogue_finished(state: Dictionary, sequence_id: String,
		skipped: bool) -> Dictionary:
	var applied: Array[String] = []
	if sequence_id in CONDITIONAL_SEQUENCES:
		return {"ok": false, "reason": "conditional_bundle_start_line_only",
			"retry": false, "applied": applied}
	if sequence_id not in PLAYABLE_SEQUENCES \
			and sequence_id not in MAIN_SEQUENCES:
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
				q[key] = true
				_write_quest(state, q)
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

	if not seen.has(sequence_id):
		seen.append(sequence_id)
	return {"ok": true, "reason": "", "retry": false, "applied": applied}
