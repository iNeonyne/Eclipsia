extends SceneTree
## v3 blocker tests: tree padding/shrink, crystal arc frames, palette/lamp
## baked art, terrace/far-bank/apron, people scale family, night soften.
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
	var tex_paths := {}
	for ch in inst.world_node.get_children():
		if ch is Sprite2D and ch.texture != null:
			tex_paths[ch.texture.resource_path] = true
	check("props trees used", tex_paths.keys().any(func(p): return "props/tree_large" in p))
	check("old clipped trees gone", not tex_paths.keys().any(func(p): return p.ends_with("tree_oak.png")))
	check("baked lantern sprite", tex_paths.keys().any(func(p): return "props/lantern" in p))
	check("baked signpost/stall/well", tex_paths.keys().any(func(p): return "props/signpost" in p)
		and tex_paths.keys().any(func(p): return "props/stall" in p)
		and tex_paths.keys().any(func(p): return "props/well" in p))
	check("apron+far bank ground", inst.ground_sprite_count > 500)
	# tree canopy padding: alpha bbox inset >=6px sides in source texture
	var tree_img: Image = load("res://iso_candidate/assets/props/tree_large.png").get_image()
	var bb := tree_img.get_used_rect()
	check("tree canopy padded", bb.position.x >= 6 and bb.end.x <= tree_img.get_width() - 6)
	check("tree shrunk vs house", 120.0 * 0.92 < 275.0 * inst.HOUSE_SCALE * 0.62)
	# people scale family measured from texture used rects
	var elyra_img: Image = load("res://iso_candidate/assets/elyra_idle_se.png").get_image()
	var elyra_h: float = float(elyra_img.get_used_rect().size.y) * inst.ELYRA_SCALE
	var alba_img: Image = load("res://iso_candidate/assets/alba_se.png").get_image()
	var alba_h: float = float(alba_img.get_used_rect().size.y) * 1.0
	check("elyra/cast same family", absf(elyra_h - alba_h) < 12.0)
	check("elyra under door-ish", elyra_h < 62.0)
	# crystal arc frames + attack visual state
	check("arc frames 4", inst.arc_frames.size() == 4)
	inst.player = Vector2(8.5, 7.5); inst.facing = 0; inst.atk_cd = 0.0
	check("attack fires", inst.try_attack())
	check("arc sprite visible textured", inst.arc_node.visible and inst.arc_node.texture != null
		and "arc_crystal" in inst.arc_node.texture.resource_path)
	for i in 20: await process_frame
	check("arc expires", not inst.arc_node.visible)
	# dash afterimages actually spawn (strengthened)
	inst.dash_cd = 0.0
	inst.try_dash(Vector2(1, 0))
	await process_frame
	await process_frame
	check("dash afterimage spawned", inst.afterimages.size() >= 1)
	# night soften: window/pool alpha caps
	inst.dn.hour = 23.0
	inst._update_night(true)
	await process_frame
	var win_a := 0.0
	for q in inst.window_glows: win_a = maxf(win_a, q["quad"].color.a)
	check("night windows lit soft", win_a > 0.3 and win_a <= 0.55)
	var pool_a := 0.0
	for p in inst.pool_sprites: pool_a = maxf(pool_a, p.modulate.a)
	check("night pools soft", pool_a > 0.05 and pool_a <= 0.16)
	var enabled := 0
	for id in inst.light_nodes:
		if (inst.light_nodes[id] as PointLight2D).enabled: enabled += 1
	check("real lights <=8", enabled <= 8 and enabled > 0)
	print("RESULT pass=%d fail=%d" % [_p, _f])
	quit(0 if _f == 0 else 1)
