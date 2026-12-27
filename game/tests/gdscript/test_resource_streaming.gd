extends AutoworkTest
## KI-08/Q-12 bounded streaming logic: hysteresis, caps, byte budget,
## teleport, failure cooldown, deltas. Pure logic, no art loading.

const Streamer := preload("res://tools/resource_streamer.gd")


func _core(config: Dictionary = {}) -> ResourceStreaming:
	var core := ResourceStreaming.new()
	core.configure(config)
	return core


func _fill(core: ResourceStreaming, cx: int, cy: int) -> void:
	# Drive ticks until the load ring is fully resident.
	for i in 20:
		var result := core.update(cx, cy)
		for id: String in result["load"]:
			core.mark_resident(id)
		if result["load"].is_empty() and result["deferred"].is_empty():
			break


func test_cell_math_negative_coordinates() -> void:
	assert_eq(ResourceStreaming.cell_for_position(Vector2(-1.0, 639.0), 640.0),
		Vector2i(-1, 0))
	assert_eq(ResourceStreaming.cell_for_position(Vector2(640.0, 640.0), 640.0),
		Vector2i(1, 1))
	assert_eq(ResourceStreaming.parse_cell_id("cell_-2_3"), Vector2i(-2, 3))
	assert_eq(ResourceStreaming.parse_cell_id("bogus"), null)
	assert_eq(ResourceStreaming.desired_cells(0, 0, 1).size(), 9)
	assert_eq(ResourceStreaming.desired_cells(0, 0, 1)[0], "cell_0_0")


func test_hysteresis_seam_pacing_loads_and_unloads_nothing() -> void:
	var core := _core()
	_fill(core, 0, 0)
	assert_eq(core.resident_ids().size(), 9)
	# Step one cell east: only the new eastern column loads (capped
	# per tick), nothing unloads (old column still in unload ring).
	var result := core.update(1, 0)
	assert_true((result["unload"] as Array).is_empty())
	for id: String in result["load"]:
		core.mark_resident(id)
	_fill(core, 1, 0)
	# Pace back west across the seam: everything already resident.
	result = core.update(0, 0)
	assert_true((result["load"] as Array).is_empty())
	assert_true((result["unload"] as Array).is_empty())


func test_unload_only_outside_hysteresis_ring() -> void:
	var core := _core()
	_fill(core, 0, 0)
	var result := core.update(3, 0) # western column now distance 4 > 2
	assert_true((result["unload"] as Array).has("cell_-1_0"))
	assert_false((result["unload"] as Array).has("cell_1_0"))


func test_load_caps_per_tick_and_pending() -> void:
	var core := _core({"max_loads_per_tick": 2, "max_pending": 3})
	var result := core.update(0, 0)
	assert_eq((result["load"] as Array).size(), 2)
	assert_eq((result["deferred"] as Array).size(), 7)
	assert_eq(result["load"][0], "cell_0_0") # player cell first
	result = core.update(0, 0) # pending 2, tick cap 2, pending cap 3
	assert_eq((result["load"] as Array).size(), 1)


func test_byte_budget_defers_but_player_cell_always_loads() -> void:
	var mib := 1024 * 1024
	var core := _core({"byte_budget": 5 * mib, "max_loads_per_tick": 9,
		"max_pending": 9})
	var costs := {}
	for id: String in ResourceStreaming.desired_cells(0, 0, 1):
		costs[id] = 4 * mib
	var result := core.update(0, 0, costs)
	assert_eq(result["load"], ["cell_0_0"])
	assert_eq((result["deferred"] as Array).size(), 8)
	assert_eq(result["deferred"][0]["reason"], "byte_budget")
	# Player cell alone over budget still loads, flagged.
	var tiny := _core({"byte_budget": 1})
	result = tiny.update(0, 0, {"cell_0_0": 4 * mib})
	assert_true((result["load"] as Array).has("cell_0_0"))
	assert_true(result["over_budget"])


func test_resident_cap_evicts_farthest_and_stays_stable() -> void:
	var core := _core({"max_resident": 9})
	_fill(core, 0, 0)
	_fill(core, 1, 0) # keep ring would hold 12; cap holds 9
	assert_true(core.resident_ids().size() <= 9)
	assert_true(core.is_resident("cell_1_0"))
	var result := core.update(1, 0) # no thrash on the next tick
	assert_true((result["load"] as Array).is_empty())
	assert_true((result["unload"] as Array).is_empty())


func test_teleport_unloads_far_and_cancels_pending() -> void:
	var core := _core()
	_fill(core, 0, 0)
	core.update(1, 0) # some eastern cells pending
	var result := core.update(10, 5) # fast-travel far away
	assert_eq((result["unload"] as Array).size(), 9)
	assert_false((result["cancel_pending"] as Array).is_empty())
	assert_true((result["load"] as Array).has("cell_10_5"))


func test_failure_cooldown_defers_retry() -> void:
	var core := _core({"failure_cooldown_ticks": 5,
		"max_loads_per_tick": 9, "max_pending": 9})
	var result := core.update(0, 0)
	for id: String in result["load"]:
		if id == "cell_0_0":
			core.mark_failed(id)
		else:
			core.mark_resident(id)
	result = core.update(0, 0)
	assert_true((result["load"] as Array).is_empty())
	assert_eq(result["deferred"][0]["reason"], "failure_cooldown")
	core.advance_tick(5)
	result = core.update(0, 0)
	assert_true((result["load"] as Array).has("cell_0_0"))


func test_configure_forces_hysteresis() -> void:
	var core := _core({"load_radius": 2, "unload_radius": 2})
	assert_eq(core.unload_radius, 3)


func test_deltas_survive_unload_and_roundtrip() -> void:
	var core := _core()
	assert_true(core.set_delta("shrine_west", {"cleansed": true}))
	_fill(core, 0, 0)
	core.update(10, 5)
	assert_eq(core.get_delta("shrine_west")["cleansed"], true)
	var other := _core()
	other.import_deltas(core.export_deltas())
	assert_eq(other.get_delta("shrine_west")["cleansed"], true)
	assert_false(core.set_delta("", {"x": 1}))


func test_adapter_missing_path_cooldown_not_crash() -> void:
	var streamer: RefCounted = Streamer.new()
	var result: Dictionary = streamer.update(0, 0, {}) # no paths at all
	assert_true((result["requested"] as Array).is_empty())
	assert_false((result["missing"] as Array).is_empty())
	assert_true(streamer.poll().is_empty())
	assert_eq(streamer.resident_ids().size(), 0)
	# Delta delegation still works through the adapter.
	assert_true(streamer.set_delta("a", {"n": 1}))
	assert_eq(streamer.get_delta("a")["n"], 1)


func test_configure_hard_caps_cannot_be_configured_away() -> void:
	var core := ResourceStreaming.new()
	var notes := core.configure({"load_radius": 100000,
		"unload_radius": 100000, "max_resident": 100000,
		"max_pending": 100000, "max_loads_per_tick": 100000,
		"byte_budget": 100000000000, "cell_size": 1e308,
		"failure_cooldown_ticks": 100000})
	assert_eq(core.load_radius, ResourceStreaming.MAX_LOAD_RADIUS)
	assert_eq(core.unload_radius, ResourceStreaming.MAX_UNLOAD_RADIUS)
	assert_eq(core.max_resident, ResourceStreaming.MAX_RESIDENT_CAP)
	assert_eq(core.max_pending, ResourceStreaming.MAX_PENDING_CAP)
	assert_eq(core.max_loads_per_tick,
		ResourceStreaming.MAX_LOADS_PER_TICK_CAP)
	assert_eq(core.byte_budget, ResourceStreaming.MAX_BYTE_BUDGET)
	assert_eq(core.cell_size, ResourceStreaming.MAX_CELL_SIZE)
	assert_eq(core.failure_cooldown_ticks,
		ResourceStreaming.MAX_FAILURE_COOLDOWN_TICKS)
	assert_false(notes.is_empty()) # clamps are reported, not silent
	# The desired ring stays bounded at the clamped radius.
	assert_eq(ResourceStreaming.desired_cells(0, 0, core.load_radius).size(),
		49)
	assert_eq(ResourceStreaming.desired_cells(0, 0, 100000).size(), 81)
	# Non-numeric / non-finite config is rejected, current kept.
	var before := core.load_radius
	notes = core.configure({"load_radius": "huge", "byte_budget": INF,
		"max_resident": {"x": 1}, "cell_size": NAN})
	assert_eq(core.load_radius, before)
	assert_eq(core.byte_budget, ResourceStreaming.MAX_BYTE_BUDGET)
	assert_eq(core.max_resident, ResourceStreaming.MAX_RESIDENT_CAP)
	assert_false(notes.is_empty())
	# Negative radii/caps clamp to the floor, hysteresis intact.
	var low := _core({"load_radius": -5, "unload_radius": -5,
		"max_resident": 0, "byte_budget": 0})
	assert_eq(low.load_radius, 0)
	assert_eq(low.unload_radius, 1)
	assert_eq(low.max_resident, 1)
	assert_eq(low.byte_budget, 1)
	assert_eq(ResourceStreaming.parse_cell_id("cell_99999999_0"), null)
	assert_eq(ResourceStreaming.parse_cell_id("cell_1000001_0"), null)


func test_mark_resident_and_pending_enforce_caps_directly() -> void:
	# Direct mark_resident x100 cannot exceed the resident cap.
	var core := _core({"byte_budget": ResourceStreaming.MAX_BYTE_BUDGET})
	var accepted := 0
	for i in 100:
		if core.mark_resident(ResourceStreaming.cell_id(i, 0), 1):
			accepted += 1
	assert_eq(accepted, ResourceStreaming.DEFAULT_MAX_RESIDENT)
	assert_eq(core.resident_ids().size(),
		ResourceStreaming.DEFAULT_MAX_RESIDENT)
	# Updating an already-resident cell still works at cap.
	assert_true(core.mark_resident("cell_0_0", 2))
	assert_eq(core.resident_ids().size(),
		ResourceStreaming.DEFAULT_MAX_RESIDENT)
	# Even with max_resident configured huge (clamped to 81), direct
	# marks stop at the hard cap.
	var big := _core({"max_resident": 100000,
		"byte_budget": ResourceStreaming.MAX_BYTE_BUDGET})
	for i in 200:
		big.mark_resident(ResourceStreaming.cell_id(i, 1), 1)
	assert_eq(big.resident_ids().size(),
		ResourceStreaming.MAX_RESIDENT_CAP)
	# Byte budget enforced at mark time; sole cell exempt (player
	# soft-lock guard) with cost clamped to the budget.
	var tiny := _core({"byte_budget": 100})
	assert_true(tiny.mark_resident("cell_0_0", 4000000))
	assert_eq(tiny.resident_bytes(), 100)
	assert_false(tiny.mark_resident("cell_1_0", 1))
	assert_eq(tiny.resident_ids().size(), 1)
	# Pending cap enforced for direct callers too.
	var pend := _core({"max_pending": 3})
	assert_true(pend.mark_pending("cell_0_0"))
	assert_true(pend.mark_pending("cell_1_0"))
	assert_true(pend.mark_pending("cell_2_0"))
	assert_false(pend.mark_pending("cell_3_0"))
	assert_eq(pend.pending_ids().size(), 3)
	assert_true(pend.mark_pending("cell_0_0")) # update existing
	# A refused resident mark keeps the pending mark for retry.
	var full := _core({"max_resident": 1,
		"byte_budget": ResourceStreaming.MAX_BYTE_BUDGET})
	assert_true(full.mark_resident("cell_0_0", 1))
	assert_true(full.mark_pending("cell_1_0", 1))
	assert_false(full.mark_resident("cell_1_0", 1))
	assert_true(full.pending_ids().has("cell_1_0"))
	full.release(["cell_0_0"])
	assert_true(full.mark_resident("cell_1_0", 1))
