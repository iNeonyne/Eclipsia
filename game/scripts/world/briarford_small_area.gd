extends Node2D
## Briarford sanctuary approach — small-area final-quality slice
## (screenshot frame only; not wired into the wider West route).
## Benchmark principles (no copying): Children of Morta (iso craft,
## warm light pools), Eastward (material storytelling), Hyper Light
## Drifter (value hierarchy, one reserved accent), Unsighted (loop /
## secondary silhouette). Focal landmark = shrine on a raised flagstone
## terrace; route grammar = worn path SW -> steps -> shrine; quiet
## ground around Elyra; story evidence = war remains west, corruption
## basin east. Ground is a continuous material field
## (shaders/briarford_ground.gdshader) — no iso diamond tiles, whose
## dark tile edges read as a visible grid. Every visible element is a
## finished sprite or a detailed authored pixel construction; no
## greybox/labels/placeholder shapes. Candidate until independent QC.

const GROUND_SHADER := preload("res://shaders/briarford_ground.gdshader")
const CORRUPTION_SHADER := preload("res://shaders/corruption_pool.gdshader")
const P := {
	"shrine": null,
	"col_tall": null,
	"col_ruin": null,
	"col_fall": null,
	"wall": null,
	"tree": null,
	"dead": null,
	"tuft": null,
	"tuft_s": null,
	"rock": null,
	"rubble": null,
	"rubble_s": null,
	"war": null,
	"shield": null,
	"sword": null,
	"helmet": null,
	"spear": null,
	"banner": null,
	"spike": null,
	"marker": null,
	"backdrop": null,
	"elyra": null,
}

## Detailed pixel construction drawn in one _draw: 4-6px clusters with
## light/shadow ramps (trees, basin rim, tendrils). Finished art, not
## flat shapes: every form carries outline, mid, light and speckle.
class PixelArt:
	extends Node2D
	var rects: Array = [] # [Rect2, Color]
	var polys: Array = [] # [PackedVector2Array, Color]
	var lines: Array = [] # [PackedVector2Array, Color, float]
	var circles: Array = [] # [Vector2, float, Color]
	# Baked once into a single texture sprite: thousands of pixel
	# clusters must not become thousands of per-frame draw calls.
	func _ready() -> void:
		var bounds := Rect2()
		var first := true
		var grow := func(p: Vector2) -> void:
			if first:
				bounds = Rect2(p, Vector2.ZERO)
				first = false
			else:
				bounds = bounds.expand(p)
		for r in rects:
			grow.call(r[0].position)
			grow.call(r[0].end)
		for p in polys:
			for pt in p[0]:
				grow.call(pt)
		for l in lines:
			for pt in l[0]:
				grow.call(pt + Vector2.ONE * l[2])
				grow.call(pt - Vector2.ONE * l[2])
		for c in circles:
			grow.call(c[0] + Vector2.ONE * c[1])
			grow.call(c[0] - Vector2.ONE * c[1])
		if first:
			return
		bounds = bounds.grow(2.0)
		var origin := bounds.position.floor()
		var size := Vector2i(bounds.size.ceil()) + Vector2i(2, 2)
		var img := Image.create(size.x, size.y, false, Image.FORMAT_RGBA8)
		var blend := func(x: int, y: int, col: Color) -> void:
			if x < 0 or y < 0 or x >= size.x or y >= size.y:
				return
			if col.a >= 0.99:
				img.set_pixel(x, y, col)
			else:
				var dst := img.get_pixel(x, y)
				img.set_pixel(x, y, dst.lerp(col, col.a))
		for c in circles:
			var ctr: Vector2 = c[0] - origin
			var rad: float = c[1]
			for y in range(int(ctr.y - rad), int(ctr.y + rad) + 1):
				for x in range(int(ctr.x - rad), int(ctr.x + rad) + 1):
					if Vector2(x, y).distance_to(ctr) <= rad:
						blend.call(x, y, c[2])
		for p in polys:
			var pts := PackedVector2Array()
			var bb := Rect2()
			for i in p[0].size():
				pts.append(p[0][i] - origin)
				bb = Rect2(pts[0], Vector2.ZERO) if i == 0 else bb.expand(pts[i])
			for y in range(int(bb.position.y), int(bb.end.y) + 1):
				for x in range(int(bb.position.x), int(bb.end.x) + 1):
					if Geometry2D.is_point_in_polygon(Vector2(x, y), pts):
						blend.call(x, y, p[1])
		for r in rects:
			var rr: Rect2 = r[0]
			var col: Color = r[1]
			var x0 := int(rr.position.x - origin.x)
			var y0 := int(rr.position.y - origin.y)
			if col.a >= 0.99:
				img.fill_rect(Rect2i(x0, y0, int(ceil(rr.size.x)),
					int(ceil(rr.size.y))), col)
			else:
				for y in range(y0, y0 + int(ceil(rr.size.y))):
					for x in range(x0, x0 + int(ceil(rr.size.x))):
						blend.call(x, y, col)
		for l in lines:
			var pts2: PackedVector2Array = l[0]
			var half: float = l[2] * 0.5
			for s in pts2.size() - 1:
				var a: Vector2 = pts2[s] - origin
				var b: Vector2 = pts2[s + 1] - origin
				var bb2 := Rect2(a, Vector2.ZERO).expand(b).grow(half + 1.0)
				for y in range(int(bb2.position.y), int(bb2.end.y) + 1):
					for x in range(int(bb2.position.x), int(bb2.end.x) + 1):
						var ab := b - a
						var u := clampf((Vector2(x, y) - a).dot(ab)
							/ maxf(ab.length_squared(), 0.001), 0.0, 1.0)
						if Vector2(x, y).distance_to(a + ab * u) <= half:
							blend.call(x, y, l[1])
		var spr := Sprite2D.new()
		spr.texture = ImageTexture.create_from_image(img)
		spr.centered = false
		spr.offset = origin
		spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		add_child(spr)
		rects.clear()
		polys.clear()
		lines.clear()
		circles.clear()

var rng := RandomNumberGenerator.new()
var shards: Array[Node2D] = []
var shard_base: Array[Vector2] = []
var glow: PointLight2D
var crystal_node: Node2D
var crystal_base := Vector2.ZERO
var t := 0.0
var path_pts: Array[Vector2] = [Vector2(90, 790), Vector2(300, 645),
	Vector2(470, 548), Vector2(580, 492), Vector2(652, 448), Vector2(702, 408)]
# Terrace top outline (raised shrine plateau); front face drops south.
var terrace_top: Array[Vector2] = [Vector2(478, 318), Vector2(548, 252),
	Vector2(680, 218), Vector2(852, 222), Vector2(972, 262),
	Vector2(1018, 330), Vector2(948, 388), Vector2(812, 408),
	Vector2(668, 402), Vector2(540, 378)]

func _ready() -> void:
	rng.seed = 20261227
	y_sort_enabled = false
	_build_backdrop()
	_build_ground()
	_build_terrace()
	var world := Node2D.new()
	world.name = "YSortWorld"
	world.y_sort_enabled = true
	add_child(world)
	_dress(world)
	# Combat/cast layer (disjoint module): Elyra animation + 12-shard
	# Dual formation, rusher + telegraph, Nia/Alba, VFX/lighting.
	var cast_combat := BriarfordCastCombat.new()
	cast_combat.name = "CastCombat"
	world.add_child(cast_combat)
	_build_lighting()
	_build_motes()
	_build_foreground()
	var cam := Camera2D.new()
	cam.position = Vector2(640, 360)
	add_child(cam)
	cam.make_current()

func _process(delta: float) -> void:
	t += delta
	for i in shards.size():
		shards[i].position = shard_base[i] + Vector2(0, sin(t * 1.6 + float(i) * 1.3) * 5.0)
	if crystal_node:
		crystal_node.position = crystal_base + Vector2(0, sin(t * 1.1) * 6.0)
	if glow:
		glow.energy = 0.66 + sin(t * 1.4) * 0.07

# ---------- helpers ----------
func _sprite(parent: Node, tex: Texture2D, pos: Vector2, scl: float,
		flip := false, tint := Color.WHITE, z := 0) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = tex
	s.position = pos
	s.scale = Vector2(scl, scl)
	s.flip_h = flip
	s.modulate = tint
	s.z_index = z
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	parent.add_child(s)
	return s

## Finished prop anchored by its feet; contact shadow + foot collision.
func _prop(parent: Node, key: String, foot: Vector2, scl: float,
		flip := false, tint := Color.WHITE, shadow_w := 0.0,
		foot_box := Vector2.ZERO) -> Sprite2D:
	var tex: Texture2D = P[key]
	if tex == null:
		if foot_box != Vector2.ZERO:
			_foot_collision(parent, foot, foot_box)
		return Sprite2D.new()
	if shadow_w > 0.0:
		_shadow(parent, foot + Vector2(7, 5), shadow_w, shadow_w * 0.30)
	var s := _sprite(parent, tex,
		foot - Vector2(0, tex.get_height() * scl * 0.5 - 6.0 * scl), scl, flip, tint)
	if foot_box != Vector2.ZERO:
		_foot_collision(parent, foot, foot_box)
	return s

func _foot_collision(parent: Node, foot: Vector2, size: Vector2) -> void:
	var body := StaticBody2D.new()
	body.position = foot
	var shape := CollisionShape2D.new()
	var rect := RectangleShape2D.new()
	rect.size = size
	shape.shape = rect
	shape.position = Vector2(0, -size.y * 0.5 + 4.0)
	body.add_child(shape)
	parent.add_child(body)

func _shadow(parent: Node, pos: Vector2, w: float, h: float, alpha := 0.32) -> void:
	# Layered soft contact shadow (3 nested ellipses, offset SE = light NW).
	for i in 3:
		var f := 1.0 - float(i) * 0.22
		var poly := Polygon2D.new()
		var pts := PackedVector2Array()
		for j in 28:
			var a := TAU * float(j) / 28.0
			pts.append(Vector2(cos(a) * w * 0.5 * f, sin(a) * h * 0.5 * f))
		poly.polygon = pts
		poly.position = pos
		poly.color = Color(0.04, 0.07, 0.04, alpha * 0.55)
		poly.z_index = -1
		parent.add_child(poly)

func _noise(x: float, y: float) -> float:
	return fposmod(sin(x * 127.1 + y * 311.7) * 43758.5453, 1.0)

func _dist_to_path(p: Vector2) -> float:
	var best := 1e9
	for i in path_pts.size() - 1:
		var a := path_pts[i]
		var ab := path_pts[i + 1] - a
		var u := clampf((p - a).dot(ab) / ab.length_squared(), 0.0, 1.0)
		best = minf(best, p.distance_to(a + ab * u))
	return best

func _shader_poly(parent: Node, pts: Array, mode: float, z: int) -> Polygon2D:
	var poly := Polygon2D.new()
	var packed := PackedVector2Array()
	for p in pts:
		packed.append(p)
	poly.polygon = packed
	var mat := ShaderMaterial.new()
	mat.shader = GROUND_SHADER
	mat.set_shader_parameter("mode", mode)
	poly.material = mat
	poly.z_index = z
	parent.add_child(poly)
	return poly

# ---------- ground / elevation ----------
func _build_backdrop() -> void:
	var bg := Node2D.new()
	bg.z_index = -30
	add_child(bg)
	# Dusk sky band + distant ruins + far treeline silhouettes.
	var sky := Polygon2D.new()
	sky.polygon = PackedVector2Array([Vector2(-100, -90), Vector2(1400, -90),
		Vector2(1400, 150), Vector2(-100, 190)])
	sky.vertex_colors = PackedColorArray([Color(0.13, 0.17, 0.24),
		Color(0.13, 0.17, 0.24), Color(0.42, 0.44, 0.40), Color(0.38, 0.42, 0.38)])
	bg.add_child(sky)
	_sprite(bg, P["backdrop"], Vector2(290, 92), 1.8, false, Color(0.52, 0.60, 0.70, 0.9))
	_sprite(bg, P["backdrop"], Vector2(990, 76), 2.2, true, Color(0.46, 0.54, 0.66, 0.85))
	var line := PixelArt.new()
	for i in 46:
		var x := -40.0 + float(i) * 30.0 + _noise(i, 3.0) * 16.0
		var h := 34.0 + _noise(i, 5.0) * 42.0
		var c := Color(0.14, 0.26, 0.20, 0.92)
		_blob(line, Vector2(x, 168.0 - h * 0.4), Vector2(30, h * 0.55), 6.0,
			c.darkened(0.25), c, c.lightened(0.12), float(i))
	bg.add_child(line)

func _build_ground() -> void:
	var g := Node2D.new()
	g.name = "Ground"
	g.z_index = -20
	add_child(g)
	_shader_poly(g, [Vector2(-120, -40), Vector2(1420, -40),
		Vector2(1420, 820), Vector2(-120, 820)], 0.0, 0)

func _build_terrace() -> void:
	var tr := Node2D.new()
	tr.name = "Terrace"
	tr.z_index = -12
	add_child(tr)
	# Cast shadow of the plateau on the apron, then front face, then top.
	var shadow_pts: Array = []
	for p in terrace_top:
		shadow_pts.append(p + Vector2(26, 44))
	var sh := Polygon2D.new()
	var sp := PackedVector2Array()
	for p in shadow_pts:
		sp.append(p)
	sh.polygon = sp
	sh.color = Color(0.05, 0.08, 0.05, 0.30)
	tr.add_child(sh)
	# Front (south) face: strip between south outline and its drop.
	var south: Array[Vector2] = [Vector2(478, 318), Vector2(540, 378),
		Vector2(668, 402), Vector2(812, 408), Vector2(948, 388), Vector2(1018, 330)]
	var face: Array = []
	for p in south:
		face.append(p)
	for i in range(south.size() - 1, -1, -1):
		face.append(south[i] + Vector2(0, 34))
	_shader_poly(tr, face, 2.0, 1)
	# West/east cheek faces (shorter drop, darker via overlay after).
	_shader_poly(tr, terrace_top, 1.0, 2)
	# Rim light along the south top edge + mossy lip clusters.
	var art := PixelArt.new()
	art.z_index = 3
	var rim := PackedVector2Array()
	for p in south:
		rim.append(p + Vector2(0, -2))
	art.lines.append([rim, Color(0.92, 0.84, 0.64), 4.0])
	for i in 60:
		var u := _noise(i, 21.0)
		var seg := mini(int(u * float(south.size() - 1)), south.size() - 2)
		var p: Vector2 = south[seg].lerp(south[seg + 1], _noise(i, 22.0))
		art.rects.append([Rect2(p + Vector2(-3, _noise(i, 23.0) * 26.0), Vector2(6, 5)),
			Color(0.26, 0.42, 0.20) if i % 3 else Color(0.38, 0.52, 0.24)])
	tr.add_child(art)
	# Worn stone steps down to the path (SW of shrine, facing Elyra).
	var steps := PixelArt.new()
	steps.z_index = 4
	for i in 4:
		var w := 118.0 - float(i) * 10.0
		var top_y := 404.0 + float(i) * 13.0
		var cx := 702.0 - float(i) * 7.0
		steps.polys.append([PackedVector2Array([
			Vector2(cx - w * 0.5, top_y), Vector2(cx + w * 0.5, top_y),
			Vector2(cx + w * 0.44, top_y + 13), Vector2(cx - w * 0.44, top_y + 13)]),
			Color(0.78, 0.69, 0.52).darkened(float(i) * 0.07)])
		steps.lines.append([PackedVector2Array([
			Vector2(cx - w * 0.5, top_y), Vector2(cx + w * 0.5, top_y)]),
			Color(0.94, 0.87, 0.68), 3.0])
		for j in 7:
			steps.rects.append([Rect2(Vector2(cx - w * 0.42 + _noise(i * 9 + j, 4.0) * w * 0.84,
				top_y + 3.0 + _noise(j, i + 2.0) * 7.0), Vector2(6, 4)),
				Color(0.58, 0.50, 0.38)])
	tr.add_child(steps)

# ---------- authored pixel vegetation / corruption ----------
## Jagged canopy blob: dark outline mass, mid body, NW light, speckle.
func _blob(art: PixelArt, c: Vector2, r: Vector2, px: float,
		dark: Color, mid: Color, light: Color, seed: float) -> void:
	var gx := int(r.x * 2.0 / px) + 2
	var gy := int(r.y * 2.0 / px) + 2
	for j in gy:
		for i in gx:
			var p := c + Vector2((float(i) - gx * 0.5) * px, (float(j) - gy * 0.5) * px)
			var d := Vector2((p.x - c.x) / r.x, (p.y - c.y) / r.y).length()
			d += (_noise(i * 1.7 + seed, j * 2.3) - 0.5) * 0.34
			if d > 1.0:
				continue
			var lit := clampf(0.5 - (p.x - c.x) / (r.x * 2.4)
				- (p.y - c.y) / (r.y * 2.0), 0.0, 1.0)
			var col := dark.lerp(mid, clampf(lit * 1.5, 0.0, 1.0))
			if lit > 0.62:
				col = mid.lerp(light, (lit - 0.62) * 2.2)
			var n := _noise(i * 3.1 + seed * 2.0, j * 2.7)
			if n > 0.90:
				col = light.lightened(0.15)
			elif n < 0.10:
				col = dark.darkened(0.18)
			if d > 0.90:
				col = dark.darkened(0.22)
			art.rects.append([Rect2(p - Vector2(px, px) * 0.5, Vector2(px + 0.6, px + 0.6)), col])

func _trunk(art: PixelArt, foot: Vector2, h: float, w: float,
		lean: float, bark := Color(0.32, 0.21, 0.13)) -> Vector2:
	var top := foot + Vector2(lean, -h)
	art.polys.append([PackedVector2Array([
		foot + Vector2(-w, 0), foot + Vector2(w, 0),
		top + Vector2(w * 0.38, 0), top + Vector2(-w * 0.38, 0)]), bark])
	art.polys.append([PackedVector2Array([
		foot + Vector2(-w, 0), foot + Vector2(-w * 0.2, 0),
		top + Vector2(-w * 0.1, 0), top + Vector2(-w * 0.38, 0)]),
		bark.lightened(0.28)])
	for i in 9: # bark streaks + roots + moss at base
		var u := float(i) / 9.0
		var p: Vector2 = foot.lerp(top, u)
		art.rects.append([Rect2(p + Vector2((_noise(i, 8.0) - 0.5) * w, 0),
			Vector2(4, h * 0.09)), bark.darkened(0.3)])
	art.polys.append([PackedVector2Array([foot + Vector2(-w * 2.1, 2),
		foot + Vector2(-w * 0.4, -6), foot + Vector2(-w * 0.2, 2)]), bark.darkened(0.15)])
	art.polys.append([PackedVector2Array([foot + Vector2(w * 2.0, 2),
		foot + Vector2(w * 0.4, -6), foot + Vector2(w * 0.2, 2)]), bark.darkened(0.15)])
	for i in 6:
		art.rects.append([Rect2(foot + Vector2((_noise(i, 9.0) - 0.5) * w * 3.0,
			-4.0 - _noise(i, 10.0) * 8.0), Vector2(6, 5)), Color(0.30, 0.46, 0.22)])
	return top

func _pine(parent: Node, foot: Vector2, s: float, tint: Color) -> void:
	_shadow(parent, foot + Vector2(16, 6), 150 * s, 44 * s)
	var art := PixelArt.new()
	art.position = foot
	var top := _trunk(art, Vector2.ZERO, 92 * s, 11 * s, 4 * s)
	for tier in 5:
		var u := float(tier) / 4.0
		var cy := -78 * s - u * 118 * s
		var rx := lerpf(86.0, 26.0, u) * s
		_blob(art, Vector2(4 * s, cy), Vector2(rx, 30 * s), 6.0,
			Color(0.08, 0.22, 0.16) * tint, Color(0.14, 0.36, 0.24) * tint,
			Color(0.30, 0.52, 0.34) * tint, 40.0 + tier * 3.0)
	_blob(art, top + Vector2(0, -122 * s), Vector2(20 * s, 26 * s), 6.0,
		Color(0.08, 0.22, 0.16) * tint, Color(0.16, 0.40, 0.26) * tint,
		Color(0.34, 0.56, 0.36) * tint, 61.0)
	parent.add_child(art)
	_foot_collision(parent, foot, Vector2(34, 18))

func _willow(parent: Node, foot: Vector2, s: float) -> void:
	_shadow(parent, foot + Vector2(18, 6), 190 * s, 52 * s)
	var art := PixelArt.new()
	art.position = foot
	var top := _trunk(art, Vector2.ZERO, 96 * s, 15 * s, -10 * s,
		Color(0.36, 0.27, 0.18))
	_blob(art, top + Vector2(-6 * s, -52 * s), Vector2(92 * s, 52 * s), 6.0,
		Color(0.16, 0.34, 0.18), Color(0.30, 0.52, 0.26), Color(0.52, 0.68, 0.34), 77.0)
	# Drooping fronds: long pixel strands with light tips.
	for i in 42:
		var x := (_noise(i, 31.0) - 0.5) * 176.0 * s
		var len := (58.0 + _noise(i, 32.0) * 78.0) * s
		var y0 := top.y - (18.0 + _noise(i, 33.0) * 52.0) * s
		var sway := (_noise(i, 34.0) - 0.5) * 22.0 * s
		var col := Color(0.24, 0.46, 0.22).lerp(Color(0.48, 0.64, 0.30), _noise(i, 35.0))
		art.lines.append([PackedVector2Array([
			Vector2(x, y0), Vector2(x + sway * 0.5, y0 + len * 0.55),
			Vector2(x + sway, y0 + len)]), col, 4.0])
		art.rects.append([Rect2(Vector2(x + sway - 3, y0 + len), Vector2(6, 6)),
			Color(0.58, 0.72, 0.36)])
	parent.add_child(art)
	_foot_collision(parent, foot, Vector2(40, 20))

func _bush(parent: Node, foot: Vector2, s: float, palette: Array, seed: float) -> void:
	_shadow(parent, foot + Vector2(8, 4), 96 * s, 30 * s, 0.26)
	var art := PixelArt.new()
	art.position = foot
	_blob(art, Vector2(-26 * s, -22 * s), Vector2(38 * s, 26 * s), 5.0,
		palette[0], palette[1], palette[2], seed)
	_blob(art, Vector2(24 * s, -18 * s), Vector2(34 * s, 22 * s), 5.0,
		palette[0], palette[1], palette[2], seed + 5.0)
	_blob(art, Vector2(0, -38 * s), Vector2(36 * s, 26 * s), 5.0,
		palette[0], palette[1], palette[2], seed + 9.0)
	for i in 8: # berries / blossom flecks
		art.rects.append([Rect2(Vector2((_noise(i, seed) - 0.5) * 84 * s,
			-14 - _noise(i, seed + 1.0) * 42 * s), Vector2(5, 5)),
			Color(0.85, 0.72, 0.40) if i % 2 else Color(0.90, 0.86, 0.74)])
	parent.add_child(art)

## Corruption basin: raised cracked rim, layered pool surface with
## specular streaks and bubbles, tendril cracks, faceted spikes.
func _corruption_basin(parent: Node, c: Vector2, r: Vector2, seed: float) -> void:
	var art := PixelArt.new()
	art.position = c
	art.z_index = -6
	# Rim mound: dark cracked earth ring, lit on NW lip.
	_blob(art, Vector2(0, 6), r * 1.22, 6.0, Color(0.16, 0.11, 0.14),
		Color(0.28, 0.20, 0.22), Color(0.42, 0.32, 0.30), seed)
	_blob(art, Vector2(0, 2), r * 1.08, 6.0, Color(0.20, 0.10, 0.26),
		Color(0.32, 0.16, 0.40), Color(0.48, 0.26, 0.62), seed + 3.0)
	parent.add_child(art)
	# Pool surface: existing authored corruption shader, irregular disc.
	var disc := Polygon2D.new()
	var pts := PackedVector2Array()
	for i in 40:
		var a := TAU * float(i) / 40.0
		var wob := 1.0 + (_noise(i * 1.3, seed) - 0.5) * 0.30
		pts.append(Vector2(cos(a) * r.x * wob, sin(a) * r.y * wob))
	disc.polygon = pts
	disc.position = c + Vector2(0, -3)
	disc.z_index = -5
	var mat := ShaderMaterial.new()
	mat.shader = CORRUPTION_SHADER
	mat.set_shader_parameter("seed", seed)
	disc.material = mat
	parent.add_child(disc)
	# Surface depth: offset bright core, specular streaks, bubbles.
	var surf := PixelArt.new()
	surf.position = c
	surf.z_index = -4
	_blob(surf, Vector2(-r.x * 0.18, -r.y * 0.22), r * 0.52, 6.0,
		Color(0.30, 0.10, 0.52, 0.85), Color(0.46, 0.18, 0.78, 0.85),
		Color(0.66, 0.38, 0.98, 0.9), seed + 7.0)
	for i in 16:
		var p := Vector2((_noise(i, seed + 11.0) - 0.5) * r.x * 1.5,
			(_noise(i, seed + 12.0) - 0.5) * r.y * 1.3)
		surf.rects.append([Rect2(p, Vector2(10.0 + _noise(i, seed) * 22.0, 4.0)),
			Color(0.86, 0.72, 1.0, 0.75)])
	for i in 12:
		var p := Vector2((_noise(i, seed + 13.0) - 0.5) * r.x * 1.45,
			(_noise(i, seed + 14.0) - 0.5) * r.y * 1.25)
		var br := 4.0 + _noise(i, seed + 15.0) * 7.0
		surf.circles.append([p, br, Color(0.52, 0.24, 0.86, 0.9)])
		surf.rects.append([Rect2(p + Vector2(-br * 0.5, -br * 0.6), Vector2(4, 4)),
			Color(0.92, 0.84, 1.0, 0.95)])
	parent.add_child(surf)
	# Tendril cracks crawling out of the rim toward the path/grass.
	var tend := PixelArt.new()
	tend.position = c
	tend.z_index = -4
	for k in 7:
		var a := deg_to_rad(150.0 + float(k) * 26.0 + _noise(k, seed) * 14.0)
		var dir := Vector2(cos(a), sin(a) * 0.55)
		var p := dir * r.x * 0.95
		var pts2 := PackedVector2Array([p])
		for s in 5:
			p += dir * (26.0 + _noise(k * 7 + s, seed) * 22.0) \
				+ Vector2(0, (_noise(s, k + seed) - 0.5) * 20.0)
			pts2.append(p)
		tend.lines.append([pts2, Color(0.14, 0.07, 0.18), 7.0])
		tend.lines.append([pts2, Color(0.48, 0.18, 0.78), 3.0])
	parent.add_child(tend)

# ---------- dressing ----------
func _dress(w: Node2D) -> void:
	# --- corruption basin first (ground-hugging, Y-sort by centre) ---
	_corruption_basin(w, Vector2(1152, 606), Vector2(148, 66), 5.0)
	_corruption_basin(w, Vector2(972, 682), Vector2(78, 36), 17.0)
	_prop(w, "spike", Vector2(1246, 528), 1.25, false, Color.WHITE, 70, Vector2(44, 20))
	_prop(w, "spike", Vector2(1046, 586), 0.85, true, Color.WHITE, 52, Vector2(36, 16))
	_prop(w, "spike", Vector2(1188, 700), 0.7, false, Color.WHITE, 44, Vector2(32, 14))
	# --- focal landmark: shrine + columns on the terrace ---
	_prop(w, "col_tall", Vector2(596, 330), 1.3, false, Color(0.97, 0.95, 0.90), 76, Vector2(40, 20))
	_prop(w, "col_ruin", Vector2(934, 342), 1.4, true, Color(0.93, 0.91, 0.86), 70, Vector2(42, 20))
	_prop(w, "shrine", Vector2(764, 352), 1.62, false, Color.WHITE, 230, Vector2(150, 30))
	_build_relic_crystal(w, Vector2(764, 150))
	_prop(w, "banner", Vector2(650, 398), 1.05, false, Color(0.96, 0.91, 0.86), 46, Vector2(26, 16))
	_prop(w, "col_fall", Vector2(912, 452), 1.2, false, Color(0.91, 0.89, 0.84), 140, Vector2(110, 24))
	_prop(w, "marker", Vector2(512, 556), 0.95, false, Color.WHITE, 48, Vector2(34, 18))
	# --- ruined walls (secondary silhouettes) ---
	_prop(w, "wall", Vector2(218, 322), 1.55, false, Color(0.89, 0.89, 0.86), 180, Vector2(120, 26))
	_prop(w, "wall", Vector2(1086, 262), 1.3, true, Color(0.83, 0.85, 0.87), 156, Vector2(110, 24))
	# --- varied trees: sage variants + pine + willow + dead + sapling ---
	_prop(w, "tree", Vector2(112, 448), 1.72, false, Color(0.60, 0.84, 0.58), 150, Vector2(40, 20))
	_prop(w, "tree", Vector2(452, 262), 1.28, true, Color(0.86, 0.88, 0.55), 116, Vector2(38, 18))
	_prop(w, "tree", Vector2(330, 668), 0.62, false, Color(0.70, 0.95, 0.62), 64, Vector2(26, 14))
	_pine(w, Vector2(258, 218), 1.05, Color(1, 1, 1))
	_pine(w, Vector2(1186, 330), 0.82, Color(0.9, 0.95, 1.05))
	_willow(w, Vector2(1048, 452), 1.0)
	_prop(w, "dead", Vector2(1128, 508), 1.22, true, Color(0.92, 0.90, 0.92), 96, Vector2(36, 18))
	_prop(w, "dead", Vector2(66, 252), 0.9, false, Color(0.84, 0.84, 0.88), 72, Vector2(32, 16))
	var greens := [Color(0.14, 0.32, 0.16), Color(0.26, 0.48, 0.22), Color(0.46, 0.64, 0.30)]
	var olives := [Color(0.24, 0.34, 0.14), Color(0.40, 0.50, 0.20), Color(0.60, 0.66, 0.30)]
	_bush(w, Vector2(356, 392), 1.0, greens, 101.0)
	_bush(w, Vector2(972, 500), 0.9, olives, 113.0)
	_bush(w, Vector2(168, 586), 1.1, greens, 127.0)
	_bush(w, Vector2(646, 650), 0.85, olives, 139.0)
	_bush(w, Vector2(862, 612), 0.8, greens, 151.0)
	# --- war-remains storytelling cluster (west of path, one pocket) ---
	_prop(w, "war", Vector2(296, 536), 1.3, false, Color.WHITE, 116, Vector2(70, 20))
	_prop(w, "shield", Vector2(398, 582), 1.12, true, Color.WHITE, 50, Vector2(36, 16))
	_prop(w, "sword", Vector2(238, 604), 1.12, false, Color.WHITE, 46)
	_prop(w, "helmet", Vector2(348, 638), 1.08, false, Color.WHITE, 46)
	_prop(w, "spear", Vector2(182, 556), 1.12, false, Color.WHITE, 58, Vector2(36, 18))
	# --- habitat ground cover: clusters, never uniform scatter ---
	# Path-edge stones/tufts (route grammar), terrace-crack tufts,
	# tree-base ferns, corruption-edge dead grass, flower flecks.
	for i in 40:
		var u := float(i) / 39.0
		var seg := mini(int(u * float(path_pts.size() - 1)), path_pts.size() - 2)
		var fu := u * float(path_pts.size() - 1) - float(seg)
		var base: Vector2 = path_pts[seg].lerp(path_pts[seg + 1], fu)
		var dir: Vector2 = (path_pts[seg + 1] - path_pts[seg]).normalized()
		var side := Vector2(-dir.y, dir.x) * (72.0 + _noise(i, 9.0) * 30.0) \
			* (1.0 if i % 2 == 0 else -1.0)
		if i % 3 == 0:
			_prop(w, "rock", base + side, 0.8, i % 4 == 0, Color(0.90, 0.90, 0.87), 42)
		else:
			_prop(w, "tuft", base + side, 1.3, i % 4 == 0, Color(0.72, 0.96, 0.64))
	var habitats: Array = [
		[Vector2(150, 470), 130.0], [Vector2(430, 300), 110.0],
		[Vector2(1050, 480), 120.0], [Vector2(760, 430), 200.0],
		[Vector2(240, 640), 150.0], [Vector2(900, 660), 130.0],
		[Vector2(560, 640), 140.0], [Vector2(120, 300), 120.0]]
	for h in habitats:
		for i in 16:
			var p: Vector2 = h[0] + Vector2((rng.randf() - 0.5) * 2.0 * h[1],
				(rng.randf() - 0.5) * h[1] * 0.9)
			if _dist_to_path(p) < 64.0 or p.y < 150.0 or p.y > 716.0:
				continue
			var dead_zone := p.distance_to(Vector2(1152, 606)) < 240.0
			var tint := Color(0.78, 0.72, 0.55) if dead_zone else \
				Color(0.80 + rng.randf() * 0.35, 0.95 + rng.randf() * 0.2, 0.80)
			_prop(w, "tuft" if rng.randf() < 0.55 else "tuft_s", p,
				rng.randf_range(0.85, 1.55), rng.randf() < 0.5, tint)
	# Flower flecks in the reclaiming grass (finished detail, clustered).
	var flowers := PixelArt.new()
	flowers.z_index = 1
	for i in 70:
		var c: Vector2 = habitats[i % habitats.size()][0]
		var p := c + Vector2((rng.randf() - 0.5) * 260.0, (rng.randf() - 0.5) * 110.0)
		if _dist_to_path(p) < 70.0 or p.y > 714.0:
			continue
		var col: Color = [Color(0.95, 0.85, 0.45), Color(0.94, 0.90, 0.82),
			Color(0.88, 0.62, 0.55)][i % 3]
		flowers.rects.append([Rect2(p, Vector2(5, 5)), col])
		flowers.rects.append([Rect2(p + Vector2(1, 5), Vector2(3, 6)),
			Color(0.30, 0.50, 0.24)])
	w.add_child(flowers)
	# Rubble only where story says: wall foot + fallen column + terrace lip.
	_prop(w, "rubble", Vector2(300, 352), 1.15, false, Color.WHITE, 66)
	_prop(w, "rubble_s", Vector2(150, 356), 1.1, true, Color.WHITE, 52)
	_prop(w, "rubble", Vector2(852, 486), 1.0, true, Color.WHITE, 60)
	_prop(w, "rock", Vector2(1018, 316), 1.0, false, Color(0.86, 0.86, 0.84), 52)
	# --- Elyra on the path below the steps; white shards (canon §32) ---
	var foot := Vector2(578, 518)
	_shadow(w, foot + Vector2(9, 6), 92, 28, 0.44)
	var elyra := _sprite(w, P["elyra"], foot - Vector2(0, 128 * 1.62 * 0.5 - 8), 1.62)
	elyra.z_index = 2
	_foot_collision(w, foot, Vector2(28, 14))
	var shard_offsets := [Vector2(-78, -128), Vector2(-96, -76), Vector2(80, -136),
		Vector2(98, -84), Vector2(-6, -182)]
	var shard_rots := [-20.0, -38.0, 18.0, 36.0, 5.0]
	for i in shard_offsets.size():
		var holder := Node2D.new()
		holder.position = foot + shard_offsets[i]
		holder.rotation = deg_to_rad(shard_rots[i])
		holder.z_index = 3
		var art := PixelArt.new()
		var sz := 19.0 - float(i % 2) * 4.0
		# Faceted white crystal: bright left facet, shaded right, core line.
		art.polys.append([PackedVector2Array([Vector2(0, -sz * 1.8),
			Vector2(0, sz * 1.8), Vector2(-sz * 0.58, 0)]), Color(0.99, 1.0, 1.0)])
		art.polys.append([PackedVector2Array([Vector2(0, -sz * 1.8),
			Vector2(sz * 0.58, 0), Vector2(0, sz * 1.8)]), Color(0.78, 0.86, 0.96)])
		art.lines.append([PackedVector2Array([Vector2(0, -sz * 1.8),
			Vector2(0, sz * 1.8)]), Color(1, 1, 1), 2.5])
		holder.add_child(art)
		w.add_child(holder)
		shards.append(holder)
		shard_base.append(holder.position)

## Floating white-gold relic crystal over the shrine (landmark accent;
## white crystal, never corruption purple).
func _build_relic_crystal(w: Node2D, pos: Vector2) -> void:
	crystal_node = Node2D.new()
	crystal_node.position = pos
	crystal_node.z_index = 6
	crystal_base = pos
	var art := PixelArt.new()
	art.polys.append([PackedVector2Array([Vector2(0, -52), Vector2(0, 40),
		Vector2(-24, -6)]), Color(1.0, 0.98, 0.92)])
	art.polys.append([PackedVector2Array([Vector2(0, -52), Vector2(24, -6),
		Vector2(0, 40)]), Color(0.92, 0.80, 0.55)])
	art.polys.append([PackedVector2Array([Vector2(0, -52), Vector2(10, -8),
		Vector2(0, 26), Vector2(-10, -8)]), Color(1.0, 0.90, 0.62)])
	art.lines.append([PackedVector2Array([Vector2(0, -52), Vector2(0, 40)]),
		Color(1, 1, 1), 3.0])
	for i in 4: # gold sparkles
		var p := Vector2([-44, 42, -36, 38][i], [-30, -22, 18, 26][i])
		art.polys.append([PackedVector2Array([p + Vector2(0, -9), p + Vector2(4, 0),
			p + Vector2(0, 9), p + Vector2(-4, 0)]), Color(1.0, 0.84, 0.42)])
	# Halo ring behind crystal.
	var ring := PackedVector2Array()
	for i in 33:
		var a := TAU * float(i) / 32.0
		ring.append(Vector2(cos(a) * 46.0, sin(a) * 46.0 - 6.0))
	art.lines.append([ring, Color(1.0, 0.86, 0.50, 0.85), 4.0])
	crystal_node.add_child(art)
	w.add_child(crystal_node)

# ---------- light / atmosphere / foreground ----------
func _radial_tex(size: int) -> GradientTexture2D:
	var grad := Gradient.new()
	grad.set_color(0, Color(1, 1, 1, 1))
	grad.set_color(1, Color(1, 1, 1, 0))
	var tex := GradientTexture2D.new()
	tex.gradient = grad
	tex.width = size
	tex.height = size
	tex.fill = GradientTexture2D.FILL_RADIAL
	tex.fill_from = Vector2(0.5, 0.5)
	tex.fill_to = Vector2(1.0, 0.5)
	return tex

func _build_lighting() -> void:
	var cm := CanvasModulate.new()
	cm.color = Color(0.96, 0.93, 0.89) # warm dusk grade
	add_child(cm)
	glow = PointLight2D.new()
	glow.texture = _radial_tex(512)
	glow.position = Vector2(764, 240)
	glow.color = Color(1.0, 0.80, 0.52)
	glow.energy = 0.66
	glow.texture_scale = 1.7
	add_child(glow)
	var corrupt := PointLight2D.new()
	corrupt.texture = _radial_tex(384)
	corrupt.position = Vector2(1150, 590)
	corrupt.color = Color(0.62, 0.30, 0.95)
	corrupt.energy = 0.8
	corrupt.texture_scale = 1.35
	add_child(corrupt)
	var elyra_rim := PointLight2D.new()
	elyra_rim.texture = _radial_tex(256)
	elyra_rim.position = Vector2(578, 446)
	elyra_rim.color = Color(1.0, 0.91, 0.76)
	elyra_rim.energy = 0.55
	add_child(elyra_rim)

func _build_motes() -> void:
	var p := GPUParticles2D.new()
	p.name = "Motes"
	p.amount = 64
	p.lifetime = 6.0
	p.preprocess = 6.0
	p.position = Vector2(640, 360)
	p.z_index = 40
	var mat := ParticleProcessMaterial.new()
	mat.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_BOX
	mat.emission_box_extents = Vector3(620, 330, 1)
	mat.direction = Vector3(0.25, -1, 0)
	mat.spread = 28.0
	mat.initial_velocity_min = 7.0
	mat.initial_velocity_max = 20.0
	mat.gravity = Vector3.ZERO
	mat.scale_min = 0.25
	mat.scale_max = 0.7
	var grad := Gradient.new()
	grad.set_color(0, Color(1.0, 0.88, 0.62, 0.0))
	grad.add_point(0.35, Color(1.0, 0.88, 0.62, 0.5))
	grad.set_color(1, Color(1.0, 0.88, 0.62, 0.0))
	var ramp := GradientTexture1D.new()
	ramp.gradient = grad
	mat.color_ramp = ramp
	p.process_material = mat
	p.texture = _radial_tex(24)
	add_child(p)

func _build_foreground() -> void:
	# Sparse dark foreground framing (finished tufts/bush, never hiding
	# path or shrine) + gentle vignette value at frame edges.
	var f := Node2D.new()
	f.z_index = 60
	add_child(f)
	_prop(f, "tuft", Vector2(36, 738), 2.7, false, Color(0.38, 0.50, 0.40))
	_prop(f, "tuft", Vector2(148, 748), 2.2, true, Color(0.42, 0.54, 0.44))
	_bush(f, Vector2(1262, 756), 1.5,
		[Color(0.10, 0.22, 0.14), Color(0.18, 0.36, 0.20), Color(0.32, 0.50, 0.26)], 167.0)
	_prop(f, "rock", Vector2(1150, 746), 2.0, false, Color(0.52, 0.54, 0.57))
	for spec in [[Vector2(640, 792), 1600.0, 240.0, 0.16],
			[Vector2(640, -64), 1600.0, 200.0, 0.14]]:
		for i in 3:
			var ff := 1.0 - float(i) * 0.26
			var poly := Polygon2D.new()
			var pts := PackedVector2Array()
			for j in 28:
				var a := TAU * float(j) / 28.0
				pts.append(Vector2(cos(a) * spec[1] * 0.5 * ff, sin(a) * spec[2] * 0.5 * ff))
			poly.polygon = pts
			poly.position = spec[0]
			poly.color = Color(0.04, 0.07, 0.06, spec[3] * 0.5)
			f.add_child(poly)
