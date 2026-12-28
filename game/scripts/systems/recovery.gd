class_name SysRecovery
extends RefCounted
## Healing/recovery loop + anti-softlock (96). Closed source list;
## recover fully at safety, partially/at risk in field, never erase
## a committed telegraph. Ultimate self-damage becomes "ult debt":
## field consumables cannot repay that portion of missing HP, so
## the cost is not trivially refunded (HL3); sanctuary/rest/healer
## can. OPEN: consumable model undecided — field source is refused
## until SysBalance.CONSUMABLE_MODEL is decided (HL5), contract only.

var ult_debt: float = 0.0 # HP owed to ultimate self-damage


func note_ultimate_self_damage(amount: float) -> void:
	if not is_finite(amount) or amount <= 0.0:
		return # hostile/NaN amounts never poison the debt
	ult_debt = maxf(ult_debt + amount, 0.0)


## Death->sanctuary wake (92: full HP, shards restored) repays the
## whole ult debt. Integrator calls this on respawn; until wired,
## sanctuary_rest below also clears it.
func clear_ult_debt() -> void:
	ult_debt = 0.0


## ctx keys: in_combat, telegraph_committed, at_sanctuary, at_hearth.
## Returns {ok, reason, healed, new_hp, cleansed}.
func heal(source: String, hp: float, max_hp: float, ctx: Dictionary = {},
		status: SysStatus = null) -> Dictionary:
	var fail := func(reason: String) -> Dictionary:
		return {"ok": false, "reason": reason, "healed": 0.0,
			"new_hp": hp, "cleansed": []}
	if source not in SysBalance.HEAL_SOURCES:
		return fail.call("source_not_closed")
	if not is_finite(hp) or not is_finite(max_hp) or max_hp <= 0.0:
		return fail.call("invalid_hp")
	hp = clampf(hp, 0.0, max_hp)
	if bool(ctx.get("telegraph_committed", false)):
		return fail.call("telegraph_committed") # HL2: no free erase
	if source == "field_consumable":
		if SysBalance.CONSUMABLE_MODEL == "undecided":
			return fail.call("consumable_model_undecided")
		if SysBalance.CONSUMABLE_MODEL == "none":
			return fail.call("consumable_model_none")
	if source == "sanctuary_rest" and not bool(ctx.get("at_sanctuary", false)):
		return fail.call("not_at_sanctuary")
	if source in ["meal_rest", "healer_service"] \
			and bool(ctx.get("in_combat", false)):
		return fail.call("in_combat")
	var d: Dictionary = SysBalance.HEALING[source]
	var want := float(d["fraction"]) * max_hp
	var ceiling := max_hp
	if not bool(d["repays_ult_debt"]):
		ceiling = maxf(max_hp - ult_debt, 1.0)
	# Ceiling (ult debt) may sit below current HP: healing is then
	# a no-op, never damage disguised as a heal.
	var new_hp := maxf(hp, minf(hp + want, ceiling))
	var healed := maxf(new_hp - hp, 0.0)
	if bool(d["repays_ult_debt"]):
		ult_debt = maxf(ult_debt - healed, 0.0)
		if float(d["fraction"]) >= 1.0:
			# Full-restore source (sanctuary/healer): debt is a
			# missing-HP portion, so at full HP none may linger
			# as a phantom ceiling on the next field heal.
			ult_debt = 0.0
	var cleansed: Array = []
	if status != null and int(d["clears_statuses"]) > 0:
		var token := "sanctuary" if source == "sanctuary_rest" else "tonic"
		cleansed = status.cleanse(token, int(d["clears_statuses"]))
	return {"ok": true, "reason": "", "healed": healed,
		"new_hp": new_hp, "cleansed": cleansed}


## Anti-softlock audit (HL4): given world facts, is there always a
## survivable route to recovery? Death->sanctuary is the floor,
## never a stuck save. Facts: sanctuary_reachable (path exists with
## no consumables/keys required), route_lethal_at_1hp (unavoidable
## damage on that route), death_respawn_works.
static func anti_softlock_audit(facts: Dictionary) -> Dictionary:
	var problems: Array[String] = []
	if not bool(facts.get("sanctuary_reachable", false)):
		problems.append("no_route_to_sanctuary")
	if bool(facts.get("route_lethal_at_1hp", true)):
		problems.append("route_lethal_at_1hp")
	if not bool(facts.get("death_respawn_works", false)):
		problems.append("death_floor_broken")
	# Staple healing/ingredients must exist somewhere reachable.
	var staple_heal := false
	for vid: String in SysBalance.VENDORS:
		for s: Dictionary in SysBalance.VENDORS[vid].get("stock", []):
			if String(s.get("item", "")) == "field_poultice" \
					and int(s.get("limit", 0)) == -1:
				staple_heal = true
	if not staple_heal:
		problems.append("no_staple_heal_stock")
	return {"ok": problems.is_empty(), "problems": problems,
		"consumable_model": SysBalance.CONSUMABLE_MODEL}
