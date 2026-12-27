extends SceneTree
## Capture the isolated Briarford small-area scene (real renderer via
## tools/capture_small_area.sh; --headless would be blank).

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://small_area.png"
	var frames := int(args[1]) if args.size() > 1 else 150
	var scene: PackedScene = load("res://scenes/world/briarford_small_area.tscn")
	if scene == null:
		print("CAPTURE FAIL scene load")
		quit(1)
		return
	root.add_child(scene.instantiate())
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE ", "PASS" if err == OK else "FAIL", " ", out, " ", img.get_size())
	quit(0 if err == OK else 1)
