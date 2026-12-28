extends SceneTree
## Town clipping/occlusion audit (lane A): per-placement collision
## presence, visual AABB, sunk/floating, pairwise interpenetration.
## Usage: blazium --headless --path . -s tools/audit_town_clipping.gd
func _initialize() -> void:
	var packed: PackedScene = load("res://scenes/world/briarford_models.tscn")
	var town: Node = packed.instantiate()
	root.add_child(town)
	for i in 30:
		await process_frame
	var rows: Array = []
	for child in town.get_children():
		if child.name in ["Ground", "GroundCollision", "Sun", "Camera3D"] \
				or String(child.name).begins_with("Merged"):
			continue
		var bodies := 0
		var shapes := 0
		var aabb := AABB()
		var first := true
		var stack: Array[Node] = [child]
		while not stack.is_empty():
			var n: Node = stack.pop_back()
			if n is StaticBody3D:
				bodies += 1
			if n is CollisionShape3D and (n as CollisionShape3D).shape:
				shapes += 1
			if n is MeshInstance3D and (n as MeshInstance3D).mesh:
				var mi := n as MeshInstance3D
				# LOD1 duplicates LOD0 footprint; count LOD0 subtree only
				# via name check on ancestors is complex: use y-size max.
				var g: AABB = mi.global_transform * mi.get_aabb()
				if first:
					aabb = g
					first = false
				else:
					aabb = aabb.merge(g)
			stack.append_array(n.get_children())
		rows.append({"name": String(child.name),
			"pos": (child as Node3D).position, "bodies": bodies,
			"shapes": shapes, "aabb": aabb})
	var no_col: Array = []
	var sunk: Array = []
	for r in rows:
		var a: AABB = r["aabb"]
		if int(r["shapes"]) == 0 and a.size.y > 0.8:
			no_col.append("%s @%s h=%.1f" % [r["name"], r["pos"], a.size.y])
		if a.position.y < -0.35:
			sunk.append("%s @%s miny=%.2f" % [r["name"], r["pos"], a.position.y])
	print("AUDIT placements=", rows.size())
	var seen := {}
	for r in rows:
		if not seen.has(r["name"]):
			seen[r["name"]] = true
			var a: AABB = r["aabb"]
			print("  SIZE ", r["name"], " @", r["pos"], " size=", a.size, " centre=", a.get_center())
	print("AUDIT no_collision_tall=", no_col.size())
	for s in no_col:
		print("  NOCOL ", s)
	print("AUDIT sunk=", sunk.size())
	for s in sunk:
		print("  SUNK ", s)
	# Pairwise interpenetration: XZ overlap area with Y overlap,
	# shrunk 0.25 m each side so mere touching/fence joins pass.
	var hits: Array = []
	for i in rows.size():
		for j in range(i + 1, rows.size()):
			var a: AABB = (rows[i]["aabb"] as AABB).grow(-0.25)
			var b: AABB = (rows[j]["aabb"] as AABB).grow(-0.25)
			if a.size.x <= 0 or b.size.x <= 0:
				continue
			var inter := a.intersection(b)
			if inter.size.x > 0.3 and inter.size.z > 0.3 \
					and inter.size.y > 0.5:
				hits.append([inter.size.x * inter.size.z,
					"%s @%s  X  %s @%s  overlapXZ=%.1fx%.1f" % [
					rows[i]["name"], rows[i]["pos"],
					rows[j]["name"], rows[j]["pos"],
					inter.size.x, inter.size.z]])
	hits.sort_custom(func(x, y): return x[0] > y[0])
	print("AUDIT interpenetrating_pairs=", hits.size())
	for h in hits.slice(0, 40):
		print("  OVERLAP ", h[1])
	quit(0)
