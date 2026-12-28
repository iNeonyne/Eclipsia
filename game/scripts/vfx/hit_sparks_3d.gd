class_name HitSparks3D
extends Node3D
## Pooled directional hit sparks (Playbook 15 §7, 25 §11: contact layer at
## t=0, direction reads, white-gold = Elyra dealt it, purple = corruption
## dealt it). CPUParticles3D: deterministic, no GPU compile hitch, counts
## inside Low/Med budgets (§11 single burst ≤14/≤24/≤40). Plus a brief
## fake-halo contact flash (60-90 ms). No dynamic light, no post glow.

signal finished(sparks: HitSparks3D)

enum Tier { LIGHT, HEAVY, KILL }
enum Source { ELYRA, CORRUPTION }

const COUNTS := {Tier.LIGHT: 12, Tier.HEAVY: 22, Tier.KILL: 34}
const LIFETIME := 0.35
const FLASH_SECONDS := 0.08
const COL_ELYRA := Color(1.0, 0.88, 0.55) ## white core via halo, gold edge
const COL_CORRUPTION := Color(0.72, 0.35, 1.0)

var _particles: CPUParticles3D
var _flash: FakeHalo3D
var _age := 0.0
var _active := false
var tier: Tier = Tier.LIGHT
var source: Source = Source.ELYRA


func _init() -> void:
	_particles = CPUParticles3D.new()
	_particles.emitting = false
	_particles.one_shot = true
	_particles.explosiveness = 0.92
	_particles.lifetime = LIFETIME
	_particles.local_coords = false
	_particles.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE
	_particles.emission_sphere_radius = 0.05
	_particles.spread = 32.0 ## ~64° cone around hit direction (§7.1)
	_particles.gravity = Vector3(0.0, -6.0, 0.0) ## light downward arc
	_particles.damping_min = 4.0
	_particles.damping_max = 7.0 ## fast in, slow out (§1.3)
	_particles.scale_amount_min = 0.02
	_particles.scale_amount_max = 0.045
	var quad := QuadMesh.new()
	quad.size = Vector2(0.09, 0.09)
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	mat.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	mat.albedo_texture = FakeHalo3D.gradient_texture()
	quad.material = mat
	_particles.mesh = quad
	add_child(_particles)
	_flash = FakeHalo3D.new(0.35, Color.WHITE)
	add_child(_flash)
	visible = false


## Fire at this node's position along direction (world, need not be unit).
## amount_ratio is the quality lever (§11); counts never exceed tier cap.
func burst(direction: Vector3, p_tier: Tier = Tier.LIGHT,
		p_source: Source = Source.ELYRA, amount_ratio: float = 1.0) -> int:
	tier = p_tier
	source = p_source
	var count := clampi(int(round(float(COUNTS[tier])
		* clampf(amount_ratio, 0.1, 1.0))), 1, int(COUNTS[tier]))
	_particles.amount = count
	_particles.direction = direction.normalized() \
		if direction.length_squared() > 0.001 else Vector3.RIGHT
	_particles.initial_velocity_min = 2.2 if tier == Tier.LIGHT else 3.2
	_particles.initial_velocity_max = 4.0 if tier == Tier.LIGHT else 5.6
	_particles.color = COL_ELYRA if source == Source.ELYRA else COL_CORRUPTION
	_flash.configure(0.35 if tier == Tier.LIGHT else 0.55,
		Color.WHITE if source == Source.ELYRA else COL_CORRUPTION, 0.8)
	_flash.visible = true
	_age = 0.0
	_active = true
	visible = true
	_particles.restart()
	return count


func is_active() -> bool:
	return _active


func particle_count() -> int:
	return _particles.amount if _active else 0


func update(delta: float) -> void:
	if not _active:
		return
	_age += delta
	if _age >= FLASH_SECONDS:
		_flash.visible = false
	if _age >= LIFETIME + 0.05:
		reset()
		finished.emit(self)


func _process(delta: float) -> void:
	if _active:
		update(delta)


func reset() -> void:
	_active = false
	_age = 0.0
	_particles.emitting = false
	_flash.reset()
	visible = false
