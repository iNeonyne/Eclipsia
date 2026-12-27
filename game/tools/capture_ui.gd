extends SceneTree
## Internal QC capture of UI test scene. NOT for Neonyne unless asked.
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://ui_capture.png"
	var scene: PackedScene = load("res://scenes/ui/ui_test.tscn")
	root.add_child(scene.instantiate())
	for i in 60:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("UI CAPTURE ", "PASS" if err == OK else "FAIL", " ", out, " ", img.get_size())
	quit(0 if err == OK else 1)
