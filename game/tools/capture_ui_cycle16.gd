extends SceneTree
## UI cycle16 internal QC captures: sanctuary service menu,
## save-slot autosave/manual labels, pause manual-save label, at
## phone aspect with POCO density simulated (per_dp_override =
## 2712x1220 @446dpi, view 1600x720 -> ~1.645 units/dp) so row
## heights/fonts in the capture are the on-device dp geometry,
## not the headless dpi fallback. Real renderer under Xvfb;
## NOT for Neonyne unless asked. Device verdict: NOT RUN.
## Usage: blazium --path . --resolution 1600x720 \
##   -s tools/capture_ui_cycle16.gd -- <out_prefix>
## Never touches real save slots (persist off, seeded summaries).

const POCO_PER_DP := 1.6451 # units_per_dp(446, 2712x1220, 1600x720)


func _shot(prefix: String, name: String, frames: int = 12) -> Error:
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL",
		" ", img.get_size(), " view=", root.get_visible_rect().size)
	return err


func _audit(name: String, screen: Node) -> void:
	# Print every button's height in simulated POCO dp.
	var stack: Array = [screen]
	var worst := 999.0
	var count := 0
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		for child: Node in node.get_children():
			stack.append(child)
			if child is Button and (child as Button).visible:
				var dp := (child as Button) \
					.custom_minimum_size.y / POCO_PER_DP
				worst = minf(worst, dp)
				count += 1
				print("AUDIT ", name, " button '",
					(child as Button).text, "' ",
					"%.1fdp" % dp)
	print("AUDIT ", name, " buttons=", count,
		" worst_dp=", "%.1f" % worst,
		" ", "PASS" if worst >= 47.9 else "FAIL")


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://ui_cycle16"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	# Seeded summaries through main's test seam (the front-end's
	# slot_provider would otherwise read the real, disabled slots).
	main.set("slot_summaries_override", [
		{"chapter": 1, "place": "Briarford", "playtime_sec": 3725.0,
			"saved_at_unix": 1798000000, "form": "sword",
			"save_kind": "autosave"},
		{"chapter": 1, "place": "Briarford", "playtime_sec": 1800.0,
			"saved_at_unix": 1797990000, "form": "dual_blades",
			"save_kind": "manual"},
		{}])
	root.add_child(main)
	for i in 15:
		await process_frame
	var err := OK
	# Save slots: seeded autosave/manual/empty summaries.
	var front: Node = main.get("front_end")
	if front != null:
		front.set("per_dp_override", POCO_PER_DP)
		front.call("_show", &"slots_load")
		_audit("save_slots", front)
		err = await _shot(prefix, "save_slots")
		front.call("_show", &"title")
		for i in 10:
			await process_frame
		print("CAPTURE starting new game")
		front.emit_signal("new_game_requested", 0)
		print("CAPTURE new game started")
	err = await _shot(prefix, "hud", 15) if err == OK else err
	# Sanctuary service menu via the live interact path: stand at
	# the Briarford sanctuary, tick focus, interact (rest + menu).
	var player: Node3D = main.get("player")
	var dlg: Node = main.get("dialogue")
	if dlg != null:
		# Wake is a first viewing (skip refused): finish, then skip.
		dlg.emit_signal("dialogue_finished", "ch1_wake", false)
		dlg.call("skip")
	if player != null:
		player.global_position = Vector3(-12.2, 1.2, -10.6)
		player.set("hp", 40.0)
	main.call("_tick_world", 0.3)
	var result := String(main.call("try_world_interact"))
	var screen: Node = main.get("service_screen")
	print("SANCTUARY interact=", result, " open=",
		screen.call("is_open") if screen != null else false,
		" mode=", screen.get("mode") if screen != null else "")
	if screen != null and bool(screen.call("is_open")):
		# Re-open at simulated POCO density for the capture/audit
		# (the interact above proved reachability at live density).
		screen.call("close")
		screen.set("per_dp_override", POCO_PER_DP)
		screen.call("open_sanctuary", "briarford", true, true)
		_audit("sanctuary", screen)
		err = await _shot(prefix, "sanctuary") if err == OK else err
		screen.call("perform_service", "repair")
		err = await _shot(prefix, "sanctuary_repair", 15) \
			if err == OK else err
		screen.call("close")
	# Pause menu (manual-save label) at POCO density: a fresh
	# panel built with the override in place (the live panel's
	# buttons were sized at headless density during main _ready).
	var panel := PauseSettingsPanel.new()
	panel.settings_path = "user://ui_cycle16_capture_settings.cfg"
	panel.per_dp_override = POCO_PER_DP
	root.add_child(panel)
	panel.open_pause()
	_audit("pause", panel)
	err = await _shot(prefix, "pause", 15) if err == OK else err
	panel.close()
	panel.queue_free()
	var code := 0 if err == OK else 1
	main.queue_free()
	for i in 15:
		await process_frame
	quit(code)
