class_name FakeHalo3D
extends MeshInstance3D
## Fake glow first (Playbooks 15 §9/§11, 24 §8/§16): additive billboard
## quad with a radial-gradient texture. NO post-process glow (OFF on Low,
## and this module never enables it at any tier), NO dynamic light —
## day/night + dynamic lights are roadmap only. Steady for sanctuary
## (24 §16.2: flicker only where flame exists); pulse is opt-in, gentle.

const POST_GLOW_LOW := false ## hard rule: glow OFF on Low tier
const POST_GLOW_ANY_TIER := false ## fake halo first; enabling glow is a
## separate device-measured decision (24 §8), not this module's call.
const MAX_HALOS := 12 ## additive-glow budget (15 §11 spirit, pooled)

static var _gradient_tex: GradientTexture2D = null

var _base_alpha := 0.55
var _pulse_hz := 0.0
var _age := 0.0
var _mat: StandardMaterial3D


static func gradient_texture() -> GradientTexture2D:
	if _gradient_tex == null:
		var g := Gradient.new()
		g.offsets = PackedFloat32Array([0.0, 0.35, 1.0])
		g.colors = PackedColorArray([Color(1, 1, 1, 1), Color(1, 1, 1, 0.45),
			Color(1, 1, 1, 0)])
		_gradient_tex = GradientTexture2D.new()
		_gradient_tex.gradient = g
		_gradient_tex.fill = GradientTexture2D.FILL_RADIAL
		_gradient_tex.fill_from = Vector2(0.5, 0.5)
		_gradient_tex.fill_to = Vector2(1.0, 0.5)
		_gradient_tex.width = 128
		_gradient_tex.height = 128
	return _gradient_tex


func _init(radius: float = 1.0, color: Color = Color(1.0, 0.9, 0.65)) -> void:
	var quad := QuadMesh.new()
	quad.size = Vector2(radius * 2.0, radius * 2.0)
	mesh = quad
	_mat = StandardMaterial3D.new()
	_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	_mat.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	_mat.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	_mat.albedo_texture = gradient_texture()
	_mat.no_depth_test = false
	_mat.render_priority = 2
	material_override = _mat
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	configure(radius, color, _base_alpha)


func configure(radius: float, color: Color, alpha: float = 0.55,
		pulse_hz: float = 0.0) -> void:
	(mesh as QuadMesh).size = Vector2(maxf(radius, 0.01) * 2.0,
		maxf(radius, 0.01) * 2.0)
	_base_alpha = clampf(alpha, 0.0, 1.0)
	_pulse_hz = pulse_hz
	_age = 0.0
	var c := color
	c.a = _base_alpha
	_mat.albedo_color = c


func set_intensity(scale_alpha: float) -> void:
	var c := _mat.albedo_color
	c.a = clampf(_base_alpha * scale_alpha, 0.0, 1.0)
	_mat.albedo_color = c


func alpha() -> float:
	return _mat.albedo_color.a


func update(delta: float) -> void:
	if _pulse_hz <= 0.0:
		return
	_age += delta
	set_intensity(0.85 + 0.15 * sin(_age * TAU * _pulse_hz))


func _process(delta: float) -> void:
	if visible:
		update(delta)


func reset() -> void:
	visible = false
	_age = 0.0
	set_intensity(1.0)
