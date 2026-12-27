extends SceneTree
## Capture house+tree proof scene: args <out.png> <front|behind|door>
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://house_tree.png"
	var scene: PackedScene = load("res://scenes/world/briarford_house_tree_test.tscn")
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
