extends AutoworkTest
## D1 capped refillable flask (Neonyne approved 2026-12-28,
## proposal B): charges, heal-over-time + drink lock + damage
## interrupt, sanctuary/cooking-rest/death refill (shrine never),
## HUD touch button + charge pips, save persistence, balance
## tables, deleted potion model. Maker tests; independent QC owed.

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	add_child(main)
	main._ready()
	for child_name in ["GreyboxBriarford", "BriarfordModels"]:
		var child := main.get_node_or_null(child_name)
		if child != null and child.has_method("_ready"):
			child._ready()
	main._bind_hud()
	main.front_end.emit_signal("new_game_requested", 0)
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func test_balance_tables_flask_contract() -> void:
	assert_eq(SysBalance.CONSUMABLE_MODEL, "charges")
	assert_eq(SysBalance.CONSUMABLE_CHARGES_MAX, 3)
	assert_almost_eq(SysBalance.FLASK_HEAL_FRACTION, 0.40, 0.0001)
	assert_almost_eq(SysBalance.FLASK_HEAL_SECONDS, 2.0, 0.0001)
	assert_almost_eq(SysBalance.FLASK_DRINK_LOCK_SECONDS, 1.2, 0.0001)
	assert_eq(SysBalance.FLASK_REFILL_SOURCES,
			["sanctuary_rest", "meal_rest", "death_respawn"]
			as Array[String])
	assert_true(SysBalance.validate_all().is_empty(),
			"balance errors: %s" % [SysBalance.validate_all()])
	# Losing potion model deleted: no item, stock, or craft output.
	assert_false(SysBalance.ITEMS.has("field_poultice"))
	for vid: String in SysBalance.VENDORS:
		for s: Dictionary in SysBalance.VENDORS[vid].get("stock", []):
			assert_ne(String(s.get("item", "")), "field_poultice")
	for rid: String in SysBalance.CRAFT_RECIPES:
		assert_ne(String(SysBalance.CRAFT_RECIPES[rid].get(
				"output", "")), "field_poultice")
	assert_true(InputMap.has_action("flask"),
			"keyboard flask action must exist")


func test_flask_drink_heal_over_time_and_lock() -> void:
	var rec := SysRecovery.new()
	assert_eq(rec.flask_charges(), 3, "fresh flask starts full")
	var r := rec.use_flask(50.0, 100.0)
	assert_true(bool(r["ok"]))
	assert_eq(int(r["charges_left"]), 2, "charge spent at drink start")
	assert_almost_eq(float(r["heal_total"]), 40.0, 0.001)
	assert_true(rec.is_drinking())
	assert_almost_eq(rec.flask_lock_left(), 1.2, 0.001)
	# Second drink while drinking refuses, spends nothing.
	r = rec.use_flask(50.0, 100.0)
	assert_false(bool(r["ok"]))
	assert_eq(String(r["reason"]), "already_drinking")
	assert_eq(rec.flask_charges(), 2)
	# Half the heal duration: half the heal, lock still on.
	var tick := rec.tick_flask(1.0, 50.0, 100.0)
	assert_almost_eq(float(tick["new_hp"]), 70.0, 0.001)
	assert_true(bool(tick["drinking"]))
	assert_almost_eq(float(tick["lock_left"]), 0.2, 0.001)
	# Lock lifts at 1.2 s while heal continues to 2.0 s.
	tick = rec.tick_flask(0.2, 70.0, 100.0)
	assert_almost_eq(float(tick["lock_left"]), 0.0, 0.001)
	assert_true(bool(tick["drinking"]))
	tick = rec.tick_flask(5.0, float(tick["new_hp"]), 100.0)
	assert_almost_eq(float(tick["new_hp"]), 90.0, 0.001)
	assert_false(bool(tick["drinking"]))
	assert_eq(rec.flask_charges(), 2)


func test_flask_interrupt_spends_charge_and_refusals() -> void:
	var rec := SysRecovery.new()
	assert_true(bool(rec.use_flask(50.0, 100.0)["ok"]))
	var tick := rec.tick_flask(0.5, 50.0, 100.0)
	assert_almost_eq(float(tick["new_hp"]), 60.0, 0.001)
	assert_true(rec.cancel_flask(), "damage interrupt cancels drink")
	assert_false(rec.is_drinking())
	assert_eq(rec.flask_charges(), 2, "interrupt never refunds charge")
	tick = rec.tick_flask(2.0, 60.0, 100.0)
	assert_almost_eq(float(tick["new_hp"]), 60.0, 0.001,
			"no heal lands after interrupt")
	assert_false(rec.cancel_flask(), "nothing to interrupt twice")
	# Refusals spend nothing.
	assert_eq(String(rec.use_flask(100.0, 100.0)["reason"]),
			"nothing_to_heal")
	assert_eq(String(rec.use_flask(NAN, 100.0)["reason"]),
			"invalid_hp")
	assert_eq(String(rec.use_flask(50.0, 100.0,
			{"telegraph_committed": true})["reason"]),
			"telegraph_committed")
	assert_eq(rec.flask_charges(), 2)
	# Hostile tick delta is a no-op, never a wedge/free heal.
	assert_true(bool(rec.use_flask(50.0, 100.0)["ok"]))
	tick = rec.tick_flask(NAN, 50.0, 100.0)
	assert_almost_eq(float(tick["new_hp"]), 50.0, 0.001)
	assert_true(rec.is_drinking())
	rec.cancel_flask()
	# Empty flask.
	rec.field_charges = 0
	assert_eq(String(rec.use_flask(50.0, 100.0)["reason"]),
			"no_charges")


func test_flask_ult_debt_ceiling() -> void:
	var rec := SysRecovery.new()
	rec.note_ultimate_self_damage(40.0)
	# Ceiling is 60: only 10 of the 40 HP charge can land.
	var r := rec.use_flask(50.0, 100.0)
	assert_true(bool(r["ok"]))
	assert_almost_eq(float(r["heal_total"]), 10.0, 0.001)
	var tick := rec.tick_flask(2.0, 50.0, 100.0)
	assert_almost_eq(float(tick["new_hp"]), 60.0, 0.001,
			"flask cannot repay ult debt")
	assert_almost_eq(rec.ult_debt, 40.0, 0.001)
	# At the ceiling, drinking is refused rather than wasted.
	assert_eq(String(rec.use_flask(60.0, 100.0)["reason"]),
			"nothing_to_heal")
	assert_eq(rec.flask_charges(), 2)


func test_flask_refill_sources_closed() -> void:
	var rec := SysRecovery.new()
	rec.field_charges = 0
	# Shrine / healer / unknown sources never refill.
	assert_eq(rec.refill_flask("shrine"), 0)
	assert_eq(rec.refill_flask("healer_service"), 0)
	assert_eq(rec.refill_flask(""), 0)
	var r := rec.heal("healer_service", 50.0, 100.0,
			{"at_hearth": true})
	assert_true(bool(r["ok"]))
	assert_eq(rec.flask_charges(), 0, "healer does not refill flask")
	# Cooking/meal rest refills.
	r = rec.heal("meal_rest", 50.0, 100.0, {"at_hearth": true})
	assert_true(bool(r["ok"]))
	assert_eq(rec.flask_charges(), 3)
	# Sanctuary rest refills; refused sanctuary rest does not.
	rec.field_charges = 1
	r = rec.heal("sanctuary_rest", 50.0, 100.0, {})
	assert_false(bool(r["ok"]))
	assert_eq(rec.flask_charges(), 1)
	r = rec.heal("sanctuary_rest", 50.0, 100.0,
			{"at_sanctuary": true})
	assert_true(bool(r["ok"]))
	assert_eq(rec.flask_charges(), 3)
	# Death respawn refills and clears debt + drink.
	rec.field_charges = 0
	rec.note_ultimate_self_damage(10.0)
	rec.clear_ult_debt()
	assert_eq(rec.flask_charges(), 3)
	assert_almost_eq(rec.ult_debt, 0.0, 0.001)
	# Cooking rest path (SysCooking.rest -> meal_rest) refills.
	var cook := SysCooking.new()
	var inv := SysInventory.new()
	rec.field_charges = 0
	r = cook.rest("meal", 50.0, 100.0, rec, inv)
	assert_true(bool(r["ok"]))
	assert_eq(rec.flask_charges(), 3, "cooking rest refills flask")
	# Anti-softlock audit: flask model reported, floor intact.
	var audit := SysRecovery.anti_softlock_audit({
			"sanctuary_reachable": true,
			"route_lethal_at_1hp": false,
			"death_respawn_works": true})
	assert_true(bool(audit["ok"]), "softlock: %s" % [audit["problems"]])
	assert_eq(String(audit["consumable_model"]), "charges")


func test_flask_save_dict_sanitise() -> void:
	var rec := SysRecovery.new()
	rec.field_charges = 1
	rec.note_ultimate_self_damage(7.0)
	var d := rec.to_dict()
	assert_eq(int(d["flask_charges"]), 1)
	assert_eq(String(d["consumable_model"]), "charges")
	var loaded := SysRecovery.new()
	loaded.from_dict(d)
	assert_eq(loaded.flask_charges(), 1)
	assert_almost_eq(loaded.ult_debt, 7.0, 0.001)
	# Over-cap clamps to Ch.1 cap; negative clamps to 0.
	loaded.from_dict({"flask_charges": 99})
	assert_eq(loaded.flask_charges(), 3)
	loaded.from_dict({"flask_charges": -2})
	assert_eq(loaded.flask_charges(), 0)
	# Corrupt present value fails closed; missing key = legacy full.
	loaded.from_dict({"flask_charges": "lots"})
	assert_eq(loaded.flask_charges(), 0)
	loaded.from_dict({"flask_charges": NAN})
	assert_eq(loaded.flask_charges(), 0)
	loaded.from_dict({"ult_debt": 5.0})
	assert_eq(loaded.flask_charges(), 3, "pre-flask save starts full")
	loaded.from_dict({"ult_debt": NAN, "flask_charges": 2})
	assert_almost_eq(loaded.ult_debt, 0.0, 0.001)
	assert_eq(loaded.flask_charges(), 2)


func test_touch_flask_button_layout_pips_press() -> void:
	assert_true(&"flask" in MobileTouchCluster.BUTTONS)
	assert_true(float(MobileTouchCluster.BUTTONS[&"flask"][1]) >= 48.0,
			"flask button under 48dp floor")
	for mirror: bool in [false, true]:
		var layout := MobileTouchCluster.layout_buttons(
				Rect2(0, 0, 1600, 720), 1.0, mirror)
		assert_true(layout.has(&"flask"))
		var flask: Dictionary = layout[&"flask"]
		for action: StringName in layout:
			if action == &"flask":
				continue
			var other: Dictionary = layout[action]
			var gap := (flask["pos"] as Vector2).distance_to(
					other["pos"]) - float(flask["radius"]) \
					- float(other["radius"])
			assert_true(gap >= 8.0,
					"flask/%s gap %.1fdp" % [action, gap])
	var touch := MobileTouchCluster.new()
	add_child(touch)
	touch.size = Vector2(1600, 720)
	assert_true(&"flask" in touch.visible_actions())
	touch.set_flask_charges(2, 3)
	assert_eq(touch.flask_charges(), Vector2i(2, 3))
	touch.set_flask_charges(99, 3)
	assert_eq(touch.flask_charges(), Vector2i(3, 3), "pips clamp")
	touch.set_flask_charges(-1, 3)
	assert_eq(touch.flask_charges(), Vector2i(0, 3))
	var pressed: Array[String] = []
	touch.action_pressed.connect(
			func(a: StringName) -> void: pressed.append(String(a)))
	var pos: Vector2 = touch.buttons()[&"flask"]["pos"]
	touch.simulate_press(0, pos)
	assert_eq(pressed, ["flask"])
	touch.simulate_release(0)
	# Locked (empty) flask press denies, never fires the action.
	touch.set_action_state(&"flask", true, 1.0)
	touch.simulate_press(1, pos)
	assert_eq(pressed, ["flask"], "locked flask must not re-fire")
	touch.free()


func test_main_flask_drink_lock_interrupt_refill_save() -> void:
	_main = _make_main()
	assert_true(_main.game_started)
	var recovery: RefCounted = _main.systems["recovery"]
	assert_eq(int(recovery.call("flask_charges")), 3)
	_main.player.hp = 50.0
	_main._prev_player_hp = 50.0
	# Wake dialogue is open: drink refuses busy, spends nothing.
	var busy := _main.try_use_flask()
	assert_false(bool(busy["ok"]))
	assert_eq(String(busy["reason"]), "busy")
	assert_eq(int(recovery.call("flask_charges")), 3)
	_main.dialogue.emit_signal("dialogue_finished", "ch1_wake", false)
	_main.dialogue.call("skip")
	# Touch FLASK signal routes to a drink; charge spends at start.
	_main.mobile_hud.emit_signal("action_pressed", &"flask")
	assert_true(bool(_main.last_flask_result.get("ok", false)),
			"flask drink refused: %s" % [_main.last_flask_result])
	assert_eq(int(recovery.call("flask_charges")), 2)
	assert_true(_main._flask_locked())
	# Buffered attack during the lock is drained, never fires late.
	_main.player.buffer.push(&"attack", Time.get_ticks_msec())
	_main._physics_process(0.5)
	assert_almost_eq(_main.player.hp, 60.0, 0.01,
			"heal-over-time lands in physics tick")
	assert_false(_main.player.buffer.has(&"attack",
			Time.get_ticks_msec()), "lock drains buffered attack")
	# Damage interrupts: remaining heal dies, charge stays spent.
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(5.0))
	assert_false(_main._flask_drinking(), "damage interrupts drink")
	assert_eq(int(recovery.call("flask_charges")), 2)
	var hp_after_hit := _main.player.hp
	_main._physics_process(0.5)
	assert_almost_eq(_main.player.hp, hp_after_hit, 0.01)
	# Shrine examine never refills (sanctuary/shrine split, D1).
	recovery.set("field_charges", 0)
	_main.player.global_position = Vector3(0, 0, 18)
	_main._tick_world(0.3)
	assert_eq(String(_main.current_interactable.get("kind", "")),
			"shrine")
	assert_eq(_main.try_world_interact(),
			"examine:banner_road.shrine")
	assert_eq(int(recovery.call("flask_charges")), 0,
			"shrine must not refill flask")
	# Sanctuary rest refills through main wiring.
	_main.player.global_position = Vector3(-12.2, 1.2, -10.6)
	_main._tick_world(0.3)
	assert_eq(String(_main.current_interactable.get("kind", "")),
			"sanctuary")
	assert_eq(_main.try_world_interact(), "rest:briarford")
	assert_eq(int(recovery.call("flask_charges")), 3,
			"sanctuary rest refills flask in main")
	# Meal/cooking rest service refills through main wiring.
	recovery.set("field_charges", 0)
	_main.systems["inventory"].set("coin", 100)
	_main._on_service_requested("vendor_second_bowl_inn", "rest")
	assert_true(bool(_main.last_service_result.get("ok", false)))
	assert_eq(int(recovery.call("flask_charges")), 3,
			"meal rest refills flask in main")
	# Save persistence: charges ride world_deltas.systems.
	recovery.set("field_charges", 1)
	_main._persist() # persist disabled: sync only, no disk write
	var state: Dictionary = _main.save.get("state")
	var sys: Dictionary = (state["world_deltas"] as Dictionary)["systems"]
	assert_eq(int(sys["flask_charges"]), 1)
	assert_eq(String(sys["consumable_model"]), "charges")
	var checked: Dictionary = SaveGame.validate(state)
	assert_true(bool(checked["ok"]))
	_main._reset_systems()
	_main.save.set("state", checked["state"])
	_main._apply_loaded_state(false)
	assert_eq(int(_main.systems["recovery"].call("flask_charges")), 1,
			"charges survive save round-trip")
	# Legacy save (no flask fields) loads full; corrupt loads 0.
	var legacy: Dictionary = checked["state"].duplicate(true)
	var legacy_sys: Dictionary = \
			(legacy["world_deltas"] as Dictionary)["systems"]
	legacy_sys.erase("recovery")
	legacy_sys.erase("flask_charges")
	_main.save.set("state", legacy)
	_main._apply_loaded_state(false)
	assert_eq(int(_main.systems["recovery"].call("flask_charges")), 3)
	var corrupt: Dictionary = checked["state"].duplicate(true)
	((corrupt["world_deltas"] as Dictionary)["systems"]
			as Dictionary)["recovery"] = {"flask_charges": "lots"}
	_main.save.set("state", corrupt)
	_main._apply_loaded_state(false)
	assert_eq(int(_main.systems["recovery"].call("flask_charges")), 0)
	# Death respawn refills.
	_main.save.set("state", checked["state"])
	_main._apply_loaded_state(false)
	_main.systems["recovery"].set("field_charges", 0)
	_main.player.hp = 5.0
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(50.0))
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_eq(int(_main.systems["recovery"].call("flask_charges")), 3,
			"death respawn refills flask")
	_free_main()
