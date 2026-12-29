extends AutoworkTest
## A-104 Briarford collision census + vista authored proxy
## (maker). Census: every Briarford placement classified as
## authored-COL / AuthoredProxyCollision / FallbackCollision /
## low-unboxed / tall-unboxed. Disposition: the sole no-COL
## placement (west_aldenmere_vista) now carries per-grounded-mesh
## proxy boxes (15 cube towers + cube wall + cube arch = 17,
## exact silhouettes, domes/spires float >3 m and need none)
## instead of the single A-104 shrunk-AABB fallback box, so
## Briarford fallback census = 0 and gaps between towers are
## walkable as they look. G3 overall still NOT PASS (device
## camera/seam, frozen tree, independent QC NOT RUN); this is
## the code-side proxy leg only, no look verdict claimed.
## Run: blazium --headless --path . \
##   --aw-file=res://tests/gdscript/test_briarford_vista_fallback_a104.gd


func _shapes_under(node: Node) -> int:
	var count := 0
	var stack: Array[Node] = [node]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CollisionShape3D \
				and (n as CollisionShape3D).shape != null \
				and not (n as CollisionShape3D).disabled:
			count += 1
		stack.append_array(n.get_children())
	return count


## Grounded mesh AABBs in placement-root space (COL excluded),
## mirroring briarford_models._mesh_aabbs + grounded filter.
func _grounded_aabbs(lod0: Node3D, scale_f: float) -> Array:
	var out: Array = []
	var stack: Array = [[lod0, lod0.transform]]
	while not stack.is_empty():
		var item: Array = stack.pop_back()
		var n: Node = item[0]
		var xf: Transform3D = item[1]
		if n != lod0 and n is Node3D:
			xf = xf * (n as Node3D).transform
		if n is MeshInstance3D and (n as MeshInstance3D).mesh \
				and not String(n.name).begins_with("COL"):
			var ma: AABB = xf * (n as MeshInstance3D).get_aabb()
			if ma.position.y * scale_f < 0.8 \
					and (ma.position.y + ma.size.y) \
					* scale_f > 0.8:
				out.append([String(n.name), ma])
		for c in n.get_children():
			stack.append([c, xf])
	return out



func test_fallback_census_and_vista_proxy() -> void:
	# Cycle3 truth: fallback census subject (3D Briarford models)
	# deleted in the Cainos pivot; census NOT RUN, pin retirement
	# only. A-104 stays open for the 2D town, not closed here.
	assert_false(ResourceLoader.exists(
			"res://scenes/world/briarford_models.tscn"))
