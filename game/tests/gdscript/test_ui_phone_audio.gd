extends AutoworkTest
## Audio/UI lane 2026-12-28: Elyra v3 dialogue portrait wiring, UI
## cue helper (guarded, silent without a manager), touch-cluster
## geometry at POCO 20:9 density. Listening/device: NOT RUN.


func test_elyra_dialogue_portrait_is_v3_and_exists() -> void:
	var dlg := DialogueBox.new()
	dlg.load_data()
	assert_eq(dlg.portrait_path_for("elyra"),
		"res://assets/ui/portraits/portrait_elyra_dialogue_v3.png")
	assert_true(ResourceLoader.exists(dlg.portrait_path_for("elyra")))
	# Other speakers unchanged; stage never gets a portrait.
	assert_eq(dlg.portrait_path_for("nia"),
		"res://assets/ui/portraits/portrait_nia.png")
	assert_eq(dlg.portrait_path_for("stage"), "")
	dlg.free()


func test_expression_hooks_fall_back_never_legacy() -> void:
	# Cycle2: only neutral candidate art exists, so every known
	# expression hook resolves to that speaker's neutral portrait;
	# nameplate-only speakers stay empty; quarantined legacy
	# elyra_portrait_*/ui_portrait_elyra_hurt files never resolve.
	var dlg := DialogueBox.new()
	dlg.load_data()
	for speaker: String in ["elyra", "nia", "maren", "alba"]:
		var neutral := dlg.portrait_path_for(speaker, "neutral")
		assert_true(neutral != "" and ResourceLoader.exists(neutral),
			speaker)
		for expr: String in ["warm", "hurt", "determined", "angry",
				"afraid", "sad", "unique", "", "not_a_hook"]:
			assert_eq(dlg.portrait_path_for(speaker, expr), neutral,
				"%s/%s" % [speaker, expr])
	for speaker: String in ["repairer", "trader", "stage", ""]:
		assert_eq(dlg.portrait_path_for(speaker, "hurt"), "", speaker)
	assert_false(dlg.portrait_path_for("elyra", "hurt")
		.contains("elyra_portrait"))
	dlg.free()


func test_title_panel_height_fits_content() -> void:
	# Cycle2 empty-area fix: title panel hugs its 5 buttons
	# instead of the old fixed 640 units.
	# Timing: AutoworkTest is not in-tree and neither is the
	# SceneTree root yet while Autowork runs, so _ready() does not
	# fire on add_child() and show_title() defers — measuring
	# immediately sees 0 buttons (~166, the old failure). Attach
	# to the root and step one frame so _ready() builds the panel
	# and the deferred show_title() lands before measuring.
	var fe := FrontEndFlow.new()
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(fe)
	fe.show_title()
	await tree.process_frame
	assert_eq(fe.screen(), &"title")
	var height := fe.desired_panel_height()
	assert_true(height < 560.0, "title height %.0f" % height)
	assert_true(height > 300.0, "buttons fit %.0f" % height)
	tree.root.remove_child(fe)
	fe.free()


func test_ui_cue_silent_without_manager() -> void:
	var host := Node.new()
	add_child(host)
	# No node in the audio_manager group in the test tree.
	assert_false(UiKit.play_ui_cue(host, "ui_tap"))
	host.queue_free()


func test_touch_arc_gaps_and_bounds_poco() -> void:
	# POCO X6 Pro class: 2712x1220 @446dpi, expand view 1600x720.
	var per_dp := MobileTouchCluster.units_per_dp(
		446.0, Vector2(2712, 1220), Vector2(1600, 720))
	var safe := Rect2(0, 0, 1600, 720)
	var layout := MobileTouchCluster.layout_buttons(safe, per_dp)
	var actions: Array = layout.keys()
	for i in actions.size():
		var a: Dictionary = layout[actions[i]]
		var rect := Rect2(a["pos"] - Vector2.ONE * a["radius"],
			Vector2.ONE * a["radius"] * 2.0)
		assert_true(safe.encloses(rect),
			"%s escapes safe rect" % actions[i])
		# Every hit diameter >= 48dp floor (PB29).
		assert_true(float(a["radius"]) * 2.0 / per_dp >= 47.9,
			"%s under 48dp" % actions[i])
		for j in range(i + 1, actions.size()):
			var b: Dictionary = layout[actions[j]]
			var gap := (a["pos"] as Vector2).distance_to(b["pos"]) \
				- float(a["radius"]) - float(b["radius"])
			assert_true(gap / per_dp >= 8.0,
				"%s/%s gap %.1fdp" % [actions[i], actions[j],
					gap / per_dp])


func test_per_dp_floor_and_dialogue_width_cap() -> void:
	assert_eq(MobileTouchCluster.units_per_dp(
		96.0, Vector2(1600, 720), Vector2(1600, 720)), 1.0)
	assert_eq(DialogueBox.panel_width(1600.0, 48.0), 1152.0)
	assert_eq(DialogueBox.panel_width(1000.0, 40.0), 920.0)
