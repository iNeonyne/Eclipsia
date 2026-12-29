extends SceneTree
## Far screenshot + route walk for the west route 3D candidate.
## Usage: xvfb-run blazium --path game --resolution 1280x720 \
##   -s tools/capture_west_route_3d.gd -- <prefix>
func _shot(prefix: String, name: String) -> void:
	for i in 25:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("WESTCAP ", name, " ", "PASS" if err == OK else "FAIL",
		" size=", img.get_size(), " draws=",
		Performance.get_monitor(
			Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://west_route"
	var scene: Node = (load("res://scenes/world/west_route_3d.tscn")
		as PackedScene).instantiate()
	root.add_child(scene)
	for i in 60:
		await process_frame
	var cam := scene.get_node("Camera3D") as Camera3D
	# Far: whole route crater -> Briarford in one frame.
	cam.size = 78.0
	cam.global_position = Vector3(60, 60, 60)
	await _shot(prefix, "far_all")
	# Closer: crater + sanctuary half.
	cam.size = 42.0
	cam.global_position = Vector3(25, 60, 60)
	await _shot(prefix, "west_half")
	# Route walk with collision along the authored road.
	var result: Dictionary = await scene.call("walk_route")
	print("WESTROUTE ", "PASS" if result["ok"] else "FAIL", " ", result)
	quit(0 if result["ok"] else 1)
