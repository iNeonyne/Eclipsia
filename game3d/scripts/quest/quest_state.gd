class_name QuestState
extends RefCounted
## Lane D quest/reward state (candidate, logic only).
## One shared flat-scalar flags Dictionary: the same dict DialogueState
## writes and SaveSystem persists (bool/String/int only — save schema v1
## rejects nested values, and tests prove this dict round-trips).
## Ch1 canon: exactly two authored rewards, no skill tree/points/grind.
## Optional side quests never gate rewards or main comprehension.
## Dialogue prerequisites read existing allowlisted flags (met_alba,
## well_ribbon, read_signpost); quest_* / reward_* are written here,
## not from .dialogue files, so DialogueState's allowlist stays narrow.

const REWARDS: Array[String] = ["shard_dash", "halo_parry"]
# id -> {title, requires_flag ("" = none), main}
const QUESTS := {
	"main_ford": {"title": "Cross the west ford",
			"requires_flag": "met_alba", "main": true},
	"main_remnant": {"title": "Face the Remnant",
			"requires_flag": "quest_main_ford_complete", "main": true},
	"side_well_ribbon": {"title": "The ribbon on the well",
			"requires_flag": "well_ribbon", "main": false},
	"side_market_rumour": {"title": "Ask around Market Green",
			"requires_flag": "read_signpost", "main": false},
}
const STATES: Array[String] = ["locked", "active", "ready", "complete"]

var flags: Dictionary
var rejected: Array[String] = []


func _init(shared_flags: Dictionary = {}) -> void:
	flags = shared_flags


func quest_state(id: String) -> String:
	if id not in QUESTS:
		return "unknown"
	var stored := str(flags.get("quest_" + id, ""))
	if stored in ["active", "ready", "complete"]:
		return stored
	return "locked" if _prereq_met(id) == false else "available"


func _prereq_met(id: String) -> bool:
	var need := str(QUESTS[id]["requires_flag"])
	if need == "":
		return true
	# quest_<id>_complete is a derived view of the stored quest state.
	if need.begins_with("quest_") and need.ends_with("_complete"):
		var dep := need.trim_prefix("quest_").trim_suffix("_complete")
		return str(flags.get("quest_" + dep, "")) == "complete"
	return flags.has(need) and str(flags[need]) != ""


## locked/available -> active. Idempotent once started.
func start_quest(id: String) -> bool:
	if id not in QUESTS:
		rejected.append("start_unknown:" + id)
		return false
	var state := quest_state(id)
	if state in ["active", "ready", "complete"]:
		return true
	if state == "locked":
		rejected.append("start_locked:" + id)
		return false
	flags["quest_" + id] = "active"
	return true


## active -> ready (objective done, turn-in pending, e.g. hearth talk).
func mark_ready(id: String) -> bool:
	if quest_state(id) != "active":
		rejected.append("ready_not_active:" + id)
		return false
	flags["quest_" + id] = "ready"
	return true


## active/ready -> complete. Completing twice never double-grants:
## reward granting is separately idempotent (grant_reward).
func complete_quest(id: String) -> bool:
	var state := quest_state(id)
	if state == "complete":
		return true
	if state not in ["active", "ready"]:
		rejected.append("complete_not_started:" + id)
		return false
	flags["quest_" + id] = "complete"
	return true


## Exactly two rewards exist. Unknown/third ids are rejected, never
## written — there is no tree to spend anything in.
func grant_reward(id: String) -> bool:
	if id not in REWARDS:
		rejected.append("reward_unknown:" + id)
		return false
	if bool(flags.get("reward_" + id, false)):
		return false  # already owned; not an error, no double count
	flags["reward_" + id] = true
	flags["reward_count"] = reward_count()
	return true


func has_reward(id: String) -> bool:
	return id in REWARDS and bool(flags.get("reward_" + id, false))


func reward_count() -> int:
	var n := 0
	for id in REWARDS:
		if bool(flags.get("reward_" + id, false)):
			n += 1
	return n


## Objective line for HUD/quest board; "" when nothing is tracked.
func objective_text() -> String:
	for id in QUESTS:
		if bool(QUESTS[id]["main"]) and quest_state(id) in ["active", "ready"]:
			return str(QUESTS[id]["title"])
	for id in QUESTS:
		if quest_state(id) in ["active", "ready"]:
			return str(QUESTS[id]["title"])
	return ""
