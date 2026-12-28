extends SceneTree
## Cycle2 town capture: copy of tools/capture_town.gd (read first) + shrine
## street view. Real renderer Xvfb/llvmpipe, UI hidden, iso -35.264/45.
## Usage: blazium --path <project> -s <this> -- <out_prefix>
func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for child in node.get_children():
		_hide_ui(child)

func _shot(prefix: String, name: String) -> Error:
	for i in 4:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	return err

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://town_capture"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	print("STAGE loaded")
	for i in 10:
		await process_frame
	var fe = main.get("front_end")
	if fe == null:
		print("CAPTURE FAIL front_end null (main script failed to load?)")
		quit(2)
		return
	fe.emit_signal("new_game_requested", 0)
	print("STAGE new_game")
	for i in 40:
		await process_frame
	_hide_ui(main)
	main.set_process(false)
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	var rig := main.get_node("CameraRig") as Node3D
	print("CAM size=", cam.size, " rot_deg=", cam.global_rotation_degrees)
	rig.global_position = Vector3(0, 0, 2)
	var err := await _shot(prefix, "plaza")
	# Shrine street: plaza NW lane -> ramp x=-12.6 -> sanctuary (-12.2,-10.6)
	cam.size = 16.0
	rig.global_position = Vector3(-8, 0, -6)
	err = await _shot(prefix, "shrine_street")
	cam.size = 52.0
	rig.global_position = Vector3(2, 0, 0)
	err = await _shot(prefix, "whole")
	main.queue_free()
	for i in 5:
		await process_frame
	quit(0 if err == OK else 1)
