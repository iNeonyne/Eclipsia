extends SceneTree
## Elyra HD-2D 8-direction rig proof in real Briarford (Neonyne 2026-12-28:
## start with 8 dirs, bigger/better 2D character, crystals 2D not 3D).
## Playbooks: 01 §11 HD-2D, 05 §16D 2D rig, 30/31 concept identity.
## Architecture: Skeleton2D/Bone2D cutout parts (cloak/legs/torso/head)
## per direction in a transparent SubViewport -> Sprite3D FIXED_Y billboard
## in the 3D town. 12 crystal shards are 2D sprites orbiting in the same
## viewport (front/back z by orbit phase). Candidate, not integrated.
## Usage: blazium --path . -s tools/capture_elyra_hd2d_8dir.gd -- <out_prefix>

const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const PARTS := ["cloak", "leg_l", "leg_r", "torso", "head"]
const PIVOTS := {
	"cloak": Vector2(320, 260), "leg_l": Vector2(320, 560),
	"leg_r": Vector2(320, 560), "torso": Vector2(320, 560),
	"head": Vector2(320, 255),
}
const HIPS := Vector2(320, 560)
const ASSET := "res://assets/characters/elyra_hd2d_8dir/"

var bones := {}
var sprites := {}
var shards: Array[Sprite2D] = []
var hips: Bone2D

func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for c in node.get_children():
		_hide_ui(c)

func _hide_visuals(node: Node) -> void:
	if node is MeshInstance3D or node is Sprite3D:
		(node as Node3D).visible = false
	for c in node.get_children():
		_hide_visuals(c)

func _build_rig() -> SubViewport:
	var vp := SubViewport.new()
	vp.size = Vector2i(640, 1024)
	vp.transparent_bg = true
	vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	root.add_child(vp)
	var skel := Skeleton2D.new()
	vp.add_child(skel)
	hips = Bone2D.new()
	hips.name = "hips"
	hips.position = HIPS
	hips.rest = Transform2D(0.0, HIPS)
	skel.add_child(hips)
	bones["hips"] = hips
	for pname in PARTS:
		var pivot: Vector2 = PIVOTS[pname]
		var bone := Bone2D.new()
		bone.name = pname
		var parent: Bone2D = hips
		if pname == "head":
			parent = bones["torso"]
		bone.position = pivot - (HIPS if parent == hips else PIVOTS["torso"])
		bone.rest = Transform2D(0.0, bone.position)
		parent.add_child(bone)
		bones[pname] = bone
		var spr := Sprite2D.new()
		spr.centered = false
		spr.offset = -pivot
		spr.z_index = PARTS.find(pname)
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		bone.add_child(spr)
		sprites[pname] = spr
	# 12 white crystal shards: 2D sprites, code-driven orbit (never 3D).
	var shard_tex: Texture2D = load(ASSET + "crystal_shard_2d.png")
	for i in 12:
		var s := Sprite2D.new()
		s.texture = shard_tex
		s.scale = Vector2.ONE * 0.55
		vp.add_child(s)
		shards.append(s)
	return vp

func _set_direction(dir_name: String) -> void:
	for pname in PARTS:
		sprites[pname].texture = load(ASSET + "elyra_%s_%s.png" % [dir_name, pname])

func _pose(phase: float) -> void:
	var swing := sin(phase)
	hips.position = HIPS + Vector2(0, -absf(sin(phase)) * 9.0)
	bones["leg_l"].rotation = swing * 0.11
	bones["leg_r"].rotation = -swing * 0.11
	bones["cloak"].rotation = sin(phase - 0.7) * 0.05
	bones["torso"].rotation = swing * 0.02
	bones["head"].rotation = sin(phase * 0.5) * 0.03
	for i in shards.size():
		var a := phase * 0.55 + TAU * float(i) / 12.0
		var depth := sin(a)
		shards[i].position = Vector2(320 + cos(a) * 268.0,
			455 + depth * 95.0 + sin(phase + float(i)) * 14.0)
		shards[i].rotation = a * 0.35
		var sc := 0.85 + 0.45 * (depth * 0.5 + 0.5)
		shards[i].scale = Vector2.ONE * sc
		shards[i].z_index = 6 if depth > 0.0 else -1
		shards[i].modulate = Color(1, 1, 1, 0.75 + 0.25 * (depth * 0.5 + 0.5))

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://elyra_hd2d"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 60:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 90:
		await process_frame
	_hide_ui(main)
	_hide_visuals(main.get_node("ElyraProto"))
	main.set_process(false)
	var vp := _build_rig()
	var holder := Node3D.new()
	holder.position = Vector3(1.1, 0, 3.1)
	root.add_child(holder)
	var spr := Sprite3D.new()
	spr.texture = vp.get_texture()
	spr.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	spr.alpha_scissor_threshold = 0.5
	spr.shaded = false
	spr.pixel_size = 3.05 / 1024.0 # bigger-than-Octopath read (~3.05 m incl halo)
	spr.position.y = 1.52
	holder.add_child(spr)
	var blob := MeshInstance3D.new()
	var disc := CylinderMesh.new()
	disc.top_radius = 0.45
	disc.bottom_radius = 0.45
	disc.height = 0.02
	disc.radial_segments = 28
	var bm := StandardMaterial3D.new()
	bm.albedo_color = Color(0, 0, 0, 0.38)
	bm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	bm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	disc.material = bm
	blob.mesh = disc
	blob.position.y = 0.06
	holder.add_child(blob)
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	var rig := main.get_node("CameraRig") as Node3D
	rig.global_position = Vector3(1.1, 0, 3.1)
	cam.size = 6.0 # closer than production 12 m: bigger character decision shot
	print("HD2D bones=", bones.size(), " shards2d=", shards.size(), " dirs=", DIRS.size())
	var ok := true
	for di in DIRS.size():
		_set_direction(DIRS[di])
		_pose(0.8 + float(di) * 0.65)
		for i in 2:
			await process_frame
		await RenderingServer.frame_post_draw
		var img := root.get_texture().get_image()
		var err := img.save_png("%s_%s.png" % [prefix, DIRS[di]])
		ok = ok and err == OK
		print("CAPTURE dir=", DIRS[di], " ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	# Hero shot: south-east facing, mid-stride.
	_set_direction("se")
	_pose(1.4)
	for i in 2:
		await process_frame
	await RenderingServer.frame_post_draw
	var hero := root.get_texture().get_image()
	var herr := hero.save_png(prefix + "_hero.png")
	print("CAPTURE hero ", "PASS" if herr == OK else "FAIL")
	quit(0 if ok and herr == OK else 1)
