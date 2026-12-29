class_name RegionModels
extends Node3D
## One streamed region of candidate registry models (WORLD/LEVEL lane).
## Data: data/model_catalog.json (tools/sync_model_catalog.py from
## studio/MODEL-REGISTRY.md). Placement is a deterministic plan
## (plan_region, pure + testable): plaza + cross streets kept clear,
## buildings ring the plaza facing in, props/veg scatter seeded,
## ground tiles pave the plaza. Every catalog "placed" entry for the
## region appears exactly once; LOD1 pairs swap by visibility range
## and never duplicate collision. Standalone scene = playable chunk;
## ModelStreaming instances it budgeted and strips Sun/Camera.

const CATALOG_PATH := "res://data/model_catalog.json"
# Camera-distance ranges, rebased on the 30 m camera offset
# (SysPerfBudget camera truth): LOD0 covers the whole view,
# LOD1/props end just past the far view edge, fade OFF.
const LOD0_END := SysPerfBudget.LOD0_END
const LOD1_END := SysPerfBudget.LOD1_END
const PROP_END := SysPerfBudget.PROP_END
const REGION_RADIUS := 74.0
const GROUND_TINTS := {
	"west_ch1": Color(0.42, 0.48, 0.38), "ch2": Color(0.55, 0.53, 0.48),
	"ch3": Color(0.45, 0.44, 0.36), "ch9": Color(0.50, 0.50, 0.46),
	"south": Color(0.62, 0.52, 0.38), "east": Color(0.48, 0.44, 0.42),
	"north": Color(0.78, 0.82, 0.86), "center": Color(0.52, 0.48, 0.50),
	"crossgame": Color(0.40, 0.42, 0.44),
}
const VEG_WORDS: Array[String] = ["veg", "tree", "bush", "grass", "flower",
	"reeds", "wheat", "ivy", "pine", "canopy", "thicket", "herb", "garden",
	"bloom", "forest", "shade"]
const BUILDING_WORDS: Array[String] = ["house", "hall", "tower", "gate",
	"church", "inn", "cottage", "farmhouse", "barn", "shrine", "arena",
	"wall", "bridge", "tent", "hostel", "annex", "plaza", "dome",
	"fortress", "shell", "ruin", "entrance", "room", "corridor", "vault",
	"market", "waystation", "post", "shelter", "treehouse", "wagon",
	"aqueduct", "colonnade", "stair", "steps", "palisade", "cordon",
	"arch", "beacon", "dock", "jetty", "crater", "garden", "kitchen",
	"camp", "store", "smithy", "forge", "liftgate", "pass", "wall_gate"]

@export var region_id := "west_ch1"
var budgeted := false ## streaming sets this before add_child
var state_flags: Dictionary = {} ## quest flags for state-alternate swaps
var placed_count := 0
var col_converted := 0
var fallback_collision := 0 ## tall no-COL placements on single AABB box (G3 debt)
var authored_proxy_collision := 0 ## no-COL placements on per-mesh proxies (G3)
var merged_instances := 0 ## ground tiles folded into MultiMesh
var merged_groups := 0 ## MultiMesh draw calls replacing them
var _ground_queue: Array[Dictionary] = []
var _ground_total := 0
var _ground_flushed := false
var _queue: Array[Dictionary] = []
var _placed_roots: Array[Dictionary] = [] ## for chunk static merge
var _chunk_merged := false
var _catalog_by_id: Dictionary = {}

static var _catalog_cache: Array = []


static func catalog() -> Array:
	if _catalog_cache.is_empty():
		var f := FileAccess.open(CATALOG_PATH, FileAccess.READ)
		if f != null:
			var parsed: Variant = JSON.parse_string(f.get_as_text())
			if parsed is Dictionary:
				_catalog_cache = (parsed as Dictionary).get("entries", [])
	return _catalog_cache


static func classify(entry: Dictionary) -> String:
	var id := String(entry.get("id", ""))
	if "_ground_" in id or id.begins_with("ground_"):
		return "ground"
	for w in VEG_WORDS:
		if w in id:
			return "veg"
	var fp: Array = entry.get("footprint", [4, 4, 4])
	if maxf(float(fp[0]), float(fp[2])) >= 7.5:
		return "building"
	for w in BUILDING_WORDS:
		if w in id:
			return "building"
	return "prop"


## Pure deterministic layout. Returns [{id,path,lod1,pos,yaw,scale,kind}].
static func plan_region(rid: String) -> Array[Dictionary]:
	var by_kind := {"building": [], "prop": [], "veg": [], "ground": []}
	var paths := {}
	for e in catalog():
		paths[String(e.get("id", ""))] = String(e.get("path", ""))
	for e in catalog():
		if String(e.get("region", "")) == rid \
				and String(e.get("disposition", "")) == "placed":
			by_kind[classify(e)].append(e)
	var rng := RandomNumberGenerator.new()
	rng.seed = hash(rid)
	var plan: Array[Dictionary] = []
	var taken: Array = [] # [Vector2, radius]
	# Ground tiles pave the plaza disc, tile type per quadrant.
	var tiles: Array = by_kind["ground"]
	if not tiles.is_empty():
		var step := 4.5
		var n := int(17.0 / step)
		for gx in range(-n, n + 1):
			for gz in range(-n, n + 1):
				var p := Vector2(gx, gz) * step
				if p.length() > 17.0:
					continue
				# Sector+ring so every tile type in the region paves
				# part of the plaza (no catalogued tile left unplaced).
				var sector := int((atan2(p.y, p.x) + PI) / TAU * 8.0)
				var ring := 1 if p.length() > 9.0 else 0
				var t: Dictionary = tiles[(sector + ring * 3) % tiles.size()]
				plan.append(_item(t, paths, Vector3(p.x, 0.02, p.y),
						0.0, 1.12, "ground"))
	# Buildings: largest first onto rings, facing the plaza.
	var buildings: Array = by_kind["building"]
	buildings.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		return _radius(a) > _radius(b))
	for e in buildings:
		var r := _radius(e)
		var pos := _find_slot(rng, taken, r, 27.0, 64.0, true)
		taken.append([pos, r])
		var yaw := rad_to_deg(atan2(-pos.x, -pos.y))
		plan.append(_item(e, paths, Vector3(pos.x, 0, pos.y), yaw,
				0.7 if r > 4.5 else 0.85, "building"))
	for kind in ["prop", "veg"]:
		for e in by_kind[kind]:
			var r := clampf(_radius(e), 0.8, 4.0)
			var lo := 13.0 if kind == "prop" else 18.0
			var pos := _find_slot(rng, taken, r, lo, REGION_RADIUS - 4.0,
					kind == "prop")
			taken.append([pos, r])
			plan.append(_item(e, paths, Vector3(pos.x, 0, pos.y),
					rng.randf_range(0.0, 360.0), 1.0, kind))
	return plan


static func _radius(e: Dictionary) -> float:
	var fp: Array = e.get("footprint", [4, 4, 4])
	return clampf(maxf(float(fp[0]), float(fp[2])) * 0.36, 1.2, 6.5)


static func _item(e: Dictionary, paths: Dictionary, pos: Vector3,
		yaw: float, scale_f: float, kind: String) -> Dictionary:
	return {"id": String(e.get("id", "")), "path": String(e.get("path", "")),
		"lod1": String(paths.get(String(e.get("lod1", "")), "")),
		"pos": pos, "yaw": yaw, "scale": scale_f, "kind": kind}


static func _find_slot(rng: RandomNumberGenerator, taken: Array,
		radius: float, lo: float, hi: float, keep_streets: bool) -> Vector2:
	var best := Vector2(hi, 0)
	var best_score := -1.0
	for attempt in 90:
		var a := rng.randf_range(0.0, TAU)
		var d := rng.randf_range(lo, hi)
		var p := Vector2(cos(a), sin(a)) * d
		if keep_streets and (absf(p.x) < 6.5 or absf(p.y) < 6.5):
			continue # cross streets stay walkable
		var clear := 999.0
		for t in taken:
			clear = minf(clear, p.distance_to(t[0]) - float(t[1]) - radius)
		if clear > 0.5:
			return p
		if clear > best_score:
			best_score = clear
			best = p
	return best


var _built := false


func _ready() -> void:
	if _built:
		return # once-only (off-tree tests re-enter the tree)
	_built = true
	_ground()
	_sign()
	_queue = plan_region(region_id)
	for item in _queue:
		if String(item["kind"]) == "ground":
			_ground_total += 1
	if not budgeted:
		build_step(100000)
	print("REGION_MODELS ", region_id, " placed=", placed_count,
			" queued=", _queue.size(), " col=", col_converted,
			" merged=", merged_instances, "->", merged_groups)


func build_step(budget: int) -> int:
	var done := 0
	while done < budget and not _queue.is_empty():
		var item: Dictionary = _queue.pop_front()
		if String(item["kind"]) == "ground":
			_ground_queue.append(item) # merged below, not instanced
		else:
			_place(item)
		done += 1
	if not _ground_flushed and (_queue.is_empty()
			or _ground_queue.size() >= _ground_total):
		_flush_ground_merge()
	if _queue.is_empty():
		_flush_chunk_merge()
		RegionAuthoring.apply_state_swaps(self, state_flags)
	return _queue.size()


## Repeated plaza ground tiles -> one MultiMesh per tile type
## (was one GLB instance + draw calls per tile). Region ground
## body already collides; tiles are visual only here.
func _flush_ground_merge() -> void:
	_ground_flushed = true
	var by_id := {}
	for item in _ground_queue:
		var id := String(item["id"])
		if not by_id.has(id):
			by_id[id] = {"path": String(item["path"]),
					"transforms": []}
		var basis := Basis(Vector3.UP,
				deg_to_rad(float(item["yaw"]))) \
				.scaled(Vector3.ONE * float(item["scale"]))
		(by_id[id]["transforms"] as Array).append(
				Transform3D(basis, item["pos"]))
	for id: String in by_id:
		var sample := _instance(String(by_id[id]["path"]), false)
		if sample == null:
			push_warning("RegionModels: merge sample failed " + id)
			continue
		var transforms: Array = by_id[id]["transforms"]
		merged_groups += merge_visuals(self, "Merged_" + id,
				sample, transforms, PROP_END, 0.0, false)
		merged_instances += transforms.size()
		placed_count += transforms.size()
		sample.free()
	_ground_queue.clear()


## Fold N placements of one visual into MultiMeshInstance3D(s),
## spatially chunked by SysPerfBudget.CHUNK_CELL and merged by
## material first (audit order3): the sample's submeshes bake into
## one ArrayMesh, one surface per material (flat colours fold to
## one vertex-colour surface), then one MultiMesh per chunk cell
## per LOD band. A town-spanning MultiMesh is never frustum/range
## culled and submits every instance's triangles; a chunk is.
## Chunk meta carries the original transform indices + origins so
## occlusion swap-out (briarford_models) and the static audit can
## address single instances. LOD1 bands (vis_begin > 0) never cast
## shadows (LOD0 chunk already does; double shadow draws before).
## Returns MultiMesh draw groups made. Caller hides originals.
static func merge_visuals(parent: Node, group_name: String,
		sample: Node3D, transforms: Array,
		vis_end: float, vis_begin: float = 0.0,
		cast_shadow: bool = true,
		cell_size: float = SysPerfBudget.CHUNK_CELL,
		shadow_only: bool = false) -> int:
	if transforms.is_empty():
		return 0
	var baked := _bake_by_material(sample, Transform3D.IDENTITY)
	if baked.is_empty():
		return 0
	var mesh: ArrayMesh = baked["mesh"]
	if shadow_only:
		mesh = _collapse_to_one_surface(mesh)
	var shadow := GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if shadow_only:
		# LOD1 geometry casts the shadow, LOD0 draws the main
		# pass: shadow primitives drop to LOD1 counts.
		shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	elif cast_shadow and bool(baked["shadow"]) and vis_begin <= 0.0:
		shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	var chunks := {} ## Vector2i -> Array[int] transform indices
	for i in transforms.size():
		var o := (transforms[i] as Transform3D).origin
		var cell := Vector2i(floori(o.x / cell_size),
				floori(o.z / cell_size))
		if not chunks.has(cell):
			chunks[cell] = []
		(chunks[cell] as Array).append(i)
	var mesh_aabb := mesh.get_aabb()
	var made := 0
	for cell: Vector2i in chunks:
		var idxs: Array = chunks[cell]
		var mm := MultiMesh.new()
		mm.transform_format = MultiMesh.TRANSFORM_3D
		mm.mesh = mesh
		mm.instance_count = idxs.size()
		# Exact chunk AABB: instance transform x mesh AABB merged
		# (was origins grown by unscaled mesh radius: scaled/offset
		# instances could pop out early, small ones over-grew and
		# defeated frustum culling).
		var aabb := (transforms[idxs[0]] as Transform3D) * mesh_aabb
		var origins := PackedVector3Array()
		var indices := PackedInt32Array()
		for slot in idxs.size():
			var t: Transform3D = transforms[idxs[slot]]
			mm.set_instance_transform(slot, t)
			aabb = aabb.merge(t * mesh_aabb)
			origins.append(t.origin)
			indices.append(int(idxs[slot]))
		var mmi := MultiMeshInstance3D.new()
		mmi.name = "%s_c%d_%d" % [group_name, cell.x, cell.y]
		mmi.multimesh = mm
		mmi.cast_shadow = shadow
		mmi.custom_aabb = aabb.grow(0.25)
		_apply_range(mmi, vis_begin, vis_end)
		mmi.set_meta("chunk_indices", indices)
		mmi.set_meta("chunk_origins", origins)
		parent.add_child(mmi)
		made += 1
	return made


## Visibility band with margins, fade OFF (shared by every range
## assignment in the perf lane; fade = transparent overdraw).
static func _apply_range(gi: GeometryInstance3D, begin: float,
		end: float) -> void:
	gi.visibility_range_begin = begin
	gi.visibility_range_end = end
	gi.visibility_range_begin_margin = SysPerfBudget.RANGE_MARGIN
	gi.visibility_range_end_margin = SysPerfBudget.RANGE_MARGIN
	gi.visibility_range_fade_mode = \
			GeometryInstance3D.VISIBILITY_RANGE_FADE_DISABLED


## Bake a sample subtree's submeshes into one ArrayMesh, one
## surface per material signature (flat colours -> vertex colour),
## in sample-root space (accum applied). {} if nothing drawable or
## a skinned mesh is present (baking would break the rig; callers
## keep those unmerged). Shared by merge_visuals/merge_by_material
## style paths. Returns {mesh, shadow}.
static func _bake_by_material(sample: Node,
		accum: Transform3D) -> Dictionary:
	var meshes: Array = []
	_collect_meshes(sample, accum, meshes)
	# Single-file buildings embed duplicate *_LOD1 parts beside
	# their LOD0 counterparts (inn/alba/shrine): baking both
	# doubles primitives and z-fights. Skip a _LOD1-suffix part
	# only when its counterpart exists (registry LOD1 files are a
	# single _LOD1 mesh with no counterpart: kept).
	var names := {}
	for entry: Array in meshes:
		names[String((entry[0] as Node).name)] = true
	var filtered: Array = []
	for entry: Array in meshes:
		var nname := String((entry[0] as Node).name)
		if nname.ends_with("_LOD1") \
				and names.has(nname.trim_suffix("_LOD1")):
			continue
		filtered.append(entry)
	meshes = filtered
	var groups := {}
	var order: Array[String] = []
	var shadow := false
	for entry: Array in meshes:
		var mi := entry[0] as MeshInstance3D
		if mi.mesh == null:
			continue
		if mi.skin != null:
			return {}
		if mi.cast_shadow != GeometryInstance3D.SHADOW_CASTING_SETTING_OFF:
			shadow = true
		for surf in mi.mesh.get_surface_count():
			var mat := mi.material_override
			if mat == null:
				mat = mi.get_surface_override_material(surf)
			if mat == null:
				mat = mi.mesh.surface_get_material(surf)
			var bm := mat as BaseMaterial3D
			var flat := bm != null and bm.albedo_texture == null \
					and bm.normal_texture == null \
					and not bm.emission_enabled
			# Textured materials sharing a texture fold too: tint
			# bakes into vertex colours, material albedo goes
			# white (atlas families made this the surface bulk).
			var texfold := bm != null and not flat \
					and bm.albedo_texture != null \
					and bm.normal_texture == null \
					and not bm.emission_enabled
			var sig := _material_signature(mat)
			if flat:
				sig = "flat|" + str(bm.roughness) + "|" \
						+ str(bm.metallic) + "|" \
						+ str(bm.transparency) + "|" + str(bm.cull_mode)
			elif texfold:
				sig = "tex|" + bm.albedo_texture.resource_path \
						+ "|" + str(bm.roughness) + "|" \
						+ str(bm.metallic) + "|" \
						+ str(bm.transparency) + "|" \
						+ str(bm.alpha_scissor_threshold) + "|" \
						+ str(bm.cull_mode) + "|" \
						+ str(bm.texture_filter) + "|" \
						+ str(bm.uv1_scale) + "|" + str(bm.uv1_offset)
			if not groups.has(sig):
				var gmat := mat
				if flat or texfold:
					gmat = bm.duplicate()
					(gmat as BaseMaterial3D).albedo_color = Color.WHITE
					(gmat as BaseMaterial3D).vertex_color_use_as_albedo = true
				groups[sig] = {"mat": gmat, "verts": PackedVector3Array(),
						"normals": PackedVector3Array(),
						"uvs": PackedVector2Array(),
						"colors": PackedColorArray(),
						"idx": PackedInt32Array()}
				order.append(sig)
			_append_surface(groups[sig], mi.mesh, surf, entry[1],
					bm.albedo_color if (flat or texfold)
					else Color.WHITE)
	if order.is_empty():
		return {}
	var merged := ArrayMesh.new()
	for sig: String in order:
		var g: Dictionary = groups[sig]
		if (g["verts"] as PackedVector3Array).is_empty():
			continue
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = g["verts"]
		arrays[Mesh.ARRAY_NORMAL] = g["normals"]
		arrays[Mesh.ARRAY_TEX_UV] = g["uvs"]
		arrays[Mesh.ARRAY_COLOR] = g["colors"]
		arrays[Mesh.ARRAY_INDEX] = g["idx"]
		merged.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
		if g["mat"] != null:
			merged.surface_set_material(
					merged.get_surface_count() - 1, g["mat"])
	if merged.get_surface_count() == 0:
		return {}
	return {"mesh": merged, "shadow": shadow}


static func _collect_meshes(node: Node, accum: Transform3D,
		out: Array) -> void:
	var here := accum
	if node is Node3D:
		here = accum * (node as Node3D).transform
	if node is MeshInstance3D \
			and not node.name.begins_with("COL"):
		out.append([node, here])
	for child in node.get_children():
		_collect_meshes(child, here, out)



## Cycle5 residency: every registry model embeds its own copy of the
## region atlas (e.g. 79 byte-identical south_atlas_512 files, audit
## hash-verified per family). Repoint materials at one shared texture
## per atlas family so copies free; pixels identical, zero quality
## loss. Only *_atlas_512 families (single-hash verified in
## tools/residency_audit.py); prop/tex families differ, untouched.
static var _shared_atlas: Dictionary = {} ## family -> Texture2D
const _TEX_SLOTS: Array[String] = ["albedo_texture",
		"normal_texture", "roughness_texture", "metallic_texture",
		"emission_texture", "ao_texture", "heightmap_texture"]


static func atlas_family(path: String) -> String:
	var base := path.get_file().get_basename()
	var parts := base.split("_")
	for i in parts.size():
		if parts[i] == "atlas" and i > 0 and i + 1 < parts.size() \
				and parts[i + 1] == "512":
			return parts[i - 1] + "_atlas_512"
	return ""


static func share_atlas_textures(node: Node) -> int:
	var replaced := 0
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh != null:
			for i in mi.mesh.get_surface_count():
				var mat := mi.get_surface_override_material(i)
				if mat == null:
					mat = mi.mesh.surface_get_material(i)
				if mat is BaseMaterial3D:
					replaced += _share_material(mat as BaseMaterial3D)
	for child in node.get_children():
		replaced += share_atlas_textures(child)
	return replaced


static func _share_material(mat: BaseMaterial3D) -> int:
	var replaced := 0
	for slot in _TEX_SLOTS:
		var tex := mat.get(slot) as Texture2D
		if tex == null:
			continue
		var family := atlas_family(tex.resource_path)
		if family == "":
			continue
		if not _shared_atlas.has(family):
			_shared_atlas[family] = tex
		elif _shared_atlas[family] != tex:
			mat.set(slot, _shared_atlas[family])
			replaced += 1
	return replaced


## Collapse a baked mesh to ONE surface (materials dropped):
## shadow-depth pass needs geometry only, so a shadow proxy is
## 1 draw instead of one per material surface.
static func _collapse_to_one_surface(mesh: ArrayMesh) -> ArrayMesh:
	var g := {"verts": PackedVector3Array(),
			"normals": PackedVector3Array(),
			"uvs": PackedVector2Array(),
			"colors": PackedColorArray(), "idx": PackedInt32Array()}
	for surf in mesh.get_surface_count():
		_append_surface(g, mesh, surf, Transform3D.IDENTITY,
				Color.WHITE)
	var out := ArrayMesh.new()
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = g["verts"]
	arrays[Mesh.ARRAY_NORMAL] = g["normals"]
	arrays[Mesh.ARRAY_TEX_UV] = g["uvs"]
	arrays[Mesh.ARRAY_COLOR] = g["colors"]
	arrays[Mesh.ARRAY_INDEX] = g["idx"]
	out.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return out


## Cycle5 static merge: fold one placed model's submeshes into a
## single MeshInstance3D with one surface per material (was one draw
## call per part: Alba cottage/inn 34 each). Originals hidden +
## meta-tagged (state swaps must not unhide them); collision bodies
## are separate nodes and stay. LOD1 bands cast no shadow.
## Returns merged surface count.
## shadow_mode: 0 auto, 1 off (LOD0 with LOD1 shadow copy),
## 2 shadows-only (the LOD1 shadow copy itself), 3 main cast off
## + one-surface shadow proxy sibling (unique occluders).
static func merge_by_material(instance: Node3D, parent: Node,
		vis_begin: float, vis_end: float,
		shadow_mode: int = 0) -> int:
	var baked := _bake_by_material(instance,
			instance.transform.affine_inverse())
	if baked.is_empty():
		return 0
	var meshes: Array = []
	_collect_meshes(instance, Transform3D.IDENTITY, meshes)
	for entry: Array in meshes:
		var mi := entry[0] as MeshInstance3D
		mi.visible = false
		mi.set_meta("merged_hidden", true)
	var merged: ArrayMesh = baked["mesh"]
	var mmi := MeshInstance3D.new()
	mmi.name = "MergedStatic_" + instance.name
	mmi.mesh = merged
	mmi.cast_shadow = _shadow_setting(bool(baked["shadow"]),
			vis_begin, 1 if shadow_mode == 3 else shadow_mode)
	_apply_range(mmi, vis_begin, vis_end)
	parent.add_child(mmi)
	if shadow_mode == 3 and bool(baked["shadow"]):
		var proxy := MeshInstance3D.new()
		proxy.name = "ShadowProxy_" + instance.name
		proxy.mesh = _collapse_to_one_surface(merged)
		proxy.cast_shadow = \
				GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
		_apply_range(proxy, 0.0, vis_end)
		parent.add_child(proxy)
		return merged.get_surface_count() + 1
	return merged.get_surface_count()


static func _shadow_setting(wants: bool, vis_begin: float,
		shadow_mode: int) -> GeometryInstance3D.ShadowCastingSetting:
	if shadow_mode == 2:
		# Caller intent: LOD1 originals had cast disabled by
		# _set_visibility, so baked wants=false here.
		return GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	if not wants or shadow_mode == 1:
		return GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	return GeometryInstance3D.SHADOW_CASTING_SETTING_ON \
			if vis_begin <= 0.0 else \
			GeometryInstance3D.SHADOW_CASTING_SETTING_OFF


## Chunk static merge: fold several placed models in one spatial
## cell into ONE MeshInstance3D, one surface per material across
## all of them (audit order3). Items are [node, accum] pairs (LOD
## subtree + placement-root transform); geometry bakes in parent
## coords, originals hide,
## collision bodies stay. NOT for occluders/state-swap placements
## (per-placement identity is lost). Returns surface count.
static func merge_static_chunk(parent: Node, group_name: String,
		roots: Array, vis_begin: float, vis_end: float,
		shadow_mode: int = 0) -> int:
	var groups := {}
	var order: Array[String] = []
	var shadow := false
	for item_v: Variant in roots:
		var item: Array = item_v
		var root := item[0] as Node3D
		var baked := _bake_by_material(root, item[1])
		if baked.is_empty():
			continue
		if bool(baked["shadow"]):
			shadow = true
		var mesh: ArrayMesh = baked["mesh"]
		for surf in mesh.get_surface_count():
			var mat := mesh.surface_get_material(surf)
			var sig := _material_signature(mat) + "|" + str(
					mat is BaseMaterial3D and (mat as BaseMaterial3D)\
					.vertex_color_use_as_albedo)
			if not groups.has(sig):
				groups[sig] = {"mat": mat, "verts": PackedVector3Array(),
						"normals": PackedVector3Array(),
						"uvs": PackedVector2Array(),
						"colors": PackedColorArray(),
						"idx": PackedInt32Array()}
				order.append(sig)
			_append_surface(groups[sig], mesh, surf,
					Transform3D.IDENTITY, Color.WHITE)
		var meshes: Array = []
		_collect_meshes(root, Transform3D.IDENTITY, meshes)
		for entry: Array in meshes:
			var mi := entry[0] as MeshInstance3D
			mi.visible = false
			mi.set_meta("merged_hidden", true)
	if order.is_empty():
		return 0
	var merged := ArrayMesh.new()
	for sig: String in order:
		var g: Dictionary = groups[sig]
		if (g["verts"] as PackedVector3Array).is_empty():
			continue
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = g["verts"]
		arrays[Mesh.ARRAY_NORMAL] = g["normals"]
		arrays[Mesh.ARRAY_TEX_UV] = g["uvs"]
		arrays[Mesh.ARRAY_COLOR] = g["colors"]
		arrays[Mesh.ARRAY_INDEX] = g["idx"]
		merged.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
		if g["mat"] != null:
			merged.surface_set_material(
					merged.get_surface_count() - 1, g["mat"])
	if shadow_mode == 2:
		merged = _collapse_to_one_surface(merged)
	var mmi := MeshInstance3D.new()
	mmi.name = group_name
	mmi.mesh = merged
	mmi.cast_shadow = _shadow_setting(shadow, vis_begin, shadow_mode)
	_apply_range(mmi, vis_begin, vis_end)
	parent.add_child(mmi)
	return merged.get_surface_count()


static func _append_surface(g: Dictionary, mesh: Mesh, surf: int,
		xf: Transform3D, tint: Color) -> void:
	var arrays := mesh.surface_get_arrays(surf)
	var verts: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
	var normals: Variant = arrays[Mesh.ARRAY_NORMAL]
	var uvs: Variant = arrays[Mesh.ARRAY_TEX_UV]
	var colors: Variant = arrays[Mesh.ARRAY_COLOR]
	var index: Variant = arrays[Mesh.ARRAY_INDEX]
	# Packed arrays are values: mutate locals, write back to dict.
	var gverts: PackedVector3Array = g["verts"]
	var gnormals: PackedVector3Array = g["normals"]
	var guvs: PackedVector2Array = g["uvs"]
	var gcolors: PackedColorArray = g["colors"]
	var gidx: PackedInt32Array = g["idx"]
	var base := gverts.size()
	var nbasis := xf.basis.inverse().transposed()
	for i in verts.size():
		gverts.append(xf * verts[i])
		gnormals.append((nbasis * (normals[i] if normals != null
				else Vector3.UP)).normalized())
		guvs.append(uvs[i] if uvs != null else Vector2.ZERO)
		gcolors.append(
				(colors[i] if colors != null else Color.WHITE) * tint)
	if index != null:
		for ix: int in index:
			gidx.append(base + ix)
	else:
		for i in verts.size():
			gidx.append(base + i)
	g["verts"] = gverts
	g["normals"] = gnormals
	g["uvs"] = guvs
	g["colors"] = gcolors
	g["idx"] = gidx


static func _material_signature(mat: Material) -> String:
	if mat == null:
		return "null"
	if not mat is BaseMaterial3D:
		return "id:%d" % mat.get_instance_id()
	var b := mat as BaseMaterial3D
	var tex := func(t: Texture2D) -> String:
		return t.resource_path if t != null else ""
	return "|".join([tex.call(b.albedo_texture), str(b.albedo_color),
			str(b.roughness), str(b.metallic), str(b.transparency),
			str(b.alpha_scissor_threshold), str(b.shading_mode),
			str(b.cull_mode), str(b.texture_filter),
			str(b.emission_enabled), str(b.emission),
			tex.call(b.emission_texture), tex.call(b.normal_texture),
			str(b.uv1_scale), str(b.uv1_offset),
			str(b.vertex_color_use_as_albedo),
			str(b.billboard_mode), str(b.no_depth_test)])


## Quest-state swap entry (integrator/streaming): exactly one of
## base/alternate visible+collidable per RegionAuthoring.STATE_SWAPS.
func set_state_flags(flags: Dictionary) -> Array:
	state_flags = flags.duplicate()
	return RegionAuthoring.apply_state_swaps(self, state_flags)


func is_built() -> bool:
	return _queue.is_empty()


func _ground() -> void:
	var size := REGION_RADIUS * 2.0 + 16.0
	var body := StaticBody3D.new()
	body.name = "GroundCollision"
	var cs := CollisionShape3D.new()
	var shape := BoxShape3D.new()
	shape.size = Vector3(size, 1, size)
	cs.shape = shape
	cs.position = Vector3(0, -0.5, 0)
	body.add_child(cs)
	add_child(body)
	var mi := MeshInstance3D.new()
	mi.name = "Ground"
	var bm := BoxMesh.new()
	bm.size = Vector3(size, 1, size)
	mi.mesh = bm
	mi.position = Vector3(0, -0.51, 0)
	var mat := StandardMaterial3D.new()
	mat.albedo_color = GROUND_TINTS.get(region_id, Color(0.45, 0.48, 0.4))
	mat.roughness = 1.0
	mi.material_override = mat
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)


func _sign() -> void:
	var label := Label3D.new()
	label.name = "RegionSign"
	label.text = region_id.replace("_", " ").to_upper()
	label.font_size = 96
	label.pixel_size = 0.01
	label.position = Vector3(0, 3.2, 20)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	_apply_range(label, 0.0, PROP_END)
	add_child(label)


func _place(item: Dictionary) -> void:
	var root := Node3D.new()
	root.name = String(item["id"])
	root.position = item["pos"]
	root.rotation.y = deg_to_rad(float(item["yaw"]))
	root.scale = Vector3.ONE * float(item["scale"])
	add_child(root)
	var lod1_path := String(item.get("lod1", ""))
	var lod0 := _instance(String(item["path"]), true)
	if lod0 == null:
		push_warning("RegionModels: failed " + String(item["path"]))
		return
	_set_visibility(lod0, 0.0, LOD0_END if lod1_path != "" else PROP_END)
	root.add_child(lod0)
	var lod1_node: Node3D = null
	if lod1_path != "":
		lod1_node = _instance(lod1_path, false) # visuals only
		if lod1_node != null:
			_set_visibility(lod1_node, LOD0_END, LOD1_END)
			root.add_child(lod1_node)
	if String(item["kind"]) in ["building", "prop"]:
		_ensure_collision(root, lod0)
	placed_count += 1
	_placed_roots.append({"id": String(item["id"]), "root": root,
			"lod0": lod0, "lod1": lod1_node,
			"has_lod": lod1_path != ""})


## Chunk static merge (audit order3): placed models fold per
## spatial cell x LOD band, one surface per material per chunk,
## instead of every submesh of every placement drawing resident.
## State-swap placements keep per-placement merge (swap toggles
## their root). Runs once when the build queue drains.
func _flush_chunk_merge() -> void:
	if _chunk_merged:
		return
	_chunk_merged = true
	var swap_ids := {}
	for sw: Dictionary in RegionAuthoring.STATE_SWAPS:
		swap_ids[String(sw["base"])] = true
		swap_ids[String(sw["alternate"])] = true
	var cells := {} ## "x,y,lod" -> Array[[node, accum]]
	for rec: Dictionary in _placed_roots:
		var root := rec["root"] as Node3D
		if swap_ids.has(String(rec["id"])):
			merged_groups += merge_by_material(rec["lod0"], root,
					0.0, LOD0_END if rec["has_lod"] else PROP_END, 3)
			if rec["lod1"] != null:
				merged_groups += merge_by_material(rec["lod1"],
						root, LOD0_END, LOD1_END, 1)
			continue
		var cell := SysPerfBudget.cell_of(root.position)
		var key0 := "%d,%d,%s" % [cell.x, cell.y,
				"0" if rec["has_lod"] else "p"]
		if not cells.has(key0):
			cells[key0] = []
		(cells[key0] as Array).append([rec["lod0"], root.transform])
		if rec["lod1"] != null:
			var key1 := "%d,%d,1" % [cell.x, cell.y]
			if not cells.has(key1):
				cells[key1] = []
			(cells[key1] as Array).append(
					[rec["lod1"], root.transform])
	for key: String in cells:
		var lod1_band := key.ends_with(",1")
		var end := LOD1_END if lod1_band else \
				(LOD0_END if key.ends_with(",0") else PROP_END)
		# LOD1 chunk = shadow copy (range from 0, shadows-only);
		# paired LOD0 chunk casts nothing. But the LOD1 main-pass
		# draw beyond LOD0_END is then missing: add it as a second
		# chunk mesh in the LOD1 band with shadow off.
		if lod1_band:
			merged_groups += merge_static_chunk(self,
					"ChunkShadow_" + key.replace(",", "_"),
					cells[key], 0.0, LOD1_END, 2)
			merged_groups += merge_static_chunk(self,
					"ChunkStatic_" + key.replace(",", "_"),
					cells[key], LOD0_END, LOD1_END, 1)
		else:
			merged_groups += merge_static_chunk(self,
					"ChunkStatic_" + key.replace(",", "_"),
					cells[key], 0.0, end,
					1 if key.ends_with(",0") else 0)
	merged_instances += _placed_roots.size()
	_placed_roots.clear()


func _instance(path: String, with_collision: bool) -> Node3D:
	if not ResourceLoader.exists(path):
		return null
	var scene := load(path) as PackedScene
	if scene == null:
		return null
	var inst := scene.instantiate() as Node3D
	if with_collision:
		_convert_col(inst)
	else:
		_strip_collision(inst)
	_nearest_filter(inst)
	share_atlas_textures(inst)
	if "tree" in path:
		author_tree_palette(inst)
	return inst


func _set_visibility(node: Node, begin: float, end: float) -> void:
	if node is GeometryInstance3D:
		var gi := node as GeometryInstance3D
		_apply_range(gi, begin, end)
		if begin > 0.0: # LOD1 band: LOD0 already casts
			gi.cast_shadow = \
				GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for child in node.get_children():
		_set_visibility(child, begin, end)


func _nearest_filter(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh:
			for i in mi.mesh.get_surface_count():
				var mat := mi.get_surface_override_material(i)
				if mat == null:
					mat = mi.mesh.surface_get_material(i)
				if mat is BaseMaterial3D:
					(mat as BaseMaterial3D).texture_filter = \
						BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	for child in node.get_children():
		_nearest_filter(child)


## COL_* visible proxy mesh -> StaticBody3D trimesh (same rule as
## briarford_models.gd; *-colonly nodes are importer-converted).
func _convert_col(node: Node) -> void:
	for child in node.get_children().duplicate():
		if child is MeshInstance3D and child.name.begins_with("COL") \
				and not child.name.contains("colonly"):
			var mi := child as MeshInstance3D
			var body := StaticBody3D.new()
			body.name = mi.name + "_Body"
			body.transform = mi.transform
			var cs := CollisionShape3D.new()
			cs.shape = mi.mesh.create_trimesh_shape()
			body.add_child(cs)
			node.add_child(body)
			mi.queue_free()
			col_converted += 1
		else:
			_convert_col(child)


func _strip_collision(node: Node) -> void:
	for child in node.get_children().duplicate():
		if child is CollisionObject3D or child is CollisionShape3D:
			child.queue_free()
		elif child is MeshInstance3D and child.name.begins_with("COL"):
			child.queue_free()
		else:
			_strip_collision(child)


## Cycle7 tree palette: imported leaf factors rendered mint-bright
## under sun+ambient (cycle6 capture blob). Deepen/desaturate leaf
## + bark materials toward the dark-fantasy West ramp. Materials
## are shared import resources, so guard with meta (darken once,
## never compound on re-entry); merge grouping is unaffected.
static func author_tree_palette(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh != null:
			for i in mi.mesh.get_surface_count():
				var mat := mi.get_surface_override_material(i)
				if mat == null:
					mat = mi.mesh.surface_get_material(i)
				if mat is StandardMaterial3D \
						and not mat.has_meta("cycle7_palette"):
					var sm := mat as StandardMaterial3D
					var name := sm.resource_name.to_lower()
					if name.begins_with("leaf"):
						var c := sm.albedo_color
						# GROUND-01: lift out of near-black blob,
						# same green family as tufts/grass.
						var deep := Color(c.r * 0.52,
								c.g * 0.68, c.b * 0.54, c.a)
						sm.albedo_color = deep.lerp(
								Color(0.08, 0.17, 0.08), 0.30)
						sm.roughness = 1.0
						sm.set_meta("cycle7_palette", true)
					elif name.begins_with("bark"):
						sm.albedo_color = sm.albedo_color * 0.8
						sm.set_meta("cycle7_palette", true)
	for child in node.get_children():
		author_tree_palette(child)



## Walk-through guard (briarford _ensure_collision parity, G3):
## a building/prop placement whose GLB shipped no COL / -colonly
## collision gets one authored-proxy box per grounded mesh node
## (bottom <0.8 m, top >0.8 m world; mesh-local AABB, height cap
## 3.0 m world) -- exact for cube-built props like
## west_aldenmere_vista, gaps stay walkable. Unsafe shapes (no
## grounded mesh, >32 grounded, floating mass with bottom <2.0 m
## in the capsule band) keep the single shrunk-AABB
## FallbackCollision. Ground tiles/vegetation never reach here.
const PROXY_MAX_SHAPES := 32
const PROXY_GROUND_MAX_Y := 0.8
const PROXY_FLOAT_MIN_Y := 2.0
const PROXY_HEIGHT_CAP := 3.0


## Per-mesh AABBs in lod0 space (COL excluded): [name, aabb].
static func _mesh_aabbs(lod0: Node3D) -> Array:
	var out: Array = []
	var stack: Array = [[lod0, Transform3D.IDENTITY]]
	while not stack.is_empty():
		var item: Array = stack.pop_back()
		var n: Node = item[0]
		var xf: Transform3D = item[1]
		if n != lod0 and n is Node3D:
			xf = xf * (n as Node3D).transform
		if n is MeshInstance3D and (n as MeshInstance3D).mesh \
				and not String(n.name).begins_with("COL"):
			out.append([String(n.name),
					xf * (n as MeshInstance3D).get_aabb()])
		for c in n.get_children():
			stack.append([c, xf])
	return out


func _ensure_collision(root: Node3D, lod0: Node3D) -> void:
	var stack: Array[Node] = [lod0]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CollisionShape3D and (n as CollisionShape3D).shape:
			return
		stack.append_array(n.get_children())
	var aabb := _subtree_aabb(lod0) # local helper: no class cycle
	# Sample AABB is lod0-local; root scale applies, yaw is the
	# body's own rotation so boxes stay footprint-aligned.
	var scale_f := root.scale.x
	if aabb.size.y * scale_f < 0.8:
		return
	var grounded: Array = []
	var unsafe := false
	for pair: Array in _mesh_aabbs(lod0):
		var ma: AABB = pair[1]
		var bottom := ma.position.y * scale_f
		var top := (ma.position.y + ma.size.y) * scale_f
		if top <= PROXY_GROUND_MAX_Y:
			continue
		if bottom < PROXY_GROUND_MAX_Y:
			if ma.size.x > 0.05 and ma.size.z > 0.05:
				grounded.append(pair)
		elif bottom < PROXY_FLOAT_MIN_Y:
			unsafe = true
	if not unsafe and not grounded.is_empty() \
			and grounded.size() <= PROXY_MAX_SHAPES:
		var body := StaticBody3D.new()
		body.name = "AuthoredProxyCollision"
		for pair: Array in grounded:
			var ma: AABB = pair[1]
			var cs := CollisionShape3D.new()
			cs.name = "Proxy_" + String(pair[0]).validate_node_name()
			var shape := BoxShape3D.new()
			shape.size = Vector3(ma.size.x,
					minf(ma.size.y, PROXY_HEIGHT_CAP / scale_f),
					ma.size.z)
			cs.shape = shape
			cs.position = Vector3(ma.get_center().x,
					shape.size.y * 0.5, ma.get_center().z)
			body.add_child(cs)
		root.add_child(body)
		authored_proxy_collision += 1
		return
	var body := StaticBody3D.new()
	body.name = "FallbackCollision"
	var cs := CollisionShape3D.new()
	var shape := BoxShape3D.new()
	shape.size = Vector3(aabb.size.x * 0.8,
			minf(aabb.size.y, PROXY_HEIGHT_CAP / scale_f),
			aabb.size.z * 0.8)
	cs.shape = shape
	body.add_child(cs)
	root.add_child(body)
	body.position = Vector3(aabb.get_center().x,
			shape.size.y * 0.5, aabb.get_center().z)
	fallback_collision += 1

static func _subtree_aabb(sample: Node3D) -> AABB:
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
