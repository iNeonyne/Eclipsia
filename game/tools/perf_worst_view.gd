extends SceneTree
## Worst-view perf probe on real main (audit order3).
##   blazium --headless --path . -s tools/perf_worst_view.gd
##   xvfb-run blazium --path . --resolution 1280x720 \
##       -s tools/perf_worst_view.gd
## Static culled_audit: locked-camera frustum + camera-distance
## visibility ranges + shadow estimate (SysPerfBudget). Under a
## real renderer the Performance monitors give submitted
## draws/primitives per spot, decomposed at plaza into shadow /
## UI / 3D-main by toggling the sun shadow and CanvasLayers, so
## the BOUNDARIES draw budget is judged on the real total and the
## cost owners are named: <=120 design / >150 review / >300
## ship-block (single source: SysPerfBudget.DRAW_*; the old
## PLAYBOOK_DRAW_BUDGET=150 mislabelled the review threshold as
## the budget). Xvfb/llvmpipe numbers are renderer submission
## counts only, never device FPS: POCO proof NOT RUN.
## Exit 1 in review/ship-block tiers (>150); 121-150 prints
## OVER-DESIGN and exits 0 (target missed, review not triggered).
## Static/headless total excludes UI, so it is a lower bound.
## Real spots: spawn marker (4,22), plaza, shrine sanctuary
## (-12.2,-10.6; old "spawn" (-15,-10) was the shrine terrace),
## ford, Alba door.
const SPOTS: Array = [["spawn", Vector3(4, 0, 22)],
		["plaza", Vector3.ZERO],
		["shrine", Vector3(-12.2, 0, -10.6)],
		["ford", Vector3(24, 0, 3)],
		["alba_door", Vector3(1.8, 0, -6.8)]]


func _initialize() -> void:
	var main: Node = (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 10:
		await process_frame
	var all: Dictionary = SysPerfBudget.audit(main)
	# All-resident is inventory, not worst view: over[] vs the
	# design target is not a tier verdict (see static/renderer).
	print("PERF all_resident(not_worst_view) ", all["counts"],
			" over=", all["over"])
	var worst := 0
	for spot: Array in SPOTS:
		var c := SysPerfBudget.culled_audit(main, spot[1])
		worst = maxi(worst, int(c["total_estimate"]))
		print("PERF static ", spot[0], " main=", c["draw_calls"],
				" shadow_est=", c["shadow_draw_calls"],
				" total_est=", c["total_estimate"],
				" tris=", c["triangles"], " culled=",
				c["culled_instances"])
		if String(spot[0]) == "plaza":
			var by: Dictionary = c["by_subtree"]
			var names: Array = by.keys()
			names.sort_custom(func(a: String, b: String) -> bool:
				return int(by[a]["draw_calls"]) \
						+ int(by[a]["shadow_draw_calls"]) \
						> int(by[b]["draw_calls"]) \
						+ int(by[b]["shadow_draw_calls"]))
			for n: String in names:
				if int(by[n]["draw_calls"]) \
						+ int(by[n]["shadow_draw_calls"]) > 0:
					print("PERF static_subtree ", n, " main=",
							by[n]["draw_calls"], " shadow_est=",
							by[n]["shadow_draw_calls"], " tris=",
							by[n]["triangles"])
	print("PERF static_worst_total_est=", worst,
			" draw_tier=", SysPerfBudget.draw_tier(worst),
			" design<=", SysPerfBudget.DRAW_DESIGN,
			" review>", SysPerfBudget.DRAW_REVIEW,
			" ship_block>", SysPerfBudget.DRAW_SHIP_BLOCK)
	var renderer_worst := await _renderer_probe(main)
	var judged := renderer_worst if renderer_worst >= 0 else worst
	var tier := SysPerfBudget.draw_tier(judged)
	var verdict := "PASS" if tier == "design" else (
			"OVER-DESIGN" if tier == "over-design" else "FAIL")
	print("PERF verdict worst=", judged, " draw_tier=", tier,
			" ", verdict,
			" source=", "renderer" if renderer_worst >= 0 \
					else "static(headless,excl.UI)")
	main.queue_free()
	for i in 5:
		await process_frame
	quit(0 if judged <= SysPerfBudget.DRAW_REVIEW else 1)


func _sample() -> Dictionary:
	return {"draws": int(Performance.get_monitor(
				Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)),
			"primitives": int(Performance.get_monitor(
				Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)),
			"objects": int(Performance.get_monitor(
				Performance.RENDER_TOTAL_OBJECTS_IN_FRAME))}


func _settle() -> Dictionary:
	for i in 3:
		await process_frame
	await RenderingServer.frame_post_draw
	return _sample()


## Real submitted draws/primitives per spot. Headless dummy
## renderer reports 0 -> NOT RUN, honestly. Returns worst draws
## or -1 when no real renderer.
func _renderer_probe(main: Node) -> int:
	if DisplayServer.get_name() == "headless":
		print("PERF renderer NOT RUN (headless dummy renderer)")
		return -1
	print("PERF renderer adapter=", RenderingServer
			.get_video_adapter_name(), " display=",
			DisplayServer.get_name(), " viewport=",
			root.get_visible_rect().size)
	var front_end: Node = main.get("front_end")
	if front_end != null:
		front_end.emit_signal("new_game_requested", 0)
	for i in 10:
		await process_frame
	var dialogue: Node = main.get("dialogue")
	if dialogue != null and bool(dialogue.call("is_active")):
		dialogue.call("_finish", false)
	var player: Node3D = main.get("player")
	var rig := main.get_node_or_null("CameraRig") as Node3D
	var camera := main.get_node_or_null(
			"CameraRig/Camera3D") as Camera3D
	if player == null or rig == null:
		print("PERF renderer NOT RUN (no player/rig)")
		return -1
	var worst := 0
	for spot: Array in SPOTS:
		player.global_position = (spot[1] as Vector3) + Vector3(0, 1, 0)
		rig.global_position = spot[1]
		var m := await _settle()
		worst = maxi(worst, int(m["draws"]))
		print("PERF renderer ", spot[0], " draws=", m["draws"],
				" primitives=", m["primitives"], " objects=",
				m["objects"], " cam_dist=", snappedf(
					camera.global_position.distance_to(
						player.global_position), 0.1)
					if camera != null else -1,
				" vram_mb=", snappedf(Performance.get_monitor(
					Performance.RENDER_VIDEO_MEM_USED) / 1048576.0, 0.1))
		if String(spot[0]) == "plaza":
			await _decompose(main, m)
	_report_elyra_lod(player, camera)
	return worst


## Plaza decomposition: total = 3D main + shadow pass + UI.
## Toggling is restored after each measurement.
func _decompose(main: Node, total: Dictionary) -> void:
	var sun := main.get_node_or_null("Sun") as DirectionalLight3D
	var layers: Array[CanvasLayer] = []
	var stack: Array[Node] = [main]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CanvasLayer and (n as CanvasLayer).visible:
			layers.append(n as CanvasLayer)
		stack.append_array(n.get_children())
	var no_shadow := total
	if sun != null and sun.shadow_enabled:
		sun.shadow_enabled = false
		no_shadow = await _settle()
		sun.shadow_enabled = true
		await _settle()
	for layer: CanvasLayer in layers:
		layer.visible = false
	var no_ui := await _settle()
	for layer: CanvasLayer in layers:
		layer.visible = true
	await _settle()
	var shadow_draws := int(total["draws"]) - int(no_shadow["draws"])
	var ui_draws := int(total["draws"]) - int(no_ui["draws"])
	print("PERF decompose plaza total=", total["draws"],
			" shadow=", shadow_draws, " ui=", ui_draws,
			" main3d=", int(total["draws"]) - shadow_draws - ui_draws,
			" prims_total=", total["primitives"],
			" prims_shadow=", int(total["primitives"]) \
					- int(no_shadow["primitives"]),
			" prims_ui=", int(total["primitives"]) \
					- int(no_ui["primitives"]))


## Elyra HQ band check at the real camera distance: LOD0 must be
## in range (old 18 m end vs 30 m camera culled it always).
func _report_elyra_lod(player: Node3D, camera: Camera3D) -> void:
	if camera == null:
		return
	var dist := camera.global_position.distance_to(
			player.global_position)
	var socket := player.get_node_or_null("VisualSocket")
	if socket == null:
		print("PERF elyra_visual none cam_dist=", snappedf(dist, 0.1))
		return
	for child: Node in socket.get_children():
		var ranges: Array = []
		var stack: Array[Node] = [child]
		while not stack.is_empty():
			var n: Node = stack.pop_back()
			if n is MeshInstance3D:
				var mi := n as MeshInstance3D
				ranges.append("[%s..%s]" % [
						mi.visibility_range_begin,
						mi.visibility_range_end])
			stack.append_array(n.get_children())
		print("PERF elyra_visual ", child.name, " meshes=",
				ranges.size(), " range=", ranges[0] if ranges \
						else "none", " cam_dist=", snappedf(dist, 0.1),
				" in_band=", ranges.is_empty() or (
						dist <= Combat3DPlayerProto.LOD0_END
						if String(child.name) == "ElyraLOD0"
						else dist > Combat3DPlayerProto.LOD0_END))
