extends SceneTree
## Headless: blazium --headless --path . --script res://iso_candidate/tests/test_iso_candidate.gd
const M := preload("res://iso_candidate/iso_math.gd")
const W := preload("res://iso_candidate/iso_world.gd")
const T := preload("res://iso_candidate/iso_telegraph.gd")
const DN := preload("res://iso_candidate/day_night.gd")
const SL := preload("res://iso_candidate/static_lights.gd")
const CAM := preload("res://iso_candidate/iso_camera.gd")
var _p := 0
var _f := 0
func check(n: String, ok: bool) -> void:
	if ok: _p += 1; print("PASS ", n)
	else: _f += 1; print("FAIL ", n)
func _init() -> void:
	# iso math 2:1
	check("tile 2:1", M.TILE_W == 2.0 * M.TILE_H)
	var s := M.grid_to_screen(Vector2(3, 5), 2.0)
	check("roundtrip grid<->screen", M.screen_to_grid(s, 2.0).distance_to(Vector2(3,5)) < 0.001)
	check("east goes right-down", M.grid_to_screen(Vector2(1,0)).x > 0 and M.grid_to_screen(Vector2(1,0)).y > 0)
	check("south goes left-down", M.grid_to_screen(Vector2(0,1)).x < 0 and M.grid_to_screen(Vector2(0,1)).y > 0)
	check("elevation raises screen y", M.grid_to_screen(Vector2(0,0),1).y == -32.0)
	check("screen up -> grid NW-ish", M.screen_dir_to_grid_dir(Vector2(0,-1)).is_equal_approx(Vector2(-0.7071,-0.7071)))
	check("screen right -> grid NE-ish", M.screen_dir_to_grid_dir(Vector2(1,0)).x > 0 and M.screen_dir_to_grid_dir(Vector2(1,0)).y < 0)
	check("facing E", M.facing8(Vector2(1,0)) == 0)
	check("facing S", M.facing8(Vector2(0,1)) == 6)
	check("facing SE diag", M.facing8(Vector2(1,1)) == 7)
	check("depth south later", M.depth_key(Vector2(2,2)) > M.depth_key(Vector2(1,1)))
	check("depth elevation behind", M.depth_key(Vector2(1,1),1) < M.depth_key(Vector2(1,1),0))
	check("diamond width 64", absf(M.diamond_points(Vector2.ZERO)[1].x - 32.0) < 0.01)
	# world collision/elevation
	var w = W.new()
	w.fill_rect(Rect2i(0,0,10,10), 1, "ground")
	w.fill_rect(Rect2i(0,0,2,10), 0, "water")
	w.fill_rect(Rect2i(0,5,3,1), 1, "bridge")
	w.fill_rect(Rect2i(7,0,3,10), 2, "ground")
	w.set_cell(Vector2i(6,5), 2, "stair")
	w.set_cell(Vector2i(4,4), 1, "blocked")
	check("flat step ok", w.can_step(Vector2(3.5,3.5), Vector2(4.5,3.5)))
	check("into water blocked", not w.can_step(Vector2(2.5,3.5), Vector2(1.5,3.5)))
	check("bridge over water ok", w.can_step(Vector2(2.5,5.5), Vector2(1.5,5.5)))
	check("cliff up blocked no stair", not w.can_step(Vector2(6.5,3.5), Vector2(7.5,3.5)))
	check("stair up ok", w.can_step(Vector2(5.5,5.5), Vector2(6.5,5.5)))
	check("stair to terrace ok", w.can_step(Vector2(6.5,5.5), Vector2(7.5,5.5)))
	check("cliff down blocked", not w.can_step(Vector2(7.5,3.5), Vector2(6.5,3.5)))
	check("house blocked", not w.can_step(Vector2(3.5,4.5), Vector2(4.5,4.5)))
	var r: Dictionary = w.move_actor(Vector2(6.5,3.5), Vector2(1.0,0.2))
	check("slide along cliff", r["blocked"] and (r["pos"] as Vector2).x < 7.0)
	var r2: Dictionary = w.move_actor(Vector2(5.5,5.5), Vector2(1.2,0))
	check("stair z interpolates", float(r2["z"]) > 1.0 and float(r2["z"]) < 2.0)
	# telegraph diamond
	check("telegraph red", T.RED.r > 0.9 and T.RED.g < 0.2)
	check("diamond contains centre", T.contains(Vector2(5,5), 1.5, Vector2(5,5)))
	check("diamond contains corner-ish", T.contains(Vector2(5,5), 1.5, Vector2(6.4,6.4)))
	check("diamond rejects outside", not T.contains(Vector2(5,5), 1.5, Vector2(6.6,5)))
	var poly := T.diamond_polygon(Vector2(0,0), 1.0)
	check("diamond screen is wide not tall", absf(poly[1].x) > absf(poly[0].y))
	check("lane contains ahead", T.lane_contains(Vector2.ZERO, Vector2(1,0), 4.0, 0.5, Vector2(3,0.3)))
	check("lane rejects side", not T.lane_contains(Vector2.ZERO, Vector2(1,0), 4.0, 0.5, Vector2(3,1.0)))
	check("pulse final solid", T.pulse(0.9) == 1.0)
	# day/night
	var dn = DN.new()
	dn.hour = 12.0
	check("midday lamps off", dn.lamp_intensity() < 0.05)
	check("midday phase day", dn.phase_name() == "day")
	dn.hour = 0.0
	check("midnight lamps full", dn.lamp_intensity() > 0.9)
	check("night not black", dn.modulate().r > 0.25)
	dn.hour = 18.5
	check("dusk warm", dn.modulate().r > dn.modulate().b)
	dn.hour = 23.9
	dn.advance(DN.DAY_LENGTH_SEC / 24.0 * 0.2)
	check("cycle wraps", dn.hour < 1.0)
	dn.pinned = true
	var h: float = dn.hour
	dn.advance(60.0)
	check("pinned holds time", dn.hour == h)
	check("flicker bounded", DN.flicker(1.3, 2.0) >= 0.85 and DN.flicker(1.3, 2.0) <= 1.0)
	# static lights budget
	var sl = SL.new()
	for i in 20:
		sl.register("l%d" % i, Vector2(i * 100, 0), "lamp")
	check("real lights capped 8", sl.real_light_ids(Vector2.ZERO).size() == 8)
	check("nearest first", sl.real_light_ids(Vector2.ZERO)[0] == "l0")
	sl.register("hero", Vector2(5000,0), "brazier", 160.0, 10)
	check("priority wins slot", "hero" in sl.real_light_ids(Vector2.ZERO))
	check("lamp energy day zero", sl.energy_for(sl.lights[0], 0.0, 0.0) == 0.0)
	# camera
	var cam = CAM.new()
	cam.pos = Vector2.ZERO
	var p := cam.update(0.016, Vector2(100,0), Vector2.ZERO)
	check("camera lerps toward target", p.x > 0 and p.x < 100)
	cam.set_zoom_tier(9)
	check("zoom clamped integer tier", cam.zoom == 3.0)
	cam.add_shake(100.0)
	check("shake capped", cam.shake <= 8.0)
	check("outside map blocked", not w.can_step(Vector2(9.5,5.5), Vector2(10.5,5.5)))
	check("no tunneling dash", (w.move_actor(Vector2(3.5,3.5), Vector2(-4,0))["pos"] as Vector2).x >= 2.0)
	check("bridge side-entry blocked", not w.can_step(Vector2(1.5,4.5), Vector2(1.5,5.5)))
	check("stair side-entry blocked", not w.can_step(Vector2(6.5,4.5), Vector2(6.5,5.5)))
	check("lane zero dir empty", not T.lane_contains(Vector2.ZERO, Vector2.ZERO, 4.0, 0.5, Vector2(1,0)))
	check("pulse never solid early", T.pulse(0.125) <= 0.8 and T.pulse(0.625) <= 0.8)
	check("analog magnitude kept", M.screen_dir_to_grid_dir(Vector2(0,-0.5)).length() < 0.6)
	dn.hour = 25.0
	check("hour wraps in modulate", dn.modulate().r < 0.5)
	print("RESULT pass=%d fail=%d" % [_p, _f])
	quit(0 if _f == 0 else 1)
