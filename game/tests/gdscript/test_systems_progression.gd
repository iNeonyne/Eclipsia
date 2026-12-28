extends AutoworkTest
## Systems: balance validator, progression, inventory/vendors,
## recovery anti-softlock, cooking/rest, crafting, statuses.
## Playbooks 76/78/82/93/96. Pure logic, no scene files touched.


func test_balance_tables_validate_clean() -> void:
	var errors := SysBalance.validate_all()
	assert_true(errors.is_empty(), "balance errors: %s" % [errors])
	# No gear category exists at all [Canon].
	assert_false("gear" in SysBalance.ITEM_CATEGORIES)
	assert_false("weapon" in SysBalance.ITEM_CATEGORIES)


func test_progression_levels_and_crystal() -> void:
	var p := SysProgression.new()
	assert_eq(p.level(), 1)
	assert_eq(p.gain_xp(SysProgression.xp_to_next(1)), 1)
	assert_eq(p.level(), 2)
	assert_true(p.stats()["max_hp"] > 100.0)
	assert_true(p.stats()["dmg_mult"] > 1.0)
	assert_eq(p.crystal_tier(), 0)
	var fresh := p.gain_resonance(3)
	assert_eq(p.crystal_tier(), 1)
	assert_true("skill_slot_2" in fresh)
	assert_true(p.gain_resonance(0).is_empty())
	# Band scaling clamps both ways.
	assert_true(SysProgression.band_scale(1, 5, 8) >= 0.85)
	assert_true(SysProgression.band_scale(40, 1, 3) <= 1.15)
	var q := SysProgression.new()
	q.from_dict(p.to_dict())
	assert_eq(q.level(), p.level())
	assert_eq(q.resonance, p.resonance)


func test_inventory_vendor_rules() -> void:
	var inv := SysInventory.new()
	inv.coin = 100
	assert_true(inv.buy("vendor_briarford_market", "barley", 3)["ok"])
	assert_eq(inv.count("barley"), 3)
	assert_eq(inv.coin, 100 - 12)
	# Staple never stocks out; limited stock does.
	assert_eq(inv.stock_left("vendor_briarford_market", "barley"), -1)
	inv.coin = 1000
	assert_true(inv.buy("vendor_travelling_trader", "cleanse_tonic", 3)["ok"])
	assert_false(inv.buy("vendor_travelling_trader", "cleanse_tonic", 1)["ok"])
	inv.restock()
	assert_true(inv.buy("vendor_travelling_trader", "cleanse_tonic", 1)["ok"])
	# Sell at a loss; quest/gift unsellable; unknown id rejected.
	var before := inv.coin
	assert_true(inv.sell("barley", 1)["ok"])
	assert_true(inv.coin - before < 4)
	inv.add("alba_soup_pot", 1)
	assert_false(inv.sell("alba_soup_pot", 1)["ok"])
	assert_eq(inv.add("iron_sword_gear", 1), 0)
	assert_false(inv.buy("vendor_briarford_market", "briarford_gate_key")["ok"])
	assert_true(inv.pay_service("vendor_second_bowl_inn", "rest")["ok"])
	assert_false(inv.pay_service("vendor_second_bowl_inn", "heal")["ok"])


func test_recovery_closed_sources_and_ult_debt() -> void:
	var rec := SysRecovery.new()
	# D1 flask: instant heal() bypass refused; use_flask owns it.
	var r := rec.heal("field_consumable", 40.0, 100.0)
	assert_false(r["ok"])
	assert_eq(r["reason"], "flask_via_use_flask")
	assert_false(rec.heal("potion_spam", 40.0, 100.0)["ok"])
	# No erasing a committed telegraph; sanctuary needs sanctuary.
	assert_false(rec.heal("sanctuary_rest", 40.0, 100.0,
		{"at_sanctuary": true, "telegraph_committed": true})["ok"])
	assert_false(rec.heal("sanctuary_rest", 40.0, 100.0)["ok"])
	rec.note_ultimate_self_damage(8.0)
	r = rec.heal("sanctuary_rest", 40.0, 100.0, {"at_sanctuary": true})
	assert_true(r["ok"])
	assert_eq(r["new_hp"], 100.0)
	assert_eq(rec.ult_debt, 0.0) # sanctuary repays ult debt
	# Anti-softlock audit passes with survivable 1-HP route.
	var audit := SysRecovery.anti_softlock_audit({
		"sanctuary_reachable": true, "route_lethal_at_1hp": false,
		"death_respawn_works": true})
	assert_true(audit["ok"], "softlock: %s" % [audit["problems"]])
	assert_eq(audit["consumable_model"], "charges")
	assert_false(SysRecovery.anti_softlock_audit({})["ok"])


func test_cooking_rest_one_buff() -> void:
	var inv := SysInventory.new()
	inv.coin = 100
	inv.buy("vendor_briarford_market", "barley", 1)
	inv.buy("vendor_briarford_market", "river_herb", 1)
	inv.buy("vendor_briarford_market", "spring_water", 1)
	inv.add("orchard_apple", 2)
	inv.add("honey", 1)
	var cook := SysCooking.new()
	assert_false(cook.cook("alba_soup", inv, {"at_hearth": true})["ok"])
	assert_true(cook.learn("alba_soup"))
	assert_true(cook.learn("orchard_compote"))
	assert_false(cook.cook("alba_soup", inv, {"at_hearth": false})["ok"])
	assert_false(cook.cook("alba_soup", inv,
		{"at_hearth": true, "in_combat": true})["ok"])
	var r := cook.cook("alba_soup", inv, {"at_hearth": true, "shared": true})
	assert_true(r["ok"] and r["shared_memory"])
	assert_eq(cook.active_buff, "hearty")
	assert_true(cook.cook("orchard_compote", inv, {"at_hearth": true})["ok"])
	assert_eq(cook.active_buff, "warm") # replaces, never stacks
	cook.tick(10.0, true) # dialogue pause: no tick-down
	assert_true(cook.buff_remaining > SysBalance.MEAL_DURATION_SECONDS - 1.0)
	var rec := SysRecovery.new()
	r = cook.rest("sanctuary", 30.0, 100.0, rec, inv)
	assert_true(r["ok"])
	assert_eq(r["new_hp"], 100.0)
	assert_eq(cook.active_buff, "")


func test_crafting_care_not_grind() -> void:
	var inv := SysInventory.new()
	inv.add("timber", 5)
	inv.add("iron_nails", 7)
	inv.add("river_herb", 4)
	inv.add("spring_water", 2)
	var craft := SysCrafting.new()
	assert_true(craft.learn("craft_repair_kit"))
	# D1: craftable heal deleted with the potion model; alchemy
	# chapter-lock is proven on the cleanse tonic instead.
	assert_false(craft.learn("craft_field_poultice"))
	assert_true(craft.learn("craft_cleanse_tonic"))
	inv.add("honey", 1)
	assert_eq(craft.craft("craft_cleanse_tonic", inv, 1)["reason"],
		"chapter_locked")
	assert_true(craft.craft("craft_cleanse_tonic", inv, 2, 1)["ok"])
	assert_eq(inv.count("cleanse_tonic"), 1)
	assert_eq(inv.add("field_poultice", 1), 0)
	var r := craft.craft("craft_repair_kit", inv, 1) # make-max = 2
	assert_true(r["ok"])
	assert_eq(r["made"], 2)
	assert_true(craft.undo_last(inv)) # bench undo refunds exactly
	assert_eq(inv.count("repair_kit"), 0)
	assert_eq(inv.count("timber"), 5)


func test_status_buildup_stack_cleanse() -> void:
	var st := SysStatus.new()
	assert_false(st.apply_buildup("burn", 60.0))
	assert_true(st.buildup_fraction("burn") > 0.5)
	assert_true(st.apply_buildup("burn", 40.0)) # triggers at 100
	assert_true(st.is_active("burn"))
	assert_true(st.apply_buildup("corruption_mark", 100.0))
	assert_true(st.apply_buildup("corruption_mark", 100.0))
	assert_eq(st.stacks("corruption_mark"), 2)
	assert_true(st.apply_buildup("corruption_mark", 100.0))
	assert_true(st.apply_buildup("corruption_mark", 100.0))
	assert_eq(st.stacks("corruption_mark"), 3) # hard cap
	# Cleanse separate from HP; rest clears at most the capped count.
	var cleansed := st.cleanse("tonic", 1)
	assert_eq(cleansed.size(), 1)
	assert_true(st.tick(99.0).size() >= 1)
	assert_false(st.is_active("burn"))
	assert_false(st.apply_buildup("unknown_status", 999.0))
