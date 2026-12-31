class_name HookFlow
extends RefCounted
## Chapter 1 Hook state machine — FINAL INTEGRATION (candidate, NOT locked).
## Lane A flow + Lane C flag superset adopted provisionally (owner overrides):
## name repeated|claimed_prior|silent, maren allowed|refused,
## palm shown|hidden, bell_gate open|vouched (+bell_debt_vouch reader).
## Pure logic over shared flat flags Dictionary (all values strings,
## save key flags.<name>). Choice flags consumed BY VALUE; unknown value
## never progresses. Rewards in Hook: none (chapter total exactly 2, later).
## LOCKED 0/45, Ch1 NOT READY, Slice NOT PASSED, POCO NOT RUN.

const CHECKPOINT := "hook_chapel"
const SCENE_HOOK := "ch1_hook"
const SCENE_BRIARFORD := "briarford_entry"
const CHAPTER_REWARDS_TOTAL := 2
const BEATS: Array[String] = ["not_started", "wake", "name", "maren",
	"hound", "carry_ford", "briarford"]
const OBJECTIVES := {
	"not_started": "Stand. Reach Briarford before the bell stops.",
	"wake": "Stand. Reach Briarford before the bell stops.",
	"name": "Answer to a name, or not.",
	"maren": "Let Maren look, or not yet.",
	"hound": "Dodge the lunge. Cut the harness.",
	"carry_ford": "Carry the bucket to the ford.",
	"briarford": "Briarford — Market Green ahead"}
const NAME_VALUES: Array[String] = ["repeated", "claimed_prior", "silent"]
const MAREN_VALUES: Array[String] = ["allowed", "refused"]
const PALM_VALUES: Array[String] = ["shown", "hidden"]
const BELL_VALUES: Array[String] = ["open", "vouched"]

var flags: Dictionary
var beat := "not_started"
var carrying := false
var log: Array[String] = []
var autosave_count := 0 # integrator hooks save_game() on each beat flag

func _init(shared_flags: Dictionary = {}) -> void:
	flags = shared_flags
	beat = _beat_from_flags()

static func _truthy(v: Variant) -> bool:
	return str(v) == "true"

func _beat_from_flags() -> String:
	if _truthy(flags.get("ch1_hook_exit", false)): return "briarford"
	if _truthy(flags.get("ch1_hook_hound_stopped", false)): return "carry_ford"
	if str(flags.get("ch1_hook_maren_touch", "")) in MAREN_VALUES: return "hound"
	if str(flags.get("ch1_hook_name_answer", "")) in NAME_VALUES: return "maren"
	if _truthy(flags.get("ch1_hook_woke", false)): return "name"
	if str(flags.get("ch1_hook_entry", "")) == "started": return "wake"
	return "not_started"

func _go(next: String, why: String) -> Dictionary:
	var prev := beat
	beat = next
	autosave_count += 1
	log.append("%s -> %s (%s)" % [prev, next, why])
	return {"ok": true, "from": prev, "to": next, "error": ""}

func _reject(why: String) -> Dictionary:
	log.append("REJECT at %s: %s" % [beat, why])
	return {"ok": false, "from": beat, "to": beat, "error": why}

func start_new_game() -> Dictionary:
	if beat != "not_started": return _reject("already started")
	flags["ch1_hook_entry"] = "started"
	return _go("wake", "ch1_hook_entry=started")

func inspect_wake() -> Dictionary:
	if beat != "wake": return _reject("wake inspect out of order")
	flags["ch1_hook_woke"] = "true"
	return _go("name", "ch1_hook_woke=true")

func choose_name(value: String) -> Dictionary:
	if beat != "name": return _reject("name choice out of order")
	if value not in NAME_VALUES: return _reject("bad name value: " + value)
	flags["ch1_hook_name_answer"] = value
	return _go("maren", "ch1_hook_name_answer=" + value)

func choose_maren(value: String) -> Dictionary:
	if beat != "maren": return _reject("maren choice out of order")
	if value not in MAREN_VALUES: return _reject("bad maren value: " + value)
	flags["ch1_hook_maren_touch"] = value
	return _go("hound", "ch1_hook_maren_touch=" + value)

func notify_hound_stopped() -> Dictionary:
	if beat != "hound": return _reject("hound stopped out of order")
	if _truthy(flags.get("ch1_hook_hound_stopped", false)):
		return _reject("hound already stopped (idempotent)")
	flags["ch1_hook_hound_stopped"] = "true"
	flags["hook_shardling_down"] = "true" # legacy mirror, old saves/HUD
	return _go("carry_ford", "ch1_hook_hound_stopped=true")

func choose_palm(value: String) -> Dictionary:
	if beat != "carry_ford": return _reject("palm choice out of order")
	if value not in PALM_VALUES: return _reject("bad palm value: " + value)
	flags["ch1_hook_palm"] = value
	autosave_count += 1
	log.append("palm=%s" % value)
	return {"ok": true, "from": beat, "to": beat, "error": ""}

func pickup_bucket() -> Dictionary:
	if beat != "carry_ford": return _reject("bucket before hound stopped")
	if carrying: return _reject("already carrying")
	carrying = true
	log.append("carry start (slower, no attack)")
	return {"ok": true, "from": beat, "to": beat, "error": ""}

func set_down_bucket() -> Dictionary:
	if not carrying: return _reject("not carrying")
	carrying = false
	return {"ok": true, "from": beat, "to": beat, "error": ""}

## Ford crossed carrying: bell_gate evaluated once (ringing=open,
## stopped=vouched, never a fail state), then exit flag exactly once.
func complete_carry_ford(bell_still_ringing: bool) -> Dictionary:
	if beat != "carry_ford": return _reject("ford exit out of order")
	if not carrying: return _reject("ford exit without bucket")
	if str(flags.get("ch1_hook_palm", "")) not in PALM_VALUES:
		return _reject("palm choice not made")
	carrying = false
	flags["ch1_hook_bell_gate"] = "open" if bell_still_ringing else "vouched"
	flags["ch1_hook_exit"] = "true"
	return _go("briarford", "bell_gate=%s exit=true" % flags["ch1_hook_bell_gate"])

func sync_from_flags() -> Dictionary:
	var derived := _beat_from_flags()
	if derived == beat or BEATS.find(derived) < BEATS.find(beat):
		return {"ok": false, "from": beat, "to": beat,
			"error": "no valid flag value yet"}
	return _go(derived, "sync_from_flags")

func on_player_down() -> String:
	carrying = false
	log.append("player down -> checkpoint %s, flags kept" % CHECKPOINT)
	return beat

func objective_text() -> String:
	return str(OBJECTIVES.get(beat, ""))

func scene_id_for_save() -> String:
	return SCENE_BRIARFORD if beat == "briarford" else SCENE_HOOK

func can_attack() -> bool:
	return not carrying and beat in ["hound", "briarford"]

func speed_multiplier() -> float:
	return 0.62 if carrying else 1.0

func rewards() -> Array:
	return []

## Save shape: flags + checkpoint + scene; load resumes beat from flags.
func save_dict() -> Dictionary:
	return {"schema": 1, "scene": scene_id_for_save(),
		"checkpoint": CHECKPOINT, "beat": beat, "flags": flags.duplicate()}

static func from_save(d: Dictionary) -> HookFlow:
	var f: Dictionary = {}
	var src: Dictionary = d.get("flags", {})
	for k in src: f[k] = str(src[k])
	return HookFlow.new(f)
