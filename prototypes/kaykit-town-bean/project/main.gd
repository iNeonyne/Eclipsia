extends Node3D
# + MC bean placeholder with touch joystick / WASD control, camera follows.
var bean: Node3D
var cam: Camera3D
var joy_origin := Vector2.ZERO
var joy_vec := Vector2.ZERO
var joy_active := false
var joy_base: Panel
var joy_knob: Panel
var walk_t := 0.0
# KayKit town on NATURAL code terrain (no hex tiles), Godot 4.8 iso ortho 960x540.
# Heightmap mesh + vertex-colour paint: rolling grass, winding river, dirt street/plaza.
# Buildings/props/trees = KayKit Medieval Hexagon pack models only (CC0), free placement.

# [file, x, z, rot_y_deg, scale, dy]
const ITEMS := [
	["trees_B_large.gltf", -14.5, -10.5, 20.0, 2.6, 0.0],
	["trees_A_large.gltf", 13.5, -10.0, -25.0, 2.5, 0.0],
	["trees_A_medium.gltf", -8.5, -10.5, 0.0, 2.4, 0.0],
	["trees_B_medium.gltf", 8.0, -10.8, 40.0, 2.4, 0.0],
	["building_castle_blue.gltf", -10.5, -6.9, 8.0, 1.55, 0.0],
	["building_church_red.gltf", 8.8, -6.6, -6.0, 2.3, 0.0],
	["building_windmill_yellow.gltf", -14.0, -5.0, 30.0, 2.0, 0.0],
	["building_tower_B_blue.gltf", 13.0, -4.5, 0.0, 2.0, 0.0],
	["building_home_A_blue.gltf", -8.6, -3.4, 10.0, 2.35, 0.0],
	["building_home_B_red.gltf", -5.6, -3.9, -8.0, 2.4, 0.0],
	["building_market_yellow.gltf", -2.4, -3.6, 4.0, 2.0, 0.0],
	["building_blacksmith_green.gltf", 1.2, -4.0, -4.0, 2.25, 0.0],
	["building_home_B_yellow.gltf", 4.6, -3.7, 12.0, 2.35, 0.0],
	["building_home_A_red.gltf", 7.6, -3.3, -10.0, 2.3, 0.0],
	["building_grain.gltf", 11.0, -3.2, 15.0, 2.1, 0.0],
	["building_well_blue.gltf", 0.0, 0.7, 0.0, 2.45, 0.0],
	["flag_red.gltf", -2.3, -0.6, 0.0, 2.2, 0.0],
	["flag_blue.gltf", 2.3, -0.6, 0.0, 2.2, 0.0],
	["building_stage_A.gltf", -4.2, 3.0, 160.0, 1.9, 0.0],
	["building_home_B_green.gltf", -9.2, 3.4, 172.0, 2.35, 0.0],
	["building_tavern_blue.gltf", -6.0, 3.9, 184.0, 2.15, 0.0],
	["building_market_red.gltf", -2.8, 4.1, 178.0, 1.95, 0.0],
	["building_home_A_yellow.gltf", 1.8, 4.0, 168.0, 2.35, 0.0],
	["building_home_B_blue.gltf", 8.6, 3.6, 190.0, 2.35, 0.0],
	["building_home_A_green.gltf", 11.6, 2.6, 160.0, 2.25, 0.0],
	["building_lumbermill_green.gltf", -12.6, 1.2, 95.0, 2.0, 0.48],
	["building_archeryrange_yellow.gltf", 12.8, -0.6, -80.0, 2.0, 0.0],
	["target.gltf", 11.2, 0.9, -80.0, 2.2, 0.0],
	["building_bridge_A.gltf", 5.2, 9.7, 90.0, 2.9, 0.95],
	["building_watermill_blue.gltf", 8.8, 7.4, 205.0, 2.1, 0.75],
	["waterlily_A.gltf", -6.5, 8.2, 20.0, 1.8, 0.0],
	["waterlily_A.gltf", 10.5, 9.6, 60.0, 1.6, 0.0],
	["waterplant_A.gltf", -2.5, 9.4, 0.0, 1.8, 0.0],
	["rock_single_C.gltf", -10.0, 9.8, 30.0, 1.6, 0.0],
	["barrel.gltf", -4.4, -1.6, 0.0, 2.4, 0.0],
	["crate_A_big.gltf", -3.8, -1.7, 25.0, 2.2, 0.0],
	["sack.gltf", 2.9, -1.9, 0.0, 2.4, 0.0],
	["wheelbarrow.gltf", 6.4, 1.9, -35.0, 2.2, 0.0],
	["resource_lumber.gltf", -11.4, 3.4, 10.0, 2.0, 0.0],
	["crate_A_small.gltf", 4.1, 5.6, 15.0, 2.2, 0.0],
	["barrel.gltf", 4.8, 5.9, 0.0, 2.4, 0.0],
	["weaponrack.gltf", 2.6, -2.2, 0.0, 2.2, 0.0],
	["tent.gltf", -13.2, -2.4, 40.0, 2.1, 0.0],
	["fence_wood_straight.gltf", -7.8, 5.6, 88.0, 2.0, 0.0],
	["fence_wood_straight.gltf", -5.9, 5.7, 92.0, 2.0, 0.0],
	["fence_wood_straight_gate.gltf", -4.0, 5.6, 90.0, 2.0, 0.0],
	["fence_wood_straight.gltf", 9.8, 5.4, 85.0, 2.0, 0.0],
	["trees_A_large.gltf", -13.6, -8.6, 40.0, 2.3, 0.0],
	["trees_B_large.gltf", 15.0, -8.0, 0.0, 2.3, 0.0],
	["trees_A_medium.gltf", -12.2, -4.6, 70.0, 2.2, 0.0],
	["trees_B_medium.gltf", 14.6, 1.8, 20.0, 2.2, 0.0],
	["trees_A_small.gltf", -15.2, 3.8, 0.0, 2.2, 0.0],
	["trees_B_medium.gltf", -14.8, 6.2, 110.0, 2.0, 0.0],
	["tree_single_A.gltf", -7.0, -2.0, 0.0, 2.1, 0.0],
	["tree_single_B.gltf", 6.2, -2.1, 50.0, 2.0, 0.0],
	["tree_single_A.gltf", -10.8, 5.2, 80.0, 2.0, 0.0],
	["tree_single_B.gltf", 10.4, -1.8, 0.0, 2.1, 0.0],
	["tree_single_A.gltf", 3.4, 6.3, 30.0, 1.9, 0.0],
	["tree_single_B.gltf", -4.9, 6.5, 0.0, 1.9, 0.0],
	["trees_A_medium.gltf", 15.4, 6.0, 15.0, 2.1, 0.0],
	["rock_single_A.gltf", -13.8, 8.6, 0.0, 1.7, 0.0],
	["resource_stone.gltf", 12.6, 6.6, 20.0, 2.0, 0.0],
	["Knight.glb", -1.6, 2.4, 35.0, 0.55, 0.0],
	["Mage.glb", 1.7, 2.0, -25.0, 0.55, 0.0],
	["Rogue_Hooded.glb", 5.2, 9.7, 180.0, 0.55, 1.55],
]

func river_z(x: float) -> float:
	return 8.9 + 1.1 * sin(x * 0.16)

func path_z(x: float) -> float:
	return 0.7 + 0.65 * sin(x * 0.22)

func ground_h(x: float, z: float) -> float:
	var h := 0.38 + 0.42 * sin(x * 0.21 + 1.3) * cos(z * 0.27) + 0.22 * sin(x * 0.45) * sin(z * 0.5 + 2.0)
	if z < -9.0:
		h += (-z - 9.0) * 0.30
	var e := Vector2(x / 14.5, (z + 0.5) / 8.5).length()
	var flat := smoothstep(1.15, 0.55, e)
	h = lerpf(h, 0.38, flat * 0.92)
	var d := absf(z - river_z(x))
	h -= 1.35 * exp(-pow(d / 1.8, 2.0))
	return h

func ground_colour(x: float, z: float, h: float) -> Color:
	var n: float = fposmod(sin(x * 12.9898 + z * 78.233) * 43758.5453, 1.0)
	var grass := Color(0.29, 0.49, 0.29).lerp(Color(0.37, 0.56, 0.32), n)
	if n > 0.93:
		grass = Color(0.48, 0.62, 0.36)
	var c := grass
	var dirt := Color(0.67, 0.52, 0.35).lerp(Color(0.73, 0.58, 0.40), n)
	if absf(z - path_z(x)) < 1.25 and absf(x) < 13.5:
		c = dirt
	if Vector2(x, z - 0.7).length() < 2.9:
		c = dirt
	if absf(x - 5.2) < 1.05 and z > 0.4 and z < river_z(x) + 0.4:
		c = dirt
	if absf(x + 10.5) < 0.9 and z > -7.5 and z < 0.7:
		c = dirt
	var d := absf(z - river_z(x))
	if d < 2.6:
		c = c.lerp(Color(0.76, 0.67, 0.47), smoothstep(2.6, 1.5, d))
	if h < -0.30:
		c = Color(0.45, 0.58, 0.52)
	if h > 1.6:
		c = c.lerp(Color(0.56, 0.58, 0.50), smoothstep(1.6, 3.2, h))
	return c

func _ready() -> void:
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.72, 0.84, 0.88)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.72, 0.76, 0.92)
	e.ambient_light_energy = 0.42
	e.fog_enabled = true
	e.fog_light_color = Color(0.76, 0.85, 0.88)
	e.fog_density = 0.0025
	env.environment = e
	add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-52, -38, 0)
	sun.light_color = Color(1.0, 0.93, 0.80)
	sun.light_energy = 1.02
	sun.shadow_enabled = true
	sun.shadow_opacity = 0.8
	sun.directional_shadow_max_distance = 80.0
	add_child(sun)

	var tris := build_terrain()
	var water := MeshInstance3D.new()
	var wp := PlaneMesh.new()
	wp.size = Vector2(48, 40)
	water.mesh = wp
	var wm := StandardMaterial3D.new()
	wm.albedo_color = Color(0.13, 0.43, 0.48, 0.94)
	wm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	wm.roughness = 0.25
	water.material_override = wm
	water.position = Vector3(0, -0.32, 0)
	add_child(water)

	var count := 0
	for it in ITEMS:
		var x: float = it[1]
		var z: float = it[2]
		var y: float = ground_h(x, z) + it[5]
		if it[0].begins_with("water"):
			y = -0.30
		tris += place(it[0], Vector3(x, y, z), it[3], it[4])
		count += 1
	tris += place("cloud_big.gltf", Vector3(-9, 8.5, -13), 15.0, 1.6)
	tris += place("cloud_small.gltf", Vector3(6, 9.2, -15), -10.0, 1.7)
	count += 2
	print("ITEMS ", count, " TRIS ", tris)

	build_bean()
	build_hud()
	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 15.5
	add_child(cam)
	cam.current = true
	update_cam(1.0)
	if OS.get_cmdline_user_args().size() > 0:
		if OS.get_cmdline_user_args().size() > 1 and OS.get_cmdline_user_args()[1] == "move":
			joy_vec = Vector2(0.8, -0.6)
			for i in 90:
				await get_tree().process_frame
			joy_vec = Vector2.ZERO
			print("BEAN_MOVED_TO ", bean.position)
		await get_tree().process_frame
		await get_tree().process_frame
		await RenderingServer.frame_post_draw
		var img := get_viewport().get_texture().get_image()
		img.save_png(OS.get_cmdline_user_args()[0])
		print("SHOT ", img.get_size(), " DRAWS ", Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
		get_tree().quit()

func mat(c: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.roughness = 0.85
	return m

func part(mesh: Mesh, c: Color, pos: Vector3, scl := Vector3.ONE, rot := Vector3.ZERO) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	mi.material_override = mat(c)
	mi.position = pos
	mi.scale = scl
	mi.rotation_degrees = rot
	bean.add_child(mi)
	return mi

func build_bean() -> void:
	bean = Node3D.new()
	bean.position = Vector3(0.0, ground_h(0.0, 3.2), 3.2)
	bean.scale = Vector3.ONE * 1.35
	add_child(bean)
	var body := CapsuleMesh.new()
	body.radius = 0.34
	body.height = 1.15
	part(body, Color(0.16, 0.13, 0.24), Vector3(0, 0.62, 0))
	var head := SphereMesh.new()
	head.radius = 0.30
	head.height = 0.60
	part(head, Color(0.98, 0.85, 0.72), Vector3(0, 1.42, 0))
	part(head, Color(0.82, 0.78, 0.95), Vector3(0, 1.56, -0.07), Vector3(1.12, 0.82, 1.12))
	var scarf := TorusMesh.new()
	scarf.inner_radius = 0.20
	scarf.outer_radius = 0.36
	part(scarf, Color(0.42, 0.20, 0.62), Vector3(0, 1.18, 0), Vector3.ONE, Vector3(90, 0, 0))
	var halo := TorusMesh.new()
	halo.inner_radius = 0.30
	halo.outer_radius = 0.38
	part(halo, Color(0.95, 0.72, 0.25), Vector3(0, 1.92, 0), Vector3.ONE, Vector3(78, 0, 12))
	var cape := BoxMesh.new()
	cape.size = Vector3(0.62, 1.05, 0.08)
	part(cape, Color(0.55, 0.16, 0.45), Vector3(0, 0.72, -0.34), Vector3.ONE, Vector3(10, 0, 0))
	var shadow := CylinderMesh.new()
	shadow.top_radius = 0.42
	shadow.bottom_radius = 0.42
	shadow.height = 0.03
	var sh := part(shadow, Color(0.10, 0.16, 0.18, 0.45), Vector3(0, 0.03, 0))
	(sh.material_override as StandardMaterial3D).transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	sh.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func build_hud() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var label := Label.new()
	label.text = "Drag left side / WASD to walk"
	label.position = Vector2(18, 12)
	label.add_theme_font_size_override("font_size", 26)
	label.add_theme_color_override("font_color", Color.WHITE)
	label.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.7))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	layer.add_child(label)
	joy_base = Panel.new()
	joy_base.size = Vector2(150, 150)
	joy_base.visible = false
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(1, 1, 1, 0.16)
	sb.set_corner_radius_all(75)
	joy_base.add_theme_stylebox_override("panel", sb)
	layer.add_child(joy_base)
	joy_knob = Panel.new()
	joy_knob.size = Vector2(64, 64)
	joy_knob.visible = false
	var sk := StyleBoxFlat.new()
	sk.bg_color = Color(1, 1, 1, 0.45)
	sk.set_corner_radius_all(32)
	joy_knob.add_theme_stylebox_override("panel", sk)
	layer.add_child(joy_knob)

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and t.position.x < get_viewport().get_visible_rect().size.x * 0.55:
			joy_active = true
			joy_origin = t.position
			joy_vec = Vector2.ZERO
			joy_base.position = joy_origin - Vector2(75, 75)
			joy_knob.position = joy_origin - Vector2(32, 32)
			joy_base.visible = true
			joy_knob.visible = true
		elif not t.pressed:
			joy_active = false
			joy_vec = Vector2.ZERO
			joy_base.visible = false
			joy_knob.visible = false
	elif event is InputEventScreenDrag and joy_active:
		var d := event as InputEventScreenDrag
		var off: Vector2 = (d.position - joy_origin).limit_length(70.0)
		joy_vec = off / 70.0
		joy_knob.position = joy_origin + off - Vector2(32, 32)

func _process(delta: float) -> void:
	if bean == null or cam == null:
		return
	var input := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if Input.is_key_pressed(KEY_A): input.x -= 1.0
	if Input.is_key_pressed(KEY_D): input.x += 1.0
	if Input.is_key_pressed(KEY_W): input.y -= 1.0
	if Input.is_key_pressed(KEY_S): input.y += 1.0
	input = input.limit_length(1.0)
	if joy_vec.length() > 0.12:
		input = joy_vec
	if input.length() > 0.05:
		var world := Vector3(input.x + input.y, 0, -input.x + input.y).normalized()
		var next: Vector3 = bean.position + world * 4.2 * delta
		next.x = clampf(next.x, -16.0, 16.0)
		next.z = clampf(next.z, -11.0, 12.5)
		# river blocks except bridge lane
		if next.z > river_z(next.x) - 1.7 and absf(next.x - 5.2) > 1.0 and bean.position.z <= river_z(bean.position.x) - 1.7:
			next.z = bean.position.z
		for it in ITEMS:
			if String(it[0]).begins_with("building_"):
				var c := Vector2(it[1], it[2])
				var d: Vector2 = Vector2(next.x, next.z) - c
				if d.length() < 1.45 and d.length() > 0.001:
					var pushed: Vector2 = c + d.normalized() * 1.45
					next.x = pushed.x
					next.z = pushed.y
		bean.position = next
		bean.rotation.y = lerp_angle(bean.rotation.y, atan2(world.x, world.z), 0.25)
		walk_t += delta * 10.0
		bean.position.y = ground_h(bean.position.x, bean.position.z) + absf(sin(walk_t)) * 0.07
	else:
		bean.position.y = ground_h(bean.position.x, bean.position.z)
	update_cam(delta)

func update_cam(delta: float) -> void:
	var target: Vector3 = bean.position + Vector3(17, 16.5, 17)
	cam.position = cam.position.lerp(target, clampf(delta * 5.0, 0.0, 1.0)) if cam.position != Vector3.ZERO else target
	cam.look_at(bean.position + Vector3(0, 0.4, 0), Vector3.UP)

func build_terrain() -> int:
	var nx := 140
	var nz := 104
	var sx := 48.0
	var sz := 36.0
	var verts := PackedVector3Array()
	var cols := PackedColorArray()
	var idx := PackedInt32Array()
	for j in nz + 1:
		for i in nx + 1:
			var x := -sx / 2.0 + sx * float(i) / nx
			var z := -sz / 2.0 + sz * float(j) / nz
			var h := ground_h(x, z)
			verts.append(Vector3(x, h, z))
			cols.append(ground_colour(x, z, h))
	for j in nz:
		for i in nx:
			var a := j * (nx + 1) + i
			var b := a + 1
			var c := a + nx + 1
			var d := c + 1
			idx.append_array([a, b, c, b, d, c])
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_COLOR] = cols
	arrays[Mesh.ARRAY_INDEX] = idx
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	var st := SurfaceTool.new()
	st.create_from(mesh, 0)
	st.generate_normals()
	var mi := MeshInstance3D.new()
	mi.mesh = st.commit()
	var mat := StandardMaterial3D.new()
	mat.vertex_color_use_as_albedo = true
	mat.roughness = 1.0
	mi.material_override = mat
	add_child(mi)
	return idx.size() / 3

func place(file: String, pos: Vector3, rot_y: float, scl: float) -> int:
	var ps: PackedScene = load("res://models/" + file)
	if ps == null:
		push_error("load fail " + file)
		return 0
	var inst: Node3D = ps.instantiate()
	inst.position = pos
	inst.rotation_degrees.y = rot_y
	inst.scale = Vector3.ONE * scl
	add_child(inst)
	var tris := 0
	for n in inst.find_children("*", "MeshInstance3D", true, false):
		var mi := n as MeshInstance3D
		if mi.mesh:
			for s in mi.mesh.get_surface_count():
				var arr := mi.mesh.surface_get_arrays(s)
				var index: PackedInt32Array = arr[Mesh.ARRAY_INDEX]
				tris += (index.size() / 3) if index.size() > 0 else (arr[Mesh.ARRAY_VERTEX].size() / 3)
	return tris
