class_name SysCrafting
extends RefCounted
## Crafting/alchemy/repair (93): care, not grind. Few authored
## recipes taught by people, visible ingredient sources, outputs
## are consumables/materials/gifts only — never gear, no random
## quality rolls, no skill level. Session undo before leaving the
## bench (82 pattern). Ch1 slice: repair/gift only; alchemy Ch2+.

var learned: Array[String] = []
var _session: Array[Dictionary] = [] # undo stack {recipe, n}


func learn(recipe_id: String) -> bool:
	if recipe_id not in SysBalance.CRAFT_RECIPES or recipe_id in learned:
		return false
	learned.append(recipe_id)
	return true


func max_makeable(recipe_id: String, inv: SysInventory) -> int:
	var r: Dictionary = SysBalance.CRAFT_RECIPES.get(recipe_id, {})
	if r.is_empty() or recipe_id not in learned:
		return 0
	var n := 999
	for id: String in r["ingredients"]:
		var per := int(r["ingredients"][id])
		if per < 1:
			return 0 # malformed recipe row: never divide by it
		n = mini(n, inv.count(id) / per)
	if int(r.get("count", 0)) < 1:
		return 0
	var out := SysBalance.item(String(r["output"]))
	if out.is_empty():
		return 0
	var room := (int(out["stack"]) - inv.count(String(r["output"]))) \
		/ int(r["count"])
	return maxi(mini(n, room), 0)


## Make n (n<=0 means make-max). Atomic: ingredients consumed only
## if the full batch fits. Returns {ok, reason, made}.
func craft(recipe_id: String, inv: SysInventory, chapter: int,
		n: int = 0) -> Dictionary:
	var r: Dictionary = SysBalance.CRAFT_RECIPES.get(recipe_id, {})
	if r.is_empty():
		return {"ok": false, "reason": "unknown_recipe", "made": 0}
	if recipe_id not in learned:
		return {"ok": false, "reason": "not_learned", "made": 0}
	if chapter < int(r["chapter_min"]):
		return {"ok": false, "reason": "chapter_locked", "made": 0}
	var want := max_makeable(recipe_id, inv) if n <= 0 else n
	if want < 1 or want > max_makeable(recipe_id, inv):
		return {"ok": false, "reason": "missing_ingredients_or_room",
			"made": 0}
	var cost: Dictionary = {}
	for id: String in r["ingredients"]:
		cost[id] = int(r["ingredients"][id]) * want
	if not inv.consume_all(cost):
		return {"ok": false, "reason": "missing_ingredients_or_room",
			"made": 0}
	inv.add(String(r["output"]), int(r["count"]) * want)
	_session.append({"recipe": recipe_id, "n": want})
	return {"ok": true, "reason": "", "made": want}


## Undo last craft in this bench session: refund exact ingredients.
func undo_last(inv: SysInventory) -> bool:
	if _session.is_empty():
		return false
	var last: Dictionary = _session.pop_back()
	var r: Dictionary = SysBalance.CRAFT_RECIPES[last["recipe"]]
	if not inv.remove(String(r["output"]), int(r["count"]) * int(last["n"])):
		_session.append(last)
		return false
	for id: String in r["ingredients"]:
		inv.add(id, int(r["ingredients"][id]) * int(last["n"]))
	return true


func end_session() -> void:
	_session.clear()


func to_dict() -> Dictionary:
	return {"learned": learned.duplicate()}


func from_dict(d: Dictionary) -> void:
	learned.clear()
	var raw_learned: Variant = d.get("learned", [])
	if typeof(raw_learned) == TYPE_ARRAY:
		for id: Variant in raw_learned:
			learn(String(id))
