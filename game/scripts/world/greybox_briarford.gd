## PROTO greybox only — Briarford (Chapter 1), Playbook 06 Step 4.
## Flat grey / muted-colour primitives built in code. NOT final art, NOT a
## production chunk: no textures, no lighting pass, no camera (sibling owns
## the pitch -35.264 / yaw 45 / ortho 12 camera rig). Layout follows the
## 06 §7.1 proposal skeleton: plaza+well hub, shrine terrace NW (tall, so it
## reads over roofs), orchard rows SW, ford/combat pocket E, curved main
## street S spawn -> plaza -> shrine. Corruption colour stays off the plaza.
@tool
extends Node3D

const C_GROUND := Color(0.42, 0.48, 0.38)
const C_STREET := Color(0.55, 0.50, 0.44)
const C_PLAZA := Color(0.62, 0.58, 0.52)
const C_WALLS: Array[Color] = [
	Color(0.72, 0.68, 0.62), Color(0.66, 0.62, 0.58),
	Color(0.76, 0.70, 0.60), Color(0.60, 0.58, 0.56),
]
const C_ROOF := Color(0.35, 0.30, 0.34)
const C_ROOF_ALT := Color(0.45, 0.32, 0.28)
const C_WOOD := Color(0.45, 0.36, 0.28)
const C_LEAF := Color(0.32, 0.48, 0.30)
const C_LEAF_ALT := Color(0.40, 0.54, 0.32)
const C_INK := Color(0.19, 0.16, 0.12) # D14 heraldry ONLY: warm ink-black banner field (navy = violation); red cross + gold trim
const C_AWNING := Color(0.38, 0.46, 0.40) # ordinary cloth: muted sage, never heraldic ink
## EF6 scale constants (04 EF6, H=1.88 provisional): door
## 1.15-1.35H = 2.16-2.54 m, awning clearance >1.15H, counter
## 0.40-0.45H. Code-side only; model-town GLB doors still need
## asset rescale (pending approval, town-cycle2 evidence).
const FIGURE_H := 1.88
const DOOR_H := 2.35 # 1.25H
const DOOR_W := 0.9 # 0.48H
const AWNING_Y := 2.45 # 1.30H clearance
const COUNTER_H := 0.8 # 0.43H
const C_RED := Color(0.62, 0.16, 0.16)
const C_SHRINE := Color(0.85, 0.88, 0.90)
const C_CRYSTAL := Color(0.75, 0.95, 1.0)
const C_WATER := Color(0.30, 0.48, 0.62)
const C_MARKER := Color(1.0, 0.75, 0.20)

var _mats: Dictionary = {}
var _root: Node3D


func _ready() -> void:
	_build()


func _mat(c: Color, emissive: bool = false) -> StandardMaterial3D:
	var key := str(c) + str(emissive)
	if _mats.has(key):
		return _mats[key]
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.roughness = 1.0
	if emissive:
		m.emission_enabled = true
		m.emission = c
		m.emission_energy_multiplier = 1.6
	_mats[key] = m
	return m


## GROUND-01: procedural ashlar stone for shrine ramp/terrace
## approach (was stark white/flat plaza tint). Generated once,
## nearest-filtered pixel blocks + dark mortar; tint multiplies.
var _stone_mats: Dictionary = {}


func _stone_mat(tint: Color) -> StandardMaterial3D:
	var key := str(tint)
	if _stone_mats.has(key):
		return _stone_mats[key]
	var img := Image.create(128, 128, false, Image.FORMAT_RGB8)
	for y in 128:
		for x in 128:
			var row := y / 32
			var bx := (x + (row % 2) * 32) / 64
			var mortar := y % 32 < 3 or (x + (row % 2) * 32) % 64 < 3
			var h := sin(float(bx * 17 + row * 31) * 12.9898) * 43758.5453
			var v := 0.78 + 0.22 * (h - floorf(h))
			var speck := sin(float(x * 91 + y * 57) * 0.37) * 0.05
			var c := Color(0.42, 0.40, 0.37) if mortar \
					else Color(v, v * 0.97, v * 0.90) + Color(speck, speck, speck)
			img.set_pixel(x, y, c)
	var tex := ImageTexture.create_from_image(img)
	var m := StandardMaterial3D.new()
	m.albedo_texture = tex
	m.albedo_color = tint
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	m.uv1_scale = Vector3(2.0, 2.0, 1.0)
	m.roughness = 1.0
	_stone_mats[key] = m
	return m


func _mesh(parent: Node3D, node_name: String, mesh: Mesh, pos: Vector3,
		c: Color, rot_y: float = 0.0, emissive: bool = false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.name = node_name
	mi.mesh = mesh
	mi.position = pos
	mi.rotation.y = rot_y
	mi.material_override = _mat(c, emissive)
	parent.add_child(mi, true)
	return mi


## ROUTE-01: collision body is a CHILD of its mesh node (identity
## local transform), never a sibling under _root. Main hides +
## de-collides replaced greybox subtrees by node-name prefix; a
## sibling body survived that pass, leaving invisible terrace /
## well / banner-pole collision in the model town (probe
## route01-collision-probe.log). Standalone greybox is unchanged:
## the body inherits the mesh node's exact world transform.
func _collide(mesh_node: MeshInstance3D, shape: Shape3D) -> void:
	var body := StaticBody3D.new()
	body.name = "Collision"
	var cs := CollisionShape3D.new()
	cs.shape = shape
	body.add_child(cs)
	mesh_node.add_child(body)


## Axis-aligned (optionally yawed) box volume; pos is its centre.
func _box(parent: Node3D, node_name: String, pos: Vector3, size: Vector3,
		c: Color, rot_y: float = 0.0, collide: bool = false) -> MeshInstance3D:
	var bm := BoxMesh.new()
	bm.size = size
	var mi := _mesh(parent, node_name, bm, pos, c, rot_y)
	if collide:
		var s := BoxShape3D.new()
		s.size = size
		_collide(mi, s)
	return mi


func _cyl(parent: Node3D, node_name: String, pos: Vector3, radius: float,
		height: float, c: Color, collide: bool = false, top_radius: float = -1.0) -> MeshInstance3D:
	var cm := CylinderMesh.new()
	cm.bottom_radius = radius
	cm.top_radius = radius if top_radius < 0.0 else top_radius
	cm.height = height
	cm.radial_segments = 14
	var mi := _mesh(parent, node_name, cm, pos, c)
	if collide:
		var s := CylinderShape3D.new()
		s.radius = radius
		s.height = height
		_collide(mi, s)
	return mi


func _marker(node_name: String, pos: Vector3, c: Color = C_MARKER) -> Marker3D:
	var mk := Marker3D.new()
	mk.name = node_name
	mk.position = pos
	_root.add_child(mk)
	# Tiny emissive bead + pole so markers are visible in a plain render,
	# not only as editor gizmos. Still proto dressing, not gameplay.
	_cyl(mk, "Pole", Vector3(0, 0.5, 0), 0.04, 1.0, C_WOOD)
	var sm := SphereMesh.new()
	sm.radius = 0.18
	sm.height = 0.36
	_mesh(mk, "Bead", sm, Vector3(0, 1.15, 0), c, 0.0, true)
	return mk


func _house(node_name: String, pos: Vector3, size: Vector3, rot_y: float,
		wall: Color, roof: Color) -> void:
	var h := Node3D.new()
	h.name = node_name
	h.position = pos
	h.rotation.y = rot_y
	_root.add_child(h)
	_box(h, "Walls", Vector3(0, size.y * 0.5, 0), size, wall, 0.0, true)
	# Gabled roof: two sloped slabs meeting at a ridge along local X.
	var roof_h := size.z * 0.42
	var slab_len := sqrt(pow(size.z * 0.5 + 0.35, 2.0) + roof_h * roof_h)
	var ang := atan2(roof_h, size.z * 0.5 + 0.35)
	for side in [-1.0, 1.0]:
		var slab := _box(h, "RoofSlab", Vector3(0, size.y + roof_h * 0.5,
				side * (size.z * 0.25 + 0.08)),
				Vector3(size.x + 0.6, 0.14, slab_len), roof)
		slab.rotation.x = -side * ang
	_box(h, "Door", Vector3(0, DOOR_H * 0.5, size.z * 0.5 + 0.03),
			Vector3(DOOR_W, DOOR_H, 0.08), C_WOOD)
	_box(h, "Chimney", Vector3(size.x * 0.28, size.y + roof_h * 0.75, 0),
			Vector3(0.45, 1.1, 0.45), C_WALLS[3])


func _tree(pos: Vector3, s: float, cone: bool) -> void:
	var t := Node3D.new()
	t.name = "PROTO_Tree"
	t.position = pos
	_root.add_child(t, true)
	_cyl(t, "Trunk", Vector3(0, 0.7 * s, 0), 0.16 * s, 1.4 * s, C_WOOD, true)
	if cone:
		_cyl(t, "CanopyCone", Vector3(0, 2.6 * s, 0), 1.15 * s, 2.8 * s,
				C_LEAF, false, 0.05)
	else:
		var sm := SphereMesh.new()
		sm.radius = 1.25 * s
		sm.height = 2.3 * s
		_mesh(t, "CanopyBall", sm, Vector3(0, 2.5 * s, 0), C_LEAF_ALT)


func _fence_run(a: Vector3, b: Vector3) -> void:
	var f := Node3D.new()
	f.name = "PROTO_Fence"
	_root.add_child(f, true)
	var dir := b - a
	var length := dir.length()
	var yaw := atan2(dir.x, dir.z)
	var posts := maxi(2, int(length / 1.4) + 1)
	for i in posts:
		var p := a + dir * (float(i) / float(posts - 1))
		_box(f, "Post", p + Vector3(0, 0.45, 0), Vector3(0.12, 0.9, 0.12), C_WOOD, yaw)
	for h in [0.35, 0.72]:
		_box(f, "Rail", (a + b) * 0.5 + Vector3(0, h, 0),
				Vector3(0.07, 0.1, length), C_WOOD, yaw, true)


## Flat ribbon of overlapping slabs along a quadratic bezier (curved street).
func _street(a: Vector3, ctrl: Vector3, b: Vector3, width: float) -> void:
	var steps := 16
	var prev := a
	for i in range(1, steps + 1):
		var t := float(i) / float(steps)
		var p := a * pow(1.0 - t, 2.0) + ctrl * (2.0 * (1.0 - t) * t) + b * t * t
		var seg := p - prev
		_box(_root, "PROTO_StreetSeg", (prev + p) * 0.5 + Vector3(0, 0.03, 0),
				Vector3(width, 0.06, seg.length() + width * 0.35), C_STREET,
				atan2(seg.x, seg.z))
		prev = p


## ROUTE-01 authored shrine approach (Playbook 53 §5.3/§5.4:
## visible steps over a smooth ramp collider; 06 §15.1 clear path).
## South lane x=-12.6 is the only collision-free corridor between
## the two cottages flanking the shrine street (occupancy probe
## route01-occupancy-before.log); the old SE steps rose 0.6 m onto
## a 1.2 m terrace with no step-up, so the terrace was unreachable
## on foot. Rise 1.2 m over run 3.6 m = 18.4 deg (53 town-ramp
## 15-25 deg). Node names deliberately avoid Main3D's
## GREYBOX_REPLACED_PREFIXES so the ramp survives in the model
## town; stone palette = candidate dressing, not final art.
## Slab width 1.8 m tucks under both cottage eaves; a true 2.2 m
## clear path needs the flanking cottages moved (briarford_models,
## outside this lane's touch map — escalated in route01.md).
func _shrine_ramp() -> void:
	var cx := -12.6
	var low_z := -4.8
	var top_z := -8.4
	var rise := 1.2
	var run := low_z - top_z
	var ang := atan2(rise, run)
	var length := sqrt(run * run + rise * rise)
	# Ramp slab + collider (one rotated box; body child of mesh).
	var slab := _box(_root, "ROUTE01_ShrineRamp",
			Vector3(cx, rise * 0.5 - 0.14, (low_z + top_z) * 0.5 - 0.05),
			Vector3(1.8, 0.3, length), C_PLAZA, 0.0, true)
	slab.rotation.x = ang
	slab.material_override = _stone_mat(Color(0.56, 0.52, 0.46))
	# Side cheeks / edge trim (visual only, never narrow the path).
	for sx in [-0.99, 0.99]:
		var cheek := _box(_root, "ROUTE01_ShrineRampCheek",
				Vector3(cx + sx, rise * 0.5 + 0.02,
					(low_z + top_z) * 0.5 - 0.05),
				Vector3(0.18, 0.4, length), C_WALLS[3])
		cheek.rotation.x = ang
		cheek.material_override = _stone_mat(Color(0.46, 0.43, 0.38))
	# Visible treads over the ramp collider (53 §5.4).
	for i in 4:
		var tread_top := 0.3 * float(i + 1)
		var tread_z := low_z - run * (float(i) + 0.75) / 4.0
		var tread := _box(_root, "ROUTE01_ShrineTread",
				Vector3(cx, tread_top - 0.06, tread_z),
				Vector3(1.8, 0.12, 0.9), C_PLAZA)
		tread.material_override = _stone_mat(Color(0.62, 0.58, 0.51))
	# Landing pad at terrace height, bridging to the sanctuary
	# point (-12.2, 1.2, -10.6); flush apron at the foot (no lip).
	# Landing top 1.14, not 1.20: shrine model surface at the
	# sanctuary point measures y~1.10, and a 0.10 step-up blocked
	# the return walk (segment probe 1). Wider landing was worse:
	# its west edge hit the flanking cottage (probe 2).
	var landing := _box(_root, "ROUTE01_ShrineLanding",
			Vector3(cx, 1.02, -9.15), Vector3(1.8, 0.24, 1.7),
			C_PLAZA, 0.0, true)
	landing.material_override = _stone_mat(Color(0.56, 0.52, 0.46))
	var apron := _box(_root, "ROUTE01_ShrineApron",
			Vector3(cx, 0.03, low_z + 0.35), Vector3(1.8, 0.06, 0.9),
			C_PLAZA)
	apron.material_override = _stone_mat(Color(0.56, 0.52, 0.46))
	_batch_shrine_ramp()



## Town lane: batch the 9 ROUTE01 ramp boxes into merged stone
## meshes (one per stone tint, <=3 draws, cast_shadow OFF: flat
## ramp cast acne, contact disc in AuthoredDressing grounds it).
## Originals hide; their collision bodies (children) stay live —
## visibility does not disable physics. No placeholder meshes
## remain visible on the main route; geometry/material identical.
func _batch_shrine_ramp() -> void:
	var groups := {} ## material -> {verts,normals,uvs,idx}
	var order: Array = []
	for child in _root.get_children():
		if not (child is MeshInstance3D) \
				or not String(child.name).begins_with("ROUTE01_"):
			continue
		var mi := child as MeshInstance3D
		var mat: Material = mi.material_override
		if mat == null or mi.mesh == null:
			continue
		if not groups.has(mat):
			groups[mat] = {"v": PackedVector3Array(),
					"n": PackedVector3Array(),
					"uv": PackedVector2Array(),
					"i": PackedInt32Array()}
			order.append(mat)
		var g: Dictionary = groups[mat]
		var arrays := mi.mesh.surface_get_arrays(0)
		var verts: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
		var normals: PackedVector3Array = arrays[Mesh.ARRAY_NORMAL]
		var uvs: PackedVector2Array = arrays[Mesh.ARRAY_TEX_UV]
		var index: Variant = arrays[Mesh.ARRAY_INDEX]
		var gv: PackedVector3Array = g["v"]
		var gn: PackedVector3Array = g["n"]
		var guv: PackedVector2Array = g["uv"]
		var gi: PackedInt32Array = g["i"]
		var base := gv.size()
		var nbasis := mi.transform.basis.inverse().transposed()
		for i in verts.size():
			gv.append(mi.transform * verts[i])
			gn.append((nbasis * normals[i]).normalized())
			guv.append(uvs[i] if uvs != null else Vector2.ZERO)
		if index != null:
			for ix: int in index:
				gi.append(base + ix)
		else:
			for i in verts.size():
				gi.append(base + i)
		g["v"] = gv
		g["n"] = gn
		g["uv"] = guv
		g["i"] = gi
		mi.visible = false
		mi.cast_shadow = \
				GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for mat: Material in order:
		var g: Dictionary = groups[mat]
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = g["v"]
		arrays[Mesh.ARRAY_NORMAL] = g["n"]
		arrays[Mesh.ARRAY_TEX_UV] = g["uv"]
		arrays[Mesh.ARRAY_INDEX] = g["i"]
		var mesh := ArrayMesh.new()
		mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
		var merged := MeshInstance3D.new()
		merged.name = "ShrineRampStone"
		merged.mesh = mesh
		merged.material_override = mat
		merged.cast_shadow = \
				GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		merged.custom_aabb = mesh.get_aabb().grow(0.25)
		_root.add_child(merged, true)

func _build() -> void:
	for child in get_children():
		if child.name == "PROTO_Generated":
			child.queue_free()
	_root = Node3D.new()
	_root.name = "PROTO_Generated"
	add_child(_root)

	# Ground: one slab, top at y=0, with collision.
	_box(_root, "PROTO_Ground", Vector3(0, -0.5, 0), Vector3(64, 1, 56),
			C_GROUND, 0.0, true)

	# Curved main street: S spawn -> plaza -> shrine steps; branch E to ford.
	_street(Vector3(4, 0, 24), Vector3(-3, 0, 13), Vector3(0, 0, 4.5), 3.4)
	_street(Vector3(-3.5, 0, -3.5), Vector3(-8, 0, -7), Vector3(-11.5, 0, -10.5), 3.0)
	_street(Vector3(4.5, 0, 1.5), Vector3(12, 0, 3), Vector3(21, 0, 5), 3.0)
	_street(Vector3(-4.5, 0, 2), Vector3(-10, 0, 6), Vector3(-15, 0, 9), 2.4) # orchard lane

	# Plaza disc + banner poles (heraldic ink-black field, small red cross) at well.
	_cyl(_root, "PROTO_Plaza", Vector3(0, 0.04, 0), 5.2, 0.08, C_PLAZA)
	for i in 4:
		var a := deg_to_rad(45.0 + 90.0 * i)
		var p := Vector3(cos(a), 0, sin(a)) * 4.4
		_cyl(_root, "PROTO_BannerPole", p + Vector3(0, 1.7, 0), 0.07, 3.4, C_WOOD, true)
		_box(_root, "PROTO_Banner", p + Vector3(0, 2.7, 0),
				Vector3(0.7, 1.1, 0.06), C_INK, -a)
		_box(_root, "PROTO_BannerCross", p + Vector3(0, 2.85, 0),
				Vector3(0.34, 0.12, 0.09), C_RED, -a)

	# Well at plaza centre: ring, posts, little roof, dark water disc.
	_cyl(_root, "PROTO_Well", Vector3(0, 0.45, 0), 1.0, 0.9, C_WALLS[3], true)
	_cyl(_root, "PROTO_WellWater", Vector3(0, 0.82, 0), 0.8, 0.06, C_WATER)
	for sx in [-0.85, 0.85]:
		_box(_root, "PROTO_WellPost", Vector3(sx, 1.3, 0), Vector3(0.12, 2.6, 0.12), C_WOOD)
	var well_roof := _box(_root, "PROTO_WellRoof", Vector3(0, 2.75, 0),
			Vector3(2.3, 0.12, 1.5), C_ROOF_ALT)
	well_roof.rotation.z = deg_to_rad(8.0)

	# Market stalls on plaza edge (counter + awning slab), kept off lanes.
	for spec in [[3.4, -3.2, 0.6], [-3.6, -2.6, -0.5], [4.0, 2.8, 2.4]]:
		var st := Node3D.new()
		st.name = "PROTO_MarketStall"
		st.position = Vector3(spec[0], 0, spec[1])
		st.rotation.y = spec[2]
		_root.add_child(st, true)
		_box(st, "Counter", Vector3(0, COUNTER_H * 0.5, 0),
				Vector3(2.2, COUNTER_H, 1.1), C_WOOD, 0, true)
		var awn := _box(st, "Awning", Vector3(0, AWNING_Y, 0),
				Vector3(2.6, 0.08, 1.7), C_AWNING)
		awn.rotation.x = deg_to_rad(-14.0)

	# House block volumes: varied masses ringing plaza/street, doors to lanes.
	# [x, z, w, h, d, yaw_deg] — taller masses N/E, low masses S (camera side).
	var houses := [
		[-7.5, -6.5, 5.0, 3.4, 4.2, 18], [0.5, -9.5, 6.0, 4.0, 4.6, -6],
		[8.0, -7.0, 5.2, 3.6, 4.4, -22], [11.5, -1.5, 4.6, 3.2, 4.0, 70],
		[-10.5, 0.5, 4.8, 3.3, 4.0, -65], [-7.0, 7.5, 4.4, 2.9, 3.8, 35],
		[8.5, 8.0, 4.8, 3.0, 4.0, -38], [13.0, 11.0, 5.4, 3.5, 4.4, 12],
		[-2.5, 14.5, 4.6, 2.8, 3.8, 8], [6.5, -13.5, 5.6, 4.2, 4.8, 4],
		[-14.5, -5.5, 4.6, 3.4, 4.0, 48], [16.5, -6.0, 4.8, 3.4, 4.2, -14],
	]
	for i in houses.size():
		var s: Array = houses[i]
		_house("PROTO_House_%02d" % i, Vector3(s[0], 0, s[1]),
				Vector3(s[2], s[3], s[4]), deg_to_rad(s[5]),
				C_WALLS[i % C_WALLS.size()],
				C_ROOF if i % 3 != 2 else C_ROOF_ALT)

	# Shrine terrace NW: raised platform, steps, pillars, crystal marker.
	# Tallest silhouette in town = landmark. (Shrine != sanctuary; marker only.)
	var shrine := Vector3(-15, 0, -13)
	_box(_root, "PROTO_ShrineTerrace", shrine + Vector3(0, 0.6, 0),
			Vector3(8, 1.2, 7), C_PLAZA, deg_to_rad(30), true)
	for i in 3:
		_box(_root, "PROTO_ShrineStep",
				shrine + Vector3(3.4 + 0.55 * i, 0.45 - 0.3 * i, 3.0 + 0.5 * i),
				Vector3(3.2, 0.3, 0.9), C_PLAZA, deg_to_rad(30), true)
	for dx in [-2.4, 2.4]:
		for dz in [-2.0, 2.0]:
			_cyl(_root, "PROTO_ShrinePillar",
					shrine + Vector3(dx, 2.9, dz), 0.32, 3.4, C_SHRINE, true)
	_box(_root, "PROTO_ShrineRoof", shrine + Vector3(0, 4.85, 0),
			Vector3(6.4, 0.35, 5.4), C_ROOF)
	_box(_root, "PROTO_ShrineAltar", shrine + Vector3(0, 1.65, 0),
			Vector3(1.6, 0.9, 1.0), C_SHRINE, 0, true)
	var crystal := _box(_root, "PROTO_SanctuaryShrineCrystal",
			shrine + Vector3(0, 3.1, 0), Vector3(0.55, 1.5, 0.55), C_CRYSTAL)
	crystal.rotation.y = deg_to_rad(45)
	crystal.material_override = _mat(C_CRYSTAL, true)
	_shrine_ramp() # ROUTE-01: walkable south approach, see above

	# Orchard SW: ordered rows (contrast with organic street), fenced, gaps at lane.
	for row in 3:
		for col in 4:
			_tree(Vector3(-20 + col * 3.4 + (row % 2) * 0.8, 0, 8 + row * 4.2),
					1.0 + 0.12 * ((row + col) % 3), (row + col) % 2 == 0)
	_fence_run(Vector3(-22.5, 0, 5.6), Vector3(-13.5, 0, 5.6))
	_fence_run(Vector3(-22.5, 0, 19.5), Vector3(-22.5, 0, 5.6))
	_fence_run(Vector3(6.5, 0, 15.5), Vector3(6.5, 0, 20.5)) # spawn lane edge
	_fence_run(Vector3(-6.5, 0, 11.0), Vector3(-6.5, 0, 16.5))

	# Scattered trees, kept clear of street/plaza/combat pocket.
	for spec in [[-18, -2, 1.2], [18, 14, 1.1], [-4, -15, 1.3], [20, -11, 1.0],
			[2, 20, 0.9], [-19, 21, 1.15]]:
		_tree(Vector3(spec[0], 0, spec[1]), spec[2], spec[0] % 2 == 0)

	# Ford E: water strip + stepping stones; combat pocket on far bank,
	# kept obstacle-free with two ingress markers (06 Step 6).
	_box(_root, "PROTO_FordWater", Vector3(24.5, 0.02, 5), Vector3(5, 0.05, 16), C_WATER)
	for i in 5:
		_cyl(_root, "PROTO_FordStone", Vector3(22.8 + i * 0.9, 0.09, 5 + (i % 2) * 0.7 - 0.35),
				0.55, 0.18, C_WALLS[3])
	_cyl(_root, "PROTO_CombatPocket", Vector3(29, 0.03, 5), 4.2, 0.06,
			Color(0.58, 0.46, 0.42))

	# Markers: spawn / NPC anchors / routine loop / combat ingress.
	_marker("Marker_Spawn_Player", Vector3(4, 0, 22), Color(0.3, 1.0, 0.4))
	_marker("Marker_NPC_AlbaDoor", Vector3(1.8, 0, -6.8), C_RED)
	_marker("Marker_NPC_Market", Vector3(3.4, 0, -1.6))
	_marker("Marker_NPC_Well", Vector3(1.7, 0, 1.2))
	_marker("Marker_Shrine", shrine + Vector3(2.8, 1.2, 2.4), C_CRYSTAL)
	_marker("Marker_Orchard", Vector3(-14, 0, 10))
	_marker("Marker_FordWarden", Vector3(20.5, 0, 2.2))
	_marker("Marker_Combat_Centre", Vector3(29, 0, 5), C_RED)
	_marker("Marker_Combat_Ingress_N", Vector3(29, 0, -0.5), C_RED)
	_marker("Marker_Combat_Ingress_S", Vector3(29, 0, 10.5), C_RED)
	var loop_pts := [Vector3(0, 0, 6), Vector3(6, 0, 2), Vector3(2, 0, -6),
			Vector3(-6, 0, -3), Vector3(-9, 0, 4)]
	for i in loop_pts.size():
		_marker("Marker_NPCWaypoint_%02d" % i, loop_pts[i], Color(0.7, 0.7, 1.0))

	var label := Label3D.new()
	label.name = "PROTO_Label"
	label.text = "PROTO GREYBOX — Briarford (not final art)"
	label.position = Vector3(0, 8.5, -6)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	label.font_size = 96
	label.pixel_size = 0.01
	label.modulate = Color(1, 0.85, 0.3)
	_root.add_child(label)
