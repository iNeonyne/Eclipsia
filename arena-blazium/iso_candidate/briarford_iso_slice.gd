extends Node2D
## Briarford ISO SLICE v2 (candidate): QC79 terrain tiles/autotile + retaining
## walls/stairs/bridge sprites (no checker, no flat polygons), QC74 house base
## variants (tint/awning/sign/flip edits), image-gen trees, Elyra idle 8-dir
## authored + Laigter normals all dirs, ATK/DASH act+reset+cooldown+effects,
## redraw only on change, viewport-relative camera/HUD, night lit windows +
## fake light pools (max 8 real PointLight2D), occlusion fade kept.
## Gate 1A 0/18, final art 0, device NOT RUN. Candidate only.
const M := preload("res://iso_candidate/iso_math.gd")
const W := preload("res://iso_candidate/iso_world.gd")
const T := preload("res://iso_candidate/iso_telegraph.gd")
const DN := preload("res://iso_candidate/day_night.gd")
const SL := preload("res://iso_candidate/static_lights.gd")
const CAM := preload("res://iso_candidate/iso_camera.gd")
const OCC := preload("res://iso_candidate/iso_occlusion.gd")
const SLOT := preload("res://iso_candidate/iso_art_slot.gd")
const HUD := preload("res://iso_candidate/iso_hud.gd")
const WL := preload("res://weather_candidate/weather_layer.gd")
const WS := preload("res://weather_candidate/weather_system.gd")

const ASSETS := "res://iso_candidate/assets/"
const OUTLINE := Color("#4F2913")
const WARM := Color("#FFC46B")
const HOUSE_SCALE := 0.75
const ELYRA_SCALE := 1.05 # v3: ~56px incl halo, body ~47 = cast/door family
const ATK_CD := 0.45
const DASH_CD := 0.9
const DASH_TIME := 0.18
const DASH_SPEED := 10.0 # grid tiles/sec, collision via move_actor substeps
# QC74 anchors (anchors.json); flipped variants mirror x.
const ANCHORS := {"door": Vector2(0.75, 0.68), "sign_bracket": Vector2(0.86, 0.53),
	"lantern": Vector2(0.67, 0.64), "chimney_smoke": Vector2(0.68, 0.06),
	"window_sw": Vector2(0.28, 0.64), "window_se": Vector2(0.57, 0.70)}
const DIR_NAMES := ["e", "ne", "n", "nw", "w", "sw", "s", "se"] # facing idx 0..7

var world: RefCounted
var dn: RefCounted
var lights_reg: RefCounted
var cam: RefCounted
var player := Vector2(8.5, 7.5)
var player_z := 1.0
var facing := 7
var vel_screen := Vector2.ZERO
var time_t := 0.0
var telegraph_t := 0.0
var world_node: Node2D
var telegraph_node: Node2D
var modulate_node: CanvasModulate
var hud: Control
var weather_layer: Node2D # weather v2 candidate (zero extra real lights)
var elyra_sprite: Sprite2D
var elyra_shadow: Polygon2D
var elyra_textures: Dictionary = {}
var house_slots: Array = []
var house_sprites: Dictionary = {}
var light_nodes: Dictionary = {}
var occluders: Array = [] # {spr, footprint, tint, kind, on} houses+trees+props+lamps
var elyra_silhouette: Sprite2D # gold-outline silhouette while occluded (never disappears)
var elyra_ring: Polygon2D # gold feet diamond while occluded
var elyra_occluded := false
var _silhouette_a := 0.0
var window_glows: Array = [] # Polygon2D, alpha = night
var pool_sprites: Array = [] # fake light pools (additive ellipses)
var halo_sprites: Array = []
var water_sprites: Array = []
var smoke_puffs: Array = [] # {node, base, phase}
var afterimages: Array = [] # {spr, t}
var ground_sprite_count := 0
var telegraph_draw_count := 0
var atk_cd := 0.0
var dash_cd := 0.0
var dash_t := 0.0
var dash_dir := Vector2(1, 1)
var arc_node: Sprite2D
var arc_frames: Array = []
var arc_t := -1.0 # <0 inactive
var _tex_cache: Dictionary = {}
var _unshaded: ShaderMaterial
var _glow_mat: ShaderMaterial
var _last_night := -1.0
var _last_cam := Vector2(1e9, 1e9)
var _water_frame := 0
var _water_t := 0.0
var _after_t := 0.0
var _tel_bucket := -1
var lamp_cells: Array[Vector2i] = [Vector2i(4, 7), Vector2i(7, 6), Vector2i(10, 7),
	Vector2i(12, 8), Vector2i(14, 7), Vector2i(8, 5), Vector2i(8, 10), Vector2i(5, 8),
	Vector2i(15, 5), Vector2i(11, 10)]
var tree_defs: Array = [ # v3: props-v3 image-gen trees, padded recut, shrunk, off Market Green
	[Vector2i(3, 3), "props/tree_large", 0.92], [Vector2i(3, 11), "props/tree_orchard", 0.95],
	[Vector2i(11, 12), "props/tree_large", 0.88], [Vector2i(16, 5), "props/tree_orchard", 0.92],
	[Vector2i(16, 12), "props/tree_large", 0.85], [Vector2i(7, 12), "props/tree_orchard", 0.85]]
var prop_defs: Array = [ # sprite, grid pos, level, scale — baked image-gen props v3
	["props/stall", Vector2(6.3, 9.4), 1.0, 1.0], ["props/well", Vector2(9.6, 5.6), 1.0, 0.95],
	["props/signpost", Vector2(4.5, 5.5), 1.0, 0.95], ["props/crates", Vector2(7.3, 4.3), 1.0, 1.0],
	["props/barrels", Vector2(11.6, 4.6), 1.0, 1.0], ["props/sacks_basket", Vector2(6.9, 10.3), 1.0, 1.0],
	["props/woodpile", Vector2(12.4, 9.6), 1.0, 1.0], ["props/bush_flower", Vector2(4.4, 8.6), 1.0, 1.1],
	["props/bush", Vector2(12.6, 6.4), 1.0, 1.1], ["props/bush_flower", Vector2(14.4, 9.4), 2.0, 1.1],
	["props/fence_ne", Vector2(14.6, 12.6), 2.0, 1.0], ["props/fence_ne", Vector2(15.6, 12.6), 2.0, 1.0],
	["props/fence_nw", Vector2(16.6, 11.6), 2.0, 1.0], ["props/bush", Vector2(15.5, 10.5), 2.0, 1.0],
	["props/bush_flower", Vector2(16.5, 11.5), 2.0, 1.0]]
var people_defs: Array = [ # v3 one scale family ~48px, placed in view, husk off stairs
	["alba_se", Vector2(8.1, 6.1), 1.0, 1.05], ["smith_se", Vector2(11.7, 5.1), 1.0, 1.05],
	["market_se", Vector2(7.9, 8.7), 1.0, 1.02], ["husk_se", Vector2(10.9, 9.4), 1.0, 1.05]]


func _ready() -> void:
	world = W.new(); dn = DN.new(); dn.hour = 21.5
	lights_reg = SL.new(); cam = CAM.new()
	cam.pos = M.grid_to_screen(player, player_z)
	_unshaded = _shader_mat(false)
	_glow_mat = _shader_mat(true)
	_build_world()
	var bg_layer := CanvasLayer.new(); bg_layer.layer = -2; add_child(bg_layer)
	var bg := ColorRect.new(); bg.color = Color("#2E3B33") # muted sage backdrop, not flat slate void
	bg.set_anchors_preset(Control.PRESET_FULL_RECT); bg_layer.add_child(bg)
	world_node = Node2D.new(); add_child(world_node)
	modulate_node = CanvasModulate.new(); add_child(modulate_node)
	_make_ground()
	_make_bridge_stairs()
	_make_houses()
	_make_trees_people()
	_make_props()
	_make_lamps()
	_make_elyra()
	_make_arc()
	telegraph_node = Node2D.new()
	telegraph_node.z_index = M.depth_key(Vector2(8.5, 8.5), 1.0) - 2
	telegraph_node.draw.connect(_draw_telegraph)
	world_node.add_child(telegraph_node)
	_make_lights()
	weather_layer = WL.new()
	add_child(weather_layer)
	weather_layer.setup(self)
	var layer := CanvasLayer.new(); layer.layer = 10; add_child(layer)
	hud = HUD.new(); layer.add_child(hud)
	_update_night(true)


## Weather v2 candidate API: kind WS.Kind CLEAR/RAIN/SNOW, intensity 0..1.
func set_weather(kind: int, intensity: float, instant: bool = false) -> void:
	weather_layer.set_weather(kind, intensity, instant)
	_update_night(true)


func _shader_mat(additive: bool) -> ShaderMaterial:
	var sh := Shader.new()
	sh.code = "shader_type canvas_item;\nrender_mode unshaded%s;\n" % (", blend_add" if additive else "")
	var m := ShaderMaterial.new(); m.shader = sh
	return m


func _tex(path: String) -> Texture2D:
	if not _tex_cache.has(path):
		_tex_cache[path] = load(path)
	return _tex_cache[path]


func _canvas_texture(diffuse: String) -> CanvasTexture:
	var ct := CanvasTexture.new()
	ct.diffuse_texture = _tex(diffuse)
	var normal := diffuse.replace(".png", "_n.png")
	var specular := diffuse.replace(".png", "_s.png")
	if ResourceLoader.exists(normal):
		ct.normal_texture = _tex(normal)
	else:
		push_warning("iso slot missing Laigter normal: " + normal)
	if ResourceLoader.exists(specular):
		ct.specular_texture = _tex(specular)
		ct.specular_color = Color(0.35, 0.32, 0.28)
		ct.specular_shininess = 0.25
	ct.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	return ct


func _anchors_for(flip: bool) -> Dictionary:
	var out := {}
	for k in ANCHORS:
		var v: Vector2 = ANCHORS[k]
		out[k] = Vector2(1.0 - v.x, v.y) if flip else v
	return out


func _build_world() -> void:
	world.fill_rect(Rect2i(0, 0, 18, 14), 1, "ground")
	world.fill_rect(Rect2i(0, 0, 3, 14), 0, "water")
	world.fill_rect(Rect2i(0, 7, 4, 1), 1, "bridge")
	world.fill_rect(Rect2i(13, 0, 5, 14), 2, "ground") # east terrace
	world.set_cell(Vector2i(12, 7), 2, "stair")
	world.set_cell(Vector2i(12, 3), 2, "stair")
	# QC74 variants, footprint 3x3 tiles (sprite 272px * 0.75 = 204 ~ diamond 192)
	house_slots = [
		SLOT.new("inn", Rect2(4, 1, 3, 3), 1, ASSETS + "house_inn.png",
			Vector2(0.44, 0.96), HOUSE_SCALE, Color.WHITE, _anchors_for(false)),
		SLOT.new("cottage_a", Rect2(9, 1, 3, 3), 1, ASSETS + "house_cottage_a.png",
			Vector2(0.56, 0.96), HOUSE_SCALE, Color.WHITE, _anchors_for(true)),
		SLOT.new("cottage_b", Rect2(5, 10, 3, 3), 1, ASSETS + "house_cottage_b.png",
			Vector2(0.44, 0.96), HOUSE_SCALE, Color.WHITE, _anchors_for(false)),
		SLOT.new("terrace_house", Rect2(14, 2, 3, 3), 2, ASSETS + "house_terrace.png",
			Vector2(0.56, 0.96), HOUSE_SCALE, Color.WHITE, _anchors_for(true)),
	]
	for s in house_slots:
		for x in range(int(s.footprint.position.x), int(s.footprint.position.x + s.footprint.size.x)):
			for y in range(int(s.footprint.position.y), int(s.footprint.position.y + s.footprint.size.y)):
				world.set_cell(Vector2i(x, y), s.level, "blocked")
	for td in tree_defs:
		var c: Vector2i = td[0]
		world.set_cell(c, 2 if c.x >= 13 else 1, "blocked")
	for c in lamp_cells:
		var lvl := 2 if c.x >= 13 else 1
		var p := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		lights_reg.register("lamp_%d_%d" % [c.x, c.y], p + Vector2(0, -46), "lamp", 180.0, 0)
	for s in house_slots:
		var door: Vector2 = s.anchor_screen("door", Vector2(272, 275),
			M.grid_to_screen(s.anchor_grid(), s.level))
		lights_reg.register("win_" + s.id, door + Vector2(0, -18), "window", 130.0, 0)


## ---- ground: static terrain sprites (built once, never redrawn) ----
func _terrain_kind(c: Vector2i) -> String:
	var cell: Dictionary = world.cell_at(Vector2(c) + Vector2(0.5, 0.5))
	if cell["kind"] == "water" or cell["kind"] == "bridge":
		return "water"
	if c.y == 7 and c.x >= 3:
		return "cobble" # east-west lane from bridge to terrace stairs
	if c.x == 8 and c.y >= 4 and c.y <= 10:
		return "path" # north-south lane
	if c.x >= 7 and c.x <= 9 and c.y >= 6 and c.y <= 8:
		return "cobble" # Market Green plaza ring (centre stays cobble, telegraph on top)
	if c.x >= 14 and c.x <= 16 and c.y >= 10 and c.y <= 12:
		return "farmland"
	if (c.x * 11 + c.y * 7) % 23 == 0 and c.x < 13:
		return "dirt"
	return "grass"


func _corner_bits(c: Vector2i, target_kinds: Array, kinds: Dictionary) -> int:
	# Wang corner bits: bit0 N, bit1 E, bit2 S, bit3 W (terrain README).
	# A corner is "target" if any of the 3 neighbouring cells touching it is.
	var corners := [
		[Vector2i(-1, -1), Vector2i(0, -1), Vector2i(-1, 0)],
		[Vector2i(0, -1), Vector2i(1, -1), Vector2i(1, 0)],
		[Vector2i(1, 0), Vector2i(1, 1), Vector2i(0, 1)],
		[Vector2i(0, 1), Vector2i(-1, 1), Vector2i(-1, 0)]]
	var bits := 0
	for i in 4:
		for off in corners[i]:
			if kinds.get(c + off, "") in target_kinds:
				bits |= 1 << i
				break
	return bits


func _tile_sprite(tex_path: String, c: Vector2i, lvl: float, z_off: int) -> Sprite2D:
	var spr := Sprite2D.new()
	spr.texture = _tex(tex_path)
	spr.centered = false
	spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var ctr := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
	spr.position = ctr - Vector2(32, 16)
	spr.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl) + z_off
	world_node.add_child(spr)
	ground_sprite_count += 1
	return spr


func _make_ground() -> void:
	# v3 anti-island apron: darkened grass/water ring beyond map + far bank
	# west of bridge so bridge lands and slice sits in a world, not a slab.
	for x in range(-4, 22):
		for y in range(-4, 18):
			if x >= 0 and x < 18 and y >= 0 and y < 14:
				continue
			var far_bank: bool = x < 0 and y >= 3 and y <= 11
			var tex := ASSETS + ("terrain/grass_v%d.png" % (1 + abs(x * 7 + y * 13) % 4)
				if far_bank or x >= 18 or y < 0 or y >= 14 else "terrain/water_f1.png")
			var lvl := 1.0 if far_bank else 0.0
			var spr := _tile_sprite(tex, Vector2i(x, y), lvl, -40)
			spr.modulate = Color(0.62, 0.68, 0.52) if far_bank else Color(0.45, 0.55, 0.50)
	var kinds := {}
	for x in 18:
		for y in 14:
			kinds[Vector2i(x, y)] = _terrain_kind(Vector2i(x, y))
	for s in range(0, 32):
		for x in 18:
			var y := s - x
			if y < 0 or y >= 14:
				continue
			var c := Vector2i(x, y)
			var cell: Dictionary = world.cell_at(Vector2(c) + Vector2(0.5, 0.5))
			var lvl := float(cell["level"])
			var kind: String = kinds[c]
			if kind != "water":
				_make_faces(c, lvl, cell)
			var tex_path := ""
			match kind:
				"water":
					tex_path = ASSETS + "terrain/water_f1.png"
					lvl = 0.0
				"cobble":
					tex_path = ASSETS + "terrain/cobble.png"
				"path":
					tex_path = ASSETS + "terrain/path.png"
				"farmland":
					tex_path = ASSETS + "terrain/farmland.png"
				"dirt":
					tex_path = ASSETS + "terrain/dirt.png"
				_:
					var bc := _corner_bits(c, ["cobble", "path"], kinds)
					var bd := _corner_bits(c, ["dirt"], kinds)
					if bc > 0 and bc < 15:
						tex_path = ASSETS + "autotile/grass-cobble_%d.png" % bc
					elif bd > 0 and bd < 15:
						tex_path = ASSETS + "autotile/grass-dirt_%d.png" % bd
					else:
						tex_path = ASSETS + "terrain/grass_v%d.png" % (1 + (x * 7 + y * 13) % 4)
			var spr := _tile_sprite(tex_path, c, lvl, -5)
			# Cainos palette pass: muted teal water, yellow-green grass,
			# warm light cobble; east terrace one value step lighter.
			var terr := 1.07 if c.x >= 13 else 1.0
			match kind:
				"water": spr.modulate = Color(0.52, 0.70, 0.66)
				"cobble", "path": spr.modulate = Color(0.96, 0.92, 0.85) * terr
				"dirt", "farmland": spr.modulate = Color(0.98, 0.92, 0.82) * terr
				_: spr.modulate = Color(0.94, 0.97, 0.78) * terr
			if kind == "water":
				water_sprites.append(spr)


func _make_faces(c: Vector2i, lvl: float, cell: Dictionary) -> void:
	# Retaining/cliff faces wherever a neighbour is lower (terrace, river
	# bank, map edge) so height reads from every side. Stair/bridge cells
	# get their sprite instead.
	if cell["kind"] in ["stair", "bridge"]:
		return
	var ctr := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
	var dirs := [Vector2i(1, 0), Vector2i(0, 1), Vector2i(-1, 0), Vector2i(0, -1)]
	var lower := [false, false, false, false]
	for i in 4:
		var n: Vector2i = c + dirs[i]
		var nlvl := 0.0
		if n.x >= 0 and n.x < 18 and n.y >= 0 and n.y < 14:
			var nc: Dictionary = world.cell_at(Vector2(n) + Vector2(0.5, 0.5))
			nlvl = 0.0 if nc["kind"] == "water" else float(nc["level"])
			if nc["kind"] == "stair":
				nlvl = lvl # stairs meet the terrace, no wall across them
		lower[i] = lvl - nlvl >= 1.0
	for i in 4:
		if not lower[i]:
			continue
		var n: Vector2i = c + dirs[i]
		var outer: bool = n.x < 0 or n.x >= 18 or n.y < 0 or n.y >= 14
		var base := "cliff" if outer else "wall"
		var spr := Sprite2D.new()
		spr.centered = false
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		match i:
			0: # SE edge
				spr.texture = _tex(ASSETS + "height/%s_se.png" % base)
				spr.position = ctr + Vector2(-32, 0)
			1: # SW edge
				spr.texture = _tex(ASSETS + "height/%s_sw.png" % base)
				spr.position = ctr + Vector2(-32, 0)
			2: # NW edge: SE face art shifted west (top edge W->N)
				spr.texture = _tex(ASSETS + "height/%s_se.png" % base)
				spr.position = ctr + Vector2(-64, -16)
			3: # NE edge: SW face art shifted east (top edge N->E)
				spr.texture = _tex(ASSETS + "height/%s_sw.png" % base)
				spr.position = ctr + Vector2(0, -16)
		spr.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl) - 10
		world_node.add_child(spr)
		ground_sprite_count += 1
	if lower[0] and lower[1]: # south corner cap
		var cap := Sprite2D.new()
		cap.centered = false
		cap.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		cap.texture = _tex(ASSETS + "height/wall_corner_s.png")
		cap.position = ctr + Vector2(-32, -16)
		cap.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl) - 9
		world_node.add_child(cap)
		ground_sprite_count += 1


func _make_bridge_stairs() -> void:
	# v3 terrace read: exposed retaining wall strip down west edge of east
	# terrace (x=13), skipped at stair rows, darker than ground.
	for y in range(4, 13):
		if y == 7 or y == 3:
			continue
		var ctr := M.grid_to_screen(Vector2(13.5, y + 0.5), 2.0)
		for face in ["wall_sw", "wall_se"]:
			var w := Sprite2D.new()
			w.texture = _tex(ASSETS + "height/%s.png" % face)
			w.centered = false
			w.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			w.position = ctr + Vector2(-64, -16) if face == "wall_se" else ctr + Vector2(-32, 0)
			w.modulate = Color(0.82, 0.78, 0.72)
			w.z_index = M.depth_key(Vector2(13.5, y + 0.5), 2.0) - 8
			world_node.add_child(w)
	# Far-bank trees/bush so bridge lands in a place.
	for fp in [[Vector2(-2.5, 4.5), "props/tree_large", 0.8], [Vector2(-3.0, 9.5), "props/tree_orchard", 0.85],
			[Vector2(-1.5, 10.5), "props/bush_flower", 1.1]]:
		var fs := Sprite2D.new()
		fs.texture = _tex(ASSETS + fp[1] + ".png")
		fs.centered = false
		fs.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var fsz := fs.texture.get_size()
		fs.offset = Vector2(-fsz.x * 0.5, -fsz.y + 2)
		fs.scale = Vector2.ONE * float(fp[2])
		fs.position = M.grid_to_screen(fp[0], 1.0)
		fs.modulate = Color(0.78, 0.82, 0.72)
		fs.z_index = M.depth_key(fp[0], 1.0)
		world_node.add_child(fs)
		occluders.append({"spr": fs, "footprint": Rect2(fp[0] - Vector2(0.5, 0.5), Vector2(1, 1)), "tint": fs.modulate, "kind": "tree", "on": false})
	# Bridge sprite: 4-tile deck on SE axis, rails/posts/abutments baked in.
	var bridge := Sprite2D.new()
	bridge.texture = _tex(ASSETS + "height/bridge.png")
	bridge.centered = false
	bridge.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	bridge.position = M.grid_to_screen(Vector2(0, 7), 1.0) - Vector2(32, 16)
	bridge.z_index = M.depth_key(Vector2(0.5, 7.5), 1.0) - 4
	world_node.add_child(bridge)
	# Stairs: 4 steps climbing east to terrace; foot centre ~(64,100).
	for sc in [Vector2i(12, 7), Vector2i(12, 3)]:
		var st := Sprite2D.new()
		st.texture = _tex(ASSETS + "height/stairs_ne.png")
		st.centered = false
		st.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var foot := M.grid_to_screen(Vector2(sc) + Vector2(0.1, 0.5), 1.0)
		st.position = foot - Vector2(64, 100)
		st.z_index = M.depth_key(Vector2(sc) + Vector2(0.5, 0.5), 1.0) - 3
		world_node.add_child(st)
		# Side shadow strip so the stair block reads against the wall.
		var sh := _ellipse(foot + Vector2(6, 4), Vector2(58, 20), Color(0.16, 0.08, 0.04, 0.30))
		sh.z_index = st.z_index - 1
		world_node.add_child(sh)


func _ellipse(center: Vector2, radii: Vector2, color: Color) -> Polygon2D:
	var pts := PackedVector2Array()
	for i in 24:
		var a := TAU * float(i) / 24.0
		pts.append(center + Vector2(cos(a) * radii.x, sin(a) * radii.y))
	var p := Polygon2D.new()
	p.polygon = pts
	p.color = color
	return p


func _pool(center: Vector2, scale_xy: Vector2, z: int) -> Sprite2D:
	var spr := Sprite2D.new()
	spr.texture = _light_texture()
	spr.material = _glow_mat
	spr.position = center
	spr.scale = scale_xy
	spr.modulate = Color(1.0, 0.72, 0.42, 0.0)
	spr.z_index = z
	world_node.add_child(spr)
	pool_sprites.append(spr)
	return spr


func _make_houses() -> void:
	for s in house_slots:
		var spr := Sprite2D.new()
		spr.texture = _canvas_texture(s.diffuse_path)
		spr.centered = false
		spr.offset = s.sprite_offset(spr.texture.get_size())
		spr.scale = Vector2.ONE * s.display_scale
		spr.modulate = s.tint
		spr.position = M.grid_to_screen(s.anchor_grid(), s.level)
		spr.z_index = M.depth_key(s.anchor_grid(), s.level)
		world_node.add_child(spr)
		house_sprites[s.id] = spr
		occluders.append({"spr": spr, "footprint": s.footprint, "tint": s.tint, "kind": "house", "on": false})
		var tex_size := spr.texture.get_size()
		# Contact shadow under footprint.
		var shadow := _ellipse(spr.position + Vector2(-6, -8), Vector2(104, 40),
			Color(0.16, 0.08, 0.04, 0.28))
		shadow.z_index = spr.z_index - 6
		world_node.add_child(shadow)
		# Night lit windows: unshaded additive quads on both faces + door pool.
		for wname in ["window_sw", "window_se"]:
			var wp: Vector2 = s.anchor_screen(wname, tex_size, spr.position)
			var slant := -5.0 if wname == "window_sw" else 5.0
			if s.anchor_norm.x > 0.5:
				slant = -slant
			var quad := Polygon2D.new()
			wp += Vector2(0, 7)
			quad.polygon = PackedVector2Array([
				wp + Vector2(-6, -9 - slant), wp + Vector2(6, -9 + slant),
				wp + Vector2(6, 9 + slant), wp + Vector2(-6, 9 - slant)])
			quad.color = Color(1.0, 0.66, 0.30, 0.0)
			quad.material = _glow_mat
			quad.z_index = spr.z_index + 2
			world_node.add_child(quad)
			window_glows.append({"quad": quad, "house": spr})
		var door: Vector2 = s.anchor_screen("door", tex_size, spr.position)
		_pool(door + Vector2(6, 52), Vector2(0.62, 0.30), spr.z_index - 2)
		var lantern: Vector2 = s.anchor_screen("lantern", tex_size, spr.position)
		var halo := _pool(lantern, Vector2(0.30, 0.30), spr.z_index + 3)
		halo_sprites.append(halo)
		pool_sprites.erase(halo)
		# Chimney smoke puffs from reserved anchor.
		var smoke_base: Vector2 = s.anchor_screen("chimney_smoke", tex_size, spr.position)
		for i in 3:
			var puff := _ellipse(Vector2.ZERO, Vector2(5 + i * 2, 4 + i * 1.5),
				Color(0.85, 0.86, 0.90, 0.0))
			puff.z_index = spr.z_index + 4
			world_node.add_child(puff)
			smoke_puffs.append({"node": puff, "base": smoke_base, "phase": float(i) / 3.0})


func _make_trees_people() -> void:
	for td in tree_defs:
		var c: Vector2i = td[0]
		var lvl := 2.0 if c.x >= 13 else 1.0
		var p := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		var shadow := _ellipse(p + Vector2(-8, 2), Vector2(40, 15), Color(0.16, 0.08, 0.04, 0.30))
		shadow.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl) - 4
		world_node.add_child(shadow)
		var spr := Sprite2D.new()
		spr.texture = _tex(ASSETS + td[1] + ".png")
		spr.centered = false
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var sz := spr.texture.get_size()
		spr.offset = Vector2(-sz.x * 0.5, -sz.y + 4)
		spr.scale = Vector2.ONE * float(td[2])
		spr.position = p
		spr.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl)
		world_node.add_child(spr)
		occluders.append({"spr": spr, "footprint": Rect2(c, Vector2(1, 1)), "tint": Color.WHITE, "kind": "tree", "on": false})
	for pd in people_defs:
		var p2 := M.grid_to_screen(pd[1], pd[2])
		var shadow2 := _ellipse(p2 + Vector2(0, 2), Vector2(20, 8), Color(0.16, 0.08, 0.04, 0.32))
		shadow2.z_index = M.depth_key(pd[1], pd[2]) - 2
		world_node.add_child(shadow2)
		var spr2 := Sprite2D.new()
		spr2.texture = _tex(ASSETS + pd[0] + ".png")
		spr2.centered = false
		spr2.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var sz2 := spr2.texture.get_size()
		spr2.offset = Vector2(-sz2.x * 0.5, -sz2.y + 6)
		spr2.scale = Vector2.ONE * float(pd[3])
		spr2.position = p2
		spr2.z_index = M.depth_key(pd[1], pd[2]) + 2
		world_node.add_child(spr2)


func _make_props() -> void:
	for pd in prop_defs:
		var p := M.grid_to_screen(pd[1], pd[2])
		var shadow := _ellipse(p + Vector2(-4, 2), Vector2(30, 12), Color(0.16, 0.08, 0.04, 0.26))
		shadow.z_index = M.depth_key(pd[1], pd[2]) - 3
		world_node.add_child(shadow)
		var spr := Sprite2D.new()
		spr.texture = _tex(ASSETS + pd[0] + ".png")
		spr.centered = false
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		var sz := spr.texture.get_size()
		spr.offset = Vector2(-sz.x * 0.5, -sz.y + 2)
		spr.scale = Vector2.ONE * float(pd[3])
		spr.position = p
		spr.z_index = M.depth_key(pd[1], pd[2]) + 1
		world_node.add_child(spr)
		occluders.append({"spr": spr, "footprint": Rect2(pd[1] - Vector2(0.5, 0.5), Vector2(1, 1)), "tint": Color.WHITE, "kind": "prop", "on": false})


func _make_lamps() -> void:
	for c in lamp_cells:
		var lvl := 2.0 if c.x >= 13 else 1.0
		var p := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		var z := M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl)
		_pool(p + Vector2(0, 4), Vector2(0.48, 0.23), z - 3)
		# Baked image-gen lantern (props v3), no vector post/egg head.
		var lamp := Sprite2D.new()
		lamp.texture = _tex(ASSETS + "props/lantern.png")
		lamp.centered = false
		lamp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		lamp.offset = Vector2(-11, -70)
		lamp.scale = Vector2.ONE * 0.82
		lamp.position = p
		lamp.z_index = z + 2
		world_node.add_child(lamp)
		occluders.append({"spr": lamp, "footprint": Rect2(Vector2(c), Vector2(1, 1)), "tint": Color.WHITE, "kind": "prop", "on": false})
		var halo := _pool(p + Vector2(0, -48), Vector2(0.30, 0.30), z + 3)
		halo_sprites.append(halo)
		pool_sprites.erase(halo)


func _make_elyra() -> void:
	for idx in 8:
		var path := ASSETS + "elyra_idle_%s.png" % DIR_NAMES[idx]
		elyra_textures[idx] = _canvas_texture(path)
	elyra_shadow = _ellipse(Vector2.ZERO, Vector2(22, 9), Color(0.16, 0.08, 0.04, 0.34))
	world_node.add_child(elyra_shadow)
	elyra_sprite = Sprite2D.new()
	elyra_sprite.texture = elyra_textures[facing]
	elyra_sprite.centered = false
	elyra_sprite.flip_h = false # all 8 dirs authored, no mirroring
	elyra_sprite.scale = Vector2.ONE * ELYRA_SCALE
	world_node.add_child(elyra_sprite)
	# Never-disappears layer: gold-outlined dark silhouette (same pose/texture)
	# + gold feet diamond, drawn above world, below HUD, ONLY while occluded.
	elyra_ring = Polygon2D.new()
	elyra_ring.polygon = PackedVector2Array([Vector2(0, -11), Vector2(22, 0),
		Vector2(0, 11), Vector2(-22, 0)])
	elyra_ring.color = Color(1.0, 0.77, 0.42, 0.0)
	elyra_ring.z_index = 3499
	world_node.add_child(elyra_ring)
	elyra_silhouette = Sprite2D.new()
	elyra_silhouette.centered = false
	elyra_silhouette.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	elyra_silhouette.scale = Vector2.ONE * ELYRA_SCALE
	elyra_silhouette.z_index = 3500
	elyra_silhouette.modulate.a = 0.0
	var sh := Shader.new()
	sh.code = "shader_type canvas_item;\nrender_mode unshaded;\n" \
		+ "void fragment() {\n" \
		+ " vec2 px = TEXTURE_PIXEL_SIZE * 2.0;\n" \
		+ " float a = texture(TEXTURE, UV).a;\n" \
		+ " float n = 0.0;\n" \
		+ " n = max(n, texture(TEXTURE, UV + vec2(px.x, 0.0)).a);\n" \
		+ " n = max(n, texture(TEXTURE, UV - vec2(px.x, 0.0)).a);\n" \
		+ " n = max(n, texture(TEXTURE, UV + vec2(0.0, px.y)).a);\n" \
		+ " n = max(n, texture(TEXTURE, UV - vec2(0.0, px.y)).a);\n" \
		+ " float outline = clamp(n - a, 0.0, 1.0);\n" \
		+ " vec4 fill = vec4(0.16, 0.08, 0.19, 0.72 * step(0.05, a));\n" \
		+ " vec4 edge = vec4(1.0, 0.77, 0.42, outline);\n" \
		+ " COLOR = mix(fill, edge, outline);\n}\n"
	var sm := ShaderMaterial.new(); sm.shader = sh
	elyra_silhouette.material = sm
	world_node.add_child(elyra_silhouette)


func _make_arc() -> void:
	# One crystal blade (canon): image-gen crescent + shard frames (v3),
	# scripts cleanup only. Crescent sweeps around Elyra in facing dir.
	for i in 4:
		arc_frames.append(_tex(ASSETS + "arc_crystal_%d.png" % i))
	arc_node = Sprite2D.new()
	arc_node.texture = arc_frames[1]
	arc_node.centered = true
	arc_node.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	arc_node.material = _glow_mat
	arc_node.modulate = Color(1, 1, 1, 0.0)
	arc_node.visible = false
	world_node.add_child(arc_node)


func _light_texture() -> GradientTexture2D:
	if _tex_cache.has("__light"):
		return _tex_cache["__light"]
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 1)); g.set_color(1, Color(1, 1, 1, 0))
	var t := GradientTexture2D.new()
	t.gradient = g; t.fill = GradientTexture2D.FILL_RADIAL
	t.fill_from = Vector2(0.5, 0.5); t.fill_to = Vector2(1.0, 0.5)
	t.width = 256; t.height = 256
	_tex_cache["__light"] = t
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


## ---- actions: ATK/DASH act, reset, cooldown, effect ----
func try_attack() -> bool:
	if atk_cd > 0.0:
		return false
	atk_cd = ATK_CD
	arc_t = 0.0
	arc_node.visible = true
	var dir_screen: Vector2 = M.grid_dir_to_screen_dir(M.DIRS8[facing])
	# Crescent art points SE; rotate so its sweep faces attack direction.
	arc_node.rotation = dir_screen.angle() - deg_to_rad(58.0)
	arc_node.position = M.grid_to_screen(player, player_z) + dir_screen * 30.0 + Vector2(0, -30)
	arc_node.z_index = elyra_sprite.z_index + 10
	cam.add_shake(1.6)
	return true


func try_dash(input_grid_dir: Vector2 = Vector2.ZERO) -> bool:
	if dash_cd > 0.0 or dash_t > 0.0:
		return false
	dash_cd = DASH_CD
	dash_t = DASH_TIME
	dash_dir = input_grid_dir.normalized() if input_grid_dir.length() > 0.1 else M.DIRS8[facing].normalized()
	facing = M.facing8(dash_dir)
	_after_t = 0.0
	_spawn_afterimage()
	return true


func _spawn_afterimage() -> void:
	var spr := Sprite2D.new()
	spr.texture = elyra_textures[facing]
	spr.centered = false
	spr.offset = elyra_sprite.offset
	spr.scale = elyra_sprite.scale
	spr.position = elyra_sprite.position
	spr.z_index = elyra_sprite.z_index - 1
	spr.modulate = Color(0.65, 0.8, 1.0, 0.45)
	world_node.add_child(spr)
	afterimages.append({"spr": spr, "t": 0.0})


func camera_center(vp: Vector2) -> Vector2:
	return vp * Vector2(0.5, 0.55) # viewport-relative, no hardcoded 640x400


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		var k := (event as InputEventKey).keycode
		if k == KEY_J or k == KEY_Z:
			try_attack()
		elif k == KEY_K or k == KEY_X or k == KEY_SHIFT:
			try_dash()


func _process(delta: float) -> void:
	time_t += delta
	telegraph_t = fposmod(telegraph_t + delta / 2.4, 1.0)
	dn.advance(delta)
	atk_cd = maxf(0.0, atk_cd - delta)
	dash_cd = maxf(0.0, dash_cd - delta)
	# Consume + reset one-shot HUD flags every frame (even on cooldown).
	var input_dir := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	if hud and hud.joystick_vector.length() > 0.12:
		input_dir = hud.joystick_vector
	if hud and hud.attack_pressed:
		hud.attack_pressed = false
		try_attack()
	if hud and hud.dash_pressed:
		hud.dash_pressed = false
		var gd := M.screen_dir_to_grid_dir(input_dir) if input_dir.length() > 0.1 else Vector2.ZERO
		try_dash(gd)
	# Movement / dash burst (collision + stairs/bridge via move_actor).
	if dash_t > 0.0:
		dash_t -= delta
		var res_d: Dictionary = world.move_actor(player, dash_dir * DASH_SPEED * delta)
		player = res_d["pos"]; player_z = res_d["z"]
		_after_t -= delta
		if _after_t <= 0.0:
			_after_t = 0.035
			_spawn_afterimage()
	elif input_dir.length() > 0.1:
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
	# Camera: viewport-relative centre + lookahead.
	var target := M.grid_to_screen(player, player_z)
	var cam_pos: Vector2 = cam.update(delta, target, vel_screen)
	world_node.position = camera_center(get_viewport_rect().size) - cam_pos
	weather_layer.advance(delta)
	var combined: Color = weather_layer.system.combined_grade(dn.modulate())
	modulate_node.color = combined
	# Elyra readability floor in weather (v1 defect: washed at rain-night):
	# counter-boost her modulate toward 0.60 luminance, capped, weather only.
	if weather_layer.system.kind != WS.Kind.CLEAR:
		var lum := (combined.r + combined.g + combined.b) / 3.0
		var boost := clampf(0.60 / maxf(lum, 0.05), 1.0, 1.9)
		elyra_sprite.modulate = Color(boost, boost, boost)
	else:
		elyra_sprite.modulate = Color.WHITE
	# Elyra: authored dir texture, feet anchored, walk bob, contact shadow.
	elyra_sprite.texture = elyra_textures[facing]
	var tex_size := elyra_sprite.texture.get_size()
	elyra_sprite.offset = Vector2(-tex_size.x * 0.5, -tex_size.y + 5)
	var bob := sin(time_t * 11.0) * 2.0 if input_dir.length() > 0.1 or dash_t > 0.0 else 0.0
	elyra_sprite.position = target + Vector2(0, bob)
	elyra_sprite.z_index = M.depth_key(player, player_z) + 5
	elyra_shadow.position = target + Vector2(0, 2)
	elyra_shadow.z_index = elyra_sprite.z_index - 3
	# Occlusion guarantee: houses + trees + props + lamps. Footprint test OR
	# screen-rect depth test -> occluder fades (hysteresis, fast in) AND
	# Elyra silhouette/ring shows while anything blocks her. Never hidden.
	# Body-core rect (texture has transparent margins; full rect false-fires
	# on side houses whose roof corner clips her bounding box).
	var actor_rect := Rect2(target + Vector2(-16, -58) * ELYRA_SCALE,
		Vector2(32, 60) * ELYRA_SCALE)
	var actor_depth := M.depth_key(player, player_z)
	var any_occluded := false
	for o in occluders:
		var spr: Sprite2D = o["spr"]
		var fp_hit: bool = OCC.occludes(o["footprint"], player, 2.2, bool(o["on"]))
		var cover := 0.0
		if spr.texture:
			cover = _opaque_cover(o, spr, actor_rect, actor_depth)
		var blocked: bool = OCC.blocked(fp_hit, cover) if spr.texture else fp_hit
		o["on"] = blocked
		any_occluded = any_occluded or blocked
		var want: float = OCC.faded_alpha(o["kind"]) if blocked else OCC.SOLID_ALPHA
		var a := OCC.approach_occluder(spr.modulate.a, want, delta)
		var tint: Color = o["tint"]
		spr.modulate = Color(tint.r, tint.g, tint.b, a)
	elyra_occluded = any_occluded
	_silhouette_a = OCC.approach(_silhouette_a,
		OCC.silhouette_target(any_occluded), delta, OCC.SILHOUETTE_RATE)
	elyra_silhouette.texture = elyra_sprite.texture
	elyra_silhouette.offset = elyra_sprite.offset
	elyra_silhouette.position = elyra_sprite.position
	elyra_silhouette.modulate.a = _silhouette_a
	elyra_silhouette.visible = _silhouette_a > 0.02
	elyra_ring.position = target + Vector2(0, 2)
	elyra_ring.color.a = 0.55 * _silhouette_a
	elyra_ring.visible = _silhouette_a > 0.02
	# Attack arc effect (transform/alpha only, no redraw).
	if arc_t >= 0.0:
		arc_t += delta
		var t := arc_t / 0.18
		if t >= 1.0:
			arc_t = -1.0
			arc_node.visible = false
		else:
			arc_node.texture = arc_frames[mini(3, int(t * 4.0))]
			arc_node.scale = Vector2.ONE * lerpf(0.42, 0.66, t)
			arc_node.modulate.a = 0.95 * (1.0 - t * t)
	# Afterimages fade out.
	for i in range(afterimages.size() - 1, -1, -1):
		var ai: Dictionary = afterimages[i]
		ai["t"] = float(ai["t"]) + delta
		var spr_ai: Sprite2D = ai["spr"]
		spr_ai.modulate.a = 0.45 * maxf(0.0, 1.0 - float(ai["t"]) / 0.30)
		if float(ai["t"]) >= 0.30:
			spr_ai.queue_free()
			afterimages.remove_at(i)
	# Chimney smoke (positions only).
	for puff in smoke_puffs:
		var t2 := fposmod(time_t / 3.2 + float(puff["phase"]), 1.0)
		var node: Polygon2D = puff["node"]
		node.position = puff["base"] + Vector2(10.0 * t2, -30.0 * t2)
		node.color.a = 0.16 * sin(t2 * PI)
	# Water 2-frame swap (texture change only, ~1.4 Hz).
	_water_t += delta
	if _water_t > 0.7:
		_water_t = 0.0
		_water_frame = 1 - _water_frame
		var wtex := _tex(ASSETS + "terrain/water_f%d.png" % (1 + _water_frame))
		for ws in water_sprites:
			ws.texture = wtex
	# Telegraph redraw only when pulse bucket changes (~24 steps/cycle).
	var bucket := int(telegraph_t * 24.0)
	if bucket != _tel_bucket:
		_tel_bucket = bucket
		telegraph_node.queue_redraw()
	# Night glows/pools/lights only when intensity or camera meaningfully moves.
	_update_night(false, cam_pos)
	if hud:
		var hh := int(dn.hour); var mm := int((dn.hour - hh) * 60.0)
		hud.set_clock("%s %02d:%02d%s" % [dn.phase_name().capitalize(), hh, mm,
			"" if weather_layer.system.kind == WS.Kind.CLEAR else " · " + weather_layer.kind_name()])
		hud.set_cooldowns(atk_cd / ATK_CD, dash_cd / DASH_CD)


## True depth test: fraction of Elyra body samples covered by OPAQUE
## occluder pixels (rect tests false-fire on transparent roof corners).
## Image cached per occluder; only sampled when rects overlap in front.
func _opaque_cover(o: Dictionary, spr: Sprite2D, actor_rect: Rect2, actor_depth: int) -> float:
	if spr.z_index <= actor_depth:
		return 0.0
	var occ_rect := Rect2(spr.position + spr.offset * spr.scale,
		spr.texture.get_size() * spr.scale)
	if not occ_rect.intersects(actor_rect):
		return 0.0
	if not o.has("img"):
		var tex: Texture2D = spr.texture
		if tex is CanvasTexture:
			tex = (tex as CanvasTexture).diffuse_texture
		o["img"] = tex.get_image() if tex else null
	var img: Image = o["img"]
	if img == null:
		return OCC.screen_cover(OCC.core_rect(occ_rect), spr.z_index, actor_rect, actor_depth)
	var covered := 0
	var total := 0
	for ix in 8:
		for iy in 12:
			var pt := actor_rect.position + Vector2(
				actor_rect.size.x * (float(ix) + 0.5) / 8.0,
				actor_rect.size.y * (float(iy) + 0.5) / 12.0)
			total += 1
			if not occ_rect.has_point(pt):
				continue
			var uv := (pt - occ_rect.position) / occ_rect.size
			var px := Vector2i(clampi(int(uv.x * img.get_width()), 0, img.get_width() - 1),
				clampi(int(uv.y * img.get_height()), 0, img.get_height() - 1))
			if img.get_pixel(px.x, px.y).a > 0.5:
				covered += 1
	return float(covered) / float(total)


func _update_night(force: bool, cam_pos: Vector2 = Vector2.ZERO) -> void:
	var night: float = dn.lamp_intensity()
	if not force and absf(night - _last_night) < 0.005 and cam_pos.distance_to(_last_cam) < 40.0:
		return
	_last_night = night
	_last_cam = cam_pos
	var w_int: float = weather_layer.system.intensity if weather_layer else 0.0
	var w_rain: float = w_int if weather_layer and weather_layer.system.kind == WS.Kind.RAIN else 0.0
	var w_snow: float = w_int if weather_layer and weather_layer.system.kind == WS.Kind.SNOW else 0.0
	for wg in window_glows: # lit windows stay lit in all weather (v1 defect)
		var quad: Polygon2D = wg["quad"]
		quad.color.a = minf(0.52 * night * (1.0 + 0.3 * w_rain - 0.25 * w_snow), 0.68) * (wg["house"] as Sprite2D).modulate.a
	for pool in pool_sprites: # rain halos larger/softer; snow: capped so pools
		# never blow to white over bright snow ground (FIX2)
		pool.modulate.a = minf(0.13 * night * (1.0 + 0.55 * w_rain) * (1.0 - 0.55 * w_snow), 0.20)
	for halo in halo_sprites:
		if halo is Sprite2D:
			halo.modulate.a = 0.20 * night
		elif halo is Polygon2D:
			halo.color.a = 0.25 + 0.75 * night
	# Real lights: max 8, hysteresis culled (registry), rest fake pools.
	var real: Array = lights_reg.real_light_ids(cam_pos)
	for l in lights_reg.lights:
		var pl: PointLight2D = light_nodes[l["id"]]
		pl.enabled = (l["id"] in real) and night > 0.02
		pl.energy = lights_reg.energy_for(l, night, time_t) * 0.22 * (1.0 - 0.35 * w_snow)


func _draw_telegraph() -> void:
	telegraph_draw_count += 1
	var tel := T.diamond_polygon(Vector2(8.5, 8.5), 1.4, 1.0)
	var pulse: float = T.pulse(telegraph_t)
	var w_boost := 0.26 if weather_layer and weather_layer.system.kind != WS.Kind.CLEAR else 0.0
	telegraph_node.draw_colored_polygon(tel, Color(T.RED, 0.16 + 0.30 * pulse + w_boost))
	telegraph_node.draw_polyline(PackedVector2Array([tel[0], tel[1], tel[2], tel[3], tel[0]]),
		T.RED, 3.0 + (1.5 if w_boost > 0.0 else 0.0))
