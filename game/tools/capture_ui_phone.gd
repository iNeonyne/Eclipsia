extends SceneTree
## Internal QC capture: HUD / dialogue+portrait / pause / save slots at
## phone aspect (run with --resolution 1600x720 = 20:9, POCO X6 Pro
## class; design viewport 1280x720 stretch=expand). Real renderer
## under Xvfb; NOT for Neonyne unless asked.
## Usage: blazium --path . --resolution 1600x720 \
##   -s tools/capture_ui_phone.gd -- <out_prefix>
## Never touches real save slots (persist off, load-on-ready off).

func _save(img: Image, path: String) -> Error:
	return img.save_png(path)

func _shot(prefix: String, name: String, frames: int = 25) -> Error:
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := _save(img, prefix + "_" + name + ".png")
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL",
		" ", img.get_size(), " view=", root.get_visible_rect().size)
	return err

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://ui_phone"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	var err := await _shot(prefix, "title", 35)
	# Save-slot list from the title front-end (load screen).
	var front: Node = main.get("front_end")
	if front != null and front.has_method("_show"):
		front.call("_show", &"slots_load")
		err = await _shot(prefix, "save_slots") if err == OK else err
		front.call("_show", &"title")
		for i in 10:
			await process_frame
		front.emit_signal("new_game_requested", 0)
	err = await _shot(prefix, "hud", 45) if err == OK else err
	# Contextual interact slot visible for the touch-cluster check.
	var hud: Node = main.get("mobile_hud")
	if hud != null and hud.has_method("set_interact_available"):
		hud.call("set_interact_available", true, "TALK")
		err = await _shot(prefix, "hud_interact", 20) if err == OK else err
		hud.call("set_interact_available", false)
	# Dialogue with Elyra portrait: advance past the stage line.
	var dlg: Node = main.get("dialogue")
	if dlg != null:
		dlg.call("start_sequence", "ch1_wake")
		for i in 20:
			await process_frame
		dlg.call("advance") # complete typewriter
		dlg.call("advance") # -> Elyra line (portrait)
		for i in 20:
			await process_frame
		dlg.call("advance") # complete typewriter
		err = await _shot(prefix, "dialogue", 20) if err == OK else err
		print("DIALOGUE portrait_path=",
			dlg.call("portrait_path_for", "elyra"))
		dlg.call("skip")
		for i in 15:
			await process_frame
	# Pause menu via the HUD pause panel.
	if hud != null:
		var panel: Node = hud.get("pause_panel")
		if panel != null:
			panel.call("open_pause")
			err = await _shot(prefix, "pause", 30) if err == OK else err
			panel.call("_show", &"settings") # open_settings is title-only
			err = await _shot(prefix, "settings", 20) if err == OK else err
			panel.call("close")
	var code := 0 if err == OK else 1
	main.queue_free()
	for i in 15:
		await process_frame
	quit(code)
