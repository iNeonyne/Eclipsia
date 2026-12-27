extends SceneTree
## Internal QC capture only — screenshots to Neonyne only when asked.
## Run via tools/capture.sh (Xvfb + real rendering; --headless uses dummy
## rendering and yields blank frames, so capture is NOT headless).
## Usage: blazium --path . -s res://tools/capture.gd -- <out.png> [frames]

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://capture.png"
	var frames := int(args[1]) if args.size() > 1 else 90
	var scene: PackedScene = load("res://scenes/main.tscn")
	root.add_child(scene.instantiate())
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE ", "PASS" if err == OK else "FAIL", " ", out, " ", img.get_size())
	quit(0 if err == OK else 1)
