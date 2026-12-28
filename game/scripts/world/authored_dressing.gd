class_name AuthoredDressing
extends Node3D
## Cycle8 authored visual polish: purposeful dressing clusters for
## Briarford (Ch1) and the Ch2 Millow->Aldenmere route, reusing
## EXISTING catalogued prop/veg GLBs only (no new art, candidate
## status unchanged). Placement is authored data (street-edge lamp/
## banner pairs, market crates, ford reeds, Millow farm dressing,
## Aldenmere route markers) + seeded grass/flower scatter confined
## to authored edge bands, never on walk lines, NPC staging points
## or enemy pockets. Every model id folds into MultiMesh groups via
## RegionModels.merge_visuals (one draw per mesh node per id), and
## ground-variation discs fold per tint, so the whole layer costs
## ~a dozen culled draws. Solid ids (SOLID_IDS) carry shrunk-box
## collision per placement (cycle2 G3: lamps/banners/crates were
## walk-through); vegetation/scatter stays walk-through by design.

# Camera-distance cull (30 m offset, SysPerfBudget truth).
const VIS_END := SysPerfBudget.PROP_END
const MODELS := {
	"lamp": "res://assets/models/props/west_prop_lamp_post.glb",
	"banner": "res://assets/models/props/west_prop_banner.glb",
	"crates": "res://assets/models/props/west_prop_crates_barrels.glb",
	"marker": "res://assets/models/props/west_prop_route_marker.glb",
	"signpost": "res://assets/models/registry/briar_signpost_p19.glb",
	"haystack": "res://assets/models/registry/west_prop_haystack.glb",
	"grass": "res://assets/models/registry/west_veg_grass_tuft.glb",
	"flowers": "res://assets/models/registry/west_veg_flower_patch.glb",
	"bush": "res://assets/models/registry/west_veg_bush_flowers.glb",
	"reeds": "res://assets/models/registry/west_veg_reeds.glb",
	"wheat": "res://assets/models/registry/west_veg_wheat.glb",
	"herb_markers":
			"res://assets/models/registry/ch2_millow_herb_run_markers.glb",
}
## Authored placements: id -> [[pos, yaw_deg, scale], ...].
## Briarford: spawn street (4,22)->plaza(0,0)->Alba door(1.8,-6.8),
## market/well plaza, ford trader (20.5,2.2). Ch2: Millow hearth
## (152,12), route x 150..226 (RegionAuthoring zones/enemies kept
## clear by >=4 m). Corruption colour stays off the plaza (canon):
## no battle/corruption props in Briarford dressing.
const PLACEMENTS := {
	"lamp": [
		[Vector3(-2.5, 0, 19), 20.0, 1.0], [Vector3(8.5, 0, 15), -15.0, 1.0],
		[Vector3(-4.5, 0, 9), 10.0, 1.0], [Vector3(6.5, 0, 5), -20.0, 1.0],
		[Vector3(-7.5, 0, -3), 30.0, 1.0], [Vector3(7.5, 0, -6), -30.0, 1.0],
		[Vector3(17.5, 0, -1.5), 0.0, 1.0],
		[Vector3(148, 0, 6), 15.0, 1.0], [Vector3(156, 0, 16), -15.0, 1.0],
		[Vector3(164, 0, -4), 0.0, 1.0], [Vector3(188, 0, 6), 20.0, 1.0],
		[Vector3(198, 0, -8), -20.0, 1.0], [Vector3(212, 0, 8), 10.0, 1.0],
	],
	"banner": [
		[Vector3(-3.5, 0, 13), 25.0, 1.0], [Vector3(7.5, 0, 11), -25.0, 1.0],
		[Vector3(-6.5, 0, 1), 40.0, 1.0], [Vector3(8.5, 0, -1), -40.0, 1.0],
		[Vector3(150, 0, 16), 20.0, 1.0], [Vector3(160, 0, 6), -20.0, 1.0],
		[Vector3(192, 0, 8), 30.0, 1.0], [Vector3(208, 0, -9), -30.0, 1.0],
		[Vector3(222, 0, 7), 15.0, 1.0],
	],
	"crates": [
		[Vector3(6.2, 0, -3.2), 15.0, 1.0], [Vector3(-5.2, 0, -7.5), -30.0, 0.9],
		[Vector3(-8.5, 0, 6.5), 45.0, 1.0], [Vector3(19.2, 0, 4.6), 70.0, 1.0],
		[Vector3(149, 0, 9), 10.0, 1.0], [Vector3(157.5, 0, 15), -40.0, 0.9],
		[Vector3(195, 0, 7), 25.0, 1.0], [Vector3(210, 0, -8), -15.0, 1.0],
	],
	"marker": [
		[Vector3(12, 0, 3.5), -80.0, 1.0], [Vector3(24, 0, -2), -80.0, 1.0],
		[Vector3(168, 0, 4), -80.0, 1.0], [Vector3(180, 0, -4), -80.0, 1.0],
		[Vector3(200, 0, 5), -80.0, 1.0], [Vector3(216, 0, -6), -80.0, 1.0],
	],
	"signpost": [
		[Vector3(9.5, 0, 8), -35.0, 0.8], [Vector3(145, 0, 3), -60.0, 0.8],
		[Vector3(186, 0, -5), -60.0, 0.8],
	],
	"haystack": [
		[Vector3(-16, 0, 13), 20.0, 1.0], [Vector3(146, 0, 15), -15.0, 1.0],
		[Vector3(162, 0, 14), 40.0, 0.9],
	],
	"bush": [
		[Vector3(-9, 0, -6), 0.0, 1.1], [Vector3(10, 0, 3), 70.0, 1.0],
		[Vector3(-4, 0, 16), 140.0, 1.0], [Vector3(9, 0, 18), 200.0, 0.9],
		[Vector3(147, 0, -3), 30.0, 1.0], [Vector3(191, 0, -7), 90.0, 0.9],
	],
	"reeds": [
		[Vector3(22.5, 0, -3.5), 0.0, 1.3], [Vector3(25.5, 0, 8.5), 80.0, 1.3],
		[Vector3(18.5, 0, 7.5), 160.0, 1.1],
	],
	"wheat": [
		[Vector3(143, 0, 10), 0.0, 1.4], [Vector3(144.5, 0, 12.5), 60.0, 1.4],
		[Vector3(163, 0, 11), 120.0, 1.4], [Vector3(164.5, 0, 13.5), 20.0, 1.3],
	],
	"herb_markers": [
		[Vector3(154, 0, -3), 90.0, 0.8], [Vector3(172, 0, 6), 90.0, 0.8],
	],
}
## Seeded scatter bands: [id, centre, half_extents, count, seed].
## Street edges + plaza ring (Briarford), Millow field edge, sparse
## Aldenmere verge. Bands avoid walk lines by construction.
const SCATTER := [
	["grass", Vector3(-5.5, 0, 12), Vector2(1.6, 9), 26, 811],
	["grass", Vector3(9.5, 0, 12), Vector2(1.6, 9), 26, 812],
	["grass", Vector3(0, 0, -11), Vector2(9, 1.8), 22, 813],
	["flowers", Vector3(-8, 0, -2), Vector2(2.2, 5), 12, 814],
	["flowers", Vector3(11, 0, 14), Vector2(2.0, 5), 10, 815],
	["grass", Vector3(154, 0, 2), Vector2(10, 2.0), 24, 816],
	["flowers", Vector3(152, 0, 18), Vector2(7, 1.6), 12, 817],
	["grass", Vector3(205, 0, 10), Vector2(16, 1.8), 20, 818],
	["grass", Vector3(205, 0, -11), Vector2(16, 1.8), 20, 819],
]
## Ground-variation discs: [tint, centre, radius_x, radius_z, yaw].
## Muted dirt/worn-grass patches breaking the flat ground read at
## spawn street, plaza edge, ford approach and Ch2 route. y=0.015
## above ground tiles (0.02 plaza tiles stay on top in the plaza).
const PATCHES := [
	[Color(0.36, 0.34, 0.26), Vector3(3, 0.015, 18), 4.5, 3.0, 15.0],
	[Color(0.33, 0.36, 0.24), Vector3(-6, 0.015, 14), 5.0, 3.5, -20.0],
	[Color(0.36, 0.34, 0.26), Vector3(8, 0.015, 7), 4.0, 2.6, 30.0],
	[Color(0.32, 0.37, 0.26), Vector3(-9, 0.015, 2), 4.6, 3.2, 0.0],
	[Color(0.37, 0.35, 0.27), Vector3(14, 0.015, 1), 4.2, 2.4, -10.0],
	[Color(0.35, 0.33, 0.24), Vector3(21, 0.015, 6), 3.6, 2.2, 20.0],
	[Color(0.40, 0.37, 0.29), Vector3(153, 0.015, 8), 6.0, 3.4, 10.0],
	[Color(0.36, 0.37, 0.26), Vector3(166, 0.015, -2), 5.0, 3.0, -15.0],
	[Color(0.42, 0.40, 0.33), Vector3(194, 0.015, 2), 5.4, 3.2, 0.0],
	[Color(0.39, 0.37, 0.32), Vector3(214, 0.015, -3), 5.0, 3.0, 25.0],
]

## Solid dressing: pole ids get a narrow footprint (banner COL
## precedent 0.24 m), bulk ids 0.8x visual AABB. Bush/reeds/grass/
## flowers/wheat/herb markers are soft vegetation: no collision.
const SOLID_IDS := {"lamp": 0.30, "banner": 0.24, "marker": 0.40,
		"signpost": 0.40, "crates": 0.0, "haystack": 0.0}
var placed_instances := 0
var draw_groups := 0
var solid_bodies := 0
var missing: Array[String] = []
var _built := false


func _ready() -> void:
	build()


## Pure plan: id -> Array[Transform3D] (authored + scatter).
static func plan() -> Dictionary:
	var out := {}
	for id: String in PLACEMENTS:
		var list: Array = []
		for spec: Array in PLACEMENTS[id]:
			list.append(_xf(spec[0], float(spec[1]), float(spec[2])))
		out[id] = list
	for band: Array in SCATTER:
		var id := String(band[0])
		var centre: Vector3 = band[1]
		var half: Vector2 = band[2]
		var rng := RandomNumberGenerator.new()
		rng.seed = int(band[4])
		if not out.has(id):
			out[id] = []
		for i in int(band[3]):
			var p := centre + Vector3(
					rng.randf_range(-half.x, half.x), 0,
					rng.randf_range(-half.y, half.y))
			(out[id] as Array).append(_xf(p,
					rng.randf_range(0.0, 360.0),
					rng.randf_range(0.85, 1.35)))
	return out


static func _xf(pos: Vector3, yaw_deg: float, s: float) -> Transform3D:
	return Transform3D(
			Basis(Vector3.UP, deg_to_rad(yaw_deg)).scaled(
					Vector3.ONE * s), pos)


func build() -> void:
	if _built:
		return
	_built = true
	var planned := plan()
	for id: String in planned:
		var path := String(MODELS.get(id, ""))
		var packed := load(path) as PackedScene \
				if ResourceLoader.exists(path) else null
		if packed == null:
			missing.append(id) # reported, never a substitute prop
			continue
		var sample := packed.instantiate() as Node3D
		_unify_veg_palette(sample) # GROUND-01 green family
		var transforms: Array = planned[id]
		# Dressing never casts: small props, contact read comes
		# from ground patches; shadow pass stays for buildings.
		# 40 m cells for dressing: ~7k tris total, so 20 m cells
		# bought culling with draw calls (35 at plaza) for almost
		# no primitive saving. Coarser cell, exact AABB still culls
		# whole off-view clusters (Ch2 route vs Briarford).
		draw_groups += _merge_dressing(id, sample, transforms)
		if SOLID_IDS.has(id):
			solid_bodies += _add_solid_collision(id, sample,
					transforms)
		placed_instances += transforms.size()
		sample.free()
	_build_ground_detail()



## PERF (town lane): 64 m cells offset half a cell so Briarford
## is ONE chunk per id (x/z -32..32) instead of four quadrants
## meeting at the plaza (floor(o/64) split at 0: plaza paid
## banner x3, grass x4, lamp x4 chunks = 28 dressing draws).
## Ch2 route (x 143..222) stays in its own cells. Transforms
## shift for cell assignment, then instance transforms / origins
## / custom_aabb restore EXACTLY (briarford _merge_repeated
## pattern). Dressing has no occlusion identity to preserve.
const DRESSING_CELL := 64.0


func _merge_dressing(id: String, sample: Node3D,
		transforms: Array) -> int:
	var shift := Vector3(DRESSING_CELL * 0.5, 0,
			DRESSING_CELL * 0.5)
	var shifted: Array = []
	for t_v: Variant in transforms:
		var t := t_v as Transform3D
		shifted.append(Transform3D(t.basis, t.origin + shift))
	var before: Array = get_children()
	var made := RegionModels.merge_visuals(self, "Dressing_" + id,
			sample, shifted, VIS_END, 0.0, false, DRESSING_CELL)
	for c in get_children():
		if c is MultiMeshInstance3D and not before.has(c):
			var mmi := c as MultiMeshInstance3D
			var idxs: PackedInt32Array = \
					mmi.get_meta("chunk_indices")
			var origins := PackedVector3Array()
			var aabb := AABB()
			var first := true
			for slot in idxs.size():
				var t: Transform3D = transforms[idxs[slot]]
				mmi.multimesh.set_instance_transform(slot, t)
				origins.append(t.origin)
				var g: AABB = t * mmi.multimesh.mesh.get_aabb()
				aabb = g if first else aabb.merge(g)
				first = false
			mmi.custom_aabb = aabb.grow(0.25)
			mmi.set_meta("chunk_origins", origins)
	return made

## GROUND-01 (Playbook 53 §4 macro/medium/micro, §6 roads, §7
## transitions; 06 §15.1 morphology): authored ground-detail layer
## over the cycle7 vertex-colour ground (briarford_models, not
## touched here). Two draws total: one opaque vertex-colour mesh
## (plaza paving pattern+wear+kerb, street ribbons with dirt
## margins/ruts/irregular grass feather, paved shrine lane
## plaza->ramp foot, S market-row dirt lane) and one alpha disc
## mesh (contact darkening under buildings/props/trees, dirt
## aprons grounding outliers/vista slabs, field mottling, and the
## former PATCHES discs folded in — replaces 4 plaza patch draws,
## so plaza draw count does not rise). Colours authored sRGB at
## the same x1.55 scale as briarford ground_colour so families
## match under the same sun. Visual only, no collision; route
## geometry/collision unchanged.
const _GRASS := Color(0.48, 0.60, 0.36)
const _DIRT := Color(0.58, 0.48, 0.35)
const _DIRT_DARK := Color(0.45, 0.37, 0.27)
const _STONE := Color(0.67, 0.63, 0.57)
const _STONE_DARK := Color(0.53, 0.50, 0.45)
## Building/prop footprints for contact darkening [x, z, rx, rz,
## yaw_deg, alpha]: cottage ring + inn/alba + shrine base, stalls,
## well, crates/table, S market row, outskirt/vista outliers.
const _CONTACT := [
	[0.5, -9.5, 4.4, 3.6, -6, 0.40], [8.0, -7.0, 4.6, 3.8, -22, 0.40],
	[-15.0, -13.0, 7.5, 6.0, 30, 0.34],
	[-6.4, -14.4, 4.0, 3.3, 38, 0.40], [13.8, -1.8, 4.0, 3.3, 70, 0.40],
	[-12.6, 0.6, 4.0, 3.3, -65, 0.40], [-5.6, 10.8, 4.0, 3.3, 35, 0.40],
	[10.2, 9.6, 4.0, 3.3, -38, 0.40], [15.6, 13.2, 4.2, 3.5, 12, 0.40],
	[-3.0, 17.4, 4.0, 3.3, 8, 0.40], [7.8, -16.2, 4.0, 3.3, 4, 0.40],
	[19.8, -7.2, 4.0, 3.3, -14, 0.40], [-20.8, 27.5, 4.0, 3.3, 15, 0.40],
	[0.0, 0.0, 1.9, 1.9, 0, 0.38],
	[7.2, -0.8, 2.4, 1.8, 34, 0.36], [-7.6, 1.2, 2.4, 1.8, -20, 0.36],
	[6.0, 3.8, 2.4, 1.8, 137, 0.36],
	[9.8, 2.2, 1.8, 1.6, 20, 0.34], [1.8, 6.2, 1.8, 1.6, -35, 0.34],
	[-3.2, 7.2, 2.2, 1.6, 15, 0.32],
	[-9.0, 24.0, 2.6, 2.0, 0, 0.38], [-3.0, 24.0, 2.6, 2.0, 0, 0.38],
	[3.0, 24.0, 2.6, 2.0, 0, 0.38], [9.0, 24.0, 2.6, 2.0, 0, 0.38],
	[58.0, -20.0, 8.0, 6.0, -60, 0.36], [64.0, 0.0, 7.0, 5.0, -90, 0.36],
	[42.0, 2.0, 6.0, 5.0, -90, 0.36], [-36.0, -14.0, 5.5, 4.5, 25, 0.36],
	[34.0, -14.0, 4.4, 3.6, -70, 0.38], [-34.0, 6.0, 4.4, 3.6, 80, 0.38],
	[14.0, 40.0, 4.4, 3.6, 175, 0.38], [-16.0, 42.0, 4.4, 3.6, 160, 0.38],
	[46.0, 26.0, 4.4, 3.6, -50, 0.38], [-46.0, -30.0, 4.4, 3.6, 55, 0.38],
	[30.0, -24.0, 6.0, 3.0, 0, 0.34], [-30.0, 28.0, 6.0, 3.0, 180, 0.34],
	[24.0, 18.0, 3.4, 2.6, -30, 0.36], [-6.0, 32.0, 3.2, 2.4, 40, 0.36],
	[18.0, -18.0, 3.0, 2.4, 15, 0.34],
	# Town lane contact: plaza banner bases (r=6.2 diag), main-route
	# lamp bases, shrine ramp foot/landing apron. Same alpha mesh,
	# zero extra draws; grounds props whose shadow cast is off.
	[4.38, 4.38, 1.1, 1.1, 0, 0.36], [-4.38, 4.38, 1.1, 1.1, 0, 0.36],
	[4.38, -4.38, 1.1, 1.1, 0, 0.36], [-4.38, -4.38, 1.1, 1.1, 0, 0.36],
	[3.8, 7.5, 1.0, 1.0, 0, 0.34], [-5.8, -3.2, 1.0, 1.0, 0, 0.34],
	[-8.0, -9.0, 1.0, 1.0, 0, 0.34], [6.0, 14.0, 1.0, 1.0, 0, 0.34],
	[-12.6, -4.4, 1.7, 1.3, 0, 0.38], [-12.6, -9.2, 1.7, 1.4, 0, 0.30],
]
const _TREE_SPOTS := [
	[-23, -4], [18, 14], [1.8, -20.5], [20, -11], [2, 20], [-19, 21],
	[-20, 8], [-16.6, 8], [-13.2, 8], [-9.8, 8], [-19.2, 12.2],
	[-15.8, 12.2], [-12.4, 12.2], [-9, 12.2], [-20, 16.4],
	[-16.6, 16.4], [-13.2, 16.4], [-9.8, 16.4],
]


static func _g_hash(x: float, z: float) -> float:
	var s := sin(x * 127.1 + z * 311.7) * 43758.5453
	return s - floorf(s)


static func _g_noise(x: float, z: float) -> float:
	var xi := floorf(x)
	var zi := floorf(z)
	var xf := x - xi
	var zf := z - zi
	var u := xf * xf * (3.0 - 2.0 * xf)
	var v := zf * zf * (3.0 - 2.0 * zf)
	return lerpf(lerpf(_g_hash(xi, zi), _g_hash(xi + 1, zi), u),
			lerpf(_g_hash(xi, zi + 1), _g_hash(xi + 1, zi + 1), u), v)


func _g_arrays() -> Dictionary:
	return {"v": PackedVector3Array(), "n": PackedVector3Array(),
			"c": PackedColorArray(), "i": PackedInt32Array()}


func _g_quad(g: Dictionary, a: Vector3, b: Vector3, c: Vector3,
		d: Vector3, ca: Color, cb: Color, cc: Color, cd: Color) -> void:
	var v: PackedVector3Array = g["v"]
	var n: PackedVector3Array = g["n"]
	var col: PackedColorArray = g["c"]
	var idx: PackedInt32Array = g["i"]
	# Force upward winding: downward ribbons rendered backface-lit
	# near-white in capture (GROUND-01 iteration 2).
	if (c - a).cross(b - a).y < 0.0:
		var tp := b
		b = d
		d = tp
		var tc := cb
		cb = cd
		cd = tc
	var base := v.size()
	v.append_array([a, b, c, d])
	for k in 4:
		n.append(Vector3.UP)
	col.append_array([ca, cb, cc, cd])
	idx.append_array([base, base + 2, base + 1, base, base + 3, base + 2])
	g["v"] = v
	g["n"] = n
	g["c"] = col
	g["i"] = idx


func _g_disc(g: Dictionary, centre: Vector3, rx: float, rz: float,
		yaw_deg: float, col: Color, alpha: float) -> void:
	# Two-ring fan: alpha full at centre, 55% mid, 0 at rim with
	# noise-jittered rim radius (irregular edge, 53 §7.3).
	var yaw := deg_to_rad(yaw_deg)
	var basis := Basis(Vector3.UP, yaw)
	var segs := 18
	var rings := [0.0, 0.55, 1.0]
	var alphas := [alpha, alpha * 0.55, 0.0]
	var ring_pts: Array = []
	for ri in rings.size():
		var pts: Array = []
		for si in segs:
			var a := TAU * float(si) / float(segs)
			var jitter := 1.0
			if ri == 2:
				jitter = 0.82 + 0.36 * _g_noise(
						centre.x + cos(a) * 2.1, centre.z + sin(a) * 2.1)
			var local := Vector3(cos(a) * rx, 0, sin(a) * rz) \
					* float(rings[ri]) * jitter
			pts.append(centre + basis * local)
		ring_pts.append(pts)
	for ri in 2:
		for si in segs:
			var sj := (si + 1) % segs
			var ca := Color(col.r, col.g, col.b, alphas[ri])
			var cb := Color(col.r, col.g, col.b, alphas[ri + 1])
			if ri == 0:
				_g_quad(g, centre, ring_pts[1][si], ring_pts[1][sj],
						ring_pts[1][sj], ca, cb, cb, cb)
			else:
				_g_quad(g, ring_pts[1][si], ring_pts[2][si],
						ring_pts[2][sj], ring_pts[1][sj], ca, cb, cb, ca)


func _g_ribbon(g: Dictionary, a: Vector2, ctrl: Vector2, b: Vector2,
		half_w: float, y: float, stone: bool) -> void:
	# Cross-section offsets + colour roles: grass feather, dirt
	# margin, rut, worn centre (53 §6.3/§6.4). Width breathes with
	# noise; ends taper into the field/plaza.
	var offs := [-1.0, -0.8, -0.46, -0.16, 0.16, 0.46, 0.8, 1.0]
	var steps := 30
	var rows: Array = []
	for i in steps + 1:
		var t := float(i) / float(steps)
		var p := a.lerp(ctrl, t).lerp(ctrl.lerp(b, t), t)
		var q := a.lerp(ctrl, minf(t + 0.02, 1.0)).lerp(
				ctrl.lerp(b, minf(t + 0.02, 1.0)), minf(t + 0.02, 1.0))
		var dir := (q - p).normalized()
		if dir == Vector2.ZERO:
			dir = Vector2.RIGHT
		var side := Vector2(-dir.y, dir.x)
		var taper := smoothstep(0.0, 0.10, t) * smoothstep(1.0, 0.90, t)
		var w := half_w * (0.45 + 0.55 * taper) \
				* (0.88 + 0.24 * _g_noise(p.x * 0.35, p.y * 0.35))
		var row: Array = []
		for oi in offs.size():
			var o: float = offs[oi]
			var pos := p + side * o * w
			var wear := 0.92 + 0.16 * _g_noise(pos.x * 0.8, pos.y * 0.8)
			var col: Color
			if stone:
				col = _STONE.lerp(_STONE_DARK,
						clampf(absf(o), 0.0, 1.0) * 0.8)
				if i % 3 == 0:
					col *= 0.82 # cross joints
			else:
				var centre := _DIRT.lerp(Color(0.69, 0.58, 0.43),
						1.0 - absf(o))
				col = centre
				if absf(absf(o) - 0.46) < 0.05:
					col = _DIRT_DARK # cart ruts
				if absf(o) > 0.72:
					col = _DIRT_DARK.lerp(_GRASS,
							(absf(o) - 0.72) / 0.28 * 0.85)
				# Cobble speckle in the worn centre.
				if absf(o) < 0.5 and _g_hash(
						floorf(pos.x * 1.6), floorf(pos.y * 1.6)) > 0.72:
					col = col.lerp(_STONE_DARK, 0.45)
			row.append([Vector3(pos.x, y, pos.y), col * wear])
		rows.append(row)
	for i in steps:
		for oi in offs.size() - 1:
			_g_quad(g, rows[i][oi][0], rows[i][oi + 1][0],
					rows[i + 1][oi + 1][0], rows[i + 1][oi][0],
					rows[i][oi][1], rows[i][oi + 1][1],
					rows[i + 1][oi + 1][1], rows[i + 1][oi][1])


func _g_plaza(g: Dictionary) -> void:
	# Paving field: concentric ring + radial joints, per-cell wear,
	# kerb ring, irregular dirt->grass rim (53 §4.2/§7.3).
	var step := 0.7
	var n := int(9.6 / step)
	for gz in range(-n, n + 1):
		for gx in range(-n, n + 1):
			var cx := float(gx) * step
			var cz := float(gz) * step
			var r := Vector2(cx, cz).length()
			var ang := atan2(cz, cx)
			var rim := 8.55 + 0.55 * (_g_noise(
					cos(ang) * 2.4 + 7.0, sin(ang) * 2.4) - 0.5) * 2.0
			if r > rim:
				continue
			var cell := 0.965 + 0.06 * _g_noise(cx * 0.9, cz * 0.9)
			var col := _STONE * cell
			var ring := int(r / 2.1)
			if fposmod(r, 2.1) < 0.14 or fposmod(
					ang / TAU * 16.0 + float(ring % 2) * 0.5, 1.0) < 0.05:
				col *= 0.93 # joints
			if r < 3.0:
				col = col.lerp(Color(0.74, 0.70, 0.63), 0.30) # well wear
			if r > 4.0 and r < 4.9:
				col *= 0.93 # banner-ring scuff
			var blotch := _g_noise(cx * 0.45 + 20.0, cz * 0.45)
			if blotch > 0.62:
				col = col.lerp(_DIRT, (blotch - 0.62) * 1.1)
			if r > 7.55:
				col = col.lerp(_STONE_DARK, 0.65) # kerb ring
			if r > 8.05:
				col = col.lerp(_DIRT, smoothstep(8.05, rim, r) * 0.8)
				col = col.lerp(_GRASS, smoothstep(rim - 0.35, rim, r)
						* 0.55)
			var h := step * 0.5
			var y := 0.042
			_g_quad(g, Vector3(cx - h, y, cz - h),
					Vector3(cx + h, y, cz - h),
					Vector3(cx + h, y, cz + h),
					Vector3(cx - h, y, cz + h), col, col, col, col)


func _g_mesh_instance(g: Dictionary, node_name: String,
		alpha: bool) -> MeshInstance3D:
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = g["v"]
	arrays[Mesh.ARRAY_NORMAL] = g["n"]
	arrays[Mesh.ARRAY_COLOR] = g["c"]
	arrays[Mesh.ARRAY_INDEX] = g["i"]
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	var mat := StandardMaterial3D.new()
	mat.vertex_color_use_as_albedo = true
	mat.vertex_color_is_srgb = true
	mat.roughness = 1.0
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	if alpha:
		mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		mat.render_priority = 1
	var mi := MeshInstance3D.new()
	mi.name = node_name
	mi.mesh = mesh
	mi.material_override = mat
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.custom_aabb = AABB(Vector3(-80, -1, -60), Vector3(160, 2, 120))
	add_child(mi)
	draw_groups += 1
	return mi


func _build_ground_detail() -> void:
	var opaque := _g_arrays()
	# Street ribbons on the greybox/cycle7 centrelines.
	_g_ribbon(opaque, Vector2(4, 24), Vector2(-3, 13), Vector2(0, 4.5),
			2.7, 0.036, false)
	_g_ribbon(opaque, Vector2(4.5, 1.5), Vector2(12, 3), Vector2(21, 5),
			2.4, 0.036, false)
	_g_ribbon(opaque, Vector2(-4.5, 2), Vector2(-10, 6), Vector2(-15, 9),
			2.0, 0.036, false)
	_g_ribbon(opaque, Vector2(0, -6), Vector2(-2, -16), Vector2(-3, -26),
			2.3, 0.036, false)
	# S market-row dirt lane grounding the stall row.
	_g_ribbon(opaque, Vector2(-14, 24), Vector2(-2, 25.2), Vector2(12, 24),
			2.5, 0.036, false)
	# Paved shrine lane: plaza NW edge -> ramp foot (-12.6,-4.8).
	_g_ribbon(opaque, Vector2(-4.2, -3.6), Vector2(-8.5, -5.6),
			Vector2(-12.6, -4.35), 1.55, 0.046, true)
	_g_plaza(opaque)
	_g_mesh_instance(opaque, "GroundDetail_Opaque", false)
	# Alpha discs: contact, aprons, mottling, folded PATCHES.
	var discs := _g_arrays()
	for spec: Array in _CONTACT:
		_g_disc(discs, Vector3(spec[0], 0.052, spec[1]),
				float(spec[2]), float(spec[3]), float(spec[4]),
				Color(0.16, 0.13, 0.09), float(spec[5]))
	for spot: Array in _TREE_SPOTS:
		_g_disc(discs, Vector3(spot[0], 0.052, spot[1]), 2.3, 2.3, 0.0,
				Color(0.14, 0.16, 0.08), 0.30)
	for spec: Array in PATCHES:
		var tint: Color = spec[0]
		var c: Vector3 = spec[1]
		_g_disc(discs, Vector3(c.x, 0.05, c.z), float(spec[2]),
				float(spec[3]), float(spec[4]),
				Color(tint.r * 1.35, tint.g * 1.35, tint.b * 1.35), 0.5)
	# Medium-scale field mottling (53 §4.2): seeded olive/dirt
	# fields so outskirts stop reading as one flat slab; kept off
	# the plaza disc.
	var rng := RandomNumberGenerator.new()
	rng.seed = _ground01_seed()
	var placed := 0
	var guard := 0
	while placed < 52 and guard < 400:
		guard += 1
		var x := rng.randf_range(-58.0, 62.0)
		var z := rng.randf_range(-42.0, 46.0)
		if Vector2(x, z).length() < 12.0:
			continue
		var dirt := rng.randf() < 0.4
		_g_disc(discs, Vector3(x, 0.048, z),
				rng.randf_range(3.0, 7.0), rng.randf_range(2.4, 5.0),
				rng.randf_range(0.0, 180.0),
				Color(0.52, 0.44, 0.30) if dirt
				else Color(0.30, 0.42, 0.22),
				rng.randf_range(0.16, 0.30))
		placed += 1
	_g_mesh_instance(discs, "GroundDetail_Discs", true)
	placed_instances += _CONTACT.size() + placed


static func _ground01_seed() -> int:
	return 60101


## GROUND-01 green-family unify: neon-lime tuft/bush materials
## deepen/desaturate toward the canopy/grass family (53 §7.2
## palette discipline). Green-dominant materials only; shared
## import resources guarded by meta so it never compounds.
static func _unify_veg_palette(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh != null:
			for i in mi.mesh.get_surface_count():
				var mat := mi.get_surface_override_material(i)
				if mat == null:
					mat = mi.mesh.surface_get_material(i)
				if mat is StandardMaterial3D \
						and not mat.has_meta("ground01_veg"):
					var sm := mat as StandardMaterial3D
					var c := sm.albedo_color
					var mname := sm.resource_name.to_lower()
					if ("grass" in mname
							or "bush" in mname or "leaf" in mname
							or "flower" in mname or "reed" in mname
							or "wheat" in mname or "herb" in mname):
						# Textured veg cards: multiply tint over
						# the neon texture into the family.
						sm.albedo_color = Color(c.r * 0.42,
								c.g * 0.58, c.b * 0.38, c.a)
						sm.roughness = 1.0
						sm.set_meta("ground01_veg", true)
					elif c.g > c.r * 1.15 and c.g > c.b * 1.15:
						var family := Color(c.g * 0.52, c.g * 0.82,
								c.g * 0.42, c.a)
						sm.albedo_color = c.lerp(family, 0.6) * 0.66
						sm.roughness = 1.0
						sm.set_meta("ground01_veg", true)
	for child in node.get_children():
		_unify_veg_palette(child)


## One StaticBody3D per solid placement (0 draws). Footprint from
## the sample visual AABB (COL proxies excluded), centred on the
## placement origin for pole ids (AABB centre is offset by arms/
## cloth) and on the AABB centre for bulk ids.
func _add_solid_collision(id: String, sample: Node3D,
		transforms: Array) -> int:
	var aabb := _sample_aabb(sample)
	if aabb.size.y <= 0.0:
		return 0
	var pole := float(SOLID_IDS[id])
	var made := 0
	for t_v: Variant in transforms:
		var t := t_v as Transform3D
		var scale_f := t.basis.get_scale().x
		var size := Vector3(
				pole if pole > 0.0 else aabb.size.x * 0.8 * scale_f,
				minf(aabb.size.y * scale_f, 3.0),
				pole if pole > 0.0 else aabb.size.z * 0.8 * scale_f)
		var centre := t.origin if pole > 0.0 else \
				t * aabb.get_center()
		var body := StaticBody3D.new()
		body.name = "DressingSolid_" + id
		var cs := CollisionShape3D.new()
		var shape := BoxShape3D.new()
		shape.size = size
		cs.shape = shape
		body.add_child(cs)
		body.transform = Transform3D(
				Basis(Vector3.UP, t.basis.get_euler().y),
				Vector3(centre.x, size.y * 0.5, centre.z))
		add_child(body)
		made += 1
	return made


static func _sample_aabb(sample: Node3D) -> AABB:
	var out := AABB()
	var first := true
	var stack: Array = [[sample, Transform3D.IDENTITY]]
	while not stack.is_empty():
		var item: Array = stack.pop_back()
		var n: Node = item[0]
		var xf: Transform3D = item[1]
		if n != sample and n is Node3D:
			xf = xf * (n as Node3D).transform
		if n is MeshInstance3D and (n as MeshInstance3D).mesh \
				and not String(n.name).begins_with("COL"):
			var g: AABB = xf * (n as MeshInstance3D).get_aabb()
			out = g if first else out.merge(g)
			first = false
		for c in n.get_children():
			stack.append([c, xf])
	return out
