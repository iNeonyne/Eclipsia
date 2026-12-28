class_name VfxManager
extends Node3D
## Pooled VFX (Playbook 15 §11/§12): prewarmed pools, checkout/configure/
## auto-return, no per-hit instancing. Stealing: oldest hit-sparks/halo
## only — NEVER a telegraph or shard transform (pool empty there = design
## bug, fail loud via pool_exhausted). Quality tier scales amount_ratio
## and ambient counts; telegraph edge/fill and shard count never scale.
## Fake halos only: post glow OFF on Low (and not enabled here at any
## tier), no dynamic lights — day/night+lights are roadmap only.

signal pool_exhausted(kind: StringName)

enum Quality { LOW, MEDIUM, HIGH }

const POOL_SIZES := {&"hit_sparks": 16, &"telegraph": 6, &"sanctuary": 4,
	&"shard_transform": 2, &"halo": 12, &"surface": 12}
const AMOUNT_RATIO := {Quality.LOW: 0.55, Quality.MEDIUM: 1.0, Quality.HIGH: 1.0}
const SURFACE_KINDS: Array[StringName] = [&"dust", &"leaf", &"splash",
	&"corruption_mote"]

var quality: Quality = Quality.MEDIUM

var _pools: Dictionary = {} ## kind -> Array[Node3D]
var _checkout_order: Dictionary = {} ## kind -> Array[Node3D] oldest first
var _surface: Array[CPUParticles3D] = []
var _surface_age: Dictionary = {}
var _prewarmed := false


func _ready() -> void:
	prewarm()


func prewarm() -> void:
	if _prewarmed:
		return
	_prewarmed = true
	for kind: StringName in POOL_SIZES:
		_pools[kind] = []
		_checkout_order[kind] = []
		for i in int(POOL_SIZES[kind]):
			var node := _make(kind)
			add_child(node)
			(_pools[kind] as Array).append(node)


func _make(kind: StringName) -> Node3D:
	match kind:
		&"hit_sparks":
			var n := HitSparks3D.new()
			n.finished.connect(func(s: HitSparks3D) -> void: _release(&"hit_sparks", s))
			return n
		&"telegraph":
			var n := TelegraphMarker3D.new()
			n.finished.connect(func(m: TelegraphMarker3D) -> void: _release(&"telegraph", m))
			return n
		&"sanctuary":
			return SanctuaryGlow3D.new()
		&"shard_transform":
			return ShardTransformVfx.new()
		&"halo":
			var h := FakeHalo3D.new()
			h.visible = false
			return h
		&"surface":
			var p := _make_surface_particles()
			_surface.append(p)
			return p
	return Node3D.new()


func _make_surface_particles() -> CPUParticles3D:
	var p := CPUParticles3D.new()
	p.emitting = false
	p.one_shot = true
	p.explosiveness = 0.85
	p.lifetime = 0.5
	p.amount = 10
	p.local_coords = false
	p.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE
	p.emission_sphere_radius = 0.18
	p.spread = 55.0
	p.visible = false
	var quad := QuadMesh.new()
	quad.size = Vector2(0.08, 0.08)
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	mat.albedo_texture = FakeHalo3D.gradient_texture()
	quad.material = mat
	p.mesh = quad
	return p


func _checkout(kind: StringName) -> Node3D:
	prewarm()
	for node: Node3D in _pools[kind]:
		if not _is_busy(kind, node):
			(_checkout_order[kind] as Array).append(node)
			return node
	if kind in [&"hit_sparks", &"halo", &"surface"]:
		var oldest: Node3D = (_checkout_order[kind] as Array).pop_front()
		_reset_node(oldest)
		(_checkout_order[kind] as Array).append(oldest)
		return oldest
	pool_exhausted.emit(kind) ## telegraph/transform/sanctuary: fail loud
	push_warning("VfxManager pool exhausted: " + String(kind))
	return null


func _is_busy(kind: StringName, node: Node3D) -> bool:
	if kind == &"surface":
		return _surface_age.has(node)
	return (_checkout_order[kind] as Array).has(node)


func _release(kind: StringName, node: Node3D) -> void:
	(_checkout_order[kind] as Array).erase(node)
	_reset_node(node)


func _reset_node(node: Node3D) -> void:
	if node.has_method("reset"):
		node.call("reset")
	else:
		node.visible = false
	if node is CPUParticles3D:
		(node as CPUParticles3D).emitting = false
		_surface_age.erase(node)


## --- Public spawn API (combat/world send events, never pool nodes) ---

func spawn_hit_sparks(position: Vector3, direction: Vector3,
		tier: HitSparks3D.Tier = HitSparks3D.Tier.LIGHT,
		source: HitSparks3D.Source = HitSparks3D.Source.ELYRA) -> HitSparks3D:
	var n := _checkout(&"hit_sparks") as HitSparks3D
	if n == null:
		return null
	n.position = position
	n.burst(direction, tier, source, float(AMOUNT_RATIO[quality]))
	return n


func spawn_telegraph(position: Vector3, shape: TelegraphMarker3D.Shape,
		radius: float, facing_yaw: float = 0.0, width: float = 1.0,
		angle_deg: float = 70.0, inner_ratio: float = 0.55,
		player_owned: bool = false,
		signature: bool = false) -> TelegraphMarker3D:
	var n := _checkout(&"telegraph") as TelegraphMarker3D
	if n == null:
		return null
	n.position = position
	n.rotation.y = facing_yaw
	n.configure(shape, radius, width, angle_deg, inner_ratio, player_owned, signature)
	return n


func spawn_sanctuary_glow(position: Vector3, radius: float = 2.2,
		intensity: float = 1.0) -> SanctuaryGlow3D:
	var n := _checkout(&"sanctuary") as SanctuaryGlow3D
	if n == null:
		return null
	n.position = position
	n.activate(radius, intensity * (0.8 if quality == Quality.LOW else 1.0))
	return n


func spawn_shard_transform(position: Vector3, from_positions: Array,
		to_positions: Array, ms: int = 280) -> ShardTransformVfx:
	var n := _checkout(&"shard_transform") as ShardTransformVfx
	if n == null:
		return null
	n.position = position
	if not n.play(from_positions, to_positions, ms):
		_release(&"shard_transform", n)
		return null
	return n


func spawn_halo(position: Vector3, radius: float = 1.0,
		color: Color = Color(1.0, 0.9, 0.65), alpha: float = 0.55) -> FakeHalo3D:
	var n := _checkout(&"halo") as FakeHalo3D
	if n == null:
		return null
	n.position = position
	n.configure(radius, color, alpha)
	n.visible = true
	return n


## Surface-response particles (99): dust/leaf/splash/corruption_mote.
func spawn_surface(kind: StringName, position: Vector3) -> bool:
	if not SURFACE_KINDS.has(kind):
		return false
	var p := _checkout(&"surface") as CPUParticles3D
	if p == null:
		return false
	p.position = position + Vector3(0, 0.06, 0)
	match kind:
		&"dust":
			p.color = Color(0.75, 0.68, 0.58, 0.5)
			p.direction = Vector3.UP
			p.gravity = Vector3(0, -0.6, 0)
			p.initial_velocity_min = 0.4
			p.initial_velocity_max = 0.9
		&"leaf":
			p.color = Color(0.45, 0.62, 0.32, 0.8)
			p.direction = Vector3(0.4, 1, 0)
			p.gravity = Vector3(0, -1.2, 0)
			p.initial_velocity_min = 0.5
			p.initial_velocity_max = 1.1
		&"splash":
			p.color = Color(0.65, 0.82, 0.95, 0.85)
			p.direction = Vector3.UP
			p.gravity = Vector3(0, -7.0, 0)
			p.initial_velocity_min = 1.2
			p.initial_velocity_max = 2.2
		&"corruption_mote":
			p.color = Color(0.6, 0.3, 0.95, 0.7)
			p.direction = Vector3.UP
			p.gravity = Vector3(0, 0.3, 0) ## slow sink/rise, dim (§9.1)
			p.initial_velocity_min = 0.15
			p.initial_velocity_max = 0.4
	p.amount = int(round(10.0 * float(AMOUNT_RATIO[quality])))
	p.visible = true
	_surface_age[p] = 0.0
	p.restart()
	return true


func release(node: Node3D) -> void:
	for kind: StringName in _pools:
		if (_pools[kind] as Array).has(node):
			_release(kind, node)
			return


func active_count(kind: StringName) -> int:
	prewarm()
	if kind == &"surface":
		return _surface_age.size()
	return (_checkout_order.get(kind, []) as Array).size()


func stats() -> Dictionary:
	var out := {"quality": quality, "post_glow_low": FakeHalo3D.POST_GLOW_LOW,
		"dynamic_lights": 0}
	for kind: StringName in POOL_SIZES:
		out[String(kind) + "_active"] = active_count(kind)
		out[String(kind) + "_pool"] = int(POOL_SIZES[kind])
	return out


func update(delta: float) -> void:
	for p: CPUParticles3D in _surface_age.keys():
		_surface_age[p] = float(_surface_age[p]) + delta
		if float(_surface_age[p]) >= 0.6:
			_release(&"surface", p)


func _process(delta: float) -> void:
	if _prewarmed:
		update(delta)


func clear_all() -> void:
	prewarm()
	for kind: StringName in _pools:
		for node: Node3D in (_pools[kind] as Array).duplicate():
			_release(kind, node)
		(_checkout_order[kind] as Array).clear()
	_surface_age.clear()
