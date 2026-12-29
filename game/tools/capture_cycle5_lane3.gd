extends SceneTree
## Cycle5 Lane3 proof capture at 1280x720 game size: Cainos-style flat
## ground stand-in (procedural shapes only, NO store art) + crystal hit
## VFX + corruption/rain/clouds + HUD candidate states.
## Usage: xvfb-run blazium --path . --resolution 1280x720 \
##   -s tools/capture_cycle5_lane3.gd -- <out_dir>


func _poly(points: PackedVector2Array, color: Color, z: int = 0) -> Polygon2D:
	var node := Polygon2D.new()
	node.polygon = points
	node.color = color
	node.z_index = z
	root.add_child(node)
	return node


func _rect(rect: Rect2, color: Color, z: int = 0) -> Polygon2D:
	return _poly(
		PackedVector2Array(
			[
				rect.position,
				Vector2(rect.end.x, rect.position.y),
				rect.end,
				Vector2(rect.position.x, rect.end.y)
			]
		),
		color,
		z
	)


func _ellipse(centre: Vector2, radii: Vector2, color: Color, z: int = 0) -> Polygon2D:
	var points := PackedVector2Array()
	for i in 24:
		var a := TAU * float(i) / 24.0
		points.append(centre + Vector2(cos(a) * radii.x, sin(a) * radii.y))
	return _poly(points, color, z)


func _ground() -> void:
	_rect(Rect2(0, 0, 1280, 720), Color(0.42, 0.58, 0.34), -10)
	# Mown checker bands + dirt path (flat Cainos-like read, stand-in only).
	for i in 8:
		if i % 2 == 0:
			_rect(Rect2(i * 160, 0, 160, 720), Color(0.46, 0.62, 0.37), -9)
	_poly(
		PackedVector2Array(
			[Vector2(0, 560), Vector2(1280, 300), Vector2(1280, 430), Vector2(0, 700)]
		),
		Color(0.78, 0.68, 0.50),
		-8
	)
	_poly(
		PackedVector2Array(
			[Vector2(0, 585), Vector2(1280, 325), Vector2(1280, 405), Vector2(0, 675)]
		),
		Color(0.83, 0.74, 0.56),
		-7
	)
	# House: parchment walls, terracotta roof, ink door (top-down-ish).
	_ellipse(Vector2(255, 300), Vector2(150, 26), Color(0, 0, 0, 0.18), -6)
	_rect(Rect2(150, 190, 210, 105), Color(0.91, 0.86, 0.74), 1)
	_poly(
		PackedVector2Array([Vector2(135, 195), Vector2(255, 120), Vector2(375, 195)]),
		Color(0.72, 0.38, 0.26),
		2
	)
	_rect(Rect2(235, 240, 40, 55), Color(0.30, 0.22, 0.16), 2)
	_rect(Rect2(175, 220, 34, 30), Color(0.55, 0.68, 0.72), 2)
	_rect(Rect2(300, 220, 34, 30), Color(0.55, 0.68, 0.72), 2)
	# Trees + flowers scatter.
	for pos in [Vector2(1050, 180), Vector2(1150, 300), Vector2(120, 470), Vector2(950, 560)]:
		_rect(Rect2(pos.x - 6, pos.y, 12, 34), Color(0.36, 0.26, 0.18), 1)
		_ellipse(pos + Vector2(0, -26), Vector2(52, 44), Color(0.24, 0.44, 0.26), 2)
		_ellipse(pos + Vector2(-14, -40), Vector2(34, 28), Color(0.32, 0.54, 0.32), 3)
	var rng := RandomNumberGenerator.new()
	rng.seed = 5
	for i in 70:
		var p := Vector2(rng.randf_range(20, 1260), rng.randf_range(110, 700))
		_ellipse(
			p,
			Vector2(4, 3),
			[Color(0.95, 0.85, 0.45), Color(0.92, 0.92, 0.95), Color(0.85, 0.55, 0.65)][i % 3],
			-5
		)


func _actor(centre: Vector2, body: Color, core: Color) -> void:
	_ellipse(centre + Vector2(0, 34), Vector2(30, 10), Color(0, 0, 0, 0.25), 3)
	_poly(
		PackedVector2Array(
			[centre + Vector2(0, -52), centre + Vector2(26, 30), centre + Vector2(-26, 30)]
		),
		body,
		4
	)
	_ellipse(centre + Vector2(0, -38), Vector2(15, 15), Color(0.95, 0.85, 0.72), 5)
	_poly(
		PackedVector2Array(
			[
				centre + Vector2(0, -14),
				centre + Vector2(9, 2),
				centre + Vector2(0, 18),
				centre + Vector2(-9, 2)
			]
		),
		core,
		5
	)


func _shot(out_dir: String, name: String, frames: int) -> Error:
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out_dir.path_join(name + ".png"))
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	return err


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out_dir := args[0] if args.size() > 0 else "user://cycle5_lane3"
	_ground()
	_actor(Vector2(560, 420), Color(0.38, 0.28, 0.62), Color(0.85, 0.75, 1.0))
	_actor(Vector2(760, 380), Color(0.16, 0.08, 0.26), Color(0.65, 0.35, 1.0))
	var vfx := CainosCrystalVfx2D.new()
	root.add_child(vfx)
	var hud := CainosHudCandidate.new()
	root.add_child(hud)
	hud.set_objective("Bring the second bowl to Alba")
	hud.set_hp(0.72, "72 / 100")
	hud.set_shards(9)
	for i in 20:
		await process_frame
	# Shot 1: crystal blade hit mid-burst. llvmpipe frames are slow, so
	# slow time for the capture only (labelled in evidence README).
	Engine.time_scale = 0.15
	print("HIT spawn=", vfx.spawn_crystal_hit(Vector2(745, 360), Vector2(0.85, -0.4)))
	print("HIT spawn2=", vfx.spawn_crystal_hit(Vector2(790, 410), Vector2(0.6, 0.5)))
	var err := await _shot(out_dir, "01_crystal_hit_hud", 4)
	Engine.time_scale = 1.0
	print("VFX stats=", vfx.stats())
	print("POOL spawn=", vfx.spawn_corruption_pool(Vector2(880, 500), 84.0, 30.0))
	vfx.set_weather(0.7, Vector2(640, 360))
	hud.set_hp(0.24, "24 / 100")
	hud.set_shards(4)
	hud.show_interact("✦  Talk to Alba")
	for i in 40:
		await process_frame
	hud.toast("Corruption nearby — cleanse the pool", 30.0)
	err = await _shot(out_dir, "02_corruption_rain_lowhp", 4) if err == OK else err
	print("VFX stats2=", vfx.stats())
	# Shot 3: clean readability, weather off, full HP, new objective.
	vfx.set_weather(0.0, Vector2(640, 360))
	hud.hide_interact()
	hud.set_hp(1.0, "100 / 100")
	hud.set_shards(12)
	hud.set_objective("Reach the Briarford gate")
	err = await _shot(out_dir, "03_hud_clean", 35) if err == OK else err
	quit(0 if err == OK else 1)
