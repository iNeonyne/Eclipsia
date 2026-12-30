class_name WeatherLayer
extends Node2D
## Weather v2 scene layer, FIX2 round (reQC78/style73 FAIL, blocker 75):
## large irregular image-gen ice plates crossing river cells (desat teal,
## no diamond grid), stronger snow-wash (flowerboxes/vines/base bushes/
## lower canopy, apples muted), trodden path value step + less bright snow
## ground, shrunk/faded drips, irregular wet cobble patches (no per-cell
## checker). FIX round: 8 snow variants, caps, soft puddles, authored eave
## anchors, HUD particle discard. Candidate only.
## Integrates WeatherSystem logic +
## image-gen atlas (assets/) + mask overlays (assets/masks/manifest.json)
## into the iso slice. Zero extra real lights (max 8 lock untouched):
## specular/caps/bounce are fake mask/grade work. Budgets MEDIUM rain 700
## snow 450, pools puddle48/footprint96/drip32, splash80/ripple48.
## Ground decals sit below the RED telegraph and never spawn inside it;
## Elyra/telegraph readability handled in slice grade boost.
## Candidate only: Gate 0/18, final art 0, device/listening NOT RUN.
const WS := preload("res://weather_candidate/weather_system.gd")
const M := preload("res://iso_candidate/iso_math.gd")
const ASSETS := "res://weather_candidate/assets/"
const TELEGRAPH_GRID := Vector2(8.5, 8.5)
const TELEGRAPH_Z := 1490 # decals capped below telegraph depth-2

var system: RefCounted
var slice: Node2D
var rain_layers: Array = []
var snow_layers: Array = []
var puddles: Array = []
var splashes: Array = []
var ripples: Array = []
var drips: Array = []
var footprints: Array = []
var snow_ground: Array = [] # {spr, factor}
var wet_ground: Array = []
var cap_overlays: Array = []
var wet_overlays: Array = []
var breath: Sprite2D
var time_t := 0.0
var _last_cover := -1.0
var _last_wet := -1.0
var _tex_cache: Dictionary = {}


func _tex(name: String) -> Texture2D:
	if not _tex_cache.has(name):
		_tex_cache[name] = load(ASSETS + name)
	return _tex_cache[name]


func _spr(tex_name: String, pos: Vector2, z: int, scale_v: Vector2) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = _tex(tex_name)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	s.position = pos
	s.z_index = z
	s.scale = scale_v
	s.modulate.a = 0.0
	s.visible = false
	slice.world_node.add_child(s)
	return s


func setup(p_slice: Node2D) -> void:
	slice = p_slice
	system = WS.new()
	_make_particles()
	_make_ground_overlays()
	_make_decals()
	_make_house_prop_overlays()
	breath = _spr("breath_puff.png", Vector2.ZERO, 4000, Vector2.ONE)
	refresh(true)


## ---- particles: screen-space, fixed_fps 30, amount_ratio = intensity ----
func _particles(amount: int, tex_name: String, lifetime: float,
		vel: float, grav: Vector2, dir: Vector2, spread: float,
		scale_min: float, scale_max: float, col: Color) -> GPUParticles2D:
	var p := GPUParticles2D.new()
	p.amount = amount
	p.lifetime = lifetime
	p.preprocess = lifetime # full field on first frame (proof + no pop-in)
	p.fixed_fps = 30
	p.visibility_rect = Rect2(-760, -80, 1520, 900)
	p.texture = _tex(tex_name)
	p.position = Vector2(640, -24)
	p.amount_ratio = 0.0
	p.emitting = false
	var mat := ParticleProcessMaterial.new()
	mat.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	mat.emission_box_extents = Vector3(680, 8, 1)
	mat.direction = Vector3(dir.x, dir.y, 0)
	mat.spread = spread
	mat.gravity = Vector3(grav.x, grav.y, 0)
	mat.initial_velocity_min = vel * 0.85
	mat.initial_velocity_max = vel * 1.15
	mat.scale_min = scale_min
	mat.scale_max = scale_max
	mat.color = col
	p.process_material = mat
	return p


func _make_particles() -> void:
	var layer := CanvasLayer.new()
	layer.layer = 6 # above world, below HUD (10); alpha keeps RED readable
	slice.add_child(layer)
	# MEDIUM budget split: rain 420+280=700, snow 270+180=450.
	rain_layers = [
		_particles(420, "rain_streak.png", 1.15, 520.0, Vector2(-46, 320),
			Vector2(-0.12, 1), 4.0, 0.45, 0.65, Color(0.78, 0.85, 0.94, 0.42)),
		_particles(280, "rain_streak.png", 0.95, 660.0, Vector2(-58, 380),
			Vector2(-0.12, 1), 4.0, 0.75, 1.0, Color(0.84, 0.90, 0.98, 0.62)),
	]
	snow_layers = [
		_particles(270, "snowflake_s.png", 7.0, 34.0, Vector2(7, 26),
			Vector2(0.18, 1), 26.0, 0.55, 0.9, Color(0.96, 0.94, 0.90, 0.65)),
		_particles(180, "snowflake_m.png", 5.5, 46.0, Vector2(10, 34),
			Vector2(0.18, 1), 24.0, 0.38, 0.62, Color(0.97, 0.95, 0.91, 0.8)),
	]
	# Particles never draw over HUD: screen-space discard in HUD zones
	# (HP bar, clock, joystick, ATK/DASH) on top of layer 6 < HUD 10, so
	# flakes/rain also stop showing through translucent HUD panels.
	var sh := Shader.new()
	sh.code = "shader_type canvas_item;\n" + \
		"void fragment() { vec2 p = FRAGCOORD.xy / vec2(1280.0, 720.0);\n" + \
		" if (p.x < 0.28 && p.y < 0.09) discard;\n" + \
		" if (p.x > 0.80 && p.y < 0.09) discard;\n" + \
		" if (distance(p * vec2(1.78, 1.0), vec2(0.20, 0.85)) < 0.115) discard;\n" + \
		" if (distance(p * vec2(1.78, 1.0), vec2(1.63, 0.82)) < 0.105) discard;\n" + \
		" if (distance(p * vec2(1.78, 1.0), vec2(1.47, 0.92)) < 0.085) discard;\n" + \
		" COLOR = texture(TEXTURE, UV) * COLOR; }"
	var hud_mat := ShaderMaterial.new()
	hud_mat.shader = sh
	for p in rain_layers + snow_layers:
		p.material = hud_mat
		layer.add_child(p)


## ---- ground snow/wet overlays: full diamond per cell (no checker/holes) --
func _cell_kind(c: Vector2i) -> String:
	if c.x >= 0 and c.x < 18 and c.y >= 0 and c.y < 14:
		var cell: Dictionary = slice.world.cell_at(Vector2(c) + Vector2(0.5, 0.5))
		if cell["kind"] == "water":
			return "water"
		return slice._terrain_kind(c)
	var far_bank: bool = c.x < 0 and c.y >= 3 and c.y <= 11
	if far_bank or c.x >= 18 or c.y < 0 or c.y >= 14:
		return "grass"
	return "water"


func _cell_level(c: Vector2i) -> float:
	if c.x >= 0 and c.x < 18 and c.y >= 0 and c.y < 14:
		var cell: Dictionary = slice.world.cell_at(Vector2(c) + Vector2(0.5, 0.5))
		return 0.0 if cell["kind"] == "water" else float(cell["level"])
	return 1.0 if (c.x < 0 and c.y >= 3 and c.y <= 11) else 0.0


func _variant_for(c: Vector2i, kind: String) -> int:
	# Non-alternating hash pick (no parity checker): plain/drift dominate,
	# trodden+slush only on lanes, icy on river, grass-tips rare on grass.
	var h := absi((c.x * 73856093) ^ (c.y * 19349663) ^ ((c.x + c.y * 3) * 83492791)) % 100
	if kind == "water":
		return 5 # icy sheen + cracks
	if kind in ["cobble", "path"]:
		return 3 if h < 78 else 2 # slush/trodden only, close values, no plain-snow checker
	if kind in ["dirt", "farmland"]:
		return 2 if h < 40 else (7 if h < 70 else 0)
	if h < 34: return 0
	if h < 56: return 1 # drift mounds
	if h < 72: return 6 # drift ridges
	if h < 84: return 7 # pebble sparkle
	if h < 93: return 4 # dry grass tips
	return 2


func _make_ground_overlays() -> void:
	var water_cells: Array = []
	var lane_cells: Array = []
	for x in range(-4, 22):
		for y in range(-4, 18):
			var c := Vector2i(x, y)
			var kind := _cell_kind(c)
			if kind == "water":
				water_cells.append(c) # ice = large plates below, no per-cell diamond
				continue
			if kind in ["cobble", "path"]:
				lane_cells.append(c)
			var lvl := _cell_level(c)
			var ctr := M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
			var z := M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl) - 4
			# 96x48 variant sprite overlaps the 64x32 cell: feathered
			# irregular rims cross cell borders, seams/checker broken.
			# FIX2: lanes sit one value step below plain snow (trodden
			# texture + lower alpha) so the path reads faintly, not slab.
			var factor := 0.96
			if kind in ["cobble", "path"]:
				factor = 0.88
			elif kind in ["dirt", "farmland"]:
				factor = 0.93
			var tex := "snow_var_%d.png" % _variant_for(c, kind)
			var s := _spr(tex, ctr, z, Vector2.ONE)
			s.flip_h = absi(x * 31 + y * 17) % 2 == 0
			# smooth low-frequency tint drift, never alternating per tile
			var tv := 0.995 + 0.012 * sin(float(x) * 0.55 + float(y) * 0.35)
			s.set_meta("tint", tv)
			snow_ground.append({"spr": s, "factor": factor, "kind": kind})
	# River ice: LARGE irregular image-gen plates (288x104, ~4.5 cells wide)
	# placed greedily with jitter/rotation/flip so plates cross cell borders
	# and the diamond grid never reads; desaturated in texture + tint.
	var rng := RandomNumberGenerator.new()
	rng.seed = 20261231
	water_cells.sort_custom(func(a, b): return absi(a.x * 73856093 ^ a.y * 19349663) < absi(b.x * 73856093 ^ b.y * 19349663))
	var placed: Array = []
	var plate_i := 0
	for c in water_cells:
		var g := Vector2(c) + Vector2(0.5, 0.5)
		var ok := true
		for p in placed:
			if g.distance_to(p) < 2.0:
				ok = false
				break
		if not ok:
			continue
		placed.append(g)
		var jit := Vector2(rng.randf_range(-0.35, 0.35), rng.randf_range(-0.35, 0.35))
		var sc := rng.randf_range(1.0, 1.38)
		var s := _spr("ice_plate_%d.png" % (plate_i % 3),
			M.grid_to_screen(g + jit, 0.0),
			mini(M.depth_key(g, 0.0) - 3, TELEGRAPH_Z), Vector2(sc, sc * 0.92))
		s.flip_h = plate_i % 2 == 0
		s.rotation = rng.randf_range(-0.055, 0.055)
		s.set_meta("tint", 0.94)
		snow_ground.append({"spr": s, "factor": 0.88, "kind": "water"})
		plate_i += 1
	# Rain wet cobble: irregular image-gen patches crossing cells, sparse
	# greedy spacing — replaces per-cell wet tiles (checker read).
	var wet_placed: Array = []
	var wet_i := 0
	for c in lane_cells:
		var g := Vector2(c) + Vector2(0.5, 0.5)
		var ok := true
		for p in wet_placed:
			if g.distance_to(p) < 2.3:
				ok = false
				break
		if not ok:
			continue
		wet_placed.append(g)
		var lvl := _cell_level(c)
		var sc := rng.randf_range(0.85, 1.25)
		var w := _spr("wet_patch_%d.png" % (wet_i % 3),
			M.grid_to_screen(g, lvl),
			mini(M.depth_key(g, lvl) - 3, TELEGRAPH_Z), Vector2(sc, sc))
		w.flip_h = wet_i % 2 == 1
		w.rotation = rng.randf_range(-0.045, 0.045)
		wet_ground.append(w)
		wet_i += 1
	# Drift mounds piled against house south bases + fences (detail layer).
	var drift_spots := [Vector2(5.2, 4.3), Vector2(6.6, 4.4), Vector2(10.2, 4.3),
		Vector2(11.6, 4.4), Vector2(6.2, 13.3), Vector2(15.2, 5.3), Vector2(16.6, 5.4),
		Vector2(14.8, 12.9), Vector2(4.6, 8.9), Vector2(12.9, 6.7)]
	for i in drift_spots.size():
		var g: Vector2 = drift_spots[i]
		var lvl := 2.0 if g.x >= 13.0 else 1.0
		var d := _spr("snow_var_1.png", M.grid_to_screen(g, lvl),
			mini(M.depth_key(g, lvl) - 2, TELEGRAPH_Z), Vector2(0.85, 0.7))
		d.flip_h = i % 2 == 0
		d.set_meta("tint", 1.0)
		snow_ground.append({"spr": d, "factor": 0.9, "kind": "drift"})


## ---- pooled decals (zero live allocation) ----
func _ground_spots(count: int, seed_value: int) -> Array:
	# Deterministic spots on walkable ground cells, outside telegraph +
	# house footprints + water. Returns [grid_pos, level].
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_value
	var out: Array = []
	var tries := 0
	while out.size() < count and tries < count * 60:
		tries += 1
		var g := Vector2(rng.randf_range(3.2, 17.6), rng.randf_range(0.4, 13.6))
		if g.distance_to(TELEGRAPH_GRID) < 1.9:
			continue
		var cell: Dictionary = slice.world.cell_at(g)
		if cell["kind"] in ["water", "blocked", "bridge", "stair"]:
			continue
		out.append([g, float(cell["level"])])
	return out


func _make_decals() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 20261230
	for spot in _ground_spots(WS.PUDDLE_POOL, 11):
		var pos := M.grid_to_screen(spot[0], spot[1])
		var z := mini(M.depth_key(spot[0], spot[1]) - 3, TELEGRAPH_Z)
		var sc := rng.randf_range(0.5, 0.85)
		puddles.append(_spr("puddle_soft.png", pos, z, Vector2(sc, sc)))
	for spot in _ground_spots(80, 23): # MEDIUM splash cap
		var pos := M.grid_to_screen(spot[0], spot[1])
		var z := mini(M.depth_key(spot[0], spot[1]) - 3, TELEGRAPH_Z)
		var s := _spr("splash_big.png", pos, z, Vector2.ONE)
		s.set_meta("phase", rng.randf())
		splashes.append(s)
	for spot in _ground_spots(48, 37): # MEDIUM ripple cap, dim + small
		var pos := M.grid_to_screen(spot[0], spot[1])
		var z := mini(M.depth_key(spot[0], spot[1]) - 3, TELEGRAPH_Z)
		var s := _spr("ripple_big.png", pos, z, Vector2(0.7, 0.7))
		s.set_meta("phase", rng.randf())
		ripples.append(s)
	# Footprints: pooled ring along both lanes, iso-staggered.
	for i in WS.FOOTPRINT_POOL:
		var t := float(i) / float(WS.FOOTPRINT_POOL)
		var g: Vector2
		if i % 2 == 0:
			g = Vector2(lerpf(3.6, 12.4, t) + (0.16 if i % 4 == 0 else -0.16), 7.5)
		else:
			g = Vector2(8.5 + (0.16 if i % 4 == 1 else -0.16), lerpf(4.4, 10.6, t))
		if g.distance_to(TELEGRAPH_GRID) < 1.7:
			g += Vector2(0, 2.2)
		var s := _spr("footprint_pair.png", M.grid_to_screen(g, 1.0),
			mini(M.depth_key(g, 1.0) - 3, TELEGRAPH_Z), Vector2(0.62, 0.62))
		s.set_meta("grid", g)
		footprints.append(s)
	# Eave drips: AUTHORED anchors per house (manifest eave_drip_points,
	# read off each sprite eave line; inn/cottage_b slope SE, cottage_a/
	# terrace slope SW, offsets differ per house — no generic row).
	var eave_by_house := {
		"inn": [Vector2(0.10, 0.40), Vector2(0.40, 0.59), Vector2(0.58, 0.52),
			Vector2(0.76, 0.45), Vector2(0.92, 0.39)],
		"cottage_a": [Vector2(0.08, 0.39), Vector2(0.24, 0.45), Vector2(0.42, 0.52),
			Vector2(0.60, 0.59), Vector2(0.90, 0.40)],
		"cottage_b": [Vector2(0.12, 0.41), Vector2(0.38, 0.58), Vector2(0.55, 0.51),
			Vector2(0.73, 0.44), Vector2(0.90, 0.38)],
		"terrace_house": [Vector2(0.10, 0.38), Vector2(0.27, 0.44), Vector2(0.45, 0.51),
			Vector2(0.62, 0.58), Vector2(0.88, 0.41)],
	}
	var idx := 0
	for slot in slice.house_slots:
		var origin := M.grid_to_screen(slot.anchor_grid(), slot.level)
		var tex_size := Vector2(272, 275)
		var anchors: Array = eave_by_house.get(slot.id, [])
		for ai in anchors.size():
			for k in (2 if ai % 2 == 0 else 1): # 8/house = 32 pool
				if idx >= WS.DRIP_POOL:
					break
				var base: Vector2 = origin + (anchors[ai] - slot.anchor_norm) * tex_size * slot.display_scale
				var s := _spr("eave_drip.png", base, M.depth_key(slot.anchor_grid(), slot.level) + 3,
					Vector2(0.55, 0.55))
				s.set_meta("base", base + Vector2(k * 9 - 4, 0))
				s.set_meta("phase", rng.randf())
				s.set_meta("house", slot.id)
				drips.append(s)
				idx += 1


## ---- house/prop mask overlays (cap + wet spec, same transform as base) --
func _overlay(tex_name: String, base_spr: Sprite2D, z_off: int) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = _tex(tex_name)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	s.centered = false
	s.offset = base_spr.offset
	s.scale = base_spr.scale
	s.position = base_spr.position
	s.z_index = base_spr.z_index + z_off
	s.modulate.a = 0.0
	s.visible = false
	slice.world_node.add_child(s)
	return s


func _make_house_prop_overlays() -> void:
	for slot in slice.house_slots:
		var base_spr: Sprite2D = slice.house_sprites[slot.id]
		var file: String = slot.diffuse_path.get_file().trim_suffix(".png")
		cap_overlays.append(_overlay("masks/%s_snow_cap_overlay.png" % file, base_spr, 1))
		wet_overlays.append(_overlay("masks/%s_wet_spec_overlay.png" % file, base_spr, 1))
	# Props + trees: rebuild transform exactly as slice placement.
	for pd in slice.prop_defs:
		var name: String = String(pd[0]).get_file()
		var s := Sprite2D.new()
		s.texture = _tex("masks/prop_%s_snow_cap_overlay.png" % name)
		s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		s.centered = false
		var sz := s.texture.get_size()
		s.offset = Vector2(-sz.x * 0.5, -sz.y + 2)
		s.scale = Vector2.ONE * float(pd[3])
		s.position = M.grid_to_screen(pd[1], pd[2])
		s.z_index = M.depth_key(pd[1], pd[2]) + 2
		s.modulate.a = 0.0
		s.visible = false
		slice.world_node.add_child(s)
		cap_overlays.append(s)
	for td in slice.tree_defs:
		var name: String = String(td[1]).get_file()
		var lvl := 2.0 if td[0].x >= 13 else 1.0
		var s := Sprite2D.new()
		s.texture = _tex("masks/prop_%s_snow_cap_overlay.png" % name)
		s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		s.centered = false
		var sz := s.texture.get_size()
		s.offset = Vector2(-sz.x * 0.5, -sz.y + 4)
		s.scale = Vector2.ONE * float(td[2])
		s.position = M.grid_to_screen(Vector2(td[0]) + Vector2(0.5, 0.5), lvl)
		s.z_index = M.depth_key(Vector2(td[0]) + Vector2(0.5, 0.5), lvl) + 1
		s.modulate.a = 0.0
		s.visible = false
		slice.world_node.add_child(s)
		cap_overlays.append(s)
	# Far-bank trees/bush (slice hardcodes these; mirror transform) — ALL
	# trees capped, no green canopy left across the river.
	for fp in [[Vector2(-2.5, 4.5), "tree_large", 0.8], [Vector2(-3.0, 9.5), "tree_orchard", 0.85],
			[Vector2(-1.5, 10.5), "bush_flower", 1.1]]:
		var fs := Sprite2D.new()
		fs.texture = _tex("masks/prop_%s_snow_cap_overlay.png" % fp[1])
		fs.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		fs.centered = false
		var fsz := fs.texture.get_size()
		fs.offset = Vector2(-fsz.x * 0.5, -fsz.y + 2)
		fs.scale = Vector2.ONE * float(fp[2])
		fs.position = M.grid_to_screen(fp[0], 1.0)
		fs.z_index = M.depth_key(fp[0], 1.0) + 1
		fs.modulate.a = 0.0
		fs.visible = false
		slice.world_node.add_child(fs)
		cap_overlays.append(fs)
	# Lantern caps on every lamp cell.
	for c in slice.lamp_cells:
		var lvl := 2.0 if c.x >= 13 else 1.0
		var ls := Sprite2D.new()
		ls.texture = _tex("masks/lantern_snow_cap_overlay.png")
		ls.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		ls.centered = false
		ls.offset = Vector2(-11, -70)
		ls.scale = Vector2.ONE * 0.82
		ls.position = M.grid_to_screen(Vector2(c) + Vector2(0.5, 0.5), lvl)
		ls.z_index = M.depth_key(Vector2(c) + Vector2(0.5, 0.5), lvl) + 3
		ls.modulate.a = 0.0
		ls.visible = false
		slice.world_node.add_child(ls)
		cap_overlays.append(ls)
	# Bridge deck/rails + stair treads (same transform as slice sprites).
	var br := Sprite2D.new()
	br.texture = _tex("masks/bridge_snow_cap_overlay.png")
	br.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	br.centered = false
	br.position = M.grid_to_screen(Vector2(0, 7), 1.0) - Vector2(32, 16)
	br.z_index = M.depth_key(Vector2(0.5, 7.5), 1.0) - 3
	br.modulate.a = 0.0
	br.set_meta("alpha_factor", 0.45)
	br.visible = false
	slice.world_node.add_child(br)
	cap_overlays.append(br)
	for sc in [Vector2i(12, 7), Vector2i(12, 3)]:
		var st := Sprite2D.new()
		st.texture = _tex("masks/stairs_ne_snow_cap_overlay.png")
		st.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		st.centered = false
		st.position = M.grid_to_screen(Vector2(sc) + Vector2(0.1, 0.5), 1.0) - Vector2(64, 100)
		st.z_index = M.depth_key(Vector2(sc) + Vector2(0.5, 0.5), 1.0) - 2
		st.modulate.a = 0.0
		st.visible = false
		slice.world_node.add_child(st)
		cap_overlays.append(st)


## ---- state ----
func set_weather(kind: int, intensity: float, instant: bool = false) -> void:
	system.unpin()
	system.set_weather(kind, intensity)
	if instant: # proof/story pin: soaked or full cover immediately
		system.intensity = system.target_intensity
		if kind == WS.Kind.RAIN:
			system.wetness = 0.95
			system.snow_cover = 0.0
			system.roof_snow = 0.0
		elif kind == WS.Kind.SNOW:
			system.snow_cover = 0.92
			system.roof_snow = 0.96
			system.wetness = 0.08
		else:
			system.wetness = 0.0
			system.snow_cover = 0.0
			system.roof_snow = 0.0
	if instant: # clear leftover particles of the previous kind
		var off: Array = snow_layers if kind == WS.Kind.RAIN else rain_layers
		if kind == WS.Kind.CLEAR:
			off = rain_layers + snow_layers
		for p in off:
			p.restart()
			p.emitting = false
	refresh(true)
	if slice.telegraph_node:
		slice.telegraph_node.queue_redraw()


func kind_name() -> String:
	match system.kind:
		WS.Kind.RAIN: return "Rain"
		WS.Kind.SNOW: return "Snow"
		_: return "Clear"


func advance(delta: float) -> void:
	time_t += delta
	system.advance(delta)
	refresh(false)
	_animate_pools()


func refresh(force: bool) -> void:
	var rain_on: bool = system.kind == WS.Kind.RAIN and system.intensity > 0.02
	var snow_on: bool = system.kind == WS.Kind.SNOW and system.intensity > 0.02
	for p in rain_layers:
		p.emitting = rain_on
		p.amount_ratio = system.intensity if rain_on else 0.0
	for p in snow_layers:
		p.emitting = snow_on
		p.amount_ratio = system.intensity if snow_on else 0.0
	if force or absf(system.snow_cover - _last_cover) > 0.008:
		_last_cover = system.snow_cover
		for e in snow_ground:
			var a: float = clampf(system.snow_cover * float(e["factor"]) * 1.14, 0.0, 1.0) if e["kind"] != "water" else system.snow_cover * float(e["factor"])
			e["spr"].visible = a > 0.02
			var tv: float = e["spr"].get_meta("tint")
			e["spr"].modulate = Color(tv, tv, tv, clampf(a, 0.0, 1.0))
		for s in cap_overlays:
			s.visible = system.roof_snow > 0.02
			s.modulate.a = clampf(system.roof_snow * float(s.get_meta("alpha_factor", 1.0)), 0.0, 0.98)
		var fa: float = system.snow_uniforms()["footprint_alpha"]
		for s in footprints:
			s.visible = fa > 0.02
			s.modulate.a = fa * 0.85
	if force or absf(system.wetness - _last_wet) > 0.008:
		_last_wet = system.wetness
		var pa: float = system.wet_uniforms()["puddle_alpha"]
		for s in puddles:
			s.visible = pa > 0.02
			s.modulate.a = pa * 0.6
		for s in wet_ground:
			s.visible = system.wetness > 0.03
			s.modulate.a = system.wetness * 0.40
		for s in wet_overlays:
			s.visible = system.wetness > 0.03
			s.modulate.a = system.wetness * 0.42
	breath.visible = snow_on


func _animate_pools() -> void:
	var rain_on: bool = system.kind == WS.Kind.RAIN and system.intensity > 0.02
	var splash_n: int = system.particle_amount("splash")
	var ripple_n: int = system.particle_amount("ripple")
	for i in splashes.size():
		var s: Sprite2D = splashes[i]
		s.visible = rain_on and i < splash_n
		if s.visible:
			var t := fposmod(time_t * 1.9 + float(s.get_meta("phase")), 1.0)
			var sc := 0.55 + 0.6 * t
			s.scale = Vector2(sc, sc)
			s.modulate.a = 0.85 * (1.0 - t) * system.intensity
	for i in ripples.size():
		var s: Sprite2D = ripples[i]
		s.visible = rain_on and i < ripple_n
		if s.visible:
			var t := fposmod(time_t * 1.1 + float(s.get_meta("phase")), 1.0)
			var sc := 0.5 + 0.85 * t
			s.scale = Vector2(sc, sc)
			s.modulate.a = 0.55 * (1.0 - t) * system.intensity
	var drip_rate: float = system.wet_uniforms()["roof_drip_rate"]
	for i in drips.size():
		var s: Sprite2D = drips[i]
		s.visible = rain_on and drip_rate > 0.05 and i < int(WS.DRIP_POOL * drip_rate)
		if s.visible:
			var t := fposmod(time_t * 1.15 + float(s.get_meta("phase")), 1.0)
			# form at eave (grow), then fall with stretch, fade at ground
			var fall := clampf((t - 0.35) / 0.65, 0.0, 1.0)
			s.position = s.get_meta("base") + Vector2(0, 40.0 * fall * fall)
			s.scale = Vector2(0.55 * (1.0 - 0.35 * fall), 0.55 * (0.55 + 0.45 * clampf(t / 0.35, 0.0, 1.0) + 1.1 * fall * fall))
			s.modulate.a = 0.55 * clampf(t / 0.2, 0.0, 1.0) * (1.0 - fall * fall * 0.75)
	if breath.visible:
		var target := M.grid_to_screen(slice.player, slice.player_z)
		var t := fposmod(time_t / 2.6, 1.0)
		breath.position = target + Vector2(20.0 + 14.0 * t, -40.0 - 3.0 * t)
		breath.scale = Vector2.ONE * (0.7 + 0.5 * t)
		breath.modulate.a = 0.55 * sin(t * PI)
		breath.z_index = slice.elyra_sprite.z_index + 2
