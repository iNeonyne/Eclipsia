class_name SysCooking
extends RefCounted
## Cooking + rest (78). Place verb at a hearth, never mid-combat;
## one meal buff at a time (replaces, never stacks); no hunger, no
## failure chance, no cooking skill level; game completable with
## zero cooking — balance assumes no meal. Recipes learned from
## people (teacher in data), shared meal = same buff + memory bit
## for the caller to record.

var learned: Array[String] = []
var active_buff: String = "" # meal buff class or ""
var buff_remaining: float = 0.0
var shared_meals: int = 0


func learn(recipe_id: String) -> bool:
	if recipe_id not in SysBalance.COOKING_RECIPES or recipe_id in learned:
		return false
	learned.append(recipe_id)
	return true


## ctx: at_hearth, in_combat, shared (bool).
## Returns {ok, reason, buff, shared_memory}.
func cook(recipe_id: String, inv: SysInventory, ctx: Dictionary) -> Dictionary:
	var fail := func(reason: String) -> Dictionary:
		return {"ok": false, "reason": reason, "buff": "",
			"shared_memory": false}
	if recipe_id not in SysBalance.COOKING_RECIPES:
		return fail.call("unknown_recipe")
	if recipe_id not in learned:
		return fail.call("not_learned")
	if not bool(ctx.get("at_hearth", false)):
		return fail.call("not_at_hearth")
	if bool(ctx.get("in_combat", false)):
		return fail.call("in_combat")
	var r: Dictionary = SysBalance.COOKING_RECIPES[recipe_id]
	if not inv.consume_all(r["ingredients"]):
		return fail.call("missing_ingredients")
	active_buff = String(r["buff"]) # replaces any previous meal
	buff_remaining = SysBalance.MEAL_DURATION_SECONDS
	var shared := bool(ctx.get("shared", false))
	if shared:
		shared_meals += 1
	return {"ok": true, "reason": "", "buff": active_buff,
		"shared_memory": shared}


func buff_effects() -> Dictionary:
	return SysBalance.MEAL_BUFFS.get(active_buff, {})


## Tick buff; paused=true during dialogue/cutscene/background (78).
## in_boss_phase extends instead of expiring mid-phase.
func tick(delta: float, paused: bool = false,
		in_boss_phase: bool = false) -> void:
	if active_buff == "" or paused or in_boss_phase \
			or not is_finite(delta) or delta <= 0.0:
		return ## NaN/negative delta must not wedge/extend the buff.
	buff_remaining -= delta
	if buff_remaining <= 0.0:
		active_buff = ""
		buff_remaining = 0.0


## Rest at sanctuary/inn/camp: full heal via SysRecovery source,
## clears meal buff, restful meal also clears one status, restocks
## vendors. Returns recovery result + {restocked:true}.
func rest(kind: String, hp: float, max_hp: float, recovery: SysRecovery,
		inv: SysInventory, status: SysStatus = null) -> Dictionary:
	if kind not in ["sanctuary", "meal", "hearth", "inn", "camp"]:
		# Unknown kind must not forge at_hearth meal healing anywhere.
		return {"ok": false, "reason": "unknown_rest_kind",
				"healed": 0.0, "new_hp": hp, "cleansed": []}
	var source := "sanctuary_rest" if kind == "sanctuary" else "meal_rest"
	var ctx := {"at_sanctuary": kind == "sanctuary", "at_hearth": true}
	var r := recovery.heal(source, hp, max_hp, ctx, status)
	if not r["ok"]:
		return r
	if active_buff == "restful" and status != null:
		r["cleansed"] = (r["cleansed"] as Array) + status.cleanse("tonic", 1)
	active_buff = ""
	buff_remaining = 0.0
	inv.restock()
	r["restocked"] = true
	return r


func to_dict() -> Dictionary:
	return {"learned": learned.duplicate(), "active_buff": active_buff,
		"buff_remaining": buff_remaining, "shared_meals": shared_meals}


func from_dict(d: Dictionary) -> void:
	learned.clear()
	for id: Variant in d.get("learned", []):
		learn(String(id))
	active_buff = String(d.get("active_buff", ""))
	if active_buff not in SysBalance.MEAL_BUFF_CLASSES:
		active_buff = ""
	var raw_left := float(d.get("buff_remaining", 0.0))
	buff_remaining = maxf(raw_left, 0.0) if is_finite(raw_left) else 0.0
	if buff_remaining <= 0.0:
		active_buff = "" ## Expired/NaN-duration buff must not persist.
	shared_meals = maxi(int(d.get("shared_meals", 0)), 0)
