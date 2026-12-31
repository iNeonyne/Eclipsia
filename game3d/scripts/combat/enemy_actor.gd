class_name EnemyActor
extends CharacterBody3D
## Lane A corrupted remnant shardling (~1.5m), code primitives only,
## no external assets. CombatGreybox owns frame data/HP; this actor only
## illustrates the phase it is told: idle/telegraph/active/recovery,
## plus broken (overlay, persists across move phases until cleared)
## and down (terminal until reset_actor). RED telegraph sector only
## while telegraphing. Safe to call the API before or after add_child:
## visuals build lazily on first use. Candidate, not final art.

const PHASES := ["idle", "telegraph", "active", "recovery", "broken", "down"]
const BODY_COLOR := Color(0.16, 0.08, 0.24)       # dark violet
const DARK_COLOR := Color(0.05, 0.04, 0.09)       # near black
const CRYSTAL_COLOR := Color(0.34, 0.13, 0.50)    # corrupted violet
const CORE_COLOR := Color(0.85, 0.05, 0.10)       # crimson core/eyes
const TELEGRAPH_COLOR := Color(1.0, 0.04, 0.04)   # RED only, owner lock
const TELEGRAPH_HALF_ANGLE := deg_to_rad(55.0)
const TELEGRAPH_R_IN := 0.3
const TELEGRAPH_R_OUT := 1.7

var alive := true
var home_position := Vector3.ZERO

var _phase := "idle"
var _telegraph01 := 0.0
var _broken := false
var _built := false
var _time := 0.0
var _flash := 0.0

var _visual: Node3D
var _right_claw_pivot: Node3D
var _right_claw: MeshInstance3D
var _telegraph: Node3D
var _collision: CollisionShape3D
var _mat_body: StandardMaterial3D
var _mat_dark: StandardMaterial3D
var _mat_crystal: StandardMaterial3D
var _mat_core: StandardMaterial3D
var _mat_telegraph: StandardMaterial3D
var _mat_telegraph_rim: StandardMaterial3D


func _ready() -> void:
	_ensure_built()
	_apply_state()


func _process(delta: float) -> void:
	_time += delta
	if _flash > 0.0:
		_flash = maxf(0.0, _flash - delta * 3.5)
	if _built:
		_apply_state()


## Place at home (world space when inside the tree).
func setup(home: Vector3) -> void:
	_ensure_built()
	home_position = home
	if is_inside_tree():
		global_position = home
	else:
		position = home
	_apply_state()


func combat_phase() -> String:
	return _phase


func is_broken() -> bool:
	return _broken


## phase: idle/telegraph/active/recovery/broken/down.
## telegraph01 is 0..1 progress through the telegraph window.
## Broken is an overlay: move phases keep changing underneath it.
## Stale phases after down are ignored until reset_actor().
func set_combat_phase(phase: String, telegraph01: float = 0.0) -> void:
	_ensure_built()
	if not alive:
		return
	if phase not in PHASES:
		return
	if phase == "down":
		set_down()
		return
	if phase == "broken":
		_broken = true
	_phase = phase
	_telegraph01 = clampf(telegraph01, 0.0, 1.0)
	_apply_state()


func flash_hit() -> void:
	_ensure_built()
	if not alive:
		return
	_flash = 1.0
	_apply_state()


func set_broken(value: bool) -> void:
	_ensure_built()
	if not alive:
		return
	_broken = value
	if not value and _phase == "broken":
		_phase = "idle"
	_apply_state()


func set_down() -> void:
	_ensure_built()
	alive = false
	_broken = false
	_phase = "down"
	_telegraph01 = 0.0
	_flash = 0.0
	velocity = Vector3.ZERO
	_set_collision_disabled(true)
	_apply_state()


func reset_actor() -> void:
	_ensure_built()
	alive = true
	_broken = false
	_phase = "idle"
	_telegraph01 = 0.0
	_flash = 0.0
	velocity = Vector3.ZERO
	rotation = Vector3.ZERO
	if is_inside_tree():
		global_position = home_position
	else:
		position = home_position
	_set_collision_disabled(false)
	_apply_state()


## Yaw toward a world point (forward is -Z). dt <= 0 snaps.
func face_toward(pos: Vector3, dt: float) -> void:
	if not alive:
		return
	var origin := global_position if is_inside_tree() else position
	var to := pos - origin
	to.y = 0.0
	if to.length_squared() < 0.0001:
		return
	var target_yaw := atan2(-to.x, -to.z)
	if dt <= 0.0:
		rotation.y = target_yaw
	else:
		var weight := 1.0 - exp(-10.0 * dt)
		rotation.y = lerp_angle(rotation.y, target_yaw, weight)


func _set_collision_disabled(disabled: bool) -> void:
	if _collision == null:
		return
	if is_inside_tree():
		_collision.set_deferred("disabled", disabled)
	else:
		_collision.disabled = disabled


func _apply_state() -> void:
	if not _built:
		return
	_apply_pose()
	_apply_materials()


func _apply_pose() -> void:
	var pos := Vector3.ZERO
	var rot := Vector3.ZERO
	var claw_pivot_x := 0.0
	var claw_scale := 1.0
	match _phase:
		"idle":
			pos.y = sin(_time * 2.2) * 0.035
			rot.z = sin(_time * 1.7) * 0.03
			claw_pivot_x = sin(_time * 2.2) * 0.06
		"telegraph":
			# Crouch deepens and right claw winds up as telegraph01 -> 1.
			pos.y = -0.04 - 0.08 * _telegraph01
			rot.x = -0.08 - 0.14 * _telegraph01
			claw_pivot_x = lerpf(0.3, 2.2, _telegraph01)
		"active":
			pos = Vector3(0.0, -0.05, -0.38)  # lunge forward (-Z)
			rot.x = -0.32
			claw_pivot_x = 0.9  # claw swept forward-down
			claw_scale = 1.35
		"recovery":
			pos.y = -0.09
			rot.x = -0.10
			claw_pivot_x = 0.25
		"broken":
			pos.y = -0.13
			rot.x = -0.22
			rot.z = 0.10
			claw_pivot_x = 0.35
		"down":
			pos = Vector3(-0.5, 0.14, 0.0)
			rot.z = -1.38  # collapsed onto its side
			claw_pivot_x = 0.4
	if _broken and _phase not in ["broken", "down"]:
		# Broken slump overlays whatever move phase is underneath.
		pos.y -= 0.07
		rot.x -= 0.08
		rot.z += 0.10
	_visual.position = pos
	_visual.rotation = rot
	_right_claw_pivot.rotation.x = claw_pivot_x
	_right_claw.scale = Vector3.ONE * claw_scale
	# RED sector: visible ONLY while telegraphing, grows with progress.
	_telegraph.visible = alive and _phase == "telegraph"
	var s := lerpf(0.45, 1.0, _telegraph01)
	_telegraph.scale = Vector3(s, 1.0, s)


func _apply_materials() -> void:
	var body := BODY_COLOR
	var dark := DARK_COLOR
	var crystal := CRYSTAL_COLOR
	var core := CORE_COLOR
	var core_energy := 2.0
	if _broken:
		# Desaturated and dim, core flickers while broken.
		body = body.lerp(Color(0.18, 0.18, 0.20), 0.75)
		dark = dark.lerp(Color(0.12, 0.12, 0.13), 0.6)
		crystal = crystal.lerp(Color(0.20, 0.18, 0.22), 0.75)
		core = core.lerp(Color(0.25, 0.05, 0.06), 0.6)
		var flicker := 0.6 + 0.4 * sin(_time * 23.0) * sin(_time * 7.3)
		core_energy = 0.9 * clampf(flicker, 0.15, 1.0)
	if not alive:
		body = body.lerp(Color(0.10, 0.10, 0.11), 0.7)
		crystal = crystal.lerp(Color(0.14, 0.13, 0.16), 0.8)
		core = Color(0.16, 0.03, 0.04)
		core_energy = 0.05  # near-off
	if _flash > 0.0:
		body = body.lerp(Color.WHITE, _flash * 0.85)
		dark = dark.lerp(Color.WHITE, _flash * 0.7)
		crystal = crystal.lerp(Color.WHITE, _flash * 0.8)
		core = core.lerp(Color.WHITE, _flash * 0.6)
		core_energy += _flash * 2.0
	_mat_body.albedo_color = body
	_mat_body.emission = body
	_mat_body.emission_energy_multiplier = 0.15 + _flash * 1.2
	_mat_dark.albedo_color = dark
	_mat_crystal.albedo_color = crystal
	_mat_crystal.emission = crystal
	_mat_crystal.emission_energy_multiplier = 0.35 + _flash
	_mat_core.albedo_color = core
	_mat_core.emission = core
	_mat_core.emission_energy_multiplier = core_energy
	# Telegraph alpha fills/pulses with progress.
	var pulse := sin(_time * 12.0) * 0.06
	var fill_alpha := clampf(0.28 + 0.30 * _telegraph01 + pulse, 0.15, 0.65)
	_mat_telegraph.albedo_color = Color(TELEGRAPH_COLOR, fill_alpha)
	_mat_telegraph_rim.albedo_color = Color(TELEGRAPH_COLOR,
			clampf(0.75 + 0.2 * _telegraph01 + pulse, 0.5, 1.0))


func _ensure_built() -> void:
	if _built:
		return
	_built = true
	_mat_body = _make_material(BODY_COLOR, true)
	_mat_dark = _make_material(DARK_COLOR, false)
	_mat_crystal = _make_material(CRYSTAL_COLOR, true)
	_mat_core = _make_material(CORE_COLOR, true)
	_mat_telegraph = _make_flat_material(Color(TELEGRAPH_COLOR, 0.3), 2)
	_mat_telegraph_rim = _make_flat_material(Color(TELEGRAPH_COLOR, 0.85), 3)

	_visual = Node3D.new()
	_visual.name = "Visual"
	add_child(_visual)

	# Tapered torso + pelvis + shard tail (forward is -Z, tail trails +Z).
	_add_mesh(_visual, _cylinder(0.16, 0.30, 0.75, 7), _mat_body,
			Vector3(0, 0.80, 0))
	_add_mesh(_visual, _cylinder(0.28, 0.12, 0.35, 7), _mat_dark,
			Vector3(0, 0.42, 0.02))
	_add_mesh(_visual, _cylinder(0.10, 0.01, 0.85, 6), _mat_dark,
			Vector3(0, 0.30, 0.36), Vector3(deg_to_rad(-60.0), 0, 0))
	# Head, crimson eyes, chest core.
	_add_mesh(_visual, _sphere(0.18), _mat_dark, Vector3(0, 1.34, 0),
			Vector3.ZERO, Vector3(0.9, 1.05, 1.0))
	_add_mesh(_visual, _sphere(0.028), _mat_core, Vector3(-0.065, 1.38, -0.155))
	_add_mesh(_visual, _sphere(0.028), _mat_core, Vector3(0.065, 1.38, -0.155))
	_add_mesh(_visual, _sphere(0.09), _mat_core, Vector3(0, 0.92, -0.24),
			Vector3.ZERO, Vector3(1.0, 1.25, 0.55))
	# Four crystal spine spikes, bases embedded in the back (+Z).
	var spike_data := [
		[Vector3(-0.05, 0.72, 0.24), 0.34],
		[Vector3(0.05, 0.92, 0.22), 0.44],
		[Vector3(-0.04, 1.10, 0.18), 0.50],
		[Vector3(0.03, 1.26, 0.14), 0.40],
	]
	for entry in spike_data:
		_add_mesh(_visual, _cylinder(0.0, 0.055, float(entry[1]), 5),
				_mat_crystal, entry[0], Vector3(0.7, 0, 0))
	# Left claw: static. Right claw: pivoted at the shoulder for swipes.
	_add_mesh(_visual, _cylinder(0.045, 0.06, 0.5, 6), _mat_body,
			Vector3(-0.38, 0.88, 0), Vector3(0, 0, -0.5))
	_add_mesh(_visual, _cylinder(0.0, 0.09, 0.34, 6), _mat_crystal,
			Vector3(-0.50, 0.60, -0.05), Vector3(0, 0, PI + 0.3),
			Vector3(1.0, 1.0, 0.55))
	_right_claw_pivot = Node3D.new()
	_right_claw_pivot.name = "RightClawPivot"
	_right_claw_pivot.position = Vector3(0.30, 1.06, 0)
	_visual.add_child(_right_claw_pivot)
	_add_mesh(_right_claw_pivot, _cylinder(0.045, 0.06, 0.5, 6), _mat_body,
			Vector3(0.10, -0.20, 0), Vector3(0, 0, 0.5))
	_right_claw = _add_mesh(_right_claw_pivot,
			_cylinder(0.0, 0.09, 0.34, 6), _mat_crystal,
			Vector3(0.22, -0.48, -0.05), Vector3(0, 0, PI - 0.3),
			Vector3(1.0, 1.0, 0.55))

	# Contact shadow ellipse (stays flat, outside the bobbing visual).
	var shadow := _add_mesh(self, _cylinder(0.42, 0.42, 0.012, 24),
			_make_flat_material(Color(0, 0, 0, 0.38), 1),
			Vector3(0, 0.008, 0.05), Vector3.ZERO, Vector3(1.0, 1.0, 0.72))
	shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

	# RED telegraph: flat annulus sector, forward -Z, +/-55 degrees.
	_telegraph = Node3D.new()
	_telegraph.name = "Telegraph"
	_telegraph.visible = false
	add_child(_telegraph)
	var fill := _add_mesh(_telegraph,
			_sector_mesh(TELEGRAPH_R_IN, TELEGRAPH_R_OUT), _mat_telegraph,
			Vector3(0, 0.02, 0))
	fill.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var rim := _add_mesh(_telegraph,
			_sector_mesh(TELEGRAPH_R_OUT - 0.12, TELEGRAPH_R_OUT),
			_mat_telegraph_rim, Vector3(0, 0.025, 0))
	rim.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

	# Capsule bottom sits at the origin (feet), top at 1.3m.
	_collision = CollisionShape3D.new()
	_collision.name = "Collision"
	var capsule := CapsuleShape3D.new()
	capsule.radius = 0.34
	capsule.height = 1.3
	_collision.shape = capsule
	_collision.position = Vector3(0, 0.65, 0)
	add_child(_collision)


func _make_material(color: Color, emissive: bool) -> StandardMaterial3D:
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mat.roughness = 0.85
	if emissive:
		mat.emission_enabled = true
		mat.emission = color
		mat.emission_energy_multiplier = 0.2
	return mat


func _make_flat_material(color: Color, priority: int) -> StandardMaterial3D:
	var mat := StandardMaterial3D.new()
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.albedo_color = color
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	mat.render_priority = priority
	return mat


func _cylinder(top_r: float, bottom_r: float, height: float,
		segments: int) -> CylinderMesh:
	var mesh := CylinderMesh.new()
	mesh.top_radius = top_r
	mesh.bottom_radius = bottom_r
	mesh.height = height
	mesh.radial_segments = segments
	return mesh


func _sphere(radius: float) -> SphereMesh:
	var mesh := SphereMesh.new()
	mesh.radius = radius
	mesh.height = radius * 2.0
	mesh.radial_segments = 12
	mesh.rings = 8
	return mesh


func _add_mesh(parent: Node, mesh: Mesh, mat: Material, pos: Vector3,
		rot: Vector3 = Vector3.ZERO,
		scl: Vector3 = Vector3.ONE) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	mi.material_override = mat
	mi.position = pos
	mi.rotation = rot
	mi.scale = scl
	parent.add_child(mi)
	return mi


## Flat annulus sector around forward -Z, +/-55 degrees, normal up.
func _sector_mesh(r_in: float, r_out: float) -> ArrayMesh:
	var segments := 24
	var verts := PackedVector3Array()
	var normals := PackedVector3Array()
	for i in segments:
		var a0 := lerpf(-TELEGRAPH_HALF_ANGLE, TELEGRAPH_HALF_ANGLE,
				float(i) / segments)
		var a1 := lerpf(-TELEGRAPH_HALF_ANGLE, TELEGRAPH_HALF_ANGLE,
				float(i + 1) / segments)
		var d0 := Vector3(sin(a0), 0, -cos(a0))
		var d1 := Vector3(sin(a1), 0, -cos(a1))
		verts.append_array([d0 * r_in, d0 * r_out, d1 * r_out,
				d0 * r_in, d1 * r_out, d1 * r_in])
		for j in 6:
			normals.append(Vector3.UP)
	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = normals
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh
