extends SceneTree
## Only-3D cast placeholder proof capture (2026-12-29): every
## staged NPC (8 kit + 6 detailed placeholder) and every enemy
## archetype capsule in two rows, real renderer under Xvfb.
## Usage: blazium --path . -s tools/capture_cast_placeholder_3d.gd -- <out.png>
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 \
			else "user://cast_placeholder_3d.png"
	var world := Node3D.new()
	root.add_child(world)
	await process_frame
	await process_frame
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	world.add_child(sun)
	var ground := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(60, 30)
	var gmat := StandardMaterial3D.new()
	gmat.albedo_color = Color(0.35, 0.42, 0.33)
	plane.material = gmat
	ground.mesh = plane
	world.add_child(ground)
	# NPC row: real NpcStaging bodies, repositioned for the shot
	# (process off so routes do not walk them out of frame).
	var npcs := NpcStaging.new()
	world.add_child(npcs)
	npcs.build()
	npcs.set_process(false)
	var ids: Array = npcs.staged_ids + npcs.placeholder_ids
	for i in ids.size():
		var id := String(ids[i])
		var body := npcs.get_node("NPC_" + id) as Node3D
		body.position = Vector3(-9.1 + i * 1.4, 0, -2.5)
		body.rotation.y = deg_to_rad(35.0)
		var plate := npcs.get_node_or_null(
				"Nameplate_" + id) as Node3D
		if plate != null:
			plate.position = body.position + Vector3(0, 2.0, 0)
	# Enemy row: real dummy capsules per archetype.
	var archs: Array = Combat3DRemnantDummy.ARCHETYPES.keys()
	for i in archs.size():
		var enemy := Combat3DRemnantDummy.new()
		enemy.position = Vector3(-7.0 + i * 3.5, 0, 3.5)
		world.add_child(enemy)
		enemy.configure(String(archs[i]))
		enemy.scale = Vector3.ONE * float(
				Combat3DRemnantDummy.ARCHETYPES[archs[i]]["scale"])
		var label := Label3D.new()
		label.text = String(archs[i])
		label.font_size = 48
		label.pixel_size = 0.006
		label.rotation_degrees.y = 35.0
		label.position = enemy.position + Vector3(0, 2.6, 0)
		world.add_child(label)
	var cam := Camera3D.new()
	world.add_child(cam)
	cam.fov = 45.0
	cam.position = Vector3(8, 9, 17)
	cam.look_at(Vector3(0, 0.8, 0.5), Vector3.UP)
	cam.current = true
	for i in 30:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE cast_placeholder_3d ",
			"PASS" if err == OK else "FAIL", " ", img.get_size(),
			" npcs=", ids.size(), " enemies=", archs.size())
	quit(0 if err == OK else 1)
