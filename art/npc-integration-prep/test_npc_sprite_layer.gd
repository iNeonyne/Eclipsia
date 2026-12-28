extends SceneTree
## Assert script for NpcSpriteLayer (prep lane, cycle2).
## In-project run (integrator, after drop-in):
##   blazium --headless --script res://scripts/world/test_npc_sprite_layer.gd
## Exit 0 = all asserts pass, 1 = failure (printed). Needs the
## project's NpcStaging/RegionModels globals and an imported
## project (global class cache; run --import first if class_name
## resolution fails). Art-independent:
## bind is driven against an empty stub staging node, so no kit
## is hidden and nothing can bind — statuses are the assert.
## Pure-math asserts (scale, re-anchor, sector) need no scene.

var _failures := 0


func _check(cond: bool, label: String) -> void:
	if cond:
		print("  ok: ", label)
	else:
		_failures += 1
		printerr("  FAIL: ", label)


func _approx(a: float, b: float) -> bool:
	return absf(a - b) < 0.000001


func _init() -> void:
	print("NpcSpriteLayer asserts")
	# --- scale / re-anchor formula (368 frozen vs 378 detailed)
	for cell_m in [1.8, 2.07, 2.9]:
		var ps := NpcSpriteLayer.pixel_size_for(cell_m)
		_check(_approx(ps, cell_m / 384.0),
				"pixel_size shared cell=%f" % cell_m)
		_check(_approx(NpcSpriteLayer.feet_offset_m(cell_m, 368),
				176.0 * ps), "feet 368 = 176ps cell=%f" % cell_m)
		_check(_approx(NpcSpriteLayer.feet_offset_m(cell_m, 378),
				186.0 * ps), "feet 378 = 186ps cell=%f" % cell_m)
		_check(_approx(NpcSpriteLayer.feet_offset_m(cell_m, 378)
				- NpcSpriteLayer.feet_offset_m(cell_m, 368),
				10.0 * ps), "378-368 delta = 10ps cell=%f" % cell_m)
	_check(NpcSpriteLayer.reanchor_shift_px(378) == -10,
			"re-anchor 378->368 shifts art up 10px")
	_check(NpcSpriteLayer.reanchor_shift_px(368) == 0,
			"re-anchor 368->368 is identity")

	# --- sector selection (screen-relative, yaw 45)
	var toward := NpcSpriteLayer.TOWARD_CAMERA
	var right := NpcSpriteLayer.SCREEN_RIGHT
	_check(NpcSpriteLayer.sector_for(toward) == 0, "toward viewer = s")
	_check(NpcSpriteLayer.sector_for(right) == 2, "screen-right = e")
	_check(NpcSpriteLayer.sector_for(-toward) == 4, "away = n")
	_check(NpcSpriteLayer.sector_for(-right) == 6, "screen-left = w")
	_check(NpcSpriteLayer.sector_for(Vector3(1, 0, 0)) == 1,
			"world east = se (front-right on screen)")
	_check(NpcSpriteLayer.sector_for(Vector3(0, 0, 1)) == 7,
			"world south = sw (front-left on screen)")
	_check(NpcSpriteLayer.sector_for(Vector3(0, 0, -1)) == 3,
			"world north = ne (back-right on screen)")
	_check(NpcSpriteLayer.sector_for(Vector3(-1, 0, 0)) == 5,
			"world west = nw (back-left on screen)")
	# Hysteresis: 25deg off front stays s, 35deg switches to se.
	var v25 := toward * cos(deg_to_rad(25.0)) \
			+ right * sin(deg_to_rad(25.0))
	var v35 := toward * cos(deg_to_rad(35.0)) \
			+ right * sin(deg_to_rad(35.0))
	_check(NpcSpriteLayer.sector_for(v25, 0) == 0,
			"hysteresis holds s at 25deg")
	_check(NpcSpriteLayer.sector_for(v35, 0) == 1,
			"hysteresis releases to se at 35deg")
	_check(NpcSpriteLayer.sector_for(Vector3.ZERO, 3) == 3,
			"deadzone keeps current sector")
	_check(NpcSpriteLayer.sector_for(Vector3.ZERO) == 0,
			"deadzone with no current defaults s")

	# --- SPECS table shape
	var detailed := ["shrine_keeper", "guard_captain", "innkeeper",
			"scout_cartographer", "smith", "messenger_boy"]
	_check(NpcSpriteLayer.SPECS.size() == 14, "14 spec rows (8+6)")
	for id: String in detailed:
		var spec: Dictionary = NpcSpriteLayer.SPECS[id]
		_check(not bool(spec["enabled"]), id + " disabled")
		_check(int(spec["ground_y"]) == 378, id + " ground_y 378")
		_check(String(spec["facing_mode"]) == "sector8",
				id + " sector8")
		_check(not bool(spec["kit_required"]),
				id + " kit not required")
		_check(int(spec["figure_px"]) > 0, id + " figure_px set")
	for id: String in ["alba", "nia", "maren"]:
		var spec: Dictionary = NpcSpriteLayer.SPECS[id]
		_check(bool(spec["enabled"]) and int(spec["ground_y"]) == 368
				and String(spec["facing_mode"]) == "flip",
				id + " enabled flip 368 (unchanged)")

	# --- bind against empty stub: nothing binds, nothing hidden,
	# detailed rows inert, cast rows fall back on missing kit.
	var layer := NpcSpriteLayer.new()
	var stub := Node3D.new()
	var refused := layer.bind(stub, 0.0)
	_check(refused.is_empty(), "bind(0.0) refused")
	var st := layer.bind(stub, 2.07)
	_check(st.size() == 14, "status covers all 14 ids")
	for id: String in detailed:
		_check(String(st[id]) == "kit_fallback:disabled_no_placement",
				id + " disabled_no_placement")
	for id: String in ["millow_repairer", "ford_trader",
			"villager_woman", "villager_man", "villager_child"]:
		_check(String(st[id]) == "kit_fallback:no_detailed_sprite",
				id + " no_detailed_sprite (unchanged)")
	for id: String in ["alba", "nia", "maren"]:
		_check(String(st[id]) == "kit_fallback:no_kit_body",
				id + " no_kit_body vs empty stub")
	_check(layer.bound_ids().is_empty(), "no sprites vs empty stub")
	_check(layer.bind(stub, 2.07) == st, "double bind is no-op")
	layer.set_talking("nia") # no sprites: must not crash
	layer.tick(Vector3(1, 0, 1))
	layer.unbind_all()
	_check(layer.status.is_empty(), "unbind_all clears status")
	layer.free()
	stub.free()

	if _failures == 0:
		print("PASS: all NpcSpriteLayer asserts")
		quit(0)
	else:
		printerr("FAIL: %d assert(s)" % _failures)
		quit(1)
