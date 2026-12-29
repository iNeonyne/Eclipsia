extends AutoworkTest
## West route connected to main (2026-12-29) — RETIRED cycle3:
## main no longer loads a 3D west route (Cainos pivot deleted the
## scene); it must compose cleanly with west_route_loaded=false
## and no WestRoute3D node, never error or fake the route.
## Headless only; device/playtest/look NOT RUN, Gate 1A unchanged.


func test_main_loads_west_route_connected_to_town() -> void:
	var main: Node = (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate()
	(Engine.get_main_loop() as SceneTree).root.add_child(main)
	await (Engine.get_main_loop() as SceneTree).process_frame
	assert_false(bool(main.get("west_route_loaded")),
			"west route retired, not loaded")
	assert_null(main.get("west_route"))
	assert_null(main.get_node_or_null("WestRoute3D"))
	assert_false(ResourceLoader.exists(
			"res://scenes/world/west_route_3d.tscn"))
	main.queue_free()
