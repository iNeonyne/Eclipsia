extends SceneTree
## Headless integration tests: occlusion, art slots, light hysteresis/range,
## HUD layer contract, slice scene builds with <=8 real lights.
const OCC := preload("res://iso_candidate/iso_occlusion.gd")
const SLOT := preload("res://iso_candidate/iso_art_slot.gd")
const SL := preload("res://iso_candidate/static_lights.gd")
const Slice := preload("res://iso_candidate/briarford_iso_slice.tscn")
var _p := 0
var _f := 0
func check(n: String, ok: bool) -> void:
	if ok: _p += 1; print("PASS ", n)
	else: _f += 1; print("FAIL ", n)
func _init() -> void:
	# occlusion: house footprint (5,2,2,2); actor behind (north) occluded
	var fp := Rect2(5, 2, 2, 2)
	check("behind house occluded", OCC.occludes(fp, Vector2(5.5, 1.2)))
	check("in front not occluded", not OCC.occludes(fp, Vector2(7.5, 5.5)))
	check("far north not occluded", not OCC.occludes(fp, Vector2(5.5, -3.0)))
	check("side column not occluded", not OCC.occludes(fp, Vector2(1.0, 4.0)))
	check("faded alpha target", OCC.target_alpha(fp, Vector2(5.5, 1.2)) < 0.5)
	check("solid alpha target", OCC.target_alpha(fp, Vector2(7.5, 5.5)) == 1.0)
	check("alpha approach no pop", OCC.approach(1.0, 0.32, 0.016) > 0.85)
	# art slot contract
	var s = SLOT.new("inn", fp, 1, "res://iso_candidate/assets/house_iso.png",
		Vector2(0.44, 0.96), 0.92, Color.WHITE, {"door": Vector2(0.75, 0.68)})
	check("slot normal path derived", s.normal_path.ends_with("house_iso_n.png"))
	check("slot anchor grid south vertex", s.anchor_grid() == Vector2(7, 4))
	check("slot offset pins anchor", s.sprite_offset(Vector2(200, 200)) == Vector2(-88, -192))
	check("moving anchor reserved", s.anchor_screen("door", Vector2(200, 200), Vector2.ZERO).x > 0)
	check("missing anchor falls back", s.anchor_screen("nope", Vector2(9, 9), Vector2(3, 3)) == Vector2(3, 3))
	# light hysteresis + range cap
	var sl = SL.new()
	for i in 12:
		sl.register("l%d" % i, Vector2(i * 80, 0), "lamp")
	var first: Array = sl.real_light_ids(Vector2.ZERO)
	check("cap 8 with hysteresis", first.size() == 8)
	var drift: Array = sl.real_light_ids(Vector2(30, 0)) # small camera drift
	check("hysteresis keeps incumbents", drift == first)
	var sl2 = SL.new()
	sl2.register("far", Vector2(5000, 0), "lamp")
	sl2.register("near", Vector2(50, 0), "lamp")
	check("range cap excludes far lamp", sl2.real_light_ids(Vector2.ZERO) == ["near"])
	sl2.register("hero", Vector2(5000, 0), "brazier", 160.0, 10)
	check("priority bypasses range", "hero" in sl2.real_light_ids(Vector2.ZERO))
	# slice scene integration
	var inst: Node2D = Slice.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	check("slice houses built", inst.house_sprites.size() == 4)
	check("slice elyra sprite", inst.elyra_sprite != null and inst.elyra_sprite.texture != null)
	check("slice hud on canvaslayer", inst.hud != null and inst.hud.get_parent() is CanvasLayer
		and (inst.hud.get_parent() as CanvasLayer).layer == 10)
	inst.dn.hour = 23.0
	await process_frame
	await process_frame
	var enabled := 0
	for id in inst.light_nodes:
		if (inst.light_nodes[id] as PointLight2D).enabled:
			enabled += 1
	check("real lights <=8 in scene", enabled <= 8 and enabled > 0)
	check("night lamps energy", inst.dn.lamp_intensity() > 0.9)
	# movement integration: stair climb + bridge + occlusion in scene
	inst.player = Vector2(11.5, 7.5)
	var r: Dictionary = inst.world.move_actor(inst.player, Vector2(1.6, 0))
	check("scene stair to terrace", (r["pos"] as Vector2).x > 12.5 and float(r["z"]) >= 1.9)
	inst.player = Vector2(3.5, 7.5)
	var r2: Dictionary = inst.world.move_actor(inst.player, Vector2(-2.4, 0))
	check("scene bridge over river", (r2["pos"] as Vector2).x < 1.6)
	inst.player = Vector2(5.5, 1.2) # behind inn
	await process_frame
	await process_frame
	await process_frame
	check("scene occlusion fades inn", (inst.house_sprites["inn"] as Sprite2D).modulate.a < 0.95)
	print("RESULT pass=%d fail=%d" % [_p, _f])
	quit(0 if _f == 0 else 1)
