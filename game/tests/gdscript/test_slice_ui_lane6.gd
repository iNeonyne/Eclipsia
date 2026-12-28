extends AutoworkTest
## Lane 6/6 slice UI: title gating, corrupt-slot honesty, HUD/touch
## 48dp floors at phone density, dialogue tap zone (PB16/29/55).
## Device touch-feel / visual verdict: NOT RUN.


func test_corrupt_slot_never_empty_or_continue() -> void:
	assert_eq(SaveGame.slot_status(false, "default", true, false),
		"corrupt")
	assert_eq(SaveGame.slot_status(false, "default", false, true),
		"corrupt")
	assert_eq(SaveGame.slot_status(false, "default", false, false),
		"empty")
	assert_eq(SaveGame.slot_status(true, "backup", true, true),
		"recovered")
	assert_eq(SaveGame.slot_status(true, "primary", true, false),
		"occupied")
	var corrupt := {"status": "corrupt", "saved_at_unix": 9999999999}
	assert_true(FrontEndFlow.is_corrupt(corrupt))
	assert_false(FrontEndFlow.is_occupied(corrupt))
	assert_true(FrontEndFlow.slot_summary_text(corrupt, 1)
		.contains("Damaged"))
	var good := {"status": "occupied", "saved_at_unix": 100}
	assert_eq(FrontEndFlow.most_recent_slot([corrupt, good]), 1)
	assert_eq(FrontEndFlow.most_recent_slot([corrupt, {}]), -1)


func test_hud_targets_48dp_at_poco_density() -> void:
	# POCO X6 Pro class: 2712x1220, 446dpi, expand view 1600x720.
	var per_dp := MobileTouchCluster.units_per_dp(
		446.0, Vector2(2712, 1220), Vector2(1600, 720))
	assert_true(per_dp > 1.6 and per_dp < 1.7, "per_dp %.3f" % per_dp)
	var geo := CompactHud.layout_for(
		Rect2(0, 0, 1600, 720), 0.75, per_dp) # smallest HUD scale
	for key: String in ["pause", "journal", "chip"]:
		var rect: Rect2 = geo[key]
		assert_true(rect.size.y / per_dp >= 47.9,
			"%s %.1fdp" % [key, rect.size.y / per_dp])
	assert_true((geo["pause"] as Rect2).size.x / per_dp >= 47.9)
	# Plate stays compact even though targets grow.
	assert_true((geo["plate"] as Rect2).size.x <= 344.0)


func test_cluster_scale_floor_keeps_form_48dp() -> void:
	var touch := MobileTouchCluster.new()
	add_child(touch)
	touch.hud_scale = 0.75 # below floor: effective scale must clamp
	var per_dp := touch._per_dp()
	var form_dp := float(MobileTouchCluster.BUTTONS[&"form_switch"][1])
	# _per_dp already includes effective scale; on headless dpi the
	# invariant is effective scale >= 48/56 of the unscaled value.
	var unscaled := MobileTouchCluster.units_per_dp(
		float(DisplayServer.screen_get_dpi()),
		Vector2(DisplayServer.window_get_size()),
		Vector2(1280, 720))
	assert_true(per_dp / maxf(unscaled, 0.001) >= 48.0 / 56.0 - 0.001)
	assert_true(form_dp * 48.0 / 56.0 >= 47.9)
	touch.queue_free()


func test_hidden_cluster_ignores_title_taps() -> void:
	var touch := MobileTouchCluster.new()
	add_child(touch)
	touch.size = Vector2(1280, 720)
	var seen: Array[String] = []
	touch.action_pressed.connect(
		func(a: StringName) -> void: seen.append(String(a)))
	touch.form_swap_requested.connect(
		func() -> void: seen.append("FORM"))
	var layout := touch.buttons()
	var ev := InputEventScreenTouch.new()
	ev.pressed = true
	ev.index = 0
	ev.position = layout[&"form_switch"]["pos"]
	touch.visible = false # hidden under title CanvasLayer
	touch._input(ev)
	assert_true(seen.is_empty(), "hidden cluster fired: %s" % str(seen))
	assert_eq(touch.joystick_vector, Vector2.ZERO)
	# Autowork nodes are off-tree, so is_visible_in_tree() stays
	# false here; routing itself is proven via simulate_press.
	touch.visible = true
	touch.simulate_press(1, layout[&"form_switch"]["pos"])
	assert_true(seen.has("form_switch"), "routing must still fire")
	touch.queue_free()


func test_dialogue_tap_zone_and_panel_height() -> void:
	var panel := Rect2(48, 460, 1184, 220)
	assert_true(DialogueBox.tap_advances(Vector2(640, 560), panel))
	assert_true(DialogueBox.tap_advances(Vector2(640, 445), panel))
	assert_false(DialogueBox.tap_advances(Vector2(640, 200), panel))
	assert_false(DialogueBox.tap_advances(Vector2(10, 100), panel))
	# Design units unchanged; POCO 64dp row (~105u) grows the panel.
	assert_eq(DialogueBox.panel_height(0, 64.0, 648.0), 220.0)
	assert_true(DialogueBox.panel_height(0, 105.0, 648.0) >= 255.0)
	assert_true(DialogueBox.panel_height(3, 105.0, 648.0) <= 648.0)
