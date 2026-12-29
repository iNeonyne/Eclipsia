extends Node2D
## Briarford town proof — cycle 2 Lane A INTEGRATION (candidate only).
## Implements Lane D 8-district plan + golden path/loops in-engine and
## resolves the shrine/graves conflict (see evidence/cycle2-laneA/README):
## Lane C Banner Shrine + roadside graves stay on the WEST ROAD (discovery
## branches, reader flags); Lane D Shrine & Graves Rise stays EAST in town
## (quiet vista, future plot unmarked in Ch.1, no duplicate trigger).
## Cainos Basic exact-hex palette (style sheet): grass #72751B, stone
## #878579, outline #4F2913, shadow #39160A @30% / #38170D @20%.
## Fixes vs cycle 1: flat roofs -> ridge/gable/eave-shadow/chimney
## composition; cyan windows -> shuttered (day) / warm-lit (Hearth) Modular
## windows, zero cyan; checker paving -> Cainos Stone Ground flat tiles
## (grass-sheet cobble rows were the checker cause); warm-brown shadows
## under houses/trees/props/player. Raw store PNGs: res://local_assets/
## (gitignored, never commit). Elyra = existing sprite, variant-3 triangle
## NOT locked here; A-114 one blade, no weapon shown. Pixel Snapper banned.
## Run: blazium --path arena-blazium res://maps/briarford_cainos_proof.tscn
## Shot game-size: -- --shot=game --out=/abs.png  (1280x720, zoom 1.0)
## Shot overview:  -- --shot=overview --out=/abs.png (districts numbered)
## Headless tests: --headless ... -- --selftest
## Controls: WASD/arrows, touch-drag. Device/FPS/touch/playtest NOT RUN.
## Cycle 3 integration: maps/story_world.gd wires interact triggers/
## staging/objective + Lane B combat (blade/dummy/touch) into this
## town candidate; shot mode stays story-free for clean proof images.
## Touch movement then comes from combat touch controls, not drag.

const StoryWorld := preload("res://maps/story_world.gd")
const DIRS := ["south", "south-east", "east", "north-east", "north",
	"north-west", "west", "south-west"]
const WORLD := Vector2(3840, 2176)
const TILE := 64.0
const WALK_SPEED := 270.0
const SPAWN := Vector2(300, 1088) # west road, golden-path start
const SHADOW := Color(0.224, 0.086, 0.039, 0.30) # #39160A 30%
const CONTACT := Color(0.220, 0.090, 0.051, 0.20) # #38170D 20%
const OUTLINE := Color(0.310, 0.161, 0.075) # #4F2913

# Lane D districts: id -> anchor (walkable point), working labels only.
const DISTRICTS := {
	1: ["West Entry & Ford Gate", Vector2(820, 1088)],
	2: ["Market Green", Vector2(1856, 1216)],
	3: ["Hearth Quarter (Alba)", Vector2(1280, 1664)],
	4: ["Craft Row", Vector2(2880, 1664)],
	5: ["North Homes Lane", Vector2(1856, 544)],
	6: ["Orchard & Ford", Vector2(1856, 1920)],
	7: ["Shrine & Graves Rise (east)", Vector2(3104, 608)],
	8: ["East Road & Aldenmere Vista", Vector2(3456, 1088)],
}
# West-road Lane C branches (NOT town district 7).
const WEST_BRANCHES := {
	"banner_shrine": Vector2(420, 800),
	"roadside_graves": Vector2(420, 1408),
}

var player: CharacterBody2D
var anim: AnimatedSprite2D
var camera: Camera2D
var ysort: Node2D
var ground: TileMapLayer
var facing := 2 # east, arrival direction
var story: Node2D = null # cycle3 story/combat integration (story_world.gd)
var external_touch := false # story touch controls own touch when true
var test_input := Vector2.ZERO
var missing_assets: Array[String] = []
var houses: Array[Dictionary] = []
var blocked_rects: Array[Rect2] = []
var shadow_count := 0
var window_kinds: Array[String] = []
var well_pos := Vector2(1856, 1088)
var _tex_cache: Dictionary = {}
var _shot_mode := ""
var _shot_out := ""
var _shot_frames := -1
var _shot_phys := 0 # physics-frame clock for combat capture timing
var _selftest := false
var _joy_id := -1
var _joy_base := Vector2.ZERO
var _joy_vec := Vector2.ZERO
var _failures := 0


func _ready() -> void:
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--shot="):
			_shot_mode = arg.trim_prefix("--shot=")
			_shot_frames = 0
		elif arg.begins_with("--out="):
			_shot_out = arg.trim_prefix("--out=")
		elif arg == "--selftest":
			_selftest = true
	_build_ground()
	ysort = Node2D.new()
	ysort.name = "YSort"
	ysort.y_sort_enabled = true
	add_child(ysort)
	_build_town()
	_build_player()
	_build_hud()
	if _shot_mode in ["", "story", "banner", "west", "combat", "table"]:
		story = StoryWorld.new()
		story.name = "StoryWorld"
		add_child(story)
		story.setup(self, player, ysort)
		external_touch = true
	if _shot_mode == "game":
		player.position = Vector2(1720, 1200) # on golden path, green ahead
		facing = 2
		_play("idle_east")
		camera.reset_smoothing()
	elif _shot_mode == "story":
		# Cycle5 recapture (cycle4 QC I-1): Remnant was a grey debug
		# circle and Elyra occluded the gate marker. Player stands
		# SW of the marker; candidate Remnant sprite (char-fix, local
		# proof only, not integrated art) covers the dummy circle;
		# debug status id hidden. Screenshot contains local store
		# art: keep out of public repo (DO-NOT-COMMIT).
		player.position = Vector2(3320, 1150)
		facing = 2
		_play("idle_east")
		story.fire("resonance_gate_interact", 1)
		story.fire("remnant_boss_arena_enter")
		if story.get("_status_label") != null:
			story._status_label.visible = false
		if story.boss_dummy != null:
			# Proof staging only: hide grey debug circle, keep dummy
			# live/visible flag so HP/objective logic is unchanged.
			story.boss_dummy.modulate.a = 0.0
		var remnant_path := OS.get_environment("HOME") \
			+ "/workspace/your_files/char-fix-cycle3/7_remnant_boss.png"
		var remnant_img := Image.load_from_file(remnant_path)
		if remnant_img != null:
			var remnant := Sprite2D.new()
			remnant.name = "RemnantCandidateProofSprite"
			remnant.texture = ImageTexture.create_from_image(remnant_img)
			remnant.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			remnant.position = Vector2(3680, 1088 - 95)
			ysort.add_child(remnant)
			_label(ysort, "Remnant (candidate)", Vector2(3596, 852), 20,
				Color(0.98, 0.93, 0.75))
		else:
			push_warning("story shot: Remnant candidate sprite missing")
		camera.reset_smoothing()
	elif _shot_mode == "banner":
		# Cycle4 packet: banner consequence (pennant+marker+toast).
		player.position = Vector2(480, 790)
		facing = 4
		_play("idle_north")
		story.fire("banner_shrine_examine", 0)
		camera.reset_smoothing()
	elif _shot_mode == "west":
		# Cycle4 packet: graves tended + pocket marked consequences.
		player.position = Vector2(500, 1408)
		facing = 2
		_play("idle_east")
		story.fire("graves_examine", 0)
		story.fire("corruption_pocket_interact", 1)
		camera.reset_smoothing()
	elif _shot_mode == "combat":
		# Cycle4 packet: combat in town at the pocket (blade swing
		# fired mid-capture in _process; RED telegraph live).
		player.position = Vector2(420, 1550)
		facing = 0
		_play("idle_south")
		story.fire("corruption_pocket_interact", 0)
		camera.reset_smoothing()
	elif _shot_mode == "table":
		# Cycle4 packet: meal readers -> Second Bowl -> shared table.
		# Boss-outro flag seeded for the proof frame only (candidate).
		player.position = Vector2(1280, 1560)
		facing = 0
		_play("idle_south")
		story.fire("banner_shrine_examine", 0)
		story.fire("graves_examine", 0)
		story.fire("resonance_gate_interact", 1)
		story.set_flag("flag_remnant_boss_defeated")
		story.set_flag("flag_remnant_boss_outro_done")
		story.fire("alba_kitchen_interact")
		story.fire("alba_kitchen_interact")
		story.set_flag("flag_second_bowl_cart_home")
		story.set_flag("flag_second_bowl_staged")
		story.fire("alba_kitchen_interact")
		camera.reset_smoothing()
	elif _shot_mode == "overview":
		player.position = Vector2(1920, 1088)
		facing = 0
		_play("idle_south")
		camera.reset_smoothing()
	if not missing_assets.is_empty():
		push_warning("Briarford proof: missing local assets " + str(missing_assets))
	if _selftest:
		_run_selftest()


# --- local-only store textures (bypass import; PNGs stay out of git) ---

func _tex(file_name: String) -> Texture2D:
	if _tex_cache.has(file_name):
		return _tex_cache[file_name]
	var path := ProjectSettings.globalize_path("res://local_assets/" + file_name)
	var img := Image.load_from_file(path)
	if img == null:
		missing_assets.append(file_name)
		_tex_cache[file_name] = null
		return null
	var tex := ImageTexture.create_from_image(img)
	_tex_cache[file_name] = tex
	return tex


func _region(parent: Node, tex: Texture2D, rect: Rect2, pos: Vector2,
		target: Vector2, modulate := Color.WHITE, rot_deg := 0.0) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	s.position = pos
	s.modulate = modulate
	s.rotation_degrees = rot_deg
	if tex != null:
		s.texture = tex
		s.region_enabled = true
		s.region_rect = rect
		if rot_deg != 0.0: # local x -> world y after 90deg turn
			s.scale = Vector2(target.y / rect.size.x, target.x / rect.size.y)
		else:
			s.scale = Vector2(target.x / rect.size.x, target.y / rect.size.y)
	parent.add_child(s)
	return s


func _poly(parent: Node, pts: PackedVector2Array, color: Color,
		pos := Vector2.ZERO, z := 0) -> Polygon2D:
	var p := Polygon2D.new()
	p.color = color
	p.polygon = pts
	p.position = pos
	p.z_index = z
	parent.add_child(p)
	return p


func _rect_poly(parent: Node, rect: Rect2, color: Color, z := 0) -> Polygon2D:
	return _poly(parent, PackedVector2Array([rect.position,
		Vector2(rect.end.x, rect.position.y), rect.end,
		Vector2(rect.position.x, rect.end.y)]), color, Vector2.ZERO, z)


func _shadow(parent: Node, pos: Vector2, radii: Vector2) -> void:
	# Warm-brown Cainos shadow, added before sprites so it sits under them.
	var pts := PackedVector2Array()
	for i in 28:
		var a := TAU * float(i) / 28.0
		pts.append(Vector2(cos(a) * radii.x, sin(a) * radii.y))
	_poly(parent, pts, SHADOW, pos)
	shadow_count += 1


func _collider(parent: Node, offset: Vector2, size: Vector2,
		register := true) -> void:
	var body := StaticBody2D.new()
	var shape := CollisionShape2D.new()
	var rect := RectangleShape2D.new()
	rect.size = size
	shape.shape = rect
	shape.position = offset
	body.add_child(shape)
	parent.add_child(body)
	if register and parent is Node2D:
		var c: Vector2 = (parent as Node2D).position + offset
		blocked_rects.append(Rect2(c - size * 0.5, size))


func _collider_circle(parent: Node, offset: Vector2, radius: float) -> void:
	var body := StaticBody2D.new()
	var shape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = radius
	shape.shape = circle
	shape.position = offset
	body.add_child(shape)
	parent.add_child(body)
	if parent is Node2D:
		var c: Vector2 = (parent as Node2D).position + offset
		blocked_rects.append(Rect2(c - Vector2(radius, radius),
			Vector2(radius, radius) * 2.0))


# --- ground: grass base + stone plaza + dirt lanes (no checker cobble) ---

func _path_rects() -> Array[Rect2i]:
	# Dirt lanes in cells (64px): golden path, ring, loops, branches.
	return [
		Rect2i(0, 16, 24, 2), # west road -> green (golden)
		Rect2i(33, 16, 27, 2), # green -> east road/vista (8)
		Rect2i(20, 18, 2, 7), # green -> hearth (golden)
		Rect2i(28, 8, 2, 6), # green -> north lane
		Rect2i(14, 7, 34, 2), # north homes lane (5) -> shrine rise (7)
		Rect2i(47, 8, 2, 8), # shrine steps down to east road (loop C)
		Rect2i(42, 16, 2, 9), # east ring down to craft row (loop A)
		Rect2i(21, 24, 22, 2), # hearth -> orchard -> craft (loop B)
		Rect2i(28, 19, 2, 12), # green -> orchard/ford (6)
		Rect2i(17, 9, 2, 15), # north back alley 5<->3 (optional branch)
		Rect2i(6, 11, 2, 5), # west road -> banner shrine branch
		Rect2i(6, 18, 2, 5), # west road -> roadside graves branch
		Rect2i(11, 13, 2, 3), # ford gate -> watch post
	]


func _stone_rects() -> Array[Rect2i]:
	return [
		Rect2i(24, 14, 10, 6), # Market Green plaza (2)
		Rect2i(16, 23, 8, 3), # Hearth forecourt (3)
		Rect2i(44, 6, 8, 4), # Shrine rise clearing (7)
		Rect2i(40, 23, 10, 3), # Craft yard (4)
		Rect2i(11, 15, 4, 4), # Ford gate apron (1)
	]


func _in_rects(rects: Array[Rect2i], cx: int, cy: int) -> bool:
	for r in rects:
		if r.has_point(Vector2i(cx, cy)):
			return true
	return false


func _build_ground() -> void:
	var bg := ColorRect.new()
	bg.color = Color(0.447, 0.459, 0.106) # #72751B
	bg.size = WORLD
	bg.z_index = -200
	add_child(bg)
	# Vista silhouette (8): pale marble ruin, background only, NE horizon.
	var vista := Node2D.new()
	vista.z_index = -150
	add_child(vista)
	var pale := Color(0.667, 0.655, 0.616, 0.72) # #AAA79D
	_poly(vista, PackedVector2Array([Vector2(3520, 560), Vector2(3600, 240),
		Vector2(3670, 560)]), pale)
	_rect_poly(vista, Rect2(3690, 340, 90, 220), pale)
	_poly(vista, PackedVector2Array([Vector2(3670, 340), Vector2(3735, 220),
		Vector2(3800, 340)]), pale)
	var grass_tex := _tex("cainos_grass.png")
	var stone_tex := _tex("cainos_stone.png")
	if grass_tex == null:
		return
	var gsrc := TileSetAtlasSource.new()
	gsrc.texture = grass_tex
	gsrc.texture_region_size = Vector2i(32, 32)
	for x in 8:
		for y in 4: # grass rows only; cobble rows 4-7 = checker, banned here
			gsrc.create_tile(Vector2i(x, y))
	var gset := TileSet.new()
	gset.tile_size = Vector2i(32, 32)
	gset.add_source(gsrc, 0)
	ground = TileMapLayer.new()
	ground.name = "Ground"
	ground.tile_set = gset
	ground.scale = Vector2(2, 2)
	ground.z_index = -100
	ground.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_child(ground)
	for cy in 34:
		for cx in 60:
			var h := absi(cx * 73856093 ^ cy * 19349663)
			var cell := Vector2i(h % 4, (h / 3) % 4)
			if h % 11 == 0:
				cell = Vector2i(4 + h % 4, (h / 5) % 4) # sparse flowers
			ground.set_cell(Vector2i(cx, cy), 0, cell)
	if stone_tex == null:
		return
	# Overlay: flat Cainos stone (#878579 tile 1,1 pure) + sparse speckle;
	# dirt lanes = same tile warm-tinted toward #807F72 family.
	var ssrc := TileSetAtlasSource.new()
	ssrc.texture = stone_tex
	ssrc.texture_region_size = Vector2i(32, 32)
	for t in [Vector2i(1, 1), Vector2i(5, 1), Vector2i(6, 1), Vector2i(2, 2)]:
		ssrc.create_tile(t)
	var sset := TileSet.new()
	sset.tile_size = Vector2i(32, 32)
	sset.add_source(ssrc, 0)
	var stone := TileMapLayer.new()
	stone.name = "StonePlaza"
	stone.tile_set = sset
	stone.scale = Vector2(2, 2)
	stone.z_index = -90
	stone.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_child(stone)
	var dirt := TileMapLayer.new()
	dirt.name = "DirtLanes"
	dirt.tile_set = sset
	dirt.scale = Vector2(2, 2)
	dirt.z_index = -95
	dirt.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	dirt.modulate = Color(0.88, 0.80, 0.64) # warm dirt over stone base
	add_child(dirt)
	var paths := _path_rects()
	var stones := _stone_rects()
	for cy in 34:
		for cx in 60:
			var h := absi(cx * 2654435761 ^ cy * 40503)
			var cell := Vector2i(1, 1)
			if h % 7 == 0:
				cell = Vector2i(5, 1)
			elif h % 13 == 0:
				cell = Vector2i(6, 1)
			if _in_rects(stones, cx, cy):
				stone.set_cell(Vector2i(cx, cy), 0, cell)
			elif _in_rects(paths, cx, cy):
				dirt.set_cell(Vector2i(cx, cy), 0, cell)
	# Ford water (6): muted Modular water strip + stepping stones.
	var water_node := Node2D.new()
	water_node.z_index = -80
	add_child(water_node)
	_rect_poly(water_node, Rect2(1180, 2010, 1480, 150),
		Color(0.30, 0.44, 0.44)) # muted ford water, Cainos value range
	for i in 26:
		var hx := 1220 + (i * 173) % 1400
		var hy := 2030 + (i * 67) % 110
		_rect_poly(water_node, Rect2(hx, hy, 34, 5),
			Color(0.62, 0.72, 0.68, 0.55))
	for i in 5: # stepping stones across ford lane x=28-29 cells
		_shadow(water_node, Vector2(1856, 1990 + i * 42), Vector2(46, 16))
		var pts := PackedVector2Array()
		for j in 20:
			var a := TAU * float(j) / 20.0
			pts.append(Vector2(cos(a) * 42, sin(a) * 15))
		_poly(water_node, pts, Color(0.529, 0.518, 0.475), # #878579
			Vector2(1856, 1984 + i * 42))


# --- buildings: composed roofs, shuttered/warm windows, shadows ---

func _house(base: Vector2, width: float, roof: String, wall: String,
		door_rect: Rect2, label: String, warm_windows := false,
		chimney := true) -> Node2D:
	var node := Node2D.new()
	node.name = label
	node.position = base
	ysort.add_child(node)
	houses.append({"name": label, "base": base, "width": width})
	_shadow(node, Vector2(22, 12), Vector2(width * 0.58, 34))
	var wall_rects := {
		"brick": Rect2(240, 96, 128, 96),
		"log": Rect2(16, 96, 128, 96),
		"plaster": Rect2(704, 96, 128, 96),
	}
	var wall_h := 124.0
	var wall_tex := _tex("mod_wall.png")
	if wall_tex != null:
		_region(node, wall_tex, wall_rects[wall], Vector2(0, -wall_h * 0.5),
			Vector2(width, wall_h), Color(0.92, 0.88, 0.82))
	else:
		_rect_poly(node, Rect2(-width * 0.5, -wall_h, width, wall_h),
			Color(0.85, 0.75, 0.6))
	# Door (muted) + windows: shuttered by day, warm-lit at Hearth.
	# Modular cyan pane rows are never used (cyan-window defect fix).
	_region(node, _tex("mod_door.png"), door_rect, Vector2(0, -48),
		Vector2(60, 96), Color(0.66, 0.58, 0.52))
	var win_rect := Rect2(47, 608, 66, 108) if warm_windows \
		else Rect2(47, 32, 66, 108)
	window_kinds.append("warm" if warm_windows else "shuttered")
	for wx in [-width * 0.32, width * 0.32]:
		_rect_poly(node, Rect2(wx - 34, -122, 68, 104),
			Color(0.667, 0.655, 0.616, 0.85)) # pale frame, reads at game size
		_region(node, _tex("mod_window.png"), win_rect, Vector2(wx, -70),
			Vector2(64, 104), Color(1.0, 0.97, 0.92))
	# Roof composition (flat-roof fix): gable ends, two value-stepped
	# slopes, ridge beam, eave contact shadow on wall, chimney + smoke.
	var roof_w := width * 1.12
	var roof_h := 196.0
	var roof_base := -wall_h + 26.0 # eave line, overlaps wall top
	var ridge_y := roof_base - roof_h
	for sx in [-1.0, 1.0]: # gable triangles at both ends
		_poly(node, PackedVector2Array([
			Vector2(sx * width * 0.5, roof_base + 6),
			Vector2(sx * width * 0.5, ridge_y + 34),
			Vector2(sx * (width * 0.5 - 52), roof_base + 6)]),
			Color(0.42, 0.36, 0.30))
	if roof == "thatch":
		_region(node, _tex("mod_roof_thatch.png"), Rect2(16, 16, 128, 192),
			Vector2(0, roof_base - roof_h * 0.5), Vector2(roof_w, roof_h),
			Color(0.88, 0.82, 0.70))
	else:
		var roof_rect := Rect2(48, 14, 128, 194) if roof == "wood_brown" \
			else Rect2(304, 14, 128, 194)
		# Source ridge runs vertical; rotate 90deg so ridge is horizontal.
		_region(node, _tex("mod_roof_wood.png"), roof_rect,
			Vector2(0, roof_base - roof_h * 0.5), Vector2(roof_w, roof_h),
			Color(0.84, 0.78, 0.72), 90.0)
	# North slope lighter / south slope darker value step (Cainos ramp step).
	_rect_poly(node, Rect2(-roof_w * 0.5, ridge_y, roof_w, roof_h * 0.42),
		Color(1, 0.97, 0.90, 0.13))
	_rect_poly(node, Rect2(-roof_w * 0.5, ridge_y + roof_h * 0.58, roof_w,
		roof_h * 0.42), Color(0.22, 0.09, 0.05, 0.16))
	_rect_poly(node, Rect2(-roof_w * 0.5, ridge_y + roof_h * 0.5 - 7,
		roof_w, 14), Color(0.35, 0.22, 0.14, 0.85)) # ridge beam
	_rect_poly(node, Rect2(-roof_w * 0.5, ridge_y + roof_h * 0.5 - 7,
		roof_w, 3), Color(0.62, 0.48, 0.34, 0.9)) # ridge highlight
	_rect_poly(node, Rect2(-width * 0.5, roof_base, width, 22), CONTACT)
	if chimney:
		var cx := width * 0.30
		_rect_poly(node, Rect2(cx - 17, ridge_y - 6, 34, 74),
			Color(0.45, 0.36, 0.30))
		_rect_poly(node, Rect2(cx - 21, ridge_y - 14, 42, 12), OUTLINE)
		for i in 3: # smoke puffs, soft warm grey
			var pts := PackedVector2Array()
			for j in 16:
				var a := TAU * float(j) / 16.0
				pts.append(Vector2(cos(a) * (13 + i * 6),
					sin(a) * (10 + i * 4)))
			_poly(node, pts, Color(0.85, 0.83, 0.78, 0.35 - i * 0.09),
				Vector2(cx + i * 14, ridge_y - 34 - i * 26))
	_collider(node, Vector2(0, -32), Vector2(width - 36, 72))
	return node


func _prop(tex_name: String, rect: Rect2, base: Vector2, target_h: float,
		collider_r := 0.0, modulate := Color.WHITE) -> Node2D:
	var node := Node2D.new()
	node.position = base
	ysort.add_child(node)
	_shadow(node, Vector2(8, 6),
		Vector2(target_h * rect.size.x / rect.size.y * 0.42, 13))
	var target_w := target_h * rect.size.x / rect.size.y
	var tex := _tex(tex_name)
	if tex != null:
		_region(node, tex, rect, Vector2(0, -target_h * 0.5),
			Vector2(target_w, target_h), modulate)
	else:
		_rect_poly(node, Rect2(-target_w * 0.5, -target_h, target_w, target_h),
			Color(0.4, 0.55, 0.3))
	if collider_r > 0.0:
		_collider_circle(node, Vector2(0, -6), collider_r)
	return node


func _tree(base: Vector2, variant: int, target_h := 250.0) -> void:
	# Cainos plant-with-shadow sheet: baked warm shadow travels with tree.
	var rects := [Rect2(24, 14, 113, 139), Rect2(161, 17, 95, 136),
		Rect2(295, 31, 83, 120)]
	_prop("cainos_plant_shadow.png", rects[variant % 3], base, target_h, 20.0)


func _bush(base: Vector2, variant: int) -> void:
	var rects := [Rect2(216, 185, 50, 44), Rect2(282, 186, 41, 47),
		Rect2(156, 190, 41, 33), Rect2(346, 190, 43, 37)]
	_prop("cainos_plant_shadow.png", rects[variant % 4], base, 62.0)


func _fence_run(from: Vector2, to: Vector2) -> void:
	var node := Node2D.new()
	node.position = from
	ysort.add_child(node)
	var length := from.distance_to(to)
	var seg_w := 150.0
	var count := int(ceil(length / seg_w))
	for i in count:
		var p := from.lerp(to, (float(i) + 0.5) / float(count)) - from
		_region(node, _tex("mod_fence.png"), Rect2(8, 96, 78, 30),
			p + Vector2(0, -26), Vector2(seg_w, 58), Color(0.88, 0.82, 0.76))
	_collider(node, (to - from) * 0.5 + Vector2(0, -8), Vector2(length, 26))


func _marker(base: Vector2, h: float, lean := 0.0) -> void:
	# Grave/shrine stone: Cainos struct grey + outline, tended or leaning.
	var node := Node2D.new()
	node.position = base
	node.rotation_degrees = lean
	ysort.add_child(node)
	_shadow(node, Vector2(6, 5), Vector2(26, 9))
	_poly(node, PackedVector2Array([Vector2(-16, 0), Vector2(-16, -h + 14),
		Vector2(0, -h), Vector2(16, -h + 14), Vector2(16, 0)]),
		Color(0.463, 0.443, 0.416)) # #767469 wall ramp
	_poly(node, PackedVector2Array([Vector2(-16, 0), Vector2(-16, -h + 14),
		Vector2(-8, -h + 6), Vector2(-8, 0)]), Color(0.310, 0.161, 0.075, 0.35))
	_collider_circle(node, Vector2(0, -4), 15.0)


func _gate_posts(x: float, road_y: float, label: String) -> void:
	for dy in [-110.0, 110.0]:
		var node := Node2D.new()
		node.name = label
		node.position = Vector2(x, road_y + dy)
		ysort.add_child(node)
		_shadow(node, Vector2(8, 6), Vector2(30, 11))
		_rect_poly(node, Rect2(-13, -120, 26, 120), Color(0.35, 0.22, 0.14))
		_rect_poly(node, Rect2(-19, -134, 38, 16), OUTLINE)
		_collider_circle(node, Vector2(0, -6), 18.0)


func _build_town() -> void:
	# 1 West Entry & Ford Gate + Lane C west-road branches.
	_gate_posts(780, 1088, "FordGate")
	_house(Vector2(820, 880), 250, "wood_beige", "log",
		Rect2(216, 32, 48, 64), "WatchPost", false, false)
	_prop("cainos_props_shadow.png", Rect2(99, 160, 29, 32),
		Vector2(880, 1180), 76.0, 14.0) # signpost
	_prop("cainos_props_shadow.png", Rect2(160, 18, 39, 46),
		Vector2(700, 1210), 92.0, 30.0) # cart-yard crates
	_prop("cainos_props_shadow.png", Rect2(162, 153, 31, 36),
		Vector2(790, 1230), 78.0, 26.0)
	# Banner Shrine (west road, Lane C): fallen-banner pole + statue.
	var banner := Node2D.new()
	banner.name = "BannerShrineWest"
	banner.position = Vector2(420, 740)
	ysort.add_child(banner)
	_shadow(banner, Vector2(10, 6), Vector2(52, 14))
	_rect_poly(banner, Rect2(-5, -170, 10, 170), Color(0.35, 0.22, 0.14))
	_poly(banner, PackedVector2Array([Vector2(5, -168), Vector2(112, -148),
		Vector2(112, -82), Vector2(5, -104)]),
		Color(0.42, 0.30, 0.48, 0.92)) # muted purple banner, candidate
	_rect_poly(banner, Rect2(5, -168, 107, 9), Color(0.78, 0.65, 0.25, 0.9))
	_collider_circle(banner, Vector2(0, -6), 16.0)
	_prop("cainos_props_shadow.png", Rect2(445, 21, 38, 72),
		Vector2(520, 760), 130.0, 24.0)
	# Roadside graves (west road, Lane C): leaning, unnamed markers.
	for i in 5:
		_marker(Vector2(330 + i * 62, 1470 + (i % 2) * 26), 54.0,
			-7.0 + i * 3.5)
	# 2 Market Green: shop faces green, stalls/cart on south edge, well.
	_house(Vector2(1856, 896), 380, "wood_brown", "log",
		Rect2(216, 32, 48, 64), "Shop")
	var well := _prop("cainos_props_shadow.png", Rect2(353, 269, 97, 72),
		well_pos, 150.0, 58.0)
	var wpts := PackedVector2Array()
	for i in 24:
		var a := TAU * float(i) / 24.0
		wpts.append(Vector2(cos(a) * 44, sin(a) * 24))
	_poly(well, wpts, Color(0.30, 0.44, 0.44, 0.92), Vector2(0, -78))
	_prop("cainos_props_shadow.png", Rect2(292, 19, 63, 41),
		Vector2(1620, 1310), 72.0, 30.0) # bench/stall, off walk lane
	_prop("cainos_props_shadow.png", Rect2(292, 19, 63, 41),
		Vector2(2100, 1310), 72.0, 30.0)
	_prop("cainos_props_shadow.png", Rect2(160, 18, 39, 46),
		Vector2(2210, 1030), 92.0, 30.0) # trader cart crates
	_prop("cainos_props_shadow.png", Rect2(453, 118, 28, 37),
		Vector2(1560, 980), 84.0, 16.0) # lanterns
	_prop("cainos_props_shadow.png", Rect2(453, 118, 28, 37),
		Vector2(2160, 980), 84.0, 16.0)
	_prop("cainos_props_shadow.png", Rect2(96, 30, 37, 31),
		Vector2(1490, 1120), 66.0, 26.0) # notice-board chest proxy
	var pole := Node2D.new()
	pole.name = "GreenBannerPole"
	pole.position = Vector2(2050, 1020)
	ysort.add_child(pole)
	_shadow(pole, Vector2(8, 6), Vector2(34, 11))
	_rect_poly(pole, Rect2(-5, -190, 10, 190), Color(0.35, 0.22, 0.14))
	_poly(pole, PackedVector2Array([Vector2(5, -188), Vector2(92, -170),
		Vector2(92, -108), Vector2(5, -126)]), Color(0.42, 0.30, 0.48, 0.92))
	_rect_poly(pole, Rect2(5, -188, 87, 8), Color(0.78, 0.65, 0.25, 0.9))
	_collider_circle(pole, Vector2(0, -6), 15.0)
	for rug in [Rect2(1560, 1130, 150, 90), Rect2(2010, 1130, 150, 90)]:
		var rug_node := Node2D.new()
		rug_node.position = rug.position
		rug_node.z_index = -70
		add_child(rug_node)
		_rect_poly(rug_node, Rect2(0, 0, rug.size.x, rug.size.y),
			Color(0.48, 0.34, 0.30, 0.85))
		_rect_poly(rug_node, Rect2(10, 10, rug.size.x - 20, rug.size.y - 20),
			Color(0.62, 0.48, 0.34, 0.85))
	_prop("cainos_props_shadow.png", Rect2(162, 153, 31, 36),
		Vector2(1590, 1010), 78.0, 26.0)
	_prop("cainos_props_shadow.png", Rect2(165, 217, 23, 34),
		Vector2(2140, 1010), 62.0, 18.0)
	# 3 Hearth Quarter: Alba table house (inn merged, D proposal), warm.
	_house(Vector2(1280, 1504), 430, "thatch", "plaster",
		Rect2(120, 32, 48, 64), "AlbaHearthHouse", true, true)
	_house(Vector2(740, 1520), 280, "wood_beige", "log",
		Rect2(312, 32, 48, 64), "HearthCottage", true, false)
	_prop("cainos_props_shadow.png", Rect2(165, 217, 23, 34),
		Vector2(1020, 1560), 62.0, 18.0) # herb pots
	_prop("cainos_props_shadow.png", Rect2(165, 217, 23, 34),
		Vector2(1540, 1560), 62.0, 18.0)
	_fence_run(Vector2(980, 1620), Vector2(1160, 1620)) # herb garden, gap at path
	_fence_run(Vector2(1400, 1620), Vector2(1580, 1620))
	# 4 Craft Row: smith shed + storehouse, anvil-yard clutter.
	_house(Vector2(2750, 1504), 390, "wood_brown", "brick",
		Rect2(408, 32, 48, 64), "SmithRepair")
	_house(Vector2(3300, 1472), 300, "thatch", "log",
		Rect2(120, 32, 48, 64), "Storehouse", false, false)
	_prop("cainos_props_shadow.png", Rect2(162, 153, 31, 36),
		Vector2(2520, 1590), 78.0, 26.0) # quench barrel
	_prop("cainos_props_shadow.png", Rect2(160, 18, 39, 46),
		Vector2(3020, 1590), 92.0, 30.0)
	_prop("cainos_props_shadow.png", Rect2(3, 430, 60, 42),
		Vector2(3150, 1620), 92.0, 34.0) # stone pile
	# 5 North Homes Lane: three varied homes + big briar tree at bend.
	_house(Vector2(1050, 448), 300, "wood_beige", "plaster",
		Rect2(312, 32, 48, 64), "NorthHomeW")
	_house(Vector2(1600, 416), 320, "thatch", "brick",
		Rect2(216, 32, 48, 64), "NorthHomeC")
	_house(Vector2(2150, 448), 300, "wood_brown", "log",
		Rect2(216, 32, 48, 64), "NorthHomeE")
	_tree(Vector2(2080, 650), 0, 300.0) # briar landmark, east of connector
	_fence_run(Vector2(900, 560), Vector2(1060, 560))
	_fence_run(Vector2(2020, 560), Vector2(2180, 560))
	# 6 Orchard & Ford: rows, hut, baskets; ford water in ground pass.
	_house(Vector2(1420, 1888), 260, "thatch", "plaster",
		Rect2(120, 32, 48, 64), "FordHut", true, false)
	for i in 6:
		_tree(Vector2(2180 + (i % 3) * 210, 1820 + (i / 3) * 190), i, 215.0)
	_prop("cainos_props_shadow.png", Rect2(165, 217, 23, 34),
		Vector2(2050, 1960), 62.0, 18.0)
	# 7 Shrine & Graves Rise (east, town): arch + statue + tended graves.
	_prop("cainos_struct.png", Rect2(416, 32, 96, 96), Vector2(3200, 480),
		170.0, 30.0) # Cainos stone arch
	_prop("cainos_props_shadow.png", Rect2(445, 21, 38, 72),
		Vector2(3200, 560), 140.0, 24.0)
	for i in 4: # tended, upright, flowers = future plot stays unmarked
		_marker(Vector2(3380 + (i % 2) * 70, 500 + (i / 2) * 80), 58.0, 0.0)
	_prop("cainos_props_shadow.png", Rect2(292, 19, 63, 41),
		Vector2(3020, 620), 72.0, 30.0) # bench, vista over roofs
	# 8 East Road & Vista: soft story gate (diegetic, signed, never invisible).
	_gate_posts(3560, 1088, "EastGate")
	var gate := Node2D.new()
	gate.name = "EastSoftGate"
	gate.position = Vector2(3560, 1088)
	ysort.add_child(gate)
	_shadow(gate, Vector2(10, 60), Vector2(26, 90))
	_rect_poly(gate, Rect2(-10, -92, 20, 184), Color(0.35, 0.22, 0.14, 0.92))
	_rect_poly(gate, Rect2(-10, -92, 20, 14), Color(0.78, 0.65, 0.25, 0.9))
	_collider(gate, Vector2(0, 0), Vector2(36, 210)) # broken-cart barrier
	_prop("cainos_props_shadow.png", Rect2(160, 18, 39, 46),
		Vector2(3480, 1210), 92.0, 30.0) # broken cart crates
	_prop("cainos_props_shadow.png", Rect2(96, 224, 30, 32),
		Vector2(3450, 980), 76.0, 14.0) # sign
	for hy in [240.0, 420.0, 600.0, 780.0, 1420.0, 1600.0, 1780.0, 1960.0]:
		_tree(Vector2(3580, hy), int(hy) % 3, 260.0) # briar hedge, east edge
	var hedge_n := Node2D.new()
	hedge_n.position = Vector2(3580, 460)
	ysort.add_child(hedge_n)
	_collider(hedge_n, Vector2.ZERO, Vector2(44, 1020))
	var hedge_s := Node2D.new()
	hedge_s.position = Vector2(3580, 1700)
	ysort.add_child(hedge_s)
	_collider(hedge_s, Vector2.ZERO, Vector2(44, 1020))
	# Trees/bushes frame districts, keep lanes >=2 tiles clear.
	var trees := [Vector2(240, 700), Vector2(240, 1500), Vector2(620, 560),
		Vector2(1150, 760), Vector2(2450, 700), Vector2(2720, 500),
		Vector2(3650, 760), Vector2(3650, 1450), Vector2(700, 1850),
		Vector2(1050, 2000), Vector2(2950, 1950), Vector2(3400, 1850),
		Vector2(640, 1088 - 380), Vector2(2600, 1088 - 330)]
	for i in trees.size():
		_tree(trees[i], i, 235.0 + float(i % 3) * 22.0)
	var bushes := [Vector2(660, 980), Vector2(1450, 860), Vector2(2280, 860),
		Vector2(900, 1400), Vector2(1700, 1450), Vector2(2400, 1400),
		Vector2(1250, 620), Vector2(2350, 620), Vector2(3050, 760),
		Vector2(1600, 1980), Vector2(2550, 1750), Vector2(700, 1650)]
	for i in bushes.size():
		_bush(bushes[i], i)
	# World bounds (soft edges in fiction: hedge/ford/slope; hard only here).
	_collider(self, Vector2(WORLD.x * 0.5, -20), Vector2(WORLD.x + 80, 40), false)
	_collider(self, Vector2(WORLD.x * 0.5, WORLD.y + 20),
		Vector2(WORLD.x + 80, 40), false)
	_collider(self, Vector2(-20, WORLD.y * 0.5), Vector2(40, WORLD.y + 80), false)
	_collider(self, Vector2(WORLD.x + 20, WORLD.y * 0.5),
		Vector2(40, WORLD.y + 80), false)


# --- player + camera (game-size zoom 1.0, ~150px figure at 720p) ---

func _make_frames() -> SpriteFrames:
	var frames := SpriteFrames.new()
	frames.remove_animation("default")
	for dir_name in DIRS:
		frames.add_animation("idle_" + dir_name)
		frames.add_frame("idle_" + dir_name,
			load("res://assets/elyra/idle/%s.png" % dir_name))
		frames.add_animation("walk_" + dir_name)
		frames.set_animation_speed("walk_" + dir_name, 10.0)
		frames.set_animation_loop("walk_" + dir_name, true)
		for i in 8:
			frames.add_frame("walk_" + dir_name,
				load("res://assets/elyra/walk/%s/frame_%03d.png" % [dir_name, i]))
	return frames


func _build_player() -> void:
	player = CharacterBody2D.new()
	player.name = "Player"
	player.position = SPAWN
	ysort.add_child(player)
	_shadow(player, Vector2(6, 4), Vector2(34, 12))
	var shape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = 17.0
	shape.shape = circle
	shape.position = Vector2(0, -8)
	player.add_child(shape)
	anim = AnimatedSprite2D.new()
	anim.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	anim.sprite_frames = _make_frames()
	anim.scale = Vector2(1.25, 1.25)
	anim.position = Vector2(0, -76)
	player.add_child(anim)
	_play("idle_east")
	camera = Camera2D.new()
	camera.name = "Camera"
	camera.position = Vector2(0, -50)
	camera.position_smoothing_enabled = true
	camera.position_smoothing_speed = 6.0
	camera.drag_horizontal_enabled = true
	camera.drag_vertical_enabled = true
	camera.limit_left = 0
	camera.limit_top = 0
	camera.limit_right = int(WORLD.x)
	camera.limit_bottom = int(WORLD.y)
	camera.process_callback = Camera2D.CAMERA2D_PROCESS_PHYSICS
	player.add_child(camera)
	camera.make_current()


func _play(anim_name: String) -> void:
	if anim.animation != anim_name or not anim.is_playing():
		anim.play(anim_name)


func _input_vec() -> Vector2:
	if test_input != Vector2.ZERO:
		return test_input.normalized()
	var v := Vector2.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
		v.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
		v.x += 1
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
		v.y -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
		v.y += 1
	if v == Vector2.ZERO:
		v = story.touch_vector() if external_touch and story != null \
			else _joy_vec
	return v.normalized() if v.length() > 1.0 else v


func _unhandled_input(event: InputEvent) -> void:
	if external_touch:
		return # combat touch controls + story keys own input now
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and _joy_id == -1:
			_joy_id = t.index
			_joy_base = t.position
			_joy_vec = Vector2.ZERO
		elif not t.pressed and t.index == _joy_id:
			_joy_id = -1
			_joy_vec = Vector2.ZERO
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if d.index == _joy_id:
			_joy_vec = ((d.position - _joy_base) / 60.0).limit_length(1.0)
			if _joy_vec.length() < 0.18:
				_joy_vec = Vector2.ZERO


func _physics_process(delta: float) -> void:
	if _shot_mode == "combat":
		# Render fps under xvfb != physics rate; time the swing on
		# the physics clock so telegraph+blade are mid-flight.
		_shot_phys += 1
		if _shot_phys == 28 and story != null:
			story.blade.facing_angle = PI * 0.5
			story.blade.try_attack()
	var v := _input_vec()
	if story != null and story.dash_left > 0.0:
		player.velocity = story.dash_dir * story.DASH_SPEED
	else:
		player.velocity = v * WALK_SPEED \
			* (story.move_factor() if story != null else 1.0)
	player.move_and_slide()
	if story != null:
		story.tick(delta)
	player.position.x = clampf(player.position.x, 30, WORLD.x - 30)
	player.position.y = clampf(player.position.y, 40, WORLD.y - 20)
	if v != Vector2.ZERO:
		var ang := rad_to_deg(atan2(v.x, v.y))
		facing = int(round(ang / 45.0)) % 8
		if facing < 0:
			facing += 8
		_play("walk_" + DIRS[facing])
	else:
		_play("idle_" + DIRS[facing])


func _process(_delta: float) -> void:
	if _shot_frames >= 0:
		camera.drag_horizontal_enabled = false
		camera.drag_vertical_enabled = false
		camera.zoom = Vector2(0.333, 0.333) if _shot_mode == "overview" \
			else Vector2.ONE # game-size zoom for the main proof
		if _shot_mode == "game":
			camera.position_smoothing_enabled = false
			camera.position = Vector2(1856, 980) - player.position
			camera.reset_smoothing()
		_shot_frames += 1
		if (_shot_mode == "combat" and _shot_phys >= 40) \
				or (_shot_mode != "combat" and _shot_frames == 40):
			var img := get_viewport().get_texture().get_image()
			var out := _shot_out if _shot_out != "" \
				else OS.get_user_data_dir() + "/briarford_cycle2.png"
			var err := img.save_png(out)
			print("SHOT_SAVED ", out, " ", img.get_size(), " err=", err, " pocket=", story.pocket_dummy.state_name() if story != null else "-", " blade=", story.blade.state_name() if story != null else "-")
			get_tree().quit(0 if err == OK else 1)


# --- HUD + numbered proof markers ---

func _label(parent: Node, text: String, pos: Vector2, size: int,
		color := Color.WHITE) -> Label:
	var l := Label.new()
	l.text = text
	l.position = pos
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.85))
	l.add_theme_constant_override("shadow_offset_x", 2)
	l.add_theme_constant_override("shadow_offset_y", 2)
	parent.add_child(l)
	return l


func _badge(parent: Node, text: String, pos: Vector2, size := 30) -> void:
	var badge := Label.new()
	badge.text = " " + text + " "
	badge.position = pos
	badge.add_theme_font_size_override("font_size", size)
	badge.add_theme_color_override("font_color", Color.WHITE)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.08, 0.08, 0.14, 0.88)
	sb.border_color = Color(0.95, 0.8, 0.35)
	sb.set_border_width_all(2)
	sb.set_corner_radius_all(14)
	badge.add_theme_stylebox_override("normal", sb)
	parent.add_child(badge)


func _build_hud() -> void:
	var hud := CanvasLayer.new()
	add_child(hud)
	var title := "BRIARFORD — cycle2 districts (candidate, game-size zoom)"
	if _shot_mode == "overview":
		title = "BRIARFORD — cycle2 districts overview (candidate, NOT game-size)"
	_label(hud, title, Vector2(24, 14), 28, Color(0.98, 0.93, 0.75))
	_label(hud, "Golden 1→2→3 • loops A/B/C • user verdict owed • device NOT RUN",
		Vector2(24, 50), 19, Color(0.92, 0.95, 0.9))
	if _shot_mode in ["", "story", "banner", "west", "combat", "table"]:
		return
	var marks := Node2D.new()
	marks.z_index = 4000
	add_child(marks)
	var legend: Array[String] = []
	if _shot_mode == "overview":
		for id in DISTRICTS:
			var off := Vector2(160, -170) if id == 6 else Vector2(-20, -120)
			_badge(marks, str(id), DISTRICTS[id][1] + off, 44)
			legend.append("%d %s" % [id, DISTRICTS[id][0]])
		_badge(marks, "W", WEST_BRANCHES["banner_shrine"] + Vector2(-20, -190), 40)
		legend.append("W west-road Banner Shrine + roadside graves (Lane C)")
	else:
		var spots := [
			["1", Vector2(1580, 760)], ["2", Vector2(1990, 1090)],
			["3", Vector2(1630, 1120)], ["4", Vector2(1500, 920)],
			["5", Vector2(2160, 1260)], ["6", Vector2(1980, 900)],
		]
		for spot in spots:
			_badge(marks, spot[0], spot[1])
		legend = [
			"1 Shop (2 Market Green): composed roof, shuttered windows",
			"2 Well + flat Cainos stone plaza (checker paving fixed)",
			"3 Elyra on golden path 1→2→3, warm shadow, game-size",
			"4 Lantern/props with baked Cainos shadow",
			"5 Bench/stalls on walked route, dirt lane south to Hearth",
			"6 Green banner pole + market rugs/crates dressing",
		]
	var panel := ColorRect.new()
	panel.color = Color(0.05, 0.06, 0.1, 0.82)
	if _shot_mode == "overview":
		panel.position = Vector2(18, 720 - 14 - 5 * 22 - 8)
		panel.size = Vector2(880, 5 * 22 + 8)
	else:
		panel.position = Vector2(18, 720 - 14 - legend.size() * 24 - 10)
		panel.size = Vector2(660, legend.size() * 24 + 10)
	hud.add_child(panel)
	for i in legend.size():
		if _shot_mode == "overview":
			_label(hud, legend[i], panel.position
				+ Vector2(12 + (i / 5) * 440, 5 + (i % 5) * 22), 16,
				Color(0.96, 0.94, 0.86))
		else:
			_label(hud, legend[i], panel.position + Vector2(12, 6 + i * 24),
				17, Color(0.96, 0.94, 0.86))


# --- headless self-test: BFS connectivity + physics walk/collision/Y-sort ---

func _cell_walkable(cx: int, cy: int) -> bool:
	if cx < 0 or cy < 0 or cx >= 60 or cy >= 34:
		return false
	var c := Vector2(cx * TILE + 32, cy * TILE + 32)
	for r in blocked_rects:
		if r.grow(14).has_point(c):
			return false
	return true


func _reachable(from: Vector2, to: Vector2) -> bool:
	var start := Vector2i(int(from.x / TILE), int(from.y / TILE))
	var goal := Vector2i(int(to.x / TILE), int(to.y / TILE))
	var seen := {start: true}
	var queue: Array[Vector2i] = [start]
	while not queue.is_empty():
		var cur: Vector2i = queue.pop_front()
		if cur == goal:
			return true
		for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var n: Vector2i = cur + d
			if not seen.has(n) and _cell_walkable(n.x, n.y):
				seen[n] = true
				queue.append(n)
	return false


func _run_selftest() -> void:
	Engine.time_scale = 6.0
	_failures = 0
	var check := func(name: String, ok: bool, detail: String) -> void:
		print(("PASS " if ok else "FAIL ") + name + " — " + detail)
		if not ok:
			_failures += 1
	await get_tree().physics_frame
	await get_tree().physics_frame
	check.call("assets_local", missing_assets.is_empty(),
		"missing=" + str(missing_assets))
	check.call("ground_cells", ground != null
		and ground.get_used_cells().size() == 60 * 34,
		"cells=" + str(ground.get_used_cells().size() if ground else -1))
	check.call("districts_8", DISTRICTS.size() == 8 and houses.size() >= 10,
		"districts=8 houses=" + str(houses.size()))
	check.call("shadows", shadow_count >= 40, "shadows=" + str(shadow_count))
	check.call("windows_no_cyan_rows", window_kinds.has("shuttered")
		and window_kinds.has("warm"), "kinds=" + str(window_kinds))
	# BFS: golden path, all districts to/from green, loops, west branches.
	var green: Vector2 = DISTRICTS[2][1]
	check.call("golden_bfs", _reachable(SPAWN, DISTRICTS[1][1])
		and _reachable(DISTRICTS[1][1], green)
		and _reachable(green, DISTRICTS[3][1]), "1->2->3 connected")
	var all_ok := true
	for id in DISTRICTS:
		if not _reachable(green, DISTRICTS[id][1]) \
				or not _reachable(DISTRICTS[id][1], green):
			all_ok = false
			print("  unreachable district ", id)
	check.call("loops_no_softlock_bfs", all_ok,
		"all 8 districts reach green and return (loops A/B/C + alley)")
	check.call("west_branches_bfs",
		_reachable(SPAWN, WEST_BRANCHES["banner_shrine"])
		and _reachable(SPAWN, WEST_BRANCHES["roadside_graves"])
		and _reachable(WEST_BRANCHES["banner_shrine"], green),
		"banner shrine + graves rejoin, no dead end")
	check.call("east_gate_blocks_bfs", not _reachable(green, Vector2(3720, 1088)),
		"soft gate barrier blocks onward east, vista anchor reachable")
	# Physics: walk golden path west road -> green (steered waypoints).
	player.position = SPAWN
	for wp in [Vector2(900, 1088), Vector2(1450, 1088), Vector2(1856, 1216),
			Vector2(1780, 1400), Vector2(1780, 1664), Vector2(1280, 1664)]:
		var frames := 0
		while player.position.distance_to(wp) > 36.0 and frames < 900:
			test_input = (wp - player.position).normalized()
			await get_tree().physics_frame
			frames += 1
		if frames >= 900:
			break
	test_input = Vector2.ZERO
	check.call("golden_walk_physics",
		player.position.distance_to(DISTRICTS[3][1]) < 90.0,
		"ended %s near Hearth anchor" % str(player.position.round()))
	# Collision: shop front, tree trunk, east soft gate.
	player.position = Vector2(1856, 986)
	test_input = Vector2.UP
	for i in 90:
		await get_tree().physics_frame
	test_input = Vector2.ZERO
	check.call("collision_house", player.position.y > 886.0
		and player.position.y < 960.0,
		"blocked y=%.0f shop base 896" % player.position.y)
	player.position = Vector2(2080, 730)
	test_input = Vector2.UP
	for i in 90:
		await get_tree().physics_frame
	test_input = Vector2.ZERO
	check.call("collision_tree", player.position.y > 630.0,
		"blocked y=%.0f briar base 650" % player.position.y)
	player.position = Vector2(3400, 1088)
	test_input = Vector2.RIGHT
	for i in 120:
		await get_tree().physics_frame
	test_input = Vector2.ZERO
	check.call("collision_east_gate", player.position.x < 3560.0
		and player.position.x > 3450.0,
		"blocked x=%.0f gate 3560" % player.position.x)
	# Camera + Y-sort structure.
	check.call("camera_game_zoom", camera.zoom == Vector2.ONE
		and camera.limit_right == 3840, "zoom=1 limits=%d" % camera.limit_right)
	var shop: Node2D = ysort.get_node("Shop")
	player.position = Vector2(1856, 776)
	var behind: bool = player.global_position.y < shop.global_position.y
	player.position = Vector2(1856, 956)
	var front: bool = player.global_position.y > shop.global_position.y
	check.call("ysort_walk_behind", ysort.y_sort_enabled
		and player.get_parent() == ysort and shop.get_parent() == ysort
		and behind and front, "order key flips N/S of shop base")
	print("RESULT ", "PASS" if _failures == 0 else "FAIL (%d)" % _failures)
	get_tree().quit(0 if _failures == 0 else 1)
