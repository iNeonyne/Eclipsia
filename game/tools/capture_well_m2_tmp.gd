extends SceneTree

func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for c in node.get_children():
		_hide_ui(c)

func _find_well(node: Node, out: Array) -> void:
	if String(node.name).begins_with("west_prop_well"):
		out.append(node)
	for c in node.get_children():
		_find_well(c, out)

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var glb := args[0]
	var out := args[1]
	var yaw := float(args[2]) if args.size() > 2 else 0.0
	var main = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 60:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 150:
		await process_frame
	_hide_ui(main)
	main.set_process(false)
	var wells: Array = []
	_find_well(main, wells)
	print("OLD_WELLS ", wells.size())
	for w in wells:
		(w as Node3D).visible = false
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(glb, state)
	print("GLTF_LOAD err=", err)
	if err != OK:
		quit(2)
		return
	var well := doc.generate_scene(state) as Node3D
	well.name = "M2TexturedWellCandidate"
	well.position = Vector3(0, 0, 0)
	well.rotation.y = deg_to_rad(yaw)
	main.add_child(well)
	var rig := main.get_node("CameraRig") as Node3D
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	rig.global_position = Vector3(0, 0, 1.2)
	cam.size = 8.0
	for i in 30:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var serr := img.save_png(out)
	print("CAPTURE ", out, " err=", serr, " size=", img.get_size())
	quit(0 if serr == OK else 1)
