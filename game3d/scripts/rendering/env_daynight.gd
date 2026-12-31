class_name EnvDayNight
extends Node
## Drives sun + ambient + fog + sky/LUT/env-shader day_factor from one
## value: 1.0 noon, 0.5 dusk, 0.0 night. Mobile-safe (uniforms only).
## Register env materials with register_material() to receive day_tint.

var sun: DirectionalLight3D
var world_env: WorldEnvironment
var sky_material: ShaderMaterial
var lut_material: ShaderMaterial
var _materials: Array[ShaderMaterial] = []
## Lamp field data: xyz = lamp head world pos, w = pool radius (m).
## Shared by env_lamp_pool / env_toon / env_sprite_tint (one field).
var _lamps: Array[Vector4] = []
## Noon sun yaw: camera-side so street fronts are lit, not shaded brown.
## Default -125 = street camera (rig yaw -135); other rigs set cam_yaw+10.
var noon_yaw := -125.0

const SUN_NOON := Color("#fff8ee")
const SUN_DUSK := Color("#ffb37a")
const SUN_NIGHT := Color("#7d90c8")
const AMB_NOON := Color(0.62, 0.68, 0.78)
const AMB_DUSK := Color(0.45, 0.34, 0.42)
const AMB_NIGHT := Color(0.30, 0.36, 0.55)


func register_material(m: ShaderMaterial) -> void:
	if m != null and not _materials.has(m):
		_materials.append(m)
		_push_lamps(m)


## Up to 4 lamps; extra lamps are dropped (field is fixed-size, mobile).
func set_lamps(lamps: Array[Vector4]) -> void:
	_lamps = lamps.slice(0, 4)
	for m in _materials:
		_push_lamps(m)


func _push_lamps(m: ShaderMaterial) -> void:
	var packed: Array[Vector4] = []
	for i in 4:
		packed.append(_lamps[i] if i < _lamps.size() else Vector4.ZERO)
	m.set_shader_parameter("lamp_pos", packed)


static func _tri(day: float, night: Variant, dusk: Variant, noon: Variant) -> Variant:
	if day > 0.5:
		return (dusk as Color).lerp(noon as Color, (day - 0.5) * 2.0) if dusk is Color \
			else lerpf(dusk, noon, (day - 0.5) * 2.0)
	return (night as Color).lerp(dusk as Color, day * 2.0) if night is Color \
		else lerpf(night, dusk, day * 2.0)


func set_day_factor(day: float) -> void:
	day = clampf(day, 0.0, 1.0)
	if sun != null:
		sun.light_color = _tri(day, SUN_NIGHT, SUN_DUSK, SUN_NOON)
		sun.light_energy = _tri(day, 0.55, 1.05, 1.1)
		# sun swings low at dusk, moonlight angle at night
		# noon yaw -125: sun on camera side (-x,-z) so street fronts are lit, not shaded brown
		sun.rotation_degrees = Vector3(lerpf(-18.0, -52.0, day), _tri(day, noon_yaw + 160.0, noon_yaw + 65.0, noon_yaw), 0.0)
	if world_env != null and world_env.environment != null:
		var env := world_env.environment
		env.ambient_light_color = _tri(day, AMB_NIGHT, AMB_DUSK, AMB_NOON)
		env.ambient_light_energy = _tri(day, 0.55, 0.62, 0.45)
		env.fog_light_color = _tri(day, Color("#141c33"), Color("#a87a68"), Color("#c7d6cf"))
		env.fog_density = _tri(day, 0.012, 0.008, 0.0012) # day fog was washing 40m ortho cam
	if sky_material != null:
		sky_material.set_shader_parameter("day_factor", day)
	if lut_material != null:
		lut_material.set_shader_parameter("day_factor", day)
	var tint: Color = _tri(day, Color(0.78, 0.84, 1.05), Color(1.03, 0.93, 0.86), Color.WHITE)
	# lamp pools/glow fade in from dusk to full night (env_lamp_*)
	var night := clampf((0.65 - day) / 0.65, 0.0, 1.0)
	for m in _materials:
		m.set_shader_parameter("day_tint", tint)
		m.set_shader_parameter("night_strength", night)
