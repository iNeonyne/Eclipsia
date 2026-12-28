class_name Combat3DTelegraphDecal
extends Node3D
## Ground telegraph (Playbook 07 §2.2): filled ground shape = exact hit
## area, inner fill grows as impact nears (shape channel, not colour
## alone), duration floored at 0.45 s (locked). Circle = flat cylinder
## disc, lane = flat box: the drawn mesh IS the strike shape (COMBAT-01;
## a scaled disc drew an ellipse 27.3% smaller than the lane rectangle
## contains() strikes, hiding corner hits).

signal fired

const MIN_DURATION := 0.45 ## locked telegraph floor (07)

var radius: float = 1.6
var duration: float = 0.6
var progress: float = 0.0 ## 0..1, fill fraction
var active: bool = false
var shape: String = "circle" ## circle | lane (exact hit area, 07 \u00a72.2)
var _outer: MeshInstance3D
var _fill: MeshInstance3D
var _elapsed: float = 0.0

func _ready() -> void:
	_build()

func _build() -> void:
	if _outer != null:
		return
	_outer = _disc(Color(0.9, 0.15, 0.2, 0.28)) # danger colour, reserved
	_fill = _disc(Color(0.95, 0.2, 0.25, 0.55))
	add_child(_outer)
	add_child(_fill)
	visible = false

func _disc(color: Color) -> MeshInstance3D:
	var mesh := CylinderMesh.new()
	mesh.top_radius = 1.0
	mesh.bottom_radius = 1.0
	mesh.height = 0.03
	mesh.radial_segments = 64 # polygon area 99.84% of disc
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.no_depth_test = false
	mesh.material = mat
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	return mi

## Swap disc<->box so drawn geometry matches the strike shape.
func _apply_meshes() -> void:
	for mi in [_outer, _fill]:
		if shape == "lane" and not (mi.mesh is BoxMesh):
			var box := BoxMesh.new()
			box.size = Vector3(2.0, 0.03, 2.0)
			box.material = mi.mesh.material
			mi.mesh = box
		elif shape != "lane" and not (mi.mesh is CylinderMesh):
			var disc := CylinderMesh.new()
			disc.top_radius = 1.0
			disc.bottom_radius = 1.0
			disc.height = 0.03
			disc.radial_segments = 64
			disc.material = mi.mesh.material
			mi.mesh = disc

## Lane: radius = half-length, half-width = radius*0.45, dir = strike
## direction (local -Z). Circle ignores dir.
func start(p_radius: float, p_duration: float, p_shape: String = "circle",
		dir: Vector3 = Vector3.ZERO) -> void:
	_build()
	shape = p_shape if p_shape in ["circle", "lane"] else "circle"
	if shape == "lane" and dir.length() > 0.01:
		rotation.y = atan2(-dir.x, -dir.z)
	radius = p_radius
	duration = maxf(p_duration, MIN_DURATION) # floor is law, not tuning
	progress = 0.0
	_elapsed = 0.0
	active = true
	_apply_meshes()
	visible = true
	_apply()

func cancel() -> void:
	active = false
	visible = false

## Advance; returns true on the frame it fires (active phase begins).
func tick(delta: float) -> bool:
	if not active:
		return false
	_elapsed += delta
	progress = _elapsed / duration
	# Epsilon: summing 1/60 steps lands a hair under duration and
	# would otherwise add a whole frame to drawn-vs-strike time.
	if _elapsed >= duration - 0.000001:
		progress = 1.0
		_apply()
		active = false
		visible = false
		fired.emit()
		return true
	_apply()
	return false

## Area actually drawn, from the live outer mesh + scale.
func drawn_area() -> float:
	_build()
	if _outer.mesh is BoxMesh:
		return 4.0 * _outer.scale.x * _outer.scale.z
	return PI * _outer.scale.x * _outer.scale.z

## Area contains() strikes.
func strike_area() -> float:
	return 1.8 * radius * radius if shape == "lane" \
			else PI * radius * radius

## Point-in-drawn-shape, from the live mesh type (box rect vs disc
## ellipse) so a mesh/shape regression shows as drawn != strike.
func drawn_contains(point: Vector3) -> bool:
	_build()
	var local := global_transform.affine_inverse() * point
	if _outer.mesh is BoxMesh:
		return absf(local.x) <= _outer.scale.x \
				and absf(local.z) <= _outer.scale.z
	var q := Vector2(local.x / _outer.scale.x, local.z / _outer.scale.z)
	return q.length() <= 1.0

## Exact hit-area test matching the drawn shape.
func contains(point: Vector3) -> bool:
	var local := global_transform.affine_inverse() * point
	if shape == "lane":
		return absf(local.x) <= radius * 0.45 and absf(local.z) <= radius
	return Vector2(local.x, local.z).length() <= radius

func _apply() -> void:
	if _outer == null:
		return
	if shape == "lane":
		_outer.scale = Vector3(radius * 0.45, 1.0, radius)
		var grow := maxf(progress, 0.001)
		_fill.scale = Vector3(radius * 0.45, 1.0, grow * radius)
		_fill.position = Vector3(0.0, 0.012, radius - grow * radius)
		return
	_outer.scale = Vector3(radius, 1.0, radius)
	var f := maxf(progress, 0.001) * radius
	_fill.scale = Vector3(f, 1.0, f)
	_fill.position = Vector3(0.0, 0.012, 0.0)
