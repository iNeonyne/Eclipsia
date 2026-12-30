extends Node2D
## Briarford ISO SLICE integration (candidate): greybox ground/elevation +
## art slots (house/Elyra candidate sprites, Laigter normal+specular),
## movement/stairs/bridge, occlusion fade, day/night + static lights
## (max 8 real PointLight2D, hysteresis cull), RED diamond telegraph,
## HUD on CanvasLayer. Gate 1A 0/18, device NOT RUN.
const M := preload("res://iso_candidate/iso_math.gd")
const W := preload("res://iso_candidate/iso_world.gd")
const T := preload("res://iso_candidate/iso_telegraph.gd")
const DN := preload("res://iso_candidate/day_night.gd")
const SL := preload("res://iso_candidate/static_lights.gd")
const CAM := preload("res://iso_candidate/iso_camera.gd")
const OCC := preload("res://iso_candidate/iso_occlusion.gd")
const SLOT := preload("res://iso_candidate/iso_art_slot.gd")
const HUD := preload("res://iso_candidate/iso_hud.gd")

const OUTLINE := Color("#4F2913")
const GRASS := Color("#72751B")
const GRASS2 := Color("#7E8124")
const PATH := Color("#A98A5B")
const WATER := Color("#3F6E6A")
const STONE := Color("#8A8578")
const TIMBER := Color("#6B4A2F")
const CLIFF := Color("#7A5C40")
const CLIFF2 := Color("#66492F")
const WARM := Color("#FFC46B")
const HOUSE_ANCHORS := {"door": Vector2(0.75, 0.68), "sign_bracket": Vector2(0.86, 0.53),
	"lantern": Vector2(0.67, 0.64), "chimney_smoke": Vector2(0.68, 0.06),
	"window_sw": Vector2(0.28, 0.64), "window_se": Vector2(0.57, 0.70)}

var world: RefCounted
var dn: RefCounted
var lights_reg: RefCounted
var cam: RefCounted
var player := Vector2(8.5, 7.5)
var player_z := 1.0
var facing := 6
var vel_screen := Vector2.ZERO
var time_t := 0.0
var telegraph_t := 0.0
var world_node: Node2D
var ground_node: Node2D
var modulate_node: CanvasModulate
var hud: Control
var elyra_sprite: Sprite2D
var elyra_textures: Dictionary = {}
var house_slots: Array = []
var house_sprites: Dictionary = {}
var light_nodes: Dictionary = {}
var tree_polys: Array = []
var lamp_cells: Array[Vector2i] = [Vector2i(4,7), Vector2i(7,7), Vector2i(10,7),
	Vector2i(12,8), Vector2i(14,7), Vector2i(8,5), Vector2i(8,10), Vector2i(5,10),
	Vector2i(15,5), Vector2i(11,10)]
var tree_cells: Array[Vector2i] = [Vector2i(4,5), Vector2i(11,6), Vector2i(12,11),
	Vector2i(5,12), Vector2i(16,6), Vector2i(13,2), Vector2i(6,4)]


func _ready() -> void:
	world = W.new(); dn = DN.new(); dn.hour = 21.5
	lights_reg = SL.new(); cam = CAM.new()
	cam.pos = M.grid_to_screen(player, player_z)
	_build_world()
	world_node = Node2D.new(); add_child(world_node)
	ground_node = Node2D.new(); ground_node.z_index = -4000
	ground_node.draw.connect(_draw_ground)
	world_node.add_child(ground_node)
	modulate_node = CanvasModulate.new(); add_child(modulate_node)
	_make_house_slots()
	_make_trees()
	_make_elyra()
	_make_lights()
	var layer := CanvasLayer.new(); layer.layer = 10; add_child(layer)
	hud = HUD.new(); layer.add_child(hud)
	queue_redraw()


func _build_world() -> void:
	world.fill_rect(Rect2i(0, 0, 18, 14), 1, "ground")
	world.fill_rect(Rect2i(0, 0, 3, 14), 0, "water")
	world.fill_rect(Rect2i(0, 7, 4, 1), 1, "bridge")
	world.fill_rect(Rect2i(13, 0, 5, 14), 2, "ground")
	world.set_cell(Vector2i(12, 7), 2, "stair")
	world.set_cell(Vector2i(12, 3), 2, "stair")
	house_slots = [
		SLOT.new("inn", Rect2(5, 2, 2, 2), 1, "res://iso_candidate/assets/house_iso.png",
			Vector2(0.44, 0.96), 0.92, Color.WHITE, HOUSE_ANCHORS),
		SLOT.new("cottage_a", Rect2(9, 2, 2, 2), 1, "res://iso_candidate/assets/house_iso.png",
			Vector2(0.44, 0.96), 0.82, Color(0.94, 0.90, 0.84), HOUSE_ANCHORS),
		SLOT.new("cottage_b", Rect2(6, 10, 2, 2), 1, "res://iso_candidate/assets/house_iso.png",
			Vector2(0.44, 0.96), 0.86, Color(0.90, 0.94, 0.90), HOUSE_ANCHORS),
		SLOT.new("terrace_house", Rect2(14, 3, 2, 2), 2, "res://iso_candidate/assets/house_iso.png",
			Vector2(0.44, 0.96), 0.88, Color(1.0, 0.96, 0.88), HOUSE_ANCHORS),
	]
	for s in house_slots:
		for x in range(int(s.footprint.position.x), int(s.footprint.position.x + s.footprint.size.x)):
			for y in range(int(s.footprint.position.y), int(s.footprint.position.y + s.footprint.size.y)):
				world.set_cell(Vector2i(x, y), s.level, "blocked")
	for t in tree_cells:
		world.set_cell(t, 2 if t.x >= 13 else 1, "blocked")
	for c in lamp_cells:
		var lvl := 2 if c.x >= 13 else 1
		var p := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		lights_reg.register("lamp_%d_%d" % [c.x, c.y], p + Vector2(0, -42), "lamp", 170.0, 0)
	for s in house_slots:
		var p2 := M.grid_to_screen(s.anchor_grid(), s.level) + Vector2(30, -70)
		lights_reg.register("win_" + s.id, p2, "window", 110.0, 0)


func _canvas_texture(diffuse: String, normal: String, specular: String) -> CanvasTexture:
	var ct := CanvasTexture.new()
	ct.diffuse_texture = load(diffuse)
	if ResourceLoader.exists(normal):
		ct.normal_texture = load(normal)
	else:
		push_warning("iso slot missing Laigter normal: " + normal)
	if ResourceLoader.exists(specular):
		ct.specular_texture = load(specular)
		ct.specular_color = Color(0.35, 0.32, 0.28)
		ct.specular_shininess = 0.25
	ct.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	return ct


func _make_house_slots() -> void:
	for s in house_slots:
		var spr := Sprite2D.new()
		spr.texture = _canvas_texture(s.diffuse_path, s.normal_path, s.specular_path)
		spr.centered = false
		spr.offset = s.sprite_offset(spr.texture.get_size())
		spr.scale = Vector2.ONE * s.display_scale
		spr.modulate = s.tint
		spr.position = M.grid_to_screen(s.anchor_grid(), s.level)
		spr.z_index = M.depth_key(s.anchor_grid(), s.level)
		world_node.add_child(spr)
		house_sprites[s.id] = spr


func _make_trees() -> void:
	for c in tree_cells:
		var lvl := 2.0 if c.x >= 13 else 1.0
		var p := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		var trunk := Polygon2D.new()
		trunk.polygon = PackedVector2Array([p + Vector2(-4, 0), p + Vector2(4, 0),
			p + Vector2(3, -36), p + Vector2(-3, -36)])
		trunk.color = TIMBER
		trunk.set_meta("base_color", TIMBER)
		var trm := CanvasItemMaterial.new()
		trm.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
		trunk.material = trm
		tree_polys.append(trunk)
		trunk.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl)
		world_node.add_child(trunk)
		for blob in [[0, -58, 30], [-18, -44, 21], [18, -46, 22]]:
			var poly := Polygon2D.new()
			var pts := PackedVector2Array()
			for i in 12:
				var a := TAU * float(i) / 12.0
				pts.append(p + Vector2(blob[0], blob[1]) + Vector2(cos(a), sin(a) * 0.82) * blob[2])
			poly.polygon = pts
			poly.color = Color("#4C6420") if blob[0] == 0 else Color("#5A7426")
			poly.set_meta("base_color", poly.color)
			var tm := CanvasItemMaterial.new()
			tm.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
			poly.material = tm
			tree_polys.append(poly)
			poly.z_index = trunk.z_index
			world_node.add_child(poly)


func _make_elyra() -> void:
	var dirs := {0: "e", 1: "ne", 2: "n", 3: "ne", 4: "e", 5: "se", 6: "s", 7: "se"}
	for idx in dirs:
		var path := "res://iso_candidate/assets/elyra_iso_%s.png" % dirs[idx]
		elyra_textures[idx] = _canvas_texture(path,
			path.replace(".png", "_n.png"), path.replace(".png", "_s.png"))
	elyra_sprite = Sprite2D.new()
	elyra_sprite.texture = elyra_textures[7]
	elyra_sprite.centered = false
	elyra_sprite.scale = Vector2.ONE * 1.5
	world_node.add_child(elyra_sprite)


func _light_texture() -> GradientTexture2D:
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 1)); g.set_color(1, Color(1, 1, 1, 0))
	var t := GradientTexture2D.new()
	t.gradient = g; t.fill = GradientTexture2D.FILL_RADIAL
	t.fill_from = Vector2(0.5, 0.5); t.fill_to = Vector2(1.0, 0.5)
	t.width = 256; t.height = 256
	return t


func _make_lights() -> void:
	var tex := _light_texture()
	for l in lights_reg.lights:
		var pl := PointLight2D.new()
		pl.texture = tex
		pl.color = Color(1.0, 0.72, 0.42)
		pl.energy = 0.0
		pl.position = l["pos"]
		pl.texture_scale = float(l["radius"]) / 128.0
		pl.z_index = 3000
		world_node.add_child(pl)
		light_nodes[l["id"]] = pl


func _process(delta: float) -> void:
	time_t += delta
	telegraph_t = fposmod(telegraph_t + delta / 2.4, 1.0)
	dn.advance(delta)
	var input_dir := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if hud and hud.joystick_vector.length() > 0.12:
		input_dir = hud.joystick_vector
	if input_dir.length() > 0.1:
		var gdir: Vector2 = M.screen_dir_to_grid_dir(input_dir)
		facing = M.facing8(gdir)
		var before := M.grid_to_screen(player, player_z)
		var res: Dictionary = world.move_actor(player, gdir * 3.2 * delta)
		player = res["pos"]; player_z = res["z"]
		vel_screen = (M.grid_to_screen(player, player_z) - before) / maxf(delta, 0.001)
	else:
		vel_screen = vel_screen.lerp(Vector2.ZERO, 0.2)
	if Input.is_key_pressed(KEY_T):
		dn.hour = fposmod(dn.hour + delta * 4.0, 24.0)
	var target := M.grid_to_screen(player, player_z)
	var cam_pos: Vector2 = cam.update(delta, target, vel_screen)
	world_node.position = Vector2(640, 400) - cam_pos
	modulate_node.color = dn.modulate()
	for tp in tree_polys:
		var bc: Color = tp.get_meta("base_color")
		tp.color = Color(bc.r * dn.modulate().r, bc.g * dn.modulate().g, bc.b * dn.modulate().b)
	# Elyra sprite: anchor feet at player grid point, flip mirrored dirs
	elyra_sprite.texture = elyra_textures[facing]
	var tex_size := elyra_sprite.texture.get_size()
	elyra_sprite.flip_h = facing in [3, 4, 5]
	elyra_sprite.offset = Vector2(-tex_size.x * 0.5, -tex_size.y + 4)
	elyra_sprite.position = target
	elyra_sprite.z_index = M.depth_key(player, player_z) + 5
	# Occlusion fade houses behind which player stands
	for s in house_slots:
		var spr: Sprite2D = house_sprites[s.id]
		var want: float = OCC.target_alpha(s.footprint, player) if s.occluder else 1.0
		var a := OCC.approach(spr.modulate.a, want, delta)
		spr.modulate = Color(s.tint.r, s.tint.g, s.tint.b, a)
	# Static lights: max 8 real, hysteresis culled
	var real: Array = lights_reg.real_light_ids(cam_pos)
	for l in lights_reg.lights:
		var pl: PointLight2D = light_nodes[l["id"]]
		pl.enabled = (l["id"] in real) and dn.lamp_intensity() > 0.02
		pl.energy = lights_reg.energy_for(l, dn.lamp_intensity(), time_t) * 0.85
	if hud:
		var hh := int(dn.hour); var mm := int((dn.hour - hh) * 60.0)
		hud.clock_text = "%s %02d:%02d" % [dn.phase_name().capitalize(), hh, mm]
		hud.queue_redraw()
	ground_node.queue_redraw()


func _draw_ground() -> void:
	ground_node.draw_rect(Rect2(-1800, -1100, 3600, 2200), Color("#232c47"))
	for s in range(0, 32):
		for x in range(18):
			var y := s - x
			if y >= 0 and y < 14:
				_draw_tile(Vector2i(x, y))
	# RED diamond telegraph on Market Green, pulsing, solid final 15%
	var tel := T.diamond_polygon(Vector2(8.5, 8.5), 1.4, 1.0)
	var pulse: float = T.pulse(telegraph_t)
	ground_node.draw_colored_polygon(tel, Color(T.RED, 0.16 + 0.30 * pulse))
	ground_node.draw_polyline(PackedVector2Array([tel[0], tel[1], tel[2], tel[3], tel[0]]),
		T.RED, 3.0)
	# Lamp posts (fake glow + emissive; real light culled separately)
	for c in lamp_cells:
		var lvl := 2.0 if c.x >= 13 else 1.0
		var p := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		ground_node.draw_line(p, p + Vector2(0, -38), OUTLINE, 4.0)
		var glow: float = dn.lamp_intensity()
		if glow > 0.02:
			ground_node.draw_circle(p + Vector2(0, -42), 26.0 * glow + 8.0,
				Color(1.0, 0.72, 0.42, 0.16 * glow))
		ground_node.draw_circle(p + Vector2(0, -42), 7, Color(WARM, 0.4 + 0.6 * glow))


func _draw_tile(c: Vector2i) -> void:
	var cell: Dictionary = world.cell_at(Vector2(c) + Vector2(0.5, 0.5))
	var lvl := float(cell["level"])
	var kind: String = cell["kind"]
	var g := Vector2(c) + Vector2(0.5, 0.5)
	var ctr := M.grid_to_screen(g, lvl)
	var corners := [ctr + Vector2(0, -16), ctr + Vector2(32, 0), ctr + Vector2(0, 16), ctr + Vector2(-32, 0)]
	var nb := [Vector2i(1, 0), Vector2i(0, 1), Vector2i(-1, 0), Vector2i(0, -1)]
	var edges := [[1, 2], [2, 3], [3, 0], [0, 1]]
	for e in 4:
		var cell_n: Dictionary = world.cell_at(Vector2(c + nb[e]) + Vector2(0.5, 0.5))
		var drop := lvl - float(cell_n["level"])
		if drop > 0.0 and kind != "water":
			var a: Vector2 = corners[edges[e][0]]
			var b: Vector2 = corners[edges[e][1]]
			var down := Vector2(0, drop * 32.0)
			ground_node.draw_colored_polygon(PackedVector2Array([a, b, b + down, a + down]),
				CLIFF if e % 2 == 0 else CLIFF2)
	var col := GRASS if (c.x + c.y) % 2 == 0 else GRASS2
	if kind == "water": col = WATER
	elif kind == "bridge": col = TIMBER
	elif kind == "stair": col = STONE
	elif c.y == 7 or c.x == 8: col = PATH
	elif lvl >= 2.0: col = col.lightened(0.18)
	if kind == "water": lvl = 0.0
	var pts := M.diamond_points(g, lvl)
	ground_node.draw_colored_polygon(pts, col)
	ground_node.draw_polyline(PackedVector2Array([pts[0], pts[1], pts[2], pts[3], pts[0]]),
		Color(OUTLINE, 0.25), 1.0)
	if kind == "bridge": # rails
		var a2 := M.grid_to_screen(g + Vector2(-0.5, -0.42), lvl) + Vector2(0, -14)
		var b2 := M.grid_to_screen(g + Vector2(0.5, -0.42), lvl) + Vector2(0, -14)
		ground_node.draw_line(a2, b2, OUTLINE, 3.0)
	if kind == "stair":
		for i in range(1, 4):
			var t := float(i) / 4.0
			var a3 := M.grid_to_screen(g + Vector2(-0.5, -0.5 + t), lvl - 1.0 + t)
			var b3 := M.grid_to_screen(g + Vector2(0.5, -0.5 + t), lvl - 1.0 + t)
			ground_node.draw_line(a3, b3, OUTLINE, 2.0)
