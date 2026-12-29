extends AutoworkTest
## Systems/streaming lane 2026-12-28: main-parity telegraph TOKEN
## budget (major bruiser/boss = 2, others = 1, cap 3 tokens — not
## 3 shapes), <=6 live enemies, boss phases 66/33, fast-travel
## claim failure must not leak a pin, systems non-finite guards.


class Dummy:
	extends Node2D
	var hp := 100.0


func test_pool_token_budget_major_costs_two() -> void:
	var pool := TelegraphPool.new()
	var a := Node.new()
	var b := Node.new()
	var c := Node.new()
	assert_false(pool.try_acquire(null))
	assert_false(pool.try_acquire(a, 0), "zero cost is not a free telegraph")
	assert_false(pool.try_acquire(a, 4), "cost over budget never fits")
	assert_true(pool.try_acquire(a, 2)) ## major
	assert_eq(pool.tokens_used(), 2)
	assert_eq(pool.active_count(), 1)
	assert_false(pool.try_acquire(b, 2), "2+2 > 3 tokens")
	assert_true(pool.try_acquire(b, 1))
	assert_eq(pool.tokens_used(), 3)
	assert_false(pool.try_acquire(c, 1))
	# Re-acquire same holder at higher cost must re-check the budget.
	pool.release(b)
	assert_true(pool.try_acquire(b, 1))
	assert_false(pool.try_acquire(b, 2), "upgrade 1->2 would make 4")
	assert_eq(pool.tokens_used(), 3)
	pool.release(a)
	assert_true(pool.try_acquire(b, 2))
	assert_eq(pool.tokens_used(), 2)
	# Freed holder frees its tokens without an explicit release.
	b.free()
	assert_eq(pool.active_count(), 0)
	assert_eq(pool.tokens_used(), 0)
	a.free()
	c.free()


func test_manager_token_budget_shared_spawn_and_legacy() -> void:
	var manager := TelegraphManager.new()
	add_child(manager)
	var boss := Dummy.new()
	var add := Dummy.new()
	# Major spawn (2) + legacy minor token (1) = full 3-token budget:
	# a second shape must be refused even though only 2 shapes exist.
	var major := manager.spawn_circle(Vector2.ZERO, 50.0, 0.6,
			boss, 10.0, &"major", 0.0, 2)
	assert_true(major != null)
	assert_eq(major.token_cost, 2)
	assert_true(manager.try_acquire_telegraph(add, 1))
	assert_eq(manager.telegraph_tokens_used(), 3)
	assert_eq(manager.active_telegraph_count(), 2)
	assert_true(manager.spawn_circle(Vector2.ZERO, 50.0) == null)
	assert_false(manager.try_acquire_telegraph(boss, 1))
	assert_false(manager.telegraph_slot_available(1))
	# Boss phase change frees both its shape and any token it held.
	manager.release_telegraph(add)
	assert_eq(manager.on_boss_phase_changed(boss), 1)
	assert_eq(manager.telegraph_tokens_used(), 2,
			"cancelling major still occupies 2 until fade finishes")
	major.advance(1.0) ## cancel fade -> finished -> pool
	assert_eq(manager.telegraph_tokens_used(), 0)
	assert_true(manager.spawn_circle(Vector2.ZERO, 50.0, 0.6,
			null, 0.0, &"", 0.0, 2) != null)
	manager.free()
	boss.free()
	add.free()


func test_manager_enemy_cap_counts_live_only() -> void:
	var manager := TelegraphManager.new()
	var enemies: Array[Dummy] = []
	for i in 7:
		enemies.append(Dummy.new())
	for i in 6:
		assert_true(manager.register_enemy(enemies[i]))
	assert_false(manager.register_enemy(enemies[6]))
	enemies[0].hp = 0.0 ## dead: slot frees, cap is live-only
	assert_eq(manager.live_enemy_count(), 5)
	assert_true(manager.register_enemy(enemies[6]))
	assert_eq(manager.live_enemy_count(), 6)
	var dead := Dummy.new()
	dead.hp = 0.0
	assert_false(manager.register_enemy(dead), "dead never registers")
	manager.free()
	for e: Dummy in enemies:
		e.free()
	dead.free()


func test_director_token_budget_and_seventh_enemy() -> void:
	var director := TelegraphDirector.new()
	var owners: Array[Dummy] = []
	for i in 7:
		owners.append(Dummy.new())
	for i in 6:
		assert_true(director.register_enemy(owners[i]))
	var polygon := TelegraphDirector.circle_polygon(Vector2.ZERO, 50.0)
	# Unregistered 7th enemy cannot bypass the <=6 cap by telegraphing.
	assert_true(director.start_telegraph(owners[6], polygon, 0.6).is_empty())
	# Major (2) + minor (1) fills the budget; third shape refused.
	assert_false(director.start_telegraph(owners[0], polygon, 0.6, 2).is_empty())
	assert_false(director.start_telegraph(owners[1], polygon, 0.6, 1).is_empty())
	assert_eq(director.tokens_used(), 3)
	assert_true(director.start_telegraph(owners[2], polygon, 0.6, 1).is_empty())
	assert_true(director.start_telegraph(owners[2], polygon, 0.6, 0).is_empty())
	# Owner death frees the slot immediately, no tick required.
	owners[0].hp = 0.0
	assert_eq(director.active_telegraph_count(), 1)
	assert_eq(director.tokens_used(), 1)
	assert_false(director.start_telegraph(owners[2], polygon, 0.6, 2).is_empty())
	# Freed owner frees its token too (typed-lambda prune trap).
	owners[1].free()
	owners.remove_at(1)
	assert_eq(director.tokens_used(), 2)
	director.free()
	for o: Dummy in owners:
		o.free()


func test_boss_phase_thresholds_and_nonfinite() -> void:
	assert_eq(Telegraph.phase_for_hp_fraction(0.67), 1)
	assert_eq(Telegraph.phase_for_hp_fraction(0.66), 2)
	assert_eq(Telegraph.phase_for_hp_fraction(0.34), 2)
	assert_eq(Telegraph.phase_for_hp_fraction(0.33), 3)
	assert_eq(Telegraph.phase_for_hp_fraction(NAN), 1)
	assert_eq(Telegraph.phase_for_hp_fraction(INF), 1)
	assert_eq(Telegraph.phase_for_hp_fraction(-INF), 1)
	assert_eq(TelegraphDirector.phase_for(NAN, 100.0), 1)
	assert_eq(TelegraphDirector.phase_for(50.0, 0.0), 1)
	# One hit crossing both thresholds lands in phase 3, cancels once.
	var director := TelegraphDirector.new()
	var boss := Dummy.new()
	director.register_enemy(boss)
	var polygon := TelegraphDirector.circle_polygon(Vector2.ZERO, 50.0)
	director.start_telegraph(boss, polygon, 0.65, 2)
	assert_eq(director.update_boss_hp(boss, 20.0, 100.0), 3)
	assert_eq(director.active_telegraph_count(), 0)
	assert_eq(director.tokens_used(), 0)
	director.free()
	boss.free()


func test_streaming_claim_failure_does_not_leak_pin() -> void:
	var coord := StreamingCoordinator.new()
	# Drive chunk_ch3 into FAILED + cooldown, then fast-travel claim it.
	assert_true(bool(coord.chunks.request_load("chunk_ch3")["ok"]))
	assert_true(bool(coord.chunks.begin_load("chunk_ch3")["ok"]))
	assert_true(bool(coord.chunks.fail_load("chunk_ch3")["ok"]))
	var result := coord.claim_chunk("chunk_ch3")
	assert_false(bool(result["ok"]))
	assert_eq(String(result["reason"]), "failure_cooldown")
	assert_false(coord.chunks.is_pinned("chunk_ch3"),
			"failed claim must not pin the chunk forever")
	# Empty pin reason is not "unknown_id".
	var bad := coord.claim_chunk("chunk_ch3", "")
	assert_false(bool(bad["ok"]))
	assert_eq(String(bad["reason"]), "empty_reason")
	# Unknown id still reported as such, nothing pinned.
	assert_eq(String(coord.claim_chunk("nope")["reason"]), "unknown_id")
	# Non-finite focus is ignored, tick stays a no-op.
	coord.set_focus_3d(Vector3(NAN, 0.0, 0.0))
	assert_true(coord.tick_chunks().is_empty())
	coord.free()


func test_streaming_claim_cache_hit_defers_activation_until_deltas() -> void:
	var coord := StreamingCoordinator.new()
	# chunk_ch2_route: queue -> load -> complete -> unload -> cached.
	coord.chunks.request_load("chunk_ch2_route")
	coord.chunks.begin_load("chunk_ch2_route")
	coord.chunks.complete_load("chunk_ch2_route")
	coord.chunks.begin_unload("chunk_ch2_route")
	coord.chunks.complete_unload("chunk_ch2_route")
	assert_eq(coord.chunks.state_of("chunk_ch2_route"),
			ChunkStreaming.CACHED)
	var activated: Array[String] = []
	coord.chunk_activate_requested.connect(
			func(id: String) -> void: activated.append(id))
	var deltas: Array[String] = []
	coord.chunk_deltas_requested.connect(
			func(id: String) -> void: deltas.append(id))
	var result := coord.claim_chunk("chunk_ch2_route")
	assert_true(bool(result["ok"]))
	assert_eq(String(result["reason"]), "cache_hit")
	# Delta guard: fresh cache-hit instance has no deltas applied,
	# so fast travel must request deltas, not activation.
	assert_eq(String(result["activation"]), "deltas_not_applied")
	assert_eq(activated, [] as Array[String],
			"no activation before deltas on a cache hit")
	assert_eq(deltas, ["chunk_ch2_route"] as Array[String])
	assert_true(coord.chunks.is_pinned("chunk_ch2_route"))
	# Integrator applies + marks deltas, claims again: now it fires.
	assert_true(coord.chunks.mark_deltas_applied("chunk_ch2_route"))
	var again := coord.claim_chunk("chunk_ch2_route")
	assert_eq(String(again["activation"]), "requested")
	assert_eq(activated, ["chunk_ch2_route"] as Array[String],
			"activation requested once deltas are applied")
	coord.free()


func test_systems_nonfinite_and_heal_never_lowers_hp() -> void:
	var status := SysStatus.new()
	assert_false(status.apply_buildup("burn", NAN),
			"NaN buildup must not trigger")
	assert_false(status.is_active("burn"))
	assert_true(status.apply_buildup("burn", 100.0))
	status.tick(NAN)
	assert_true(status.is_active("burn"), "NaN tick must not wedge/expire")
	status.tick(-10.0)
	assert_true(status.is_active("burn"))
	status.tick(10.0)
	assert_false(status.is_active("burn"))

	var prog := SysProgression.new()
	assert_eq(prog.gain_xp(NAN), 0)
	assert_eq(prog.gain_xp(INF), 0)
	assert_eq(prog.level(), 1)
	prog.from_dict({"xp": NAN, "resonance": -5})
	assert_eq(prog.level(), 1)
	assert_eq(prog.resonance, 0)

	# Ult-debt ceiling below current HP: heal is a no-op, never damage.
	var rec := SysRecovery.new()
	rec.note_ultimate_self_damage(90.0)
	var r := rec.heal("field_consumable", 80.0, 100.0, {})
	# D1 flask heal is over time via use_flask, never instant here;
	# assert the refused result is sane and a sanctuary heal never
	# lowers HP either.
	assert_false(bool(r["ok"]))
	assert_almost_eq(float(r["new_hp"]), 80.0, 0.001)
	var r2 := rec.heal("sanctuary_rest", 80.0, 100.0,
			{"at_sanctuary": true})
	assert_true(bool(r2["ok"]))
	assert_almost_eq(float(r2["new_hp"]), 100.0, 0.001)


func test_inventory_negative_ingredients_and_cooking_guards() -> void:
	var inv := SysInventory.new()
	inv.add("barley", 2)
	assert_false(inv.has_all({"barley": -1}))
	assert_false(inv.consume_all({"barley": -1}))
	assert_eq(inv.count("barley"), 2)
	assert_false(inv.consume_all({"barley": 1, "honey": -1}))
	assert_eq(inv.count("barley"), 2, "atomic: nothing consumed")

	var cook := SysCooking.new()
	cook.active_buff = "hearty"
	cook.buff_remaining = 10.0
	cook.tick(NAN)
	assert_almost_eq(cook.buff_remaining, 10.0, 0.001)
	cook.tick(-5.0)
	assert_almost_eq(cook.buff_remaining, 10.0, 0.001)
	cook.from_dict({"active_buff": "hearty", "buff_remaining": NAN})
	assert_eq(cook.active_buff, "", "NaN duration buff must not persist")
	# Unknown rest kind must not forge a hearth meal heal.
	var rec := SysRecovery.new()
	var r := cook.rest("anywhere", 10.0, 100.0, rec, inv)
	assert_false(bool(r["ok"]))


func test_perf_budget_hidden_canvas_item_not_counted() -> void:
	var root := Node3D.new()
	var hidden := Node2D.new()
	hidden.visible = false
	root.add_child(hidden)
	var mi := MeshInstance3D.new()
	mi.mesh = BoxMesh.new()
	hidden.add_child(mi)
	var counts: Dictionary = SysPerfBudget.audit(root)["counts"]
	assert_eq(int(counts["mesh_instances"]), 0,
			"hidden Node2D subtree submits nothing")
	root.free()
