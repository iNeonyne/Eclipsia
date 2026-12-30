extends Node3D
## Lane2 pipeline-core proof scene (candidate, pivot NOT adopted).
## Exercises the whole core in one frame: Robert-K texel-snapped ortho
## camera + display sub-pixel shift, Flexible Toon, inverted-hull outline
## #4F2913 (Mobile-safe), FAKE godray quads (labelled fake, not
## volumetric), stepped animation helper (12 fps pose/sway).
## Internal render 640x360 (+2px padding each axis for the display shift,
## Robert-K convention) upscaled to 1280x720 window, MSAA off, Nearest.
## Models copied from t3ssel8r-test-v3 (house/Elyra/tree/Marmor well).
## CLI: --out=/abs/path.png  (omit = interactive, no capture/quit)
##      --mode=day|dusk|night  --street=/abs/dir (briar placements+GLBs,
##      reversed-winding hull; omit = demo scene, Elyra hull unchanged)

const INTERNAL := Vector2i(640, 360)  # owner resolution pick (was 480x270)
const OUTLINE_WIDTH := 0.014
const STREET_OUTLINE_WIDTH := 0.02

var PAL := {
	"grass": Color("#72751b"), "grass_dark": Color("#565a14"),
	"path": Color("#9a7f56"), "path_b": Color("#8d7350"),
	"stone": Color("#878579"), "timber": Color("#50351f"),
	"leaf": Color("#4f6423"), "leaf_hi": Color("#687c2c"),
	"cream": Color("#e6d7b4"), "red": Color("#9c4034"),
}
var out_path := ""
var mode := "day"
var street_dir := ""
var dn: Node
var mats := {}
var hull_mat: ShaderMaterial
var hull_mat_street: ShaderMaterial # reversed-winding hull, street only
var world: Node3D
var rig: Node3D
var elyra: Node3D
var sway_nodes: Array = []
var stepped := SteppedAnimation.new(12.0)
var rng := RandomNumberGenerator.new()

func _ready() -> void:
	rng.seed = 23
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--out="):
			out_path = arg.trim_prefix("--out=")
		elif arg.begins_with("--mode="):
			mode = arg.trim_prefix("--mode=")
		elif arg.begins_with("--street="):
			street_dir = arg.trim_prefix("--street=")
	world = Node3D.new()
	add_child(world)
	_build_environment()
	_build_scene()
	if street_dir == "":
		_build_fake_godrays()
	_build_lut()
	# --- low-res SubViewport (the pixel look lives here, not in models)
	var viewport := SubViewport.new()
	viewport.size = INTERNAL + Vector2i(2, 2)  # +2 padding for sub-pixel shift
	viewport.handle_input_locally = false
	viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	viewport.msaa_3d = Viewport.MSAA_DISABLED
	viewport.positional_shadow_atlas_size = 4096
	add_child(viewport)
	# World must render inside the SubViewport's world: reparent under a
	# holder inside the viewport is wrong for lights/env sharing, so instead
	# share the root world with the SubViewport.
	viewport.world_3d = get_world_3d()
	rig = Node3D.new()
	rig.name = "CameraRig"
	if street_dir != "":
		rig.position = Vector3(0, 0.9, -0.4)
		rig.rotation_degrees = Vector3(-30, -135, 0)  # street front (houses +z)
	else:
		rig.position = Vector3(-0.3, 0.9, 0.3)
		rig.rotation_degrees = Vector3(-30, 45, 0)  # dimetric 30 (state, never mix)
	viewport.add_child(rig)
	var cam := Camera3D.new()
	cam.set_script(load("res://scripts/rendering/camera_3d_texel_snapped.gd"))
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 5.2 if street_dir != "" else 10.5
	cam.position = Vector3(0, 0, 40)
	cam.far = 120.0
	cam.current = true
	rig.add_child(cam)
	# --- display: upscale with pixel-art box filter + texel-error shift
	var display := Control.new()
	display.name = "Display"
	display.clip_contents = true
	display.set_script(load("res://scripts/rendering/display.gd"))
	display.process_priority = 10
	var sprite := Sprite2D.new()
	sprite.name = "Sprite2D"
	sprite.centered = false
	sprite.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	var up := ShaderMaterial.new()
	up.shader = load("res://shaders/pixel_art_upscale.gdshader")
	sprite.material = up
	sprite.texture = viewport.get_texture()
	display.add_child(sprite)
	display.set("viewport", viewport)
	add_child(display)
	print("PROOF internal=", INTERNAL, " viewport=", viewport.size,
		" window=", get_window().size, " renderer=", RenderingServer.get_current_rendering_method())
	if out_path != "":
		await _capture()
		get_tree().quit()

func mat(color_name: String, outline := false) -> Material:
	return mat_color(PAL[color_name], outline)

func mat_color(color: Color, outline := false, reversed_winding := false, boost := 1.0) -> Material:
	var key := color.to_html() + ("_o" if outline else "") + ("_r" if reversed_winding else "") + "_b" + str(boost)
	if mats.has(key):
		return mats[key]
	var m := ShaderMaterial.new()
	m.shader = load("res://shaders/flexible_toon.gdshader")
	m.set_shader_parameter("albedo", color)
	m.set_shader_parameter("albedo_boost", boost)
	m.set_shader_parameter("cuts", 3)
	m.set_shader_parameter("wrap", 0.0)
	m.set_shader_parameter("steepness", 1.0)
	m.set_shader_parameter("use_specular", false)
	m.set_shader_parameter("use_rim", false)
	if outline:
		if reversed_winding:
			# Briar street GLBs: reversed triangle winding, hull culls back.
			if hull_mat_street == null:
				hull_mat_street = ShaderMaterial.new()
				hull_mat_street.shader = load("res://shaders/inverted_hull_outline_rev.gdshader")
				hull_mat_street.set_shader_parameter("outline_width", STREET_OUTLINE_WIDTH)
				hull_mat_street.set_shader_parameter("outline_color", Color("#4f2913"))
			m.next_pass = hull_mat_street
		else:
			# Character/Elyra + demo GLBs: original cull_front hull, unchanged.
			if hull_mat == null:
				hull_mat = ShaderMaterial.new()
				hull_mat.shader = load("res://shaders/inverted_hull_outline.gdshader")
				hull_mat.set_shader_parameter("outline_width", OUTLINE_WIDTH)
				hull_mat.set_shader_parameter("outline_color", Color("#4f2913"))
			m.next_pass = hull_mat
	mats[key] = m
	return m

func box_mesh(size: Vector3) -> ArrayMesh:
	var s := size * 0.5
	var c := [Vector3(-s.x, -s.y, -s.z), Vector3(s.x, -s.y, -s.z),
		Vector3(s.x, s.y, -s.z), Vector3(-s.x, s.y, -s.z),
		Vector3(-s.x, -s.y, s.z), Vector3(s.x, -s.y, s.z),
		Vector3(s.x, s.y, s.z), Vector3(-s.x, s.y, s.z)]
	var faces := [[Vector3(0, 0, 1), 4, 5, 6, 7], [Vector3(0, 0, -1), 1, 0, 3, 2],
		[Vector3(1, 0, 0), 5, 1, 2, 6], [Vector3(-1, 0, 0), 0, 4, 7, 3],
		[Vector3(0, 1, 0), 7, 6, 2, 3], [Vector3(0, -1, 0), 0, 1, 5, 4]]
	var verts := PackedVector3Array()
	var normals := PackedVector3Array()
	var uvs := PackedVector2Array()
	for f in faces:
		for idx in [f[1], f[3], f[2], f[1], f[4], f[3]]:
			verts.append(c[idx])
			normals.append(f[0])
			uvs.append(Vector2.ZERO)
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = normals
	arrays[Mesh.ARRAY_TEX_UV] = uvs
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh

func add_box(parent: Node3D, pos: Vector3, size: Vector3, color_name: String,
		rot := Vector3.ZERO, outline := false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = box_mesh(size)
	mi.material_override = mat(color_name, outline)
	mi.position = pos
	mi.rotation = rot
	parent.add_child(mi)
	return mi

func _build_environment() -> void:
	dn = load("res://scripts/rendering/env_daynight.gd").new()
	add_child(dn)
	if street_dir == "":
		dn.noon_yaw = 55.0  # demo rig yaw 45: camera-side equivalent of -125
	var we := WorldEnvironment.new()
	var env := Environment.new()
	var sky_mat := ShaderMaterial.new()
	sky_mat.shader = load("res://shaders/sky_daynight.gdshader")
	var sky := Sky.new()
	sky.sky_material = sky_mat
	dn.sky_material = sky_mat
	env.background_mode = Environment.BG_SKY
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.58, 0.596, 0.682)
	env.ambient_light_energy = 0.62
	env.tonemap_mode = Environment.TONE_MAPPER_LINEAR
	env.fog_enabled = true
	env.fog_light_color = Color("#a8b394")
	env.fog_density = 0.0035
	we.environment = env
	add_child(we)
	dn.world_env = we
	var sun := DirectionalLight3D.new()
	sun.name = "Sun"
	sun.set_script(load("res://scripts/sun.gd"))
	sun.light_color = Color("#ffd9a0")
	sun.light_energy = 1.45
	sun.shadow_enabled = true
	sun.shadow_blur = 0.0
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
	sun.directional_shadow_max_distance = 50.0
	sun.shadow_bias = 0.1
	sun.shadow_normal_bias = 0.25
	sun.position = Vector3(-11, 17, -5) if street_dir != "" else Vector3(11, 17, 5)
	add_child(sun)
	dn.sun = sun  # rotation/energy/colour driven by set_day_factor in _build_lut

func _build_fake_godrays() -> void:
	# FAKE godrays: additive quads, not volumetric. Labelled fake.
	var rays := MultiMeshInstance3D.new()
	rays.name = "FakeGodRays"
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	var quad := QuadMesh.new()
	quad.size = Vector2(200, 200)
	var ray_mat: ShaderMaterial = load("res://godrays/godrays.tres").duplicate()
	ray_mat.set_shader_parameter("alpha", 0.03)
	quad.material = ray_mat
	mm.mesh = quad
	mm.instance_count = 4
	rays.multimesh = mm
	rays.position = Vector3(0, 0.65, 0)
	rays.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	rays.set_script(load("res://godrays/godrays.gd"))
	rays.set("count", 4)
	rays.set("depth", 40.0)
	add_child(rays)
	rays.set("sun", get_node("Sun"))

func load_glb(path: String, pos: Vector3, sc: float, rot_y := 0.0, parent: Node3D = null, reversed_winding := false) -> Node3D:
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	if doc.append_from_file(path, state) != OK:
		push_error("GLB fail " + path)
		return Node3D.new()
	var node: Node3D = doc.generate_scene(state)
	node.position = pos
	node.scale = Vector3.ONE * sc
	node.rotation.y = rot_y
	(parent if parent != null else world).add_child(node)
	var stack: Array = [node]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		stack.append_array(n.get_children())
		if n is MeshInstance3D:
			var mi := n as MeshInstance3D
			if "COL" in mi.name or "_LOD1" in mi.name or "LODmid" in mi.name:
				mi.visible = false  # collision/LOD proxy: never double-draw over hero
				continue
			if mi.name.begins_with("canopy"):
				sway_nodes.append(mi)
			for i in range(mi.mesh.get_surface_count()):
				var m: Material = mi.get_surface_override_material(i)
				if m == null:
					m = mi.mesh.surface_get_material(i)
				if m is StandardMaterial3D:
					mi.set_surface_override_material(i,
						mat_color((m as StandardMaterial3D).albedo_color, true, reversed_winding))
	return node

func _build_scene() -> void:
	if street_dir != "":
		# Briar street candidate from placements (GLBs stay in candidates/,
		# gitignored large files; no copies into game3d). Reversed winding.
		var street := Node3D.new()
		street.name = "StreetStatic"
		world.add_child(street)
		var f := FileAccess.open(street_dir + "/scene_placements.json", FileAccess.READ)
		var placements: Array = JSON.parse_string(f.get_as_text())
		for pl in placements:
			load_glb(street_dir + "/" + pl["item"] + ".glb",
				Vector3(pl["x"], 0, pl["z"]), float(pl["scale"]), float(pl["ry"]),
				street, true)
		print("STREET placements=", placements.size(), " dir=", street_dir)
		return
	add_box(world, Vector3(0, -0.26, 0), Vector3(60, 0.5, 60), "grass")
	add_box(world, Vector3(0, 0.7, -13), Vector3(40, 1.4, 7), "grass_dark")
	for i in range(22):  # dirt path
		var t := float(i) / 21.0
		add_box(world, Vector3(lerpf(-7.5, 7.5, t), 0.035, 3.4 + sin(t * 5.2) * 0.8),
			Vector3(1.35, 0.05, 1.35), "path" if i % 2 == 0 else "path_b",
			Vector3(0, rng.randf_range(-0.2, 0.2), 0))
	# grass tufts as one MultiMesh (draw-call budget discipline)
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.mesh = box_mesh(Vector3(0.07, 0.34, 0.07))
	mm.instance_count = 1200
	for i in range(1200):
		var basis := Basis(Vector3.UP, rng.randf() * TAU)
		basis = basis.scaled(Vector3(1, rng.randf_range(0.6, 1.5), 1))
		mm.set_instance_transform(i, Transform3D(basis,
			Vector3(rng.randf_range(-12, 12), 0.16, rng.randf_range(-10, 7))))
	var mmi := MultiMeshInstance3D.new()
	mmi.multimesh = mm
	mmi.material_override = mat("leaf_hi")
	mmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	world.add_child(mmi)
	load_glb("res://assets/models/house.glb", Vector3(-2.9, 0, -3.0), 1.05, 0.45)
	load_glb("res://assets/models/tree.glb", Vector3(-6.6, 0, -1.2), 1.15, 0.4)
	load_glb("res://assets/models/tree.glb", Vector3(6.8, 0, -0.8), 1.0, 2.1)
	load_glb("res://assets/models/marmor_tree.glb", Vector3(-9.2, 0, -5.5), 1.1)
	load_glb("res://assets/models/python_tree.glb", Vector3(9.0, 0, -6.2), 1.15)
	load_glb("res://assets/models/marmor_well.glb", Vector3(1.7, 0, -1.6), 1.0)
	elyra = load_glb("res://assets/models/elyra.glb", Vector3(-0.4, 0, 2.2), 1.55, 0.75)
	elyra.add_to_group("snap")  # texel-snap moving object

func find_node(root: Node, nm: String) -> Node3D:
	if root.name == nm:
		return root as Node3D
	for c in root.get_children():
		var r := find_node(c, nm)
		if r:
			return r
	return null

func pose(t: float) -> void:
	var swing := SteppedAnimation.swing(t, 7.0, 0.55, 12.0)
	if elyra:
		for nm in ["leg_l", "arm_r"]:
			var n := find_node(elyra, nm)
			if n:
				n.rotation.x = swing
		for nm in ["leg_r", "arm_l"]:
			var n := find_node(elyra, nm)
			if n:
				n.rotation.x = -swing
	var st := stepped.time(t)
	for i in range(sway_nodes.size()):
		(sway_nodes[i] as Node3D).rotation.z = sin(st * 2.2 + float(i) * 1.7) * 0.022

func _capture() -> void:
	for frame in range(50):
		pose(frame / 30.0)
		await get_tree().process_frame
	await RenderingServer.frame_post_draw
	await RenderingServer.frame_post_draw
	# Draws: median of settled frames (shadow pass included; Xvfb, NOT POCO).
	var draws: Array = []
	var prims: Array = []
	for i in range(10):
		await RenderingServer.frame_post_draw
		draws.append(int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)))
		prims.append(int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)))
	draws.sort(); prims.sort()
	print("METRICS mode=", mode, " street=", int(street_dir != ""),
		" draws_median=", draws[5], " draws_max=", draws[-1],
		" prims_median=", prims[5],
		" nodes=", int(Performance.get_monitor(Performance.OBJECT_NODE_COUNT)))
	# Root capture so daynight LUT (CanvasLayer) is in the still; downscale 640.
	var img := get_viewport().get_texture().get_image()
	img.resize(INTERNAL.x, INTERNAL.y, Image.INTERPOLATE_NEAREST)
	print("STILL size=", img.get_size(), " err=", img.save_png(out_path), " out=", out_path)

func _build_lut() -> void:
	var layer := CanvasLayer.new(); layer.layer = 5
	var rect := ColorRect.new()
	rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	var lut := ShaderMaterial.new()
	lut.shader = load("res://shaders/daynight_lut.gdshader")
	rect.material = lut
	layer.add_child(rect); add_child(layer)
	dn.lut_material = lut
	dn.set_day_factor({"day": 1.0, "dusk": 0.5, "night": 0.0}[mode])
