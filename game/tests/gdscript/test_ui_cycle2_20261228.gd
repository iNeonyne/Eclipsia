extends AutoworkTest
## UI/UX cycle2 2026-12-28: cycle1 majors -- dialogue text_speed
## setter, stick-only joystick_opacity, Second Bowl abandon
## initiation UI, HUD volume persistence to settings.cfg.
## Headless code metrics only; device touch verdict NOT RUN.

var TEST_CFG := "user://ui_cycle2_test_settings_%d.cfg" \
		% OS.get_process_id() # parallel-suite isolation


func _clean_cfg() -> void:
	if FileAccess.file_exists(TEST_CFG):
		DirAccess.remove_absolute(
			ProjectSettings.globalize_path(TEST_CFG))


func test_dialogue_text_speed_setter_and_reveal() -> void:
	var dlg := DialogueBox.new()
	assert_eq(dlg.text_speed, 1.0)
	assert_eq(dlg.chars_per_second, DialogueBox.BASE_CHARS_PER_SECOND)
	dlg.set_text_speed(2.0) # main_3d probes this method first
	assert_eq(dlg.text_speed, 2.0)
	assert_eq(dlg.chars_per_second,
		DialogueBox.BASE_CHARS_PER_SECOND * 2.0)
	dlg.text_speed = 0.5 # property path (pause panel range)
	assert_eq(dlg.chars_per_second,
		DialogueBox.BASE_CHARS_PER_SECOND * 0.5)
	dlg.set_text_speed(99.0) # clamped, never runaway
	assert_eq(dlg.text_speed, DialogueBox.TEXT_SPEED_MAX)
	dlg.set_text_speed(0.0)
	assert_eq(dlg.text_speed, DialogueBox.TEXT_SPEED_MIN)
	# Reveal actually moves at the set rate (0.1s at 2x = 11 chars).
	dlg.set_text_speed(2.0)
	dlg._text_label = Label.new()
	dlg._active = true
	dlg._current = {"text": "x".repeat(200)}
	dlg._revealed = 0.0
	dlg._process(0.1)
	assert_almost_eq(dlg._revealed, 11.0, 0.001)
	dlg._text_label.free()
	dlg.free()


func test_mobile_hud_text_speed_and_stick_only_opacity() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var mobile := MobileHud.new()
	tree.root.add_child(mobile)
	await tree.process_frame
	var dlg := DialogueBox.new()
	mobile._on_setting_changed(&"text_speed", 1.5)
	mobile.bind_dialogue(dlg) # bind applies the live/persisted speed
	assert_eq(dlg.text_speed, 1.5)
	mobile._on_setting_changed(&"text_speed", 0.5) # live change
	assert_eq(dlg.text_speed, 0.5)
	# Joystick opacity: stick property only, no whole-cluster dim.
	mobile._on_setting_changed(&"joystick_opacity", 0.3)
	assert_eq(mobile.touch.joystick_opacity, 0.3)
	assert_eq(mobile.touch.self_modulate, Color.WHITE)
	mobile._on_setting_changed(&"joystick_opacity", 5.0)
	assert_eq(mobile.touch.joystick_opacity, 1.0) # clamped
	dlg.free()
	tree.root.remove_child(mobile)
	mobile.free()


func test_cluster_opacity_scales_stick_not_buttons() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var touch := MobileTouchCluster.new()
	tree.root.add_child(touch)
	await tree.process_frame
	touch.size = Vector2(1600, 720)
	touch.joystick_opacity = 1.0
	touch._joystick_batch()
	var full := 0.0
	for c: Color in touch._w_cols:
		full = maxf(full, c.a)
	assert_almost_eq(full, 0.28, 0.001) # idle knob alpha at 1.0
	touch.joystick_opacity = 0.3
	touch._joystick_batch()
	var faint := 0.0
	for c: Color in touch._w_cols:
		faint = maxf(faint, c.a)
	assert_almost_eq(faint, 0.084, 0.001) # 0.28 * 0.3, stick only
	# Button alphas are context/press driven, opacity-independent.
	assert_almost_eq(touch._alpha_for(&"attack"), 0.68, 0.001)
	tree.root.remove_child(touch)
	touch.free()


func test_abandonable_quest_id_rules() -> void:
	var q := MapObjectiveJournalScreen.SECOND_BOWL_QUEST_ID
	# Main's current screen data: objective ids only.
	assert_eq(MapObjectiveJournalScreen.abandonable_quest_id(
		{"id": "obj_sq_west_second_bowl_01_millow"}), q)
	assert_eq(MapObjectiveJournalScreen.abandonable_quest_id(
		{"id": "x", "quest_id": q}), q)
	assert_eq(MapObjectiveJournalScreen.abandonable_quest_id(
		{"id": "main", "quest_id": "ch1_main"}), "")
	assert_eq(MapObjectiveJournalScreen.abandonable_quest_id(
		{"id": "obj_sq_west_second_bowl_04_sit", "done": true}), "")
	assert_eq(MapObjectiveJournalScreen.abandonable_quest_id(
		{"id": "obj_sq_west_second_bowl_00_pot",
		"abandonable": false}), "")


func test_abandon_two_tap_initiation() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var screen := MapObjectiveJournalScreen.new()
	tree.root.add_child(screen)
	await tree.process_frame
	var asked: Array[String] = []
	screen.quest_abandon_requested.connect(
		func(id: String) -> void: asked.append(id))
	screen.set_data({"objectives": [
		{"id": "obj_sq_west_second_bowl_01_millow",
			"title": "Carry the pot to Millow.", "tracked": true},
		{"id": "obj_sq_west_second_bowl_02_ford",
			"title": "Then the ford.", "tracked": false},
		{"id": "main", "title": "Main quest", "tracked": false},
	]})
	screen.open(&"objectives")
	var abandon_buttons: Array[Button] = []
	for node: Node in screen._body.get_children():
		if node is Button and (node as Button).text.begins_with(
				"Abandon quest"):
			abandon_buttons.append(node)
	assert_eq(abandon_buttons.size(), 1,
		"one abandon button however many Second Bowl objectives")
	assert_true(abandon_buttons[0].custom_minimum_size.y >= 47.9,
		"abandon target under 48dp floor")
	abandon_buttons[0].pressed.emit() # first tap arms only
	assert_true(asked.is_empty(), "single tap must not abandon")
	var confirm: Button = null
	for node: Node in screen._body.get_children():
		if node is Button and (node as Button).text.begins_with(
				"Tap again"):
			confirm = node
	assert_true(confirm != null, "confirm step missing after arm")
	confirm.pressed.emit()
	assert_eq(asked, [MapObjectiveJournalScreen.SECOND_BOWL_QUEST_ID])
	screen.close()
	await tree.process_frame # flush queue_free'd rows
	tree.root.remove_child(screen)
	screen.free()


func test_hud_volume_persists_and_pause_panel_preserves() -> void:
	_clean_cfg()
	# Pre-existing pause-panel keys must survive a HUD write.
	var seed := ConfigFile.new()
	seed.set_value("settings", "text_speed", 1.5)
	seed.set_value("settings", "volume_music", 0.8)
	seed.save(TEST_CFG)
	var hud := Hud.new()
	hud.settings_path = TEST_CFG
	assert_almost_eq(hud._persisted_volume(&"Music"), 0.8, 0.001)
	assert_eq(hud._persisted_volume(&"SFX"), -1.0)
	hud.set_volume(&"Music", 0.3) # slider path writes through
	hud.set_volume(&"SFX", 1.7) # clamped before persisting
	var cfg := ConfigFile.new()
	assert_eq(cfg.load(TEST_CFG), OK)
	assert_almost_eq(float(cfg.get_value(
		"settings", "volume_music")), 0.3, 0.001)
	assert_almost_eq(float(cfg.get_value(
		"settings", "volume_sfx")), 1.0, 0.001)
	assert_almost_eq(float(cfg.get_value(
		"settings", "text_speed")), 1.5, 0.001,
		"HUD write clobbered pause-panel keys")
	# A fresh HUD reads the persisted value back at build/initial.
	var hud2 := Hud.new()
	hud2.settings_path = TEST_CFG
	assert_almost_eq(hud2._initial_volume(&"Music"), 0.3, 0.001)
	hud.free()
	hud2.free()
	# Pause panel saving another key must not stomp the HUD's newer
	# volume with its stale in-memory copy.
	var panel := PauseSettingsPanel.new()
	panel.settings_path = TEST_CFG
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(panel)
	await tree.process_frame
	panel.set_setting(&"text_speed", 2.0)
	cfg = ConfigFile.new()
	assert_eq(cfg.load(TEST_CFG), OK)
	assert_almost_eq(float(cfg.get_value(
		"settings", "volume_music")), 0.3, 0.001,
		"pause save stomped HUD volume")
	assert_almost_eq(float(cfg.get_value(
		"settings", "text_speed")), 2.0, 0.001)
	tree.root.remove_child(panel)
	panel.free()
	_clean_cfg()
