extends AutoworkTest
## Systems/audio/UI cycle20 (2026-12-28): registered-but-silent
## sanctuary menu cues wired, town repair plays repair_complete
## (not the sanctuary-specific confirm), UiKit cues route through
## main's registry cooldown domain, map/journal + dialogue dp
## floors at POCO density. Headless only — listening/device NOT RUN.

var _main: Main3D


class FakeWiring:
	extends AudioWiring
	var played: Array[String] = []
	func play_cue(cue: String) -> bool:
		played.append(cue)
		return true


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false # never touch real slots
	main.boot_front_end = false
	add_child(main)
	main._ready()
	main._bind_hud()
	main.front_end.emit_signal("new_game_requested", 0)
	_main = main
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		if _main.service_screen != null:
			_main.service_screen.close()
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func _poco_per_dp() -> float:
	return MobileTouchCluster.units_per_dp(
		446.0, Vector2(2712, 1220), Vector2(1600, 720))


func _buttons(root: Node) -> Array:
	var out: Array = []
	for child: Node in root.get_children():
		if child is Button:
			out.append(child)
		out.append_array(_buttons(child))
	return out


# --- audio registry dispatch --------------------------------------

func test_ui_cue_routes_through_registry_cooldown() -> void:
	var wiring := FakeWiring.new()
	wiring.event_registry = AudioEventRegistry.new()
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(wiring) # joins audio_manager group
	var host := Node.new()
	tree.root.add_child(host)
	await tree.process_frame # in-tree + group membership land
	assert_true(UiKit.play_ui_cue(host, "ui_tap"))
	assert_eq(wiring.played, ["ui_tap"] as Array[String])
	# Immediate retrigger: registry cooldown (30 ms) suppresses,
	# and UiKit must NOT fall back to a direct play.
	assert_false(UiKit.play_ui_cue(host, "ui_tap"))
	assert_eq(wiring.played.size(), 1)
	assert_eq(String(wiring.last_ui_event_result.get(
		"reason", "")), "cooldown")
	# Unknown UI event fails loud, never plays a guessed cue.
	assert_false(UiKit.play_ui_cue(host, "ui_nope"))
	assert_eq(wiring.played.size(), 1)
	tree.root.remove_child(host)
	host.free()
	tree.root.remove_child(wiring)
	wiring.free()


func test_sanctuary_menu_open_close_cues() -> void:
	_main = _make_main()
	_main.dialogue.emit_signal("dialogue_finished", "ch1_wake", false)
	_main.dialogue.call("skip")
	_main.player.global_position = Vector3(-12.2, 1.2, -10.6)
	_main._tick_world(0.3)
	_main.audio_event_history.clear()
	assert_eq(_main.try_world_interact(), "rest:briarford")
	assert_true(_main.service_screen.is_open())
	assert_true(_main.audio_event_history.has(
		&"sanctuary_menu_open"), str(_main.audio_event_history))
	# Sanctuary repair keeps its distinct confirm cue.
	_main.audio_event_history.clear()
	_main.service_screen.perform_service("repair")
	assert_true(_main.audio_event_history.has(
		&"sanctuary_repair_confirm"), str(_main.audio_event_history))
	# Leave closes with the sanctuary close cue, not ui_cancel.
	_main.audio_event_history.clear()
	_main.service_screen.close()
	assert_true(_main.audio_event_history.has(
		&"sanctuary_menu_close"), str(_main.audio_event_history))
	assert_false(_main.audio_event_history.has(&"ui_cancel"))
	_free_main()


func test_town_repair_plays_repair_complete() -> void:
	_main = _make_main()
	var inv: RefCounted = _main.systems["inventory"]
	inv.set("coin", 100)
	_main.audio_event_history.clear()
	_main._on_service_requested("vendor_briarford_repairer",
		"repair_town_object")
	assert_true(_main.audio_event_history.has(&"repair_complete"),
		str(_main.audio_event_history))
	assert_false(_main.audio_event_history.has(
		&"sanctuary_repair_confirm"))
	_free_main()


# --- UI touch: map/journal + dialogue dp floors --------------------

func test_map_journal_dp_audit_poco() -> void:
	var per_dp := _poco_per_dp()
	var screen := MapObjectiveJournalScreen.new()
	screen.per_dp_override = per_dp
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(screen)
	await tree.process_frame # _ready builds the panel
	screen.set_data({
		"places": [{"id": "briarford", "name": "Briarford",
			"pos": Vector2(0.5, 0.5), "discovered": true,
			"sanctuary": true, "current": false}],
		"player_pos": Vector2(0.4, 0.4),
		"objective_pos": Vector2(0.6, 0.6),
		"marker_mode": "Full",
		"objectives": [], "journal": {}})
	screen.open(&"map")
	assert_true(screen.is_open())
	assert_true(screen.button_height() / per_dp >= 47.9,
		"row %.1fdp" % (screen.button_height() / per_dp))
	for b: Button in _buttons(screen):
		assert_true(b.custom_minimum_size.y / per_dp >= 47.9,
			"%s height %.1fdp" % [b.text,
				b.custom_minimum_size.y / per_dp])
		var font := b.get_theme_font_size("font_size")
		assert_true(float(font) / per_dp >= 11.9,
			"%s font %.1fdp" % [b.text, float(font) / per_dp])
	# Map canvas catchment + label font in real dp.
	var canvas: MapObjectiveJournalScreen.MapCanvas = screen.get("_map")
	assert_not_null(canvas)
	assert_true(canvas.tap_catchment_units() / per_dp >= 47.9,
		"catchment %.1fdp" % (canvas.tap_catchment_units() / per_dp))
	assert_true(float(canvas.label_font_size()) / per_dp >= 11.9,
		"label %.1fdp" % (float(canvas.label_font_size()) / per_dp))
	# Objectives/journal tabs build at the same density.
	screen.show_tab(&"objectives")
	screen.show_tab(&"journal")
	for b: Button in _buttons(screen):
		assert_true(b.custom_minimum_size.y / per_dp >= 47.9,
			"tab %s height" % b.text)
	screen.close()
	assert_false(screen.is_open())
	tree.root.remove_child(screen)
	screen.free()


func test_dialogue_font_floors_poco() -> void:
	var per_dp := _poco_per_dp()
	var dlg := DialogueBox.new()
	dlg.per_dp_override = per_dp
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(dlg)
	await tree.process_frame # _ready builds UI
	dlg.call("_layout_panel")
	# Hint was 18 design units = ~10.9dp at POCO (under 12dp floor).
	var hint: Label = dlg.get("_hint_label")
	assert_true(float(hint.get_theme_font_size("font_size"))
		/ per_dp >= 11.9, "hint font")
	var text: Label = dlg.get("_text_label")
	assert_true(float(text.get_theme_font_size("font_size"))
		/ per_dp >= 13.9, "text font")
	var skip: Button = dlg.get("_skip_button")
	assert_true(skip.custom_minimum_size.y / per_dp >= 63.9,
		"skip height %.1fdp" % (skip.custom_minimum_size.y / per_dp))
	assert_true(float(skip.get_theme_font_size("font_size"))
		/ per_dp >= 11.9, "skip font")
	# Choice buttons: 64dp rows, 14dp font floor.
	assert_true(dlg.start_sequence("sq_second_bowl_offer"))
	var guard := 0
	while String(dlg.get("_current").get("type", "")) != "choice" \
			and guard < 40:
		dlg.call("advance")
		guard += 1
	assert_eq(String(dlg.get("_current").get("type", "")), "choice")
	var choice_box: VBoxContainer = dlg.get("_choice_box")
	assert_true(choice_box.get_child_count() > 0)
	for child: Node in choice_box.get_children():
		var b := child as Button
		assert_true(b.custom_minimum_size.y / per_dp >= 63.9,
			"choice height")
		assert_true(float(b.get_theme_font_size("font_size"))
			/ per_dp >= 13.9, "choice font")
	tree.root.remove_child(dlg)
	dlg.free()
