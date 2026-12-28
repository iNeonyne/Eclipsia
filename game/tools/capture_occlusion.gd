extends SceneTree
## Occlusion proof (lane A): Elyra NW of the SE plaza cottage so the
## cottage sits on the camera->Elyra segment; it must fade and Elyra
## stay readable. Real renderer under Xvfb/llvmpipe (labelled).
## Usage: blazium --path . -s tools/capture_occlusion.gd -- <out.png>
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://occlusion.png"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	main.set("boot_front_end", false) # no opening sequence pinning spawn
	root.add_child(main)
	for i in 25:
		await process_frame
	for i in 25:
		await process_frame
	var town: Node = main.get_node("BriarfordModels")
	var player := main.get_node("ElyraProto") as Node3D
	# NW of cottage (10.2, 9.6): camera rig follows player, cottage
	# is SE of her, directly between camera and Elyra.
	player.global_position = Vector3(6.2, 0.1, 5.8)
	(main.get_node("CameraRig") as Node3D).global_position = \
			Vector3(6.2, 0, 5.8)
	main.set_process(false); main.set_physics_process(false) # freeze opening sequence
	for n in main.get_children():
		if n is CanvasLayer:
			(n as CanvasLayer).visible = false
	for i in 40: # opening sequence pins spawn; re-teleport per frame
		player.global_position = Vector3(6.2, 0.1, 5.8)
		(main.get_node("CameraRig") as Node3D).global_position = \
				Vector3(6.2, 0, 5.8)
		await process_frame
	print("OCCLUSION player_pos=", player.global_position)
	var cam := root.get_camera_3d()
	print("OCCLUSION cam=", cam.global_position if cam else null,
			" cam_name=", cam.name if cam else "?")
	var occ = town.get("occlusion")
	print("OCCLUSION seg_t_cottage=", OcclusionFade.segment_aabb_t(
			cam.global_position, player.global_position + Vector3(0, 1, 0),
			occ._occluders["cottage_a_LOD0_7"]["aabb"]))
	var faded: int = town.get("occlusion_faded_count")
	for id in town.get("_occ_entries"):
		if town.get("occlusion").is_fading(id):
			print("OCCLUSION fading=", id, " alpha=",
					town.get("occlusion").alpha_of(id))
	print("OCCLUSION faded_count=", faded,
			" verdict=", "PASS" if faded >= 1 else "FAIL")
	for i in 5:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE occlusion ", "PASS" if err == OK else "FAIL",
			" ", img.get_size(), " -> ", out)
	quit(0 if err == OK and faded >= 1 else 1)
