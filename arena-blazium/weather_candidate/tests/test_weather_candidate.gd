extends SceneTree
## Headless: blazium --headless --path . --script res://weather_candidate/tests/test_weather_candidate.gd
const WS := preload("res://weather_candidate/weather_system.gd")
var _p := 0
var _f := 0
func check(n: String, ok: bool) -> void:
	if ok: _p += 1; print("PASS ", n)
	else: _f += 1; print("FAIL ", n)
func _init() -> void:
	var w = WS.new()
	# clear default: no particles, neutral grade, dry audio
	check("clear no rain particles", w.particle_amount("rain") == 0)
	check("clear grade neutral", w.grade_multiplier() == Color(1, 1, 1))
	check("clear footstep dry", w.audio_params(false)["footstep_surface"] == "dry")
	# rain ramps, wetness lags intensity
	w.set_weather(WS.Kind.RAIN, 1.0)
	w.advance(1.0)
	check("intensity blends not snaps", w.intensity > 0.0 and w.intensity < 0.2)
	for i in 60: w.advance(1.0)
	check("rain full intensity", w.intensity > 0.99)
	check("ground soaked", w.wetness > 0.9)
	check("rain particles medium budget", w.particle_amount("rain") == 700)
	check("splashes on wet ground", w.particle_amount("splash") > 60)
	check("no snow particles in rain", w.particle_amount("snow") == 0)
	var wet: Dictionary = w.wet_uniforms()
	check("puddles visible soaked", wet["puddle_alpha"] > 0.7)
	check("roof drips running", wet["roof_drip_rate"] > 0.5)
	check("wet footstep", w.audio_params(false)["footstep_surface"] == "wet")
	check("rain audio audible", w.audio_params(false)["rain_gain_db"] > -12.0)
	check("roof patter near building", w.audio_params(true)["roof_patter_db"] > w.audio_params(false)["roof_patter_db"])
	# grade floor: RED/Elyra readable
	var g: Color = w.grade_multiplier()
	check("rain grade floor", (g.r + g.g + g.b) / 3.0 >= 0.62)
	check("rain grade cools", g.b > g.r)
	# clear after rain: puddles linger, intensity falls first
	w.set_weather(WS.Kind.CLEAR, 0.0)
	for i in 30: w.advance(1.0)
	check("intensity falls", w.intensity < 0.05)
	check("puddles linger", w.wetness > 0.5)
	# snow accumulates, roof lags, path trodden
	var s = WS.new()
	s.set_weather(WS.Kind.SNOW, 1.0)
	for i in 90: s.advance(1.0)
	check("snow cover deep", s.snow_cover > 0.85)
	check("roof cap lags ground", s.roof_snow < s.snow_cover)
	check("roof cap present", s.roof_snow > 0.3)
	var su: Dictionary = s.snow_uniforms()
	check("path trodden less cover", su["path_cover"] < su["ground_cover"])
	check("breath visible", su["breath_visible"])
	check("footprints show", su["footprint_alpha"] > 0.7)
	check("snow particles", s.particle_amount("snow") == 450)
	check("snow muffles ambience", s.audio_params(false)["ambience_lowpass_hz"] < 6000.0)
	check("snow footstep", s.audio_params(false)["footstep_surface"] == "snow")
	var sg: Color = s.grade_multiplier()
	check("snow grade lifts not glares", sg.r >= 1.0 and sg.r <= 1.1)
	# melt: cover falls, roof clears last
	s.set_weather(WS.Kind.CLEAR, 0.0)
	for i in 60: s.advance(1.0)
	check("melt reduces cover", s.snow_cover < 0.85)
	check("roof melts last", s.roof_snow >= s.snow_cover - 0.25)
	# pin holds story weather
	var p = WS.new()
	p.pin(WS.Kind.SNOW, 0.8)
	p.set_weather(WS.Kind.RAIN, 1.0)
	check("pinned holds kind", p.kind == WS.Kind.SNOW)
	p.unpin()
	p.set_weather(WS.Kind.RAIN, 1.0)
	check("unpin releases", p.kind == WS.Kind.RAIN)
	# quality budgets scale down for low-end
	var q = WS.new()
	q.quality = WS.Quality.LOW
	q.pin(WS.Kind.RAIN, 1.0)
	q.wetness = 1.0
	check("low quality halves rain", q.particle_amount("rain") == 350)
	# splash slots deterministic + inside rect
	var a: Array = WS.splash_slots(42, 10, Rect2(0, 0, 100, 50))
	var b: Array = WS.splash_slots(42, 10, Rect2(0, 0, 100, 50))
	check("splash slots deterministic", a == b)
	check("splash slots in rect", a.all(func(v: Vector2) -> bool: return v.x >= 0 and v.x <= 100 and v.y >= 0 and v.y <= 50))
	# pools capped
	check("pools capped", WS.PUDDLE_POOL <= 64 and WS.FOOTPRINT_POOL <= 128 and WS.DRIP_POOL <= 32)
	var cg = WS.new(); cg.pin(WS.Kind.RAIN, 1.0)
	var combined: Color = cg.combined_grade(Color(0.32, 0.38, 0.58))
	check("combined night grade floor", (combined.r + combined.g + combined.b) / 3.0 >= 0.30)
	var ag = WS.new(); ag.set_weather(WS.Kind.RAIN, 1.0)
	check("audio no snap at zero intensity", ag.audio_params(false)["rain_gain_db"] < -50.0)
	var fs: Array = WS.splash_slots_filtered(7, 5, Rect2(0, 0, 100, 100),
		func(v: Vector2) -> bool: return v.x < 50.0)
	check("splash filter honoured", fs.all(func(v: Vector2) -> bool: return v.x < 50.0))
	var dg = WS.new(); dg.set_weather(WS.Kind.RAIN, 1.0); dg.advance(-5.0)
	check("negative delta guarded", dg.intensity == 0.0)
	print("weather tests: ", _p, " pass, ", _f, " fail")
	quit(1 if _f > 0 else 0)
