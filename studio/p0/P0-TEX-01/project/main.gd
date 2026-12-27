extends Node3D
# P0-TEX-01: three stations (32/64/128 px/m), exact-density panels.
# Captures whole matrix in one run to ../captures/ (arg --outdir=).
var outdir := ""
var mats: Array[StandardMaterial3D] = []
var cam: Camera3D
var sun: DirectionalLight3D
var env: Environment

func _mat(tex_path: String, repeat: Vector2) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_texture = load(tex_path)
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	m.texture_repeat = 1  # ENABLED; named const/type absent in Blazium 0.9.149 GDScript parse
	m.uv1_scale = Vector3(repeat.x, repeat.y, 1.0)
	m.roughness = 1.0
	m.metallic = 0.0
	mats.append(m)
	return m

func _quad(size: Vector2, mat: Material, pos: Vector3, rot_y := 0.0, flat := false) -> void:
	var mi := MeshInstance3D.new()
	if flat:
		var pm := PlaneMesh.new(); pm.size = size; mi.mesh = pm
	else:
		var qm := QuadMesh.new(); qm.size = size; mi.mesh = qm
	mi.material_override = mat
	mi.position = pos
	mi.rotation_degrees.y = rot_y
	add_child(mi)

func _box(size: Vector3, mat: Material, pos: Vector3) -> void:
	var mi := MeshInstance3D.new()
	var bm := BoxMesh.new(); bm.size = size; mi.mesh = bm
	mi.material_override = mat
	mi.position = pos
	add_child(mi)

func _apply(pitch_deg: float, use_mipmap: bool, night: bool, pan: float) -> void:
	for m in mats:
		m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS if use_mipmap \
			else BaseMaterial3D.TEXTURE_FILTER_NEAREST
	env.background_color = Color(0.05, 0.07, 0.14) if night else Color(0.55, 0.65, 0.75)
	env.ambient_light_color = Color(0.35, 0.42, 0.62) if night else Color(0.75, 0.78, 0.82)
	env.ambient_light_energy = 0.55 if night else 0.7
	sun.light_energy = 0.35 if night else 1.15
	sun.light_color = Color(0.65, 0.75, 1.0) if night else Color(1.0, 0.96, 0.88)
	var target := Vector3(pan, 1.1, 0.4)
	var yaw := deg_to_rad(45.0)
	var pit := deg_to_rad(-pitch_deg)
	var dir := Vector3(sin(yaw) * cos(pit), sin(pit), cos(yaw) * cos(pit))
	cam.position = target + dir * 45.0
	cam.look_at(target, Vector3.UP)

func _capture(name: String) -> void:
	for f in 4:
		await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png(outdir + "/" + name + ".png")
	print("P0TEX saved ", name, " ", img.get_size(), " err=", err)

func _ready() -> void:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--outdir="): outdir = a.trim_prefix("--outdir=")
	var we := WorldEnvironment.new()
	env = Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	we.environment = env
	add_child(we)
	sun = DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.shadow_enabled = true
	add_child(sun)

	var densities := [32, 64, 128]
	for i in densities.size():
		var d: int = densities[i]
		var cx := -6.2 + 6.2 * i
		var stone := "res://textures/test_stone_%dpxm.png" % d
		var wood := "res://textures/test_wood_%dpxm.png" % d
		var pave := "res://textures/test_paving_%dpxm.png" % d
		_quad(Vector2(5.6, 5.6), _mat(pave, Vector2(2.8, 2.8)), Vector3(cx, 0, 0.4), 0, true)
		_quad(Vector2(4, 3), _mat(stone, Vector2(2, 1.5)), Vector3(cx, 1.5, 1.5))
		_quad(Vector2(3, 3), _mat(stone, Vector2(1.5, 1.5)), Vector3(cx + 2, 1.5, 0), 90)
		_quad(Vector2(4, 3), _mat(wood, Vector2(2, 1.5)), Vector3(cx, 3.01, 0), 0, true)
		_box(Vector3.ONE, _mat(wood, Vector2(0.5, 0.5)), Vector3(cx - 1.2, 0.5, 2.6))
		var cap := MeshInstance3D.new()
		var cm := CapsuleMesh.new(); cm.radius = 0.28; cm.height = 1.7; cap.mesh = cm
		var cmat := StandardMaterial3D.new()
		cmat.albedo_color = Color(0.12, 0.10, 0.16); cmat.roughness = 1.0
		cap.material_override = cmat
		cap.position = Vector3(cx + 1.1, 0.85, 2.7)
		add_child(cap)
		var lab := Label3D.new()
		lab.text = "%d px/m" % d
		lab.font_size = 128; lab.pixel_size = 0.006; lab.billboard = BaseMaterial3D.BILLBOARD_ENABLED
		lab.modulate = Color(1, 1, 1); lab.outline_size = 16; lab.outline_modulate = Color(0, 0, 0)
		lab.position = Vector3(cx, 4.1, 0)
		add_child(lab)

	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 12.0
	cam.far = 120.0
	add_child(cam)
	cam.current = true

	# matrix: pitch x filter, day; night at both pitches (mipmap)
	for pitch in [-30.0, -35.264]:
		for mip in [false, true]:
			_apply(pitch, mip, false, 0.0)
			await _capture("day_p%s_%s" % [str(abs(pitch)).replace(".", "_"), "mipmap" if mip else "nearest"])
	for pitch in [-30.0, -35.264]:
		_apply(pitch, true, true, 0.0)
		await _capture("night_p%s_mipmap" % str(abs(pitch)).replace(".", "_"))
	# shimmer: pan in 1-screen-px steps (ortho12/1080px -> 0.0111 m/px), p35 day
	for mip in [false, true]:
		for step in 8:
			_apply(-35.264, mip, false, step * 0.0111)
			await _capture("pan_%s_%d" % ["mipmap" if mip else "nearest", step])
	print("P0TEX DONE")
	get_tree().quit()
