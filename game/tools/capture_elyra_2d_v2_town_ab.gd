extends SceneTree
## Elyra 2D v2 in Briarford: real-renderer scale A/B (Neonyne 2026-12-28
## "Show me in the town"). Playbooks 01 §11 HD-2D, 04 pixel design.
## A = production ortho 12 m; B = bigger-character ortho 9 m (04 proposes
## 8.5-9.5 m A/B). Same sprite/world scale both shots, camera only.
## Body + 12 white shards as separate 2D layers (crystals 2D, never baked).
## Candidate capture only, not integrated. 3D Elyra proto visuals hidden.
## Usage: blazium --path . -s tools/capture_elyra_2d_v2_town_ab.gd -- <out_prefix>

const BODY := "/home/hatch/workspace/your_files/elyra-2d-mc-v2/char_elyra_mc_2d_v2_body_128x160.png"
const SHARDS := "/home/hatch/workspace/your_files/elyra-2d-mc-v2/char_elyra_mc_2d_v2_shards_128x160.png"
const CELL_H_M := 1.7 # matches NPC staging HEIGHT_M cell convention
const CELL_PX := 160.0
const FEET_PX := 156.0 # feet baseline row in cell (bbox bottom)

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

func _layer(path: String) -> Sprite3D:
	var img := Image.load_from_file(path)
	img.generate_mipmaps()
	var spr := Sprite3D.new()
	spr.texture = ImageTexture.create_from_image(img)
	spr.billboard = BaseMaterial3D.BILLBOARD_DISABLED # manual yaw: FIXED_Y billboard ate scale.y in capture 1
	spr.rotation.y = PI / 4.0 # face locked camera azimuth (01 §11 alternative)
	spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	spr.alpha_scissor_threshold = 0.5
	spr.shaded = false # shaded capture read as purple blob; identity first, blob grounds her
	spr.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	spr.pixel_size = CELL_H_M / CELL_PX
	spr.offset = Vector2(0, FEET_PX - CELL_PX * 0.5) # feet at ground
	spr.scale.y = 1.225 # 01 §11: cancel vertical-quad foreshorten (x0.816)
	spr.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	return spr

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://elyra_2d_v2_town"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 30:
		await process_frame
	print("CAPTURE_STAGE main_ready")
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 45:
		await process_frame
	_hide_ui(main)
	_hide_visuals(main.get_node("ElyraProto"))
	main.set_process(false)
	print("CAPTURE_STAGE game_started")
	var holder := Node3D.new()
	holder.position = Vector3(0, 0, 2) # Briarford plaza, town-capture framing
	root.add_child(holder)
	holder.add_child(_layer(BODY))
	var shards := _layer(SHARDS)
	shards.position = Vector3(0.014, 0, 0.014) # 2 cm toward camera, no z-fight
	shards.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	holder.add_child(shards)
	var blob := MeshInstance3D.new()
	var disc := CylinderMesh.new()
	disc.top_radius = 0.38
	disc.bottom_radius = 0.38
	disc.height = 0.02
	disc.radial_segments = 28
	var bm := StandardMaterial3D.new()
	bm.albedo_color = Color(0, 0, 0, 0.38)
	bm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	bm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	disc.material = bm
	blob.mesh = disc
	blob.position.y = 0.06
	blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	holder.add_child(blob)
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	var rig := main.get_node("CameraRig") as Node3D
	rig.global_position = Vector3(0, 0, 2)
	var ok := true
	for shot in [["a_ortho12", 12.0], ["b_ortho9", 9.0]]:
		cam.size = shot[1]
		for i in 12:
			await process_frame
		await RenderingServer.frame_post_draw
		var img := root.get_texture().get_image()
		var err := img.save_png("%s_%s.png" % [prefix, shot[0]])
		ok = ok and err == OK
		print("CAPTURE ", shot[0], " ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	quit(0 if ok else 1)
