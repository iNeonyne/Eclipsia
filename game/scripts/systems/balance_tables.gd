class_name SysBalance
extends RefCounted
## Data-driven balance tables (Playbooks 76/78/82/93/96). Pure data +
## validator; no scene/UI/combat coupling. Numbers are [Proposal]
## starting points for playtest tuning, NOT canon. Closed lists:
## adding a category/source/buff class is a design decision, and
## validate_all() rejects anything outside them. No gear exists in
## the item taxonomy at all [Canon: levels + crystal, no gear].

## D1 DECIDED (Neonyne, 2026-12-28): capped refillable flask.
## Fixed charges, refilled at sanctuary rest + cooking/meal rest
## (+ death respawn); no shop, no farming, no inventory stack.
## The losing inventory-potion model is deleted: no field_poultice
## item, vendor stock, or craft recipe remains. Canon name/flavour
## of the flask is still Neonyne's to give; code/UI say only
## "flask" (generic verb, not invented canon).
const CONSUMABLE_MODEL := "charges"
const CONSUMABLE_CHARGES_MAX := 3 ## Ch.1 cap; upgrades = later decision
## One charge: heal this fraction of max HP over FLASK_HEAL_SECONDS;
## drinking locks movement/attacks FLASK_DRINK_LOCK_SECONDS and is
## interrupted by damage with the charge still spent (D1 proposal B
## starting tuning, playtest-adjustable, not canon).
const FLASK_HEAL_FRACTION := 0.40
const FLASK_HEAL_SECONDS := 2.0
const FLASK_DRINK_LOCK_SECONDS := 1.2
## Closed refill sources. Shrine examine/resonance NEVER refills
## (sanctuary/shrine split); healer service does not either.
const FLASK_REFILL_SOURCES: Array[String] = [
	"sanctuary_rest", "meal_rest", "death_respawn"]

const ITEM_CATEGORIES: Array[String] = [
	"ingredient", "consumable", "material", "gift", "key", "quest"]
const UNSELLABLE: Array[String] = ["gift", "key", "quest"]
const VENDOR_BANNED: Array[String] = ["gift", "key", "quest"] # 82: never sold
const HEAL_SOURCES: Array[String] = [
	"sanctuary_rest", "meal_rest", "field_consumable", "healer_service"]
const MEAL_BUFF_CLASSES: Array[String] = [
	"hearty", "sharp", "steady", "warm", "restful"]
const CRAFT_OUTPUT_CATEGORIES: Array[String] = [
	"consumable", "material", "gift", "quest"] # 93: never gear
const STATUS_CLASSES: Array[String] = [
	"dot", "control", "vulnerability", "resource", "corruption", "buff"]
const STACK_RULES: Array[String] = [
	"refresh", "stack_intensity", "stack_duration", "independent",
	"replace_stronger"]

const PROGRESSION := {
	"level_cap": 40,
	"xp_base": 100.0, "xp_exponent": 1.5, # xp_to_next(L)=base*L^exp
	"base_max_hp": 100.0, "hp_per_level": 6.0,
	"dmg_mult_per_level": 0.02, "dmg_mult_cap": 1.6,
	# Crystal resonance tiers: cumulative resonance -> contract unlock
	# ids consumed by shard_forms/integrator (not owned here).
	"crystal_tiers": [
		{"resonance": 0, "unlock": "form_dual_blades"},
		{"resonance": 3, "unlock": "skill_slot_2"},
		{"resonance": 7, "unlock": "skill_slot_3"},
		{"resonance": 12, "unlock": "ultimate_enhance"},
		{"resonance": 18, "unlock": "crystal_mastery"},
	],
	# Regional-band scaling: enemy level clamps into the band, stat
	# multiplier bounded so returning early/late never trivialises.
	"band_scale_min": 0.85, "band_scale_max": 1.15,
	"band_scale_per_level": 0.03,
}

# id -> {category, stack, buy, sell, staple?} buy/sell in coin; 0 = not traded.
const ITEMS := {
	"barley": {"category": "ingredient", "stack": 99, "buy": 4, "sell": 1, "staple": true},
	"orchard_apple": {"category": "ingredient", "stack": 99, "buy": 3, "sell": 1, "staple": true},
	"river_herb": {"category": "ingredient", "stack": 99, "buy": 5, "sell": 2, "staple": true},
	"spring_water": {"category": "ingredient", "stack": 99, "buy": 1, "sell": 0, "staple": true},
	"honey": {"category": "ingredient", "stack": 50, "buy": 9, "sell": 3},
	"smoked_trout": {"category": "ingredient", "stack": 50, "buy": 12, "sell": 4},
	# No purchasable/farmable heal item (D1 flask): cleanse tonic is
	# status-only data, it never restores HP.
	"cleanse_tonic": {"category": "consumable", "stack": 5, "buy": 30, "sell": 10},
	"timber": {"category": "material", "stack": 99, "buy": 6, "sell": 2, "staple": true},
	"iron_nails": {"category": "material", "stack": 99, "buy": 4, "sell": 1, "staple": true},
	"repair_kit": {"category": "material", "stack": 20, "buy": 0, "sell": 6},
	"carved_bird_gift": {"category": "gift", "stack": 1, "buy": 0, "sell": 0},
	"briarford_gate_key": {"category": "key", "stack": 1, "buy": 0, "sell": 0},
	"alba_soup_pot": {"category": "quest", "stack": 1, "buy": 0, "sell": 0},
}

# 82: authored stock per vendor; limit -1 = staple, never stock-out
# into a soft-lock. Services priced here, executed by owners.
const VENDORS := {
	"vendor_briarford_market": {"keeper": "npc_market_keeper", "stock": [
		{"item": "barley", "limit": -1}, {"item": "orchard_apple", "limit": -1},
		{"item": "river_herb", "limit": -1}, {"item": "spring_water", "limit": -1},
		{"item": "honey", "limit": 6}, {"item": "smoked_trout", "limit": 4}]},
	"vendor_briarford_repairer": {"keeper": "npc_repairer", "stock": [
		{"item": "timber", "limit": -1}, {"item": "iron_nails", "limit": -1}],
		"services": {"repair_town_object": 15}},
	"vendor_second_bowl_inn": {"keeper": "npc_innkeeper", "stock": [
		{"item": "barley", "limit": -1}, {"item": "honey", "limit": 4}],
		"services": {"rest": 10, "meal": 8}},
	"vendor_travelling_trader": {"keeper": "npc_trader", "stock": [
		{"item": "cleanse_tonic", "limit": 3}, {"item": "honey", "limit": 3}]},
	"service_maren_healer": {"keeper": "npc_maren", "stock": [],
		"services": {"heal": 20, "cleanse": 15}},
}

# 96 closed source matrix. fraction = of max HP. repays_ult_debt:
# field consumable must not trivially refund ultimate self-damage.
const HEALING := {
	"sanctuary_rest": {"fraction": 1.0, "repays_ult_debt": true, "clears_statuses": 99},
	"meal_rest": {"fraction": 0.5, "repays_ult_debt": true, "clears_statuses": 0},
	# Flask charge (D1): fraction/duration/lock mirror the FLASK_*
	# consts above; validate_all() rejects any drift between them.
	"field_consumable": {"fraction": 0.40, "repays_ult_debt": false,
		"clears_statuses": 0, "cast_seconds": 1.2,
		"heal_seconds": 2.0, "interruptible": true},
	"healer_service": {"fraction": 1.0, "repays_ult_debt": true, "clears_statuses": 1},
}

# 78: one buff at a time, replaces; balance assumes NO meal.
const MEAL_BUFFS := {
	"hearty": {"max_hp_mult": 1.10},
	"sharp": {"cooldown_mult": 0.92},
	"steady": {"poise_resist": 0.20},
	"warm": {"corruption_buildup_mult": 0.70},
	"restful": {"rest_clears_status": 1},
}
const MEAL_DURATION_SECONDS := 1200.0 # or until sanctuary rest

# 78 recipes: <=3 ingredient kinds, teacher named, hearth-only.
const COOKING_RECIPES := {
	"alba_soup": {"ingredients": {"barley": 1, "river_herb": 1, "spring_water": 1},
		"buff": "hearty", "teacher": "npc_alba", "learn_source": "shared_table",
		"chapter_min": 1},
	"orchard_compote": {"ingredients": {"orchard_apple": 2, "honey": 1},
		"buff": "warm", "teacher": "npc_alba", "learn_source": "second_bowl",
		"chapter_min": 1},
	"trout_supper": {"ingredients": {"smoked_trout": 1, "barley": 1},
		"buff": "steady", "teacher": "npc_innkeeper", "learn_source": "inn",
		"chapter_min": 1},
	"honey_tea": {"ingredients": {"honey": 1, "spring_water": 1},
		"buff": "restful", "teacher": "npc_maren", "learn_source": "maren_camp",
		"chapter_min": 1},
}

# 93 care-not-grind: authored, taught, no quality roll, no gear out.
const CRAFT_RECIPES := {
	"craft_cleanse_tonic": {"ingredients": {"river_herb": 1, "honey": 1},
		"output": "cleanse_tonic", "count": 1, "teacher": "npc_maren",
		"learn_source": "alchemy_lesson", "chapter_min": 2, "kind": "alchemy"},
	"craft_repair_kit": {"ingredients": {"timber": 2, "iron_nails": 3},
		"output": "repair_kit", "count": 1, "teacher": "npc_repairer",
		"learn_source": "repair_job", "chapter_min": 1, "kind": "repair"},
	"craft_carved_bird": {"ingredients": {"timber": 1},
		"output": "carved_bird_gift", "count": 1, "teacher": "npc_repairer",
		"learn_source": "repair_job", "chapter_min": 1, "kind": "gift"},
}

# 76: few statuses, buildup before trigger, declared stack rule.
const STATUSES := {
	"burn": {"class": "dot", "threshold": 100.0, "duration": 4.0,
		"tick_damage": 3.0, "stack_rule": "refresh", "stack_cap": 1,
		"cleanse": "rest_or_tonic"},
	"exposed": {"class": "vulnerability", "threshold": 80.0, "duration": 6.0,
		"defence_mult": 0.85, "stack_rule": "refresh", "stack_cap": 1,
		"cleanse": "expires"},
	"stagger": {"class": "control", "threshold": 100.0, "duration": 1.2,
		"stack_rule": "refresh", "stack_cap": 1, "cleanse": "expires"},
	"corruption_mark": {"class": "corruption", "threshold": 100.0,
		"duration": 10.0, "stack_rule": "stack_intensity", "stack_cap": 3,
		"cleanse": "sanctuary_or_tonic"},
}

# Mobile perf budgets [Proposal] — validator input, tune on device.
# draw_calls is the BOUNDARIES design target (worst view incl.
# shadow/UI/VFX); review/ship-block tiers live only in
# SysPerfBudget.DRAW_REVIEW/DRAW_SHIP_BLOCK. The old 180 was a
# stale cap, superseded 2026-12-28 — never quote it as a budget.
const PERF_BUDGETS := {
	"draw_calls": 120, "triangles": 350000, "lights": 8,
	"shadow_lights": 2, "particles": 4000, "nodes": 3000,
	"mesh_instances": 1200,
}


static func item(id: String) -> Dictionary:
	return ITEMS.get(id, {})


static func validate_all() -> Array[String]:
	var e: Array[String] = []
	if CONSUMABLE_MODEL != "charges":
		e.append("consumable_model_not_flask_charges")
	if CONSUMABLE_CHARGES_MAX < 1:
		e.append("consumable_charges_max_invalid")
	if FLASK_HEAL_FRACTION <= 0.0 or FLASK_HEAL_FRACTION > 1.0 \
			or FLASK_HEAL_SECONDS <= 0.0 \
			or FLASK_DRINK_LOCK_SECONDS < 0.0 \
			or FLASK_DRINK_LOCK_SECONDS > FLASK_HEAL_SECONDS:
		e.append("flask_tuning_invalid")
	var flask: Dictionary = HEALING.get("field_consumable", {})
	if flask.is_empty() \
			or not is_equal_approx(float(flask.get("fraction", -1.0)),
					FLASK_HEAL_FRACTION) \
			or not is_equal_approx(float(flask.get("heal_seconds", -1.0)),
					FLASK_HEAL_SECONDS) \
			or not is_equal_approx(float(flask.get("cast_seconds", -1.0)),
					FLASK_DRINK_LOCK_SECONDS) \
			or bool(flask.get("repays_ult_debt", true)) \
			or not bool(flask.get("interruptible", false)):
		e.append("flask_healing_row_drift")
	# D1: no purchasable/farmable heal may creep back in as an item,
	# vendor line, or craft output under the deleted potion model.
	if ITEMS.has("field_poultice"):
		e.append("deleted_potion_item_present")
	for vid2: String in VENDORS:
		for s2: Dictionary in VENDORS[vid2].get("stock", []):
			if String(s2.get("item", "")) == "field_poultice":
				e.append("deleted_potion_vendor_stock:" + vid2)
	for rid2: String in CRAFT_RECIPES:
		if String(CRAFT_RECIPES[rid2].get("output", "")) \
				== "field_poultice":
			e.append("deleted_potion_craft_output:" + rid2)
	for src2: String in FLASK_REFILL_SOURCES:
		if src2 not in ["sanctuary_rest", "meal_rest", "death_respawn"]:
			e.append("flask_refill_source_not_closed:" + src2)
	for id: String in ITEMS:
		var d: Dictionary = ITEMS[id]
		if d.get("category", "") not in ITEM_CATEGORIES:
			e.append("item_category:" + id)
		if int(d.get("stack", 0)) < 1:
			e.append("item_stack:" + id)
		# No infinite-money loop: sell-back always at a loss (82).
		if int(d.get("buy", 0)) > 0 and int(d.get("sell", 0)) >= int(d["buy"]):
			e.append("sell_not_at_loss:" + id)
		if d.get("category", "") in UNSELLABLE and int(d.get("sell", 0)) != 0:
			e.append("unsellable_priced:" + id)
	for vid: String in VENDORS:
		var v: Dictionary = VENDORS[vid]
		if String(v.get("keeper", "")) == "":
			e.append("vendor_keeper:" + vid)
		for s: Dictionary in v.get("stock", []):
			var d: Dictionary = item(String(s.get("item", "")))
			if d.is_empty():
				e.append("vendor_unknown_item:%s/%s" % [vid, s.get("item", "")])
			elif d["category"] in VENDOR_BANNED:
				e.append("vendor_banned:%s/%s" % [vid, s["item"]])
			elif bool(d.get("staple", false)) and int(s.get("limit", 0)) != -1:
				e.append("staple_can_stock_out:%s/%s" % [vid, s["item"]])
			# limit is -1 (staple) or >=1; 0/<-1 reads as infinite
			# stock in buy(). price_override must stay positive.
			if int(s.get("limit", 0)) == 0 or int(s.get("limit", 0)) < -1:
				e.append("vendor_limit_invalid:%s/%s" % [vid, s.get("item", "")])
			if s.has("price_override") and int(s["price_override"]) <= 0:
				e.append("vendor_price_override_invalid:%s/%s"
						% [vid, s.get("item", "")])
		for svc: String in v.get("services", {}):
			if int(v["services"][svc]) < 0:
				e.append("vendor_service_negative:%s/%s" % [vid, svc])
	for src: String in HEALING:
		if src not in HEAL_SOURCES:
			e.append("heal_source_not_closed:" + src)
	for src: String in HEAL_SOURCES:
		if src not in HEALING:
			e.append("heal_source_missing:" + src)
	for cls: String in MEAL_BUFFS:
		if cls not in MEAL_BUFF_CLASSES:
			e.append("meal_buff_not_closed:" + cls)
	_check_recipes(COOKING_RECIPES, e, true)
	_check_recipes(CRAFT_RECIPES, e, false)
	for sid: String in STATUSES:
		var d: Dictionary = STATUSES[sid]
		if d.get("class", "") not in STATUS_CLASSES:
			e.append("status_class:" + sid)
		if d.get("stack_rule", "") not in STACK_RULES:
			e.append("status_stack_rule:" + sid)
		if int(d.get("stack_cap", 0)) < 1 or String(d.get("cleanse", "")) == "":
			e.append("status_uncapped_or_no_cleanse:" + sid)
	var tiers: Array = PROGRESSION["crystal_tiers"]
	for i in range(1, tiers.size()):
		if int(tiers[i]["resonance"]) <= int(tiers[i - 1]["resonance"]):
			e.append("crystal_tiers_not_ascending")
	return e


static func _check_recipes(recipes: Dictionary, e: Array[String],
		cooking: bool) -> void:
	for rid: String in recipes:
		var r: Dictionary = recipes[rid]
		var ings: Dictionary = r.get("ingredients", {})
		if ings.is_empty() or ings.size() > 3:
			e.append("recipe_ingredient_count:" + rid)
		for iid: String in ings:
			if item(iid).is_empty() or int(ings[iid]) < 1:
				e.append("recipe_ingredient:%s/%s" % [rid, iid])
		if String(r.get("teacher", "")) == "" \
				or String(r.get("learn_source", "")) == "":
			e.append("recipe_untaught:" + rid) # 78/93: learned from people
		if cooking:
			if r.get("buff", "") not in MEAL_BUFF_CLASSES:
				e.append("recipe_buff:" + rid)
		else:
			var out: Dictionary = item(String(r.get("output", "")))
			if out.is_empty() or out["category"] not in CRAFT_OUTPUT_CATEGORIES:
				e.append("craft_output:" + rid)
			if int(r.get("count", 0)) < 1 or int(r.get("chapter_min", 0)) < 1:
				e.append("craft_count_or_chapter: " + rid)
