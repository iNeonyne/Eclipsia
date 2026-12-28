class_name SanctuaryGlow3D
extends Node3D
## Sanctuary glow (Playbooks 15 §9.2, 24 §8/§16): white+gold, steady,
## vertical — safe reads from colour+shape alone. Fake halos + crossed
## additive pillar quads + ground ring + slow rising motes. NO OmniLight
## and NO post glow: dynamic lights/day-night are roadmap only, fake
## spill first. Never flickers (steady = safe, 24 §16.2); gentle pulse
## on the ring only. Corruption purple/red never appear here.

const COL_CORE := Color(1.0, 0.98, 0.92)
const COL_GOLD := Color(1.0, 0.85, 0.45)
const MOTE_COUNT := 24 ## ambient budget, dimmer than combat (15 §11)

var radius := 2.2
var intensity := 1.0

var _halo: FakeHalo3D
var _ring: MeshInstance3D
var _ring_mat: StandardMaterial3D
var _pillars: Array[MeshInstance3D] = []
var _motes: CPUParticles3D
var _age := 0.0
var _active := false


func _init(p_radius: float = 2.2) -> void:
	radius = p_radius
	_halo = FakeHalo3D.new(radius * 0.85, COL_GOLD)
	_halo.position.y = 1.1
	add_child(_halo)
	_ring_mat = StandardMaterial3D.new()
	_ring_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	_ring_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	_ring_mat.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	_ring_mat.albedo_color = Color(COL_GOLD, 0.55)
	_ring_mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	_ring = MeshInstance3D.new()
	_ring.material_override = _ring_mat
	_ring.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_ring.position.y = 0.04
	add_child(_ring)
	for i in 2: ## crossed pillar quads: vertical read from iso camera
		var quad := QuadMesh.new()
		quad.size = Vector2(radius * 0.9, 3.2)
		var mat := StandardMaterial3D.new()
		mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		mat.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
		mat.albedo_texture = FakeHalo3D.gradient_texture()
		mat.albedo_color = Color(COL_CORE, 0.20)
		mat.cull_mode = BaseMaterial3D.CULL_DISABLED
		quad.material = mat
		var mi := MeshInstance3D.new()
		mi.mesh = quad
		mi.position.y = 1.6
		mi.rotation.y = i * PI * 0.5
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(mi)
		_pillars.append(mi)
	_motes = CPUParticles3D.new()
	_motes.amount = MOTE_COUNT
	_motes.lifetime = 3.5
	_motes.emission_shape = CPUParticles3D.EMISSION_SHAPE_SPHERE
	_motes.emission_sphere_radius = radius * 0.7
	_motes.direction = Vector3.UP
	_motes.spread = 14.0
	_motes.initial_velocity_min = 0.25
	_motes.initial_velocity_max = 0.5 ## slow rise = safety motion (§1.2)
	_motes.gravity = Vector3.ZERO
	_motes.scale_amount_min = 0.015
	_motes.scale_amount_max = 0.035
	_motes.color = Color(COL_GOLD, 0.7)
	var mote_quad := QuadMesh.new()
	mote_quad.size = Vector2(0.07, 0.07)
	var mote_mat := StandardMaterial3D.new()
	mote_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mote_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mote_mat.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	mote_mat.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	mote_mat.albedo_texture = FakeHalo3D.gradient_texture()
	mote_quad.material = mote_mat
	_motes.mesh = mote_quad
	_motes.position.y = 0.2
	add_child(_motes)
	_build_ring()
	visible = false


func _build_ring() -> void:
	var verts := PackedVector3Array()
	var seg := 48
	for i in seg:
		var a0 := TAU * float(i) / seg
		var a1 := TAU * float(i + 1) / seg
		var p := func(r: float, a: float) -> Vector3:
			return Vector3(cos(a) * r, 0, sin(a) * r)
		verts.append_array([p.call(radius - 0.09, a0), p.call(radius, a1),
			p.call(radius, a0), p.call(radius - 0.09, a0),
			p.call(radius - 0.09, a1), p.call(radius, a1)])
	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	_ring.mesh = mesh


func activate(p_radius: float = -1.0, p_intensity: float = 1.0) -> void:
	if p_radius > 0.0 and not is_equal_approx(p_radius, radius):
		radius = p_radius
		_build_ring()
		_halo.configure(radius * 0.85, COL_GOLD, 0.55)
	set_intensity(p_intensity)
	_age = 0.0
	_active = true
	visible = true
	_halo.visible = true
	_motes.emitting = true


func set_intensity(v: float) -> void:
	intensity = clampf(v, 0.0, 1.5)
	_halo.set_intensity(intensity)
	_motes.amount = maxi(1, int(round(MOTE_COUNT * clampf(intensity, 0.0, 1.0)))) ## CPUParticles: no amount_ratio


func is_active() -> bool:
	return _active


func update(delta: float) -> void:
	if not _active:
		return
	_age += delta
	var c := _ring_mat.albedo_color
	c.a = (0.45 + 0.12 * sin(_age * TAU * 0.25)) * clampf(intensity, 0.0, 1.0)
	_ring_mat.albedo_color = c


func _process(delta: float) -> void:
	if _active:
		update(delta)


func reset() -> void:
	_active = false
	_motes.emitting = false
	_halo.reset()
	visible = false
