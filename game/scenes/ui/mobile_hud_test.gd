extends Node
## Headless self-test for the compact mobile HUD (scenes/ui +
## scripts/ui only). Run:
##   blazium --headless --path . res://scenes/ui/mobile_hud_test.tscn
## Prints MOBILE_HUD_TEST PASS/FAIL lines; quits 0 only if all pass.
## Device touch / visual verdict: NOT RUN (headless logic only).

var _failures: Array[String] = []
var _checks := 0


func _check(name: String, ok: bool) -> void:
	_checks += 1
	if not ok:
		_failures.append(name)
	print("MOBILE_HUD_TEST %s %s" % ["PASS" if ok else "FAIL", name])


func _ready() -> void:
	_test_layouts()
	await _test_scene_routing()
	await get_tree().process_frame
	print("MOBILE_HUD_TEST SUMMARY checks=%d failures=%d" % [
		_checks, _failures.size()])
	get_tree().quit(0 if _failures.is_empty() else 1)


func _test_layouts() -> void:
	for view: Vector2 in [Vector2(1280, 720), Vector2(1600, 720)]:
		var safe := Rect2(Vector2.ZERO, view)
		var geo := CompactHud.layout_for(safe)
		var plate: Rect2 = geo["plate"]
		var chip: Rect2 = geo["chip"]
		_check("plate_compact_%dx%d" % [view.x, view.y],
			plate.size.x <= 344.0 and plate.size.y <= 64.0
			and plate.size.x < view.x * 0.3)
		_check("chip_clear_of_plate_%dx%d" % [view.x, view.y],
			not chip.intersects(plate)
			and chip.size.x <= 420.0 and chip.size.y <= 38.0)
		_check("pause_target_%dx%d" % [view.x, view.y],
			(geo["pause"] as Rect2).size.x >= 48.0)
		for per_dp: float in [0.92, 1.52]: # design + POCO-class units
			var layout := MobileTouchCluster.layout_buttons(
				safe, per_dp)
			var inside := true
			var separated := true
			var actions: Array = layout.keys()
			for action: StringName in actions:
				var pos: Vector2 = layout[action]["pos"]
				var r := float(layout[action]["radius"])
				if pos.x - r < safe.position.x - 0.5 \
						or pos.y - r < safe.position.y - 0.5 \
						or pos.x + r > safe.end.x + 0.5 \
						or pos.y + r > safe.end.y + 0.5:
					inside = false
				for other: StringName in actions:
					if other == action:
						continue
					var need := r + float(layout[other]["radius"]) \
						+ MobileTouchCluster.GAP_DP * per_dp - 0.5
					if pos.distance_to(layout[other]["pos"]) < need:
						separated = false
			_check("buttons_inside_safe_%dx%d_%.2f" % [
				view.x, view.y, per_dp], inside)
			_check("buttons_separated_%dx%d_%.2f" % [
				view.x, view.y, per_dp], separated)
	# Differentiated dp sizes (PB29), form smallest, attack largest.
	var sizes := {}
	for action: StringName in MobileTouchCluster.BUTTONS:
		sizes[action] = float(MobileTouchCluster.BUTTONS[action][1])
	_check("six_combat_buttons",
		MobileTouchCluster.COMBAT_ACTIONS.size() == 6)
	_check("attack_largest_form_smallest",
		sizes[&"attack"] > sizes[&"dash"]
		and sizes[&"form_switch"] < sizes[&"skill_2"]
		and sizes[&"form_switch"] >= 48.0)


func _test_scene_routing() -> void:
	var mobile := MobileHud.new()
	add_child(mobile)
	await get_tree().process_frame
	await get_tree().process_frame
	var touch := mobile.touch
	touch.size = Vector2(1280, 720)
	_check("interact_hidden_by_default",
		&"interact" not in touch.visible_actions()
		and touch.visible_actions().size() == 7)

	var seen: Array[String] = []
	mobile.action_pressed.connect(
		func(action: StringName) -> void: seen.append(String(action)))
	mobile.form_swap_requested.connect(
		func() -> void: seen.append("FORM_SIGNAL"))
	mobile.interact_requested.connect(
		func() -> void: seen.append("INTERACT_SIGNAL"))
	mobile.objective_tapped.connect(
		func() -> void: seen.append("OBJECTIVE_SIGNAL"))

	var layout := touch.buttons()
	touch.simulate_press(1, layout[&"attack"]["pos"])
	touch.simulate_release(1)
	touch.simulate_press(2, layout[&"form_switch"]["pos"])
	touch.simulate_release(2)
	_check("attack_and_form_routed",
		seen == ["attack", "form_switch", "FORM_SIGNAL"])

	mobile.set_interact_available(true, "Talk")
	_check("interact_shown_contextually",
		&"interact" in touch.visible_actions())
	touch.simulate_press(3, layout[&"interact"]["pos"])
	touch.simulate_release(3)
	_check("interact_routed",
		seen.has("interact") and seen.has("INTERACT_SIGNAL"))

	# Locked action denies instead of firing.
	touch.set_action_state(&"ultimate", true)
	var denied_seen: Array[String] = []
	touch.denied.connect(
		func(action: StringName) -> void: denied_seen.append(String(action)))
	touch.simulate_press(4, layout[&"ultimate"]["pos"])
	_check("locked_ultimate_denied",
		denied_seen == ["ultimate"] and not seen.has("ultimate"))

	# Floating joystick: left-lower press + drag, deadzone, release.
	touch.simulate_press(5, Vector2(200, 560))
	touch.simulate_drag(5, Vector2(260, 560))
	_check("joystick_moves", touch.joystick_vector.x > 0.5)
	touch.simulate_release(5)
	_check("joystick_resets", touch.joystick_vector == Vector2.ZERO)
	# HUD-excluded rect never starts the stick.
	touch.excluded_rects = [Rect2(0, 400, 400, 320)]
	touch.simulate_press(6, Vector2(200, 560))
	touch.simulate_drag(6, Vector2(280, 560))
	_check("excluded_rect_blocks_stick",
		touch.joystick_vector == Vector2.ZERO)
	touch.simulate_release(6)
	touch.excluded_rects = []

	# Objective chip: set, tap signal, empty hides.
	mobile.set_objective("Find Maren Holt")
	await get_tree().process_frame
	_check("objective_chip_text",
		mobile.hud.objective_text().contains("Maren"))
	mobile.hud._chip.pressed.emit()
	_check("objective_tap_routed", seen.has("OBJECTIVE_SIGNAL"))
	mobile.set_objective("")
	_check("objective_chip_hides", not mobile.hud._chip.visible)

	# Town context dims but keeps positions; dialogue disables.
	var before: Vector2 = touch.buttons()[&"skill_2"]["pos"]
	mobile.set_context(&"town")
	_check("town_keeps_positions",
		touch.buttons()[&"skill_2"]["pos"] == before)
	mobile.set_context(&"dialogue")
	touch.simulate_press(7, layout[&"attack"]["pos"])
	_check("dialogue_disables_touch", seen.count("attack") == 1)
	mobile.set_context(&"combat")

	# Pause/settings skeleton: open pauses, back stack, persist.
	var panel := mobile.pause_panel
	panel.settings_path = "user://mobile_hud_test_settings.cfg"
	var changed: Array[String] = []
	panel.setting_changed.connect(
		func(key: StringName, _value: Variant) -> void:
			changed.append(String(key)))
	panel.open_pause()
	_check("pause_opens_and_pauses_tree",
		panel.is_open() and panel.screen() == &"pause"
		and get_tree().paused)
	panel._show(&"settings")
	panel.set_setting(&"volume_music", 0.42)
	panel.set_setting(&"joystick_scale", 0.85)
	_check("settings_immediate_and_scale_applies",
		changed.has("volume_music")
		and is_equal_approx(mobile.touch.hud_scale, 0.85)
		and FileAccess.file_exists(panel.settings_path))
	_check("back_settings_to_pause",
		panel.handle_back() and panel.screen() == &"pause")
	_check("back_pause_resumes",
		panel.handle_back() and not panel.is_open()
		and not get_tree().paused)
	panel.reset_defaults()
	_check("settings_reset",
		is_equal_approx(float(panel.get_setting(&"volume_music")), 0.8))
	DirAccess.remove_absolute(
		ProjectSettings.globalize_path(panel.settings_path))
	remove_child(mobile)
	mobile.free()
