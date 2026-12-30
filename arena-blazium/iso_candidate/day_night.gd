class_name DayNight
extends RefCounted
## Day/night cycle + static lights budget (user 2026-12-30: day/night + still lights).
## Mobile budget: MAX_POINT_LIGHTS = 8 real PointLight2D on screen (perf lock
## lights<=8, POCO X6 Pro class). Everything else is fake: emissive window
## quads + additive glow sprites, zero light cost. Registry culls to nearest 8.
const MAX_POINT_LIGHTS := 8
const DAY_LENGTH_SEC := 480.0 # 8 min full cycle default; story beats can pin time

# CanvasModulate keyframes: hour -> colour. Cainos muted palette stays readable:
# night is blue-dark, never black; dawn/dusk warm.
const KEYS: Array = [
	[0.0, Color(0.32, 0.38, 0.58)],
	[5.0, Color(0.32, 0.38, 0.58)],
	[6.5, Color(0.85, 0.62, 0.52)], # dawn
	[8.0, Color(1.0, 0.98, 0.94)], # morning
	[16.5, Color(1.0, 0.97, 0.90)],
	[18.5, Color(0.92, 0.62, 0.45)], # dusk
	[20.0, Color(0.38, 0.42, 0.62)],
	[24.0, Color(0.32, 0.38, 0.58)],
]

var hour: float = 10.0
var pinned := false # story beat holds time (e.g. first night in Briarford)


func advance(delta_sec: float) -> void:
	if pinned:
		return
	hour = fposmod(hour + delta_sec / DAY_LENGTH_SEC * 24.0, 24.0)


func modulate() -> Color:
	hour = fposmod(hour, 24.0)
	for i in range(KEYS.size() - 1):
		var h0: float = KEYS[i][0]
		var h1: float = KEYS[i + 1][0]
		if hour >= h0 and hour <= h1:
			var t := 0.0 if h1 == h0 else (hour - h0) / (h1 - h0)
			return (KEYS[i][1] as Color).lerp(KEYS[i + 1][1], t)
	return Color.WHITE


## 0 = full day (lamps off), 1 = full night (lamps full).
func darkness() -> float:
	var m := modulate()
	return clampf((1.0 - (m.r + m.g + m.b) / 3.0) * 1.6, 0.0, 1.0)


func lamp_intensity() -> float:
	return clampf((darkness() - 0.12) / 0.55, 0.0, 1.0)


func phase_name() -> String:
	if hour < 5.0 or hour >= 20.0:
		return "night"
	if hour < 8.0:
		return "dawn"
	if hour < 16.5:
		return "day"
	if hour < 20.0:
		return "dusk"
	return "night"


## Deterministic torch flicker (no RNG state): 0.85..1.0.
static func flicker(t_sec: float, seed: float) -> float:
	return 0.925 + 0.075 * sin(t_sec * 11.0 + seed * 17.0) * sin(t_sec * 5.3 + seed * 7.0)
