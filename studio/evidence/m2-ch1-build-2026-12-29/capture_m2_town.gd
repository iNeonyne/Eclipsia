extends SceneTree
## M2 Ch1 build candidate capture: main scene, UI/labels hidden,
## plaza + market + east gate shots. Usage:
## blazium --path game -s ../studio/evidence/m2-ch1-build-2026-12-29/capture_m2_town.gd -- <prefix>
## (script copied to game/tools/ at run time if res:// load fails)

func _hide(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	if node is Label3D:
		(node as Label3D).visible = false
	for c in node.get_children():
		_hide(c)

func _shot(prefix: String, name: String) -> void:
	for i in 12:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("M2CAP ", name, " ", "PASS" if err == OK else "FAIL",
			" size=", img.get_size(), " draws=",
			Performance.get_monitor(
					Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://m2town"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 30:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 60:
		await process_frame
	_hide(main)
	main.set_process(false)
	var rig := main.get_node("CameraRig") as Node3D
	rig.global_position = Vector3(0, 0, 2)
	await _shot(prefix, "plaza")
	rig.global_position = Vector3(-2, 0, 20)
	await _shot(prefix, "market")
	rig.global_position = Vector3(30, 0, 2)
	await _shot(prefix, "east_gate")
	rig.global_position = Vector3(-14, 0, -8)
	await _shot(prefix, "shrine")
	quit()
