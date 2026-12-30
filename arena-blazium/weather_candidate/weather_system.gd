class_name WeatherSystem
extends RefCounted
## Rain + snow readiness candidate (2026-12-30). Pure logic, no nodes:
## scene layer reads these values and drives GPUParticles2D amount_ratio,
## CanvasModulate grade, wet/snow shader uniforms, pooled decals, audio.
## Design locks: iso Cainos, QC>=80 style blocker, RED telegraph + Elyra
## readable in every grade, mobile pooling, max 8 real lights (day_night.gd).
## Candidate only: Gate 1A 0/18, device/FPS NOT RUN.

enum Kind { CLEAR, RAIN, SNOW }
enum Quality { LOW, MEDIUM, HIGH }

# Transition / accumulation rates (per second). Slow on purpose: weather is
# a place mood, not a strobe. Story beats pin kind+intensity.
const BLEND_RATE := 0.08 # intensity units/s toward target (~12s full change)
const WET_RATE := 0.03 # ground wetness 0->1 in ~33s of full rain
const DRY_RATE := 0.008 # puddles linger ~2min after rain stops
const SNOW_RATE := 0.012 # snow cover 0->1 in ~83s of full snow
const MELT_RATE := 0.006 # melt slower than fall; roofs clear last (see below)

# Mobile particle budgets at intensity 1.0 (POCO X6 Pro class, 720p).
# Rain = 2 streak layers (far thin / near bright); snow = 2 flake layers.
# amount_ratio = intensity * quality_scale; fixed_fps 30 ambient.
const BUDGET := {
	Quality.LOW: {"rain": 350, "snow": 220, "splash": 40, "ripple": 24},
	Quality.MEDIUM: {"rain": 700, "snow": 450, "splash": 80, "ripple": 48},
	Quality.HIGH: {"rain": 1200, "snow": 800, "splash": 140, "ripple": 80},
}
const PUDDLE_POOL := 48 # pooled decal sprites, reused, never allocated live
const FOOTPRINT_POOL := 96 # ring buffer, oldest overwritten
const DRIP_POOL := 32 # roof-eave drip emitters near camera only

var kind: int = Kind.CLEAR
var target_intensity := 0.0 # 0..1 authored (drizzle .35 / rain .7 / storm 1)
var intensity := 0.0 # blended current
var wetness := 0.0 # 0 dry .. 1 soaked (drives wet shader + puddle alpha)
var snow_cover := 0.0 # 0 bare .. 1 full cover (ground autotile blend)
var roof_snow := 0.0 # lags ground: caps form slower, melt last
var wind := Vector2(-0.18, 0.0) # screen-space slant; rain streaks + snow drift
var pinned := false # story beat holds weather (first snow in Briarford)
var quality: int = Quality.MEDIUM


func set_weather(p_kind: int, p_intensity: float) -> void:
	if pinned:
		return
	kind = p_kind
	target_intensity = clampf(p_intensity, 0.0, 1.0) if p_kind != Kind.CLEAR else 0.0


func pin(p_kind: int, p_intensity: float) -> void:
	pinned = true
	kind = p_kind
	target_intensity = clampf(p_intensity, 0.0, 1.0)
	intensity = target_intensity


func unpin() -> void:
	pinned = false


func advance(delta_sec: float) -> void:
	delta_sec = clampf(delta_sec, 0.0, 1.0) # guard tab-out spikes / negative
	var step := BLEND_RATE * delta_sec
	intensity = move_toward(intensity, target_intensity, step)
	if kind == Kind.RAIN and intensity > 0.02:
		wetness = clampf(wetness + WET_RATE * intensity * delta_sec, 0.0, 1.0)
		snow_cover = clampf(snow_cover - MELT_RATE * 3.0 * delta_sec, 0.0, 1.0)
	elif kind == Kind.SNOW and intensity > 0.02:
		snow_cover = clampf(snow_cover + SNOW_RATE * intensity * delta_sec, 0.0, 1.0)
		wetness = clampf(wetness - DRY_RATE * delta_sec, 0.0, 1.0)
	else:
		wetness = clampf(wetness - DRY_RATE * delta_sec, 0.0, 1.0)
		snow_cover = clampf(snow_cover - MELT_RATE * delta_sec, 0.0, 1.0)
	# Roof caps: form at 60% ground rate, melt at 40% (shaded, last to clear).
	var roof_target := snow_cover
	var roof_rate := (SNOW_RATE * 0.6 if roof_target > roof_snow else MELT_RATE * 0.4)
	roof_snow = move_toward(roof_snow, roof_target, roof_rate * delta_sec)


## Particle count for a layer at current intensity+quality. Splash/ripple
## scale with wetness too: no splashes on dry ground at rain start.
func particle_amount(layer: String) -> int:
	var base: int = BUDGET[quality].get(layer, 0)
	var scale := intensity
	if layer == "splash" or layer == "ripple":
		scale *= clampf(wetness * 1.6, 0.0, 1.0)
	if (layer == "rain" or layer == "splash" or layer == "ripple") and kind != Kind.RAIN:
		return 0
	if layer == "snow" and kind != Kind.SNOW:
		return 0
	return int(round(base * scale))


## Grade multiplier applied AFTER day/night CanvasModulate. Rain desaturates
## + cools + darkens slightly; snow lifts ambient (bounce) but caps glare.
## Floors keep RED telegraphs + Elyra readable: never below 0.62 luminance.
func grade_multiplier() -> Color:
	var m := Color(1, 1, 1)
	if kind == Kind.RAIN:
		m = Color(1, 1, 1).lerp(Color(0.82, 0.88, 0.98), intensity)
	elif kind == Kind.SNOW:
		m = Color(1, 1, 1).lerp(Color(1.04, 1.05, 1.10), intensity * 0.7)
	var lum := (m.r + m.g + m.b) / 3.0
	if lum < 0.62:
		m = m * (0.62 / lum)
	return m


## Wet-ground shader uniforms: darken + specular streak strength.
## Specular only reads under static lights (lamp pools) - fake, no extra lights.
func wet_uniforms() -> Dictionary:
	return {
		"wet_darkening": 0.22 * wetness,
		"specular_strength": 0.55 * wetness,
		"puddle_alpha": clampf((wetness - 0.25) * 1.4, 0.0, 0.85),
		"roof_drip_rate": clampf((wetness - 0.4) * 1.8, 0.0, 1.0) * intensity,
	}


## Snow autotile blend: ground tiles crossfade to snow variant by cover,
## paths stay trodden (lower cover), roofs use roof_snow caps overlay.
func snow_uniforms() -> Dictionary:
	return {
		"ground_cover": snow_cover,
		"path_cover": snow_cover * 0.45, # trodden lane: slush, footprints show
		"roof_cap": roof_snow,
		"breath_visible": kind == Kind.SNOW and intensity > 0.15,
		"footprint_alpha": clampf(snow_cover * 1.5, 0.0, 0.8),
	}


## Audio plan values (loops crossfaded by scene): rain noise bed, roof patter
## near buildings, snow = muffled world (lowpass + quieter ambience), wind.
func audio_params(near_roof: bool) -> Dictionary:
	# Continuous with intensity: no -60 -> -26 snap when kind is set.
	var rain_gain := lerpf(-60.0, -10.0, intensity) if kind == Kind.RAIN else -60.0
	var muffle_hz := 18000.0
	if kind == Kind.SNOW:
		muffle_hz = lerpf(18000.0, 4200.0, intensity)
	return {
		"rain_gain_db": rain_gain,
		"roof_patter_db": (rain_gain + 6.0) if near_roof and kind == Kind.RAIN else -60.0,
		"ambience_lowpass_hz": muffle_hz,
		"wind_gain_db": lerpf(-34.0, -18.0, intensity) if kind != Kind.CLEAR else -40.0,
		"footstep_surface": "snow" if snow_cover > 0.35 else ("wet" if wetness > 0.35 else "dry"),
	}


## Deterministic splash/ripple placement inside camera rect (seeded, pooled):
## returns pool slot positions on walkable ground diamonds only - caller
## filters by iso_world cell kind; splashes never spawn on roofs/telegraphs.
## Combined night x weather grade: floor protects the PRODUCT, not weather
## alone (QC defect: Elyra washed at rain-night). Scene passes DayNight
## modulate; result luminance never below 0.30, RED/Elyra stay readable.
func combined_grade(day_night_modulate: Color) -> Color:
	var m := grade_multiplier()
	var out := Color(day_night_modulate.r * m.r, day_night_modulate.g * m.g,
		day_night_modulate.b * m.b)
	var lum := (out.r + out.g + out.b) / 3.0
	if lum < 0.30 and lum > 0.001:
		out = out * (0.30 / lum)
	return out


static func splash_slots(seed_value: int, count: int, rect: Rect2) -> Array:
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_value
	var out: Array = []
	for i in count:
		out.append(Vector2(
			rng.randf_range(rect.position.x, rect.end.x),
			rng.randf_range(rect.position.y, rect.end.y)))
	return out


## Filtered variant: caller passes iso_world cell-kind check so splashes
## land on ground diamonds only (not roofs/telegraphs/water).
static func splash_slots_filtered(seed_value: int, count: int, rect: Rect2,
		accept: Callable) -> Array:
	var out: Array = []
	var tries := 0
	for slot in splash_slots(seed_value, count * 4, rect):
		tries += 1
		if accept.call(slot):
			out.append(slot)
			if out.size() >= count:
				break
	return out
