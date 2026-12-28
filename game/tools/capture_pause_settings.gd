extends SceneTree
## Internal QC capture: pause settings screen alone at phone aspect
## (run --resolution 1600x720 under Xvfb). No main scene, fast.
## Usage: blazium --path . --resolution 1600x720 \
##   -s tools/capture_pause_settings.gd -- <out.png>
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://settings.png"
	var bg := ColorRect.new()
	bg.color = Color(0.05, 0.08, 0.05)
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.add_child(bg)
	var panel := PauseSettingsPanel.new()
	root.add_child(panel)
	for i in 10:
		await process_frame
	panel.open_pause()
	panel.call("_show", &"settings")
	for i in 20:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE settings ", "PASS" if err == OK else "FAIL",
		" ", img.get_size(), " screen=", panel.screen())
	quit(0 if err == OK else 1)
