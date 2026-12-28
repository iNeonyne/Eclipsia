class_name SysRecovery
extends RefCounted
## Healing/recovery loop + anti-softlock (96). Closed source list;
## recover fully at safety, partially/at risk in field, never erase
## a committed telegraph. Ultimate self-damage becomes "ult debt":
## the flask cannot repay that portion of missing HP, so the cost
## is not trivially refunded (HL3); sanctuary/rest/healer can.
##
## D1 DECIDED (Neonyne, 2026-12-28): capped refillable flask.
## SysBalance.CONSUMABLE_CHARGES_MAX charges; one charge heals
## FLASK_HEAL_FRACTION of max HP over FLASK_HEAL_SECONDS, drinking
## locks movement/attacks for FLASK_DRINK_LOCK_SECONDS and damage
## interrupts the remaining heal with the charge still spent.
## Refill only at sanctuary rest, cooking/meal rest, and death
## respawn (SysBalance.FLASK_REFILL_SOURCES) — shrine examine and
## healer service never refill. No shop/farming/inventory stack;
## the losing potion model is deleted. Canon flask name/flavour
## is still Neonyne's; this code invents none.

var ult_debt: float = 0.0 # HP owed to ultimate self-damage
## Flask charges held. A fresh recovery starts full (new game /
## legacy save with no flask field); persistence clamps on load.
var field_charges: int = SysBalance.CONSUMABLE_CHARGES_MAX
## In-progress drink: heal still owed, seconds of heal left, and
## movement/attack lock left. All zero = not drinking. Transient:
## never persisted (a save/load mid-drink keeps the spent charge
## and the HP already healed, drops the rest — no free resume).
var _flask_heal_left: float = 0.0
var _flask_heal_seconds_left: float = 0.0
var _flask_lock_left: float = 0.0


func flask_charges() -> int:
	return clampi(field_charges, 0, SysBalance.CONSUMABLE_CHARGES_MAX)


func flask_max() -> int:
	return SysBalance.CONSUMABLE_CHARGES_MAX


func is_drinking() -> bool:
	return _flask_heal_seconds_left > 0.0 or _flask_lock_left > 0.0


func flask_lock_left() -> float:
	return maxf(_flask_lock_left, 0.0)


## HP ceiling a flask heal may reach: ult debt is not flaskable.
func flask_ceiling(max_hp: float) -> float:
	return maxf(max_hp - ult_debt, 1.0)


func note_ultimate_self_damage(amount: float) -> void:
	if not is_finite(amount) or amount <= 0.0:
		return # hostile/NaN amounts never poison the debt
	ult_debt = maxf(ult_debt + amount, 0.0)


## Death->sanctuary wake (92: full HP, shards restored) repays the
## whole ult debt and refills the flask (D1: death is already the
## punishment; respawning empty teaches nothing). A refused respawn
## still wakes in-session at full HP (SAVE-02), so its debt clears
## too — but with refill=false: no sanctuary, no flask refill.
func clear_ult_debt(refill: bool = true) -> void:
	ult_debt = 0.0
	cancel_flask()
	if refill:
		refill_flask("death_respawn")


## Refill to cap iff `source` is a closed D1 refill source.
## Returns charges after the call; refused sources change nothing.
func refill_flask(source: String) -> int:
	if source in SysBalance.FLASK_REFILL_SOURCES:
		field_charges = SysBalance.CONSUMABLE_CHARGES_MAX
	return flask_charges()


## Cancel any in-progress drink (damage interrupt, death, rest).
## The charge was spent at drink start and is never refunded.
## Returns true iff a drink was actually interrupted.
func cancel_flask() -> bool:
	var was := is_drinking()
	_flask_heal_left = 0.0
	_flask_heal_seconds_left = 0.0
	_flask_lock_left = 0.0
	return was


## ctx keys: in_combat, telegraph_committed, at_sanctuary, at_hearth.
## Returns {ok, reason, healed, new_hp, cleansed, charges_left}.
## "field_consumable" is refused here: flask healing is over time
## via use_flask()/tick_flask(), never an instant heal() bypass.
func heal(source: String, hp: float, max_hp: float, ctx: Dictionary = {},
		status: SysStatus = null) -> Dictionary:
	var fail := func(reason: String) -> Dictionary:
		return {"ok": false, "reason": reason, "healed": 0.0,
			"new_hp": hp, "cleansed": [],
			"charges_left": flask_charges()}
	if source not in SysBalance.HEAL_SOURCES:
		return fail.call("source_not_closed")
	if not is_finite(hp) or not is_finite(max_hp) or max_hp <= 0.0:
		return fail.call("invalid_hp")
	hp = clampf(hp, 0.0, max_hp)
	if bool(ctx.get("telegraph_committed", false)):
		return fail.call("telegraph_committed") # HL2: no free erase
	if source == "field_consumable":
		return fail.call("flask_via_use_flask")
	if source == "sanctuary_rest" and not bool(ctx.get("at_sanctuary", false)):
		return fail.call("not_at_sanctuary")
	if source in ["meal_rest", "healer_service"] \
			and bool(ctx.get("in_combat", false)):
		return fail.call("in_combat")
	var d: Dictionary = SysBalance.HEALING[source]
	var want := float(d["fraction"]) * max_hp
	var ceiling := max_hp
	if not bool(d["repays_ult_debt"]):
		ceiling = flask_ceiling(max_hp)
	# Ceiling (ult debt) may sit below current HP: healing is then
	# a no-op, never damage disguised as a heal.
	var new_hp := maxf(hp, minf(hp + want, ceiling))
	var healed := maxf(new_hp - hp, 0.0)
	if bool(d["repays_ult_debt"]):
		ult_debt = maxf(ult_debt - healed, 0.0)
		if float(d["fraction"]) >= 1.0:
			# Full-restore source (sanctuary/healer): debt is a
			# missing-HP portion, so at full HP none may linger
			# as a phantom ceiling on the next flask heal.
			ult_debt = 0.0
	# D1 refill: sanctuary + cooking/meal rest only. A rest also
	# ends any drink in progress (its charge stays spent, then the
	# refill tops the flask back to cap anyway).
	if source in SysBalance.FLASK_REFILL_SOURCES:
		cancel_flask()
		refill_flask(source)
	var cleansed: Array = []
	if status != null and int(d["clears_statuses"]) > 0:
		var token := "sanctuary" if source == "sanctuary_rest" else "tonic"
		cleansed = status.cleanse(token, int(d["clears_statuses"]))
	return {"ok": true, "reason": "", "healed": healed,
		"new_hp": new_hp, "cleansed": cleansed,
		"charges_left": flask_charges()}


## Start drinking one flask charge. The charge is spent NOW: a
## later damage interrupt (cancel_flask) never refunds it, which
## is what makes the drink decision hurt (D1). Refusals spend
## nothing: no charges, already drinking, committed telegraph,
## invalid HP, or nothing healable (full HP / ult-debt ceiling
## already reached — drinking then would be a pure trap).
## ctx keys: telegraph_committed.
## Returns {ok, reason, healed:0, new_hp:hp, charges_left,
## heal_total, heal_seconds, lock_seconds}.
func use_flask(hp: float, max_hp: float,
		ctx: Dictionary = {}) -> Dictionary:
	var base := {"healed": 0.0, "new_hp": hp, "cleansed": [],
		"charges_left": flask_charges(), "heal_total": 0.0,
		"heal_seconds": SysBalance.FLASK_HEAL_SECONDS,
		"lock_seconds": SysBalance.FLASK_DRINK_LOCK_SECONDS}
	if not is_finite(hp) or not is_finite(max_hp) or max_hp <= 0.0:
		return {"ok": false, "reason": "invalid_hp"}.merged(base)
	hp = clampf(hp, 0.0, max_hp)
	base["new_hp"] = hp
	if bool(ctx.get("telegraph_committed", false)):
		return {"ok": false,
			"reason": "telegraph_committed"}.merged(base)
	if is_drinking():
		return {"ok": false, "reason": "already_drinking"}.merged(base)
	if flask_charges() < 1:
		return {"ok": false, "reason": "no_charges"}.merged(base)
	var heal_total := minf(
		SysBalance.FLASK_HEAL_FRACTION * max_hp,
		maxf(flask_ceiling(max_hp) - hp, 0.0))
	if heal_total <= 0.0:
		return {"ok": false, "reason": "nothing_to_heal"}.merged(base)
	field_charges = flask_charges() - 1
	_flask_heal_left = heal_total
	_flask_heal_seconds_left = SysBalance.FLASK_HEAL_SECONDS
	_flask_lock_left = SysBalance.FLASK_DRINK_LOCK_SECONDS
	base["charges_left"] = flask_charges()
	base["heal_total"] = heal_total
	return {"ok": true, "reason": ""}.merged(base)


## Advance an in-progress drink by delta seconds against live HP.
## Heal lands evenly over FLASK_HEAL_SECONDS and never crosses
## the ult-debt ceiling as it stands at tick time. Hostile delta
## (NaN/negative/zero) is a no-op, never a wedge or a free heal.
## Returns {ok, healed, new_hp, drinking, lock_left,
## charges_left}; ok=false only for invalid HP input.
func tick_flask(delta: float, hp: float, max_hp: float) -> Dictionary:
	var out := {"ok": true, "healed": 0.0, "new_hp": hp,
		"drinking": is_drinking(), "lock_left": flask_lock_left(),
		"charges_left": flask_charges()}
	if not is_finite(hp) or not is_finite(max_hp) or max_hp <= 0.0:
		out["ok"] = false
		return out
	hp = clampf(hp, 0.0, max_hp)
	out["new_hp"] = hp
	if not is_finite(delta) or delta <= 0.0 or not is_drinking():
		return out
	_flask_lock_left = maxf(_flask_lock_left - delta, 0.0)
	if _flask_heal_seconds_left > 0.0 and _flask_heal_left > 0.0:
		var step := minf(delta, _flask_heal_seconds_left)
		var want := _flask_heal_left \
				* (step / _flask_heal_seconds_left)
		var new_hp := maxf(hp,
				minf(hp + want, flask_ceiling(max_hp)))
		out["healed"] = maxf(new_hp - hp, 0.0)
		out["new_hp"] = new_hp
		_flask_heal_left = maxf(_flask_heal_left - want, 0.0)
		_flask_heal_seconds_left -= step
		if _flask_heal_seconds_left <= 0.0:
			_flask_heal_left = 0.0
			_flask_heal_seconds_left = 0.0
	out["drinking"] = is_drinking()
	out["lock_left"] = flask_lock_left()
	return out


## Save shape (rides world_deltas.systems via main). Drink state
## is deliberately absent: transient, see field docs above.
func to_dict() -> Dictionary:
	return {"ult_debt": ult_debt, "flask_charges": flask_charges(),
		"flask_max": flask_max(),
		"consumable_model": SysBalance.CONSUMABLE_MODEL}


## Load sanitised: ult debt never negative/NaN; charges clamp to
## [0, cap] (a save from a future larger cap cannot overfill Ch.1,
## a corrupt present value fails closed to 0). A MISSING charges
## key is a pre-flask legacy save: start full, as a new game does.
func from_dict(d: Dictionary) -> void:
	var debt := float(d.get("ult_debt", 0.0)) \
			if typeof(d.get("ult_debt")) in [TYPE_INT, TYPE_FLOAT] \
			else 0.0
	ult_debt = maxf(debt, 0.0) if is_finite(debt) else 0.0
	cancel_flask()
	if not d.has("flask_charges"):
		field_charges = SysBalance.CONSUMABLE_CHARGES_MAX
		return
	var raw: Variant = d["flask_charges"]
	if typeof(raw) in [TYPE_INT, TYPE_FLOAT] \
			and is_finite(float(raw)):
		field_charges = clampi(int(floor(float(raw))), 0,
				SysBalance.CONSUMABLE_CHARGES_MAX)
	else:
		field_charges = 0 # corrupt present value: fail closed


## Anti-softlock audit (HL4): given world facts, is there always a
## survivable route to recovery? Death->sanctuary (full HP + flask
## refill) is the floor, never a stuck save. Facts:
## sanctuary_reachable (path exists with no consumables/keys
## required), route_lethal_at_1hp (unavoidable damage on that
## route), death_respawn_works. Under D1 there is no staple heal
## stock to check: the flask refills at the sanctuary itself, so
## a reachable sanctuary + working death floor is sufficient.
static func anti_softlock_audit(facts: Dictionary) -> Dictionary:
	var problems: Array[String] = []
	if not bool(facts.get("sanctuary_reachable", false)):
		problems.append("no_route_to_sanctuary")
	if bool(facts.get("route_lethal_at_1hp", true)):
		problems.append("route_lethal_at_1hp")
	if not bool(facts.get("death_respawn_works", false)):
		problems.append("death_floor_broken")
	if SysBalance.CONSUMABLE_MODEL != "charges" \
			or SysBalance.CONSUMABLE_CHARGES_MAX < 1 \
			or "sanctuary_rest" not in SysBalance.FLASK_REFILL_SOURCES:
		problems.append("flask_refill_not_guaranteed")
	return {"ok": problems.is_empty(), "problems": problems,
		"consumable_model": SysBalance.CONSUMABLE_MODEL,
		"flask_charges_max": SysBalance.CONSUMABLE_CHARGES_MAX}
