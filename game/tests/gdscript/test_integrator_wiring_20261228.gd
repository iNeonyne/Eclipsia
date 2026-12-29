extends AutoworkTest
## Integrator wiring 2026-12-28 (maker tests, independent QC owed):
## story unlock enforcement on the 3D path, dialogue first-viewing
## skip guard + seen sync, Alba reoffer/abandon-reaccept routing,
## settings consumers (marker/left-handed/opacity/haptics/text
## speed), corrupted-remnant boss telegraph token cost.
## Persist off: no real save touched; settings path redirected.

var _main: Main3D


class FakeCoordinator:
	extends Node
	var costs: Array[int] = []
	func try_acquire_telegraph(_e: Node, token_cost: int = 1) -> bool:
		costs.append(token_cost)
		return true
	func release_telegraph(_e: Node) -> void:
		pass


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	main.boot_front_end = false
	add_child(main)
	main._ready()
	# Off-tree Autowork: MobileHud children build only on _ready,
	# which in-tree boot fires from add_child in _wire_systems.
	if main.mobile_hud.get("hud") == null:
		main.mobile_hud.call("_ready")
		if main.mobile_hud.get("screens") != null:
			main.mobile_hud.call("set_screen_data_provider",
					main._screen_data)
		if main.mobile_hud.get("choice_polish") != null:
			main.mobile_hud.call("bind_dialogue", main.dialogue)
		main._apply_initial_settings()
	main._bind_hud()
	main._sync_hud_combat()
	_main = main
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func _state() -> Dictionary:
	return _main.save.get("state")


func _hud() -> Node:
	return _main.mobile_hud.get("hud")


func test_ch1_unlock_gates_input_and_hud() -> void:
	_make_main()
	var state := _state()
	state["chapter"] = 1
	state["quest_flags"] = {}
	_main.player.set_form(Combat3DFormKit.Form.DUAL)
	_main._sync_hud_combat()
	# Dual only in Ch.1: swap is a no-op, HUD shows no next form.
	assert_false(_main._on_form_swap())
	assert_eq(_main.player.form, Combat3DFormKit.Form.DUAL)
	assert_eq(String(_hud().call("form_state")["next_form"]), "")
	# Dawnbrand locked before resonance; S2/S3/ult locked too.
	assert_true(bool(_hud().call("skill_cooldown",
			&"skill_dawnbrand")["locked"]))
	assert_true(bool(_hud().call("skill_cooldown",
			&"skill_2")["locked"]))
	# Touch skill/ult presses never reach execution.
	_main.mobile_hud.emit_signal("action_pressed", &"skill_dawnbrand")
	_main.mobile_hud.emit_signal("action_pressed", &"ultimate")
	_main._physics_process(0.016)
	assert_eq(_main.player.skill_cooldown_left(0), 0.0)
	assert_false(_main.player.ult_active())
	# Keyboard-buffered locked presses are drained, not fired late.
	var now := Time.get_ticks_msec()
	_main.player.buffer.push(&"skill_dawnbrand", now)
	_main.player.buffer.push(&"ultimate", now)
	_main.player.buffer.push(&"form_switch", now)
	_main._physics_process(0.016)
	assert_eq(_main.player.skill_cooldown_left(0), 0.0)
	assert_false(_main.player.ult_active())
	assert_eq(_main.player.form, Combat3DFormKit.Form.DUAL)
	assert_false(_main.player.buffer.has(&"skill_dawnbrand",
			Time.get_ticks_msec()))
	_free_main()


func test_resonance_unlocks_dawnbrand_only() -> void:
	_make_main()
	var state := _state()
	state["chapter"] = 1
	state["quest_flags"] = {"flag_dawnbrand_resonance_done": true}
	_main._sync_hud_combat()
	assert_false(bool(_hud().call("skill_cooldown",
			&"skill_dawnbrand")["locked"]))
	assert_true(bool(_hud().call("skill_cooldown",
			&"skill_2")["locked"]), "S2 milestone tier 0 in save: locked")
	_main.mobile_hud.emit_signal("action_pressed", &"skill_dawnbrand")
	_main._physics_process(0.016)
	assert_true(_main.player.skill_cooldown_left(0) > 0.0,
			"Dawnbrand Arc fires after resonance")
	_free_main()


func test_form_unlock_chapters_and_loaded_restore() -> void:
	_make_main()
	var state := _state()
	# Loaded locked form restores as Dual and state is corrected.
	state["chapter"] = 1
	state["form"] = "scythe"
	_main._apply_loaded_state(false)
	assert_eq(_main.player.form, Combat3DFormKit.Form.DUAL)
	assert_eq(String(state["form"]), "dual_blades")
	# Ch.2: Dual <-> Sword, Scythe skipped; HUD next is truthful.
	state["chapter"] = 2
	_main._sync_hud_combat()
	assert_eq(String(_hud().call("form_state")["next_form"]), "sword")
	assert_true(_main._on_form_swap())
	assert_eq(_main.player.form, Combat3DFormKit.Form.SWORD)
	assert_eq(String(_hud().call("form_state")["next_form"]),
			"dual_blades")
	assert_true(_main._on_form_swap())
	assert_eq(_main.player.form, Combat3DFormKit.Form.DUAL)
	# Ch.4: full cycle incl. Scythe; restore honours it.
	state["chapter"] = 4
	assert_true(_main._on_form_swap())
	assert_true(_main._on_form_swap())
	assert_eq(_main.player.form, Combat3DFormKit.Form.SCYTHE)
	_main.player.set_form(Combat3DFormKit.Form.DUAL)
	state["form"] = "scythe" # after set_form: it writes state form
	_main._apply_loaded_state(false)
	assert_eq(_main.player.form, Combat3DFormKit.Form.SCYTHE)
	# Ultimate stays locked until Ch.8.
	_main.mobile_hud.emit_signal("action_pressed", &"ultimate")
	_main._physics_process(0.016)
	assert_false(_main.player.ult_active())
	state["chapter"] = 8
	_main.player.hp = Combat3DPlayerProto.MAX_HP
	_main.mobile_hud.emit_signal("action_pressed", &"ultimate")
	_main._physics_process(0.016)
	assert_true(_main.player.ult_active(), "ult fires in Ch.8")
	_free_main()


func test_dialogue_skip_guard_and_seen_sync() -> void:
	_make_main()
	var state := _state()
	state["chapter"] = 1
	state["quest_flags"] = {"flag_ch1_wake_done": true}
	state["seen_dialogue"] = ["ch1_wake"]
	_main._sync_dialogue_seen()
	assert_true(bool(_main.dialogue.get("first_viewing_skip_guard")))
	# Seen sequence may skip; unseen may not.
	assert_true(bool(_main.dialogue.call("start_sequence", "ch1_wake")))
	assert_true(bool(_main.dialogue.call("can_skip_current")))
	_main.dialogue.call("skip")
	assert_false(bool(_main.dialogue.call("is_active")), "dialogue closed")
	assert_true(bool(_main.dialogue.call(
			"start_sequence", "ch1_first_fight")))
	assert_false(bool(_main.dialogue.call("can_skip_current")))
	_main.dialogue.call("skip")
	assert_true(bool(_main.dialogue.call("is_active")),
			"first viewing cannot be skipped")
	# Watching to the end lands seen in save + guard via main sync.
	_main.dialogue.emit_signal("dialogue_finished",
			"ch1_first_fight", false)
	assert_true((state["seen_dialogue"] as Array).has(
			"ch1_first_fight"))
	assert_true(bool(_main.dialogue.call("can_skip_current")))
	_main.dialogue.call("skip")
	# Skip closes first_fight; main chains ch1_found into the box.
	assert_true(bool(_main.dialogue.call("is_active")),
			"found chained after first fight")
	_main.dialogue.call("_finish", false)
	assert_false(bool(_main.dialogue.call("is_active")), "dialogue closed")
	_free_main()


func _seed_meal_done() -> Dictionary:
	var state := _state()
	state["chapter"] = 1
	state["quest_flags"] = {"flag_first_meal_done": true,
			"flag_region_west_open": true}
	return state


func test_alba_reoffer_line_then_offer() -> void:
	_make_main()
	var state := _seed_meal_done()
	assert_true(bool(_main.quest.call("defer", state)["ok"]))
	# First talk back: authored reoffer line, not the full offer.
	assert_eq(_main.try_alba_interact(), "reoffer_line")
	assert_eq(String(_main.dialogue.call("current_line_id")),
			"dlg_sq_west_second_bowl_reoffer_01")
	_main.dialogue.call("_finish", false)
	# Next talk: full offer again, accept still reachable.
	assert_eq(_main.try_alba_interact(), "sq_second_bowl_offer")
	_main.dialogue.emit_signal("choice_made", "choice_offer",
			"accept", {"quest_state": "active"})
	assert_true(bool(_main.last_choice_result.get("ok", false)))
	_main.dialogue.call("_finish", false)
	assert_eq(String(_main.quest.call("quest", state)["state"]),
			"active")
	_free_main()


func test_alba_abandon_line_then_reaccept() -> void:
	_make_main()
	var state := _seed_meal_done()
	assert_true(bool(_main.quest.call("accept", state)["ok"]))
	var q: Dictionary = _main.quest.call("quest", state).duplicate()
	q["delivered_millow"] = true
	(state["quests"] as Dictionary)[
			SaveGame.QUEST_ID_SECOND_BOWL] = q
	assert_true(bool(_main.quest.call("abandon", state)["ok"]))
	# First talk: abandon line for one delivery.
	assert_eq(_main.try_alba_interact(), "abandon_line")
	assert_eq(String(_main.dialogue.call("current_line_id")),
			"dlg_sq_west_second_bowl_abandon_01")
	_main.dialogue.call("_finish", false)
	assert_eq(String(_main.quest.call("quest", state)["state"]),
			"abandoned")
	# Next talk: reaccept + matching line, deliveries persist.
	assert_eq(_main.try_alba_interact(), "reaccept_line")
	assert_eq(String(_main.dialogue.call("current_line_id")),
			"dlg_sq_west_second_bowl_reaccept_01")
	_main.dialogue.call("_finish", false)
	q = _main.quest.call("quest", state)
	assert_eq(String(q["state"]), "active")
	assert_true(bool(q["delivered_millow"]))
	_free_main()


func test_settings_consumers() -> void:
	_make_main()
	var panel: Node = _main.mobile_hud.get("pause_panel")
	assert_not_null(panel)
	panel.set("settings_path", "user://test_integrator_settings.cfg")
	var touch: Node = _main.mobile_hud.get("touch")
	panel.call("set_setting", &"left_handed", true)
	assert_true(bool(touch.get("left_handed")))
	panel.call("set_setting", &"left_handed", false)
	assert_false(bool(touch.get("left_handed")))
	panel.call("set_setting", &"joystick_opacity", 0.5)
	assert_almost_eq(float(_main.mobile_hud.get("joystick_opacity")),
			0.5, 0.001)
	# UI cycle2: opacity is stick-only; the whole cluster (buttons/
	# labels/hit areas) must NOT dim via self_modulate any more.
	assert_almost_eq(float(touch.get("joystick_opacity")), 0.5, 0.001)
	assert_almost_eq((touch.get("self_modulate") as Color).a, 1.0, 0.001)
	panel.call("set_setting", &"marker_mode", "Direction")
	assert_eq(_main.marker_mode, "Direction")
	assert_eq(String(_main.mobile_hud.get("marker_mode")), "Direction")
	assert_eq(String(_main._screen_data()["marker_mode"]), "Direction")
	panel.call("set_setting", &"marker_mode", "Off")
	assert_eq(String(_main._screen_data()["marker_mode"]), "Off")
	panel.call("set_setting", &"haptics", false)
	assert_false(_main.haptics_enabled)
	assert_false(bool(_main.mobile_hud.get("haptics_enabled")))
	panel.call("set_setting", &"text_speed", 1.5)
	assert_almost_eq(_main.text_speed, 1.5, 0.001)
	assert_almost_eq(float(_main.mobile_hud.get("text_speed")),
			1.5, 0.001)
	_free_main()


func test_corrupted_remnant_token_cost() -> void:
	var coord := FakeCoordinator.new()
	add_child(coord)
	var target := Node2D.new()
	target.position = Vector2(560, 500)
	add_child(target)
	var normal := CorruptedRemnant.new()
	normal.position = Vector2(500, 500)
	add_child(normal)
	normal.telegraph_coordinator = coord
	normal.target = target
	assert_true(normal.start_telegraph())
	var boss := CorruptedRemnant.new()
	boss.is_boss = true
	boss.position = Vector2(500, 500)
	add_child(boss)
	boss.telegraph_coordinator = coord
	boss.target = target
	assert_true(boss.start_telegraph())
	assert_eq(coord.costs, [1, 2] as Array[int],
			"normal major=1, boss major=2 tokens")
	normal.free()
	boss.free()
	target.free()
	coord.free()
