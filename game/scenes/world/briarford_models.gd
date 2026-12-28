## Briarford model integration (candidate, NOT final): places registered
## non-character GLBs (studio/MODEL-REGISTRY.md) at the greybox positions
## from scripts/world/greybox_briarford.gd. Standalone scene; main.tscn and
## the greybox are untouched. COL_* prop meshes are converted to
## StaticBody3D collision here; *-colonly / *-convcolonly nodes in the
## building/cottage/tree GLBs are converted by the importer suffixes
## (nodes/use_name_suffixes=true in their .import files).
extends Node3D

const M := "res://assets/models/"
const R := "res://assets/models/registry/" ## catalog-synced registry GLBs
# Camera-distance ranges rebased on the 30 m camera offset
# (SysPerfBudget camera truth, audit order3).
const LOD0_END := SysPerfBudget.LOD0_END
const LOD1_END := SysPerfBudget.LOD1_END
const PROP_END := SysPerfBudget.PROP_END
## PERF-02 spatial cells, both grids offset half a cell so the
## town centre is one cell instead of four quadrants meeting at
## the plaza (worst view paid 4x chunk surfaces: cottage 9 surf
## x 4 cells). Repeated placements: 40 m cells (centre cell
## -20..20). Unique non-tall chunk-merge: 20 m cells (surfaces
## already fold across models; smaller cells cull at view edges).
const REPEATED_CELL := 40.0
const UNIQUE_CELL := 20.0
## PERF-06: shadow-only copies of a repeated group merge into ONE
## chunk (cell spans the town) instead of one per 40 m cell: the
## shadow pass paid a draw per cell whose AABB touched the shadow
## frustum (trees/lamps x2-3 at plaza) for identical geometry.
## Main chunks keep 40 m cells (frustum/range culling + prims);
## shadow prims rise by the out-of-frustum instances (LOD1/prop
## geometry, clipped by the shadow camera). Occlusion slots are
## unchanged: chunk_indices still maps every placement.
const SHADOW_CELL := 160.0
## State-swap placements keep per-placement identity (never
## chunk-merged): RegionAuthoring.STATE_SWAPS bases in Briarford.
const SWAP_BASES: Array[String] = ["var_inn_sign-rose_lantern-warm",
		"var_shrine_banner"]
## PERF-05 atlas/trim repack: inn/alba/shrine MergedStatic paid
## one surface per distinct tex_briar_*_128 texture (inn 13 +
## alba 11 at plaza). All their UVs lie in [0,1] (verified in
## the GLBs), so surfaces fold into the shared 640px atlas
## (tools/dedupe_atlas.py --briar-atlas; 4x4 cells, pitch 160,
## 16px wrap-replicated gutter = original repeat-wrap mip
## behaviour) grouped only by material state that must differ
## (roughness/metallic/cull/transparency/...). Flat colours map
## to the white cell, tint stays in vertex colours. Window +
## lantern emission bakes into the emission atlas (black else-
## where, energy/3, material emission = white*tex*3); any other
## emissive surface keeps its material emission in its own
## group. Per-placement node untouched: exact AABB (same verts),
## visibility range, shadow proxy, collision and occlusion-fade
## identity all preserved; no cross-cell merge.
const ATLAS_PATH := R + "shared/briar_building_atlas_640.png"
const ATLAS_EMISSION_PATH := \
		R + "shared/briar_building_emission_640.png"
const ATLAS_PITCH := 160.0
const ATLAS_GUTTER := 16.0
const ATLAS_TEX := 128.0
const ATLAS_SIZE := 640.0
## texture basename -> cell (col,row); sync dedupe_atlas.py.
const ATLAS_CELLS := {
	"tex_briar_banner_128": Vector2i(0, 0),
	"tex_briar_brick_128": Vector2i(1, 0),
	"tex_briar_door_128": Vector2i(2, 0),
	"tex_briar_marble_128": Vector2i(3, 0),
	"tex_briar_planks_128": Vector2i(0, 1),
	"tex_briar_plaster_128": Vector2i(1, 1),
	"tex_briar_plaster_warm_128": Vector2i(2, 1),
	"tex_briar_sign_128": Vector2i(3, 1),
	"tex_briar_slate_128": Vector2i(0, 2),
	"tex_briar_stone_128": Vector2i(1, 2),
	"tex_briar_thatch_128": Vector2i(2, 2),
	"tex_briar_tile_128": Vector2i(3, 2),
	"tex_briar_timber_128": Vector2i(0, 3),
	"tex_briar_window_128": Vector2i(1, 3),
}
const ATLAS_WHITE_CELL := Vector2i(2, 3)
const ATLAS_LANTERN_CELL := Vector2i(3, 3) ## white + lantern emis
## Emission-atlas-baked signatures (imported material values):
## window tex + ecol/energy, lantern flat + ecol/energy/albedo.
const ATLAS_WINDOW_ECOL := Color(1.0, 0.6039, 0.1804)
const ATLAS_WINDOW_ENERGY := 1.6
const ATLAS_LANTERN_ECOL := Color(1.0, 0.6510, 0.2431)
const ATLAS_LANTERN_ENERGY := 3.0
const ATLAS_LANTERN_ALBEDO := Color(1.0, 0.8118, 0.4784)
var _atlas_tex: Texture2D = null
var _atlas_emission_tex: Texture2D = null

var _placed := 0
var _col_converted := 0
var merged_instances := 0 ## placements folded by static merge
var merged_groups := 0 ## draw groups replacing them
var _placements: Array[Dictionary] = []
## Cycle5 static merge (plaza 304 -> <=180 draws): repeated models
## (cottages/trees/props) fold into MultiMesh per mesh node, unique
## models merge submeshes by material into one surface-per-material
## mesh. Per-instance collision bodies stay untouched either way.


var _built := false
## Lane A occlusion: tall placements register with OcclusionFade;
## camera->Elyra segment pierce fades the occluder (Playbook 43
## system A). Repeated placements live in MultiMesh groups, so a
## fading instance swaps out (zero-scale in every group) and its
## hidden original visuals show with transparency; restored whole
## when alpha returns to 1. Unique placements fade their merged
## meshes in place. Target = ElyraProto sibling (main) or seam.
var occlusion := OcclusionFade.new()
var _occ_entries: Dictionary = {} ## id -> placement record
var _occ_target: Node3D = null
var _occ_accum := 0.0
var occlusion_faded_count := 0


func _ready() -> void:
	if _built:
		return # once-only (off-tree tests re-enter the tree)
	_built = true
	_ground()
	_buildings()
	_trees()
	_props()
	_outskirts()
	_flush_merges()
	_register_occluders()
	print("BRIARFORD_MODELS placed=", _placed, " col_converted=",
			_col_converted, " merged=", merged_instances,
			"->", merged_groups, " occluders=", _occ_entries.size())


func _ground() -> void:
	var body := StaticBody3D.new()
	body.name = "GroundCollision"
	var cs := CollisionShape3D.new()
	var shape := BoxShape3D.new()
	shape.size = Vector3(140, 1, 110)
	cs.shape = shape
	cs.position = Vector3(0, -0.5, 0)
	body.add_child(cs)
	add_child(body)
	# Cycle7 authored ground (was one flat pale box + straight street
	# slabs): vertex-colour zones painted from the town plan — plaza
	# cobble disc, curved main street spawn->plaza->shrine, ford
	# branch + water, orchard soil rows, battlefield ash west,
	# worn market/shrine patches, contact darkening under trees and
	# houses. Alpha channel is unused by the material.
	# One draw call; collision box above is unchanged.
	var mi := MeshInstance3D.new()
	mi.name = "Ground"
	mi.mesh = _authored_ground_mesh()
	mi.position.y = 0.02 # above bridge/greybox planes, no z-fight
	# Flat grid AABB (y~0) was frustum-culled in capture; pad it.
	mi.custom_aabb = AABB(Vector3(-70, -1, -55), Vector3(140, 2, 110))
	# StandardMaterial vertex-colour albedo (llvmpipe capture showed
	# a custom ShaderMaterial COLOR path rendering flat mint; the
	# authored zones themselves carry the detail, 1.4 m cells).
	var mat := StandardMaterial3D.new()
	mat.vertex_color_use_as_albedo = true
	mat.vertex_color_is_srgb = true
	# Env-fit cycle3 ground detail: neutral grass multiply detail
	# (brightened copy of env-fit ground_detail_grass_512: source
	# centred ~131 grey would multiply ground to ~0.21 linear;
	# remapped mean ~238, contrast x3.5, vertex colour stays hue
	# authority). UVs are world/4 m (512px tile at 128px/m).
	mat.albedo_texture = load(R
			+ "shared/ground_detail_grass_bright_512.png")
	mat.texture_filter = \
			BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	mat.roughness = 1.0
	mi.material_override = mat
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)


## Authored zone colour at (x,z); alpha = cobble mask.
static func ground_colour(x: float, z: float) -> Color:
	var p := Vector2(x, z)
	# Grass: two-tone value noise, deeper away from the plaza.
	var n := _noise(x * 0.16, z * 0.16) * 0.6 \
			+ _noise(x * 0.55 + 9.0, z * 0.55) * 0.4
	var col := Color(0.23, 0.32, 0.18).lerp(
			Color(0.36, 0.44, 0.24), n)
	# Battlefield ash west, fading in past the chokepoint.
	var ash := smoothstep(-30.0, -52.0, x)
	col = col.lerp(Color(0.30, 0.27, 0.24), ash * 0.75)
	# Orchard soil rows SW (tree rows at z=8/12.2/16.4).
	if x > -23.0 and x < -9.0 and z > 5.0 and z < 20.0:
		var row := 0.5 + 0.5 * sin((z - 8.0) * TAU / 4.2)
		col = col.lerp(Color(0.32, 0.24, 0.16), 0.35 + row * 0.3)
	# Combat pocket worn earth on the far bank.
	var pocket := smoothstep(5.2, 3.4, p.distance_to(Vector2(29, 5)))
	col = col.lerp(Color(0.42, 0.34, 0.26), pocket * 0.8)
	# Shrine terrace + market worn patches.
	col = col.lerp(Color(0.48, 0.46, 0.42),
			smoothstep(6.5, 4.0, p.distance_to(Vector2(-15, -13))) * 0.7)
	col = col.lerp(Color(0.44, 0.38, 0.28),
			smoothstep(7.5, 4.5, p.distance_to(Vector2(0, 24))) * 0.55)
	# Curved streets (greybox plan) + faded extensions.
	var street := 0.0
	for spec: Array in [
			[Vector2(4, 24), Vector2(-3, 13), Vector2(0, 4.5), 2.7],
			[Vector2(-3.5, -3.5), Vector2(-8, -7), Vector2(-11.5, -10.5), 2.4],
			[Vector2(4.5, 1.5), Vector2(12, 3), Vector2(21, 5), 2.4],
			[Vector2(-4.5, 2), Vector2(-10, 6), Vector2(-15, 9), 2.0],
			[Vector2(21, 5), Vector2(34, 3), Vector2(52, 1), 2.5],
			[Vector2(-11.5, -10.5), Vector2(-26, -6), Vector2(-44, 2), 2.4],
			[Vector2(4, 24), Vector2(2, 36), Vector2(0, 50), 2.4],
			[Vector2(0, -6), Vector2(-2, -22), Vector2(-4, -40), 2.3]]:
		var d := _bezier_dist(p, spec[0], spec[1], spec[2])
		street = maxf(street, smoothstep(float(spec[3]),
				float(spec[3]) * 0.55, d))
	col = col.lerp(Color(0.52, 0.46, 0.36), street * 0.9)
	# Ford water strip + gravel banks east.
	# Ford: wavy banks (no hard rectangle), muted water.
	var ford_c := 24.5 + sin(z * 0.45) * 1.2
	var ford_d := absf(x - ford_c)
	if ford_d < 3.4 and z > -5.0 and z < 15.0:
		var bank := smoothstep(3.4, 2.2, ford_d) \
				* smoothstep(-5.0, -3.0, z) * smoothstep(15.0, 13.0, z)
		col = col.lerp(Color(0.45, 0.42, 0.36), bank * 0.85)
		col = col.lerp(Color(0.32, 0.42, 0.45), # env-fit desat
				smoothstep(2.4, 1.4, ford_d) * bank * 0.9)
	# Plaza cobble disc (alpha mask) with worn ring.
	var plaza := smoothstep(8.2, 6.8, p.length())
	col = col.lerp(Color(0.50, 0.48, 0.45), plaza)
	# Contact darkening under orchard/scattered trees + houses.
	for spot: Vector2 in _CONTACT_SPOTS:
		var d := p.distance_to(spot)
		if d < 3.2:
			col *= 1.0 - 0.38 * smoothstep(3.2, 0.8, d)
	# Edge vignette so the slab rim never reads as a hard rectangle.
	var edge := smoothstep(70.0, 52.0, absf(x)) \
			* smoothstep(55.0, 40.0, absf(z))
	col *= 0.55 + 0.45 * edge
	# Authored sRGB; material vertex_color_is_srgb converts once.
	# x1.55: capture showed zones ~0.25 luminance under sun+ambient,
	# too dark against the props; this lands grass ~0.45, street ~0.6.
	col = Color(minf(col.r * 1.55, 1.0), minf(col.g * 1.55, 1.0),
			minf(col.b * 1.55, 1.0))
	return Color(col.r, col.g, col.b, 1.0) # alpha 0 = invisible


const _CONTACT_SPOTS: Array[Vector2] = [
	Vector2(-20, 8), Vector2(-16.6, 8), Vector2(-13.2, 8),
	Vector2(-9.8, 8), Vector2(-19.2, 12.2), Vector2(-15.8, 12.2),
	Vector2(-12.4, 12.2), Vector2(-9, 12.2), Vector2(-20, 16.4),
	Vector2(-16.6, 16.4), Vector2(-13.2, 16.4), Vector2(-9.8, 16.4),
	Vector2(-23, -4), Vector2(18, 14), Vector2(1.8, -20.5),
	Vector2(20, -11), Vector2(2, 20), Vector2(-19, 21),
	Vector2(-20.8, 27.5),
	Vector2(0.5, -9.5), Vector2(8, -7), Vector2(-6.4, -14.4),
	Vector2(11.5, -1.5), Vector2(-10.5, 0.5), Vector2(-7, 7.5),
	Vector2(8.5, 8), Vector2(13, 11), Vector2(-2.5, 14.5),
]


static func _noise(x: float, z: float) -> float:
	var xi := floorf(x)
	var zi := floorf(z)
	var xf := x - xi
	var zf := z - zi
	var u := xf * xf * (3.0 - 2.0 * xf)
	var v := zf * zf * (3.0 - 2.0 * zf)
	return lerpf(lerpf(_hash2(xi, zi), _hash2(xi + 1, zi), u),
			lerpf(_hash2(xi, zi + 1), _hash2(xi + 1, zi + 1), u), v)


static func _hash2(x: float, z: float) -> float:
	var s := sin(x * 127.1 + z * 311.7) * 43758.5453
	return s - floorf(s)


static func _bezier_dist(p: Vector2, a: Vector2, c: Vector2,
		b: Vector2) -> float:
	var best := INF
	var prev := a
	for i in range(1, 17):
		var t := float(i) / 16.0
		var q := a.lerp(c, t).lerp(c.lerp(b, t), t)
		var ab := q - prev
		var tt := clampf((p - prev).dot(ab) / maxf(ab.length_squared(),
				0.0001), 0.0, 1.0)
		best = minf(best, p.distance_to(prev + ab * tt))
		prev = q
	return best


func _authored_ground_mesh() -> ArrayMesh:
	var step := 1.4
	var nx := int(140.0 / step)
	var nz := int(110.0 / step)
	var verts := PackedVector3Array()
	var normals := PackedVector3Array()
	var colours := PackedColorArray()
	var uvs := PackedVector2Array()
	var idx := PackedInt32Array()
	for j in nz + 1:
		for i in nx + 1:
			var x := -70.0 + float(i) * step
			var z := -55.0 + float(j) * step
			verts.append(Vector3(x, 0.0, z))
			normals.append(Vector3.UP)
			colours.append(ground_colour(x, z))
			uvs.append(Vector2(x, z) / 4.0) # 4 m detail tile
	for j in nz:
		for i in nx:
			var a := j * (nx + 1) + i
			idx.append_array([a, a + nx + 1, a + 1,
					a + 1, a + nx + 1, a + nx + 2])
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = normals
	arrays[Mesh.ARRAY_COLOR] = colours
	arrays[Mesh.ARRAY_TEX_UV] = uvs
	arrays[Mesh.ARRAY_INDEX] = idx
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh


## Instance one GLB; optionally pair LOD0/LOD1 with visibility ranges.
func _place(path: String, pos: Vector3, yaw_deg: float, scale_f: float,
		lod1_path: String = "") -> Node3D:
	var root := Node3D.new()
	# Unique names: duplicates became @Node3D@N, unaddressable for
	# occlusion/debug (lane A audit).
	root.name = "%s_%d" % [path.get_file().get_basename(), _placed]
	root.position = pos
	root.rotation.y = deg_to_rad(yaw_deg)
	root.scale = Vector3.ONE * scale_f
	add_child(root)
	var lod0 := _instance(path)
	_set_visibility(lod0, 0.0, LOD0_END if lod1_path != "" else PROP_END)
	root.add_child(lod0)
	var lod1: Node3D = null
	if lod1_path != "":
		lod1 = _instance(lod1_path)
		_set_visibility(lod1, LOD0_END, LOD1_END)
		root.add_child(lod1)
	if "west_prop_banner" in path:
		_shrink_banner_col(root)
	var aabb := _subtree_aabb(lod0, root.transform * lod0.transform)
	_ensure_collision(root, lod0, aabb)
	_placements.append({"root": root, "lod0": lod0, "lod1": lod1,
			"path": path, "lod1_path": lod1_path, "aabb": aabb,
			"mmis": [], "mm_slots": [],
			"swapped": false, "shadow_off": []})
	_placed += 1
	return root


## ROUTE-02: banner COL ships as a 1.34 m square box around a
## pole (pinched the shrine-street corridor). Shrink the
## converted COL body to pole size (height unchanged); visual
## AABB/occlusion registration untouched. Town lane: 0.30 ->
## 0.18 scale (~0.24 m footprint): the r=6.2 banner ring sits on
## the diagonal street entries and the NW pole still clipped a
## player capsule on the shrine entry (town_perf_probe route).
func _shrink_banner_col(node: Node) -> void:
	if node is StaticBody3D \
			and String(node.name).begins_with("COL"):
		(node as Node3D).scale = Vector3(0.18, 1.0, 0.18)
	for c in node.get_children():
		_shrink_banner_col(c)


func _instance(path: String) -> Node3D:
	var scene: PackedScene = load(path)
	var inst: Node3D = scene.instantiate()
	_convert_col(inst)
	_linear_filter(inst)
	RegionModels.share_atlas_textures(inst)
	if "tree" in path:
		RegionModels.author_tree_palette(inst)
	return inst


func _set_visibility(node: Node, begin: float, end: float) -> void:
	if node is GeometryInstance3D:
		var gi := node as GeometryInstance3D
		RegionModels._apply_range(gi, begin, end)
		if begin > 0.0: # LOD1 band: LOD0 already casts
			gi.cast_shadow = \
				GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for child in node.get_children():
		_set_visibility(child, begin, end)


## Painted look (env-fit): Linear + mipmaps on every imported
## material; atlas grouping keys on texture_filter, draws hold.
func _linear_filter(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh:
			for i in mi.mesh.get_surface_count():
				var mat := mi.get_surface_override_material(i)
				if mat == null:
					mat = mi.mesh.surface_get_material(i)
				if mat is BaseMaterial3D:
					(mat as BaseMaterial3D).texture_filter = \
						BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	for child in node.get_children():
		_linear_filter(child)


## Props ship a visible COL_* mesh (no importer suffix): swap it for a
## StaticBody3D with a trimesh shape from the same mesh, then drop the mesh.
func _convert_col(node: Node) -> void:
	for child in node.get_children().duplicate():
		if child is MeshInstance3D and child.name.begins_with("COL"):
			var mi := child as MeshInstance3D
			var body := StaticBody3D.new()
			body.name = mi.name + "_Body"
			body.transform = mi.transform
			var cs := CollisionShape3D.new()
			cs.shape = mi.mesh.create_trimesh_shape()
			body.add_child(cs)
			node.add_child(body)
			mi.queue_free()
			_col_converted += 1
		else:
			_convert_col(child)


func _buildings() -> void:
	# Greybox house ring [x, z, yaw_deg]; inn/alba take the two plaza-N
	# slots (Alba door marker at 1.8,-6.8), cottage_a fills the rest.
	_place(M + "buildings/prop_briar_cottage_alba.glb",
			Vector3(0.5, 0, -9.5), -6.0, 0.65)
	_place(M + "buildings/prop_briar_inn.glb",
			Vector3(8.0, 0, -7.0), -22.0, 0.65)
	# Shrine terrace NW in greybox at (-15,-13) yaw 30.
	_place(M + "buildings/prop_briar_shrine.glb",
			Vector3(-15, 0, -13), 30.0, 0.9)
	# Inner ring pushed ~20% out (widened streets/plaza, Neonyne
	# cramped verdict); Alba/inn plaza-N slots unchanged for markers.
	# ROUTE-02 morphology (Playbook 06 §15.1 site->streets->blocks
	# ->plots->frontages): shrine street is the primary plaza->
	# shrine diagonal, so no cottage sits on it. Cottage_3 moved
	# off the street/target (-9.2,-8.2) to the north-side plot
	# between shrine terrace and Alba, fronting SE to the street;
	# cottage_11 left the crowded west block (clipped cottage_5 +
	# tree_25, pinched shrine precinct) for an SW fringe plot by
	# the orchard/market row. West block is now shrine precinct
	# garden + cottage_5, keeping the shrine sightline open.
	var cottages := [
		[-6.4, -14.4, 38], [13.8, -1.8, 70], [-12.6, 0.6, -65],
		[-5.6, 10.8, 35], [10.2, 9.6, -38], [15.6, 13.2, 12],
		[-3.0, 17.4, 8], [7.8, -16.2, 4], [-20.8, 27.5, 15],
		[19.8, -7.2, -14],
	]
	for c in cottages:
		_place(M + "cottage/cottage_a_LOD0.glb",
				Vector3(c[0], 0, c[1]), c[2], 0.65,
				M + "cottage/cottage_a_LOD1.glb")


func _trees() -> void:
	var kinds := ["tree_a", "tree_b", "tree_c"]
	var idx := 0
	# Orchard SW rows + scattered trees, same spots as greybox.
	var spots: Array[Vector3] = []
	for row in 3:
		for col in 4:
			spots.append(Vector3(-20 + col * 3.4 + (row % 2) * 0.8, 0,
					8 + row * 4.2))
	# ROUTE-02: tree_25 out of cottage_11/5 (west-exit verge
	# landmark on the battlefield road); tree_27 out of the new
	# cottage_3 plot (north-lane green behind Alba).
	for spec in [[-23, -4], [18, 14], [1.8, -20.5], [20, -11], [2, 20], [-19, 21]]:
		spots.append(Vector3(spec[0], 0, spec[1]))
	for p in spots:
		var kind: String = kinds[idx % kinds.size()]
		_place(M + "trees/" + kind + "_LOD0.glb", p,
				float((idx * 47) % 360), 1.0,
				M + "trees/" + kind + "_LOD1.glb")
		idx += 1


func _props() -> void:
	_place(M + "props/west_prop_well.glb", Vector3(0, 0, 0), 0.0, 1.0)
	for i in 4: # plaza banner poles, widened ring r=6.2
		var a := deg_to_rad(45.0 + 90.0 * i)
		_place(M + "props/west_prop_banner.glb",
				Vector3(cos(a), 0, sin(a)) * 6.2, -rad_to_deg(a), 1.0)
	# Stalls clear of inn/banner/cottage footprints (lane A audit:
	# stall1+crates were inside the inn AABB, banner pole in stall2).
	# ROUTE-02: plaza = market room, stalls on its edges; west
	# stall tucked to cottage_5's eave so the NW entry/shrine
	# street corridor keeps >=2.2 m clear (06 §15.1). Lamp marks
	# that entry from the north verge; crates are market storage
	# on the plaza island south of the well, not in the corridor.
	for spec in [[7.2, -0.8, 0.6], [-7.6, 1.2, -0.35], [6.0, 3.8, 2.4]]:
		_place(M + "props/west_prop_market_stall.glb",
				Vector3(spec[0], 0, spec[1]), rad_to_deg(spec[2]), 1.0)
	for p in [Vector3(3.8, 0, 7.5), Vector3(-5.8, 0, -3.2), Vector3(6, 0, 14),
			Vector3(-8, 0, -9)]:
		_place(M + "props/west_prop_lamp_post.glb", p, 0.0, 1.0)
	_place(M + "props/west_prop_crates_barrels.glb", Vector3(9.8, 0, 2.2), 20.0, 1.0)
	_place(M + "props/west_prop_crates_barrels.glb", Vector3(1.8, 0, 6.2), -35.0, 1.0)
	_place(M + "props/west_prop_shared_table.glb", Vector3(-3.2, 0, 7.2), 15.0, 1.0)
	_place(M + "props/west_prop_route_marker.glb", Vector3(4, 0, 20), 0.0, 1.0)
	_place(M + "props/west_prop_route_marker.glb", Vector3(19, 0, 3.4), -70.0, 1.0)
	# Orchard fence lines (greybox runs), 2.57 m segments + gate on lane gap.
	_fence_run(Vector3(-22.5, 0, 5.6), Vector3(-13.5, 0, 5.6))
	_fence_run(Vector3(-22.5, 0, 19.5), Vector3(-22.5, 0, 5.6))
	_place(M + "props/west_prop_fence_gate.glb", Vector3(-13.5, 0, 5.6), 90.0, 1.0)
	# Env-fit ford props cycle4 (9; #5 removed, combat pocket).
	# Manifest: your_files/env-fit-ch1/cycle4/ford_props_paste.gd.txt
	_place(M + "props/west_prop_fence_straight.glb", Vector3(19.1, 0, -4), 90.0, 1.0) #1
	_place(M + "props/west_prop_fence_straight.glb", Vector3(19.8, 0, -1.4), 90.0, 1.0) #2
	_place(M + "props/west_prop_crates_barrels.glb", Vector3(28.2, 0, -1), -25.0, 1.0) #3
	_place_r("briar_carry_pot_p24", Vector3(27.5, 0, -4), 0, 1.0) #4
	_place(M + "props/west_prop_fence_straight.glb", Vector3(27.5, 0, 10.6), 90.0, 1.0) #6
	_place(M + "props/west_prop_crates_barrels.glb", Vector3(19.8, 0, 8), 35.0, 1.0) #7
	_place_r("briar_signpost_p19", Vector3(19.1, 0, 10.5), 20, 1.0) #8
	_place_r("west_prop_haystack", Vector3(28.2, 0, 13), 15, 1.0) #9
	_place(M + "props/west_prop_route_marker.glb", Vector3(20.8, 0, 1), -70.0, 1.0) #10


func _fence_run(a: Vector3, b: Vector3) -> void:
	var dir := b - a
	var segments := maxi(1, int(dir.length() / 2.57))
	var yaw := rad_to_deg(atan2(dir.x, dir.z)) + 90.0
	for i in segments:
		var p := a + dir * ((float(i) + 0.5) / float(segments))
		_place(M + "props/west_prop_fence_straight.glb", p, yaw, 1.0)


## Registry model by catalog id; LOD1 pair auto-detected.
func _place_r(id: String, pos: Vector3, yaw: float, scale_f: float) -> void:
	var lod1 := R + id.trim_suffix("_LOD0") + "_LOD1.glb"
	_place(R + id + ".glb", pos, yaw, scale_f,
			lod1 if ResourceLoader.exists(lod1) else "")


## Widened Briarford (140x110): outskirts ring, battlefield approach W,
## Aldenmere gate/vista E, Veywatch post NE. Plaza stays corruption-free;
## corruption spike sits far W on the battlefield approach only.
func _outskirts() -> void:
	# Streets are painted into the authored ground (cycle7).
	_place_r("briar_workshop_b6", Vector3(-36, 0, -14), 25, 0.8)
	_place_r("briar_east_gate_b8", Vector3(42, 0, 2), -90, 0.85)
	_place_r("briar_terrace_wall_b10", Vector3(30, 0, -24), 0, 1.0)
	_place_r("briar_terrace_wall_b10", Vector3(-30, 0, 28), 180, 1.0)
	_place_r("briar_stone_steps_b11", Vector3(-24, 0, -24), 30, 1.0)
	_place_r("briar_signpost_p19", Vector3(6, 0, 26), -20, 1.0)
	_place_r("briar_cart_p20", Vector3(-6, 0, 32), 40, 1.0)
	# ROUTE-02: pot in cottage_10's yard, clear of tree_27's
	# new north-lane canopy.
	_place_r("briar_carry_pot_p24", Vector3(6.8, 0, -21), 0, 1.0)
	for i in 3:
		_place_r("briar_grave_stone_p22",
				Vector3(-40 + i * 3.2, 0, 16 + (i % 2) * 2.0), i * 24, 1.0)
	_place_r("west_prop_haystack", Vector3(-28, 0, 38), 15, 1.0)
	_place_r("west_prop_trader_cart", Vector3(24, 0, 18), -30, 1.0)
	_place_r("west_prop_repair_bench", Vector3(18, 0, -18), 15, 1.0)
	_place_r("west_veywatch_post_LOD0", Vector3(48, 0, -36), -40, 0.85)
	_place_r("west_aldenmere_gate_sealed_LOD0", Vector3(64, 0, 0), -90, 0.9)
	_place_r("west_aldenmere_vista", Vector3(58, 0, -20), -60, 1.0)
	_place_r("var_inn_sign-rose_lantern-warm", Vector3(28, 0, -34), -18, 0.65)
	_place_r("var_shrine_banner", Vector3(-54, 0, 34), 50, 0.7)
	# Variant cottages: outer residential ring, streets kept clear.
	var cottages := [
		["var_cottage_roof-slate_wall-cream", -34, 6, 80],
		["var_cottage_roof-slate_wall-rose", 34, -14, -70],
		["var_cottage_roof-terracotta_wall-cream", 14, 40, 175],
		["var_cottage_roof-terracotta_wall-rose", -16, 42, 160],
		["var_cottage_roof-thatch_wall-cream", 46, 26, -50],
		["var_cottage_roof-thatch_wall-rose", -46, -30, 55],
	]
	for c in cottages:
		_place_r(c[0], Vector3(c[1], 0, c[2]), c[3], 0.65)
	# Variant market row S of plaza + variant trees outer scatter.
	# D14: ink-black is reserved heraldry; navy is a violation.
	# Ordinary stall cloth never heraldic (var_stall_canopy-navy removed cycle2).
	var stalls := ["var_stall_canopy-crimson", "var_stall_canopy-mustard",
			"var_stall_canopy-crimson", "var_stall_canopy-teal"]
	for i in stalls.size():
		_place_r(stalls[i], Vector3(-9 + i * 6.0, 0, 24), 180, 1.0)
	var vtrees := ["var_tree-a_v1-small-deep", "var_tree-a_v2-large-light",
			"var_tree-a_v3-tall-warm", "var_tree-b_v1-small-deep",
			"var_tree-b_v2-large-light", "var_tree-b_v3-tall-warm",
			"var_tree-c_v1-small-deep", "var_tree-c_v2-large-light",
			"var_tree-c_v3-tall-warm"]
	var tspots := [[-26, -38], [22, -42], [52, 12], [-58, -34], [36, 40],
			[-24, 48], [58, -42], [-62, 22], [12, -34]]
	for i in vtrees.size():
		_place_r(vtrees[i],
				Vector3(tspots[i][0], 0, tspots[i][1]), i * 53, 1.0)
	# Variant fences: east paddock.
	for i in 5:
		_place_r("var_fence_weathered-grey",
				Vector3(30 + i * 2.57, 0, 32), 90, 1.0)
		_place_r("var_fence_weathered-moss",
				Vector3(30, 0, 32 - i * 2.57), 0, 1.0)
	# Battlefield approach W (Ch1 opening route dressing).
	_place_r("west_battle_shrine_b1", Vector3(-58, 0, -8), 90, 0.8)
	_place_r("west_battle_chokepoint_gate_b7", Vector3(-50, 0, 8), 90, 0.9)
	_place_r("west_battle_broken_wall_b9", Vector3(-44, 0, -22), 20, 1.0)
	_place_r("west_battle_crater_p1", Vector3(-42, 0, 26), 0, 1.0)
	_place_r("west_battle_column_intact_p2", Vector3(-54, 0, -24), 0, 1.0)
	_place_r("west_battle_column_broken_p3", Vector3(-38, 0, -32), 0, 1.0)
	_place_r("west_battle_column_fallen_p4", Vector3(-60, 0, 14), 35, 1.0)
	_place_r("west_battle_war_remains_p7", Vector3(-48, 0, 34), 70, 1.0)
	_place_r("west_battle_spear_cluster_p8", Vector3(-44, 0, -6), 0, 1.0)
	_place_r("west_battle_broken_banner_p6", Vector3(-52, 0, 0), -30, 1.0)
	_place_r("west_battle_corruption_spike_p9", Vector3(-64, 0, -18), 0, 1.0)
	_place_r("west_battle_rock_p11", Vector3(-36, 0, 44), 0, 1.0)
	_place_r("west_battle_rubble_p12", Vector3(50, 0, 38), 0, 1.0)
	# Lamps + route markers along the extended streets.
	for p in [Vector3(16, 0, 4), Vector3(-21, 0, -6), Vector3(4, 0, -30),
			Vector3(-4, 0, 36), Vector3(38, 0, -4), Vector3(-38, 0, 4)]:
		_place(M + "props/west_prop_lamp_post.glb", p, 0.0, 1.0)
	for p in [Vector3(30, 0, 4), Vector3(-30, 0, -4), Vector3(4, 0, 44)]:
		_place(M + "props/west_prop_route_marker.glb", p, 0.0, 1.0)


func _hide_visuals(node: Node) -> void:
	if node is MeshInstance3D:
		(node as MeshInstance3D).visible = false
		node.set_meta("merged_hidden", true)
	for child in node.get_children():
		_hide_visuals(child)


## Repeated path (>=2 placements): chunked material-merged
## MultiMesh per LOD band (RegionModels.merge_visuals via
## _merge_repeated offset cells). Unique occluder/swap placements
## merge-by-material per instance (occlusion-fade identity kept:
## tall placements still fade in place, repeated tall placements
## swap out of their MultiMesh); other unique placements
## chunk-merge per cell x LOD band, one surface per material
## across the cell. Collision bodies are never touched here.
## Visibility ranges are camera-distance, rebased on the 30 m
## camera offset (SysPerfBudget), fade OFF via _apply_range.
func _flush_merges() -> void:
	var by_path := {}
	for pl: Dictionary in _placements:
		if not by_path.has(pl["path"]):
			by_path[pl["path"]] = []
		(by_path[pl["path"]] as Array).append(pl)
	var cells := {} ## "x,y,band" -> Array[[node, accum]]
	for path: String in by_path:
		var group: Array = by_path[path]
		var has_lod: bool = String(group[0]["lod1_path"]) != ""
		if group.size() >= 2:
			var before: Array = get_children()
			var transforms: Array = []
			for pl: Dictionary in group:
				transforms.append((pl["root"] as Node3D).transform)
				_hide_visuals(pl["lod0"])
				if pl["lod1"] != null:
					_hide_visuals(pl["lod1"])
			var casts := _casts_shadow(group[0]["lod0"])
			merged_groups += _merge_repeated(
					"Merged_" + path.get_file().get_basename(),
					group[0]["lod0"], transforms,
					LOD0_END if has_lod else PROP_END, 0.0,
					not has_lod and not casts)
			if has_lod:
				# LOD1 main band + LOD1 shadow copy (range from
				# 0, shadows-only): shadow prims at LOD1 counts.
				merged_groups += _merge_repeated(
						"MergedLOD1_" + path.get_file().get_basename(),
						group[0]["lod1"], transforms,
						LOD1_END, LOD0_END, false)
				merged_groups += _merge_repeated(
						"MergedShadow_" + path.get_file().get_basename(),
						group[0]["lod1"], transforms,
						LOD1_END, 0.0, false, true, SHADOW_CELL)
			elif casts:
				# No-LOD repeated casters (lamp/stall/banner):
				# collapsed 1-surface shadow copy instead of
				# casting every main surface (main cast off).
				merged_groups += _merge_repeated(
						"MergedShadow_" + path.get_file().get_basename(),
						group[0]["lod0"], transforms,
						PROP_END, 0.0, false, true, SHADOW_CELL)
			merged_instances += group.size()
			# Record chunk MMI + slot per placement (chunk_indices
			# meta) so occlusion can swap one instance out (lane A).
			# Instance transform is the placement root transform:
			# submesh transforms are baked into the combined mesh.
			var mmis: Array = []
			for c in get_children():
				if c is MultiMeshInstance3D and not before.has(c):
					mmis.append(c)
			for i in group.size():
				var rec: Dictionary = group[i]
				rec["mmis"] = mmis
				var slots: Array = []
				for mmi_v: Variant in mmis:
					var mmi := mmi_v as MultiMeshInstance3D
					var idxs: PackedInt32Array = \
							mmi.get_meta("chunk_indices")
					var slot := idxs.find(i)
					if slot >= 0:
						slots.append([mmi, slot,
								(rec["root"] as Node3D).transform])
				rec["mm_slots"] = slots
		else:
			var pl: Dictionary = group[0]
			var root := pl["root"] as Node3D
			var is_swap := false
			for base: String in SWAP_BASES:
				if String(root.name).begins_with(base):
					is_swap = true
			var tall := (pl["aabb"] as AABB).size.y >= 2.0
			if tall or is_swap:
				merged_groups += RegionModels.merge_by_material(
						pl["lod0"], root, 0.0,
						LOD0_END if has_lod else PROP_END, 3)
				if pl["lod1"] != null:
					merged_groups += RegionModels.merge_by_material(
							pl["lod1"], root, LOD0_END, LOD1_END)
				merged_groups += _atlas_repack(root)
			else:
				var cell := Vector2i(
						floori((root.position.x + UNIQUE_CELL * 0.5)
								/ UNIQUE_CELL),
						floori((root.position.z + UNIQUE_CELL * 0.5)
								/ UNIQUE_CELL))
				var key0 := "%d,%d,%s" % [cell.x, cell.y,
						"0" if has_lod else "p"]
				if not cells.has(key0):
					cells[key0] = []
				(cells[key0] as Array).append(
						[pl["lod0"], root.transform])
				if pl["lod1"] != null:
					var key1 := "%d,%d,1" % [cell.x, cell.y]
					if not cells.has(key1):
						cells[key1] = []
					(cells[key1] as Array).append(
							[pl["lod1"], root.transform])
			merged_instances += 1
	for key: String in cells:
		var lod1_band := key.ends_with(",1")
		var end := LOD1_END if lod1_band else \
				(LOD0_END if key.ends_with(",0") else PROP_END)
		if lod1_band:
			merged_groups += RegionModels.merge_static_chunk(self,
					"ChunkShadow_" + key.replace(",", "_"),
					cells[key], 0.0, LOD1_END, 2)
			merged_groups += RegionModels.merge_static_chunk(self,
					"ChunkStatic_" + key.replace(",", "_"),
					cells[key], LOD0_END, LOD1_END, 1)
		elif key.ends_with(",0"):
			# LOD0 band: LOD1 chunk shadow copy already casts.
			merged_groups += RegionModels.merge_static_chunk(self,
					"ChunkStatic_" + key.replace(",", "_"),
					cells[key], 0.0, end, 1)
		else:
			# Prop band: collapsed 1-surface shadow copy + main
			# cast off when anything in the cell casts (was every
			# chunk surface in the shadow pass).
			var casts := false
			for item: Array in cells[key]:
				if _casts_shadow(item[0]):
					casts = true
					break
			if casts:
				merged_groups += RegionModels.merge_static_chunk(
						self, "ChunkShadow_" + key.replace(",", "_"),
						cells[key], 0.0, end, 2)
				merged_groups += RegionModels.merge_static_chunk(
						self, "ChunkStatic_" + key.replace(",", "_"),
						cells[key], 0.0, end, 1)
			else:
				merged_groups += RegionModels.merge_static_chunk(
						self, "ChunkStatic_" + key.replace(",", "_"),
						cells[key], 0.0, end, 0)
	_post_fold_surfaces(self)
	_exact_custom_aabb(self)
	# _placements retained: occlusion registry references records.


## RegionModels.merge_visuals on the offset REPEATED_CELL grid:
## transforms shift half a cell for cell assignment, then
## instance transforms / chunk_origins / custom_aabb restore
## EXACTLY from the originals (occlusion swap-out restores root
## transforms; culled audit reads chunk_origins). custom_aabb =
## exact merged instance AABBs grow 0.25 (merge_visuals formula).
func _merge_repeated(group_name: String, sample: Node3D,
		transforms: Array, vis_end: float, vis_begin: float,
		cast_shadow: bool, shadow_only: bool = false,
		cell: float = REPEATED_CELL) -> int:
	var shift := Vector3(cell * 0.5, 0, cell * 0.5)
	var shifted: Array = []
	for t_v: Variant in transforms:
		var t := t_v as Transform3D
		shifted.append(Transform3D(t.basis, t.origin + shift))
	var before: Array = get_children()
	var made := RegionModels.merge_visuals(self, group_name, sample,
			shifted, vis_end, vis_begin, cast_shadow,
			cell, shadow_only)
	for c in get_children():
		if c is MultiMeshInstance3D and not before.has(c):
			var mmi := c as MultiMeshInstance3D
			var idxs: PackedInt32Array = mmi.get_meta("chunk_indices")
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


## PERF-05: fold a placement's MergedStatic surfaces into the
## briar atlas (see ATLAS_CELLS). Returns surface delta (<= 0).
## Aborts untouched (0) on anything unproven: texture outside
## the atlas, normal/emission texture, uv1 transform, UV outside
## [0,1] (tiling would break across cells), non-BaseMaterial.
func _atlas_repack(root: Node3D) -> int:
	var delta := 0
	for child in root.get_children():
		if child is MeshInstance3D \
				and String(child.name).begins_with("MergedStatic_"):
			delta += _atlas_repack_mesh(child as MeshInstance3D)
	return delta


func _atlas_repack_mesh(mi: MeshInstance3D) -> int:
	var merged := _atlas_repacked(mi.mesh)
	if merged == null:
		return 0
	var delta := merged.get_surface_count() \
			- mi.mesh.get_surface_count()
	print("PERF05 atlas_repack ", mi.name, " ",
			mi.mesh.get_surface_count(), "->",
			merged.get_surface_count())
	mi.mesh = merged
	mi.custom_aabb = merged.get_aabb() # exact: same vertices
	return delta


## Atlas-repacked copy of a merged mesh, or null when unproven
## (see _atlas_repack). Same vertices/UV-remap only, so AABB,
## MultiMesh slots and occlusion identity are preserved. Town
## lane: also applied to repeated/chunk merged meshes in
## _post_fold_surfaces. cottage_a cannot atlas-fold (cycle2
## probe): its 3 tex_cottage_*_256 textures are not briar-atlas
## cells and their UVs tile outside [0,1] (roof -0.97..1.75,
## stone -1.37..2.37), so repack correctly aborts; the 9->6
## cottage merge comes from _fold_mesh below instead.
func _atlas_repacked(old: Mesh) -> ArrayMesh:
	if old == null or old.get_surface_count() <= 2:
		return null
	if _atlas_tex == null:
		_atlas_tex = load(ATLAS_PATH)
		_atlas_emission_tex = load(ATLAS_EMISSION_PATH)
	if _atlas_tex == null or _atlas_emission_tex == null:
		return null
	var groups := {} ## key -> {mat, verts, normals, uvs, colors, idx}
	var order: Array[String] = []
	var want_tangent := -1 ## -1 unset, 0 none, 1 all (mixed aborts)
	for surf in old.get_surface_count():
		var mat := old.surface_get_material(surf) as BaseMaterial3D
		if mat == null or mat.normal_texture != null \
				or mat.emission_texture != null \
				or mat.uv1_scale != Vector3.ONE \
				or mat.uv1_offset != Vector3.ZERO:
			return null
		var cell := ATLAS_WHITE_CELL
		var emis_baked := false
		if mat.albedo_texture != null:
			var base := mat.albedo_texture.resource_path \
					.get_file().get_basename()
			if not ATLAS_CELLS.has(base):
				return null
			cell = ATLAS_CELLS[base]
			emis_baked = base == "tex_briar_window_128" \
					and mat.emission_enabled \
					and _colour_near(mat.emission,
						ATLAS_WINDOW_ECOL) \
					and absf(mat.emission_energy_multiplier
						- ATLAS_WINDOW_ENERGY) < 0.01
		elif mat.emission_enabled and _colour_near(mat.emission,
				ATLAS_LANTERN_ECOL) \
				and absf(mat.emission_energy_multiplier
					- ATLAS_LANTERN_ENERGY) < 0.01 \
				and _colour_near(mat.albedo_color,
					ATLAS_LANTERN_ALBEDO):
			cell = ATLAS_LANTERN_CELL
			emis_baked = true
		# Group by state that must differ; atlas-baked / no
		# emission fold together, other emission keeps its own
		# material values in the key.
		var emis_key := "atlas" if emis_baked or \
				not mat.emission_enabled else "mat|%s|%s" % [
				mat.emission, mat.emission_energy_multiplier]
		var key := "|".join([str(mat.roughness), str(mat.metallic),
				str(mat.transparency),
				str(mat.alpha_scissor_threshold),
				str(mat.cull_mode), str(mat.shading_mode),
				str(mat.texture_filter), emis_key])
		if not groups.has(key):
			var gmat := mat.duplicate() as BaseMaterial3D
			gmat.albedo_texture = _atlas_tex
			gmat.albedo_color = Color.WHITE
			gmat.vertex_color_use_as_albedo = true
			if emis_key == "atlas":
				# Black except window/lantern cells; set on
				# every atlas group so a group with no baked
				# surface still emits nothing. Energy 3 is
				# the divisor baked into the emission atlas.
				gmat.emission_enabled = true
				gmat.emission = Color.WHITE
				gmat.emission_energy_multiplier = 3.0
				gmat.emission_operator = \
					BaseMaterial3D.EMISSION_OP_MULTIPLY
				gmat.emission_texture = _atlas_emission_tex
			groups[key] = {"mat": gmat, "verts": PackedVector3Array(),
					"normals": PackedVector3Array(),
					"tangents": PackedFloat32Array(),
					"uvs": PackedVector2Array(),
					"colors": PackedColorArray(),
					"idx": PackedInt32Array()}
			order.append(key)
		var arrays := old.surface_get_arrays(surf)
		var verts: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
		var normals: Variant = arrays[Mesh.ARRAY_NORMAL]
		var uvs: Variant = arrays[Mesh.ARRAY_TEX_UV]
		var colors: Variant = arrays[Mesh.ARRAY_COLOR]
		var index: Variant = arrays[Mesh.ARRAY_INDEX]
		var tangents: Variant = arrays[Mesh.ARRAY_TANGENT]
		if want_tangent < 0:
			want_tangent = 1 if tangents != null else 0
		elif (tangents != null) != (want_tangent == 1):
			return null
		if uvs == null:
			return null
		var g: Dictionary = groups[key]
		var gverts: PackedVector3Array = g["verts"]
		var gnormals: PackedVector3Array = g["normals"]
		var guvs: PackedVector2Array = g["uvs"]
		var gcolors: PackedColorArray = g["colors"]
		var gidx: PackedInt32Array = g["idx"]
		var gtangents: PackedFloat32Array = g["tangents"]
		var base_i := gverts.size()
		var origin := Vector2(cell) * ATLAS_PITCH \
				+ Vector2.ONE * ATLAS_GUTTER
		for i in verts.size():
			var uv: Vector2 = uvs[i]
			if uv.x < -0.001 or uv.x > 1.001 \
					or uv.y < -0.001 or uv.y > 1.001:
				return null
			gverts.append(verts[i])
			gnormals.append(normals[i] if normals != null
					else Vector3.UP)
			guvs.append((origin + uv.clamp(Vector2.ZERO,
					Vector2.ONE) * ATLAS_TEX) / ATLAS_SIZE)
			# Tint: baked surfaces already carry it in vertex
			# colour (albedo white); unbaked carry albedo_color
			# with white verts. Product is exact either way.
			gcolors.append((colors[i] if colors != null
					else Color.WHITE) * mat.albedo_color)
			if tangents != null:
				for k in 4:
					gtangents.append(tangents[i * 4 + k])
		if index != null:
			for ix: int in index:
				gidx.append(base_i + ix)
		else:
			for i in verts.size():
				gidx.append(base_i + i)
		g["verts"] = gverts
		g["normals"] = gnormals
		g["tangents"] = gtangents
		g["uvs"] = guvs
		g["colors"] = gcolors
		g["idx"] = gidx
	if order.size() >= old.get_surface_count():
		return null
	var merged := ArrayMesh.new()
	for key: String in order:
		var g: Dictionary = groups[key]
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = g["verts"]
		arrays[Mesh.ARRAY_NORMAL] = g["normals"]
		if want_tangent == 1:
			arrays[Mesh.ARRAY_TANGENT] = g["tangents"]
		arrays[Mesh.ARRAY_TEX_UV] = g["uvs"]
		arrays[Mesh.ARRAY_COLOR] = g["colors"]
		arrays[Mesh.ARRAY_INDEX] = g["idx"]
		merged.add_surface_from_arrays(
				Mesh.PRIMITIVE_TRIANGLES, arrays)
		merged.surface_set_material(
				merged.get_surface_count() - 1, g["mat"])
	return merged


## PERF-06 surface post-fold: RegionModels bake splits flat
## colours by roughness/metallic (cottage_a 9 surfaces: 4 flat
## roughness groups + iron + 3 textures + 2 emissive) and the
## PERF-05 atlas repack keeps roughness groups apart (inn/alba
## 2). At the locked iso view a 0.7-vs-0.92 roughness split on
## flat paint is not readable, so merged main meshes fold
## surfaces that differ ONLY in roughness/metallic (group takes
## max roughness, min metallic: iron trim loses its metal sheen,
## flat paint never gains one). Texture, emission, transparency,
## cull, shading, filter, UV transform and vertex-colour mode
## must match exactly; anything else aborts that mesh untouched.
## Cycle2: RegionModels merge generates tangents on every merged
## surface, and the old tangent abort meant this fold NEVER ran
## (cottage_a stayed 9: flat x3 + iron + 3 tiling textures + 2
## emissive). Tangents are now copied per group (mixed
## tangent/no-tangent surfaces still abort), so cottage_a folds
## 9 -> 6 (flat+iron one surface at max roughness/min metallic;
## tiling textures and emissives keep their own surfaces).
## Same vertices: AABB, range, collision, occlusion identity and
## MultiMesh slots are preserved. Shadow copies are 1 surface
## already and are never folded.
func _post_fold_surfaces(node: Node) -> void:
	if node is MeshInstance3D:
		var nm := String(node.name)
		if nm.begins_with("MergedStatic_") \
				or nm.begins_with("ChunkStatic_"):
			var mi := node as MeshInstance3D
			var packed := _atlas_repacked(mi.mesh)
			if packed != null:
				print("PERF05 atlas_repack ", nm, " ",
						mi.mesh.get_surface_count(), "->",
						packed.get_surface_count())
				mi.mesh = packed
				mi.custom_aabb = packed.get_aabb()
			var folded := _fold_mesh(mi.mesh)
			if folded != null:
				print("PERF06 fold ", nm, " ",
						mi.mesh.get_surface_count(), "->",
						folded.get_surface_count())
				mi.mesh = folded
	elif node is MultiMeshInstance3D:
		var nm := String(node.name)
		if nm.begins_with("Merged_") \
				or nm.begins_with("MergedLOD1_"):
			var mmi := node as MultiMeshInstance3D
			if mmi.multimesh != null:
				var packed := _atlas_repacked(mmi.multimesh.mesh)
				if packed != null:
					print("PERF05 atlas_repack ", nm, " ",
							mmi.multimesh.mesh.get_surface_count(),
							"->", packed.get_surface_count())
					mmi.multimesh.mesh = packed
				var folded := _fold_mesh(mmi.multimesh.mesh)
				if folded != null:
					print("PERF06 fold ", nm, " ",
							mmi.multimesh.mesh.get_surface_count(),
							"->", folded.get_surface_count())
					mmi.multimesh.mesh = folded
	for c in node.get_children():
		_post_fold_surfaces(c)


func _fold_mesh(old: Mesh) -> ArrayMesh:
	if old == null or old.get_surface_count() <= 1:
		return null
	var groups := {}
	var order: Array[String] = []
	var want_tangent := -1 ## -1 unset, 0 none, 1 all (mixed aborts)
	for surf in old.get_surface_count():
		var mat := old.surface_get_material(surf) as BaseMaterial3D
		if mat == null:
			return null
		var arrays := old.surface_get_arrays(surf)
		if want_tangent < 0:
			want_tangent = 1 if arrays[Mesh.ARRAY_TANGENT] != null \
					else 0
		elif (arrays[Mesh.ARRAY_TANGENT] != null) \
				!= (want_tangent == 1):
			return null
		var key := "|".join([
				mat.albedo_texture.resource_path
				if mat.albedo_texture else "",
				str(mat.albedo_color),
				str(mat.vertex_color_use_as_albedo),
				str(mat.emission_enabled), str(mat.emission),
				str(mat.emission_energy_multiplier),
				str(mat.emission_operator),
				mat.emission_texture.resource_path
				if mat.emission_texture else "",
				mat.normal_texture.resource_path
				if mat.normal_texture else "",
				str(mat.transparency),
				str(mat.alpha_scissor_threshold),
				str(mat.cull_mode), str(mat.shading_mode),
				str(mat.texture_filter), str(mat.uv1_scale),
				str(mat.uv1_offset), str(mat.diffuse_mode),
				str(mat.specular_mode)])
		if not groups.has(key):
			groups[key] = {"mat": mat.duplicate(),
					"rough": mat.roughness,
					"metal": mat.metallic,
					"verts": PackedVector3Array(),
					"normals": PackedVector3Array(),
					"tangents": PackedFloat32Array(),
					"uvs": PackedVector2Array(),
					"colors": PackedColorArray(),
					"idx": PackedInt32Array()}
			order.append(key)
		var g: Dictionary = groups[key]
		g["rough"] = maxf(float(g["rough"]), mat.roughness)
		g["metal"] = minf(float(g["metal"]), mat.metallic)
		var verts: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
		var normals: Variant = arrays[Mesh.ARRAY_NORMAL]
		var uvs: Variant = arrays[Mesh.ARRAY_TEX_UV]
		var colors: Variant = arrays[Mesh.ARRAY_COLOR]
		var index: Variant = arrays[Mesh.ARRAY_INDEX]
		var tangents: Variant = arrays[Mesh.ARRAY_TANGENT]
		var gverts: PackedVector3Array = g["verts"]
		var gnormals: PackedVector3Array = g["normals"]
		var guvs: PackedVector2Array = g["uvs"]
		var gcolors: PackedColorArray = g["colors"]
		var gidx: PackedInt32Array = g["idx"]
		var gtangents: PackedFloat32Array = g["tangents"]
		var base_i := gverts.size()
		for i in verts.size():
			gverts.append(verts[i])
			gnormals.append(normals[i] if normals != null
					else Vector3.UP)
			guvs.append(uvs[i] if uvs != null else Vector2.ZERO)
			gcolors.append(colors[i] if colors != null
					else Color.WHITE)
			if tangents != null:
				for k in 4:
					gtangents.append(tangents[i * 4 + k])
		if index != null:
			for ix: int in index:
				gidx.append(base_i + ix)
		else:
			for i in verts.size():
				gidx.append(base_i + i)
		g["verts"] = gverts
		g["normals"] = gnormals
		g["tangents"] = gtangents
		g["uvs"] = guvs
		g["colors"] = gcolors
		g["idx"] = gidx
	if order.size() >= old.get_surface_count():
		return null
	var merged := ArrayMesh.new()
	for key: String in order:
		var g: Dictionary = groups[key]
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = g["verts"]
		arrays[Mesh.ARRAY_NORMAL] = g["normals"]
		if want_tangent == 1:
			arrays[Mesh.ARRAY_TANGENT] = g["tangents"]
		arrays[Mesh.ARRAY_TEX_UV] = g["uvs"]
		arrays[Mesh.ARRAY_COLOR] = g["colors"]
		arrays[Mesh.ARRAY_INDEX] = g["idx"]
		merged.add_surface_from_arrays(
				Mesh.PRIMITIVE_TRIANGLES, arrays)
		var gmat := g["mat"] as BaseMaterial3D
		gmat.roughness = float(g["rough"])
		gmat.metallic = float(g["metal"])
		merged.surface_set_material(
				merged.get_surface_count() - 1, gmat)
	return merged


static func _colour_near(a: Color, b: Color) -> bool:
	return absf(a.r - b.r) < 0.01 and absf(a.g - b.g) < 0.01 \
			and absf(a.b - b.b) < 0.01 and absf(a.a - b.a) < 0.01


## Any authored shadow caster in a placement subtree (COL
## proxies excluded; they are collision, not visuals).
func _casts_shadow(node: Node) -> bool:
	if node is MeshInstance3D \
			and not String(node.name).begins_with("COL") \
			and (node as MeshInstance3D).cast_shadow \
			!= GeometryInstance3D.SHADOW_CASTING_SETTING_OFF:
		return true
	for c in node.get_children():
		if _casts_shadow(c):
			return true
	return false


## Exact custom_aabb for per-instance/chunk merged statics
## (merge_by_material/merge_static_chunk leave it empty). Local
## mesh AABB is exact: geometry bakes in this node's space and
## nothing displaces it. MultiMesh chunks set theirs in
## _merge_repeated; ground already carries one.
func _exact_custom_aabb(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		var nm := String(mi.name)
		if mi.mesh != null and mi.custom_aabb.size == Vector3.ZERO \
				and (nm.begins_with("MergedStatic_") \
				or nm.begins_with("ShadowProxy_") \
				or nm.begins_with("ChunkStatic_") \
				or nm.begins_with("ChunkShadow_")):
			mi.custom_aabb = mi.mesh.get_aabb()
	for c in node.get_children():
		_exact_custom_aabb(c)


## Visual AABB of a subtree in town space (root transform applied;
## GLB-internal node transforms accumulated). COL proxies excluded.
func _subtree_aabb(node: Node, accum: Transform3D) -> AABB:
	var out := AABB()
	var first := true
	var stack: Array = [[node, accum]]
	while not stack.is_empty():
		var item: Array = stack.pop_back()
		var n: Node = item[0]
		var xf: Transform3D = item[1]
		if n != node and n is Node3D:
			xf = xf * (n as Node3D).transform
		if n is MeshInstance3D and (n as MeshInstance3D).mesh \
				and not String(n.name).begins_with("COL"):
			var g: AABB = xf * (n as MeshInstance3D).get_aabb()
			out = g if first else out.merge(g)
			first = false
		for c in n.get_children():
			stack.append([c, xf])
	return out


## Walk-through guard: a tall placement whose GLB shipped no COL /
## -colonly collision gets a shrunk AABB box body (audit found
## west_aldenmere_vista). Low dressing stays collision-free.
func _ensure_collision(root: Node3D, lod0: Node3D, aabb: AABB) -> void:
	if aabb.size.y < 0.8:
		return
	var stack: Array[Node] = [lod0]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CollisionShape3D and (n as CollisionShape3D).shape:
			return
		stack.append_array(n.get_children())
	var body := StaticBody3D.new()
	body.name = "FallbackCollision"
	var cs := CollisionShape3D.new()
	var shape := BoxShape3D.new()
	shape.size = Vector3(aabb.size.x * 0.8, minf(aabb.size.y, 3.0),
			aabb.size.z * 0.8)
	cs.shape = shape
	body.add_child(cs)
	root.add_child(body)
	# AABB is town-space; root may rotate/scale: counter it so the
	# box lands on the footprint (yaw-only placements).
	body.global_transform = Transform3D(Basis.IDENTITY,
			Vector3(aabb.get_center().x, shape.size.y * 0.5,
			aabb.get_center().z))
	print("BRIARFORD_MODELS fallback_collision=", root.name)


func _register_occluders() -> void:
	for rec: Dictionary in _placements:
		var aabb: AABB = rec["aabb"]
		if aabb.size.y < 2.0:
			continue # fences/crates/table never hide Elyra
		var id := String((rec["root"] as Node3D).name)
		var res := occlusion.register({"id": id, "aabb": aabb,
				"faded_alpha": 0.22})
		if bool(res["ok"]):
			_occ_entries[id] = rec


## Test/capture seam; default target is the ElyraProto sibling.
func set_occlusion_target(node: Node3D) -> void:
	_occ_target = node


## Provisional figure height for the occlusion aim point
## (0.75H head/torso read, OcclusionFade.target_point); matches
## the current 2.07 m cell / 349 px figure. Retune with EF9.
const OCC_TARGET_FIGURE_H_M := 1.88


func _process(delta: float) -> void:
	if _occ_entries.is_empty():
		return
	_occ_accum += delta
	if _occ_accum < 0.05:
		return
	var step := _occ_accum
	_occ_accum = 0.0
	var target := _occ_target
	if target == null and get_parent() != null:
		target = get_parent().get_node_or_null("ElyraProto") as Node3D
	var cam := get_viewport().get_camera_3d() if is_inside_tree() else null
	if target == null or cam == null:
		return
	tick_occlusion(cam.global_position, target.global_position, step)


## One roof/occluder fade tick (CAST8-06): camera->Elyra segment
## pierce fades tall town placements, recovery restores them.
## Split from _process so headless tests drive the exact town
## path without a viewport camera. Returns changed ids.
func tick_occlusion(camera_pos: Vector3, target_feet: Vector3,
		delta: float) -> Array[String]:
	var changed := occlusion.update(camera_pos,
			OcclusionFade.target_point(target_feet,
					OCC_TARGET_FIGURE_H_M), delta)
	occlusion_faded_count = 0
	for id: String in _occ_entries:
		if occlusion.is_fading(id):
			occlusion_faded_count += 1
	for id in changed:
		_apply_occlusion_alpha(_occ_entries[id], occlusion.alpha_of(id))
	return changed


func _apply_occlusion_alpha(rec: Dictionary, alpha: float) -> void:
	var slots: Array = rec["mm_slots"]
	if not slots.is_empty():
		if alpha < 0.999 and not bool(rec["swapped"]):
			rec["swapped"] = true
			for entry: Array in slots:
				# Park the chunk instance underground; the
				# transparent original shows in its place.
				(entry[0] as MultiMeshInstance3D).multimesh \
					.set_instance_transform(int(entry[1]),
					Transform3D(Basis.from_scale(
					Vector3.ONE * 0.001), Vector3(0, -100, 0)))
			_set_visuals(rec["lod0"], true, alpha, rec)
		elif alpha >= 0.999 and bool(rec["swapped"]):
			rec["swapped"] = false
			for entry: Array in slots:
				(entry[0] as MultiMeshInstance3D).multimesh \
					.set_instance_transform(int(entry[1]), entry[2])
			_set_visuals(rec["lod0"], false, 1.0, rec)
		elif bool(rec["swapped"]):
			_set_visuals(rec["lod0"], true, alpha, rec)
	else:
		# Unique placement: merged meshes sit under root; hidden
		# originals (merged_hidden meta) stay hidden.
		_set_visuals(rec["root"], true, alpha, rec, true)


func _set_visuals(node: Node, show: bool, alpha: float,
		rec: Dictionary, skip_hidden: bool = false) -> void:
	if node is GeometryInstance3D:
		var gi := node as GeometryInstance3D
		if skip_hidden and gi.has_meta("merged_hidden"):
			pass
		else:
			if gi is MeshInstance3D:
				gi.visible = show
				_set_mesh_alpha(gi as MeshInstance3D, alpha)
			if alpha < 0.999:
				# shadow_off holds [gi, cast] pairs: has(gi) never
				# matched, so repeats appended pairs capturing the
				# already-OFF state and restore never re-enabled
				# shadows (cycle2 fix).
				var tracked := false
				for pair: Array in rec["shadow_off"]:
					if pair[0] == gi:
						tracked = true
						break
				if not tracked:
					(rec["shadow_off"] as Array).append(
							[gi, gi.cast_shadow])
				gi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			else:
				for pair: Array in rec["shadow_off"]:
					if pair[0] == gi:
						gi.cast_shadow = pair[1]
	for c in node.get_children():
		_set_visuals(c, show, alpha, rec, skip_hidden)


## GeometryInstance3D.transparency is unsupported in the
## Compatibility renderer (verified: solid cottage at alpha 0.22
## under Xvfb), so fade via duplicated per-instance materials:
## albedo alpha + TRANSPARENCY_ALPHA, original override restored
## at alpha 1. Duplicates cached in node meta (occ_mats).
func _set_mesh_alpha(mi: MeshInstance3D, alpha: float) -> void:
	if mi.mesh == null:
		return
	if alpha >= 0.999:
		if mi.has_meta("occ_mats"):
			var saved: Array = mi.get_meta("occ_mats")
			for i in saved.size():
				mi.set_surface_override_material(i, saved[i][0])
			mi.remove_meta("occ_mats")
		return
	if not mi.has_meta("occ_mats"):
		var saved: Array = []
		for i in mi.mesh.get_surface_count():
			var orig := mi.get_surface_override_material(i)
			var src: Material = orig if orig != null \
					else mi.mesh.surface_get_material(i)
			var dup: BaseMaterial3D = null
			if src is BaseMaterial3D:
				dup = (src as BaseMaterial3D).duplicate()
				dup.transparency = \
					BaseMaterial3D.TRANSPARENCY_ALPHA
				mi.set_surface_override_material(i, dup)
			saved.append([orig, dup])
		mi.set_meta("occ_mats", saved)
	for pair: Array in mi.get_meta("occ_mats"):
		if pair[1] != null:
			var m := pair[1] as BaseMaterial3D
			var c := m.albedo_color
			c.a = alpha
			m.albedo_color = c
