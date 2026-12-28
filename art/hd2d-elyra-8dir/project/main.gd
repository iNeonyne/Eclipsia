extends Node3D
## Elyra HD-2D 8-direction layered rig candidate (Lane A).
## Playbooks: 01 s11 HD-2D presentation, 04 bigger-character cell 128x160,
## 05 s16D layered Skeleton2D/Bone2D rig, 31 identity.
## 16 dirs: authored S/SSE/SE/ESE/E/ENE/NE/NNE/N; rest mirrored (asymmetry:
## scarf tail / hair clip / halo break flip sides - Neonyne verdict gate).
## 12 separate 2D white crystal shards orbit in the SubViewport (not baked).
## Candidate only: not integrated into the game, not final, device NOT RUN.

const CELL := Vector2(128, 160)
const VP := Vector2i(256, 320) # 2x cell
const PARTS := [
	# name, pivot (cell px), z, parent bone
	["cloak", Vector2(64, 46), 0, "hips"],
	["leg_l", Vector2(56, 98), 1, "hips"],
	["leg_r", Vector2(72, 98), 2, "hips"],
	["torso", Vector2(64, 92), 3, "hips"],
	["arm_l", Vector2(46, 58), 4, "torso"],
	["arm_r", Vector2(82, 58), 5, "torso"],
	["scarf", Vector2(64, 50), 6, "torso"],
	["head", Vector2(64, 44), 7, "torso"],
	["halo", Vector2(64, 24), 8, "head"],
]
const PIVOT := {
	"hips": Vector2(64, 92), "cloak": Vector2(64, 46), "leg_l": Vector2(56, 98),
	"leg_r": Vector2(72, 98), "torso": Vector2(64, 92), "arm_l": Vector2(46, 58),
	"arm_r": Vector2(82, 58), "scarf": Vector2(64, 50), "head": Vector2(64, 44),
	"halo": Vector2(64, 24),
}
const DIRS := ["S", "SSE", "SE", "ESE", "E", "ENE", "NE", "NNE",
	"N", "NNW", "NW", "WNW", "W", "WSW", "SW", "SSW"]
const MIRROR := {"SSW": "SSE", "SW": "SE", "WSW": "ESE", "W": "E",
	"WNW": "ENE", "NW": "NE", "NNW": "NNE"}

var bones := {}
var sprites := {}
var shard_sprites: Array[Sprite2D] = []
var rig_root: Node2D
var player: AnimationPlayer
var cam: Camera3D
var cur_dir := "S"
var t := 0.0
var capture_dir := ""
var frame_i := 0

func _mat(c: Color, rough := 0.9) -> StandardMaterial3D:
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

func _build_world() -> void:
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.13, 0.12, 0.20)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.60, 0.57, 0.70)
	env.ambient_light_energy = 0.75
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.15
	sun.shadow_enabled = true
	add_child(sun)
	_box(Vector3(0, -0.06, 0), Vector3(34, 0.1, 34), Color(0.17, 0.26, 0.15))
	var plaza := MeshInstance3D.new()
	var cyl := CylinderMesh.new()
	cyl.top_radius = 4.4
	cyl.bottom_radius = 4.4
	cyl.height = 0.08
	cyl.radial_segments = 44
	cyl.material = _mat(Color(0.46, 0.44, 0.48))
	plaza.mesh = cyl
	add_child(plaza)
	var ring := MeshInstance3D.new()
	var rc := CylinderMesh.new()
	rc.top_radius = 2.6
	rc.bottom_radius = 2.6
	rc.height = 0.10
	rc.radial_segments = 40
	rc.material = _mat(Color(0.38, 0.36, 0.42))
	ring.mesh = rc
	ring.position.y = 0.01
	add_child(ring)
	# Houses + shrine behind, lamps/trees anchors (greybox plaza, not Briarford)
	_box(Vector3(-5.4, 1.1, -4.4), Vector3(2.6, 2.2, 2.2), Color(0.58, 0.48, 0.37), 0.4)
	_box(Vector3(-5.4, 2.55, -4.4), Vector3(3.0, 0.7, 2.6), Color(0.47, 0.23, 0.17), 0.4)
	_box(Vector3(5.2, 1.3, -4.8), Vector3(3.0, 2.6, 2.4), Color(0.62, 0.54, 0.44), -0.3)
	_box(Vector3(5.2, 2.95, -4.8), Vector3(3.4, 0.7, 2.8), Color(0.42, 0.21, 0.16), -0.3)
	_box(Vector3(0.2, 1.6, -7.2), Vector3(1.8, 3.2, 1.6), Color(0.74, 0.72, 0.76))
	_box(Vector3(0.2, 3.45, -7.2), Vector3(2.2, 0.5, 2.0), Color(0.21, 0.23, 0.40))
	for p in [Vector3(-3.0, 0, 2.0), Vector3(3.6, 0, -1.8)]:
		_box(p + Vector3(0, 1.0, 0), Vector3(0.09, 2.0, 0.09), Color(0.12, 0.11, 0.13))
		var lamp := _box(p + Vector3(0, 2.1, 0), Vector3(0.28, 0.34, 0.28), Color(1.0, 0.78, 0.4))
		(lamp.mesh as BoxMesh).material.emission_enabled = true
		(lamp.mesh as BoxMesh).material.emission = Color(1.0, 0.72, 0.35)
		(lamp.mesh as BoxMesh).material.emission_energy_multiplier = 1.6
	for p in [Vector3(-4.6, 0, 0.6), Vector3(4.8, 0, 1.4), Vector3(-2.2, 0, -5.6)]:
		_box(p + Vector3(0, 0.5, 0), Vector3(0.22, 1.0, 0.22), Color(0.30, 0.20, 0.13))
		var cone := MeshInstance3D.new()
		var cm := CylinderMesh.new()
		cm.top_radius = 0.05
		cm.bottom_radius = 0.85
		cm.height = 2.0
		cm.radial_segments = 10
		cm.material = _mat(Color(0.14, 0.32, 0.18))
		cone.mesh = cm
		cone.position = p + Vector3(0, 1.9, 0)
		add_child(cone)

func _bone(parent: Node, bname: String, pivot: Vector2, parent_pivot: Vector2) -> Bone2D:
	var b := Bone2D.new()
	b.name = bname
	b.position = (pivot - parent_pivot) * 2.0
	b.rest = Transform2D(0.0, b.position)
	parent.add_child(b)
	bones[bname] = b
	return b

func _build_rig() -> SubViewport:
	var vp := SubViewport.new()
	vp.size = VP
	vp.transparent_bg = true
	vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	add_child(vp)
	rig_root = Node2D.new()
	rig_root.name = "RigRoot"
	vp.add_child(rig_root)
	var skel := Skeleton2D.new()
	skel.name = "Skeleton2D"
	rig_root.add_child(skel)
	var hips := _bone(skel, "hips", PIVOT["hips"], Vector2.ZERO)
	hips.position = PIVOT["hips"] * 2.0
	hips.rest = Transform2D(0.0, hips.position)
	for spec in PARTS:
		var pname: String = spec[0]
		var pivot: Vector2 = spec[1]
		var parent_name: String = spec[3]
		var bone := _bone(bones[parent_name], pname, pivot, PIVOT[parent_name])
		var spr := Sprite2D.new()
		spr.name = pname + "_spr"
		spr.centered = false
		spr.offset = -pivot
		spr.scale = Vector2(2, 2)
		spr.z_index = spec[2]
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
		bone.add_child(spr)
		sprites[pname] = spr
	# 12 separate 2D white crystal shards (code-driven layer, Playbook 05 s16D)
	for i in 12:
		var s := Sprite2D.new()
		s.texture = load("res://shards/shard_%02d.png" % i)
		s.scale = Vector2(1.6, 1.6)
		s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
		rig_root.add_child(s)
		shard_sprites.append(s)
	player = AnimationPlayer.new()
	player.name = "AnimationPlayer"
	rig_root.add_child(player)
	player.root_node = player.get_path_to(rig_root)
	var lib := AnimationLibrary.new()
	lib.add_animation("idle", _clip_idle())
	lib.add_animation("walk", _clip_walk())
	lib.add_animation("dash", _clip_dash())
	player.add_animation_library("", lib)
	set_direction("S")
	player.play("idle")
	return vp

func _track(anim: Animation, path: String, times: Array, values: Array) -> void:
	var tr := anim.add_track(Animation.TYPE_VALUE)
	anim.track_set_path(tr, NodePath(path))
	anim.track_set_interpolation_type(tr, Animation.INTERPOLATION_CUBIC)
	for i in times.size():
		anim.track_insert_key(tr, times[i], values[i])

const H := "Skeleton2D/hips"
const TO := "Skeleton2D/hips/torso"

func _clip_idle() -> Animation:
	var a := Animation.new()
	a.length = 2.0
	a.loop_mode = Animation.LOOP_LINEAR
	_track(a, H + ":position", [0, 1, 2],
		[PIVOT["hips"] * 2, PIVOT["hips"] * 2 + Vector2(0, 3), PIVOT["hips"] * 2])
	_track(a, TO + "/head:rotation", [0, 1, 2], [0.0, 0.025, 0.0])
	_track(a, TO + "/head/halo:position", [0, 1, 2],
		[(PIVOT["halo"] - PIVOT["head"]) * 2,
		 (PIVOT["halo"] - PIVOT["head"]) * 2 + Vector2(0, -4),
		 (PIVOT["halo"] - PIVOT["head"]) * 2])
	_track(a, H + "/cloak:rotation", [0, 1, 2], [0.0, 0.018, 0.0])
	_track(a, TO + "/scarf:rotation", [0, 1, 2], [0.0, -0.02, 0.0])
	_track(a, TO + "/arm_l:rotation", [0, 1, 2], [0.0, 0.03, 0.0])
	_track(a, TO + "/arm_r:rotation", [0, 1, 2], [0.0, -0.03, 0.0])
	return a

func _clip_walk() -> Animation:
	var a := Animation.new()
	a.length = 0.64
	a.loop_mode = Animation.LOOP_LINEAR
	var q := [0.0, 0.16, 0.32, 0.48, 0.64]
	_track(a, H + "/leg_l:rotation", q, [0.30, 0.0, -0.30, 0.0, 0.30])
	_track(a, H + "/leg_r:rotation", q, [-0.30, 0.0, 0.30, 0.0, -0.30])
	_track(a, TO + "/arm_l:rotation", q, [-0.20, 0.0, 0.20, 0.0, -0.20])
	_track(a, TO + "/arm_r:rotation", q, [0.20, 0.0, -0.20, 0.0, 0.20])
	var hp := PIVOT["hips"] * 2
	_track(a, H + ":position", q,
		[hp + Vector2(0, -4), hp, hp + Vector2(0, -4), hp, hp + Vector2(0, -4)])
	_track(a, TO + ":rotation", q, [0.03, 0.0, -0.03, 0.0, 0.03])
	_track(a, H + "/cloak:rotation", q, [-0.05, 0.02, 0.06, 0.02, -0.05])
	_track(a, TO + "/scarf:rotation", q, [0.04, 0.0, -0.05, 0.0, 0.04])
	_track(a, TO + "/head:rotation", q, [-0.02, 0.0, 0.02, 0.0, -0.02])
	return a

func _clip_dash() -> Animation:
	var a := Animation.new()
	a.length = 0.36
	a.loop_mode = Animation.LOOP_LINEAR
	var q := [0.0, 0.10, 0.24, 0.36]
	_track(a, TO + ":rotation", q, [0.0, 0.16, 0.20, 0.0])
	_track(a, H + ":scale", q,
		[Vector2.ONE, Vector2(1.05, 0.93), Vector2(1.06, 0.92), Vector2.ONE])
	_track(a, H + "/cloak:rotation", q, [0.0, -0.14, -0.17, 0.0])
	_track(a, TO + "/scarf:rotation", q, [0.0, -0.16, -0.19, 0.0])
	_track(a, H + "/leg_l:rotation", q, [0.0, 0.42, 0.48, 0.0])
	_track(a, H + "/leg_r:rotation", q, [0.0, -0.38, -0.44, 0.0])
	_track(a, TO + "/arm_l:rotation", q, [0.0, -0.34, -0.40, 0.0])
	_track(a, TO + "/arm_r:rotation", q, [0.0, 0.30, 0.36, 0.0])
	return a

func set_direction(dir_name: String) -> void:
	cur_dir = dir_name
	var src: String = MIRROR.get(dir_name, dir_name)
	for spec in PARTS:
		var pname: String = spec[0]
		sprites[pname].texture = load("res://parts/%s/%s.png" % [src, pname])
	if MIRROR.has(dir_name):
		rig_root.scale.x = -1.0
		rig_root.position.x = float(VP.x)
	else:
		rig_root.scale.x = 1.0
		rig_root.position.x = 0.0

func _build_elyra(vp: SubViewport) -> void:
	var elyra := Node3D.new()
	add_child(elyra)
	var spr := Sprite3D.new()
	spr.texture = vp.get_texture()
	spr.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	spr.alpha_scissor_threshold = 0.5
	spr.shaded = false
	spr.set("texture_filter", 2) # nearest-with-mipmaps (enum int; named const absent in Blazium 0.9.149)
	spr.pixel_size = 2.35 / float(VP.y) # bigger character: 2.35 m quad, body ~1.94 m
	spr.position.y = 1.03 # feet baseline (cell y=150) on ground
	spr.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	elyra.add_child(spr)
	var blob := MeshInstance3D.new()
	var disc := CylinderMesh.new()
	disc.top_radius = 0.44
	disc.bottom_radius = 0.44
	disc.height = 0.02
	disc.radial_segments = 28
	var bm := StandardMaterial3D.new()
	bm.albedo_color = Color(0, 0, 0, 0.38)
	bm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	bm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	disc.material = bm
	blob.mesh = disc
	blob.position.y = 0.06
	elyra.add_child(blob)

func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() > 0:
		capture_dir = args[0]
	_build_world()
	var vp := _build_rig()
	_build_elyra(vp)
	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 5.2
	cam.current = true
	add_child(cam)
	# True isometric: pitch -35.264 deg, yaw 45 deg (not 3/4 view)
	var target := Vector3(0, 0.85, 0)
	var pitch := deg_to_rad(35.264)
	var yaw := deg_to_rad(45.0)
	cam.position = target + Vector3(sin(yaw) * cos(pitch), sin(pitch),
		cos(yaw) * cos(pitch)) * 14.0
	cam.look_at(target, Vector3.UP)
	print("HD2D bones=", bones.size(), " parts=", sprites.size(),
		" shards=", shard_sprites.size(), " dirs=16 authored=9 mirrored=7")

func _update_shards(tt: float) -> void:
	for i in shard_sprites.size():
		var ang := tt * 1.3 + TAU * float(i) / 12.0
		var s := shard_sprites[i]
		s.position = Vector2(128 + cos(ang) * 92.0, 150 + sin(ang) * 58.0
			+ sin(tt * 2.1 + float(i) * 1.7) * 7.0)
		s.rotation = sin(tt * 1.6 + float(i)) * 0.35
		s.z_index = 10 if sin(ang) > 0.0 else -1
		var sc := 1.25 + 0.45 * (sin(ang) * 0.5 + 0.5)
		s.scale = Vector2(sc, sc)

func _process(delta: float) -> void:
	if capture_dir != "":
		_capture_step()
		return
	t += delta
	_update_shards(t)
	# Demo loop: walk through 8 directions, then dash, then idle
	var seg := int(t / 1.1) % 18
	if seg < 16:
		if cur_dir != DIRS[seg]:
			set_direction(DIRS[seg])
		if player.current_animation != "walk":
			player.play("walk")
	elif seg == 16:
		if cur_dir != "SE":
			set_direction("SE")
		if player.current_animation != "dash":
			player.play("dash")
	else:
		if cur_dir != "S":
			set_direction("S")
		if player.current_animation != "idle":
			player.play("idle")

# Capture: 16 dirs walk x12f + dash SE x18f + idle S x24f = 234f @30fps,
# then proof stills (close ortho 5.2 / gameplay-ish ortho 9.0, SE walk).
var _capturing := false
func _capture_step() -> void:
	if _capturing:
		return
	_capturing = true
	var f := frame_i
	if f < 192:
		var d: String = DIRS[int(f / 12)]
		if cur_dir != d:
			set_direction(d)
		if player.current_animation != "walk":
			player.play("walk")
	elif f < 210:
		if cur_dir != "SE":
			set_direction("SE")
		if player.current_animation != "dash":
			player.play("dash")
	elif f < 234:
		if cur_dir != "S":
			set_direction("S")
		if player.current_animation != "idle":
			player.play("idle")
	player.advance(1.0 / 30.0)
	_update_shards(float(f) / 30.0)
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	if f < 234:
		img.save_png("%s/frame_%03d.png" % [capture_dir, f])
	elif f == 234:
		set_direction("SE")
		player.play("walk")
		player.advance(0.10)
		_update_shards(1.2)
	elif f == 235:
		img.save_png(capture_dir + "/../proof/plaza_proof_close.png")
		cam.size = 9.0
	elif f == 236:
		img.save_png(capture_dir + "/../proof/plaza_proof_ortho9.png")
		print("CAPTURE PASS frames=234 proof=2")
		get_tree().quit(0)
		return
	frame_i += 1
	_capturing = false
