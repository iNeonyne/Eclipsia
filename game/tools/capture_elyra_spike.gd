extends SceneTree
## MC-03 SPIKE (disposable, NOT integration): load candidate Elyra GLBs from
## external paths via GLTFDocument (no copy into project, no main-scene touch),
## capture real renderer at gameplay iso camera + dialogue framing.
## Lighting/camera copied from scenes/main.tscn (Briarford): bg/ambient/sun,
## pitch -35.264, yaw 45, ortho size 12.
## Usage: xvfb-run blazium --path . --rendering-driver opengl3 \
##   -s tools/capture_elyra_spike.gd -- <gameplay.glb> <dialogue.glb> <out_dir>

var out_dir := ""
var cam: Camera3D
var ground: MeshInstance3D
var failures: Array[String] = []

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() < 3:
		push_error("need gameplay.glb dialogue.glb out_dir")
		quit(2)
		return
	out_dir = args[2]
	DirAccess.make_dir_recursive_absolute(out_dir)
	var world := Node3D.new()
	root.add_child(world)
	_build_stage(world)
	cam = Camera3D.new()
	world.add_child(cam)
	cam.current = true

	var gameplay := _load_glb(args[0], "gameplay")
	if gameplay:
		world.add_child(gameplay)
		await _exercise(gameplay, "gameplay", true)
		gameplay.queue_free()
		await process_frame
		await process_frame
	var dialogue := _load_glb(args[1], "dialogue")
	if dialogue:
		world.add_child(dialogue)
		await _exercise(dialogue, "dialogue", false)
	print("SPIKE_RESULT ", "PASS" if failures.is_empty() else "FAIL " + str(failures))
	quit(0 if failures.is_empty() else 1)

func _build_stage(world: Node3D) -> void:
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.45, 0.55, 0.68)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.75, 0.8, 0.9)
	e.ambient_light_energy = 0.6
	e.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	env.environment = e
	world.add_child(env)
	var sun := DirectionalLight3D.new()
	# exact basis from scenes/main.tscn Sun node
	sun.transform = Transform3D(
		Vector3(0.866025, 0, -0.5), Vector3(-0.353553, 0.707107, -0.612372),
		Vector3(0.353553, 0.707107, 0.612372), Vector3(0, 10, 0))
	sun.light_energy = 1.1
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 30.0
	world.add_child(sun)
	ground = MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(24, 24)
	var gmat := StandardMaterial3D.new()
	gmat.albedo_color = Color(0.44, 0.42, 0.37) # warm Briarford stone
	gmat.roughness = 1.0
	plane.material = gmat
	ground.mesh = plane
	world.add_child(ground)
	# darker street strip for ground-contact/shadow readability
	var strip := MeshInstance3D.new()
	var sp := PlaneMesh.new()
	sp.size = Vector2(3.2, 24)
	var smat := StandardMaterial3D.new()
	smat.albedo_color = Color(0.34, 0.32, 0.30)
	smat.roughness = 1.0
	sp.material = smat
	strip.mesh = sp
	strip.position = Vector3(0, 0.005, 0)
	strip.rotation_degrees.y = 45.0
	world.add_child(strip)

func _load_glb(path: String, label: String) -> Node3D:
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(path, state)
	print("IMPORT ", label, " append_from_file err=", err, " path=", path)
	if err != OK:
		failures.append(label + " append err=" + str(err))
		return null
	var scene := doc.generate_scene(state)
	print("IMPORT ", label, " generate_scene=", scene != null,
		" nodes=", state.get_nodes().size(), " meshes=", state.get_meshes().size(),
		" materials=", state.get_materials().size(),
		" animations=", state.get_animations().size())
	if scene == null:
		failures.append(label + " generate_scene null")
	return scene as Node3D

func _counts(model: Node, label: String) -> void:
	var mesh_instances := 0
	var surfaces := 0
	var tris := 0
	var verts := 0
	var materials := {}
	var stack: Array[Node] = [model]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		for c in n.get_children():
			stack.append(c)
		if n is MeshInstance3D:
			var mi := n as MeshInstance3D
			if mi.mesh == null:
				continue
			mesh_instances += 1
			for s in mi.mesh.get_surface_count():
				surfaces += 1
				var mat := mi.mesh.surface_get_material(s)
				if mat:
					materials[mat.get_rid()] = true
				if mi.mesh is ArrayMesh:
					var arrays := (mi.mesh as ArrayMesh).surface_get_arrays(s)
					var v: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
					verts += v.size()
					var idx: PackedInt32Array = arrays[Mesh.ARRAY_INDEX]
					tris += (idx.size() if idx.size() > 0 else v.size()) / 3
	print("COUNTS ", label, " mesh_instances=", mesh_instances,
		" surfaces(draw_calls_base)=", surfaces, " tris=", tris,
		" verts=", verts, " unique_materials=", materials.size())

func _bone_span(model: Node, label: String, pose: String) -> void:
	var skels: Array = []
	var stack: Array[Node] = [model]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		for c in n.get_children():
			stack.append(c)
		if n is Skeleton3D:
			skels.append(n)
	for sk in skels:
		var s := sk as Skeleton3D
		var mn := Vector3(1e9, 1e9, 1e9)
		var mx := Vector3(-1e9, -1e9, -1e9)
		for i in s.get_bone_count():
			var p: Vector3 = s.global_transform * s.get_bone_global_pose(i).origin
			mn = mn.min(p)
			mx = mx.max(p)
		print("BONES ", label, " ", pose, " count=", s.get_bone_count(),
			" min=", mn, " max=", mx)

func _set_iso(size: float, target: Vector3) -> void:
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = size
	cam.near = 0.1
	cam.far = 120.0
	cam.rotation_degrees = Vector3(-35.264, 45.0, 0)
	cam.position = target + cam.transform.basis.z * 30.0

func _capture(name: String) -> void:
	for i in 6:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var path := out_dir.path_join(name + ".png")
	var err := img.save_png(path)
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL",
		" ", img.get_size(), " ", path)
	if err != OK:
		failures.append("capture " + name)
	var rid := root.get_viewport_rid()
	var vt := RenderingServer.VIEWPORT_RENDER_INFO_TYPE_VISIBLE
	var st := RenderingServer.VIEWPORT_RENDER_INFO_TYPE_SHADOW
	print("RENDERINFO ", name,
		" draw_calls=", RenderingServer.viewport_get_render_info(rid, vt,
			RenderingServer.VIEWPORT_RENDER_INFO_DRAW_CALLS_IN_FRAME),
		" primitives=", RenderingServer.viewport_get_render_info(rid, vt,
			RenderingServer.VIEWPORT_RENDER_INFO_PRIMITIVES_IN_FRAME),
		" objects=", RenderingServer.viewport_get_render_info(rid, vt,
			RenderingServer.VIEWPORT_RENDER_INFO_OBJECTS_IN_FRAME),
		" shadow_draw_calls=", RenderingServer.viewport_get_render_info(rid, st,
			RenderingServer.VIEWPORT_RENDER_INFO_DRAW_CALLS_IN_FRAME),
		" shadow_primitives=", RenderingServer.viewport_get_render_info(rid, st,
			RenderingServer.VIEWPORT_RENDER_INFO_PRIMITIVES_IN_FRAME))

func _pose(ap: AnimationPlayer, anim: String, frac: float) -> void:
	if ap and ap.has_animation(anim):
		ap.stop() # play() after pause() left previous pose (idle-after-dash)
		ap.play(anim)
		ap.seek(ap.get_animation(anim).length * frac, true)
		ap.advance(0.0) # force pose apply; seek+pause alone left dash pose on idle
		ap.pause()
		print("POSE ", anim, " frac=", frac, " current=", ap.current_animation,
			" pos=", ap.current_animation_position)

func _exercise(model: Node3D, label: String, full: bool) -> void:
	# GLB faces -Z in-engine; yaw 180 so she faces the iso/dialogue cameras
	# (integration must apply the same facing convention).
	model.rotation_degrees.y = 180.0
	_counts(model, label)
	var ap: AnimationPlayer = model.find_child("AnimationPlayer", true, false)
	print("ANIMS ", label, " ", ap.get_animation_list() if ap else "NONE")
	if ap:
		for a in ap.get_animation_list():
			print("ANIM ", label, " ", a, " len=", ap.get_animation(a).length,
				" loop=", ap.get_animation(a).loop_mode,
				" tracks=", ap.get_animation(a).get_track_count())
	for need in ["idle", "walk", "dash"]:
		if ap == null or not ap.has_animation(need):
			failures.append(label + " missing anim " + need)
	var shards := 0
	for i in 12:
		if model.find_child("shard_%02d" % i, true, false):
			shards += 1
	print("SHARDS ", label, " found=", shards, "/12")
	if shards != 12:
		failures.append(label + " shards=" + str(shards))

	if full:
		# gameplay truth: ortho 12 m, idle/walk/dash
		_set_iso(12.0, Vector3(0, 0.8, 0))
		for spec in [["idle", 0.3], ["walk", 0.0], ["dash", 0.5]]:
			_pose(ap, spec[0], spec[1])
			_bone_span(model, label, spec[0])
			await _capture(label + "_iso12_" + spec[0])
		# close iso for deformation/clipping inspection (same angle)
		_set_iso(2.6, Vector3(0, 0.85, 0))
		for spec in [["idle", 0.3], ["walk", 0.0], ["walk", 0.5], ["dash", 0.5]]:
			_pose(ap, spec[0], spec[1])
			await _capture(label + "_close_" + spec[0] +
				("_b" if spec[1] >= 0.5 and spec[0] == "walk" else ""))
		# back view close (cloak/halo/shard clipping)
		model.rotation_degrees.y += 180.0
		_pose(ap, "idle", 0.3)
		await _capture(label + "_close_back_idle")
		model.rotation_degrees.y -= 180.0
		# Elyra-alone render stats: hide stage geometry
		ground.visible = false
		_set_iso(12.0, Vector3(0, 0.8, 0))
		_pose(ap, "idle", 0.3)
		await _capture(label + "_alone_stats")
		ground.visible = true
	else:
		# dialogue framing: perspective, waist-up 3/4 front
		cam.projection = Camera3D.PROJECTION_PERSPECTIVE
		cam.fov = 40.0
		cam.near = 0.05
		cam.far = 60.0
		cam.look_at_from_position(Vector3(0.6, 1.5, 2.35), Vector3(0, 1.18, 0))
		_pose(ap, "idle", 0.3)
		_bone_span(model, label, "idle")
		await _capture(label + "_dialogue_idle")
		_pose(ap, "walk", 0.0)
		await _capture(label + "_dialogue_walk")
		# dialogue model also at gameplay iso for scale sanity
		_set_iso(12.0, Vector3(0, 0.8, 0))
		_pose(ap, "idle", 0.3)
		await _capture(label + "_iso12_idle")
