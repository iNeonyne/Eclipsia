extends SceneTree
## Internal QC capture for CombatVfx (real Blazium renderer, Xvfb +
## opengl3; --headless is dummy rendering = blank). NOT for Neonyne
## unless asked. Usage:
##   xvfb-run -a blazium --path . --rendering-driver opengl3 \
##     --resolution 1280x720 -s res://tools/capture_combat_vfx.gd -- <out.png>
## Layout: left = dark battlefield, right = light marble. Telegraph
## progress stages, corruption pools, hit tiers, shard trail, burst and
## heal motes are checked for contrast on BOTH backgrounds (Q9).

func _rect(parent: Node, rect: Rect2, color: Color) -> void:
	var poly := Polygon2D.new()
	poly.polygon = PackedVector2Array([
		rect.position, rect.position + Vector2(rect.size.x, 0.0),
		rect.position + rect.size, rect.position + Vector2(0.0, rect.size.y)])
	poly.color = color
	poly.z_index = -10
	parent.add_child(poly)


func _label(parent: Node, at: Vector2, text: String, color: Color) -> void:
	var label := Label.new()
	label.position = at
	label.text = text
	label.add_theme_color_override("font_color", color)
	label.add_theme_font_size_override("font_size", 20)
	label.z_index = 20
	parent.add_child(label)


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://combat_vfx.png"
	var world := Node2D.new()
	root.add_child(world)
	_rect(world, Rect2(0, 0, 640, 720), Color(0.10, 0.09, 0.14)) ## Dark.
	_rect(world, Rect2(640, 0, 640, 720), Color(0.88, 0.86, 0.80)) ## Marble.
	_label(world, Vector2(24, 16), "DARK BATTLEFIELD", Color.WHITE)
	_label(world, Vector2(664, 16), "LIGHT MARBLE", Color(0.15, 0.13, 0.18))

	var vfx := CombatVfx.new()
	world.add_child(vfx)
	await process_frame

	# Telegraph fill/rim contrast at three progress stages, both floors.
	var t1 := vfx.spawn_danger_telegraph(Vector2(170, 210), 95.0)
	vfx.set_telegraph_progress(t1, 0.15)
	var t2 := vfx.spawn_danger_telegraph(Vector2(450, 210), 95.0)
	vfx.set_telegraph_progress(t2, 0.55)
	var t3 := vfx.spawn_danger_telegraph(Vector2(810, 210), 95.0)
	vfx.set_telegraph_progress(t3, 0.55)
	var t4 := vfx.spawn_danger_telegraph(Vector2(1090, 210), 95.0)
	vfx.set_telegraph_progress(t4, 0.95) ## Lock snap.
	_label(world, Vector2(110, 320), "tele 0.15", Color.WHITE)
	_label(world, Vector2(390, 320), "tele 0.55", Color.WHITE)
	_label(world, Vector2(750, 320), "tele 0.55", Color(0.15, 0.13, 0.18))
	_label(world, Vector2(1020, 320), "tele 0.95 lock", Color(0.15, 0.13, 0.18))

	# Corruption pools on both floors.
	vfx.spawn_corruption_pool(Vector2(170, 480), 90.0, 7)
	vfx.spawn_corruption_pool(Vector2(810, 480), 90.0, 3)
	_label(world, Vector2(100, 585), "corruption", Color.WHITE)
	_label(world, Vector2(740, 585), "corruption", Color(0.15, 0.13, 0.18))

	# Shard trail ribbon (dark side) + hit tiers + burst + heal.
	var trail := vfx.begin_shard_trail(&"radiance", 16.0)
	for i in 24:
		var t := float(i) / 23.0
		vfx.update_shard_trail(trail, Vector2(
			lerpf(60.0, 580.0, t), 660.0 - sin(t * PI) * 90.0))
	# Warm up first: first frames carry shader-compile delta spikes that
	# would expire one-shot particles before the capture frame. Slow
	# time for inspection only (xvfb software frames run ~40 ms+).
	Engine.time_scale = 0.2
	for i in 6:
		await process_frame
	vfx.spawn_hit_spark(Vector2(450, 470), Vector2.RIGHT,
			CombatVfx.Tier.KILL, &"ember")
	vfx.spawn_hit_spark(Vector2(1090, 470), Vector2.LEFT,
			CombatVfx.Tier.HEAVY, &"radiance")
	vfx.spawn_hit_spark(Vector2(450, 600), Vector2.RIGHT,
			CombatVfx.Tier.SKILL, &"void")
	vfx.burst_for_skill(&"pale_harvest", Vector2(1090, 610))
	vfx.spawn_heal_motes(Vector2(170, 640), 14)
	_label(world, Vector2(380, 520), "kill ember", Color.WHITE)
	_label(world, Vector2(1010, 520), "heavy radiance", Color(0.15, 0.13, 0.18))

	# Let sparks/rings reach mid-flight, then capture the real frame.
	for i in 8:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("COMBAT_VFX_CAPTURE ", "PASS" if err == OK else "FAIL", " ", out,
			" ", img.get_size(), " stats=", vfx.stats())
	quit(0 if err == OK else 1)
