class_name TelegraphMarker3D
extends Node3D
## Pooled ground telegraph (Playbook 15 §2): flat MESH marker (chosen over
## Decal projector — cheaper/predictable on mobile, exact damage edge).
## Red translucent fill = exact area, bright rim = boundary, fill scale
## = timer (progress 0..1). D5/15 s2: telegraphs are RED, never purple
## fill (purple = corruption on the enemy body, never the marker).
## Player-aim variant is white-gold, never purple
## (§2.3). Windup floor 0.45 s / ≤3 simultaneous are gameplay caps owned
## by combat; this marker only renders what it is told. No dynamic light.

signal finished(marker: TelegraphMarker3D)

enum Shape { CIRCLE, CONE, LINE, RING }

const COL_FILL := Color(0.85, 0.10, 0.20, 0.38) ## D5 danger red (combat_vfx COL_DANGER_FILL)
const COL_EDGE := Color(1.0, 0.30, 0.32, 0.95) ## bright danger-red rim (COL_DANGER_RIM)
const COL_SIGNATURE_FILL := Color(0.62, 0.04, 0.28, 0.45) ## Q-9: deep magenta-red, darker than danger fill
const COL_SIGNATURE_EDGE := Color(1.0, 1.0, 1.0, 0.98) ## Q-9: white rim; grayscale-distinct from red rim
const COL_PLAYER_FILL := Color(1.0, 0.88, 0.55, 0.30)
const COL_PLAYER_EDGE := Color(1.0, 0.95, 0.80, 0.95)
const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const SEGMENTS := 40
const GROUND_LIFT := 0.03

var shape: Shape = Shape.CIRCLE
var radius := 2.0 ## circle/cone/ring outer; line length
var width := 1.0 ## line width
var angle_deg := 70.0 ## cone arc
var inner_ratio := 0.55 ## ring safe centre
var progress := 0.0
var player_owned := false
var signature := false ## Q-9 Signature presentation

var _fill: MeshInstance3D
var _edge: MeshInstance3D
var _fill_mat: StandardMaterial3D
var _edge_mat: StandardMaterial3D
var _active := false
var _flash_left := 0.0


func _init() -> void:
	# CAST8-06: same band as Combat3DTelegraphDecal (main path
	# uses this marker): fill at PRIORITY_TELEGRAPH (-5), rim +1
	# (-4) — after blob (-10) per 121 s6, under cast bodies (0).
	_fill_mat = _flat_mat(COL_FILL, EnvFit.PRIORITY_TELEGRAPH)
	_edge_mat = _flat_mat(COL_EDGE, EnvFit.PRIORITY_TELEGRAPH + 1)
	_fill = _flat_instance(_fill_mat)
	_edge = _flat_instance(_edge_mat)
	add_child(_fill)
	add_child(_edge)
	visible = false


static func _flat_mat(color: Color, priority: int) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.albedo_color = color
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	m.no_depth_test = false # depth-test vs terrain (121 §6)
	m.render_priority = priority ## material property in 3D
	return m


func _flat_instance(mat: Material) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.material_override = mat
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.position.y = GROUND_LIFT
	return mi


## Configure + show. Facing: local +X is cone/line direction; rotate the
## node (rotation.y) to aim. Radius is the exact damage radius.
func configure(p_shape: Shape, p_radius: float, p_width: float = 1.0,
		p_angle_deg: float = 70.0, p_inner_ratio: float = 0.55,
		p_player_owned: bool = false, p_signature: bool = false) -> void:
	shape = p_shape
	radius = maxf(p_radius, 0.05)
	width = maxf(p_width, 0.05)
	angle_deg = clampf(p_angle_deg, 5.0, 360.0)
	inner_ratio = clampf(p_inner_ratio, 0.0, 0.95)
	player_owned = p_player_owned
	signature = p_signature
	_fill_mat.albedo_color = COL_SIGNATURE_FILL if signature \
			else (COL_PLAYER_FILL if player_owned else COL_FILL)
	_edge_mat.albedo_color = COL_SIGNATURE_EDGE if signature \
			else (COL_PLAYER_EDGE if player_owned else COL_EDGE)
	_edge.mesh = _build_mesh(true)
	_fill.mesh = _build_mesh(false)
	_active = true
	_flash_left = 0.0
	visible = true
	set_progress(0.0)


func set_progress(p: float) -> void:
	progress = clampf(p, 0.0, 1.0)
	var s := maxf(progress, 0.001)
	match shape:
		Shape.LINE: ## fill quad spans 0..radius, so scale alone is the wipe
			_fill.scale = Vector3(s, 1.0, 1.0)
			_fill.position.x = 0.0
		Shape.RING:
			_fill.scale = Vector3.ONE
			_fill.position.x = 0.0
			var c := _fill_mat.albedo_color
			c.a = (COL_PLAYER_FILL.a if player_owned else COL_FILL.a) \
				* (0.35 + 0.65 * progress)
			_fill_mat.albedo_color = c
		_:
			_fill.scale = Vector3(s, 1.0, s)
			_fill.position.x = 0.0


## Strike frame: fill flashes full for ~2 frames, then marker finishes —
## it never lingers into the damage phase (15 §2.1).
func strike() -> void:
	if not _active:
		return
	set_progress(1.0)
	var c := _fill_mat.albedo_color
	c.a = 0.9
	_fill_mat.albedo_color = c
	_flash_left = 0.034


func cancel() -> void:
	_finish()


func is_active() -> bool:
	return _active


func update(delta: float) -> void:
	if _flash_left > 0.0:
		_flash_left -= delta
		if _flash_left <= 0.0:
			_finish()


func _process(delta: float) -> void:
	if _active:
		update(delta)


func reset() -> void:
	signature = false
	_active = false
	_flash_left = 0.0
	progress = 0.0
	visible = false


func _finish() -> void:
	if not _active:
		return
	reset()
	finished.emit(self)


## Rim thickness (world units): at least 0.10 m so the boundary stays
## a readable stroke at phone size / ortho 9, scaling with radius.
## The rim is drawn INSIDE the strike extent, so a thicker rim can
## never mark safe ground dangerous (drawn extent == strike extent).
static func rim_thickness(p_radius: float) -> float:
	return clampf(p_radius * 0.06, 0.10, 0.22)


func _build_mesh(edge: bool) -> ArrayMesh:
	var verts := PackedVector3Array()
	# Never let the rim invert a small shape or cross its extent.
	var rim := minf(rim_thickness(radius), radius * 0.45)
	if shape == Shape.LINE:
		rim = minf(rim, width * 0.45)
	match shape:
		Shape.CIRCLE:
			if edge:
				_annulus(verts, radius - rim, radius, 0.0, TAU)
			else:
				_fan(verts, radius, 0.0, TAU)
		Shape.CONE:
			var half := deg_to_rad(angle_deg) * 0.5
			if edge:
				_annulus(verts, radius - rim, radius, -half, half)
			else:
				_fan(verts, radius, -half, half)
		Shape.RING:
			if edge:
				_annulus(verts, radius - rim, radius, 0.0, TAU)
				_annulus(verts, radius * inner_ratio,
					minf(radius, radius * inner_ratio + rim), 0.0, TAU)
			else:
				_annulus(verts, radius * inner_ratio, radius, 0.0, TAU)
		Shape.LINE:
			if edge:
				# Border strips INSIDE the strike rectangle (like the
				# circle/ring annuli): drawn never exceeds strike.
				# The old rim quad overdrew length/width by rim on
				# every side, marking safe ground as dangerous.
				var hw := width * 0.5
				_quad(verts, 0.0, hw - rim, radius, hw)
				_quad(verts, 0.0, -hw, radius, -hw + rim)
				_quad(verts, 0.0, -hw, rim, hw)
				_quad(verts, radius - rim, -hw, radius, hw)
			else:
				_quad(verts, 0.0, -width * 0.5, radius, width * 0.5)
	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh


func _pt(r: float, a: float) -> Vector3:
	return Vector3(cos(a) * r, 0.0, sin(a) * r)


func _fan(verts: PackedVector3Array, r: float, a0: float, a1: float) -> void:
	for i in SEGMENTS:
		var t0 := a0 + (a1 - a0) * float(i) / SEGMENTS
		var t1 := a0 + (a1 - a0) * float(i + 1) / SEGMENTS
		verts.append_array([Vector3.ZERO, _pt(r, t1), _pt(r, t0)])


func _annulus(verts: PackedVector3Array, r0: float, r1: float,
		a0: float, a1: float) -> void:
	for i in SEGMENTS:
		var t0 := a0 + (a1 - a0) * float(i) / SEGMENTS
		var t1 := a0 + (a1 - a0) * float(i + 1) / SEGMENTS
		verts.append_array([_pt(r0, t0), _pt(r1, t1), _pt(r1, t0),
			_pt(r0, t0), _pt(r0, t1), _pt(r1, t1)])


func _quad(verts: PackedVector3Array, x0: float, z0: float,
		x1: float, z1: float) -> void:
	verts.append_array([Vector3(x0, 0, z0), Vector3(x1, 0, z1),
		Vector3(x1, 0, z0), Vector3(x0, 0, z0), Vector3(x0, 0, z1),
		Vector3(x1, 0, z1)])
