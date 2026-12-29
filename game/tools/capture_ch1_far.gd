extends SceneTree
## Real in-engine far screenshot Ch1 town (Briarford 3D main scene).
## West route is separate 2D-scale layout data, not in this 3D scene.
## Usage: xvfb-run blazium --path game --resolution 1280x720 -s tools/capture_ch1_far.gd -- <prefix>
func _hide(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	if node is Label3D:
		(node as Label3D).visible = false
	for c in node.get_children():
		_hide(c)
func _shot(prefix: String, name: String) -> void:
	for i in 25:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("FARCAP ", name, " ", "PASS" if err == OK else "FAIL", " size=", img.get_size(), " draws=", Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://ch1_far"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 60:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 90:
		await process_frame
	_hide(main)
	main.set_process(false)
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	var rig := main.get_node("CameraRig") as Node3D
	cam.far = 400.0
	cam.size = 52.0
	rig.global_position = Vector3(2, 0, 0)
	await _shot(prefix, "town_whole52")
	cam.size = 90.0
	rig.global_position = Vector3(2, 0, 0)
	await _shot(prefix, "town_far90")
	cam.size = 140.0
	rig.global_position = Vector3(2, 0, 0)
	await _shot(prefix, "town_far140")
	quit(0)
