class_name ShardTransformVfx
extends Node3D
## Shard form-transform staging (Playbooks 15 §8, 25 §11): 12 countable
## white shards fly orbit->form slots along curved paths, glint on lock.
## Duration clamped 240-320 ms (task staging window; inside 15 §8.1's
## 0.25-0.45 s assembly proposal, fast enough not to eat the 200 ms input
## buffer — assembly overlaps wind-up, gameplay timing is combat's).
## Stages: GATHER 0-35% (pull in/up), TRAVEL 35-80% (bezier to slot,
## per-shard stagger), LOCK 80-100% (settle + glint). Caller supplies
## from/to local positions (form silhouette is combat/character data;
## no character model here). Fake halo only: no light, no post glow.

signal stage_changed(stage: Stage)
signal finished(vfx: ShardTransformVfx)

enum Stage { IDLE, GATHER, TRAVEL, LOCK, DONE }

const SHARD_COUNT := 12 ## canon countable-shards test
const MIN_MS := 240
const MAX_MS := 320
const GATHER_END := 0.35
const TRAVEL_END := 0.80
const COL_SHARD := Color(0.97, 0.97, 1.0) ## white crystal = Elyra only
const COL_EDGE := Color(1.0, 0.85, 0.45) ## pale gold edge

var duration_ms := 280
var stage: Stage = Stage.IDLE

var _shards: Array[MeshInstance3D] = []
var _halo: FakeHalo3D
var _from: Array[Vector3] = []
var _to: Array[Vector3] = []
var _elapsed_ms := 0.0
var _active := false


func _init() -> void:
	var mesh := _crystal_mesh()
	var mat := StandardMaterial3D.new()
	mat.albedo_color = COL_SHARD
	mat.emission_enabled = true
	mat.emission = COL_EDGE
	mat.emission_energy_multiplier = 0.35 ## emissive, not a light (24 §8)
	mat.roughness = 0.25
	for i in SHARD_COUNT:
		var mi := MeshInstance3D.new()
		mi.mesh = mesh
		mi.material_override = mat
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		# 4 large / 5 medium / 3 small family (canon shard size counts).
		var s := 1.25 if i < 4 else (1.0 if i < 9 else 0.7)
		mi.scale = Vector3.ONE * s
		add_child(mi)
		_shards.append(mi)
	_halo = FakeHalo3D.new(0.9, COL_EDGE)
	add_child(_halo)
	visible = false


static func _crystal_mesh() -> ArrayMesh:
	# Elongated octahedron: countable crystal silhouette, 8 faces.
	var top := Vector3(0, 0.22, 0)
	var bot := Vector3(0, -0.22, 0)
	var ring: Array[Vector3] = [Vector3(0.07, 0, 0), Vector3(0, 0, 0.07),
		Vector3(-0.07, 0, 0), Vector3(0, 0, -0.07)]
	var verts := PackedVector3Array()
	for i in 4:
		var a: Vector3 = ring[i]
		var b: Vector3 = ring[(i + 1) % 4]
		verts.append_array([top, b, a, bot, a, b])
	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh


static func clamp_duration_ms(ms: int) -> int:
	return clampi(ms, MIN_MS, MAX_MS)


static func stage_at(progress: float) -> Stage:
	if progress <= 0.0:
		return Stage.GATHER
	if progress < GATHER_END:
		return Stage.GATHER
	if progress < TRAVEL_END:
		return Stage.TRAVEL
	if progress < 1.0:
		return Stage.LOCK
	return Stage.DONE


## from/to: exactly SHARD_COUNT local positions each. Returns false (no
## partial staging) on a bad slot set.
func play(from_positions: Array, to_positions: Array, ms: int = 280) -> bool:
	if from_positions.size() != SHARD_COUNT \
			or to_positions.size() != SHARD_COUNT:
		return false
	_from.clear()
	_to.clear()
	for i in SHARD_COUNT:
		_from.append(from_positions[i] as Vector3)
		_to.append(to_positions[i] as Vector3)
	duration_ms = clamp_duration_ms(ms)
	_elapsed_ms = 0.0
	_active = true
	visible = true
	_halo.visible = true
	_set_stage(Stage.GATHER)
	_apply(0.0)
	return true


func progress() -> float:
	return clampf(_elapsed_ms / float(duration_ms), 0.0, 1.0) if _active \
		or stage == Stage.DONE else 0.0


func is_active() -> bool:
	return _active


func shard_position(i: int) -> Vector3:
	return _shards[i].position


func update(delta: float) -> void:
	if not _active:
		return
	_elapsed_ms += delta * 1000.0
	var p := progress()
	_apply(p)
	_set_stage(stage_at(p))
	if p >= 1.0:
		_active = false
		_halo.set_intensity(0.35) ## lock glint settles, shards stay readable
		finished.emit(self)


func _process(delta: float) -> void:
	if _active:
		update(delta)


func _set_stage(s: Stage) -> void:
	if s != stage:
		stage = s
		stage_changed.emit(s)


func _apply(p: float) -> void:
	for i in SHARD_COUNT:
		# Stagger: shard i starts TRAVEL slightly after shard i-1.
		var local := clampf((p - 0.012 * i) / (1.0 - 0.012 * (SHARD_COUNT - 1)),
			0.0, 1.0)
		var gather := _from[i].lerp(Vector3(0, 0.55, 0), 0.45)
		var pos: Vector3
		if local < GATHER_END:
			var t := _ease_out(local / GATHER_END)
			pos = _from[i].lerp(gather, t)
		elif local < TRAVEL_END:
			var t := _ease_out((local - GATHER_END) / (TRAVEL_END - GATHER_END))
			var mid := gather.lerp(_to[i], 0.5) + Vector3(0, 0.35, 0)
			pos = gather.lerp(mid, t).lerp(mid.lerp(_to[i], t), t) ## quadratic bezier
		else:
			var t := (local - TRAVEL_END) / (1.0 - TRAVEL_END)
			pos = _to[i] + Vector3(0, 0.03 * (1.0 - t), 0) ## settle, no pop
		_shards[i].position = pos
		_shards[i].rotation.y = local * TAU * 0.5
	_halo.position = Vector3(0, 0.55, 0)
	# Halo swells at lock (glint), dim during travel so shards are the show.
	_halo.set_intensity(0.45 if p < TRAVEL_END else 1.0)


static func _ease_out(t: float) -> float:
	return 1.0 - pow(1.0 - clampf(t, 0.0, 1.0), 3.0)


func reset() -> void:
	_active = false
	stage = Stage.IDLE
	_elapsed_ms = 0.0
	_halo.reset()
	visible = false
