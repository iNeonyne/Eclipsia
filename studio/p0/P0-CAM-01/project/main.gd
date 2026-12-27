extends Node3D
## P0-CAM-01 camera pitch bake-off greybox. Code-built, deterministic.
## Args (after --): --pitch=30.0 --variant=street|occlusion --out=/abs/file.png --size=12.0
## Camera: yaw 45, ortho. -30 = 2:1 dimetric, -35.264 = true iso. (26.565 is screen slope, not pitch.)

var pitch_deg: float = 30.0
var variant: String = "street"
var out_path: String = ""
var ortho_size: float = 12.0

# Screen axes on the ground plane for yaw 45 (camera SE looking NW).
var RIGHT := Vector3(0.70710678, 0.0, -0.70710678) # screen-right on ground
var AWAY := Vector3(-0.70710678, 0.0, -0.70710678) # screen-up on ground (far side)

var cam: Camera3D
var measure_points: Dictionary = {}


func _ready() -> void:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--pitch="):
			pitch_deg = float(a.trim_prefix("--pitch="))
		elif a.begins_with("--variant="):
			variant = a.trim_prefix("--variant=")
		elif a.begins_with("--out="):
			out_path = a.trim_prefix("--out=")
		elif a.begins_with("--size="):
			ortho_size = float(a.trim_prefix("--size="))
	print("ARGS pitch=", pitch_deg, " variant=", variant, " out=", out_path)
	_build()
	print("BUILT, waiting frames")
	# Let renderer/shadows settle, then capture real renderer frame.
	for i in 6:
		await get_tree().process_frame
		print("frame ", i)
	_capture_and_report()
	get_tree().quit()


func _mat(color: Color, unshaded: bool = false) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	if unshaded:
		m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	if color.a < 1.0:
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	return m


func _box(parent: Node, pos: Vector3, size: Vector3, color: Color, unshaded: bool = false, yaw_deg: float = 0.0) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := BoxMesh.new()
	mesh.size = size
	mesh.material = _mat(color, unshaded)
	mi.mesh = mesh
	mi.position = pos
	mi.rotation_degrees.y = yaw_deg
	parent.add_child(mi)
	return mi


func _cyl(parent: Node, pos: Vector3, radius: float, height: float, color: Color, unshaded: bool = false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := CylinderMesh.new()
	mesh.top_radius = radius
	mesh.bottom_radius = radius
	mesh.height = height
	mesh.radial_segments = 40
	mesh.material = _mat(color, unshaded)
	mi.mesh = mesh
	mi.position = pos
	parent.add_child(mi)
	return mi


func _capsule(parent: Node, pos: Vector3, radius: float, height: float, color: Color) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := CapsuleMesh.new()
	mesh.radius = radius
	mesh.height = height
	mesh.radial_segments = 24
	mesh.rings = 8
	mesh.material = _mat(color, true)
	mi.mesh = mesh
	mi.position = pos + Vector3(0.0, height * 0.5, 0.0)
	parent.add_child(mi)
	return mi


func _house(center: Vector3, w: float, d: float, h: float, wall: Color, roof: Color, with_door: bool) -> void:
	_box(self, center + Vector3(0, h * 0.5, 0), Vector3(w, h, d), wall)
	# Two-tone facade panels: south (+Z) lighter, east (+X) darker, so facade read is measurable.
	_box(self, center + Vector3(0, h * 0.5, d * 0.5 + 0.03), Vector3(w, h, 0.06), wall.lightened(0.10))
	_box(self, center + Vector3(w * 0.5 + 0.03, h * 0.5, 0), Vector3(0.06, h, d), wall.darkened(0.18))
	# Roof prism.
	var mi := MeshInstance3D.new()
	var prism := PrismMesh.new()
	prism.size = Vector3(w + 0.7, 1.4, d + 0.7)
	prism.left_to_right = 0.5
	prism.material = _mat(roof)
	mi.mesh = prism
	mi.position = center + Vector3(0, h + 0.7, 0)
	add_child(mi)
	# Windows (unshaded pale) on both visible facades.
	for fx in [-0.28, 0.28]:
		_box(self, center + Vector3(w * fx, h * 0.62, d * 0.5 + 0.08), Vector3(0.7, 0.9, 0.05), Color(0.55, 0.82, 0.92), true)
		_box(self, center + Vector3(w * 0.5 + 0.08, h * 0.62, d * fx), Vector3(0.05, 0.9, 0.7), Color(0.55, 0.82, 0.92), true)
	if with_door:
		var door_c := center + Vector3(-w * 0.05, 0, d * 0.5 + 0.09)
		_box(self, door_c + Vector3(0, 1.15, -0.02), Vector3(1.44, 2.44, 0.05), Color(0.79, 0.64, 0.15), true) # gold frame
		_box(self, door_c + Vector3(0, 1.1, 0.02), Vector3(1.2, 2.2, 0.05), Color(0.07, 0.07, 0.16), true) # door leaf
		measure_points["door_bottom"] = door_c
		measure_points["door_top"] = door_c + Vector3(0, 2.2, 0)
		measure_points["door_left"] = door_c + Vector3(-0.6, 1.1, 0)
		measure_points["door_right"] = door_c + Vector3(0.6, 1.1, 0)


func _build() -> void:
	# Environment + sun.
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.55, 0.65, 0.75)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.75, 0.78, 0.85)
	env.ambient_light_energy = 0.55
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-52.0, -32.0, 0.0)
	sun.light_energy = 0.9
	sun.shadow_enabled = true
	add_child(sun)

	# Camera rig: pivot at origin, ortho, zoom = size (not distance).
	var rig := Node3D.new()
	rig.position = AWAY * 2.0 + Vector3(0, 0.6, 0) # anchor: Elyra feet below centre so far houses fit
	rig.rotation_degrees = Vector3(-pitch_deg, 45.0, 0.0)
	add_child(rig)
	cam = Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = ortho_size
	cam.near = 0.1
	cam.far = 120.0
	cam.position = Vector3(0, 0, 32)
	rig.add_child(cam)
	cam.current = true

	# Ground + street band (along screen-right axis) + plaza disc.
	_box(self, Vector3(0, -0.11, 0), Vector3(46, 0.2, 46), Color(0.26, 0.40, 0.22))
	var street_c: Vector3 = AWAY * 2.2
	_box(self, street_c + Vector3(0, 0.02, 0), Vector3(30, 0.06, 4.4), Color(0.44, 0.39, 0.31), false, 45.0)
	_cyl(self, Vector3(0, 0.03, 0), 3.0, 0.06, Color(0.50, 0.46, 0.38))

	# Houses on far (NW) side, varying height: 3 / 6 (centre, door) / 4.5 m.
	var heights := [2.7, 3.6, 3.1]
	var widths := [4.0, 5.0, 4.0]
	for i in 3:
		var c: Vector3 = AWAY * 6.6 + RIGHT * (float(i - 1) * 5.6)
		_house(c, widths[i], 4.0, heights[i], Color(0.78, 0.68, 0.50), Color(0.15, 0.20, 0.36), i == 1)

	# Banner pole with navy banner + red cross (heraldry read test), far-left of plaza.
	var bp: Vector3 = RIGHT * -5.2 + AWAY * 3.4
	_cyl(self, bp + Vector3(0, 2.0, 0), 0.07, 4.0, Color(0.32, 0.22, 0.14))
	var banner_c: Vector3 = bp + RIGHT * 0.55 + Vector3(0, 3.15, 0)
	_box(self, banner_c, Vector3(1.0, 1.5, 0.05), Color(0.10, 0.14, 0.34), true, 45.0)
	_box(self, banner_c + Vector3(0.05, 0, 0.05), Vector3(0.22, 0.8, 0.05), Color(0.78, 0.12, 0.12), true, 45.0)
	measure_points["banner_bottom"] = banner_c + Vector3(0, -0.75, 0)
	measure_points["banner_top"] = banner_c + Vector3(0, 0.75, 0)

	# Trees flanking (canopy occlusion reference), low fence + lamps on camera side.
	for s in [-1.0, 1.0]:
		var tp: Vector3 = RIGHT * (8.4 * s) + AWAY * 5.0
		_cyl(self, tp + Vector3(0, 1.1, 0), 0.16, 2.2, Color(0.36, 0.25, 0.16))
		var canopy := MeshInstance3D.new()
		var sph := SphereMesh.new()
		sph.radius = 1.25
		sph.height = 2.5
		sph.material = _mat(Color(0.22, 0.42, 0.20))
		canopy.mesh = sph
		canopy.position = tp + Vector3(0, 3.0, 0)
		add_child(canopy)
	for i in range(-4, 5):
		if i == 0:
			continue
		var fp: Vector3 = RIGHT * float(i * 2) + AWAY * -4.6
		_box(self, fp + Vector3(0, 0.38, 0), Vector3(1.9, 0.75, 0.12), Color(0.40, 0.29, 0.17), false, 45.0)

	# Telegraph disc r=2.5 m on ground + solid rim + enemy capsule at centre.
	var tc: Vector3 = RIGHT * 2.6 + AWAY * -0.8
	_cyl(self, tc + Vector3(0, 0.06, 0), 2.5, 0.05, Color(1.0, 0.10, 0.10, 0.50), true)
	var rim := MeshInstance3D.new()
	var torus := TorusMesh.new()
	torus.inner_radius = 2.32
	torus.outer_radius = 2.5
	torus.rings = 48
	torus.ring_segments = 8
	torus.material = _mat(Color(1.0, 0.05, 0.05), true)
	rim.mesh = torus
	rim.position = tc + Vector3(0, 0.09, 0)
	add_child(rim)
	_cyl(self, tc + Vector3(0, 0.10, 0), 0.5, 0.03, Color(0, 0, 0, 0.4), true)
	_capsule(self, tc, 0.38, 1.7, Color(0.45, 0.10, 0.12))
	measure_points["telegraph_center"] = tc
	measure_points["telegraph_right"] = tc + RIGHT * 2.5
	measure_points["telegraph_left"] = tc - RIGHT * 2.5
	measure_points["telegraph_far"] = tc + AWAY * 2.5
	measure_points["telegraph_near"] = tc - AWAY * 2.5

	# Elyra proxy: 1.6 m capsule (magenta, segmentable) + white head + blob shadow, at origin.
	_cyl(self, Vector3(0, 0.05, 0), 0.48, 0.04, Color(0, 0, 0, 0.45), true)
	_capsule(self, Vector3.ZERO, 0.35, 1.6, Color(1.0, 0.0, 0.78))
	var head := MeshInstance3D.new()
	var hs := SphereMesh.new()
	hs.radius = 0.23
	hs.height = 0.46
	hs.material = _mat(Color(0.97, 0.97, 0.97), true)
	head.mesh = hs
	head.position = Vector3(0.16, 1.40, 0.16)
	add_child(head)
	measure_points["elyra_feet"] = Vector3.ZERO
	measure_points["elyra_head_top"] = Vector3(0, 1.6, 0)

	if variant == "occlusion":
		# Camera-side (SE) house h=4 m; ground discs + orange capsule behind it (NW).
		var hc: Vector3 = RIGHT * -4.2 + AWAY * -6.2
		_house(hc, 4.0, 4.0, 4.0, Color(0.69, 0.54, 0.41), Color(0.42, 0.22, 0.22), false)
		for k in range(0, 14):
			var dist := 2.5 + float(k) * 0.75
			var dp: Vector3 = hc + AWAY * dist
			_cyl(self, dp + Vector3(0, 0.08, 0), 0.34, 0.06, Color(0.0, 0.9, 1.0), true)
			measure_points["disc_%d" % k] = dp
		var oc: Vector3 = hc + AWAY * 9.0 # near ridge-emergence boundary: pitch-differentiating
		_capsule(self, oc, 0.35, 1.6, Color(1.0, 0.48, 0.0))
		measure_points["occluded_feet"] = oc
		measure_points["occluded_head_top"] = oc + Vector3(0, 1.6, 0)
		measure_points["occluder_center"] = hc


func _capture_and_report() -> void:
	var img := get_viewport().get_texture().get_image()
	if out_path != "":
		var err := img.save_png(out_path)
		print("SAVE ", out_path, " err=", err, " size=", img.get_size())
	var report := {
		"pitch_deg": pitch_deg, "yaw_deg": 45.0, "variant": variant,
		"ortho_size_m": ortho_size, "viewport_px": [img.get_width(), img.get_height()],
		"points_px": {},
	}
	for key in measure_points:
		var px: Vector2 = cam.unproject_position(measure_points[key])
		report["points_px"][key] = [snappedf(px.x, 0.1), snappedf(px.y, 0.1)]
	print("MEASURE_JSON ", JSON.stringify(report))
