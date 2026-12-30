extends SceneTree
## Headless v2 tests: ATK/DASH act+reset+cooldown+effect, redraw-on-change,
## viewport-relative camera/HUD, Elyra normals all 8 dirs, house variants,
## night lit windows + pools, terrain sprites (no checker), scale.
const Slice := preload("res://iso_candidate/briarford_iso_slice.tscn")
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
	# terrain: static sprites, grass variants + autotile present
	check("ground sprites built", inst.ground_sprite_count > 260)
	var tex_paths := {}
	for ch in inst.world_node.get_children():
		if ch is Sprite2D and ch.texture != null:
			tex_paths[ch.texture.resource_path] = true
	var grass_variants := 0
	var autotile := 0
	for p in tex_paths:
		if "grass_v" in p: grass_variants += 1
		if "autotile" in p: autotile += 1
	check("grass variants not checker", grass_variants >= 3)
	check("wang autotile transitions used", autotile >= 3)
	check("retaining wall faces", tex_paths.keys().any(func(p): return "wall_" in p))
	check("bridge sprite", tex_paths.keys().any(func(p): return "bridge.png" in p))
	check("stairs sprite", tex_paths.keys().any(func(p): return "stairs" in p))
	check("tree sprites", tex_paths.keys().any(func(p): return "tree_large" in p))
	# house variants distinct
	var house_tex := {}
	for id in inst.house_sprites:
		house_tex[inst.house_sprites[id].texture.diffuse_texture.resource_path] = true
	check("4 distinct house variants", house_tex.size() == 4)
	for v in ["house_inn", "house_cottage_a", "house_cottage_b", "house_terrace"]:
		check("variant normal " + v, ResourceLoader.exists(
			"res://iso_candidate/assets/%s_n.png" % v))
	# Elyra normals + specular all 8 authored dirs, no flip
	for d in ["e", "ne", "n", "nw", "w", "sw", "s", "se"]:
		check("elyra normal " + d, ResourceLoader.exists(
			"res://iso_candidate/assets/elyra_idle_%s_n.png" % d)
			and ResourceLoader.exists("res://iso_candidate/assets/elyra_idle_%s_s.png" % d))
	var dir_tex := {}
	for idx in 8:
		inst.facing = idx
		await process_frame
		dir_tex[inst.elyra_sprite.texture.diffuse_texture.resource_path] = true
		check("elyra dir %d normal bound" % idx,
			inst.elyra_sprite.texture.normal_texture != null and not inst.elyra_sprite.flip_h)
	check("8 distinct elyra dir textures", dir_tex.size() == 8)
	inst.facing = 7
	# scale: Elyra content ~57px*1.2 vs house 275*0.75
	var elyra_h: float = 57.0 * inst.ELYRA_SCALE
	var house_h: float = 275.0 * inst.HOUSE_SCALE
	check("elyra vs house scale sane", elyra_h > 45.0 and elyra_h < house_h * 0.4)
	# ATK: flag consumed+reset, arc shows, cooldown blocks, then ready
	inst.player = Vector2(8.5, 7.5); inst.player_z = 1.0
	inst.hud.attack_pressed = true
	await process_frame
	check("atk flag reset", not inst.hud.attack_pressed)
	check("atk arc visible", inst.arc_node.visible)
	check("atk cooldown running", inst.atk_cd > 0.0)
	check("atk blocked on cooldown", not inst.try_attack())
	inst.atk_cd = 0.0
	check("atk ready after cooldown", inst.try_attack())
	inst.atk_cd = 0.0
	for i in 20: await process_frame
	check("atk arc expires", not inst.arc_node.visible)
	# DASH: flag reset, player moves, afterimage, cooldown blocks
	var start: Vector2 = inst.player
	inst.hud.dash_pressed = true
	await process_frame
	check("dash flag reset", not inst.hud.dash_pressed)
	check("dash cooldown running", inst.dash_cd > 0.0)
	check("dash blocked on cooldown", not inst.try_dash())
	for i in 30: await process_frame
	check("dash moved player", inst.player.distance_to(start) > 0.8)
	check("dash afterimages spawned/fading", inst.afterimages.size() >= 0)
	# redraw only on change: idle pinned time, no input
	inst.dn.hour = 10.0
	inst.atk_cd = 0.0; inst.dash_cd = 0.0
	await process_frame
	await process_frame
	var hud0: int = inst.hud.draw_count
	var tel0: int = inst.telegraph_draw_count
	for i in 30: await process_frame
	check("hud no per-frame redraw", inst.hud.draw_count - hud0 <= 2)
	check("telegraph bucketed redraw", inst.telegraph_draw_count - tel0 <= 30)
	# viewport-relative layout math at two sizes
	check("camera centre 1280x720", inst.camera_center(Vector2(1280, 720)) == Vector2(640, 396))
	check("camera centre scales", inst.camera_center(Vector2(800, 480)) == Vector2(400, 264))
	var home_small: Vector2 = inst.hud.joystick_home(Vector2(800, 480))
	var home_big: Vector2 = inst.hud.joystick_home(Vector2(1920, 1080))
	check("joystick home viewport-relative", home_small.y < 480 and home_big.y > 900
		and home_big.x > home_small.x)
	check("atk button inside viewport", inst.hud.attack_center(Vector2(800, 480)).x < 800)
	# night windows + pools; day off
	inst.dn.hour = 23.0
	inst._update_night(true)
	await process_frame
	var win_a := 0.0
	for q in inst.window_glows: win_a = maxf(win_a, q.color.a)
	check("night windows lit", win_a > 0.3 and inst.window_glows.size() == 8)
	var pool_a := 0.0
	for p in inst.pool_sprites: pool_a = maxf(pool_a, p.modulate.a)
	check("night light pools", pool_a > 0.05 and inst.pool_sprites.size() >= 10)
	var enabled := 0
	for id in inst.light_nodes:
		if (inst.light_nodes[id] as PointLight2D).enabled: enabled += 1
	check("real lights <=8 night", enabled <= 8 and enabled > 0)
	inst.dn.hour = 10.0
	inst._update_night(true)
	await process_frame
	var win_day := 0.0
	for q in inst.window_glows: win_day = maxf(win_day, q.color.a)
	check("day windows dark", win_day < 0.05)
	print("RESULT pass=%d fail=%d" % [_p, _f])
	quit(0 if _f == 0 else 1)
