extends AutoworkTest
## Regression 2026-12-29: chunk activation delta guard (20 §10.4)
## was bypassable three ways — ChunkStreaming.update() proposed
## activation for LOADED/cache-hit chunks with deltas pending,
## StreamingCoordinator.tick_chunks()/claim_chunk() showed/enabled
## the instance in auto mode without chunks.activate(), and
## mark_deltas_applied() accepted pre-marks that carried over a
## cache hit. Headless logic only; device NOT RUN.

const SCENE := "res://scenes/greybox_ch3.tscn"
const FOCUS := Vector3(32, 0, 32) # inside bounds below


func _chunks() -> ChunkStreaming:
	var chunks := ChunkStreaming.new()
	chunks.register({"id": "a", "scene_path": SCENE,
		"bounds": Rect2(0, 0, 64, 64)})
	return chunks


func _drive_loaded(chunks: ChunkStreaming, id: String) -> void:
	chunks.request_load(id)
	chunks.begin_load(id)
	chunks.complete_load(id)


func _deferred_reasons(plan: Dictionary) -> Array:
	var reasons: Array = []
	for d: Dictionary in plan["deferred"]:
		reasons.append(String(d["reason"]))
	return reasons


func test_update_never_proposes_activation_before_deltas() -> void:
	var chunks := _chunks()
	_drive_loaded(chunks, "a")
	assert_eq(chunks.state_of("a"), ChunkStreaming.LOADED)
	var plan := chunks.update(FOCUS)
	assert_false("a" in plan["activate"],
		"update must not propose activation with deltas pending")
	assert_true("deltas_not_applied" in _deferred_reasons(plan),
		"deferred entry prompts the integrator to apply deltas")
	assert_eq(chunks.state_of("a"), ChunkStreaming.LOADED)
	# After deltas land, the next tick proposes activation.
	assert_true(chunks.mark_deltas_applied("a"))
	plan = chunks.update(FOCUS)
	assert_true("a" in plan["activate"],
		"activation proposed once deltas are applied")


func test_update_cache_hit_defers_activation_until_deltas() -> void:
	var chunks := _chunks()
	_drive_loaded(chunks, "a")
	assert_true(chunks.mark_deltas_applied("a"))
	assert_true(bool(chunks.activate("a")["ok"]))
	chunks.begin_unload("a")
	chunks.complete_unload("a")
	assert_eq(chunks.state_of("a"), ChunkStreaming.CACHED)
	assert_false(chunks.deltas_applied("a"),
		"unload/cache clears the delta mark")
	var plan := chunks.update(FOCUS) # wanted + cache hit
	assert_eq(chunks.state_of("a"), ChunkStreaming.LOADED)
	assert_false("a" in plan["activate"],
		"cache hit must not activate the fresh instance same tick")
	assert_true("deltas_not_applied" in _deferred_reasons(plan))
	assert_eq(String(chunks.activate("a")["reason"]),
		"deltas_not_applied")


func test_premark_cannot_carry_over_load_or_cache_hit() -> void:
	var chunks := _chunks()
	assert_false(chunks.mark_deltas_applied("a"),
		"no pre-mark while UNLOADED")
	chunks.request_load("a")
	assert_false(chunks.mark_deltas_applied("a"),
		"no pre-mark while QUEUED")
	chunks.begin_load("a")
	assert_false(chunks.mark_deltas_applied("a"),
		"no pre-mark while LOADING")
	chunks.complete_load("a")
	assert_eq(String(chunks.activate("a")["reason"]),
		"deltas_not_applied")
	chunks.begin_unload("a")
	chunks.complete_unload("a")
	assert_false(chunks.mark_deltas_applied("a"),
		"no pre-mark while CACHED")
	assert_eq(String(chunks.request_load("a")["reason"]), "cache_hit")
	assert_eq(String(chunks.activate("a")["reason"]),
		"deltas_not_applied",
		"cache-hit instance still needs its own deltas")
	assert_true(chunks.mark_deltas_applied("a"))
	assert_true(bool(chunks.activate("a")["ok"]))


func _coord_with_instance(id: String) -> Dictionary:
	var coord := StreamingCoordinator.new()
	var root := Node3D.new()
	coord.chunk_root = root
	coord.auto_threaded_loads = true
	var instance := Node3D.new()
	instance.name = id
	instance.visible = false
	instance.process_mode = Node.PROCESS_MODE_DISABLED
	root.add_child(instance)
	return {"coord": coord, "root": root, "instance": instance}


func test_coordinator_tick_keeps_instance_off_until_deltas() -> void:
	var rig := _coord_with_instance("chunk_briarford")
	var coord: StreamingCoordinator = rig["coord"]
	var instance: Node3D = rig["instance"]
	_drive_loaded(coord.chunks, "chunk_briarford")
	var activated: Array[String] = []
	coord.chunk_activate_requested.connect(
		func(id: String) -> void: activated.append(id))
	coord.set_focus_3d(Vector3(0, 0, 0))
	coord.tick_chunks()
	assert_eq(activated, [] as Array[String],
		"no activation request while deltas pending")
	assert_false(instance.visible, "instance stays hidden")
	assert_eq(instance.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_eq(coord.chunks.state_of("chunk_briarford"),
		ChunkStreaming.LOADED)
	# Deltas applied: next tick activates for real (state + node).
	assert_true(coord.chunks.mark_deltas_applied("chunk_briarford"))
	coord.tick_chunks()
	assert_eq(activated, ["chunk_briarford"] as Array[String])
	assert_eq(coord.chunks.state_of("chunk_briarford"),
		ChunkStreaming.ACTIVE)
	assert_true(instance.visible)
	assert_eq(instance.process_mode, Node.PROCESS_MODE_INHERIT)
	coord.free()
	(rig["root"] as Node3D).free()


func test_fast_travel_claim_keeps_instance_off_until_deltas() -> void:
	var rig := _coord_with_instance("chunk_ch2_route")
	var coord: StreamingCoordinator = rig["coord"]
	var instance: Node3D = rig["instance"]
	# Drive to CACHED so the claim is a cache hit (fresh instance).
	_drive_loaded(coord.chunks, "chunk_ch2_route")
	coord.chunks.begin_unload("chunk_ch2_route")
	coord.chunks.complete_unload("chunk_ch2_route")
	var activated: Array[String] = []
	coord.chunk_activate_requested.connect(
		func(id: String) -> void: activated.append(id))
	var deltas: Array[String] = []
	coord.chunk_deltas_requested.connect(
		func(id: String) -> void: deltas.append(id))
	var result := coord.claim_chunk("chunk_ch2_route")
	assert_true(bool(result["ok"]))
	assert_eq(String(result["reason"]), "cache_hit")
	assert_eq(String(result["activation"]), "deltas_not_applied")
	assert_eq(activated, [] as Array[String],
		"fast travel must not activate before deltas")
	assert_eq(deltas, ["chunk_ch2_route"] as Array[String])
	assert_false(instance.visible, "destination stays hidden")
	assert_eq(instance.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_eq(coord.chunks.state_of("chunk_ch2_route"),
		ChunkStreaming.LOADED)
	# Guarded helper also refuses outright while deltas pending.
	assert_false(bool(coord.activate_chunk("chunk_ch2_route")["ok"]))
	assert_false(instance.visible)
	# Deltas land; re-claim activates state + instance.
	assert_true(coord.chunks.mark_deltas_applied("chunk_ch2_route"))
	var again := coord.claim_chunk("chunk_ch2_route")
	assert_eq(String(again["activation"]), "requested")
	assert_eq(activated, ["chunk_ch2_route"] as Array[String])
	assert_eq(coord.chunks.state_of("chunk_ch2_route"),
		ChunkStreaming.ACTIVE)
	assert_true(instance.visible)
	assert_eq(instance.process_mode, Node.PROCESS_MODE_INHERIT)
	coord.free()
	(rig["root"] as Node3D).free()


func test_fast_travel_already_loaded_without_deltas_defers() -> void:
	var coord := StreamingCoordinator.new()
	_drive_loaded(coord.chunks, "chunk_ch3")
	var activated: Array[String] = []
	coord.chunk_activate_requested.connect(
		func(id: String) -> void: activated.append(id))
	var result := coord.claim_chunk("chunk_ch3")
	assert_eq(String(result["reason"]), "already_loaded")
	assert_eq(String(result["activation"]), "deltas_not_applied")
	assert_eq(activated, [] as Array[String])
	assert_eq(coord.chunks.state_of("chunk_ch3"),
		ChunkStreaming.LOADED, "claim alone never activates")
	coord.free()


## QC 2026-12-29: tick path must prompt for deltas (claim path
## already did) and force a stale visible instance off.
func test_coordinator_tick_requests_deltas_and_hides_stale() -> void:
	var rig := _coord_with_instance("chunk_briarford")
	var coord: StreamingCoordinator = rig["coord"]
	var instance: Node3D = rig["instance"]
	instance.visible = true # stale: simulating before deltas
	instance.process_mode = Node.PROCESS_MODE_INHERIT
	_drive_loaded(coord.chunks, "chunk_briarford")
	var deltas: Array[String] = []
	coord.chunk_deltas_requested.connect(
		func(id: String) -> void: deltas.append(id))
	coord.set_focus_3d(Vector3(0, 0, 0))
	coord.tick_chunks()
	assert_eq(deltas, ["chunk_briarford"] as Array[String],
		"tick deferral prompts integrator to apply deltas")
	assert_false(instance.visible, "stale instance forced hidden")
	assert_eq(instance.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_eq(coord.chunks.state_of("chunk_briarford"),
		ChunkStreaming.LOADED)
	coord.free()
	(rig["root"] as Node3D).free()


## QC 2026-12-29: no already_active exemption. White-box: ACTIVE
## with the delta mark cleared is unreachable via the public API
## (activate() guards, clears only on unload/cache), so poke the
## entry the way claim_chunk itself reads chunks._chunks.
func test_already_active_without_deltas_still_guarded() -> void:
	var rig := _coord_with_instance("chunk_briarford")
	var coord: StreamingCoordinator = rig["coord"]
	var instance: Node3D = rig["instance"]
	_drive_loaded(coord.chunks, "chunk_briarford")
	assert_true(coord.chunks.mark_deltas_applied("chunk_briarford"))
	assert_true(bool(coord.activate_chunk("chunk_briarford")["ok"]))
	assert_true(instance.visible)
	coord.chunks._chunks["chunk_briarford"]["deltas_applied"] = false
	var result := coord.claim_chunk("chunk_briarford")
	assert_eq(String(result["activation"]), "deltas_not_applied")
	assert_false(instance.visible, "claim re-hides unguarded active")
	assert_false(bool(coord.activate_chunk("chunk_briarford")["ok"]))
	assert_false(instance.visible)
	coord.free()
	(rig["root"] as Node3D).free()


## QC 2026-12-29: threaded completion landing on a pre-existing
## visible node must force it off until deltas land.
func test_threaded_complete_hides_preexisting_instance() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var coord := StreamingCoordinator.new()
	tree.root.add_child(coord)
	var root := Node3D.new()
	tree.root.add_child(root)
	coord.chunk_root = root
	coord.auto_threaded_loads = true
	var stale := Node3D.new()
	stale.name = "chunk_ch3"
	root.add_child(stale) # visible + inherit by default
	assert_true(bool(coord.claim_chunk("chunk_ch3")["ok"]))
	for i in 240:
		coord.poll_threaded()
		if coord.chunks.state_of("chunk_ch3") == ChunkStreaming.LOADED:
			break
		await tree.process_frame
	assert_eq(coord.chunks.state_of("chunk_ch3"),
		ChunkStreaming.LOADED)
	assert_false(stale.visible, "pre-existing instance forced hidden")
	assert_eq(stale.process_mode, Node.PROCESS_MODE_DISABLED)
	assert_eq(String(coord.chunks.activate("chunk_ch3")["reason"]),
		"deltas_not_applied")
	coord.free()
	root.free()
