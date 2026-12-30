class_name StaticLights
extends RefCounted
## Registry for still lights: lamps, torches, lit windows, shrine braziers.
## Real PointLight2D only for nearest MAX_POINT_LIGHTS to camera; the rest
## render as fake glow (additive sprite) + emissive quad. Registration is
## data-only so map authoring (Tiled objects) can feed it directly.
const DayNightScript := preload("res://iso_candidate/day_night.gd")

const RANGE_CAP := 950.0 # screen px; beyond this a light is fake-only
const HYSTERESIS := 1.3 # incumbent keeps slot unless challenger 30% closer

var lights: Array[Dictionary] = [] # {id, pos:Vector2(screen), kind, radius, seed, priority}
var _prev_real: Array[String] = []


func register(id: String, screen_pos: Vector2, kind: String, radius: float = 140.0, priority: int = 0) -> void:
	unregister(id)
	lights.append({"id": id, "pos": screen_pos, "kind": kind, "radius": radius,
		"seed": float(hash(id) % 1000) / 100.0, "priority": priority})


func unregister(id: String) -> void:
	lights = lights.filter(func(l: Dictionary) -> bool: return l["id"] != id)


## IDs that get a real PointLight2D this frame: priority first, then nearest,
## range-capped, with hysteresis so slots don't pop as camera drifts.
func real_light_ids(camera_screen: Vector2) -> Array[String]:
	var in_range: Array[Dictionary] = []
	for l in lights:
		if int(l["priority"]) >= 10 or (l["pos"] as Vector2).distance_to(camera_screen) <= RANGE_CAP:
			in_range.append(l)
	var score := func(l: Dictionary) -> float:
		var d := (l["pos"] as Vector2).distance_to(camera_screen)
		if l["id"] in _prev_real:
			d /= HYSTERESIS # incumbent discount
		return d - float(l["priority"]) * 100000.0
	in_range.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		return score.call(a) < score.call(b))
	var out: Array[String] = []
	for i in mini(DayNightScript.MAX_POINT_LIGHTS, in_range.size()):
		out.append(in_range[i]["id"])
	_prev_real = out.duplicate()
	return out


func real_count() -> int:
	return _prev_real.size()


func energy_for(light: Dictionary, lamp: float, t_sec: float) -> float:
	if lamp <= 0.01:
		return 0.0
	var base := lamp
	if light["kind"] == "torch" or light["kind"] == "brazier":
		base *= DayNightScript.flicker(t_sec, light["seed"])
	return base
