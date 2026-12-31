class_name HookReaders
extends RefCounted
## Lane C candidate wiring for Chapter 1 Hook dialogue/flags.
## Integrator: copy to game3d/scripts/dialogue/hook_readers.gd.
## Pure readers over the shared flat flags Dictionary. Every choice is
## consumed BY VALUE (never presence): an unset/unknown value returns
## "" so the integrator can fail closed instead of unlocking progress.
## No reward is granted here; Hook rewards = [] by segment contract.

const HOOK_FLAGS: Array[String] = [
	"ch1_hook_entry",
	"ch1_hook_woke",
	"ch1_hook_name_answer",
	"ch1_hook_maren_touch",
	"ch1_hook_hound_stopped",
	"ch1_hook_palm",
	"ch1_hook_bell_gate",
	"ch1_hook_exit",
]

const NAME_VALUES: Array[String] = ["repeated", "claimed_prior", "silent"]
const TOUCH_VALUES: Array[String] = ["allowed", "refused"]
const PALM_VALUES: Array[String] = ["shown", "hidden"]
const BELL_VALUES: Array[String] = ["open", "vouched"]


static func _value(flags: Dictionary, id: String, allowed: Array) -> String:
	var v := str(flags.get(id, ""))
	return v if v in allowed else ""


## Ford reflection cue, read soon after the name choice.
static func ford_cue(flags: Dictionary) -> String:
	var v := _value(flags, "ch1_hook_name_answer", NAME_VALUES)
	return "hook_carry_ford_" + v if v != "" else ""


## Alba register cue (Town entry), read later. Register text differs
## per value; Alba's meal stays the first-food payoff.
static func alba_register_cue(flags: Dictionary) -> String:
	var v := _value(flags, "ch1_hook_name_answer", NAME_VALUES)
	return "town_alba_register_" + v if v != "" else ""


## Town rumour cue: palm x touch matrix, all four cells distinct.
static func town_rumour_cue(flags: Dictionary) -> String:
	var palm := _value(flags, "ch1_hook_palm", PALM_VALUES)
	var touch := _value(flags, "ch1_hook_maren_touch", TOUCH_VALUES)
	if palm == "" or touch == "":
		return ""
	return "town_rumour_" + palm + "_" + touch


## Carry feel read soon after the touch choice: treated foot steadies
## the bucket; refused means Nia steadies it (visible, not a penalty
## stat). Returns sway multiplier for the carry state.
static func bucket_sway(flags: Dictionary) -> float:
	match _value(flags, "ch1_hook_maren_touch", TOUCH_VALUES):
		"allowed":
			return 0.7
		"refused":
			return 1.0
	return 1.0


## Bell consequence, evaluated once at ford crossing. Expiry is never
## a fail state: vouched = barred gate, Maren vouches, first bell
## debt is scratched. Integrator owns the toll timer; generous by
## design so exploration is not punished (tune in fresh-player test).
static func bell_gate_value(bell_still_ringing: bool) -> String:
	return "open" if bell_still_ringing else "vouched"


static func town_gate_cue(flags: Dictionary) -> String:
	var v := _value(flags, "ch1_hook_bell_gate", BELL_VALUES)
	return "town_gate_" + v if v != "" else ""


## First bell debt exists only on the vouched path. Town reads this
## id for its bell-debt quests (carry/listen/mend); payoff flag
## ch1_town_bell_debt_vouch_paid is Town-owned, never set in Hook.
static func first_bell_debt_id(flags: Dictionary) -> String:
	return "bell_debt_vouch" if _value(
			flags, "ch1_hook_bell_gate", BELL_VALUES) == "vouched" else ""


## Hook exit is legal only with every Hook flag set to a known value.
## Presence alone is not enough for choice flags.
static func hook_complete(flags: Dictionary) -> bool:
	if str(flags.get("ch1_hook_entry", "")) != "started":
		return false
	if str(flags.get("ch1_hook_woke", "")) != "true":
		return false
	if _value(flags, "ch1_hook_name_answer", NAME_VALUES) == "":
		return false
	if _value(flags, "ch1_hook_maren_touch", TOUCH_VALUES) == "":
		return false
	if str(flags.get("ch1_hook_hound_stopped", "")) != "true":
		return false
	if _value(flags, "ch1_hook_palm", PALM_VALUES) == "":
		return false
	if _value(flags, "ch1_hook_bell_gate", BELL_VALUES) == "":
		return false
	return str(flags.get("ch1_hook_exit", "")) == "true"
