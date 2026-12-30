extends SceneTree
## Occlusion guarantee tests: Elyra never disappears behind house/tree/prop.
## Pure logic + scene integration. Candidate, Gate 1A 0/18, device NOT RUN.
const OCC := preload("res://iso_candidate/iso_occlusion.gd")
const Slice := preload("res://iso_candidate/briarford_iso_slice.tscn")
var _p := 0
var _f := 0
func check(n: String, ok: bool) -> void:
	if ok: _p += 1; print("PASS ", n)
	else: _f += 1; print("FAIL ", n)
func _init() -> void:
	# --- footprint test, all kinds ---
	var house := Rect2(4, 1, 3, 3)
	check("behind house occluded", OCC.occludes(house, Vector2(5.5, 0.7)))
	check("front of house safe", not OCC.occludes(house, Vector2(7.5, 5.5)))
	check("far north safe", not OCC.occludes(house, Vector2(5.5, -3.0)))
	check("side column safe", not OCC.occludes(house, Vector2(0.5, 4.0)))
	var tree := Rect2(3, 3, 1, 1)
	check("behind tree occluded", OCC.occludes(tree, Vector2(3.5, 2.6)))
	check("front of tree safe", not OCC.occludes(tree, Vector2(4.5, 4.6)))
	var prop := Rect2(5.8, 8.9, 1, 1) # stall footprint
	check("behind prop occluded", OCC.occludes(prop, Vector2(6.3, 8.5)))
	check("front of prop safe", not OCC.occludes(prop, Vector2(7.3, 10.4)))
	# --- per-kind faded alpha: readable through, not invisible wall ---
	check("house alpha 0.32", is_equal_approx(OCC.faded_alpha("house"), 0.32))
	check("tree alpha 0.38", is_equal_approx(OCC.faded_alpha("tree"), 0.38))
	check("prop alpha 0.45", is_equal_approx(OCC.faded_alpha("prop"), 0.45))
	check("unknown kind defaults house", is_equal_approx(OCC.faded_alpha("x"), 0.32))
	check("target alpha occluded", OCC.target_alpha(house, Vector2(5.5, 0.7)) < 0.5)
	check("target alpha safe solid", OCC.target_alpha(house, Vector2(7.5, 5.5)) == 1.0)
	# --- hysteresis: boundary sticky once on, not before ---
	var edge := Vector2(5.0, -1.6) # just outside cold column margin, inside warm
	check("edge not occluded cold", not OCC.occludes(house, edge, 2.2, false))
	check("edge stays occluded warm", OCC.occludes(house, edge, 2.2, true))
	# --- screen-rect depth test ---
	var actor := Rect2(100, 100, 64, 64)
	check("front rect covering occludes",
		OCC.screen_occludes(Rect2(90, 60, 90, 110), 500, actor, 400))
	check("behind rect never occludes",
		not OCC.screen_occludes(Rect2(90, 60, 90, 110), 300, actor, 400))
	check("level rect never occludes",
		not OCC.screen_occludes(Rect2(90, 60, 90, 110), 400, actor, 400))
	check("tiny corner overlap safe",
		not OCC.screen_occludes(Rect2(158, 158, 40, 40), 500, actor, 400))
	check("no overlap safe",
		not OCC.screen_occludes(Rect2(300, 300, 40, 40), 500, actor, 400))
	var core := OCC.core_rect(Rect2(0, 0, 100, 100))
	check("core rect shrinks corners", core.position.x > 0 and core.size.x < 100)
	check("blocked footprint+cover", OCC.blocked(true, 0.25))
	check("blocked strong cover alone", OCC.blocked(false, 0.6))
	check("side house footprint only safe", not OCC.blocked(true, 0.05))
	check("weak cover alone safe", not OCC.blocked(false, 0.3))
	check("screen cover fraction", OCC.screen_cover(Rect2(90, 60, 90, 110), 500, actor, 400) > 0.5)
	# --- silhouette target + approach speeds ---
	check("silhouette on when occluded", OCC.silhouette_target(true) > 0.9)
	check("silhouette off when clear", OCC.silhouette_target(false) == 0.0)
	check("fade-in faster than restore",
		OCC.approach_occluder(1.0, 0.32, 0.05) < 1.0 - (OCC.approach_occluder(0.32, 1.0, 0.05) - 0.32))
	check("approach no pop one frame", OCC.approach(1.0, 0.32, 0.016) > 0.85)
	check("silhouette near-instant", OCC.approach(0.0, 0.95, 0.1, OCC.SILHOUETTE_RATE) > 0.75)
	# --- scene integration ---
	var inst: Node2D = Slice.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	var kinds := {}
	for o in inst.occluders:
		kinds[o["kind"]] = int(kinds.get(o["kind"], 0)) + 1
	check("houses registered", int(kinds.get("house", 0)) == 4)
	check("trees registered", int(kinds.get("tree", 0)) >= 6)
	check("props+lamps registered", int(kinds.get("prop", 0)) >= 20)
	check("silhouette node exists", inst.elyra_silhouette != null)
	check("ring node exists", inst.elyra_ring != null)
	# behind inn: fade + silhouette on
	inst.player = Vector2(5.5, 0.7); inst.player_z = 1.0
	for i in 30: await process_frame
	check("scene behind house occluded flag", inst.elyra_occluded)
	check("scene inn faded", (inst.house_sprites["inn"] as Sprite2D).modulate.a < 0.5)
	check("scene silhouette visible", inst.elyra_silhouette.visible
		and inst.elyra_silhouette.modulate.a > 0.7)
	check("scene ring visible", inst.elyra_ring.visible and inst.elyra_ring.color.a > 0.2)
	check("silhouette above world below hud", inst.elyra_silhouette.z_index == 3500)
	# behind a prop (stall at 6.3,9.4): prop fades too
	inst.player = Vector2(6.3, 8.6)
	for i in 30: await process_frame
	var prop_faded := false
	for o in inst.occluders:
		if o["kind"] == "prop" and (o["spr"] as Sprite2D).modulate.a < 0.7:
			prop_faded = true
	check("scene behind prop fades prop", prop_faded)
	check("scene behind prop silhouette on", inst.elyra_occluded)
	check("scene stacked house+prop both fade", (inst.house_sprites["cottage_b"] as Sprite2D).modulate.a < 0.5)
	# open ground: everything restores, silhouette off
	inst.player = Vector2(8.5, 7.5)
	for i in 90: await process_frame
	check("scene open ground not occluded", not inst.elyra_occluded)
	check("scene silhouette off in open", not inst.elyra_silhouette.visible)
	check("scene inn restored", (inst.house_sprites["inn"] as Sprite2D).modulate.a > 0.9)
	print("RESULT pass=%d fail=%d" % [_p, _f])
	quit(0 if _f == 0 else 1)
