extends Node3D
## P0-REN-01 identical greybox for Compatibility vs Mobile.
## Args after -- : --label=<name> --out=<abs png path>
## Builds: ground, 12 houses (box+prism roof), well, stairs, emissive crystal,
## GPUParticles3D (cyan, left), CPUParticles3D (orange, right),
## 1 shadow DirectionalLight3D + 1 unshadowed omni, Environment glow+SSAO+fog.
## Warms up, samples frame times + Performance monitors, captures viewport, quits.

var label := "run"
var post := "full"
var no_particles := false
var no_shadow := false
var out_path := ""
var frame_times: Array[float] = []
var last_usec := 0
var frames := 0
var mon := {}
const WARMUP := 5
const SAMPLE := 15

func _pixel_tex(base: Color, alt: Color, brick: bool) -> ImageTexture:
	var img := Image.create(64, 64, false, Image.FORMAT_RGB8)
	for y in 64:
		for x in 64:
			var c := base
			if brick:
				if y % 16 == 0 or (x + (y / 16) * 16) % 32 == 0:
					c = alt
				elif (x * 7 + y * 13) % 29 == 0:
					c = alt.lightened(0.15)
			else:
				if ((x / 8) + (y / 8)) % 2 == 0:
					c = alt
				elif (x * 5 + y * 11) % 23 == 0:
					c = base.lightened(0.2)
			img.set_pixel(x, y, c)
	return ImageTexture.create_from_image(img)

func _mat(tex: Texture2D, tint := Color.WHITE, uv_scale := 1.0) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_texture = tex
	m.albedo_color = tint
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	m.uv1_scale = Vector3(uv_scale, uv_scale, 1)
	m.roughness = 0.9
	return m

func _box(parent: Node, pos: Vector3, size: Vector3, mat: Material, rot_y := 0.0) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := BoxMesh.new()
	mesh.size = size
	mesh.material = mat
	mi.mesh = mesh
	mi.position = pos
	mi.rotation.y = rot_y
	parent.add_child(mi)
	return mi

func _ready() -> void:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--label="):
			label = a.trim_prefix("--label=")
		elif a == "--no-particles":
			no_particles = true
		elif a == "--no-shadow":
			no_shadow = true
		elif a.begins_with("--post="):
			post = a.trim_prefix("--post=")
		elif a.begins_with("--out="):
			out_path = a.trim_prefix("--out=")
	Engine.max_fps = 0
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)

	var grass := _mat(_pixel_tex(Color(0.16, 0.35, 0.18), Color(0.20, 0.42, 0.20), false), Color.WHITE, 24.0)
	var stone := _mat(_pixel_tex(Color(0.45, 0.46, 0.52), Color(0.30, 0.31, 0.38), true), Color.WHITE, 2.0)
	var wood := _mat(_pixel_tex(Color(0.42, 0.28, 0.16), Color(0.30, 0.19, 0.10), true), Color.WHITE, 1.5)
	var plaster := _mat(_pixel_tex(Color(0.78, 0.70, 0.58), Color(0.68, 0.59, 0.47), true), Color.WHITE, 1.5)
	var roof := _mat(_pixel_tex(Color(0.35, 0.16, 0.20), Color(0.24, 0.10, 0.14), true), Color.WHITE, 2.0)

	# Ground + plaza
	_box(self, Vector3(0, -0.25, 0), Vector3(48, 0.5, 48), grass)
	_box(self, Vector3(0, 0.03, 0), Vector3(16, 0.06, 16), stone)

	# 12 houses around plaza (representative town view, shared materials)
	var spots := [
		Vector3(-11, 0, -9), Vector3(-4, 0, -12), Vector3(4, 0, -12), Vector3(11, 0, -9),
		Vector3(-13, 0, -1), Vector3(13, 0, -1), Vector3(-11, 0, 8), Vector3(11, 0, 8),
		Vector3(-6, 0, 12), Vector3(6, 0, 12), Vector3(-15, 0, -8), Vector3(15, 0, 4),
	]
	for i in spots.size():
		var p: Vector3 = spots[i]
		var h := 2.6 + float(i % 3) * 0.7
		var w := 3.2 + float(i % 2) * 0.8
		_box(self, p + Vector3(0, h * 0.5, 0), Vector3(w, h, 3.0), plaster if i % 2 == 0 else wood, float(i % 4) * 0.12)
		var roof_mi := MeshInstance3D.new()
		var prism := PrismMesh.new()
		prism.size = Vector3(w + 0.5, 1.4, 3.5)
		prism.material = roof
		roof_mi.mesh = prism
		roof_mi.position = p + Vector3(0, h + 0.7, 0)
		roof_mi.rotation.y = float(i % 4) * 0.12
		add_child(roof_mi)
		_box(self, p + Vector3(0.7, 0.8, 1.55), Vector3(0.8, 1.6, 0.1), wood) # door

	# Well (cylinder + posts + roof) and stairs (6 steps) — ticket's named props
	var well := MeshInstance3D.new()
	var cyl := CylinderMesh.new()
	cyl.top_radius = 0.9; cyl.bottom_radius = 1.0; cyl.height = 0.9; cyl.radial_segments = 12
	cyl.material = stone
	well.mesh = cyl
	well.position = Vector3(-3.5, 0.45, 2.5)
	add_child(well)
	_box(self, Vector3(-4.4, 1.1, 2.5), Vector3(0.15, 2.2, 0.15), wood)
	_box(self, Vector3(-2.6, 1.1, 2.5), Vector3(0.15, 2.2, 0.15), wood)
	_box(self, Vector3(-3.5, 2.35, 2.5), Vector3(2.4, 0.15, 1.6), roof)
	for s in 6:
		_box(self, Vector3(4.5, 0.15 + s * 0.3, 4.5 - s * 0.55), Vector3(2.4, 0.3, 0.6), stone)

	# Emissive crystal (hero glow test) + shards
	var crystal_mat := StandardMaterial3D.new()
	crystal_mat.albedo_color = Color(0.75, 0.95, 1.0)
	crystal_mat.emission_enabled = true
	crystal_mat.emission = Color(0.45, 0.85, 1.0)
	crystal_mat.emission_energy_multiplier = 3.0
	crystal_mat.roughness = 0.15
	var crystal := MeshInstance3D.new()
	var prism2 := PrismMesh.new()
	prism2.size = Vector3(0.9, 2.6, 0.9)
	prism2.material = crystal_mat
	crystal.mesh = prism2
	crystal.position = Vector3(0, 1.6, -2.0)
	crystal.rotation.y = 0.6
	crystal.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(crystal)
	_box(self, Vector3(0, 0.25, -2.0), Vector3(1.8, 0.5, 1.8), stone)
	for i in 5:
		var shard := MeshInstance3D.new()
		var sm := PrismMesh.new()
		sm.size = Vector3(0.22, 0.8, 0.22)
		sm.material = crystal_mat
		shard.mesh = sm
		var ang := TAU * float(i) / 5.0
		shard.position = Vector3(cos(ang) * 1.5, 1.5 + 0.3 * sin(ang * 2.0), -2.0 + sin(ang) * 1.5)
		shard.rotation.z = 0.5
		shard.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(shard)

	# Particles: GPU cyan left of crystal, CPU orange right (feature-difference probe)
	var gpu := GPUParticles3D.new()
	gpu.amount = 256
	gpu.lifetime = 1.6
	gpu.position = Vector3(-1.8, 0.4, -2.0)
	var pm := ParticleProcessMaterial.new()
	pm.direction = Vector3(0, 1, 0)
	pm.spread = 25.0
	pm.initial_velocity_min = 1.2
	pm.initial_velocity_max = 2.4
	pm.gravity = Vector3(0, -0.6, 0)
	pm.scale_min = 0.6
	pm.scale_max = 1.0
	pm.color = Color(0.3, 0.9, 1.0)
	gpu.process_material = pm
	var quad := QuadMesh.new()
	quad.size = Vector2(0.16, 0.16)
	var qm := StandardMaterial3D.new()
	qm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	qm.albedo_color = Color(0.3, 0.9, 1.0)
	qm.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	quad.material = qm
	gpu.draw_pass_1 = quad
	gpu.emitting = not no_particles
	add_child(gpu)

	var cpu := CPUParticles3D.new()
	cpu.amount = 256
	cpu.lifetime = 1.6
	cpu.position = Vector3(1.8, 0.4, -2.0)
	cpu.direction = Vector3(0, 1, 0)
	cpu.spread = 25.0
	cpu.initial_velocity_min = 1.2
	cpu.initial_velocity_max = 2.4
	cpu.gravity = Vector3(0, -0.6, 0)
	cpu.scale_amount_min = 0.6
	cpu.scale_amount_max = 1.0
	cpu.color = Color(1.0, 0.55, 0.15)
	var quad2 := QuadMesh.new()
	quad2.size = Vector2(0.16, 0.16)
	var qm2 := StandardMaterial3D.new()
	qm2.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	qm2.albedo_color = Color(1.0, 0.55, 0.15)
	qm2.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	quad2.material = qm2
	cpu.mesh = quad2
	cpu.emitting = not no_particles
	add_child(cpu)

	# Lights: ONE shadowed directional (playbook budget) + 1 unshadowed omni
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.light_energy = 1.15
	sun.light_color = Color(1.0, 0.95, 0.88)
	sun.shadow_enabled = not no_shadow
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 45.0
	sun.shadow_opacity = 0.75
	add_child(sun)
	var omni := OmniLight3D.new()
	omni.position = Vector3(0, 2.2, -2.0)
	omni.light_color = Color(0.5, 0.85, 1.0)
	omni.light_energy = 0.8
	omni.omni_range = 7.0
	omni.shadow_enabled = false
	add_child(omni)

	# Environment: glow + SSAO + fog + tonemap (SSAO = Compatibility-only probe)
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.10, 0.13, 0.22)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.45, 0.52, 0.68)
	env.ambient_light_energy = 0.55
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	env.glow_enabled = post != "none"
	env.glow_intensity = 0.6
	env.glow_strength = 1.1
	env.glow_bloom = 0.1
	env.ssao_enabled = post == "full"
	env.ssao_radius = 1.2
	env.ssao_intensity = 1.5
	env.fog_enabled = true
	env.fog_light_color = Color(0.35, 0.42, 0.58)
	env.fog_density = 0.004
	var we := WorldEnvironment.new()
	we.environment = env
	add_child(we)

	# Iso ortho camera (-45 pitch class, yaw 45)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 17.0
	cam.current = true
	add_child(cam)
	cam.look_at_from_position(Vector3(18, 18, 18), Vector3(0, 0.8, 0), Vector3.UP)

	print("P0REN_READY label=", label,
		" method=", ProjectSettings.get_setting("rendering/renderer/rendering_method"),
		" driver=", RenderingServer.get_current_rendering_driver_name(),
		" method_name=", RenderingServer.get_current_rendering_method(),
		" adapter=", RenderingServer.get_video_adapter_name(),
		" vendor=", RenderingServer.get_video_adapter_vendor(),
		" api=", RenderingServer.get_video_adapter_api_version())

func _process(_delta: float) -> void:
	var now := Time.get_ticks_usec()
	if last_usec > 0 and frames > WARMUP:
		frame_times.append(float(now - last_usec) / 1000.0)
	last_usec = now
	frames += 1
	if frames > WARMUP:
		mon = {
			"draw": RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME),
			"prim": RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME),
			"obj": RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_OBJECTS_IN_FRAME),
			"fps": Performance.get_monitor(Performance.TIME_FPS),
			"proc": Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0,
			"vmem": Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED) / 1048576.0,
			"tmem": Performance.get_monitor(Performance.RENDER_TEXTURE_MEM_USED) / 1048576.0,
		}
	if frames % 10 == 0:
		print("P0REN_FRAME ", frames)
	if frames == WARMUP + SAMPLE:
		_finish()

func _finish() -> void:
	var saved := "none display=" + DisplayServer.get_name()
	if DisplayServer.get_name() != "headless":
		await RenderingServer.frame_post_draw
		var img := get_viewport().get_texture().get_image()
		if out_path != "":
			var err := img.save_png(out_path)
			saved = str(err) + " " + out_path + " " + str(img.get_width()) + "x" + str(img.get_height())
	frame_times.sort()
	var n := frame_times.size()
	var avg := 0.0
	for t in frame_times:
		avg += t
	avg = avg / maxf(1.0, float(n))
	var p50: float = frame_times[n / 2] if n > 0 else -1.0
	var p95: float = frame_times[int(float(n) * 0.95)] if n > 0 else -1.0
	print("P0REN_RESULT label=", label,
		" driver=", RenderingServer.get_current_rendering_driver_name(),
		" method_name=", RenderingServer.get_current_rendering_method(),
		" frames_sampled=", n,
		" frame_ms_avg=", snappedf(avg, 0.001),
		" frame_ms_p50=", snappedf(p50, 0.001),
		" frame_ms_p95=", snappedf(p95, 0.001),
		" fps_monitor=", mon.get("fps",-1),
		" process_ms=", snappedf(mon.get("proc",-1.0), 0.001),
		" physics_ms=", snappedf(Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS) * 1000.0, 0.001),
		" draw_calls=", mon.get("draw",-1),
		" primitives=", mon.get("prim",-1),
		" objects=", mon.get("obj",-1),
		" video_mem_mb=", snappedf(mon.get("vmem",-1.0), 0.01),
		" texture_mem_mb=", snappedf(mon.get("tmem",-1.0), 0.01),
		" capture=", saved)
	get_tree().quit(0)
