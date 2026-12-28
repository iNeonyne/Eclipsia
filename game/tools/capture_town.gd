extends SceneTree
## Briarford town capture (Neonyne asked for a pic): real renderer
## under Xvfb, main scene, UI hidden, whole-town + plaza views.
## Usage: blazium --path . -s tools/capture_town.gd -- <out_prefix>
func _save(img: Image, path: String) -> Error:
	return img.save_png(path)

func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for child in node.get_children():
		_hide_ui(child)

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://town_capture"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 60:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 90:
		await process_frame
	_hide_ui(main)
	main.set_process(false) # rig follows player; freeze for framing
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	var rig := main.get_node("CameraRig") as Node3D
	# Plaza gameplay-distance view (locked ortho size, centred plaza).
	rig.global_position = Vector3(0, 0, 2)
	for i in 20:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := _save(img, prefix + "_plaza.png")
	print("CAPTURE plaza ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	# Whole town: widen ortho, centre on town core.
	cam.size = 52.0
	rig.global_position = Vector3(2, 0, 0)
	for i in 20:
		await process_frame
	await RenderingServer.frame_post_draw
	img = root.get_texture().get_image()
	err = _save(img, prefix + "_whole.png")
	print("CAPTURE whole ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	main.queue_free()
	for i in 15:
		await process_frame
	quit(0 if err == OK else 1)
