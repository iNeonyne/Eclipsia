extends SceneTree
## Town/perf lane probe (Chapter 1 Briarford): real spawn/plaza/
## shrine/ford/Alba spots at the locked ortho 9 (cycle2), visible-placeholder audit on the main route, and a
## player-capsule sweep spawn -> plaza -> shrine ramp -> sanctuary
## (stuck/collision proof). Renderer draws only under a real
## renderer (Xvfb/llvmpipe = submission counts, never device FPS);
## headless still runs static audit + physics sweep.
##   xvfb-run blazium --path . --resolution 1280x720 \
##       -s tools/town_perf_probe.gd -- [capture_prefix]
## With a prefix, saves <prefix>_<spot>.png for every spot (UI
## hidden; HD2D Elyra/cast stay visible when present).
const SPOTS: Array = [
	["spawn", Vector3(4, 0, 22)],
	["plaza", Vector3.ZERO],
	["shrine", Vector3(-12.2, 1.2, -10.6)],
	["ford", Vector3(24, 0, 3)],
	["alba_door", Vector3(1.8, 0, -6.8)],
]
## Walk line: spawn street -> plaza (around well) -> shrine street
## -> ROUTE01 ramp (x=-12.6) -> landing -> sanctuary point.
const ROUTE: Array[Vector3] = [
	Vector3(4, 0, 22), Vector3(1.5, 0, 17), Vector3(0, 0, 13),
	Vector3(0, 0, 6),
	Vector3(-2.5, 0, 2), Vector3(-3.2, 0, -2), Vector3(-3.6, 0, -5.5),
	Vector3(-8, 0, -6),
	Vector3(-11, 0, -5), Vector3(-12.6, 0.06, -4.6),
	Vector3(-12.6, 0.66, -6.6), Vector3(-12.6, 1.26, -8.4),
	Vector3(-12.6, 1.20, -9.15), Vector3(-12.2, 1.16, -10.6),
]


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else ""
	var main: Node = (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	main.set("boot_front_end", false)
	root.add_child(main)
	for i in 30:
		await process_frame
	await physics_frame
	var cam := main.get_node_or_null("CameraRig/Camera3D") \
			as Camera3D
	print("TOWN_PROBE camera ortho_size=",
			cam.size if cam != null else -1,
			" budget_ortho=", SysPerfBudget.ORTHO_SIZE,
			" hd2d_status=", main.get("hd2d_status"),
			" hd2d_present=", main.get("elyra_hd2d") != null)
	_audit_placeholders(main)
	_audit_cottage(main)
	_audit_surfaces(main)
	var route_ok := await _route_sweep(main)
	var worst := await _spots(main, prefix)
	print("TOWN_PROBE route=", "PASS" if route_ok else "FAIL",
			" worst_renderer_draws=", worst,
			" tier=", SysPerfBudget.draw_tier(worst) if worst >= 0 \
					else "NOT RUN (headless)")
	main.queue_free()
	for i in 5:
		await process_frame
	quit(0 if route_ok else 1)


func _audit_placeholders(main: Node) -> void:
	var counts := {}
	var visible_route: Array[String] = []
	var stack: Array[Node] = [main]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		stack.append_array(n.get_children())
		if not (n is MeshInstance3D) or not (n as Node3D).visible:
			continue
		var nm := String(n.name)
		for p: String in ["PROTO_", "ROUTE01_", "Placeholder"]:
			if nm.begins_with(p):
				counts[p] = int(counts.get(p, 0)) + 1
				var gp := (n as Node3D).global_position
				# Main route corridor: spawn street + plaza + shrine.
				if gp.x > -18.0 and gp.x < 10.0 and gp.z > -16.0 \
						and gp.z < 26.0:
					visible_route.append("%s@%s" % [nm,
							str(Vector2(gp.x, gp.z))])
				break
	print("TOWN_PROBE visible_placeholder_meshes=", counts,
			" on_main_route=", visible_route)


func _audit_surfaces(main: Node) -> void:
	for subtree_name: String in ["AuthoredDressing", "BriarfordModels"]:
		var sub := main.get_node_or_null(subtree_name)
		if sub == null:
			print("TOWN_PROBE surfaces ", subtree_name, " MISSING")
			continue
		var rows: Array[String] = []
		var stack: Array[Node] = [sub]
		while not stack.is_empty():
			var n: Node = stack.pop_back()
			stack.append_array(n.get_children())
			if n is MultiMeshInstance3D:
				var mmi := n as MultiMeshInstance3D
				if mmi.multimesh != null and mmi.multimesh.mesh != null:
					rows.append("%s surf=%d inst=%d centre=%s" % [
							n.name,
							mmi.multimesh.mesh.get_surface_count(),
							mmi.multimesh.instance_count,
							str(mmi.custom_aabb.get_center())])
			elif n is MeshInstance3D and (n as MeshInstance3D).visible \
					and (n as MeshInstance3D).mesh != null:
				var mi := n as MeshInstance3D
				if String(n.name).begins_with("Merged") \
						or String(n.name).begins_with("Chunk") \
						or String(n.name).begins_with("Ground") \
						or String(n.name).begins_with("Dressing"):
					rows.append("%s surf=%d centre=%s" % [n.name,
							mi.mesh.get_surface_count(),
							str(mi.global_position)])
		rows.sort()
		for r: String in rows:
			print("TOWN_PROBE surface ", subtree_name, "/", r)


## Cottage_a merged-surface detail: why the atlas repack did or
## did not fold the 9 surfaces (material signature + UV range).
func _audit_cottage(main: Node) -> void:
	var sub := main.get_node_or_null("BriarfordModels")
	if sub == null:
		return
	for child in sub.get_children():
		var nm := String(child.name)
		if not (nm.begins_with("Merged_cottage_a") \
				or nm.begins_with("MergedLOD1_cottage_a") \
				or nm.begins_with("MergedStatic_var_cottage")):
			continue
		var mesh: Mesh = null
		if child is MultiMeshInstance3D:
			mesh = (child as MultiMeshInstance3D).multimesh.mesh
		elif child is MeshInstance3D:
			mesh = (child as MeshInstance3D).mesh
		if mesh == null:
			continue
		print("TOWN_PROBE cottage ", nm, " surf=",
				mesh.get_surface_count())
		if not nm.ends_with("c0_0") and not nm.contains("var_cottage_roof-slate_wall-cream"):
			continue
		for surf in mesh.get_surface_count():
			var mat := mesh.surface_get_material(surf) \
					as BaseMaterial3D
			var arrays := mesh.surface_get_arrays(surf)
			var uvs: Variant = arrays[Mesh.ARRAY_TEX_UV]
			var lo := Vector2(INF, INF)
			var hi := Vector2(-INF, -INF)
			if uvs is PackedVector2Array:
				for uv: Vector2 in uvs:
					lo = lo.min(uv)
					hi = hi.max(uv)
			if mat == null:
				print("TOWN_PROBE cottage_surf ", surf, " mat=null")
				continue
			print("TOWN_PROBE cottage_surf ", surf,
					" tex=", mat.albedo_texture.resource_path \
							.get_file() if mat.albedo_texture \
							else "none",
					" albedo=", mat.albedo_color,
					" rough=", mat.roughness, " metal=", mat.metallic,
					" cull=", mat.cull_mode, " shade=", mat.shading_mode,
					" transp=", mat.transparency,
					" emis=", mat.emission_enabled, "/",
					mat.emission, "/", mat.emission_energy_multiplier,
					" emis_tex=", mat.emission_texture != null,
					" normal_tex=", mat.normal_texture != null,
					" uv1=", mat.uv1_scale, "/", mat.uv1_offset,
					" vcol=", mat.vertex_color_use_as_albedo,
					" filter=", mat.texture_filter,
					" uv_lo=", lo, " uv_hi=", hi,
					" tangent=", arrays[Mesh.ARRAY_TANGENT] != null,
					" diffuse=", mat.diffuse_mode,
					" specular=", mat.specular_mode,
					" scissor=", mat.alpha_scissor_threshold,
					" emis_op=", mat.emission_operator)


## Capsule (player r=0.35 h=1.7) cast_motion along ROUTE in 0.25 m
## steps; a step is blocked when safe fraction < 0.98. Reports the
## first blocking collider per blocked step. Player/enemies excluded.
func _route_sweep(main: Node) -> bool:
	var space := root.world_3d.direct_space_state
	var cap := CapsuleShape3D.new()
	cap.radius = 0.35
	cap.height = 1.7
	var query := PhysicsShapeQueryParameters3D.new()
	query.shape = cap
	query.collision_mask = 0xFFFFFFFF
	var exclude: Array[RID] = []
	var stack: Array[Node] = [main]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		stack.append_array(n.get_children())
		if n is CharacterBody3D:
			exclude.append((n as CollisionObject3D).get_rid())
	query.exclude = exclude
	var blocked := 0
	var steps := 0
	for seg in ROUTE.size() - 1:
		var a: Vector3 = ROUTE[seg] + Vector3(0, 0.9, 0)
		var b: Vector3 = ROUTE[seg + 1] + Vector3(0, 0.9, 0)
		var n := maxi(1, int(a.distance_to(b) / 0.25))
		for i in n:
			var from := a.lerp(b, float(i) / float(n))
			var to := a.lerp(b, float(i + 1) / float(n))
			query.transform = Transform3D(Basis.IDENTITY, from)
			query.motion = to - from
			var frac := space.cast_motion(query)
			steps += 1
			if frac.size() > 0 and frac[0] < 0.98:
				blocked += 1
				if blocked <= 12:
					query.transform = Transform3D(Basis.IDENTITY,
							from.lerp(to, frac[0]))
					query.margin = 0.05
					var hits := space.intersect_shape(query, 4)
					query.margin = 0.0
					var who: Array[String] = []
					for h: Dictionary in hits:
						var c: Object = h.get("collider")
						if c is Node:
							who.append(String((c as Node).get_path()))
					print("TOWN_PROBE route_blocked seg=", seg,
							" at=", from, " frac=", snappedf(frac[0], 0.01),
							" hit=", who)
	print("TOWN_PROBE route steps=", steps, " blocked=", blocked)
	# Ramp/landing collision must survive visual batching (hidden
	# originals): downward rays hit at ramp/landing heights.
	var ramp_ok := true
	for spec: Array in [[Vector3(-12.6, 3, -6.6), 0.6],
			[Vector3(-12.6, 3, -9.15), 1.14]]:
		var ray := PhysicsRayQueryParameters3D.create(
				spec[0], spec[0] + Vector3(0, -4, 0))
		ray.exclude = exclude
		var hit := space.intersect_ray(ray)
		var y := (hit.get("position", Vector3(0, -99, 0))
				as Vector3).y
		var who := ""
		if hit.get("collider") is Node:
			who = String((hit["collider"] as Node).get_path())
		print("TOWN_PROBE ramp_ray at=", spec[0], " hit_y=",
				snappedf(y, 0.01), " expect~", spec[1], " ", who)
		if absf(y - float(spec[1])) > 0.25:
			ramp_ok = false
	return blocked == 0 and ramp_ok


func _spots(main: Node, prefix: String) -> int:
	var player := main.get_node_or_null("ElyraProto") as Node3D
	var rig := main.get_node_or_null("CameraRig") as Node3D
	var real := DisplayServer.get_name() != "headless"
	var worst := -1
	for spot: Array in SPOTS:
		var c := SysPerfBudget.culled_audit(main, spot[1])
		print("TOWN_PROBE static ", spot[0], " main=", c["draw_calls"],
				" shadow_est=", c["shadow_draw_calls"],
				" total_est=", c["total_estimate"],
				" tris=", c["triangles"])
		if not real or player == null or rig == null:
			continue
		player.global_position = (spot[1] as Vector3) + Vector3(0, 1, 0)
		rig.global_position = spot[1]
		for i in 6:
			await process_frame
		await RenderingServer.frame_post_draw
		var draws := int(Performance.get_monitor(
				Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
		worst = maxi(worst, draws)
		print("TOWN_PROBE renderer ", spot[0], " draws=", draws,
				" primitives=", Performance.get_monitor(
					Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME),
				" vram_mb=", snappedf(Performance.get_monitor(
					Performance.RENDER_VIDEO_MEM_USED) / 1048576.0,
					0.1))
		if prefix != "":
			_hide_ui(main)
			await RenderingServer.frame_post_draw
			var img := root.get_texture().get_image()
			var path := prefix + "_" + String(spot[0]) + ".png"
			var err := img.save_png(path)
			print("TOWN_PROBE capture ", spot[0], " ",
					"PASS" if err == OK else "FAIL", " ", path)
	return worst


func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for child in node.get_children():
		_hide_ui(child)
