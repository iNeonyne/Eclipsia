extends Node2D
## Briarford ISO greybox proof (candidate). Cainos palette, flat shapes, no textures.
## River/ford+bridge west, Market Green centre, raised terrace + stairs east,
## iso houses (2 walls + 2 roof planes), lamps/windows static lights, day/night.
## Arrows/WASD move Elyra marker (screen-dir -> grid), T cycles time of day.
const IsoMathScript := preload("res://iso_candidate/iso_math.gd")
const IsoWorldScript := preload("res://iso_candidate/iso_world.gd")
const IsoTelegraphScript := preload("res://iso_candidate/iso_telegraph.gd")
const DayNightScript := preload("res://iso_candidate/day_night.gd")
const StaticLightsScript := preload("res://iso_candidate/static_lights.gd")
const IsoCameraScript := preload("res://iso_candidate/iso_camera.gd")

const OUTLINE := Color("#4F2913")
const GRASS := Color("#72751B")
const GRASS2 := Color("#7E8124")
const PATH := Color("#A98A5B")
const WATER := Color("#3F6E6A")
const STONE := Color("#8A8578")
const TIMBER := Color("#6B4A2F")
const PLASTER := Color("#CBB894")

const ROOF := Color("#6E6A63")
const ROOF2 := Color("#7D786E")
const CLIFF := Color("#7A5C40")
const CLIFF2 := Color("#66492F")
const WARM := Color("#FFC46B")

var world: RefCounted
var dn: RefCounted
var lights_reg: RefCounted
var cam: RefCounted
var player := Vector2(8.5, 7.5) # grid
var player_z := 1.0
var facing := 6
var houses: Array[Vector2i] = [Vector2i(5,3),Vector2i(7,2),Vector2i(10,3),Vector2i(6,10),Vector2i(9,11),Vector2i(14,4),Vector2i(15,9)]
var trees: Array[Vector2i] = [Vector2i(4,5),Vector2i(11,6),Vector2i(12,11),Vector2i(5,12),Vector2i(16,6),Vector2i(13,2)]
var lamp_cells: Array[Vector2i] = [Vector2i(4,7),Vector2i(7,7),Vector2i(10,7),Vector2i(12,8),Vector2i(14,7),Vector2i(8,5),Vector2i(8,10)]
var modulate_node: CanvasModulate
var light_nodes: Dictionary = {}
var time_t := 0.0

func _ready() -> void:
	world = IsoWorldScript.new()
	dn = DayNightScript.new()
	dn.hour = 18.8 # dusk: lamps coming on, best proof light
	lights_reg = StaticLightsScript.new()
	cam = IsoCameraScript.new()
	cam.pos = IsoMathScript.grid_to_screen(player, player_z)
	_build_world()
	modulate_node = CanvasModulate.new()
	add_child(modulate_node)
	_make_lights()
	queue_redraw()

func _build_world() -> void:
	world.fill_rect(Rect2i(0,0,18,14), 1, "ground")
	world.fill_rect(Rect2i(0,0,3,14), 0, "water")          # river west
	world.fill_rect(Rect2i(0,7,4,1), 1, "bridge")          # bridge deck
	world.fill_rect(Rect2i(13,0,5,14), 2, "ground")        # east terrace
	world.set_cell(Vector2i(12,7), 2, "stair")             # stairs up
	world.set_cell(Vector2i(12,3), 2, "stair")
	for h in houses:
		var lvl := 2 if h.x >= 13 else 1
		world.set_cell(h, lvl, "blocked")
		world.set_cell(h + Vector2i(1,0), lvl, "blocked")
	for t in trees:
		world.set_cell(t, 2 if t.x >= 13 else 1, "blocked")
	for c in lamp_cells:
		var lvl2 := 2 if c.x >= 13 else 1
		var p := IsoMathScript.grid_to_screen(Vector2(c)+Vector2(0.5,0.5), lvl2)
		lights_reg.register("lamp_%d_%d" % [c.x,c.y], p, "lamp", 150.0, 1)
	for h in houses: # lit windows = fake lights, priority 0
		var lvl3 := 2 if h.x >= 13 else 1
		var p2 := IsoMathScript.grid_to_screen(Vector2(h)+Vector2(0.5,0.5), lvl3) + Vector2(0,-46)
		lights_reg.register("win_%d_%d" % [h.x,h.y], p2, "window", 90.0, 0)

func _light_texture() -> GradientTexture2D:
	var g := Gradient.new()
	g.set_color(0, Color(1,1,1,1))
	g.set_color(1, Color(1,1,1,0))
	var t := GradientTexture2D.new()
	t.gradient = g
	t.fill = GradientTexture2D.FILL_RADIAL
	t.fill_from = Vector2(0.5,0.5)
	t.fill_to = Vector2(1.0,0.5)
	t.width = 256
	t.height = 256
	return t

func _make_lights() -> void:
	var tex := _light_texture()
	for l in lights_reg.lights:
		var pl := PointLight2D.new()
		pl.texture = tex
		pl.color = Color(1.0, 0.72, 0.42)
		pl.energy = 0.0
		pl.position = l["pos"] + Vector2(0,-34)
		pl.texture_scale = float(l["radius"]) / 128.0
		add_child(pl)
		light_nodes[l["id"]] = pl

func _process(delta: float) -> void:
	time_t += delta
	dn.advance(delta)
	var input_dir := Input.get_vector("ui_left","ui_right","ui_up","ui_down")
	if input_dir.length() > 0.1:
		var gdir: Vector2 = IsoMathScript.screen_dir_to_grid_dir(input_dir)
		facing = IsoMathScript.facing8(gdir)
		var res: Dictionary = world.move_actor(player, gdir * 3.2 * delta)
		player = res["pos"]
		player_z = res["z"]
	if Input.is_key_pressed(KEY_T):
		dn.hour = fposmod(dn.hour + delta * 4.0, 24.0)
	var target := IsoMathScript.grid_to_screen(player, player_z)
	var cam_pos: Vector2 = cam.update(delta, target, Vector2.ZERO)
	position = Vector2(640, 400) - cam_pos
	modulate_node.color = dn.modulate()
	var real: Array = lights_reg.real_light_ids(cam_pos)
	for l in lights_reg.lights:
		var pl: PointLight2D = light_nodes[l["id"]]
		pl.enabled = l["id"] in real
		pl.energy = lights_reg.energy_for(l, dn.lamp_intensity(), time_t) * 0.55
	queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(-1800,-1100,3600,2200), Color("#232c47"))
	# ground tiles painter order x+y
	for s in range(0, 32):
		for x in range(18):
			var y := s - x
			if y < 0 or y >= 14:
				continue
			_draw_tile(Vector2i(x,y))
	# terrace retaining edge (west boundary x=13) + stair gap marker
	var edge := PackedVector2Array()
	for yy in range(0, 15):
		edge.append(IsoMathScript.grid_to_screen(Vector2(13, yy), 2.0))
	draw_polyline(edge, Color("#4F2913"), 4.0)
	# telegraph diamond on market green
	var tel := IsoTelegraphScript.diamond_polygon(Vector2(8.5,8.5), 1.4, 1.0)
	draw_colored_polygon(tel, IsoTelegraphScript.RED_FILL)
	draw_polyline(PackedVector2Array([tel[0],tel[1],tel[2],tel[3],tel[0]]), IsoTelegraphScript.RED, 3.0)
	# sorted props/actors
	var items: Array = []
	for h in houses: items.append([h.x+h.y+1, "house", h])
	for t in trees: items.append([t.x+t.y, "tree", t])
	for t in trees:
		world.set_cell(t, 2 if t.x >= 13 else 1, "blocked")
	for c in lamp_cells: items.append([c.x+c.y, "lamp", c])
	items.append([player.x+player.y, "player", player])
	items.sort_custom(func(a,b): return a[0] < b[0])
	for it in items:
		match it[1]:
			"house": _draw_house(it[2])
			"tree": _draw_tree(it[2])
			"lamp": _draw_lamp(it[2])
			"player": _draw_player()

func _draw_tile(c: Vector2i) -> void:
	var cell: Dictionary = world.cell_at(Vector2(c)+Vector2(0.5,0.5))
	var lvl := float(cell["level"])
	var kind: String = cell["kind"]
	var g := Vector2(c) + Vector2(0.5,0.5)
	# cliff faces where east/south neighbour lower
	# Extruded faces on every edge whose neighbour is lower (terrace west
	# boundary, riverbank, bridge deck, map slab edge).
	var ctr := IsoMathScript.grid_to_screen(g, lvl)
	var corners := [ctr + Vector2(0,-16), ctr + Vector2(32,0), ctr + Vector2(0,16), ctr + Vector2(-32,0)]
	var nb := [Vector2i(1,0), Vector2i(0,1), Vector2i(-1,0), Vector2i(0,-1)]
	var edges := [[1,2],[2,3],[3,0],[0,1]] # SE, SW, NW, NE
	for e in 4:
		var cell_n: Dictionary = world.cell_at(Vector2(c + nb[e]) + Vector2(0.5,0.5))
		var drop := lvl - float(cell_n["level"])
		if drop > 0.0 and kind != "water":
			var a: Vector2 = corners[edges[e][0]]
			var b: Vector2 = corners[edges[e][1]]
			var down := Vector2(0, drop * 32.0)
			draw_colored_polygon(PackedVector2Array([a,b,b+down,a+down]), CLIFF if e % 2 == 0 else CLIFF2)
	var col := GRASS if (c.x+c.y) % 2 == 0 else GRASS2
	if kind == "water": col = WATER
	elif kind == "bridge": col = TIMBER
	elif kind == "stair": col = STONE
	elif c.y == 7 or c.x == 8: col = PATH
	elif lvl >= 2.0: col = col.lightened(0.18) # terrace reads raised
	if kind == "water": lvl = 0.0
	var pts := IsoMathScript.diamond_points(g, lvl)
	draw_colored_polygon(pts, col)
	draw_polyline(PackedVector2Array([pts[0],pts[1],pts[2],pts[3],pts[0]]), Color(OUTLINE,0.25), 1.0)
	if kind == "stair":
		for i in range(1,4):
			var t := float(i)/4.0
			var a := IsoMathScript.grid_to_screen(g+Vector2(-0.5+t*0.0, -0.5+t), lvl-1.0+t)
			var b := IsoMathScript.grid_to_screen(g+Vector2(0.5, -0.5+t), lvl-1.0+t)
			draw_line(a,b,OUTLINE,2.0)

func _draw_house(c: Vector2i) -> void:
	var lvl := 2.0 if c.x >= 13 else 1.0
	var base := Vector2(c) + Vector2(1.0, 0.5) # 2-cell footprint centre-ish
	var w := IsoMathScript.grid_to_screen(base+Vector2(-1,0.5), lvl)
	var s := IsoMathScript.grid_to_screen(base+Vector2(0,0.5), lvl)
	var e := IsoMathScript.grid_to_screen(base+Vector2(1,-0.5), lvl)
	var n := IsoMathScript.grid_to_screen(base+Vector2(0,-0.5), lvl)
	var up := Vector2(0,-52)
	# shadow
	draw_colored_polygon(PackedVector2Array([w+Vector2(10,6),s+Vector2(10,6),e+Vector2(10,6),n+Vector2(10,6)]), Color(0.1,0.05,0.02,0.30))
	# SW wall (plaster) + SE wall (stone)
	draw_colored_polygon(PackedVector2Array([w,s,s+up,w+up]), PLASTER)
	draw_colored_polygon(PackedVector2Array([s,e,e+up,s+up]), STONE)
	# roof: ridge along x, two planes, overhang
	var ridge_a := IsoMathScript.grid_to_screen(base+Vector2(-1.15,0), lvl) + Vector2(0,-92)
	var ridge_b := IsoMathScript.grid_to_screen(base+Vector2(1.15,0), lvl) + Vector2(0,-92)
	draw_colored_polygon(PackedVector2Array([w+up+Vector2(-6,4), s+up+Vector2(0,8), ridge_b, ridge_a]), ROOF2)
	draw_colored_polygon(PackedVector2Array([s+up+Vector2(0,8), e+up+Vector2(6,4), ridge_b]), ROOF)
	draw_line(ridge_a, ridge_b, OUTLINE, 3.0)
	# door + warm windows (emissive fake light)
	var door := s + Vector2(-14,-30)
	draw_rect(Rect2(door, Vector2(16,30)), TIMBER)
	var win_a := w.lerp(s,0.62) + Vector2(-5,-40)
	var win_b := s.lerp(e,0.55) + Vector2(-5,-40)
	var glow: float = 0.35 + 0.65 * dn.lamp_intensity()
	draw_rect(Rect2(win_a, Vector2(11,13)), Color(WARM, glow))
	draw_rect(Rect2(win_b, Vector2(11,13)), Color(WARM, glow))
	for p in [w,s,e]:
		draw_line(p, p+up, OUTLINE, 2.0)

func _draw_tree(c: Vector2i) -> void:
	var lvl := 2.0 if c.x >= 13 else 1.0
	var p := IsoMathScript.grid_to_screen(Vector2(c)+Vector2(0.5,0.5), lvl)
	draw_circle(p+Vector2(6,3), 20, Color(0.1,0.05,0.02,0.25))
	draw_line(p, p+Vector2(0,-34), TIMBER, 6.0)
	draw_circle(p+Vector2(0,-52), 27, Color("#4C6420"))
	draw_circle(p+Vector2(-16,-40), 19, Color("#5A7426"))
	draw_circle(p+Vector2(16,-42), 20, Color("#42591C"))

func _draw_lamp(c: Vector2i) -> void:
	var lvl := 2.0 if c.x >= 13 else 1.0
	var p := IsoMathScript.grid_to_screen(Vector2(c)+Vector2(0.5,0.5), lvl)
	draw_line(p, p+Vector2(0,-38), OUTLINE, 4.0)
	var glow: float = dn.lamp_intensity()
	if glow > 0.02:
		draw_circle(p+Vector2(0,-42), 26.0*glow+8.0, Color(1.0,0.72,0.42,0.20*glow))
	draw_circle(p+Vector2(0,-42), 7, Color(WARM, 0.4+0.6*glow))

func _draw_player() -> void:
	var p := IsoMathScript.grid_to_screen(player, player_z)
	draw_circle(p+Vector2(3,2), 13, Color(0.1,0.05,0.02,0.35))
	# Elyra marker: purple scarf, dark dress, white bob, gold halo diamond
	draw_colored_polygon(PackedVector2Array([p+Vector2(-11,0),p+Vector2(11,0),p+Vector2(6,-40),p+Vector2(-6,-40)]), Color("#311512"))
	draw_colored_polygon(PackedVector2Array([p+Vector2(-9,-34),p+Vector2(9,-34),p+Vector2(5,-46),p+Vector2(-5,-46)]), Color("#6B3FA0"))
	draw_circle(p+Vector2(0,-54), 10, Color("#E8E4DA"))
	var halo := p + Vector2(0,-76)
	draw_polyline(PackedVector2Array([halo+Vector2(0,-9),halo+Vector2(7,0),halo+Vector2(0,9),halo+Vector2(-7,0),halo+Vector2(0,-9)]), Color("#B08D57"), 3.0)
