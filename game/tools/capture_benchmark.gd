extends SceneTree
## Capture benchmark scene (real renderer): arg <out.png>
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://benchmark.png"
	var scene: PackedScene = load("res://scenes/world/benchmark_scene.tscn")
	if scene == null:
		print("CAPTURE FAIL scene load")
		quit(1)
		return
	root.add_child(scene.instantiate())
	for i in 90:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE ", "PASS" if err == OK else "FAIL", " ", out, " ", img.get_size())
	quit(0 if err == OK else 1)
