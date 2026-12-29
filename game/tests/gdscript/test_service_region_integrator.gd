extends AutoworkTest
## Integrator: vendor/cooking/crafting screens + service
## interactables, authored Ch1/Ch2 region quest/enemy wiring,
## Elyra HQ LOD import socket. No real save touched (main seams).


func test_registry_service_kinds() -> void:
	var r := InteractableRegistry.default_west()
	var ctx := {"position": Vector3(3.4, 0, -1.6), "flags": {},
			"keys": [], "in_combat": false}
	var avail := r.select_current(ctx)
	assert_eq(String(avail.get("kind", "")), "vendor")
	assert_eq(String(avail.get("verb", "")), "Trade")
	assert_eq(String(avail.get("vendor_id", "")),
			"vendor_briarford_market")
	var result := r.execute(String(avail["id"]), ctx)
	assert_true(bool(result["ok"]))
	assert_eq(String(result["screen"]), "vendor")
	# Combat blocks services honestly.
	ctx["in_combat"] = true
	assert_eq(String(r.availability(String(avail["id"]),
			ctx)["status"]), "blocked")
	# Validation: vendor without vendor_id refused.
	var bad := InteractableRegistry.new().register(
			{"id": "x", "kind": "vendor", "position": Vector3.ZERO})
	assert_false(bool(bad["ok"]))
	# Hearth/bench verbs.
	var hearth := r.availability("briarford.hearth.inn",
			{"position": Vector3(6.2, 0, 4.6)})
	assert_eq(String(hearth["verb"]), "Cook")
	assert_eq(String(hearth["screen"]), "cooking")
	var bench := r.availability("briarford.bench.repairer",
			{"position": Vector3(-5.2, 0, -1.2)})
	assert_eq(String(bench["verb"]), "Craft")


func test_service_screen_vendor_cooking_crafting() -> void:
	var inv := SysInventory.new()
	inv.coin = 50
	var screen := ServiceScreen.new()
	add_child(screen)
	screen._build()
	assert_true(screen.open_vendor("vendor_briarford_market", inv))
	assert_true(screen.is_open())
	assert_true(bool(screen.perform_buy("barley")["ok"]))
	assert_eq(inv.count("barley"), 1)
	assert_eq(inv.coin, 46)
	assert_true(bool(screen.perform_sell("barley")["ok"]))
	assert_eq(inv.coin, 47) # sell-back at a loss, never a loop
	screen.close()
	assert_false(screen.is_open())
	# Cooking: learned + ingredients + hearth ctx.
	var cooking := SysCooking.new()
	cooking.learn("alba_soup")
	inv.add("barley", 1)
	inv.add("river_herb", 1)
	inv.add("spring_water", 1)
	assert_true(screen.open_cooking(cooking, inv,
			{"at_hearth": true, "in_combat": false}))
	assert_true(bool(screen.perform_cook("alba_soup")["ok"]))
	assert_eq(cooking.active_buff, "hearty")
	screen.close()
	# Crafting: make + session undo refunds exactly.
	var crafting := SysCrafting.new()
	crafting.learn("craft_repair_kit")
	inv.add("timber", 2)
	inv.add("iron_nails", 3)
	assert_true(screen.open_crafting(crafting, inv, 1))
	assert_true(bool(screen.perform_craft("craft_repair_kit")["ok"]))
	assert_eq(inv.count("repair_kit"), 1)
	assert_true(bool(screen.perform_undo()["ok"]))
	assert_eq(inv.count("repair_kit"), 0)
	assert_eq(inv.count("timber"), 2)
	screen.close()
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	screen.free()


func test_region_authoring_valid() -> void:
	assert_eq(RegionAuthoring.validate().size(), 0,
			str(RegionAuthoring.validate()))
	assert_eq(RegionAuthoring.spawns_for("west_ch1").size(), 3)
	assert_eq(RegionAuthoring.spawns_for("ch2").size(), 5)
	var zone := RegionAuthoring.zone_at(Vector3(146, 0, 0))
	assert_eq(String(zone.get("event", "")), "enter_millow_route")
	assert_true(RegionAuthoring.zone_at(Vector3.ZERO).is_empty())
	var registry := InteractableRegistry.default_west()
	assert_eq(RegionAuthoring.register_services(registry).size(), 0)
	assert_true(registry.has("ford.vendor.trader"))
	assert_true(registry.has("millow.hearth"))


func test_elyra_lod_socket_optimize() -> void:
	var player := Combat3DPlayerProto.new()
	add_child(player)
	player._build()
	# Cycle2: HQ GLB opt-in only, never hidden-loaded by default;
	# capsule backup stays visible until attach_visual is called.
	assert_eq(player.visual_scene_path, "")
	assert_false(player.has_visual)
	assert_true(player._mesh.visible)
	assert_not_null(player.visual_socket)
	assert_eq(player.visual_socket.get_child_count(), 0)
	var lod0 := Node3D.new()
	var mesh0 := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = Vector3(0.5, 1.7, 0.5)
	mesh0.mesh = box
	lod0.add_child(mesh0)
	var stray := CollisionShape3D.new()
	stray.shape = BoxShape3D.new()
	var body := StaticBody3D.new()
	body.add_child(stray)
	lod0.add_child(body)
	var lod1 := Node3D.new()
	var mesh1 := MeshInstance3D.new()
	mesh1.mesh = box
	lod1.add_child(mesh1)
	assert_true(player.attach_visual(lod0, lod1))
	assert_true(player.has_visual)
	assert_true(player.has_lod1)
	assert_eq(int(player.visual_stats["meshes"]), 1)
	assert_true(int(player.visual_stats["triangles"]) > 0)
	assert_eq(int(player.visual_stats["stripped"]), 1)
	assert_eq(mesh0.visibility_range_end,
			Combat3DPlayerProto.LOD0_END)
	assert_eq(mesh1.visibility_range_begin,
			Combat3DPlayerProto.LOD0_END)
	assert_eq(mesh1.visibility_range_end,
			Combat3DPlayerProto.LOD1_END)
	assert_eq(mesh1.cast_shadow,
			GeometryInstance3D.SHADOW_CASTING_SETTING_OFF)
	assert_eq(player.shards.shard_count(), 12) # shards stay separate
	player.free()


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	add_child(main)
	main._ready()
	for child_name in ["GreyboxBriarford", "BriarfordModels"]:
		var child := main.get_node_or_null(child_name)
		if child != null and child.has_method("_ready"):
			child._ready()
	main._bind_hud()
	return main


func test_main_service_and_region_wiring() -> void:
	var main := _make_main()
	assert_not_null(main.service_screen)
	assert_eq(main.region_enemies.size(),
			RegionAuthoring.ENEMY_SPAWNS.size())
	assert_not_null(main._dummy)
	# Market interact opens the vendor screen through the registry.
	main.front_end.emit_signal("new_game_requested", 0)
	# Wake is a first viewing (skip guard): finish, then skip closes.
	main.dialogue.emit_signal("dialogue_finished", "ch1_wake", false)
	main.dialogue.call("skip")
	main.player.global_position = Vector3(3.4, 0.1, -1.6)
	main._tick_world(0.3)
	assert_eq(String(main.current_interactable.get("kind", "")),
			"vendor")
	assert_eq(main.try_world_interact(), "service:vendor")
	assert_true(main.service_screen.is_open())
	assert_eq(main.service_screen.mode, "vendor")
	# Buy through the screen, then a paid inn service via main.
	var inv: RefCounted = main.systems["inventory"]
	inv.set("coin", 100)
	assert_true(bool(main.service_screen.perform_buy(
			"orchard_apple")["ok"]))
	main.service_screen.close()
	assert_true(main.open_service_screen("vendor",
			"vendor_second_bowl_inn"))
	main.player.hp = 40.0
	main._on_service_requested("vendor_second_bowl_inn", "rest")
	assert_true(bool(main.last_service_result.get("ok", false)))
	assert_true(main.player.hp > 40.0)
	main.service_screen.close()
	# Hearth cooking after first-meal unlock sync.
	var state: Dictionary = main.save.get("state")
	state["quest_flags"] = {"flag_first_meal_done": true}
	inv.call("add", "barley", 1)
	inv.call("add", "river_herb", 1)
	inv.call("add", "spring_water", 1)
	assert_true(main.open_service_screen("cooking", ""))
	assert_true(bool(main.service_screen.perform_cook(
			"alba_soup")["ok"]))
	main.service_screen.close()
	# Ch2 quest zone fires only in chapter 2, in order.
	main.player.global_position = Vector3(146, 0.1, 0)
	main._tick_quest_zones()
	assert_false(main._flag("flag_ch2_millow_route_seen"))
	state["chapter"] = 2
	main._tick_quest_zones()
	assert_true(main._flag("flag_ch2_millow_route_seen"))
	# Gate Widow death completes its beat only in sequence: refused
	# out of order here (ruin/protect beats not done), flag unmoved.
	var widow: Dictionary = {}
	for entry: Dictionary in main.region_enemies:
		if String(entry["id"]) == "ch2_gate_widow":
			widow = entry
	assert_false(widow.is_empty())
	main._on_region_enemy_died(widow)
	assert_false(main._flag("flag_ch2_gate_widow_defeated"))
	main.free()
