class_name SysPerfBudget
extends RefCounted
## Headless perf/QA budget validator + camera truth for visibility
## ranges. Static scene audit: counts draw calls (mesh surfaces x
## instances), triangles, lights (shadow-casting split), particles,
## nodes — compares against SysBalance.PERF_BUDGETS. No rendering
## needed, so it runs in Autowork/CI. Estimates, not GPU truth:
## device FPS is NOT RUN here and still needs the POCO playtest gate.
##
## Use: var r := SysPerfBudget.audit(root) # {ok, counts, over[]}
##      print(SysPerfBudget.format_report(r))
##
## Draw budget — SINGLE source in code, mirroring the authoritative
## table in ~/workspace/workflows/BOUNDARIES.md (audit order 1,
## 2026-12-28): worst view, incl. shadow/UI/VFX. Superseded and
## never a budget: 150-as-design, 180, 200/350, 500. Other files
## reference these constants; they do not restate the numbers.
const DRAW_DESIGN := 120 ## <= this: design target met
const DRAW_REVIEW := 150 ## > this: review tier (probe exits 1)
const DRAW_SHIP_BLOCK := 300 ## > this: ship-block


## Tier for a worst-view draw total: "design" (<=120),
## "over-design" (121-150, target missed, review not triggered),
## "review" (151-300), "ship-block" (>300).
static func draw_tier(draws: int) -> String:
	if draws > DRAW_SHIP_BLOCK:
		return "ship-block"
	if draws > DRAW_REVIEW:
		return "review"
	if draws > DRAW_DESIGN:
		return "over-design"
	return "design"

## Locked iso camera (main_3d CAMERA_* + scenes/main.tscn rig):
## ortho size 9 (lock 2026-12-28, was 12), pitch -35.264, yaw 45,
## camera offset from Elyra (17.3205,17.3205,17.3205) = 30 m.
## Visibility ranges in Godot are CAMERA distance to the instance
## AABB, not distance from Elyra: anything at Elyra is already
## 30 m out, the far edge of the 16x9 m view is ~37 m, the near
## edge ~23 m. Ranges below are unchanged from the ortho-12
## rebase (conservative at 9: they still cover the whole view,
## tightening them is a separate pop-in-risk change). Ranges are
## rebased on that (audit order3: old 18 m HQ LOD0 end culled Elyra
## always; 35/40 m LOD0 ends swapped most of the view to LOD1;
## 60-110 m ends kept the whole town resident in the shadow pass).
## Fade stays DISABLED everywhere (transparent fade = overdraw);
## begin/end margins give the AABB shell a small hysteresis band.
const CAMERA_OFFSET := Vector3(17.3205, 17.3205, 17.3205)
const CAMERA_DISTANCE := 30.0
const CAMERA_PITCH_DEG := -35.264
const CAMERA_YAW_DEG := 45.0
const ORTHO_SIZE := 9.0 ## must match main_3d CAMERA_ORTHO_SIZE + main.tscn
const VIEW_ASPECT := 16.0 / 9.0 ## design viewport 1280x720
const RANGE_MARGIN := 2.0
const LOD0_END := 42.0 ## LOD0 across the whole view + margin
const LOD1_END := 58.0 ## LOD1 to ~19 m past the far view edge
const PROP_END := 50.0 ## no-LOD props/dressing/ground tiles
const ACTOR_END := 48.0 ## NPCs/enemies (in view at <=39 m)
const PLAYER_LOD0_END := 38.0 ## Elyra at 30 m: HQ always in band
const PLAYER_LOD1_END := 54.0
const SHADOW_MAX_DISTANCE := 50.0 ## directional shadow reach
const CHUNK_CELL := 20.0 ## spatial chunk edge for merged static
## PERF-03 shadow caster classes: casters below these sizes submit
## a shadow draw for a sub-readable shadow at the locked iso view
## (9 m ortho height); flat ground-height casters only add acne.
const SHADOW_MIN_CASTER_SIZE := 0.35 ## max AABB dimension, metres
const SHADOW_FLAT_CASTER_HEIGHT := 0.35 ## PERF-06 was 0.12: steps/
## ramps/slabs under this height cast acne, not readable shadow
const SHADOW_SMALL_CASTER_HEIGHT := 1.45 ## PERF-06: shadow-only
## prop/dressing casters at or below actor waist height (crates,
## fences, route markers, tables, grass/bush dressing) stop
## casting; buildings/trees/stalls/lamps/banners/well keep theirs


static func camera_basis() -> Basis:
	return Basis.from_euler(Vector3(deg_to_rad(CAMERA_PITCH_DEG),
			deg_to_rad(CAMERA_YAW_DEG), 0.0))


static func cell_of(pos: Vector3) -> Vector2i:
	return Vector2i(floori(pos.x / CHUNK_CELL),
			floori(pos.z / CHUNK_CELL))


static var _tri_cache: Dictionary = {} # mesh instance id -> [WeakRef, tris]
## WeakRef guard: a freed mesh's instance id can be reused by a
## different mesh; id alone would return the dead mesh's count.


static func mesh_triangles(mesh: Mesh) -> int:
	if mesh == null:
		return 0
	var key := mesh.get_instance_id()
	if _tri_cache.has(key):
		var entry: Array = _tri_cache[key]
		if (entry[0] as WeakRef).get_ref() == mesh:
			return int(entry[1])
		_tri_cache.erase(key)
	var tris := 0
	for s in mesh.get_surface_count():
		if mesh is ArrayMesh:
			var am := mesh as ArrayMesh
			var idx_len: int = am.surface_get_array_index_len(s)
			tris += (idx_len if idx_len > 0
					else am.surface_get_array_len(s)) / 3
		else: # PrimitiveMesh: no array-len API
			var arrays := mesh.surface_get_arrays(s)
			var idx: Variant = arrays[Mesh.ARRAY_INDEX]
			var verts: Variant = arrays[Mesh.ARRAY_VERTEX]
			tris += ((idx as PackedInt32Array).size()
					if idx is PackedInt32Array
					else (verts as PackedVector3Array).size()) / 3
	_tri_cache[key] = [weakref(mesh), tris]
	return tris


static func audit(root: Node, budgets: Dictionary = {}) -> Dictionary:
	var counts := {"draw_calls": 0, "triangles": 0, "lights": 0,
		"shadow_lights": 0, "particles": 0, "nodes": 0,
		"mesh_instances": 0, "shadow_draw_calls": 0}
	if root != null:
		_walk(root, counts)
	return evaluate(counts, budgets)


static func _hidden(node: Node) -> bool:
	if node is Node3D:
		return not (node as Node3D).visible
	if node is CanvasLayer:
		return not (node as CanvasLayer).visible
	if node is CanvasItem: # Node2D/Control/Sprite2D subtrees too
		return not (node as CanvasItem).visible
	return false


static func _walk(node: Node, counts: Dictionary) -> void:
	counts["nodes"] = int(counts["nodes"]) + 1
	if _hidden(node):
		return # hidden subtree submits nothing (greybox duplicates)
	var surfaces := 0
	var tris := 0
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh != null:
			surfaces = maxi(mi.mesh.get_surface_count(), 1)
			tris = mesh_triangles(mi.mesh)
	elif node is MultiMeshInstance3D:
		var mmi := node as MultiMeshInstance3D
		if mmi.multimesh != null and mmi.multimesh.mesh != null:
			surfaces = maxi(mmi.multimesh.mesh.get_surface_count(), 1)
			tris = mesh_triangles(mmi.multimesh.mesh) \
					* mmi.multimesh.instance_count
	elif node is Sprite3D or node is Label3D:
		surfaces = 1
		tris = 2
	elif node is Light3D:
		counts["lights"] = int(counts["lights"]) + 1
		if (node as Light3D).shadow_enabled:
			counts["shadow_lights"] = int(counts["shadow_lights"]) + 1
	elif node is GPUParticles3D:
		counts["particles"] = int(counts["particles"]) \
				+ (node as GPUParticles3D).amount
		surfaces = 1
	elif node is CPUParticles3D:
		counts["particles"] = int(counts["particles"]) \
				+ (node as CPUParticles3D).amount
		surfaces = 1
	if surfaces > 0:
		var gi := node as GeometryInstance3D
		var shadows_only := gi != null and gi.cast_shadow == \
				GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
		if not (node is GPUParticles3D or node is CPUParticles3D):
			counts["mesh_instances"] = \
					int(counts["mesh_instances"]) + 1
		if not shadows_only:
			counts["draw_calls"] = int(counts["draw_calls"]) + surfaces
			counts["triangles"] = int(counts["triangles"]) + tris
		if gi != null and gi.cast_shadow \
				!= GeometryInstance3D.SHADOW_CASTING_SETTING_OFF:
			counts["shadow_draw_calls"] = \
					int(counts["shadow_draw_calls"]) + surfaces
	for child: Node in node.get_children():
		_walk(child, counts)


## Pure check, usable on synthetic counts in tests/CI.
static func evaluate(counts: Dictionary,
		budgets: Dictionary = {}) -> Dictionary:
	var b: Dictionary = SysBalance.PERF_BUDGETS.duplicate()
	for k: String in budgets:
		b[k] = budgets[k]
	var over: Array[String] = []
	for k: String in b:
		if counts.has(k) and int(counts[k]) > int(b[k]):
			over.append("%s %d>%d" % [k, int(counts[k]), int(b[k])])
	# "ok" = design tier for draws (default budget is DRAW_DESIGN
	# via SysBalance.PERF_BUDGETS); draw_tier names how far over.
	# Tier is a worst-view judgement: audit() all-resident counts
	# are inventory, so their over[]/tier is not a budget verdict.
	return {"ok": over.is_empty(), "counts": counts,
		"budgets": b, "over": over,
		"draw_tier": draw_tier(int(counts.get("draw_calls", 0)))}


static func format_report(r: Dictionary) -> String:
	var lines: Array[String] = ["PERF BUDGET %s" % ("PASS" if r["ok"] else "FAIL")]
	var counts: Dictionary = r["counts"]
	var budgets: Dictionary = r["budgets"]
	for k: String in budgets:
		lines.append("  %-15s %8d / %8d" % [k, int(counts.get(k, 0)),
			int(budgets[k])])
	for o: String in r["over"]:
		lines.append("  OVER: " + o)
	if r.has("draw_tier"):
		lines.append("  draw_tier %s (design<=%d review>%d ship-block>%d)"
				% [r["draw_tier"], DRAW_DESIGN, DRAW_REVIEW,
				DRAW_SHIP_BLOCK])
	return "\n".join(lines)


## Honest static worst-view estimate for the locked iso camera at
## focus + CAMERA_OFFSET: ortho frustum test on each instance AABB
## (sphere approx, so an upper bound), visibility-range test at
## true camera distance with margins, shadow-pass estimate for
## casters inside SHADOW_MAX_DISTANCE, per-top-subtree breakdown.
## MultiMesh triangles count only instances in view when the chunk
## meta (chunk_origins, set by RegionModels.merge_visuals) exists;
## without it every instance is charged. Still an estimate: the
## renderer probe in tools/perf_worst_view.gd is the submitted
## truth (main + shadow + UI decomposed by toggling).
static func culled_audit(root: Node, focus: Vector3) -> Dictionary:
	var counts := {"draw_calls": 0, "triangles": 0,
		"mesh_instances": 0, "culled_instances": 0,
		"shadow_draw_calls": 0, "shadow_triangles": 0,
		"focus": focus, "camera_pos": focus + CAMERA_OFFSET,
		"by_subtree": {}}
	if root != null:
		for child: Node in root.get_children():
			_walk_culled(child, counts, Transform3D.IDENTITY,
					String(child.name))
		# Root itself may be a geometry instance in synthetic tests.
		if root is GeometryInstance3D:
			_walk_culled(root, counts, Transform3D.IDENTITY,
					String(root.name), true)
	counts["total_estimate"] = int(counts["draw_calls"]) \
			+ int(counts["shadow_draw_calls"])
	# Static main+shadow only (no UI/VFX): a lower bound on the
	# BOUNDARIES worst-view total, tiered the same way. "ok" is
	# the design tier, not merely under the review threshold.
	counts["draw_tier"] = draw_tier(int(counts["total_estimate"]))
	counts["ok"] = int(counts["total_estimate"]) <= DRAW_DESIGN
	return counts


static func _in_frustum(centre: Vector3, radius: float,
		cam_pos: Vector3, expand: float = 0.0) -> bool:
	var local := camera_basis().transposed() * (centre - cam_pos)
	var half_w := ORTHO_SIZE * VIEW_ASPECT * 0.5 + expand
	var half_h := ORTHO_SIZE * 0.5 + expand
	return absf(local.x) <= half_w + radius \
			and absf(local.y) <= half_h + radius \
			and -local.z >= -radius and -local.z <= 90.0 + radius


static func _range_passes(gi: GeometryInstance3D, centre: Vector3,
		radius: float, cam_pos: Vector3) -> bool:
	var dist := cam_pos.distance_to(centre)
	if gi.visibility_range_end > 0.0 and dist - radius \
			- gi.visibility_range_end_margin \
			> gi.visibility_range_end:
		return false
	if gi.visibility_range_begin > 0.0 and dist + radius \
			+ gi.visibility_range_begin_margin \
			< gi.visibility_range_begin:
		return false
	return true


## AABB-exact frustum overlap (8 corners in camera space) and
## range test (closest point for end, farthest corner for begin):
## sphere approx over-counted chunked groups badly.
static func _aabb_in_frustum(aabb: AABB, cam_pos: Vector3,
		expand: float = 0.0) -> bool:
	var basis_t := camera_basis().transposed()
	var lo := Vector3(INF, INF, INF)
	var hi := Vector3(-INF, -INF, -INF)
	for i in 8:
		var corner := aabb.position + Vector3(
				aabb.size.x if i & 1 else 0.0,
				aabb.size.y if i & 2 else 0.0,
				aabb.size.z if i & 4 else 0.0)
		var local := basis_t * (corner - cam_pos)
		lo = lo.min(local)
		hi = hi.max(local)
	var half_w := ORTHO_SIZE * VIEW_ASPECT * 0.5 + expand
	var half_h := ORTHO_SIZE * 0.5 + expand
	return hi.x >= -half_w and lo.x <= half_w \
			and hi.y >= -half_h and lo.y <= half_h \
			and -lo.z >= 0.0 and -hi.z <= 90.0


static func _aabb_range_passes(gi: GeometryInstance3D, aabb: AABB,
		cam_pos: Vector3) -> bool:
	# Godot measures visibility range to the AABB centre
	# (cycle5 capture-verified), margins widen the shell.
	var dist := cam_pos.distance_to(aabb.get_center())
	if gi.visibility_range_end > 0.0 and dist \
			- gi.visibility_range_end_margin \
			> gi.visibility_range_end:
		return false
	if gi.visibility_range_begin > 0.0 and dist \
			+ gi.visibility_range_begin_margin \
			< gi.visibility_range_begin:
		return false
	return true


static func _walk_culled(node: Node, counts: Dictionary,
		accum: Transform3D, subtree: String,
		self_only: bool = false) -> void:
	if _hidden(node):
		return
	# Accumulate transforms: global_position is stale off-tree /
	# before the first frame (autowork), which audits at origin.
	var here := accum
	if node is Node3D:
		here = accum * (node as Node3D).transform
	var gi := node as GeometryInstance3D
	if gi != null and (node is MeshInstance3D \
			or node is MultiMeshInstance3D or node is Sprite3D \
			or node is Label3D or node is GPUParticles3D \
			or node is CPUParticles3D):
		_count_culled(node, gi, here, counts, subtree)
	if self_only:
		return
	for child: Node in node.get_children():
		_walk_culled(child, counts, here, subtree)


static func _count_culled(node: Node, gi: GeometryInstance3D,
		here: Transform3D, counts: Dictionary, subtree: String) -> void:
	var cam_pos: Vector3 = counts["camera_pos"]
	var aabb := AABB(here.origin, Vector3.ZERO)
	if node is MultiMeshInstance3D \
			and (node as MultiMeshInstance3D).custom_aabb.size \
			!= Vector3.ZERO:
		aabb = here * (node as MultiMeshInstance3D).custom_aabb
	elif gi.get_aabb().size != Vector3.ZERO:
		aabb = here * gi.get_aabb()
	var centre := aabb.get_center()
	var radius := aabb.size.length() * 0.5
	var surfaces := 1
	var tris := 2
	var instances := 1
	if node is MeshInstance3D:
		var mesh := (node as MeshInstance3D).mesh
		if mesh != null:
			surfaces = maxi(mesh.get_surface_count(), 1)
			tris = mesh_triangles(mesh)
	elif node is MultiMeshInstance3D:
		var mm := (node as MultiMeshInstance3D).multimesh
		if mm != null and mm.mesh != null:
			surfaces = maxi(mm.mesh.get_surface_count(), 1)
			instances = mm.instance_count
			tris = mesh_triangles(mm.mesh) * instances
			if node.has_meta("chunk_origins"):
				var origins: PackedVector3Array = \
						node.get_meta("chunk_origins")
				var mesh_r := mm.mesh.get_aabb().size.length() * 0.5
				var seen := 0
				for o: Vector3 in origins:
					var w := here * o
					if _in_frustum(w, mesh_r, cam_pos) \
							and _range_passes(gi, w, mesh_r, cam_pos):
						seen += 1
				tris = mesh_triangles(mm.mesh) * seen
	elif node is GPUParticles3D or node is CPUParticles3D:
		tris = 0 # particle tris unknown statically; draw charged
	var range_ok := _aabb_range_passes(gi, aabb, cam_pos)
	var shadows_only := gi.cast_shadow == \
			GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	var main_ok := range_ok and not shadows_only \
			and _aabb_in_frustum(aabb, cam_pos)
	# Shadow frustum is wider than the view (casters whose shadows
	# fall in view); expand generously, cap by shadow reach.
	var shadow_ok := range_ok and gi.cast_shadow \
			!= GeometryInstance3D.SHADOW_CASTING_SETTING_OFF \
			and cam_pos.distance_to(cam_pos.clamp(aabb.position,
				aabb.position + aabb.size)) \
			<= SHADOW_MAX_DISTANCE \
			and _aabb_in_frustum(aabb, cam_pos, 18.0)
	if not main_ok and not shadow_ok:
		counts["culled_instances"] = \
				int(counts["culled_instances"]) + 1
		return
	var cat := subtree
	for prefix: String in ["ChunkStatic", "MergedLOD1", "Merged_",
			"MergedStatic", "Dressing_", "GroundPatch"]:
		if String(node.name).begins_with(prefix):
			cat = subtree + "/" + prefix
			break
	var by: Dictionary = counts["by_subtree"]
	if not by.has(cat):
		by[cat] = {"draw_calls": 0, "shadow_draw_calls": 0,
				"triangles": 0}
	if main_ok:
		counts["mesh_instances"] = int(counts["mesh_instances"]) + 1
		counts["draw_calls"] = int(counts["draw_calls"]) + surfaces
		counts["triangles"] = int(counts["triangles"]) + tris
		by[cat]["draw_calls"] = \
				int(by[cat]["draw_calls"]) + surfaces
		by[cat]["triangles"] = \
				int(by[cat]["triangles"]) + tris
	if shadow_ok:
		counts["shadow_draw_calls"] = \
				int(counts["shadow_draw_calls"]) + surfaces
		counts["shadow_triangles"] = \
				int(counts["shadow_triangles"]) + tris
		by[cat]["shadow_draw_calls"] = \
				int(by[cat]["shadow_draw_calls"]) + surfaces


## PERF-03 + PERF-06: turn shadow casting off for classes whose
## shadow is not readable at the locked iso view — Label3D/
## Sprite3D/particles (signs and VFX casting is pure waste), flat
## slab geometry, props under SHADOW_MIN_CASTER_SIZE, and
## (PERF-06) small-prop/dressing casters at or below
## SHADOW_SMALL_CASTER_HEIGHT. The small-height rule applies to
## SHADOWS_ONLY proxies/chunks and MultiMesh groups (per-instance
## height from the source mesh), never to authored cast-ON
## MeshInstances, so actors and hero props keep their shadows;
## tall SHADOWS_ONLY proxies (buildings/trees) are untouched.
## Authored dressing already casts nothing (measured PERF-06);
## the height rule keeps future dressing honest. Returns how
## many casters were turned off. Call once after the world is
## composed; later-streamed subtrees keep their authored setting
## (their builders already opt small props out).
static func apply_shadow_caster_policy(root: Node) -> int:
	if root == null:
		return 0
	var turned_off := 0
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		stack.append_array(node.get_children())
		var gi := node as GeometryInstance3D
		if gi == null or gi.cast_shadow \
				== GeometryInstance3D.SHADOW_CASTING_SETTING_OFF:
			continue
		var shadows_only := gi.cast_shadow \
				== GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
		var off := gi is Label3D or gi is Sprite3D \
				or gi is GPUParticles3D or gi is CPUParticles3D
		if not off:
			var size := _caster_size(gi)
			# Flat slabs (steps/ramps/treads) cast acne at any
			# elevation; a wide roof slab still casts readably.
			var flat_slab := size.y < SHADOW_FLAT_CASTER_HEIGHT \
					and maxf(size.x, size.z) < 4.0 \
					and not (gi is MultiMeshInstance3D)
			# Small props/dressing: shadow-only chunks/proxies
			# and MultiMesh groups at/below waist height.
			var small_prop := size.y > 0.0 \
					and size.y <= SHADOW_SMALL_CASTER_HEIGHT \
					and (shadows_only
						or gi is MultiMeshInstance3D)
			off = size.length() > 0.0 and (flat_slab or small_prop
					or (not shadows_only
						and maxf(size.x, maxf(size.y, size.z))
						< SHADOW_MIN_CASTER_SIZE))
		if off:
			if shadows_only:
				# Cast OFF would promote a shadows-only proxy
				# into the main pass (+draw, untextured). Range-
				# cull it instead: culled from shadow AND main,
				# and occlusion fade cannot resurrect it.
				gi.visibility_range_begin = 0.0
				gi.visibility_range_end = 0.01
				gi.visibility_range_end_margin = 0.0
			else:
				gi.cast_shadow = \
						GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			turned_off += 1
	return turned_off


## World-ish AABB size of one caster. MultiMesh uses the source
## mesh size (per-instance scale is not readable cheaply; merged
## MultiMesh geometry is large, small-prop MultiMesh opts out).
static func _caster_size(gi: GeometryInstance3D) -> Vector3:
	if gi is MultiMeshInstance3D:
		var mm := (gi as MultiMeshInstance3D).multimesh
		if mm != null and mm.mesh != null:
			return mm.mesh.get_aabb().size
		return Vector3.ZERO
	var aabb := gi.get_aabb()
	if aabb.size == Vector3.ZERO:
		return Vector3.ZERO
	if gi.is_inside_tree():
		return aabb.size * gi.global_transform.basis \
				.get_scale().abs()
	return aabb.size


