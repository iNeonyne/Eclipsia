extends SceneTree
## Internal QC: Elyra HQ LOD0/LOD1 socket proof via Combat3DPlayerProto.
## Usage: xvfb-run blazium --path . --rendering-driver opengl3 \
##   -s tools/capture_elyra_hq.gd -- <out_prefix>
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://elyra_hq"
	var world := Node3D.new()
	root.add_child(world)
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.16, 0.17, 0.22)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.7, 0.72, 0.8)
	e.ambient_light_energy = 0.7
	env.environment = e
	world.add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	world.add_child(sun)
	var ground := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(8, 8)
	var gmat := StandardMaterial3D.new()
	gmat.albedo_color = Color(0.32, 0.34, 0.38)
	plane.material = gmat
	ground.mesh = plane
	world.add_child(ground)
	var cam := Camera3D.new()
	world.add_child(cam)
	cam.look_at_from_position(Vector3(1.9, 1.7, -3.1), Vector3(0, 0.88, 0))
	cam.current = true

	var proto := Combat3DPlayerProto.new()
	# HQ is opt-in only (cycle2): defaults are blank so Main3D never
	# hidden-loads the GLB. This QC tool is the opt-in caller, so set
	# both paths BEFORE add_child()/_build() runs try_load_visual().
	proto.visual_scene_path = Combat3DPlayerProto.DEFAULT_VISUAL_PATH
	proto.visual_lod1_path = \
		Combat3DPlayerProto.DEFAULT_VISUAL_LOD1_PATH
	world.add_child(proto)
	proto.set_physics_process(false) # no floor collision: freeze at origin
	(proto as Node3D).position = Vector3.ZERO
	for i in 10:
		await process_frame
	proto.set_physics_process(false)
	(proto as Node3D).position = Vector3.ZERO
	proto.set("velocity", Vector3.ZERO)
	await process_frame
	print("PROTO pos=", (proto as Node3D).position, " has_visual=", proto.get("has_visual"),
		" has_lod1=", proto.get("has_lod1"),
		" stats=", proto.get("visual_stats"))
	var lod0: Node = proto.get("visual_socket").get_node_or_null("ElyraLOD0")
	var ok := lod0 != null and bool(proto.get("has_lod1"))
	# sockets + red marker spheres parented to each socket
	for sname in ["socket_hand_L", "socket_hand_R", "socket_chest",
			"socket_shard_orbit", "socket_head"]:
		var s: Node = lod0.find_child(sname, true, false) if lod0 else null
		print("SOCKET ", sname, " ", "PASS" if s else "FAIL",
			" type=", s.get_class() if s else "-",
			" pos=", (s as Node3D).global_position if s is Node3D else "-")
		ok = ok and s != null
		if s is Node3D:
			var mark := MeshInstance3D.new()
			var sph := SphereMesh.new()
			sph.radius = 0.035
			sph.height = 0.07
			var mmat := StandardMaterial3D.new()
			mmat.albedo_color = Color(1, 0.15, 0.15)
			mmat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
			sph.material = mmat
			mark.mesh = sph
			s.add_child(mark)
	var ap: AnimationPlayer = lod0.find_child("AnimationPlayer", true, false) \
		if lod0 else null
	print("ANIMS ", ap.get_animation_list() if ap else "NONE")
	ok = ok and ap != null and ap.has_animation("idle") \
		and ap.has_animation("walk") and ap.has_animation("dash")
	if ap:
		ap.play("idle")
	for i in 30:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_idle.png")
	print("CAPTURE idle ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	if ap:
		ap.play("walk")
		ap.seek(0.25, true)
		ap.pause()
	for i in 10:
		await process_frame
	await RenderingServer.frame_post_draw
	img = root.get_texture().get_image()
	err = img.save_png(prefix + "_walk.png")
	print("CAPTURE walk ", "PASS" if err == OK else "FAIL")
	print("ELYRA_HQ_PROOF ", "PASS" if ok and err == OK else "FAIL")
	quit(0 if ok and err == OK else 1)
