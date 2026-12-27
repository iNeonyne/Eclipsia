extends AutoworkTest
## Q-12 bounded honest: StreamingCoordinator decision loop wired in
## Main (cell tracking, hysteresis caps, delta mirror to SaveGame).
## NOT threaded loading: West world stays resident, no scene/resource
## is loaded or freed by the coordinator; device seam/residency proof
## remains NOT RUN. These tests pin exactly that bound.


func test_coordinator_tracks_cells_and_mirrors_deltas() -> void:
	var player := Node2D.new()
	player.position = Vector2(320.0, 320.0)
	add_child(player)
	var save := SaveGame.new()
	add_child(save)
	var coordinator := StreamingCoordinator.new()
	add_child(coordinator)
	coordinator.bind(player, save)
	assert_true(coordinator.ticks >= 1)
	var stats := coordinator.stats()
	assert_true((stats["resident_ids"] as Array).size() > 0)
	assert_true((stats["resident_ids"] as Array).size()
		<= ResourceStreaming.DEFAULT_MAX_RESIDENT)
	# Teleport east across the West world: decisions follow, caps hold.
	player.position = Vector2(3200.0, 700.0)
	for i in 10:
		coordinator.tick_now()
	stats = coordinator.stats()
	assert_true((stats["resident_ids"] as Array).size()
		<= ResourceStreaming.DEFAULT_MAX_RESIDENT)
	# World-state delta mirrors into the save by stable ID.
	assert_true(coordinator.set_delta("shrine_west", {"cleansed": true}))
	coordinator.sync_to_save()
	var deltas: Dictionary = save.state.get("world_deltas", {})
	assert_true(bool((deltas.get("shrine_west", {}) as Dictionary)
		.get("cleansed", false)))
	remove_child(coordinator)
	coordinator.free()
	remove_child(save)
	save.free()
	remove_child(player)
	player.free()
