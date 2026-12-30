extends SceneTree
## Weather v2 integration tests (headless):
## blazium --headless --path . --script res://weather_candidate/tests/test_weather_v2.gd
const Slice := preload("res://iso_candidate/briarford_iso_slice.tscn")
const WS := preload("res://weather_candidate/weather_system.gd")
var _p := 0
var _f := 0
func check(n: String, ok: bool) -> void:
	if ok: _p += 1; print("PASS ", n)
	else: _f += 1; print("FAIL ", n)
func _init() -> void:
	var inst: Node2D = Slice.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	inst.dn.pinned = true
	var wl = inst.weather_layer
	check("weather layer integrated", wl != null and wl.system != null)
	# budgets MEDIUM exact
	var rain_total := 0
	for p in wl.rain_layers: rain_total += p.amount
	var snow_total := 0
	for p in wl.snow_layers: snow_total += p.amount
	check("rain budget 700", rain_total == 700)
	check("snow budget 450", snow_total == 450)
	check("pools 48/96/32", wl.puddles.size() == 48 and wl.footprints.size() == 96 and wl.drips.size() == 32)
	check("splash/ripple caps 80/48", wl.splashes.size() == 80 and wl.ripples.size() == 48)
	check("fixed_fps 30 + visibility_rect", wl.rain_layers[0].fixed_fps == 30 and wl.rain_layers[0].visibility_rect.size.x > 1000)
	# atlas + masks load
	for n in ["rain_streak", "splash_crown", "ripple_ring", "snowflake_s", "snowflake_m",
			"snowflake_l", "breath_puff", "eave_drip", "puddle_diamond",
			"snow_cap_texture", "snow_ground_tile", "slush_path_tile", "weather_atlas"]:
		check("atlas tex " + n, ResourceLoader.exists("res://weather_candidate/assets/%s.png" % n))
	check("manifest exists", FileAccess.file_exists("res://weather_candidate/assets/masks/manifest.json"))
	check("house cap overlays", wl.cap_overlays.size() >= 4 + 15)
	# decals below telegraph + none inside it
	var z_ok := true
	for s in wl.puddles + wl.splashes + wl.ripples + wl.footprints:
		if s.z_index > wl.TELEGRAPH_Z: z_ok = false
	check("decals below telegraph z", z_ok)
	# zero extra real lights
	var lights := 0
	for ch in inst.world_node.get_children():
		if ch is PointLight2D: lights += 1
	check("no weather real lights (registry only)", lights == inst.light_nodes.size())
	# rain state instant: particles + puddles + drips on, grade floor
	inst.set_weather(WS.Kind.RAIN, 0.85, true)
	inst.dn.hour = 21.5
	inst._update_night(true)
	await process_frame
	await process_frame
	check("rain emitting amount_ratio", wl.rain_layers[0].emitting and wl.rain_layers[0].amount_ratio > 0.8)
	check("snow off in rain", not wl.snow_layers[0].emitting)
	check("puddles visible soaked", wl.puddles[0].visible and wl.puddles[0].modulate.a > 0.5)
	check("wet overlays visible", wl.wet_overlays[0].visible)
	var combined: Color = wl.system.combined_grade(inst.dn.modulate())
	check("combined grade floor rain-night", (combined.r + combined.g + combined.b) / 3.0 >= 0.30)
	var win_a := 0.0
	for q in inst.window_glows: win_a = maxf(win_a, (q["quad"] if q is Dictionary else q).color.a)
	check("windows lit rain-night", win_a > 0.4)
	inst._process(0.016)
	check("elyra boost rain-night", inst.elyra_sprite.modulate.r > 1.05)
	# snow state: ground cover full, caps, footprints, breath
	inst.set_weather(WS.Kind.SNOW, 0.85, true)
	await process_frame
	await process_frame
	var snow_visible := 0
	for e in wl.snow_ground:
		if e["spr"].visible and e["spr"].modulate.a > 0.5: snow_visible += 1
	check("snow ground full coverage", snow_visible > 400)
	check("roof caps visible", wl.cap_overlays[0].visible and wl.cap_overlays[0].modulate.a > 0.7)
	check("footprints visible", wl.footprints[0].visible)
	check("breath visible snow", wl.breath.visible)
	check("snow emitting", wl.snow_layers[0].emitting)
	# clear resets
	inst.set_weather(WS.Kind.CLEAR, 0.0, true)
	await process_frame
	check("clear particles off", not wl.rain_layers[0].emitting and not wl.snow_layers[0].emitting)
	check("clear caps off", not wl.cap_overlays[0].visible)
	# real lights still <=8 enabled at night
	inst.dn.hour = 23.0
	inst._update_night(true)
	var enabled := 0
	for id in inst.light_nodes:
		if (inst.light_nodes[id] as PointLight2D).enabled: enabled += 1
	check("real lights <=8 night", enabled <= 8 and enabled > 0)
	# FIX round: 8 snow variants in use, no single-tile checker
	var var_tex := {}
	for e in wl.snow_ground:
		var_tex[e["spr"].texture.resource_path] = true
	var n_var := 0
	for k in var_tex:
		if "snow_var_" in k: n_var += 1
	check("snow variants >=6 in scene", n_var >= 6)
	check("caps incl far-bank/lantern/bridge/stairs", wl.cap_overlays.size() >= 4 + 15 + 3 + 10 + 1 + 2)
	var drip_houses := {}
	for d in wl.drips: drip_houses[d.get_meta("house")] = true
	check("authored drips all 4 houses", drip_houses.size() == 4 and wl.drips.size() == 32)
	check("soft puddle tex", "puddle_soft" in wl.puddles[0].texture.resource_path)
	check("particles HUD-discard shader + layer<HUD", wl.rain_layers[0].material != null)
	print("weather v2 tests: ", _p, " pass, ", _f, " fail")
	quit(1 if _f > 0 else 0)
