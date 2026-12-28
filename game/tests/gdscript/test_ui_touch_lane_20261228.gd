extends AutoworkTest
## UI/TOUCH lane 2026-12-28 (Gate 1A G8): touch targets, safe
## areas, HUD readability metrics, dialogue wiring, quest-marker
## modes, input-buffer interface. Code metrics only — device
## touch verdict: NOT RUN (never claimed from headless tests).
## POCO-class profile: 2712x1220 @446dpi, expand view 1600x720,
## per_dp ~= 1.645 (56 design units = ~34dp, 16u font = ~9.7dp).


func _poco_per_dp() -> float:
	return MobileTouchCluster.units_per_dp(
		446.0, Vector2(2712, 1220), Vector2(1600, 720))


func test_safe_area_density_floors() -> void:
	var per_dp := _poco_per_dp()
	assert_true(per_dp > 1.6 and per_dp < 1.7)
	# 56 units passes design geometry but is ~34dp: must fail in dp.
	var safe := Rect2(0, 0, 1600, 720)
	assert_true(SafeAreaLayout.targets_ok(
		[Rect2(100, 10, 56, 56)], safe))
	assert_false(SafeAreaLayout.targets_ok(
		[Rect2(100, 10, 56, 56)], safe, 1.0, per_dp))
	assert_true(SafeAreaLayout.targets_ok(
		[Rect2(100, 10, 48.0 * per_dp, 48.0 * per_dp)],
		safe, 1.0, per_dp))
	assert_true(SafeAreaLayout.target_units(56.0, per_dp) / per_dp
		>= 47.9)
	assert_true(SafeAreaLayout.gap_units(per_dp) / per_dp >= 7.9)
	# Font floor: 11-16 design units floored to >=12dp on POCO.
	assert_true(float(SafeAreaLayout.font_size(11, 1.0, per_dp))
		/ per_dp >= 11.9)
	assert_true(float(SafeAreaLayout.font_size(16, 0.92, per_dp))
		/ per_dp >= 11.9)
	# Panel never escapes a tiny/asymmetric safe rect.
	for tiny: Rect2 in [Rect2(90, 0, 200, 160),
			Rect2(0, 40, 320, 200), Rect2(50, 50, 120, 120)]:
		assert_true(tiny.encloses(
			SafeAreaLayout.panel_rect(tiny, Vector2(980, 660))))
	# Notch inset converts to units and stays inside the view.
	var notched := SafeAreaLayout.safe_rect(Vector2(1600, 720),
		Vector2(2712, 1220), Rect2i(150, 0, 2562, 1220))
	assert_true(notched.position.x > 80.0)
	assert_true(Rect2(0, 0, 1600, 720).encloses(notched))


func test_compact_hud_readability_metrics_poco() -> void:
	var per_dp := _poco_per_dp()
	var safe := Rect2(88, 0, 1512, 720) # punch-hole inset, units
	var geo := CompactHud.layout_for(safe, 0.92, per_dp)
	for key: String in ["plate", "chip", "pause", "journal",
			"cooldown_strip"]:
		assert_true(safe.encloses(geo[key]),
			"%s escapes safe area" % key)
	# Margins >=12dp, pause/journal gap >=8dp.
	assert_true(float(geo["margin"]) / per_dp >= 11.9)
	var pause: Rect2 = geo["pause"]
	var journal: Rect2 = geo["journal"]
	assert_true((pause.position.x - journal.end.x) / per_dp >= 7.9)
	assert_true(pause.size.y / per_dp >= 47.9)
	assert_true((geo["chip"] as Rect2).size.y / per_dp >= 47.9)
	# Every HUD font meets its dp floor (was 6.7-9.7dp).
	var floors := {"hp": 13.0, "form": 12.0, "shard": 11.0,
		"cooldown": 12.0, "chip": 14.0, "top": 14.0,
		"message": 14.0}
	for key: String in floors:
		assert_true(float(geo["fonts"][key]) / per_dp
			>= float(floors[key]) - 0.1,
			"%s font %.1fdp" % [key,
				float(geo["fonts"][key]) / per_dp])
	# Plate grew to fit floored fonts but stays compact.
	assert_true((geo["plate"] as Rect2).size.x <= 360.0)
	assert_true((geo["plate"] as Rect2).size.y > 64.0 * 0.92)
	# Smallest HUD scale: targets/fonts still floored.
	var small := CompactHud.layout_for(safe, 0.75, per_dp)
	assert_true((small["pause"] as Rect2).size.y / per_dp >= 47.9)
	assert_true(float(small["fonts"]["hp"]) / per_dp >= 12.9)


func test_cluster_gaps_margins_and_mirror_poco() -> void:
	var per_dp := _poco_per_dp()
	for mirror: bool in [false, true]:
		# Effective scale at hud_scale 0.92 (positions+diameters).
		var layout := MobileTouchCluster.layout_buttons(
			Rect2(0, 0, 1600, 720), per_dp * 0.92, mirror)
		var actions: Array = layout.keys()
		for i in actions.size():
			var a: Dictionary = layout[actions[i]]
			var radius := float(a["radius"])
			# Diameter in real dp (undo hud_scale in per_dp arg).
			assert_true(radius * 2.0 / per_dp >= 47.9,
				"%s under 48dp" % actions[i])
			# Gesture-safe edge margins >=12dp on the cluster side
			# and bottom (attack/dash were 12/10dp before scaling).
			var pos: Vector2 = a["pos"]
			var edge := pos.x - radius if mirror \
				else 1600.0 - pos.x - radius
			if actions[i] in [&"attack", &"ultimate",
					&"interact"]:
				assert_true(edge / per_dp >= 11.9,
					"%s edge %.1fdp" % [actions[i],
						edge / per_dp])
			assert_true((720.0 - pos.y - radius) / per_dp >= 7.9,
				"%s bottom margin" % actions[i])
			for j in range(i + 1, actions.size()):
				var b: Dictionary = layout[actions[j]]
				var gap := (a["pos"] as Vector2).distance_to(
					b["pos"]) - radius - float(b["radius"])
				assert_true(gap / per_dp >= 7.9,
					"%s/%s gap %.1fdp" % [actions[i],
						actions[j], gap / per_dp])
	# Mirror is exact: attack x flips around the safe centre.
	var right := MobileTouchCluster.layout_buttons(
		Rect2(0, 0, 1600, 720), per_dp, false)
	var left := MobileTouchCluster.layout_buttons(
		Rect2(0, 0, 1600, 720), per_dp, true)
	assert_almost_eq(
		float(right[&"attack"]["pos"].x)
			+ float(left[&"attack"]["pos"].x), 1600.0, 0.5)
	# Label floor is a true >=12dp even at minimum hud_scale
	# (effective scale 48/56; was ~10.3dp), and the 30-unit cap
	# does not invert the clamp above per_dp 2.5.
	var form_art_radius := 56.0 * 0.5 * per_dp * (48.0 / 56.0) * 0.85
	assert_true(float(MobileTouchCluster.label_font_size(
		form_art_radius, per_dp)) / per_dp >= 11.99,
		"FORM label under 12dp at min hud_scale")
	assert_eq(MobileTouchCluster.label_font_size(10.0, 3.0), 36)


func test_cluster_multitouch_same_button_and_buffer() -> void:
	var touch := MobileTouchCluster.new()
	add_child(touch)
	touch.size = Vector2(1600, 720)
	var pressed: Array[String] = []
	var released: Array[String] = []
	touch.action_pressed.connect(
		func(a: StringName) -> void: pressed.append(String(a)))
	touch.action_released.connect(
		func(a: StringName) -> void: released.append(String(a)))
	var layout := touch.buttons()
	var atk: Vector2 = layout[&"attack"]["pos"]
	# Two fingers on ATK: one press, release only on last finger.
	touch.simulate_press(0, atk)
	touch.simulate_press(1, atk)
	assert_eq(pressed, ["attack"])
	touch.simulate_release(0)
	assert_true(released.is_empty(),
		"released while second finger still holds")
	touch.simulate_release(1)
	assert_eq(released, ["attack"])
	# M1: two fingers (distinct indices) on FORM / USE must fire
	# form_swap_requested / interact_requested exactly once, and
	# route_to_input must stay pressed until the last finger lifts
	# (unguarded emits swapped form twice / re-triggered interact).
	var form_swaps: Array[int] = []
	var interacts: Array[int] = []
	touch.form_swap_requested.connect(
		func() -> void: form_swaps.append(1))
	touch.interact_requested.connect(
		func() -> void: interacts.append(1))
	touch.set_interact_available(true)
	touch.route_to_input = true
	var form_pos: Vector2 = layout[&"form_switch"]["pos"]
	touch.simulate_press(10, form_pos)
	touch.simulate_press(11, form_pos)
	assert_eq(form_swaps.size(), 1,
		"form_swap_requested double-fired on same-button multi-touch")
	assert_true(Input.is_action_pressed("form_switch"))
	touch.simulate_release(10)
	assert_true(Input.is_action_pressed("form_switch"),
		"form_switch released while second finger still holds")
	touch.simulate_release(11)
	assert_false(Input.is_action_pressed("form_switch"))
	var use_pos: Vector2 = layout[&"interact"]["pos"]
	touch.simulate_press(12, use_pos)
	touch.simulate_press(13, use_pos)
	assert_eq(interacts.size(), 1,
		"interact_requested double-fired on same-button multi-touch")
	assert_true(Input.is_action_pressed("interact"))
	touch.simulate_release(12)
	assert_true(Input.is_action_pressed("interact"),
		"interact released while second finger still holds")
	touch.simulate_release(13)
	assert_false(Input.is_action_pressed("interact"))
	touch.route_to_input = false
	touch.set_interact_available(false)
	assert_eq(pressed, ["attack", "form_switch", "interact"])
	assert_eq(released, ["attack", "form_switch", "interact"])
	# Locked press is denied, never emitted as a press.
	var denied: Array[String] = []
	touch.denied.connect(
		func(a: StringName) -> void: denied.append(String(a)))
	touch.set_action_state(&"ultimate", true)
	touch.simulate_press(2, layout[&"ultimate"]["pos"])
	assert_eq(denied, ["ultimate"])
	assert_eq(pressed, ["attack", "form_switch", "interact"])
	# Input-buffer interface (read-only): cluster press feeds the
	# 200ms buffer; consume once inside, expired outside.
	var buffer := Combat3DInputBuffer.new()
	buffer.push(&"attack", 1000)
	assert_true(buffer.consume(&"attack", 1150))
	assert_false(buffer.consume(&"attack", 1160))
	buffer.push(&"dash", 1000)
	assert_false(buffer.consume(&"dash", 1201))
	# release_all dedupes same-action fingers.
	touch.simulate_press(3, atk)
	touch.simulate_press(4, atk)
	touch.release_all()
	assert_eq(released,
		["attack", "form_switch", "interact", "attack"])
	assert_eq(touch.joystick_vector, Vector2.ZERO)
	touch.queue_free()


func test_legacy_touch_controls_same_button_refcount() -> void:
	var touch := TouchControls.new()
	add_child(touch)
	touch.size = Vector2(1280, 720)
	var pressed: Array[String] = []
	var released: Array[String] = []
	touch.action_pressed.connect(
		func(a: StringName) -> void: pressed.append(String(a)))
	touch.action_released.connect(
		func(a: StringName) -> void: released.append(String(a)))
	var atk: Vector2 = touch._buttons()[0]["pos"]
	touch._on_press(0, atk)
	touch._on_press(1, atk)
	assert_eq(pressed.size(), 1)
	touch._on_release(0)
	assert_true(released.is_empty())
	touch._on_release(1)
	assert_eq(released.size(), 1)
	assert_true(touch.smallest_target_dp() >= 63.9)
	touch.queue_free()


func test_dialogue_choice_polish_wiring() -> void:
	# 64 design units is ~39dp on POCO: fails the 56dp floor.
	var per_dp := _poco_per_dp()
	assert_true(DialogueChoicePolish.targets_ok([64.0]))
	assert_false(DialogueChoicePolish.targets_ok([64.0], per_dp))
	assert_true(DialogueChoicePolish.targets_ok(
		[56.0 * per_dp], per_dp))
	# Wiring: duck-typed DialogueBox stand-in with a choice box.
	var tree := Engine.get_main_loop() as SceneTree
	var polish := DialogueChoicePolish.new()
	tree.root.add_child(polish)
	var fake := _FakeDialogue.new()
	tree.root.add_child(fake)
	polish.bind(fake)
	fake.show_choices(["Stay.", "Leave."])
	await tree.process_frame
	await tree.process_frame
	assert_eq(polish.choice_count(), 2)
	assert_true(polish.is_showing_choices())
	var buttons := fake.choice_buttons()
	assert_true(buttons[0].text.contains("1. Stay."))
	assert_true(buttons[0].custom_minimum_size.y
		>= polish.min_choice_height() - 0.5)
	assert_true(polish.pick(1))
	assert_false(polish.pick(0), "double-tap must not double-fire")
	assert_true(buttons[0].disabled and buttons[1].disabled)
	fake.finish()
	assert_eq(polish.choice_count(), 0)
	tree.root.remove_child(polish)
	polish.free()
	tree.root.remove_child(fake)
	fake.free()


class _FakeDialogue:
	extends Control
	signal line_shown(line_id: String, speaker: String)
	signal dialogue_finished(sequence_id: String, skipped: bool)
	var _choice_box: VBoxContainer

	func _init() -> void:
		_choice_box = VBoxContainer.new()
		add_child(_choice_box)

	func show_choices(texts: Array) -> void:
		for text: String in texts:
			var button := Button.new()
			button.text = text
			_choice_box.add_child(button)
		line_shown.emit("c1", "choice")

	func choice_buttons() -> Array:
		return _choice_box.get_children()

	func finish() -> void:
		dialogue_finished.emit("seq", false)


func test_quest_marker_modes_and_screen_button_floors() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var screen := MapObjectiveJournalScreen.new()
	tree.root.add_child(screen)
	await tree.process_frame
	# Headless per_dp >= 1: rows never under 48 units; the POCO
	# floor itself is proven via SafeAreaLayout.target_units.
	assert_true(screen.button_height() >= 47.9)
	var base := {"places": [], "player_pos": Vector2(0.5, 0.5),
		"objective_pos": Vector2(0.5, 0.1)}
	for mode: String in ["Full", "Direction", "Off"]:
		var data := base.duplicate()
		data["marker_mode"] = mode
		screen.set_data(data)
		screen.open(&"map")
		var map_pos: Vector2 = screen._map.objective_pos
		if mode == "Full":
			assert_eq(map_pos, Vector2(0.5, 0.1))
		else:
			assert_true(map_pos.x < 0.0,
				"%s must hide the pin" % mode)
		screen.close()
	assert_eq(MapObjectiveJournalScreen.objective_direction_text(
		Vector2(0.5, 0.5), Vector2(0.5, 0.1), "Direction"),
		"Objective: north.")
	tree.root.remove_child(screen)
	screen.free()
	var service := ServiceScreen.new()
	tree.root.add_child(service)
	await tree.process_frame
	assert_true(service.button_height() >= 47.9)
	tree.root.remove_child(service)
	service.free()


func test_pause_settings_left_handed_and_marker_toggle() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var panel := PauseSettingsPanel.new()
	var cfg_path := "user://ui_touch_lane_test_%d.cfg" \
			% OS.get_process_id() # parallel-suite isolation
	panel.settings_path = cfg_path
	tree.root.add_child(panel)
	await tree.process_frame
	assert_eq(panel.get_setting(&"left_handed"), false)
	assert_eq(panel.get_setting(&"marker_mode"), "Full")
	var seen: Array = []
	panel.setting_changed.connect(
		func(k: StringName, v: Variant) -> void:
			seen.append([String(k), v]))
	panel.set_setting(&"left_handed", true)
	panel.set_setting(&"marker_mode", "Off")
	assert_eq(panel.get_setting(&"left_handed"), true)
	assert_eq(panel.get_setting(&"marker_mode"), "Off")
	assert_eq(seen.size(), 2)
	# Force the 720-high design view: headless expand aspect on a
	# square window otherwise gives a 1280-high view where the
	# settings panel fits without re-centring (vacuous assert).
	var prev_aspect := tree.root.content_scale_aspect
	tree.root.content_scale_aspect = \
		Window.CONTENT_SCALE_ASPECT_KEEP
	await tree.process_frame
	panel.open_pause()
	assert_true(panel.is_open())
	# M2: pause -> settings transition must re-centre/cap the
	# taller settings panel inside the safe rect of the 720-high
	# design view (was: grew downward from the pause-centred
	# position, clipping Back below the safe bottom).
	panel._show(&"settings")
	var safe := SafeAreaLayout.current_safe_rect(panel)
	assert_almost_eq(safe.size.y, 720.0, 1.0)
	var panel_rect := Rect2(panel._panel.position, panel._panel.size)
	assert_true(panel_rect.position.y >= safe.position.y - 0.5,
		"settings top %.1f above safe top %.1f"
			% [panel_rect.position.y, safe.position.y])
	assert_true(panel_rect.end.y <= safe.end.y + 0.5,
		"settings bottom %.1f escapes safe bottom %.1f"
			% [panel_rect.end.y, safe.end.y])
	await tree.process_frame # container settle must not re-clip
	panel_rect = Rect2(panel._panel.position, panel._panel.size)
	assert_true(panel_rect.end.y <= safe.end.y + 0.5,
		"settings bottom %.1f escapes safe bottom %.1f after settle"
			% [panel_rect.end.y, safe.end.y])
	assert_true(panel.handle_back()) # settings -> pause
	assert_eq(panel.screen(), &"pause")
	assert_true(panel.handle_back())
	assert_false(panel.is_open())
	tree.root.content_scale_aspect = prev_aspect
	await tree.process_frame
	tree.root.remove_child(panel)
	panel.free()
	DirAccess.remove_absolute(
		ProjectSettings.globalize_path(
			cfg_path))
