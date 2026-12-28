extends SceneTree
## Env-fit lane preview (disjoint, new file): real renderer, main
## scene, UI hidden. BEFORE plaza+east, then applies EnvFit values
## inline (mirror of your_files/env-fit-ch1/env_fit.gd) + hides
## Label3D debug labels for target look, AFTER plaza+east.
## Usage: blazium --path . -s tools/capture_env_fit.gd -- <prefix>

func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for c in node.get_children():
		_hide_ui(c)

func _hide_labels(node: Node) -> int:
	var n := 0
	if node is Label3D:
		(node as Label3D).visible = false
		n += 1
	for c in node.get_children():
		n += _hide_labels(c)
	return n

func _linear(node: Node) -> void:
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
	for c in node.get_children():
		_linear(c)

func _shot(prefix: String, name: String) -> void:
	for i in 10:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	# Shadow-floor / value stats for the clamp claim.
	var dark := 0
	var total := 0
	var lum_sum := 0.0
	for y in range(0, img.get_height(), 4):
		for x in range(0, img.get_width(), 4):
			var p := img.get_pixel(x, y)
			var l := 0.2126 * p.r + 0.7152 * p.g + 0.0722 * p.b
			lum_sum += l
			total += 1
			if l < 0.04:
				dark += 1
	print("ENVFIT ", name, " ", "PASS" if err == OK else "FAIL",
			" size=", img.get_size(),
			" mean_lum=", snappedf(lum_sum / total, 0.001),
			" nearblack_pct=", snappedf(100.0 * dark / total, 0.01),
			" draws=", Performance.get_monitor(
					Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://envfit"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 30:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 45:
		await process_frame
	_hide_ui(main)
	main.set_process(false)
	var rig := main.get_node("CameraRig") as Node3D
	rig.global_position = Vector3(0, 0, 2)
	await _shot(prefix, "before_plaza")
	rig.global_position = Vector3(24, 0, 4) # east ford / void check
	await _shot(prefix, "before_east")
	# --- apply env fit (mirror env_fit.gd) ---
	var we := main.get_node("WorldEnvironment") as WorldEnvironment
	var e := we.environment.duplicate() as Environment
	e.background_color = Color(0.42, 0.50, 0.60)
	e.ambient_light_color = Color(0.62, 0.68, 0.80)
	e.ambient_light_energy = 0.55
	e.tonemap_exposure = 1.0
	e.adjustment_enabled = true
	e.adjustment_saturation = 0.92
	e.adjustment_contrast = 1.04
	we.environment = e
	var sun := main.get_node("Sun") as DirectionalLight3D
	sun.light_energy = 1.05
	sun.light_color = Color(1.0, 0.94, 0.86)
	sun.shadow_opacity = 0.52
	sun.shadow_blur = 1.2
	_linear(main)
	print("ENVFIT labels_hidden=", _hide_labels(main))
	rig.global_position = Vector3(0, 0, 2)
	await _shot(prefix, "after_plaza")
	rig.global_position = Vector3(24, 0, 4)
	await _shot(prefix, "after_east")
	quit(0)
