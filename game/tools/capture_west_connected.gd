extends SceneTree
## Far screenshot: west route connected to Briarford in main.tscn.
## Usage: xvfb-run blazium --path game --resolution 1280x720 \
##   -s tools/capture_west_connected.gd -- <prefix>
func _shot(prefix: String, name: String) -> void:
	for i in 25:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("WESTCONN ", name, " ", "PASS" if err == OK else "FAIL",
		" size=", img.get_size(), " draws=",
		Performance.get_monitor(
			Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://west_conn"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene) \
		.instantiate()
	root.add_child(main)
	for i in 90:
		await process_frame
	print("WESTCONN loaded=", main.get("west_route_loaded"))
	for n in main.find_children("*", "CanvasLayer", true, false):
		(n as CanvasLayer).visible = false
	var rig := main.get_node("CameraRig") as Node3D
	rig.set_process(false)
	rig.set_physics_process(false)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.far = 500.0
	main.add_child(cam)
	cam.current = true
	# Far: crater (x~-103) -> town plaza (0) in one frame.
	cam.size = 82.0
	cam.global_position = Vector3(-50, 80, 80)
	cam.look_at(Vector3(-50, 0, 0), Vector3.UP)
	await _shot(prefix, "far_crater_to_town")
	# Junction: resonance gate -> town plaza/streets.
	cam.size = 36.0
	cam.global_position = Vector3(-10, 45, 45)
	cam.look_at(Vector3(-10, 0, 0), Vector3.UP)
	await _shot(prefix, "junction_town")
	quit(0 if bool(main.get("west_route_loaded")) else 1)
