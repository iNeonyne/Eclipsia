class_name HookRouteB
extends Node3D
## Lane B route, integrated final — Chapter 1 Hook environment route (candidate only).
## Chapel interior spawn -> yard/fight arena -> ford -> curved street ->
## Briarford entry gate (exit), Market Green + Alba's Hearth anchors beyond.
## Hybrid routing: Marmor hero house/tree, code rock/lamp/path/ground.
## Iso ortho 35/45. NOT locked/passed; POCO NOT RUN; final art 0.

const SPAWN := Vector3(-27.0, 1.2, 2.0)
const ARENA := Vector3(-16.0, 0.6, 3.0)
const EXIT := Vector3(23.0, 0.48, -3.0)
const WAYPOINTS: Array[Vector3] = [
	Vector3(-23.5, 1.2, 1.0), Vector3(-20.6, 0.84, 1.0),
	Vector3(-19.0, 0.6, 1.6), ARENA, Vector3(-11.0, 0.6, 4.5),
	Vector3(-7.2, 0.6, 5.0), Vector3(-4.0, 0.25, 5.0),
	Vector3(-0.8, 0.0, 5.0), Vector3(5.0, 0.0, 3.5),
	Vector3(11.0, 0.0, 0.5), Vector3(16.5, 0.0, -2.0),
	Vector3(19.2, 0.24, -2.7), EXIT]
const PATH: Array[Vector2] = [
	Vector2(-20.6, 1.0), Vector2(-18.0, 2.2), Vector2(-14.0, 3.8),
	Vector2(-10.0, 4.7), Vector2(-6.0, 5.0), Vector2(-2.0, 5.0),
	Vector2(2.0, 4.6), Vector2(6.0, 3.2), Vector2(10.0, 1.0),
	Vector2(14.0, -1.2), Vector2(18.0, -2.5), Vector2(23.0, -3.0),
	Vector2(28.0, -4.5)]

var colliders: Array = [] # [Vector3 pos, Vector3 size, String tag]
var props: Array = [] # [String name, Vector3 base]
var pools: Array[MeshInstance3D] = []
var contacts: Array[MeshInstance3D] = []
var labels: Array[Label3D] = []
var env_res: Environment
var sun: DirectionalLight3D
var cam: Camera3D
var proxy: CharacterBody3D
var rng := RandomNumberGenerator.new()

func ground_h(x: float, z: float) -> float:
	if x >= -30.5 and x <= -21.8 and z >= -4.5 and z <= 6.5: return 1.2
	if x < -6.0: return 0.6
	if x < -2.0: return 0.25 if (z >= 3.3 and z <= 6.7) else -0.4
	if x >= 20.0: return 0.48
	if x >= 18.4: return 0.24
	return 0.0

func _mat(col: String, alpha := 1.0, emis := 0.0) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	var c := Color(col); c.a = alpha
	m.albedo_color = c; m.roughness = 1.0
	m.specular_mode = BaseMaterial3D.SPECULAR_DISABLED
	if alpha < 1.0: m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	if emis > 0.0:
		m.emission_enabled = true; m.emission = Color(col)
		m.emission_energy_multiplier = emis
	return m

func _box(parent: Node, pos: Vector3, size: Vector3, col: String,
		ry := 0.0, alpha := 1.0, emis := 0.0, collide := false, tag := "") -> MeshInstance3D:
	var mi := MeshInstance3D.new(); var b := BoxMesh.new()
	b.size = size; b.material = _mat(col, alpha, emis); mi.mesh = b
	mi.position = pos; mi.rotation.y = ry; parent.add_child(mi)
	if collide: _collide(pos, size, tag if tag != "" else "box")
	return mi

func _cyl(parent: Node, pos: Vector3, r: float, h: float, col: String,
		alpha := 1.0, emis := 0.0) -> MeshInstance3D:
	var mi := MeshInstance3D.new(); var b := CylinderMesh.new()
	b.top_radius = r; b.bottom_radius = r; b.height = h; b.radial_segments = 20
	b.material = _mat(col, alpha, emis); mi.mesh = b; mi.position = pos
	parent.add_child(mi); return mi

func _collide(pos: Vector3, size: Vector3, tag: String) -> void:
	var sb := StaticBody3D.new(); sb.name = "Col_" + tag
	var cs := CollisionShape3D.new(); var bs := BoxShape3D.new()
	bs.size = size; cs.shape = bs; sb.position = pos
	sb.add_child(cs); $Collision.add_child(sb)
	colliders.append([pos, size, tag])

var _grad_tex: GradientTexture2D
func _disc(parent: Node, pos: Vector3, r: float, col: String, alpha: float,
		squash := 0.8) -> MeshInstance3D:
	if _grad_tex == null:
		var g := Gradient.new()
		g.set_color(0, Color(1, 1, 1, 1)); g.set_color(1, Color(1, 1, 1, 0))
		g.add_point(0.55, Color(1, 1, 1, 0.45))
		_grad_tex = GradientTexture2D.new(); _grad_tex.gradient = g
		_grad_tex.fill = GradientTexture2D.FILL_RADIAL
		_grad_tex.fill_from = Vector2(0.5, 0.5); _grad_tex.fill_to = Vector2(1.0, 0.5)
		_grad_tex.width = 128; _grad_tex.height = 128
	var mi := MeshInstance3D.new(); var q := QuadMesh.new()
	q.size = Vector2(r * 2.0, r * 2.0 * squash); q.orientation = PlaneMesh.FACE_Y
	mi.mesh = q; mi.position = pos
	var m := StandardMaterial3D.new()
	var c := Color(col); c.a = alpha
	m.albedo_color = c; m.albedo_texture = _grad_tex
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.no_depth_test = false
	mi.material_override = m; parent.add_child(mi); return mi

func _contact(pos: Vector3, r: float) -> void:
	contacts.append(_disc($Ground, pos + Vector3(0, 0.06, 0), r, "#10160f", 0.42))

func _pool(pos: Vector3, r: float) -> void:
	pools.append(_disc($Ground, pos + Vector3(0, 0.09, 0), r, "#ffb85e", 0.38))

func _label(text: String, pos: Vector3) -> void:
	var l := Label3D.new(); l.text = text; l.position = pos
	l.font_size = 96; l.pixel_size = 0.008; l.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	l.modulate = Color("#fff2d8"); l.outline_size = 12
	l.outline_modulate = Color(0, 0, 0, 0.75); l.visible = false
	$Markers.add_child(l); labels.append(l)

func _glow_boost(node: Node, energy: float) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		for i in mi.mesh.get_surface_count():
			var m: Material = mi.mesh.surface_get_material(i)
			if m is StandardMaterial3D and ("lit" in m.resource_name or "glow" in m.resource_name):
				var d := (m as StandardMaterial3D).duplicate() as StandardMaterial3D
				d.emission_enabled = true; d.emission = Color("#ffb85e")
				d.emission_energy_multiplier = energy
				mi.set_surface_override_material(i, d)
	for ch in node.get_children(): _glow_boost(ch, energy)

func _place(file: String, name_: String, pos: Vector3, ry: float, sc: float,
		ground_y: float, col_size: Vector3) -> void:
	var inst: Node3D = (load("res://assets/" + file) as PackedScene).instantiate()
	inst.name = name_; inst.position = pos; inst.rotation.y = ry
	inst.scale = Vector3.ONE * sc; $Props.add_child(inst)
	_glow_boost(inst, 0.7) # amber balance: below hybrid test's 0.85/1.15
	props.append([name_, Vector3(pos.x, ground_y, pos.z)])
	_contact(Vector3(pos.x, ground_y, pos.z), col_size.x * 0.62)
	if col_size != Vector3.ZERO:
		_collide(Vector3(pos.x, ground_y + col_size.y * 0.5, pos.z), col_size, name_)

func _lamp(pos: Vector3) -> void: # code lamp, gooseneck arm (Hybrid routing)
	var g := Node3D.new(); g.name = "Lamp"; g.position = pos; $Props.add_child(g)
	_cyl(g, Vector3(0, 1.5, 0), 0.07, 3.0, "#2e2a30")
	_box(g, Vector3(0.28, 3.02, 0), Vector3(0.72, 0.09, 0.09), "#2e2a30") # arm
	_box(g, Vector3(0.58, 2.72, 0), Vector3(0.34, 0.42, 0.34), "#ffca7a", 0, 1, 0.9)
	_box(g, Vector3(0.58, 3.0, 0), Vector3(0.5, 0.1, 0.5), "#4a3220")
	_pool(pos + Vector3(0.58, 0, 0), 2.1); _contact(pos, 0.42)
	props.append(["lamp", pos])
	_collide(pos + Vector3(0, 1.5, 0), Vector3(0.35, 3.0, 0.35), "lamp")

func _multimesh(mesh: Mesh, transforms: Array[Transform3D],
		colors: Array[Color]) -> void:
	if transforms.is_empty(): return
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.use_colors = true; mm.mesh = mesh; mm.instance_count = transforms.size()
	for i in transforms.size():
		mm.set_instance_transform(i, transforms[i]); mm.set_instance_color(i, colors[i])
	var mmi := MultiMeshInstance3D.new(); mmi.multimesh = mm
	var m := StandardMaterial3D.new(); m.vertex_color_use_as_albedo = true
	m.roughness = 1.0; m.specular_mode = BaseMaterial3D.SPECULAR_DISABLED
	mmi.material_override = m; $Ground.add_child(mmi)

func _path_dist(p: Vector2) -> float:
	var best := 1e9
	for i in PATH.size() - 1:
		var a := PATH[i]; var b := PATH[i + 1]
		var t := clampf((p - a).dot(b - a) / (b - a).length_squared(), 0.0, 1.0)
		best = minf(best, p.distance_to(a + (b - a) * t))
	return best

func build() -> void:
	rng.seed = 20261231
	for n in ["Ground", "Chapel", "Props", "Collision", "Markers"]:
		var nd := Node3D.new(); nd.name = n; add_child(nd)
	# --- environment / sun (state set later) ---
	var we := WorldEnvironment.new(); env_res = Environment.new()
	env_res.background_mode = Environment.BG_COLOR
	env_res.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env_res.adjustment_enabled = true
	env_res.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	env_res.fog_enabled = true; env_res.fog_density = 0.0016
	we.environment = env_res; add_child(we)
	sun = DirectionalLight3D.new(); sun.shadow_enabled = false
	sun.rotation_degrees = Vector3(-38, -52, 0); add_child(sun)

	# --- ground slabs + collision (one height truth: ground_h) ---
	_box($Ground, Vector3(-19, 0.3, 0), Vector3(26, 0.6, 30), "#5f7c42") # west yard 0.6
	_collide(Vector3(-19, 0.3, 0), Vector3(26, 0.6, 30), "ground_west")
	_box($Ground, Vector3(12, -0.3, 0), Vector3(28, 0.6, 30), "#68844a") # east 0.0
	_collide(Vector3(12, -0.3, 0), Vector3(28, 0.6, 30), "ground_east")
	_box($Ground, Vector3(28, 0.24, -4), Vector3(16, 0.48, 22), "#708c4e") # town terrace x>=20
	_collide(Vector3(28, 0.24, -4), Vector3(16, 0.48, 22), "ground_town")
	for i in 3: # gate stairs, riser 0.16 each (<=0.24 spec)
		var top := 0.16 * (i + 1)
		_box($Ground, Vector3(17.9 + i * 0.75, top - 0.08, -2.7),
			Vector3(0.8, 0.16, 4.4), "#8a7a5c")
		pass # visual treads only; ramp collider below (Godot has no step-up)
	var ramp := StaticBody3D.new(); ramp.name = "Col_gate_ramp"
	var rcs := CollisionShape3D.new(); var rbs := BoxShape3D.new()
	rbs.size = Vector3(2.9, 0.16, 4.4); rcs.shape = rbs
	ramp.position = Vector3(18.65, 0.14, -2.7)
	ramp.rotation.z = atan2(0.48, 2.25); ramp.add_child(rcs)
	$Collision.add_child(ramp)
	colliders.append([ramp.position, Vector3(2.9, 0.5, 4.4), "gate_ramp"])
	# river + ford
	_box($Ground, Vector3(-4, -0.32, 0), Vector3(4, 0.2, 30), "#2e5e74", 0, 0.92)
	for i in 7: # foam streaks (fake water, temporal proof owed)
		_box($Ground, Vector3(-4 + rng.randf_range(-1.4, 1.4), -0.2,
			-13.0 + i * 4.2), Vector3(0.18, 0.03, 2.2), "#bfe0e2", 0, 0.55)
	_box($Ground, Vector3(-4, 0.12, 5), Vector3(4.4, 0.26, 3.4), "#9a8a68") # ford deck 0.25
	_collide(Vector3(-4, 0.12, 5), Vector3(4.4, 0.26, 3.4), "ford_deck")
	for i in 5: # stepping stones on deck
		_cyl($Ground, Vector3(-5.6 + i * 0.85, 0.28, 5 + sin(i * 1.7) * 0.7),
			0.42, 0.08, "#b8a888")
	_collide(Vector3(-4, 1.0, -4.6), Vector3(4.2, 2.4, 16.4), "river_north_block")
	_collide(Vector3(-4, 1.0, 11.2), Vector3(4.2, 2.4, 7.6), "river_south_block")
	for sx in [-6.3, -1.7]: # ford posts + rope-height rails visual
		for sz in [3.5, 6.5]:
			_cyl($Props, Vector3(sx, ground_h(sx, sz) + 0.55, sz), 0.09, 1.1, "#4a3220")

	# --- ground density (Hybrid v2): colour patches + scatter, off path/arena ---
	var patch_t: Array[Transform3D] = []; var patch_c: Array[Color] = []
	var greens := ["#617e45", "#66834a", "#6a884c", "#5e7a43", "#708c4e"]
	for i in 420:
		var x := rng.randf_range(-31, 34); var z := rng.randf_range(-14, 14)
		if x > -6.2 and x < -1.8: continue
		if x > 20.0 and z > 6.5: continue
		if x < -21.5 and z > -5 and z < 7: continue # chapel
		var s := rng.randf_range(0.45, 1.15)
		patch_t.append(Transform3D(Basis(Vector3.UP, rng.randf() * 3.14)
			.scaled(Vector3(s, 1, s * rng.randf_range(0.6, 1.0))),
			Vector3(x, ground_h(x, z) + 0.03, z)))
		patch_c.append(Color(greens[i % greens.size()]))
	var patch_mesh := BoxMesh.new(); patch_mesh.size = Vector3(1, 0.05, 1)
	_multimesh(patch_mesh, patch_t, patch_c)
	var tuft_t: Array[Transform3D] = []; var tuft_c: Array[Color] = []
	var stone_t: Array[Transform3D] = []; var stone_c: Array[Color] = []
	var tries := 0
	while tuft_t.size() < 650 and tries < 6000:
		tries += 1
		var x := rng.randf_range(-31, 34); var z := rng.randf_range(-14, 14)
		var p := Vector2(x, z)
		if (x > -6.2 and x < -1.8) or (x < -21.5 and z > -5 and z < 7): continue
		if x > 20.0 and z > 6.5: continue
		if _path_dist(p) < 1.7: continue
		if p.distance_to(Vector2(ARENA.x, ARENA.z)) < 5.4: continue # arena clear
		if p.distance_to(Vector2(33, -7)) < 6.2: continue # Market Green
		var h := rng.randf_range(0.7, 1.5)
		tuft_t.append(Transform3D(Basis(Vector3.UP, rng.randf() * 3.14)
			.scaled(Vector3(1, h, 1)), Vector3(x, ground_h(x, z) + 0.18 * h, z)))
		tuft_c.append(Color(["#4f7034", "#5d8038", "#6b8f42", "#5d8038"][tries % 4]))
	for i in 140:
		var x := rng.randf_range(-30, 33); var z := rng.randf_range(-13, 13)
		if (x > -6.2 and x < -1.8) or _path_dist(Vector2(x, z)) < 1.5: continue
		if Vector2(x, z).distance_to(Vector2(ARENA.x, ARENA.z)) < 5.2: continue
		var s := rng.randf_range(0.12, 0.4)
		stone_t.append(Transform3D(Basis(Vector3.UP, rng.randf() * 3.14)
			.scaled(Vector3(s, s * 0.6, s)), Vector3(x, ground_h(x, z) + s * 0.25, z)))
		stone_c.append(Color(["#8d8578", "#a39a88", "#776f60"][i % 3]))
	var cone := CylinderMesh.new(); cone.top_radius = 0.02
	cone.bottom_radius = 0.17; cone.height = 0.42; cone.radial_segments = 6
	_multimesh(cone, tuft_t, tuft_c)
	var stone := BoxMesh.new(); stone.size = Vector3.ONE
	_multimesh(stone, stone_t, stone_c)
	print("DENSITY patches=", patch_t.size(), " tufts=", tuft_t.size(),
		" stones=", stone_t.size())

	# --- path ribbon (code) following ground_h ---
	for i in PATH.size() - 1:
		var a := PATH[i]; var b := PATH[i + 1]; var mid := (a + b) * 0.5
		var d := b - a
		_box($Ground, Vector3(mid.x, ground_h(mid.x, mid.y) + 0.05, mid.y),
			Vector3(2.0, 0.07, d.length() + 0.4), "#8f7350", atan2(d.x, d.y))
	# Market Green anchor
	_cyl($Ground, Vector3(33, 0.52, -7), 5.6, 0.08, "#7a9856")
	for i in 5: # stall silhouettes round green (anchor only, not town build)
		var a := i * TAU / 5.0 + 0.4
		var sp := Vector3(33 + cos(a) * 6.4, 0.48, -7 + sin(a) * 6.4)
		_box($Props, sp + Vector3(0, 0.8, 0), Vector3(1.8, 1.6, 1.2), "#6b4a2e", -a)
		_box($Props, sp + Vector3(0, 1.85, 0), Vector3(2.1, 0.18, 1.5),
			["#a8433a", "#c9a86a", "#5d7a8a"][i % 3], -a)
		props.append(["stall", sp]); _contact(sp, 1.1)

	build_chapel()
	# --- Hybrid candidate props (existing files, local GLBs only) ---
	_place("tree_marmor.glb", "TreeChapel", Vector3(-18.5, 1.05, -3.5), 0.4, 0.8, 0.6, Vector3(0.9, 2.2, 0.9))
	_place("tree_marmor.glb", "TreeFord", Vector3(1.5, 0.45, 9.0), 1.2, 0.72, 0.0, Vector3(0.9, 2.2, 0.9))
	_place("tree_marmor.glb", "TreeStreet", Vector3(15.5, 0.45, -7.5), 2.1, 0.8, 0.0, Vector3(0.9, 2.2, 0.9))
	_place("house_marmor.glb", "HouseStreetN", Vector3(7.0, 0.08, -4.2), 0.15, 0.5, 0.0, Vector3(4.4, 3.2, 3.8))
	_place("house_marmor.glb", "HouseStreetS", Vector3(13.5, 0.08, 4.6), 3.0, 0.46, 0.0, Vector3(4.2, 3.2, 3.6))
	_place("house_marmor.glb", "AlbasHearthAnchor", Vector3(38.5, 0.56, -12.0), -0.3, 0.62, 0.48, Vector3(5.2, 3.6, 4.4))
	_place("rock_hero.glb", "RockArenaEdge", Vector3(-20.5, 0.71, 7.5), 0.3, 0.6, 0.6, Vector3(1.8, 1.2, 1.4))
	_place("rock_hero.glb", "RockFordN", Vector3(-7.5, 0.71, 2.0), 1.1, 0.5, 0.6, Vector3(1.5, 1.0, 1.2))
	_place("rock_hero.glb", "RockFordS", Vector3(-0.5, 0.11, 8.2), 2.0, 0.55, 0.0, Vector3(1.6, 1.1, 1.3))
	_lamp(Vector3(-11.5, 0.6, 2.6)); _lamp(Vector3(-1.2, 0.0, 7.4))
	_lamp(Vector3(6.0, 0.0, 0.6)); _lamp(Vector3(15.0, 0.0, -4.6))
	_lamp(Vector3(21.6, 0.48, -5.4))
	# Briarford entry gate (exit)
	for gz in [-5.6, -0.4]:
		_box($Props, Vector3(22.6, 0.48 + 1.7, gz), Vector3(0.45, 3.4, 0.45),
			"#4a3220", 0, 1, 0, true, "gate_post")
		_contact(Vector3(22.6, 0.48, gz), 0.55)
	_box($Props, Vector3(22.6, 0.48 + 3.55, -3.0), Vector3(0.4, 0.35, 5.8), "#5d4030")
	_box($Props, Vector3(22.6, 0.48 + 3.0, -3.0), Vector3(0.12, 0.7, 2.2), "#c9a86a")
	props.append(["gate", Vector3(22.6, 0.48, -3.0)])
	# markers: spawn / arena / exit rings
	_disc($Markers, SPAWN + Vector3(0, 0.08, 0), 0.75, "#7fd4ff", 0.5)
	_disc($Markers, ARENA + Vector3(0, 0.07, 0), 4.2, "#ff5040", 0.24)
	_disc($Markers, EXIT + Vector3(0, 0.08, 0), 1.1, "#8aff9a", 0.5)
	_label("CHAPEL spawn", SPAWN + Vector3(0, 3.4, 0))
	_label("FIGHT ARENA clear r4.2", ARENA + Vector3(0, 2.6, 0))
	_label("FORD", Vector3(-4, 2.2, 5))
	_label("BRIARFORD ENTRY exit", EXIT + Vector3(0, 4.4, 0))
	_label("MARKET GREEN", Vector3(33, 3.2, -7))
	_label("ALBA'S HEARTH", Vector3(38.5, 7.6, -12))
	# proxy capsule 1.6m (scale only; no character claim)
	proxy = CharacterBody3D.new(); proxy.name = "ProxyPlayer"
	var cs := CollisionShape3D.new(); var cap := CapsuleShape3D.new()
	cap.radius = 0.35; cap.height = 1.6; cs.shape = cap
	cs.position = Vector3(0, 0.8, 0); proxy.add_child(cs)
	var mi := MeshInstance3D.new(); var cm := CapsuleMesh.new()
	cm.radius = 0.35; cm.height = 1.6; cm.material = _mat("#e8e2f2")
	mi.mesh = cm; mi.position = Vector3(0, 0.8, 0); proxy.add_child(mi)
	proxy.position = SPAWN + Vector3(0, 0.05, 0)
	proxy.floor_snap_length = 0.45; proxy.floor_max_angle = deg_to_rad(50)
	add_child(proxy)
	_contact(SPAWN, 0.45)
	cam = Camera3D.new(); cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	add_child(cam); cam.current = true

func build_chapel() -> void:
	var c := $Chapel
	_box(c, Vector3(-26.15, 0.9, 1), Vector3(8.7, 0.6, 11), "#8d8578") # floor top 1.2
	_collide(Vector3(-26.15, 0.9, 1), Vector3(8.7, 0.6, 11), "chapel_floor")
	for i in 6: # floor tile bands
		_box(c, Vector3(-29.6 + i * 1.4, 1.22, 1), Vector3(0.14, 0.04, 10.4), "#776f60")
	# north + west walls full (back), south + east cutaway low (iso from SE)
	_box(c, Vector3(-26.15, 2.8, -4.3), Vector3(8.7, 3.2, 0.45), "#cbbfa8", 0, 1, 0, true, "chapel_wall_n")
	_box(c, Vector3(-30.3, 2.8, 1), Vector3(0.45, 3.2, 11), "#c2b299", 0, 1, 0, true, "chapel_wall_w")
	_box(c, Vector3(-26.15, 1.65, 6.3), Vector3(8.7, 0.9, 0.45), "#cbbfa8", 0, 1, 0, true, "chapel_wall_s_cut")
	_box(c, Vector3(-22.0, 1.65, 3.9), Vector3(0.45, 0.9, 5.2), "#cbbfa8", 0, 1, 0, true, "chapel_wall_e_cut_s")
	_box(c, Vector3(-22.0, 1.65, -2.4), Vector3(0.45, 0.9, 4.2), "#cbbfa8", 0, 1, 0, true, "chapel_wall_e_cut_n")
	# door gap z 0..1.9 in east wall; lintel + steps down to yard 0.6
	_box(c, Vector3(-22.0, 3.1, 0.95), Vector3(0.5, 0.4, 2.3), "#4a3220")
	for i in 3:
		var top := 1.2 - (i + 1) * 0.2
		_box(c, Vector3(-21.55 + i * 0.55, top - 0.1, 0.95),
			Vector3(0.6, 0.2, 2.0), "#9a8a68")
		_collide(Vector3(-21.55 + i * 0.55, top - 0.1, 0.95),
			Vector3(0.6, 0.2, 2.0), "chapel_step")
	# timber trim, window glow panes (amber, balanced), half-roof north slope
	for wx in [-28.5, -26.15, -23.8]:
		_box(c, Vector3(wx, 3.0, -4.02), Vector3(1.0, 1.7, 0.1), "#ffca7a", 0, 1, 0.65)
		_box(c, Vector3(wx, 3.0, -3.96), Vector3(0.12, 1.7, 0.06), "#4a3220")
	for wz in [-1.5, 2.5]:
		_box(c, Vector3(-30.02, 3.0, wz), Vector3(0.1, 1.7, 1.0), "#ffca7a", 0, 1, 0.65)
	var roof := _box(c, Vector3(-26.15, 5.0, -2.2), Vector3(9.4, 0.22, 5.6), "#8a4038")
	roof.rotation.x = deg_to_rad(-26)
	# altar, pews, candles
	_box(c, Vector3(-28.9, 1.65, 1), Vector3(0.8, 0.9, 2.2), "#776f60", 0, 1, 0, true, "altar")
	_box(c, Vector3(-28.9, 2.16, 1), Vector3(1.0, 0.12, 2.4), "#c9a86a")
	for pz in [-1.6, 3.6]:
		for px in [-26.6, -24.6]:
			_box(c, Vector3(px, 1.48, pz), Vector3(1.6, 0.55, 0.5), "#5d4030",
				0, 1, 0, true, "pew")
			_contact(Vector3(px, 1.2, pz), 0.95)
	_contact(Vector3(-28.6, 1.2, 1), 1.5)
	for cz in [-0.2, 2.2]:
		_cyl(c, Vector3(-28.9, 2.39, cz), 0.07, 0.34, "#fff2d8", 1, 0.8)
	_pool(Vector3(-28.2, 1.2, 1), 2.4)
	# bell post in yard
	_box($Props, Vector3(-20.8, 0.6 + 1.6, -1.8), Vector3(0.32, 3.2, 0.32),
		"#4a3220", 0, 1, 0, true, "bell_post")
	_box($Props, Vector3(-20.8, 0.6 + 3.35, -1.8), Vector3(1.1, 0.24, 0.3), "#4a3220")
	_cyl($Props, Vector3(-20.8, 0.6 + 2.85, -1.8), 0.3, 0.55, "#c9a86a", 1, 0.25)
	_contact(Vector3(-20.8, 0.6, -1.8), 0.55)
	props.append(["chapel", Vector3(-26.15, 1.2, 1)])
	props.append(["bell_post", Vector3(-20.8, 0.6, -1.8)])

func set_state(state: String) -> void:
	if state == "day":
		env_res.background_color = Color("#a8c8d8")
		env_res.ambient_light_color = Color("#b8c4cc"); env_res.ambient_light_energy = 0.55
		env_res.adjustment_saturation = 1.0; env_res.adjustment_contrast = 1.02
		env_res.fog_light_color = Color("#a8c8d8")
		sun.light_color = Color("#fff0d8"); sun.light_energy = 0.95
		for p in pools: (p.material_override as StandardMaterial3D).albedo_color.a = 0.07
	else: # sunset, orange capped (Hybrid v2 amber balance)
		env_res.background_color = Color("#d98a68")
		env_res.ambient_light_color = Color("#7a6a8a"); env_res.ambient_light_energy = 0.58
		env_res.adjustment_saturation = 1.03; env_res.adjustment_contrast = 1.06
		env_res.fog_light_color = Color("#d98a68")
		sun.light_color = Color("#f2b06a"); sun.light_energy = 0.78
		for p in pools: (p.material_override as StandardMaterial3D).albedo_color.a = 0.34

func frame(target: Vector3, size: float) -> void:
	cam.size = size
	var elev := deg_to_rad(35.0); var yaw := deg_to_rad(45.0)
	cam.position = target + Vector3(sin(yaw) * cos(elev), sin(elev),
		cos(yaw) * cos(elev)) * 60.0
	cam.look_at(target, Vector3.UP)


## Integrated zone truth (Lane B coordinates; Lane A zones remapped:
## chapel -46,7.5 -> SPAWN, name/maren -> chapel door/yard,
## hound -37,12 -> ARENA, bucket -> arena edge, ford -30.5,7.5 -> ford deck,
## exit -> EXIT gate). Transform documented in README; B is truth.
const ZONES := {
	"chapel": Vector3(-27.0, 1.2, 2.0), "name": Vector3(-23.5, 1.2, 1.0),
	"maren": Vector3(-19.0, 0.6, 1.6), "hound": Vector3(-16.0, 0.6, 3.0),
	"bucket": Vector3(-13.5, 0.6, 4.2), "ford": Vector3(-4.0, 0.25, 5.0),
	"exit": Vector3(23.0, 0.48, -3.0)}
