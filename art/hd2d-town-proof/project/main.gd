extends Node3D
## HD-2D lane D: Briarford town integration proof (standalone, candidate).
## Playbooks 01 s11 (HD-2D sprite-in-3D), 06 (town), 28 (Blazium/perf).
## Real 3D Briarford GLBs + bigger 2D Elyra (Skeleton2D cutout parts,
## 8-dir texture sets) in transparent SubViewport -> Sprite3D FIXED_Y
## alpha-cut + contact blob; 8 NPC Sprite3D; 12 2D crystal sprites.
## Deterministic frame-stepped walk: plaza -> stairs -> door ->
## behind foreground roof -> street. Camera A/B ortho 9.0 vs 12.0.

const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const PARTS := ["torso", "cloak", "leg_l", "leg_r", "head"]
const ZORDER := {"cloak": 0, "leg_l": 1, "leg_r": 2, "torso": 3, "head": 4}
const PIVOT := {
	"torso": Vector2(320, 560), "head": Vector2(320, 290),
	"cloak": Vector2(320, 330), "leg_l": Vector2(240, 580),
	"leg_r": Vector2(400, 580),
}
const NPCS := [
	["alba", Vector3(-4.3, 0, -1.4)], ["nia", Vector3(2.9, 0, 0.6)],
	["maren", Vector3(3.7, 0, -0.3)], ["millow_repairer", Vector3(-3.4, 0, 2.6)],
	["ford_trader", Vector3(5.6, 0, 2.2)], ["villager_woman", Vector3(-1.8, 0, 3.4)],
	["villager_man", Vector3(1.2, 0, -3.6)], ["villager_child", Vector3(3.4, 0, 1.5)],
]
# frame, position, facing override ("" = from velocity)
const KEYS := [
	[0, Vector3(-1.6, 0, 0.4), ""],
	[70, Vector3(1.9, 0, 3.1), ""],          # plaza walk SE
	[140, Vector3(-1.4, 0, -2.2), ""],       # back NW to stairs base
	[185, Vector3(-1.4, 0.9, -4.6), ""],     # up stairs to terrace
	[215, Vector3(-1.4, 0.9, -5.3), "s"],   # at shrine door, face camera
	[245, Vector3(-1.4, 0, -2.2), ""],       # down stairs
	[300, Vector3(6.4, 0, 3.8), ""],         # behind foreground cottage
	[345, Vector3(3.2, 0, 5.6), "se"],       # street, face SE
	[375, Vector3(3.2, 0, 5.6), "se"],
]
const SHOTS := [
	[60, "01_plaza_ortho9", 9.0, Vector3(0.4, 0.9, 0.6)],
	[62, "02_plaza_ortho12", 12.0, Vector3(0.4, 0.9, 0.6)],
	[180, "03_stairs_ortho9", 9.0, Vector3(-1.2, 1.0, -3.4)],
	[210, "04_door_terrace_ortho9", 9.0, Vector3(-1.2, 1.2, -4.2)],
	[298, "05_roof_occlusion_ortho9", 9.0, Vector3(5.6, 1.0, 3.6)],
	[360, "06_street_ortho9", 9.0, Vector3(2.6, 0.9, 3.4)],
]

var cam: Camera3D
var elyra: Node3D
var bones := {}
var part_sprites := {}
var part_tex := {}
var cur_dir := "se"
var crystals: Array[Sprite3D] = []
var frame := 0
var capture_dir := ""
var shot_i := 0
var perf_lines: Array[String] = []
var freeze := false
var freeze_target := Vector3.ZERO

func _mat(c: Color, rough := 0.95) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.roughness = rough
	return m

func _box(pos: Vector3, size: Vector3, c: Color, yaw := 0.0) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var b := BoxMesh.new()
	b.size = size
	b.material = _mat(c)
	mi.mesh = b
	mi.position = pos
	mi.rotation.y = yaw
	add_child(mi)
	return mi

func _model(file: String, pos: Vector3, yaw_deg := 0.0, scl := 1.0) -> Node3D:
	var ps := load("res://models/" + file) as PackedScene
	if ps == null:
		push_error("MISSING MODEL " + file)
		return Node3D.new()
	var n := ps.instantiate() as Node3D
	n.position = pos
	n.rotation.y = deg_to_rad(yaw_deg)
	n.scale = Vector3.ONE * scl
	add_child(n)
	var stack: Array[Node] = [n]
	while not stack.is_empty():
		var c: Node = stack.pop_back()
		if c is MeshInstance3D and (String(c.name).begins_with("COL") \
				or String(c.name).ends_with("_LOD1") \
				or String(c.name).contains("colonly")):
			(c as MeshInstance3D).visible = false
		for ch in c.get_children():
			stack.append(ch)
	var aabb := _aabb(n)
	print("MODEL ", file, " aabb_pos=", aabb.position, " size=", aabb.size)
	return n

func _aabb(n: Node) -> AABB:
	var out := AABB()
	var first := true
	var stack: Array[Node] = [n]
	while not stack.is_empty():
		var c: Node = stack.pop_back()
		if c is MeshInstance3D:
			var mi := c as MeshInstance3D
			var a: AABB = mi.global_transform * mi.get_aabb()
			out = a if first else out.merge(a)
			first = false
		for ch in c.get_children():
			stack.append(ch)
	return out

func _blob(parent: Node, r: float, y := 0.03) -> void:
	var mi := MeshInstance3D.new()
	var disc := CylinderMesh.new()
	disc.top_radius = r
	disc.bottom_radius = r
	disc.height = 0.02
	disc.radial_segments = 24
	var bm := StandardMaterial3D.new()
	bm.albedo_color = Color(0.05, 0.06, 0.05, 0.40)
	bm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	bm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	disc.material = bm
	mi.mesh = disc
	mi.position.y = y
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	parent.add_child(mi)

func _build_town() -> void:
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.55, 0.68, 0.78)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.72, 0.74, 0.80)
	env.ambient_light_energy = 0.60
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-52, -35, 0)
	sun.light_energy = 1.15
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 60.0
	add_child(sun)
	# Ground: grass, plaza disc, SE street (along x=z diagonal)
	_box(Vector3(0, -0.08, 0), Vector3(44, 0.1, 44), Color(0.26, 0.40, 0.22))
	var plaza := MeshInstance3D.new()
	var cyl := CylinderMesh.new()
	cyl.top_radius = 5.6
	cyl.bottom_radius = 5.6
	cyl.height = 0.09
	cyl.radial_segments = 48
	cyl.material = _mat(Color(0.50, 0.49, 0.50))
	plaza.mesh = cyl
	plaza.position.y = 0.0
	add_child(plaza)
	_box(Vector3(6.5, 0.0, 6.5), Vector3(13, 0.07, 4.2), Color(0.48, 0.46, 0.45), deg_to_rad(45))
	_box(Vector3(-6.5, 0.0, -6.5), Vector3(10, 0.07, 4.0), Color(0.48, 0.46, 0.45), deg_to_rad(45))
	# Buildings (real Briarford GLBs)
	_model("prop_briar_inn.glb", Vector3(-8.6, 0, -3.2), 45, 0.62)
	_model("prop_briar_cottage_alba.glb", Vector3(5.6, 0, -7.6), 45, 0.62)
	_model("prop_briar_cottage_alba.glb", Vector3(9.8, 0, 6.2), 45, 0.62) # fg roof occlusion
	_model("prop_briar_shrine.glb", Vector3(-1.4, 0.9, -9.6), 45, 0.62)
	# Shrine terrace + stairs (door/stairs test)
	_box(Vector3(-1.4, 0.42, -6.6), Vector3(5.4, 0.9, 4.6), Color(0.52, 0.51, 0.50))
	for i in 5:
		var h := 0.9 - float(i) * 0.18
		_box(Vector3(-1.4, h * 0.5, -4.05 + float(i) * 0.42),
			Vector3(2.0, h, 0.44), Color(0.56, 0.55, 0.54))
	# Props
	_model("west_prop_well.glb", Vector3(2.0, 0, -2.0), 20)
	_model("west_prop_market_stall.glb", Vector3(-5.2, 0, 1.8), 45)
	_model("west_prop_market_stall.glb", Vector3(5.8, 0, -2.8), -45)
	_model("west_prop_shared_table.glb", Vector3(-3.6, 0, 4.2), 30)
	_model("west_prop_banner.glb", Vector3(-3.2, 0, -1.2), 45)
	_model("west_prop_banner.glb", Vector3(4.2, 0, 3.8), 45)
	_model("west_prop_lamp_post.glb", Vector3(-0.6, 0, 4.6), 0)
	_model("west_prop_lamp_post.glb", Vector3(4.8, 0, -0.6), 0)
	_model("west_prop_crates_barrels.glb", Vector3(6.4, 0, 0.8), 15)
	_model("tree_a_LOD0.glb", Vector3(-8.5, 0, 3.5), 0)
	_model("tree_a_LOD0.glb", Vector3(8.8, 0, -4.5), 70)
	_model("tree_a_LOD0.glb", Vector3(-4.5, 0, -8.8), 140)

func _build_elyra() -> void:
	for d in DIRS:
		for p in PARTS:
			part_tex[d + "/" + p] = load("res://elyra/elyra_%s_%s.png" % [d, p])
	var vp := SubViewport.new()
	vp.size = Vector2i(640, 1024)
	vp.transparent_bg = true
	vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	add_child(vp)
	var skel := Skeleton2D.new()
	vp.add_child(skel)
	var parent_of := {"head": "torso", "cloak": "torso",
		"leg_l": "torso", "leg_r": "torso"}
	for i in PARTS.size():
		var pname: String = PARTS[i]
		var pivot: Vector2 = PIVOT[pname]
		var bone := Bone2D.new()
		bone.name = pname
		var pp: Vector2 = PIVOT[parent_of[pname]] if parent_of.has(pname) else Vector2.ZERO
		bone.position = pivot - pp
		bone.rest = Transform2D(0.0, bone.position)
		if parent_of.has(pname):
			bones[parent_of[pname]].add_child(bone)
		else:
			skel.add_child(bone)
		bones[pname] = bone
		var spr := Sprite2D.new()
		spr.texture = part_tex[cur_dir + "/" + pname]
		spr.centered = false
		spr.offset = -pivot
		spr.z_index = ZORDER[pname]
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		bone.add_child(spr)
		part_sprites[pname] = spr
	elyra = Node3D.new()
	add_child(elyra)
	var s3 := Sprite3D.new()
	s3.name = "ElyraSprite3D"
	s3.texture = vp.get_texture()
	s3.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	s3.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	s3.alpha_scissor_threshold = 0.5
	s3.shaded = false
	s3.pixel_size = 3.30 / 1024.0 # bigger read (SubViewport content ~0.97 canvas)
	s3.offset = Vector2(0, 498) # feet (canvas y~1010) at node origin
	s3.scale = Vector3(1.0, 1.12, 1.0) # foreshorten compensation A/B value
	s3.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	elyra.add_child(s3)
	_blob(elyra, 0.42)
	# 12 2D crystal shards orbiting (Sprite3D, not 3D meshes)
	var ctex := load("res://elyra/crystal_shard_2d.png") as Texture2D
	for i in 12:
		var cs := Sprite3D.new()
		cs.texture = ctex
		cs.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
		cs.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		cs.alpha_scissor_threshold = 0.5
		cs.shaded = false
		cs.pixel_size = 0.44 / 128.0
		cs.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		elyra.add_child(cs)
		crystals.append(cs)

func _build_npcs() -> void:
	for spec in NPCS:
		var holder := Node3D.new()
		holder.position = spec[1]
		add_child(holder)
		var s := Sprite3D.new()
		s.name = "NPC_" + String(spec[0])
		s.texture = load("res://npc/char_%s.png" % spec[0])
		s.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		s.alpha_scissor_threshold = 0.5
		s.shaded = true
		s.pixel_size = 2.30 / 320.0 # ~1.75 m character, bigger than before
		s.offset = Vector2(0, 150)
		s.scale = Vector3(1.0, 1.12, 1.0)
		s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		holder.add_child(s)
		_blob(holder, 0.36)
	print("NPCS=", NPCS.size())

func _set_dir(d: String) -> void:
	if d == cur_dir:
		return
	cur_dir = d
	for p in PARTS:
		part_sprites[p].texture = part_tex[d + "/" + p]

func _pose_at(f: int) -> Array:
	for i in KEYS.size() - 1:
		var a: Array = KEYS[i]
		var b: Array = KEYS[i + 1]
		if f >= int(a[0]) and f <= int(b[0]):
			var span := float(int(b[0]) - int(a[0]))
			var k := float(f - int(a[0])) / span if span > 0.0 else 0.0
			var pos: Vector3 = (a[1] as Vector3).lerp(b[1], k)
			var vel: Vector3 = (b[1] as Vector3) - (a[1] as Vector3)
			var moving := vel.length() > 0.01 and k < 1.0
			var dir := String(b[2]) if String(b[2]) != "" and k > 0.85 else ""
			if dir == "" and moving:
				var ang := rad_to_deg(atan2(vel.x, vel.z))
				var idx := int(round(ang / 45.0)) % 8
				if idx < 0:
					idx += 8
				dir = DIRS[idx]
			return [pos, dir, moving]
	var last: Array = KEYS[KEYS.size() - 1]
	return [last[1], String(last[2]), false]

func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() > 0:
		capture_dir = args[0]
	_build_town()
	_build_elyra()
	_build_npcs()
	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 9.0
	cam.far = 120.0
	cam.current = true
	add_child(cam)
	print("PROOF bones=", bones.size(), " dirs=8 crystals=", crystals.size())

func _process(_delta: float) -> void:
	if elyra == null or cam == null:
		return
	if freeze:
		cam.position = freeze_target + Vector3(0.577, 0.577, 0.577) * 34.0
		cam.look_at(freeze_target, Vector3.UP)
		return
	frame += 6
	var t := float(frame) / 30.0
	var pose := _pose_at(frame)
	elyra.position = pose[0]
	if String(pose[1]) != "":
		_set_dir(String(pose[1]))
	var moving: bool = pose[2]
	var amp := 1.0 if moving else 0.25
	var w := sin(t * 6.0)
	bones["leg_l"].rotation = w * 0.13 * amp
	bones["leg_r"].rotation = -w * 0.13 * amp
	bones["cloak"].rotation = sin(t * 6.0 - 0.8) * 0.04 * amp
	bones["head"].rotation = sin(t * 3.0) * 0.025
	bones["torso"].position.y = PIVOT["torso"].y - absf(sin(t * 6.0)) * 9.0 * amp
	for i in crystals.size():
		var a := t * 1.5 + TAU * float(i) / 12.0
		crystals[i].position = Vector3(cos(a) * 1.0,
			1.55 + sin(t * 2.1 + float(i) * 1.7) * 0.30, sin(a) * 1.0)
	# Camera: locked iso pitch -35.264 / yaw 45, target follows Elyra loosely
	var target := Vector3(0.4, 0.9, 0.6)
	if shot_i < SHOTS.size():
		target = SHOTS[shot_i][3]
	else:
		target = elyra.position + Vector3(0, 0.9, 0)
	var dirv := Vector3(0.577, 0.577, 0.577) # yaw45 pitch35.264
	cam.position = target + dirv * 34.0
	cam.look_at(target, Vector3.UP)
	if capture_dir != "" and shot_i < SHOTS.size() \
			and frame >= int(SHOTS[shot_i][0]):
		_capture_shot()
	elif capture_dir != "" and frame > 390:
		_finish()

func _capture_shot() -> void:
	var shot: Array = SHOTS[shot_i]
	cam.size = float(shot[2])
	freeze_target = shot[3]
	freeze = true
	shot_i += 1
	await RenderingServer.frame_post_draw
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var path := "%s/%s.png" % [capture_dir, String(shot[1])]
	img.save_png(path)
	var draws := RenderingServer.get_rendering_info(
		RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)
	var prims := RenderingServer.get_rendering_info(
		RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)
	var objs := RenderingServer.get_rendering_info(
		RenderingServer.RENDERING_INFO_TOTAL_OBJECTS_IN_FRAME)
	var line := "SHOT %s ortho=%.1f draws=%d prims=%d objects=%d elyra_pos=%s dir=%s" % [
		String(shot[1]), float(shot[2]), draws, prims, objs,
		str(elyra.position), cur_dir]
	print(line)
	perf_lines.append(line)
	freeze = false

func _finish() -> void:
	var f := FileAccess.open(capture_dir + "/perf.txt", FileAccess.WRITE)
	for l in perf_lines:
		f.store_line(l)
	f.store_line("renderer=Compatibility llvmpipe Xvfb (VM, NOT device)")
	f.close()
	print("CAPTURE PASS shots=", perf_lines.size())
	get_tree().quit(0)
