extends Node3D
## Eclipsia integrated DEMO (candidate, 2026-12-30). Ch1 NOT READY,
## Slice Proof NOT PASSED, final art 0, POCO NOT RUN.
## Briarford street (map-planner layout: west ford/bridge, curved main
## street, Market Green, Alba's Hearth, terraces) + Elyra staging
## (Morphora decimated + halo, candidate not final) + touch controls +
## CharacterBody collision + classic iso camera (owner 2026-12-31:
## 35deg elevation, yaw 45, orthographic; not high 55deg top-down) + Dialogue
## Manager dialogue (addons/dialogue_manager, MIT) +
## save slot + updater UI. Pipeline: 640x360 Forward+ t3ssel8r-style
## (own code: depth+normal 1px outlines, convex highlight, 3-band toon,
## cloud shadows, 12fps held animation). Depth-only outline fallback
## when renderer is not Forward+ (normal texture unavailable).
## Proof: --proof=/abs/dir captures 60 temporal frames + stills, quits.

const STREET := [Vector2(-44, 8), Vector2(-34, 7), Vector2(-24, 5),
		Vector2(-14, 7), Vector2(-4, 9), Vector2(6, 5), Vector2(14, 0),
		Vector2(20, -4)]
const SPAWN := Vector3(-28, 0.1, 7)
const ENEMY_HOME := Vector3(-20, 0.1, 6)  # east street shardling
const CAM_SIZE := 10.0
const CAM_PITCH_DEG := -35.0  # classic iso elevation (owner go iso)
const CAM_YAW_DEG := 45.0  # fixed yaw: 8 drawn facings stay truthful
const VIEW_H := 360.0
const DIALOGUE_PATH := "res://dialogue/briarford_demo.dialogue"
const POINTS := {"signpost": Vector3(-25, 0, 4.2), "well": Vector3(23, 0, -6),
		"alba": Vector3(30.5, 0, -5.2)}
const POINT_NAMES := {"signpost": "Signpost", "well": "Market Well",
		"alba": "Alba's Hearth"}

var inst := {}
var mats := {}
var colliders: Array = []  # [pos, size, rot_y]
var rng := RandomNumberGenerator.new()
var player: CharacterBody3D
var model: Node3D
var halo: Node3D
var anim: AnimationPlayer
var cam: Camera3D
var rig: Node3D
var touch: CanvasLayer
var hud_status: Label
var dialogue_panel: PanelContainer
var dialogue_text: Label
var dialogue_name: Label
var choice_box: VBoxContainer
var update_panel: PanelContainer
var update_text: Label
var update_bar: ProgressBar
var update_btn: Button
var update_close_btn: Button
var manager: UpdateManager
var saves: SaveSystem
var flags := {}
var playtime := 0.0
var anim_time := 0.0
var cur_anim := ""
var slash: MeshInstance3D
var dialogue_id := ""
var dialogue_state: DialogueState
var dialogue_resource: DialogueResource
var dialogue_line: DialogueLine
var dialogue_busy := false
var near_point := ""
var proof_dir := ""
var proof_frame := -1
var draws_log: Array = []
var prims_log: Array = []
var elapsed := 0.0
var audio: Node  # EclipsiaAudio autoload (Lane 5)
var pause_menu: CanvasLayer
var step_timer := 0.0
var near_prev := ""
# Combat integration (Lane C): logic in CombatGreybox, actor illustrates,
# CombatHud is display-only here (TouchControls owns the buttons).
var combat: CombatGreybox
var quest: QuestState
var enemy: EnemyActor
var combat_hud: CombatHud
var enemy_aggro := false
var enemy_cooldown_t := 0.0
var enemy_move_elapsed := 0.0
var hitstop_t := 0.0
var slow_t := 0.0
var blink_t := 0.0
var time_scale := 1.0
var dodge_vel := Vector3.ZERO
var cur_wish_dir := Vector3.ZERO
var pending_dodge_dir := Vector3(0, 0, 1)


# ------------------------------------------------------------------ helpers
func _add(shape: String, colour: String, xf: Transform3D) -> void:
	var k := shape + "|" + colour
	if not inst.has(k):
		inst[k] = []
	inst[k].append(xf)

func box(pos: Vector3, size: Vector3, colour: String, rot_y := 0.0,
		collide := false) -> void:
	_add("box", colour, Transform3D(Basis(Vector3.UP, rot_y).scaled(size), pos))
	if collide:
		colliders.append([pos, size, rot_y])

func cyl(pos: Vector3, r: float, h: float, colour: String,
		collide := false) -> void:
	_add("cyl", colour, Transform3D(Basis().scaled(Vector3(r * 2, h, r * 2)), pos))
	if collide:
		colliders.append([pos, Vector3(r * 1.6, h, r * 1.6), 0.0])

func house(x: float, z: float, w: float, d: float, h: float, rot: float,
		wall: String, roof: String, base_y := 0.0) -> void:
	var b := Basis(Vector3.UP, rot)
	box(Vector3(x, base_y + h / 2, z), Vector3(w, h, d), wall, rot, true)
	_add("prism", roof, Transform3D(b.scaled(Vector3(w + 0.7, h * 0.55, d + 0.7)),
			Vector3(x, base_y + h + h * 0.27, z)))
	var door_off := b * Vector3(0, 0, d / 2 + 0.03)
	box(Vector3(x, base_y + 0.9, z) + door_off, Vector3(0.9, 1.8, 0.08), "#3a2a1c", rot)
	for sx in [-w * 0.28, w * 0.28]:
		var wo := b * Vector3(sx, 0, d / 2 + 0.03)
		box(Vector3(x, base_y + h * 0.62, z) + wo, Vector3(0.55, 0.65, 0.08),
				"#ffd98a", rot)

func tree(x: float, z: float, s: float, base_y := 0.0) -> void:
	cyl(Vector3(x, base_y + 0.7 * s, z), 0.14 * s, 1.4 * s, "#4a3520", true)
	_add("sphere", "#4f6423", Transform3D(
			Basis().scaled(Vector3(2.2, 2.0, 2.2) * s),
			Vector3(x, base_y + 2.2 * s, z)))
	_add("sphere", "#5d7530", Transform3D(
			Basis().scaled(Vector3(1.5, 1.3, 1.5) * s),
			Vector3(x + 0.5 * s, base_y + 2.9 * s, z - 0.3 * s)))

func toon_mat(colour: Color, tex: Texture2D = null) -> Material:
	var key := colour.to_html() + ("|t" if tex else "")
	if mats.has(key):
		return mats[key]
	var m := ShaderMaterial.new()
	m.shader = load("res://shaders/demo_toon.gdshader")
	m.set_shader_parameter("albedo", colour)
	if tex:
		m.set_shader_parameter("albedo_tex", tex)
		m.set_shader_parameter("use_tex", 1.0)
	mats[key] = m
	return m

func _flush_instances() -> void:
	var meshes := {}
	var bm := BoxMesh.new(); bm.size = Vector3.ONE; meshes["box"] = bm
	var pm := PrismMesh.new(); pm.size = Vector3.ONE; meshes["prism"] = pm
	var cm := CylinderMesh.new(); cm.top_radius = 0.5; cm.bottom_radius = 0.5
	cm.height = 1.0; cm.radial_segments = 14; meshes["cyl"] = cm
	var sm := SphereMesh.new(); sm.radius = 0.5; sm.height = 1.0
	sm.radial_segments = 8; sm.rings = 4; meshes["sphere"] = sm
	var total := 0
	for k in inst:
		var parts: PackedStringArray = k.split("|")
		var mm := MultiMesh.new()
		mm.transform_format = MultiMesh.TRANSFORM_3D
		mm.mesh = meshes[parts[0]]
		mm.instance_count = inst[k].size()
		for i in inst[k].size():
			mm.set_instance_transform(i, inst[k][i])
		var mmi := MultiMeshInstance3D.new()
		mmi.multimesh = mm
		mmi.material_override = toon_mat(Color(parts[1]))
		add_child(mmi)
		total += inst[k].size()
	print("DEMO town groups=", inst.size(), " instances=", total,
			" colliders=", colliders.size())

func _build_colliders() -> void:
	var body := StaticBody3D.new()
	body.name = "TownCollision"
	add_child(body)
	# ground + terraces (walkable tops)
	for spec in [[Vector3(0, -0.55, 0), Vector3(110, 1, 78), 0.0],
			[Vector3(8, 0.8, -26), Vector3(76, 1.6, 18), 0.0],
			[Vector3(43, 1.6, -10), Vector3(18, 3.2, 34), 0.0],
			[Vector3(-36, 0.35, 7.5), Vector3(11, 0.35, 3.4), 0.0]]:
		colliders.append(spec)
	# stair ramps (invisible slopes over visual steps)
	for spec in [[Vector3(30, 0.8, -19.5), Vector3(3.2, 0.3, 7.0), 0.0],
			[Vector3(37.0, 2.4, -24), Vector3(7.0, 0.3, 3.2), 0.0]]:
		var cs := CollisionShape3D.new()
		var bs := BoxShape3D.new(); bs.size = spec[1]
		cs.shape = bs
		cs.position = spec[0]
		cs.rotation.x = -0.22 if spec[1].z > spec[1].x else 0.0
		cs.rotation.z = 0.22 if spec[1].x > spec[1].z else 0.0
		body.add_child(cs)
	for c in colliders:
		var cs := CollisionShape3D.new()
		var bs := BoxShape3D.new(); bs.size = c[1]
		cs.shape = bs
		cs.position = c[0]
		cs.rotation.y = c[2]
		body.add_child(cs)

# ------------------------------------------------------------------ town
func _build_town() -> void:
	box(Vector3(0, -0.55, 0), Vector3(104, 1, 72), "#6d7a35")
	box(Vector3(-16, -0.04, 16), Vector3(56, 0.1, 26), "#77843c")
	box(Vector3(24, -0.03, 14), Vector3(40, 0.1, 24), "#71803a")
	# river west + ford bridge (entry anchor); river banks collide
	box(Vector3(-36, 0, 0), Vector3(9, 0.22, 72), "#3d6f8e")
	box(Vector3(-31.2, 0.02, 0), Vector3(1.6, 0.3, 72), "#9a8a68")
	box(Vector3(-40.8, 0.02, 0), Vector3(1.6, 0.3, 72), "#9a8a68")
	box(Vector3(-36, 0.35, 7.5), Vector3(11, 0.35, 3.4), "#8a6f4d")
	for i in range(-5, 6):
		box(Vector3(-36 + i, 0.85, 5.95), Vector3(0.18, 0.8, 0.18), "#5d4630", 0, true)
		box(Vector3(-36 + i, 0.85, 9.05), Vector3(0.18, 0.8, 0.18), "#5d4630", 0, true)
	box(Vector3(-36, 1.2, 5.95), Vector3(11, 0.15, 0.15), "#5d4630")
	box(Vector3(-36, 1.2, 9.05), Vector3(11, 0.15, 0.15), "#5d4630")
	box(Vector3(-30.5, 1.6, 4.6), Vector3(0.7, 3.2, 0.7), "#7d7466", 0, true)
	box(Vector3(-30.5, 1.6, 10.4), Vector3(0.7, 3.2, 0.7), "#7d7466", 0, true)
	box(Vector3(-30.5, 3.4, 7.5), Vector3(0.6, 0.5, 6.6), "#5d4630")
	# curved main street ribbon + cobble speckle
	for i in STREET.size() - 1:
		var a: Vector2 = STREET[i]; var b: Vector2 = STREET[i + 1]
		var mid: Vector2 = (a + b) / 2.0; var dir: Vector2 = b - a
		box(Vector3(mid.x, 0.04, mid.y), Vector3(dir.length() + 1.5, 0.12, 4.2),
				"#a68d5f", -atan2(dir.y, dir.x))
	for i in 220:
		var t := rng.randf()
		var seg := mini(int(t * (STREET.size() - 1)), STREET.size() - 2)
		var p: Vector2 = STREET[seg].lerp(STREET[seg + 1],
				t * (STREET.size() - 1) - seg)
		p += Vector2(rng.randf_range(-1.6, 1.6), rng.randf_range(-1.6, 1.6))
		box(Vector3(p.x, 0.11, p.y), Vector3(0.5, 0.04, 0.5),
				"#b39d6e" if i % 3 == 0 else "#97835c", rng.randf() * 0.6)
	# Market Green + stalls ring + well
	cyl(Vector3(23, 0.05, -6), 9.5, 0.12, "#7f9046")
	cyl(Vector3(23, 0.1, -6), 4.2, 0.14, "#b09a68")
	cyl(Vector3(23, 0.55, -6), 0.9, 1.1, "#878579", true)
	cyl(Vector3(23, 2.2, -6), 0.16, 2.6, "#5d4630")
	box(Vector3(23, 3.3, -6), Vector3(2.2, 0.15, 1.6), "#8a4a34")
	for k in 8:
		var ang := TAU * k / 8.0 + 0.35
		var sx := 23 + cos(ang) * 7.2; var sz := -6 + sin(ang) * 7.2
		box(Vector3(sx, 0.55, sz), Vector3(2.2, 1.1, 1.4), "#c9b48a", -ang, true)
		box(Vector3(sx, 1.45, sz), Vector3(2.6, 0.18, 1.9),
				["#9c4034", "#4a6b8a", "#7a5a9c", "#b07a2e"][k % 4], -ang)
		box(Vector3(sx, 1.15, sz), Vector3(0.5, 0.35, 0.5),
				["#c94f38", "#e0a83c", "#7a9c4a"][k % 3], -ang)
	# Alba's Hearth anchor
	house(34, -9, 9, 7, 5.2, -0.18, "#e0cfa8", "#8a4a34")
	box(Vector3(34, 6.9, -9), Vector3(0.8, 2.2, 0.8), "#878579")
	box(Vector3(29.8, 1.3, -5.6), Vector3(3.4, 0.2, 2.2), "#7a5a3c", -0.18)
	# terraces + stairs (world height)
	box(Vector3(8, 0.8, -26), Vector3(76, 1.6, 18), "#66743a")
	box(Vector3(8, 0.75, -17.2), Vector3(76, 1.5, 0.8), "#8a7a5c")
	box(Vector3(43, 1.6, -10), Vector3(18, 3.2, 34), "#5f6e36")
	box(Vector3(34.2, 1.55, -10), Vector3(0.8, 3.1, 34), "#847454")
	for i in 8:
		box(Vector3(30, 0.1 + i * 0.2, -16.6 - i * 0.75),
				Vector3(3.2, 0.2 + i * 0.4, 0.8), "#9a8a68")
	for i in 8:
		box(Vector3(38.4 + i * 0.75, 1.7 + i * 0.2, -24),
				Vector3(0.8, 0.2 + i * 0.4, 3.2), "#9a8a68")
	# irregular plots (map-planner, not grid)
	var plots := [[-26, -2, 5, 4.5, 3.4, 0.12], [-13, -1, 5.5, 4.5, 3.8, 0.3],
			[0, 0, 5, 4.5, 3.5, 0.18], [11, -6, 4.5, 4, 3.2, 0.4],
			[17, 6, 4.5, 4, 3.0, 0.22], [28, 4, 5, 4.5, 3.7, -0.3],
			[18, -15, 5, 4, 3.3, 0.1], [-22, -9, 5, 4.5, 3.4, -0.35],
			[-10, -10, 4.5, 4, 3.0, 0.25], [2, -9, 5.5, 4.5, 3.9, -0.08],
			[14, 12, 5, 4, 3.6, -0.15], [-20, 14, 5, 4.5, 3.4, -0.2],
			[-4, 15, 5.5, 4.5, 3.7, 0.1], [8, 13, 4.5, 4, 3.2, 0.35]]
	var walls := ["#d8c8a4", "#cbb894", "#e2d4b2", "#c4b294"]
	var roofs := ["#8a4a34", "#6e4a3a", "#9c5a3c", "#5d5a52"]
	for i in plots.size():
		var p: Array = plots[i]
		house(p[0], p[1], p[2], p[3], p[4], p[5], walls[i % 4], roofs[i % 4])
	house(-6, -27, 5, 4.5, 3.5, 0.15, walls[1], roofs[0], 1.6)
	house(6, -29, 5.5, 4.5, 3.9, -0.2, walls[2], roofs[2], 1.6)
	house(18, -27, 4.5, 4, 3.2, 0.3, walls[0], roofs[1], 1.6)
	house(44, -16, 5, 4.5, 3.6, -0.15, walls[3], roofs[0], 3.2)
	house(45, -2, 5.5, 4.5, 4.0, 0.2, walls[1], roofs[3], 3.2)
	# lamps, trees, props, signpost
	for i in STREET.size():
		var s: Vector2 = STREET[i]
		cyl(Vector3(s.x, 1.3, s.y - 2.8), 0.09, 2.6, "#3c3430", true)
		box(Vector3(s.x, 2.75, s.y - 2.8), Vector3(0.42, 0.42, 0.42), "#f2c14e")
	var trees := [[-28, 16], [30, 10], [12, -13], [-27, -16], [36, 6],
			[-44, -8], [-46, 18], [0, -26], [24, -30], [46, -24],
			[-18, 20], [16, 20], [-16, 12], [4, -14]]
	for t in trees:
		var by := 0.0
		if t[1] < -17: by = 1.6
		if t[0] > 35: by = 3.2
		tree(t[0], t[1], rng.randf_range(0.9, 1.35), by)
	for p in [Vector3(-23, 0.3, 3.4), Vector3(18.5, 0.3, -1.5),
			Vector3(27.5, 0.3, -10.5)]:
		box(p, Vector3(0.6, 0.6, 0.6), "#8a6a42", 0.4, true)
		cyl(p + Vector3(0.8, 0.05, 0.3), 0.32, 0.7, "#6e5232", true)
	cyl(Vector3(-25, 0.8, 4.2), 0.09, 1.6, "#5d4630", true)
	box(Vector3(-25, 1.45, 4.2), Vector3(1.3, 0.35, 0.08), "#8a6f4d", 0.5)
	box(Vector3(-25, 1.05, 4.2), Vector3(1.0, 0.3, 0.08), "#7a5f3d", -0.4)
	# grass tufts / flowers (detail density, calm)
	for i in 260:
		var gx := rng.randf_range(-30, 34); var gz := rng.randf_range(-16, 22)
		box(Vector3(gx, 0.16, gz), Vector3(0.16, 0.32, 0.16),
				"#7f9c46" if i % 5 else "#d8b84a", rng.randf())

# ------------------------------------------------------------------ setup
func _apply_toon(node: Node) -> int:
	var n := 0
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh:
			for s in mi.mesh.get_surface_count():
				var mat := mi.get_surface_override_material(s)
				if mat == null:
					mat = mi.mesh.surface_get_material(s)
				var col := Color.WHITE
				var tex: Texture2D = null
				if mat is BaseMaterial3D:
					col = (mat as BaseMaterial3D).albedo_color
					tex = (mat as BaseMaterial3D).albedo_texture
				mi.set_surface_override_material(s, toon_mat(col, tex))
				n += 1
	for c in node.get_children():
		n += _apply_toon(c)
	return n

func _find_anim(node: Node) -> AnimationPlayer:
	if node is AnimationPlayer:
		return node
	for c in node.get_children():
		var r := _find_anim(c)
		if r:
			return r
	return null

func _load_glb(path: String) -> Node3D:
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(ProjectSettings.globalize_path(path), state)
	if err != OK:
		# exported APK: resource is packed, load via PackedScene import path
		var res := load(path)
		if res is PackedScene:
			return (res as PackedScene).instantiate()
		push_error("DEMO GLB load failed %s err=%d" % [path, err])
		return Node3D.new()
	return doc.generate_scene(state)

func _ready() -> void:
	rng.seed = 7
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--proof="):
			proof_dir = a.trim_prefix("--proof=")
	print("DEMO start method=", RenderingServer.get_current_rendering_method(),
			" driver=", RenderingServer.get_current_rendering_driver_name(),
			" viewport=", get_viewport().get_visible_rect().size)
	# environment + sun
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.55, 0.72, 0.85)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.85, 0.88, 0.95)
	env.ambient_light_energy = 0.55
	env.tonemap_mode = Environment.TONE_MAPPER_LINEAR
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-55, -35, 0)
	sun.light_color = Color("#ffd9a0")
	sun.light_energy = 1.2
	sun.shadow_enabled = true
	sun.shadow_blur = 0.0
	sun.directional_shadow_max_distance = 70.0
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_2_SPLITS
	add_child(sun)
	_build_town()
	_flush_instances()
	_build_colliders()
	# player: CharacterBody + Elyra staging model + halo + contact shadow
	player = CharacterBody3D.new()
	player.position = SPAWN
	player.floor_snap_length = 0.4
	var cs := CollisionShape3D.new()
	var cap := CapsuleShape3D.new()
	cap.radius = 0.32
	cap.height = 1.5
	cs.shape = cap
	cs.position.y = 0.75
	player.add_child(cs)
	add_child(player)
	model = _load_glb("res://assets/models/elyra_staging.glb")
	model.scale = Vector3.ONE * 1.2  # identity-first readability @640
	player.add_child(model)
	print("DEMO elyra toon surfaces=", _apply_toon(model))
	anim = _find_anim(model)
	print("DEMO anims=", anim.get_animation_list() if anim else "NONE")
	halo = _load_glb("res://assets/models/elyra_halo.glb")
	halo.position = Vector3(0, 2.2, 0)
	player.add_child(halo)
	_apply_toon(halo)
	var blob := MeshInstance3D.new()
	var pm := PlaneMesh.new()
	pm.size = Vector2(0.95, 0.95)
	var bm := StandardMaterial3D.new()
	bm.albedo_color = Color(0, 0, 0, 0.35)
	bm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	bm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	pm.material = bm
	blob.mesh = pm
	blob.position.y = 0.03
	player.add_child(blob)
	slash = MeshInstance3D.new()
	var qm := QuadMesh.new()
	qm.size = Vector2(1.5, 0.28)
	var sm2 := StandardMaterial3D.new()
	sm2.albedo_color = Color(0.72, 0.4, 1.0, 1.0)
	sm2.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	sm2.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	qm.material = sm2
	slash.mesh = qm
	slash.position = Vector3(0.55, 1.05, 0.35)
	slash.rotation.z = -0.7
	slash.visible = false
	player.add_child(slash)
	# camera rig: classic iso ortho 35/45, texel-snapped in _process
	rig = Node3D.new()
	rig.rotation_degrees = Vector3(CAM_PITCH_DEG, CAM_YAW_DEG, 0)
	add_child(rig)
	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = CAM_SIZE
	cam.near = 0.05
	cam.far = 220.0
	cam.position = Vector3(0, 0, 90)
	cam.current = true
	rig.add_child(cam)
	# screen outline quad (Forward+ depth+normal, else depth-only)
	var quad := MeshInstance3D.new()
	var q := QuadMesh.new()
	q.size = Vector2(2, 2)
	quad.mesh = q
	quad.extra_cull_margin = 16384.0
	var om := ShaderMaterial.new()
	var method := RenderingServer.get_current_rendering_method()
	om.shader = load("res://shaders/demo_outline.gdshader" if method == "forward_plus"
			else "res://shaders/demo_outline_depth.gdshader")
	om.render_priority = 100
	quad.material_override = om
	cam.add_child(quad)
	print("DEMO outline=", "depth+normal" if method == "forward_plus" else "depth-only")
	# touch + HUD + dialogue + updater UI
	touch = load("res://scripts/demo/touch_controls.gd").new()
	add_child(touch)
	touch.attack_pressed.connect(_on_attack)
	touch.interact_pressed.connect(_on_interact)
	touch.dodge_pressed.connect(_on_dodge)
	audio = get_node_or_null("/root/EclipsiaAudio")
	saves = SaveSystem.new()
	manager = UpdateManager.new()
	_build_hud()
	if audio:
		audio.set_music_state("explore")
		audio.set_ambience("briarford_day")
		print("AUDIO wired ", audio.bus_report())
	manager.update_available.connect(_on_update_available)
	manager.update_downloaded.connect(func(vc: int) -> void:
		update_text.text = "Update %d downloaded — restart to apply." % vc
		update_btn.visible = false)
	manager.update_failed.connect(func(r: String) -> void:
		update_text.text = "Update check failed: " + r)
	manager.update_progress_detail.connect(func(info: Dictionary) -> void:
		update_bar.max_value = 100.0
		update_bar.value = float(info.get("percent", 0.0))
		var eta := float(info.get("eta_sec", -1.0))
		update_text.text = "Downloading… %s (%.0f%%)%s%s" % [
			String(info.get("text", "")), float(info.get("percent", 0.0)),
			"  " + UpdateClient.format_bytes(int(info.get("speed_bps", 0))) + "/s"
				if float(info.get("speed_bps", 0.0)) > 0.0 else "",
			"  ETA %ds" % int(ceil(eta)) if eta >= 0.0 else ""])
	manager.update_required.connect(func(vc: int, size_bytes: int,
			version: String, reason: String) -> void:
		update_panel.visible = true
		update_btn.visible = false
		update_close_btn.visible = false  # forced: no dismiss
		update_text.text = "Update required: %s (code %d, %s). %s" % [
			version, vc, UpdateClient.format_bytes(size_bytes), reason])
	if proof_dir == "" and saves.has_save(0):
		var r := saves.load_slot(0)
		if r.get("ok", false):
			player.position = SaveSystem.state_position(r.data)
			flags = (r.data.get("flags", {}) as Dictionary).duplicate()
			_set_status("Save loaded (slot 1).")
	# Combat/quest share the SAME flags dict DialogueState writes and
	# SaveSystem persists; created only after save-load flags are final.
	combat = CombatGreybox.new(flags)
	quest = QuestState.new(flags)
	enemy = EnemyActor.new()
	enemy.position = ENEMY_HOME
	enemy.scale = Vector3.ONE * 1.3  # readability at iso 640
	add_child(enemy)
	enemy.setup(ENEMY_HOME)
	if bool(flags.get("hook_shardling_down", false)):
		combat.enemy_hp = 0
		enemy.set_down()
	combat_hud = CombatHud.new()
	combat_hud.show_buttons = false  # before add_child: touch owns buttons
	add_child(combat_hud)
	combat_hud.update_from(combat, quest, _objective_override())
	dialogue_state = DialogueState.new(flags)
	dialogue_resource = load(DIALOGUE_PATH) as DialogueResource
	if dialogue_resource == null:
		push_error("DEMO dialogue resource failed to load: " + DIALOGUE_PATH)
	else:
		print("DEMO dialogue cues=", dialogue_resource.get_cues())
	if proof_dir != "":
		proof_frame = 0
		DirAccess.make_dir_recursive_absolute(proof_dir + "/frames")

func _build_hud() -> void:
	var layer := CanvasLayer.new()
	layer.layer = 5
	add_child(layer)
	var root := Control.new()  # theme root
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	EclipsiaTheme.apply(root)
	layer.add_child(root)
	hud_status = Label.new()
	hud_status.position = Vector2(212, 40)  # clear of combat HUD panel
	hud_status.add_theme_font_size_override("font_size", 13)
	hud_status.add_theme_color_override("font_shadow_color", Color.BLACK)
	hud_status.text = "Briarford — Market Green ahead"
	EclipsiaTheme.skin_objective(hud_status)
	root.add_child(hud_status)
	var menu_btn := Button.new()
	menu_btn.text = "MENU"
	menu_btn.position = Vector2(288, 6)
	menu_btn.custom_minimum_size = Vector2(64, 24)
	menu_btn.pressed.connect(func() -> void: pause_menu.open())
	root.add_child(menu_btn)
	pause_menu = load("res://scripts/ui/pause_menu.gd").new()
	add_child(pause_menu)
	pause_menu.text_scale_changed.connect(func(scale: float) -> void: EclipsiaTheme.apply(root, scale))
	var save_btn := Button.new()
	save_btn.text = "SAVE"
	save_btn.position = Vector2(408, 6)
	save_btn.custom_minimum_size = Vector2(76, 30)
	save_btn.pressed.connect(func() -> void: _save_game("Saved."))
	root.add_child(save_btn)
	var upd_btn := Button.new()
	upd_btn.text = "UPDATE"
	upd_btn.position = Vector2(492, 6)
	upd_btn.custom_minimum_size = Vector2(140, 30)
	upd_btn.pressed.connect(func() -> void:
		update_panel.visible = true
		update_text.text = "Checking for update…"
		manager.check_for_update())
	root.add_child(upd_btn)
	# dialogue balloon
	dialogue_panel = PanelContainer.new()
	dialogue_panel.position = Vector2(70, 218)
	dialogue_panel.size = Vector2(500, 104)
	dialogue_panel.visible = false
	root.add_child(dialogue_panel)
	var dv := VBoxContainer.new()
	dialogue_panel.add_child(dv)
	dialogue_name = Label.new()
	dialogue_name.add_theme_font_size_override("font_size", 14)
	dv.add_child(dialogue_name)
	dialogue_text = Label.new()
	dialogue_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	dialogue_text.add_theme_font_size_override("font_size", 15)
	dv.add_child(dialogue_text)
	choice_box = VBoxContainer.new()
	dv.add_child(choice_box)
	EclipsiaTheme.skin_dialogue(dialogue_panel, dialogue_name, dialogue_text)
	# updater panel
	update_panel = PanelContainer.new()
	update_panel.position = Vector2(160, 78)
	update_panel.size = Vector2(320, 196)
	update_panel.visible = false
	root.add_child(update_panel)
	var uv := VBoxContainer.new()
	update_panel.add_child(uv)
	var title := Label.new()
	title.text = "Eclipsia Updater"
	uv.add_child(title)
	update_text = Label.new()
	update_text.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	update_text.text = "No update checked yet."
	uv.add_child(update_text)
	update_bar = ProgressBar.new()
	update_bar.custom_minimum_size = Vector2(270, 16)
	uv.add_child(update_bar)
	update_btn = Button.new()
	update_btn.text = "Download update"
	update_btn.visible = false
	update_btn.pressed.connect(func() -> void:
		update_text.text = "Downloading…"
		manager.download_pending())
	uv.add_child(update_btn)
	var chan_btn := Button.new()
	chan_btn.text = "Channel: " + manager.channel
	chan_btn.pressed.connect(func() -> void:
		var chans := ["stable", "beta", "preview", "internal"]
		var next: String = chans[(chans.find(manager.channel) + 1) % chans.size()]
		if manager.set_channel(next):
			chan_btn.text = "Channel: " + manager.channel
			update_text.text = "Channel set to %s. Tap UPDATE to check." % next)
	uv.add_child(chan_btn)
	update_close_btn = Button.new()
	update_close_btn.text = "Close"
	update_close_btn.pressed.connect(func() -> void: update_panel.visible = false)
	uv.add_child(update_close_btn)

func _set_status(t: String) -> void:
	hud_status.text = t

func _save_game(msg: String) -> void:
	var r := saves.save_slot(0, SaveSystem.make_state(player.position,
			player.rotation.y, flags, "briarford_demo", int(playtime)))
	_set_status(msg if r.get("ok", false) else "Save failed: " + str(r.get("error", "?")))
	if audio and r.get("ok", false):
		audio.play_ui("sfx_save_confirm")
	print("DEMO save ok=", r.get("ok", false))

func _on_update_available(vc: int, size_bytes: int, version: String) -> void:
	update_panel.visible = true
	if audio:
		audio.play_ui("sfx_ui_confirm")
	update_text.text = "Update available: %s (code %d, %.1f KB). Download?" % [
			version, vc, size_bytes / 1024.0]
	update_btn.visible = true

# ------------------------------------------------------------------ gameplay
func _objective_override() -> String:
	if combat == null or enemy == null:
		return ""
	if combat.enemy_hp <= 0 or not enemy.alive:
		return "Shardling cleansed — Market Green ahead"
	if not enemy_aggro:
		return "East street: corrupted shardling ahead — ATK to fight, DODGE the red telegraph"
	return "Shardling — break its stagger"


func _set_music(context: String) -> void:
	if audio:
		var state := CombatAudioMap.music_for(context)
		if state != "":
			audio.set_music_state(state)


func _soft_lock() -> void:
	if enemy == null or not enemy.alive:
		return
	var to := enemy.global_position - player.position
	to.y = 0.0
	if to.length() <= 3.5 and to.length() > 0.01:
		player.rotation.y = atan2(to.x, to.z)


func _press_combat(action: String) -> void:
	if dialogue_id != "" or combat == null:
		return
	if action in ["atk", "heavy"]:
		_soft_lock()
	elif action == "dodge":
		pending_dodge_dir = cur_wish_dir if cur_wish_dir.length() > 0.05 \
				else Vector3(sin(player.rotation.y), 0,
						cos(player.rotation.y))
	_handle_combat_events(combat.press(action))


func _on_attack() -> void:
	_press_combat("atk")


func _on_heavy() -> void:
	_press_combat("heavy")


func _on_dodge() -> void:
	_press_combat("dodge")


func _unhandled_input(event: InputEvent) -> void:
	if dialogue_id != "":
		return
	if event is InputEventKey:
		var k := event as InputEventKey
		if not k.pressed or k.echo:
			return
		match k.keycode:
			KEY_J:
				_on_attack()
			KEY_L:
				_on_heavy()
			KEY_K, KEY_SHIFT:
				_on_dodge()


func _handle_combat_events(events: Array) -> void:
	for e in events:
		var ev := str(e)
		var sfx := CombatAudioMap.sfx_for(ev)
		if sfx != "" and audio:
			audio.play_sfx(sfx)
		if ev.begins_with("move_started:"):
			var move := ev.trim_prefix("move_started:")
			if move in ["light1", "light2", "light3", "heavy",
					"shard_dash"]:
				_play_anim("Held_Pose", true)
			elif move == "dodge":
				dodge_vel = pending_dodge_dir * 9.0
		elif ev == "telegraph_started":
			enemy_move_elapsed = 0.0
		elif ev.begins_with("hitstop:"):
			hitstop_t = maxf(hitstop_t,
					float(ev.trim_prefix("hitstop:")))
		elif ev == "slow_time":
			slow_t = 0.6
		elif ev.begins_with("hit:"):
			if enemy:
				enemy.flash_hit()
		elif ev == "enemy_broken":
			if enemy:
				enemy.set_broken(true)
			_set_status("Shardling broken — strike now!")
		elif ev == "enemy_recovered":
			if enemy:
				enemy.set_broken(false)
		elif ev == "enemy_down":
			if enemy:
				enemy.set_down()
			enemy_aggro = false
			flags["hook_shardling_down"] = true
			_set_music("explore")
			_set_status("Shardling cleansed — Market Green ahead")
		elif ev.begins_with("player_hurt:"):
			blink_t = 0.6
			_set_status("Shardling hits Elyra — HP %d/%d" % [
					combat.player_hp, combat.player_max_hp])
		elif ev == "player_down":
			_respawn_player()


func _respawn_player() -> void:
	player.position = SPAWN
	player.velocity = Vector3.ZERO
	dodge_vel = Vector3.ZERO
	combat.reset_encounter(true)
	if enemy:
		enemy.reset_actor()
	enemy_aggro = false
	enemy_cooldown_t = 0.0
	enemy_move_elapsed = 0.0
	hitstop_t = 0.0
	slow_t = 0.0
	blink_t = 0.0
	if model:
		model.visible = true
	slash.visible = false
	_set_music("explore")
	_set_status("Elyra wakes at the ford…")


func _step_enemy(sdt: float) -> void:
	if enemy == null or combat == null or not enemy.alive:
		return
	var to_player := player.position - enemy.global_position
	to_player.y = 0.0
	var dist := to_player.length()
	if enemy_aggro and dist > 16.0:  # leash: deaggro, walk home
		enemy_aggro = false
		_set_music("explore")
	if not enemy_aggro and dist <= 7.0 and combat.enemy_hp > 0:
		enemy_aggro = true
		_set_music("field_fight")
	enemy_cooldown_t = maxf(0.0, enemy_cooldown_t - sdt)
	var vel := Vector3.ZERO
	if enemy_aggro:
		enemy.face_toward(player.position, sdt)
		if dist > 1.9 and dist > 0.01:
			vel = to_player.normalized() * 2.2
		if dist <= 2.3 and enemy_cooldown_t <= 0.0 \
				and combat.enemy_phase() == "idle" \
				and combat.enemy_broken_t <= 0.0:
			var events := combat.enemy_attack()
			if "telegraph_started" in events:
				enemy_cooldown_t = 1.6
			_handle_combat_events(events)
	else:
		var to_home := enemy.home_position - enemy.global_position
		to_home.y = 0.0
		if to_home.length() > 0.15:
			enemy.face_toward(enemy.home_position, sdt)
			vel = to_home.normalized() * 1.6
	enemy.velocity.x = vel.x * time_scale
	enemy.velocity.z = vel.z * time_scale
	enemy.velocity.y = -9.8 if not enemy.is_on_floor() else -0.5
	enemy.move_and_slide()
	if combat.enemy_hp <= 0:
		enemy.set_combat_phase("down")
	elif combat.enemy_broken_t > 0.0:
		enemy.set_combat_phase("broken", 0.0)
	else:
		var tele := float(CombatGreybox.FRAME_DATA["enemy_swipe"][
				"telegraph"])
		enemy.set_combat_phase(combat.enemy_phase(),
				clampf(enemy_move_elapsed / tele, 0.0, 1.0))

func _on_interact() -> void:
	if dialogue_id != "":
		_advance_dialogue()
	elif near_point != "":
		_start_dialogue(near_point)

func _start_dialogue(id: String) -> void:
	if dialogue_id != "" or dialogue_busy or dialogue_resource == null:
		return
	dialogue_id = id
	dialogue_panel.visible = true
	if audio:
		audio.play_ui("sfx_interact_confirm")
		audio.duck_for_dialogue(true)
	await _fetch_dialogue_line(id)


func _fetch_dialogue_line(key: String) -> void:
	# Wait (never Skip) so flag mutations in dialogue always run.
	dialogue_busy = true
	var line: DialogueLine = await DialogueManager.get_next_dialogue_line(
			dialogue_resource, key, [dialogue_state],
			DMConstants.MutationBehaviour.Wait)
	dialogue_busy = false
	if line == null:
		_end_dialogue()
		return
	if line.text == "" and line.responses.is_empty() \
			and line.next_id != "" and line.next_id != "END":
		await _fetch_dialogue_line(line.next_id)  # response-carrier line
		return
	dialogue_line = line
	_show_line()


func _show_line() -> void:
	dialogue_name.text = dialogue_line.character
	dialogue_text.text = dialogue_line.text
	for c in choice_box.get_children():
		c.queue_free()
	for response in dialogue_line.responses:
		var b := Button.new()
		b.text = response.text
		b.pressed.connect(func() -> void: _choose_response(response))
		choice_box.add_child(b)


func _advance_dialogue() -> void:
	if dialogue_busy or dialogue_line == null:
		return
	if not dialogue_line.responses.is_empty():
		return  # a choice is required; USE does not skip it
	if dialogue_line.next_id == "" or dialogue_line.next_id == "END":
		_end_dialogue()
		return
	if audio:
		audio.play_ui("sfx_dialogue_advance")
	await _fetch_dialogue_line(dialogue_line.next_id)


func _choose_response(response: DialogueResponse) -> void:
	if dialogue_busy:
		return
	if audio:
		audio.play_ui("sfx_ui_choice")
	await _fetch_dialogue_line(response.next_id)


# Proof/smoke hook: choose a visible response by its exact text.
func _choose(choice: String) -> bool:
	if dialogue_line == null:
		return false
	for response in dialogue_line.responses:
		if response.text == choice:
			await _choose_response(response)
			return true
	return false


func _end_dialogue() -> void:
	dialogue_id = ""
	dialogue_line = null
	dialogue_panel.visible = false
	if audio:
		audio.duck_for_dialogue(false)
	_set_status("Choice saved.")
	_save_game("Progress saved.")


func _play_anim(name: String, restart := false) -> void:
	if anim == null or not anim.has_animation(name):
		return
	if cur_anim != name or restart:
		cur_anim = name
		anim_time = 0.0
		anim.play(name)
		anim.pause()

func _physics_process(delta: float) -> void:
	if proof_dir != "":
		return  # proof drives deterministically in _process
	_step(delta)

func _step(delta: float) -> void:
	playtime += delta
	# Local timescale (never Engine.time_scale): hitstop 0.05 wins over
	# slow-time 0.35; both timers run on real delta.
	time_scale = 1.0
	if slow_t > 0.0:
		time_scale = 0.35
		slow_t = maxf(0.0, slow_t - delta)
	if hitstop_t > 0.0:
		time_scale = 0.05
		hitstop_t = maxf(0.0, hitstop_t - delta)
	var sdt := delta * time_scale
	elapsed += sdt
	var mv: Vector2 = touch.move_vector
	var kb := Vector2(
			Input.get_axis("ui_left", "ui_right"),
			Input.get_axis("ui_up", "ui_down"))
	if kb.length() > 0.1:
		mv = kb.limit_length(1.0)
	if dialogue_id != "":
		mv = Vector2.ZERO
	# camera-relative ground movement (dimetric yaw 45)
	var right := cam.global_transform.basis.x
	right.y = 0
	right = right.normalized()
	var fwd := -cam.global_transform.basis.z
	fwd.y = 0
	fwd = fwd.normalized()
	var wish := (right * mv.x - fwd * mv.y)
	cur_wish_dir = wish.normalized() if mv.length() > 0.05 else Vector3.ZERO
	var speed := 4.4 * mv.length()
	if combat != null and combat.phase() in ["startup", "active"] \
			and combat.current_move() in ["light1", "light2", "light3",
					"heavy", "shard_dash"]:
		speed *= 0.5  # committed swing: move speed halved
	if mv.length() > 0.25 and dialogue_id == "":
		step_timer -= sdt
		if step_timer <= 0.0:
			step_timer = 0.36
			if audio:
				audio.play_sfx("step_stone")
	var base_vel := Vector3.ZERO
	if mv.length() > 0.05:
		var dir := wish.normalized()
		base_vel = dir * speed
		player.rotation.y = lerp_angle(player.rotation.y,
				atan2(dir.x, dir.z), 1.0 - exp(-12.0 * sdt))
	player.velocity.x = (base_vel.x + dodge_vel.x) * time_scale
	player.velocity.z = (base_vel.z + dodge_vel.z) * time_scale
	player.velocity.y = -9.8 if not player.is_on_floor() else -0.5
	player.move_and_slide()
	dodge_vel *= exp(-5.0 * sdt)
	if dodge_vel.length() < 0.05:
		dodge_vel = Vector3.ZERO
	player.position.x = clampf(player.position.x, -47, 51)
	player.position.z = clampf(player.position.z, -34, 34)
	# combat logic + enemy AI (frozen during dialogue)
	if dialogue_id == "" and combat != null and enemy != null:
		var to_enemy := enemy.global_position - player.position
		to_enemy.y = 0.0
		var dist := to_enemy.length()
		var facing := Vector3(sin(player.rotation.y), 0,
				cos(player.rotation.y))
		var dot := facing.dot(to_enemy.normalized()) if dist > 0.01 else 1.0
		combat.enemy_in_range = enemy.alive and dist <= 2.4 \
				and (dot > 0.2 or dist <= 1.2)
		combat.enemy_can_hit = dist <= 2.6
		if combat.enemy_phase() != "idle":
			enemy_move_elapsed += sdt
		_handle_combat_events(combat.tick(sdt))
		if combat.enemy_phase() == "idle":
			enemy_move_elapsed = 0.0
		_step_enemy(sdt)
	elif enemy != null:
		enemy.velocity = Vector3.ZERO
	slash.visible = combat != null and combat.shards_visible()
	# player hurt blink (real delta, visual only)
	if blink_t > 0.0:
		blink_t = maxf(0.0, blink_t - delta)
		if model:
			model.visible = blink_t <= 0.0 \
					or int(blink_t / 0.08) % 2 == 0
	# animation: Held_Pose while an attack move runs, else idle/walk/run,
	# 12fps held frames
	var attacking: bool = combat != null and combat.current_move() in [
			"light1", "light2", "light3", "heavy", "shard_dash"]
	if not attacking:
		var sp := Vector2(player.velocity.x,
				player.velocity.z).length() / maxf(time_scale, 0.01)
		_play_anim("Idle" if sp < 0.2 else ("Walk_Forward" if sp < 3.0
				else "Run_Forward"))
	if anim and cur_anim != "":
		anim_time += sdt
		var length := anim.get_animation(cur_anim).length
		var held: float = floor(anim_time * 12.0) / 12.0
		anim.seek(fmod(held, length), true)
	halo.position.y = 2.2 + sin(elapsed * 2.2) * 0.045
	halo.rotation.y += sdt * 0.5
	# interact proximity
	near_point = ""
	for id in POINTS:
		if player.position.distance_to(POINTS[id]) < 2.6:
			near_point = id
	if near_point != "" and near_prev == "" and dialogue_id == "" and audio:
		audio.play_ui("sfx_interact_prompt")
	near_prev = near_point
	touch.interact_enabled = near_point != "" or dialogue_id != ""
	if near_point != "" and dialogue_id == "":
		_set_status("USE: " + str(POINT_NAMES[near_point]))
	elif dialogue_id == "" and hud_status.text.begins_with("USE:"):
		_set_status("Briarford — Market Green ahead")
	if combat_hud != null and combat != null:
		combat_hud.update_from(combat, quest, _objective_override())
	# cloud drift (shared toon materials)
	var off := Vector2(1.7 + elapsed * 0.05, 0.6 + elapsed * 0.02)
	for k in mats:
		(mats[k] as ShaderMaterial).set_shader_parameter("cloud_offset", off)
	_snap_camera()

func _snap_camera() -> void:
	var target := player.position + Vector3(0, 0.9, 0)
	rig.position = target
	# snap rig in camera right/up plane to whole texels, remainder to offset
	var texel: float = CAM_SIZE / VIEW_H
	var right := cam.global_transform.basis.x
	var up := cam.global_transform.basis.y
	var u: float = target.dot(right)
	var v: float = target.dot(up)
	var err := Vector2(u - round(u / texel) * texel, v - round(v / texel) * texel)
	rig.position = target - right * err.x - up * err.y
	cam.h_offset = -err.x
	cam.v_offset = -err.y

func _process(_delta: float) -> void:
	if proof_dir != "" and proof_frame >= 0:
		_proof_step()

# ------------------------------------------------------------------ proof
func _capture(path: String) -> void:
	await RenderingServer.frame_post_draw
	draws_log.append(int(Performance.get_monitor(
			Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)))
	prims_log.append(int(Performance.get_monitor(
			Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)))
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png(path)
	print("SHOT ", path.get_file(), " size=", img.get_size(), " err=", err,
			" draws=", draws_log[-1], " prims=", prims_log[-1])

func _proof_step() -> void:
	# Deterministic 60-frame temporal sequence driven through the same
	# touch state a finger would set; fixed dt, no wall-clock dependence.
	var f := proof_frame
	proof_frame = -2  # re-entrancy guard while awaiting capture
	if f < 60:
		if f == 0:
			player.position = SPAWN
		elif f == 18:
			touch.demo_set(Vector2.ZERO, true)  # ATK
		elif f == 24:
			player.position = Vector3(-25, 0.1, 5.6)  # at signpost
			touch.demo_set(Vector2.ZERO)
		elif f == 26:
			touch.demo_set(Vector2.ZERO, false, true)  # USE -> dialogue
		elif f == 30:
			await _advance_dialogue()
		elif f == 34:
			await _choose("Head to the market")  # sets flag + saves
		elif f == 36:
			player.position = Vector3(19.5, 0.1, -2.5)  # market approach
		if f < 18:
			touch.demo_set(Vector2(0.85, -0.35))  # walk/run east street
		elif f >= 36 and f < 52:
			touch.demo_set(Vector2(0.7, 0.45))  # into market, collision vs stall
		elif f >= 52:
			touch.demo_set(Vector2.ZERO)
		_step(1.0 / 30.0)
		await _capture(proof_dir + "/frames/f%03d.png" % f)
		proof_frame = f + 1
		return
	# stills + system checks
	touch.demo_set(Vector2.ZERO)
	player.position = Vector3(20.5, 0.1, -3.2)
	player.rotation.y = 2.4
	for i in 6:
		_step(1.0 / 30.0)
	await _capture(proof_dir + "/engine_market_640x360.png")
	await _start_dialogue("well")
	_step(1.0 / 30.0)
	await _capture(proof_dir + "/dialogue_640x360.png")
	await _choose("Take the ribbon")
	# updater UI (simulated signal payload, no network in proof)
	_on_update_available(4, 129408, "preview-4 (simulated)")
	_step(1.0 / 30.0)
	await _capture(proof_dir + "/updater_ui_640x360.png")
	update_panel.visible = false
	# combat still: reset, stand 1.8m west facing the shardling, aggro +
	# telegraph, ATK, 20 fixed steps; capture on frame 4 (shard blade
	# active, RED telegraph up). Print BEFORE the capture await.
	touch.demo_set(Vector2.ZERO)
	combat.reset_encounter()
	enemy.reset_actor()
	enemy_aggro = false
	enemy_cooldown_t = 0.0
	enemy_move_elapsed = 0.0
	hitstop_t = 0.0
	slow_t = 0.0
	dodge_vel = Vector3.ZERO
	player.position = Vector3(ENEMY_HOME.x - 1.8, 0.1, ENEMY_HOME.z)
	player.velocity = Vector3.ZERO
	player.rotation.y = PI / 2.0  # face east, toward the enemy
	_step(1.0 / 30.0)  # aggro + telegraph
	if not combat.telegraph_active():
		_handle_combat_events(combat.enemy_attack())
	_on_attack()
	for i in 20:
		_step(1.0 / 30.0)
		if i == 3:
			print("COMBAT proof frame=4 player_hp=", combat.player_hp,
					" enemy_hp=", combat.enemy_hp,
					" phase=", combat.phase(),
					" enemy_phase=", combat.enemy_phase(),
					" telegraph=", combat.telegraph_active(),
					" shards=", combat.shards_visible(),
					" aggro=", enemy_aggro)
			await _capture(proof_dir + "/combat_640x360.png")
	combat.reset_encounter()
	enemy.reset_actor()
	enemy_aggro = false
	enemy_cooldown_t = 0.0
	enemy_move_elapsed = 0.0
	hitstop_t = 0.0
	slow_t = 0.0
	dodge_vel = Vector3.ZERO
	slash.visible = false
	_set_music("explore")
	# overview: widen camera over town
	cam.size = 58.0
	player.position = Vector3(2, 0.1, -2)
	_step(1.0 / 30.0)
	await _capture(proof_dir + "/overview_640x360.png")
	cam.size = CAM_SIZE
	# save/load round-trip check
	_save_game("proof save")
	var r := saves.load_slot(0)
	print("DEMO proof save_load ok=", r.get("ok", false),
			" flags=", r.get("data", {}).get("flags", {}))
	var d := draws_log.duplicate(); d.sort()
	var p := prims_log.duplicate(); p.sort()
	print("METRICS frames=", draws_log.size(),
			" draws_median=", d[d.size() / 2], " draws_max=", d[-1],
			" prims_median=", p[p.size() / 2],
			" method=", RenderingServer.get_current_rendering_method(),
			" player_pos=", player.position)
	get_tree().quit()
