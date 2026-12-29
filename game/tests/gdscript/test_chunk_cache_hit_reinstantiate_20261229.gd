extends AutoworkTest
## Regression 2026-12-29: auto-mode (auto_threaded_loads) cache-hit
## re-instantiation hole. Unload frees the instance and lands the
## chunk CACHED; a later cache hit (claim_chunk or tick_chunks)
## flipped the core straight to LOADED with no load signal and no
## threaded completion, so the coordinator never re-created the
## instance. The integrator was prompted for deltas on a node that
## did not exist, and activation then "succeeded" on nothing —
## ACTIVE state, empty chunk_root, invisible chunk. The delta-guard
## tests masked this by hand-placing an instance under chunk_root.
## Headless logic only; device NOT RUN.


func _auto_coord() -> Dictionary:
	var tree := Engine.get_main_loop() as SceneTree
	var coord := StreamingCoordinator.new()
	tree.root.add_child(coord)
	var root := Node3D.new()
	tree.root.add_child(root)
	coord.chunk_root = root
	coord.auto_threaded_loads = true
	return {"coord": coord, "root": root}


func _free_rig(rig: Dictionary) -> void:
	(rig["coord"] as StreamingCoordinator).free()
	(rig["root"] as Node3D).free()


## Claim + poll until the threaded load lands an instance.
func _claim_until_instance(coord: StreamingCoordinator,
		root: Node3D, id: String) -> Node3D:
	assert_true(bool(coord.claim_chunk(id)["ok"]),
		"initial claim queues " + id)
	var tree := Engine.get_main_loop() as SceneTree
	for i in 240:
		coord.poll_threaded()
		var node := root.get_node_or_null(id) as Node3D
		if node != null:
			return node
		await tree.process_frame
	assert_true(false, "threaded instance landed for " + id)
	return null


## Drive a resident chunk out to CACHED via a far-focus tick, the
## way production unload does (instance freed, resource cached).
func _unload_to_cache(coord: StreamingCoordinator, id: String) -> void:
	coord.unpin_chunk(id)
	coord.set_focus_3d(Vector3(900, 0, 900))
	coord.tick_chunks()
	assert_eq(coord.chunks.state_of(id), ChunkStreaming.CACHED,
		id + " cached after far-focus unload")


func test_claim_cache_hit_reinstantiates_hidden_instance() -> void:
	var rig := _auto_coord()
	var coord: StreamingCoordinator = rig["coord"]
	var root: Node3D = rig["root"]
	var first := await _claim_until_instance(coord, root, "chunk_ch3")
	assert_true(coord.chunks.mark_deltas_applied("chunk_ch3"))
	assert_true(bool(coord.activate_chunk("chunk_ch3")["ok"]))
	assert_true(first.visible)
	_unload_to_cache(coord, "chunk_ch3")
	assert_null(root.get_node_or_null("chunk_ch3"),
		"unload freed the instance")
	# Fast-travel back: cache hit must re-create the instance
	# (hidden + disabled) BEFORE deltas are requested, so the
	# integrator has a node to apply deltas to.
	var deltas: Array[String] = []
	coord.chunk_deltas_requested.connect(
		func(id: String) -> void: deltas.append(id))
	var result := coord.claim_chunk("chunk_ch3")
	assert_true(bool(result["ok"]))
	assert_eq(String(result["reason"]), "cache_hit")
	assert_eq(String(result["activation"]), "deltas_not_applied")
	assert_eq(deltas, ["chunk_ch3"] as Array[String])
	var second := root.get_node_or_null("chunk_ch3") as Node3D
	assert_not_null(second,
		"cache hit re-instantiated the chunk under chunk_root")
	if second == null:
		_free_rig(rig)
		return
	assert_false(second.visible, "fresh instance hidden until deltas")
	assert_eq(second.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_eq(coord.chunks.state_of("chunk_ch3"),
		ChunkStreaming.LOADED)
	# Deltas land on the re-created instance; re-claim shows it.
	assert_true(coord.chunks.mark_deltas_applied("chunk_ch3"))
	var again := coord.claim_chunk("chunk_ch3")
	assert_eq(String(again["activation"]), "requested")
	assert_eq(coord.chunks.state_of("chunk_ch3"),
		ChunkStreaming.ACTIVE)
	assert_true(root.get_node_or_null("chunk_ch3") == second,
		"activation shows the re-instantiated node, not a new one")
	assert_true(second.visible)
	assert_eq(second.process_mode, Node.PROCESS_MODE_INHERIT)
	_free_rig(rig)


func test_tick_cache_hit_reinstantiates_hidden_instance() -> void:
	var rig := _auto_coord()
	var coord: StreamingCoordinator = rig["coord"]
	var root: Node3D = rig["root"]
	# Cycle3: chunk_briarford scene was deleted in the Cainos
	# pivot, so the tick leg registers its own auto chunk on an
	# existing scene (same bounds/focus contract as Briarford).
	assert_true(bool(coord.chunks.register({
			"id": "chunk_tick_fixture",
			"scene_path": "res://scenes/greybox_ch3.tscn",
			"bounds": Rect2(-32, -28, 72, 56)})["ok"]))
	await _claim_until_instance(coord, root, "chunk_tick_fixture")
	assert_true(coord.chunks.mark_deltas_applied("chunk_tick_fixture"))
	assert_true(bool(coord.activate_chunk("chunk_tick_fixture")["ok"]))
	_unload_to_cache(coord, "chunk_tick_fixture")
	assert_null(root.get_node_or_null("chunk_tick_fixture"))
	# Walk back into range: update() cache-hits straight to
	# LOADED (no load plan entry); the tick must still
	# re-instantiate, hidden, and prompt for deltas.
	var deltas: Array[String] = []
	coord.chunk_deltas_requested.connect(
		func(id: String) -> void: deltas.append(id))
	coord.set_focus_3d(Vector3(0, 0, 0))
	var plan := coord.tick_chunks()
	assert_false("chunk_tick_fixture" in plan["load"],
		"cache hit queues no threaded load")
	assert_eq(coord.chunks.state_of("chunk_tick_fixture"),
		ChunkStreaming.LOADED)
	var node := root.get_node_or_null("chunk_tick_fixture") as Node3D
	assert_not_null(node,
		"tick cache hit re-instantiated the chunk")
	if node == null:
		_free_rig(rig)
		return
	assert_false(node.visible)
	assert_eq(node.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_eq(deltas, ["chunk_tick_fixture"] as Array[String])
	assert_true(coord.chunks.mark_deltas_applied("chunk_tick_fixture"))
	coord.tick_chunks()
	assert_eq(coord.chunks.state_of("chunk_tick_fixture"),
		ChunkStreaming.ACTIVE)
	assert_true(node.visible)
	assert_eq(node.process_mode, Node.PROCESS_MODE_INHERIT)
	_free_rig(rig)


func test_dropped_to_cache_claim_reinstantiates() -> void:
	var rig := _auto_coord()
	var coord: StreamingCoordinator = rig["coord"]
	var root: Node3D = rig["root"]
	assert_true(bool(coord.claim_chunk("chunk_ch3")["ok"]))
	# Focus left mid-flight: completion drops into cache and must
	# not instantiate (20 §10.3). White-box poke, as claim_chunk
	# itself reads chunks._chunks.
	coord.unpin_chunk("chunk_ch3")
	coord.chunks._chunks["chunk_ch3"]["dropped"] = true
	var tree := Engine.get_main_loop() as SceneTree
	for i in 240:
		coord.poll_threaded()
		if coord.chunks.state_of("chunk_ch3") == ChunkStreaming.CACHED:
			break
		await tree.process_frame
	assert_eq(coord.chunks.state_of("chunk_ch3"),
		ChunkStreaming.CACHED)
	assert_null(root.get_node_or_null("chunk_ch3"),
		"dropped load never instantiated")
	var result := coord.claim_chunk("chunk_ch3")
	assert_eq(String(result["reason"]), "cache_hit")
	var node := root.get_node_or_null("chunk_ch3") as Node3D
	assert_not_null(node,
		"claim after dropped-to-cache re-instantiated")
	if node == null:
		_free_rig(rig)
		return
	assert_false(node.visible)
	assert_eq(node.process_mode, Node.PROCESS_MODE_DISABLED)
	_free_rig(rig)


func test_claim_already_loaded_missing_instance_reinstantiates() -> void:
	# Core driven by hand (integrator/test pattern): LOADED with
	# no instance ever created. Auto claim must create it before
	# prompting for deltas, not activate nothing later.
	var rig := _auto_coord()
	var coord: StreamingCoordinator = rig["coord"]
	var root: Node3D = rig["root"]
	coord.chunks.request_load("chunk_ch2_route")
	coord.chunks.begin_load("chunk_ch2_route")
	coord.chunks.complete_load("chunk_ch2_route")
	assert_null(root.get_node_or_null("chunk_ch2_route"))
	var result := coord.claim_chunk("chunk_ch2_route")
	assert_eq(String(result["reason"]), "already_loaded")
	assert_eq(String(result["activation"]), "deltas_not_applied")
	var node := root.get_node_or_null("chunk_ch2_route") as Node3D
	assert_not_null(node, "already_loaded claim created the instance")
	if node == null:
		_free_rig(rig)
		return
	assert_false(node.visible)
	assert_eq(node.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_true(coord.chunks.mark_deltas_applied("chunk_ch2_route"))
	coord.claim_chunk("chunk_ch2_route")
	assert_eq(coord.chunks.state_of("chunk_ch2_route"),
		ChunkStreaming.ACTIVE)
	assert_true(node.visible)
	_free_rig(rig)


func test_auto_cache_hit_without_chunk_root_fails_not_softlocks() -> void:
	var coord := StreamingCoordinator.new()
	coord.auto_threaded_loads = true # chunk_root stays null
	coord.chunks.request_load("chunk_ch3")
	coord.chunks.begin_load("chunk_ch3")
	coord.chunks.complete_load("chunk_ch3")
	coord.chunks.begin_unload("chunk_ch3")
	coord.chunks.complete_unload("chunk_ch3")
	assert_eq(coord.chunks.state_of("chunk_ch3"),
		ChunkStreaming.CACHED)
	var failed: Array[String] = []
	coord.chunk_load_failed.connect(
		func(id: String, _reason: String) -> void: failed.append(id))
	var result := coord.claim_chunk("chunk_ch3")
	assert_false(bool(result["ok"]),
		"nowhere to instantiate is a failed claim, not LOADED")
	assert_eq(String(result["reason"]), "no_chunk_root")
	assert_eq(failed, ["chunk_ch3"] as Array[String])
	assert_true(coord.chunks.state_of("chunk_ch3")
			!= ChunkStreaming.LOADED,
		"no soft-lock on already_loaded with no instance")
	assert_false(coord.chunks.is_pinned("chunk_ch3"),
		"failed claim rolls back its pin")
	coord.free()


func test_nonauto_cache_hit_does_not_instantiate() -> void:
	# Integrator-owned mode: coordinator emits signals only and
	# must not create instances even if a root is assigned.
	var rig := _auto_coord()
	var coord: StreamingCoordinator = rig["coord"]
	var root: Node3D = rig["root"]
	coord.auto_threaded_loads = false
	coord.chunks.request_load("chunk_ch2_route")
	coord.chunks.begin_load("chunk_ch2_route")
	coord.chunks.complete_load("chunk_ch2_route")
	coord.chunks.begin_unload("chunk_ch2_route")
	coord.chunks.complete_unload("chunk_ch2_route")
	var result := coord.claim_chunk("chunk_ch2_route")
	assert_eq(String(result["reason"]), "cache_hit")
	assert_eq(String(result["activation"]), "deltas_not_applied")
	assert_null(root.get_node_or_null("chunk_ch2_route"),
		"non-auto mode leaves instantiation to the integrator")
	_free_rig(rig)
