class_name Combat3DShardRig
extends Node3D
## Elyra's 12 white shards (Playbook 70): exactly 12 instances in ONE
## MultiMeshInstance3D (one draw call), visual only — no bodies/Areas.
## Allocations (70 §4.3): Dual 6+6 clusters, Sword 10 blade + 2
## counterweight orbit, Scythe 9 crescent + 3 inner counter-arc.
## Switches lerp from a snapshot over ~0.25 s and never gate input
## (70 §0.3). Ultimate enhancement widens spacing (70 §10.1).

enum State { ORBIT, DUAL, SWORD, SCYTHE }

const SHARD_COUNT := 12
const ASSEMBLY_TIME := 0.25
const ENHANCED_SPREAD := 1.2 ## ult spacing read (Scythe +20%, 70 §10)
## Graded pool 4L/5M/3S (canon §32.7 sizes; count legitimacy is a
## Neonyne gate, KI-06 — sizes only here). Base crystal 0.62 m long:
## old 0.42 m box slivers read as specks at ortho size 12.
const SHARD_SCALES: Array[float] = [1.3, 1.3, 1.3, 1.3,
		1.0, 1.0, 1.0, 1.0, 1.0, 0.72, 0.72, 0.72]
const SHARD_LENGTH := 0.62

var state: int = State.ORBIT
var assembly_t: float = 0.0 ## 0 = just switched, 1 = locked in form
var enhanced: bool = false
var _from: Array[Vector3] = []
var _time: float = 0.0
var _mmi: MultiMeshInstance3D
var _positions: Array[Vector3] = []

func _ready() -> void:
	_build()

func _build() -> void:
	if _mmi != null:
		return
	var mesh := _crystal_mesh() # elongated octahedron, not a box
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(1, 1, 1)
	mat.emission_enabled = true
	mat.emission = Color(1.0, 0.95, 0.85) # white-gold family (70)
	mat.emission_energy_multiplier = 0.7
	mesh.surface_set_material(0, mat)
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.mesh = mesh
	mm.instance_count = SHARD_COUNT
	_mmi = MultiMeshInstance3D.new()
	_mmi.multimesh = mm
	_mmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_mmi)
	for i in SHARD_COUNT:
		_from.append(orbit_pos(i))
	_refresh()

func set_form(next: int) -> void:
	_build()
	if state == next and assembly_t >= 0.999:
		return
	_from = shard_positions()
	if _from.size() != SHARD_COUNT:
		_from.clear()
		for i in SHARD_COUNT:
			_from.append(orbit_pos(i))
	state = next
	assembly_t = 0.0

func set_dual() -> void:
	set_form(State.DUAL)

func set_sword() -> void:
	set_form(State.SWORD)

func set_scythe() -> void:
	set_form(State.SCYTHE)

func set_orbit() -> void:
	set_form(State.ORBIT)

func set_enhanced(on: bool) -> void:
	enhanced = on
	_refresh()

func is_assembled() -> bool:
	return assembly_t >= 0.999

func shard_count() -> int:
	return SHARD_COUNT

func shard_positions() -> Array[Vector3]:
	if _positions.size() != SHARD_COUNT:
		_build()
	return _positions.duplicate()

## Local-space target for shard i. Facing = -Z local.
func orbit_pos(i: int) -> Vector3:
	var a := TAU * float(i) / float(SHARD_COUNT) + _time * 1.6
	return Vector3(cos(a) * 0.85, 1.25 + sin(_time * 2.2 + float(i)) * 0.12,
			sin(a) * 0.85)

func dual_pos(i: int) -> Vector3:
	# Two blades: shards 0-5 left, 6-11 right; forward lines of 6
	# crystals with gaps so a freeze-frame counts them (70 §0.1).
	var side := -1.0 if i < 6 else 1.0
	var k := i % 6
	return Vector3(side * 0.55, 1.05 + float(k) * 0.03,
			-0.35 - float(k) * 0.24)

func sword_pos(i: int) -> Vector3:
	if i < 10: # one long aligned blade line, slight tip rise
		return Vector3(0.35, 1.05 + float(i) * 0.045,
				-0.3 - float(i) * 0.21)
	# 2 counterweight shards orbit the off-shoulder, off the blade line.
	var a := _time * 2.4 + float(i - 10) * PI
	return Vector3(-0.75 + cos(a) * 0.22, 1.45 + sin(a) * 0.18,
			0.25 + sin(a) * 0.22)

func scythe_pos(i: int) -> Vector3:
	if i < 9: # wide crescent, empty centre is the read (70 §4.3)
		var a := deg_to_rad(-105.0 + float(i) * 26.25)
		return Vector3(sin(a) * 1.25, 1.3 + cos(a) * 0.25,
				-0.55 - cos(a) * 0.85)
	# 3 inner counter-arc shards imply the grip point; no shaft.
	var b := deg_to_rad(-50.0 + float(i - 9) * 50.0)
	return Vector3(sin(b) * 0.45, 1.05, -0.15 - cos(b) * 0.3)

func target_pos(i: int) -> Vector3:
	var p: Vector3
	match state:
		State.DUAL:
			p = dual_pos(i)
		State.SWORD:
			p = sword_pos(i)
		State.SCYTHE:
			p = scythe_pos(i)
		_:
			p = orbit_pos(i)
	if enhanced and state != State.ORBIT:
		p.x *= ENHANCED_SPREAD
		p.z *= ENHANCED_SPREAD
	return p

func tick(delta: float) -> void:
	_build()
	_time += delta
	if assembly_t < 1.0:
		assembly_t = move_toward(assembly_t, 1.0, delta / ASSEMBLY_TIME)
	_refresh()

func _refresh() -> void:
	if _mmi == null:
		return
	_positions.clear()
	var ease_t := assembly_t * assembly_t * (3.0 - 2.0 * assembly_t)
	for i in SHARD_COUNT:
		var p := _from[i].lerp(target_pos(i), ease_t)
		_positions.append(p)
		var orbit_basis := Basis(Vector3.UP, -TAU * float(i) / SHARD_COUNT) \
				* Basis(Vector3.RIGHT, deg_to_rad(25.0))
		var form_basis := Basis(Vector3.RIGHT, deg_to_rad(78.0))
		if state == State.SCYTHE:
			form_basis = Basis(Vector3.UP, deg_to_rad(-60.0 + float(i) * 15.0)) \
					* Basis(Vector3.RIGHT, deg_to_rad(60.0))
		var b := orbit_basis.slerp(form_basis, ease_t) \
				if state != State.ORBIT else orbit_basis
		b = b.scaled(Vector3.ONE * SHARD_SCALES[i])
		_mmi.multimesh.set_instance_transform(i, Transform3D(b, p))


func shard_scale(i: int) -> float:
	return SHARD_SCALES[clampi(i, 0, SHARD_COUNT - 1)]


## Diamond crystal: top/bottom points + 4 equator verts, flat faces.
static func _crystal_mesh() -> ArrayMesh:
	var h := SHARD_LENGTH * 0.5
	var r := 0.085
	var top := Vector3(0, h, 0)
	var bot := Vector3(0, -h, 0)
	var eq: Array[Vector3] = [Vector3(r, 0, 0), Vector3(0, 0, r),
			Vector3(-r, 0, 0), Vector3(0, 0, -r)]
	var verts := PackedVector3Array()
	var normals := PackedVector3Array()
	for k in 4:
		var a: Vector3 = eq[k]
		var b: Vector3 = eq[(k + 1) % 4]
		for tri: Array in [[top, b, a], [bot, a, b]]:
			var n: Vector3 = (tri[1] - tri[0]).cross(
					tri[2] - tri[0]).normalized()
			for v: Vector3 in tri:
				verts.append(v)
				normals.append(n)
	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = normals
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh
