extends AutoworkTest
## Studio cycle2 systems/save/streaming QC-B majors:
## claim_chunk already_active activation, failed-claim pin
## refcount (pre-existing pin survives), director prune redraw,
## manager/director revive cap recheck, sanctuary_pos fallback
## update, consumable flask model (D1 decided 2026-12-28; deep
## coverage in test_d1_flask_cycle9),
## S2/S3 milestone save fields.


class Dummy:
	extends Node2D
	var hp := 100.0


func _drive_to_failed(coord: StreamingCoordinator, id: String) -> void:
	assert_true(bool(coord.chunks.request_load(id)["ok"]))
	assert_true(bool(coord.chunks.begin_load(id)["ok"]))
	assert_true(bool(coord.chunks.fail_load(id)["ok"]))


func test_claim_already_active_emits_activation() -> void:
	var coord := StreamingCoordinator.new()
	var id := "chunk_ch3"
	coord.chunks.request_load(id)
	coord.chunks.begin_load(id)
	coord.chunks.complete_load(id)
	assert_true(coord.chunks.mark_deltas_applied(id))
	assert_true(bool(coord.chunks.activate(id)["ok"]))
	assert_eq(coord.chunks.state_of(id), ChunkStreaming.ACTIVE)
	var activated: Array[String] = []
	coord.chunk_activate_requested.connect(
		func(chunk_id: String) -> void: activated.append(chunk_id))
	var result := coord.claim_chunk(id)
	assert_true(bool(result["ok"]))
	assert_eq(String(result["reason"]), "already_active")
	assert_eq(activated, [id] as Array[String],
		"fast travel to an ACTIVE chunk must request activation, "
		+ "not wait forever for a load that will never fire")
	assert_true(coord.chunks.is_pinned(id))
	coord.free()


func test_failed_claim_preserves_preexisting_pin() -> void:
	var coord := StreamingCoordinator.new()
	var id := "chunk_ch3"
	# Interior parent already holds the fast_travel pin.
	assert_true(coord.chunks.pin(id, "fast_travel"))
	_drive_to_failed(coord, id)
	var result := coord.claim_chunk(id) # same reason, cooldown
	assert_false(bool(result["ok"]))
	assert_eq(String(result["reason"]), "failure_cooldown")
	assert_true(coord.chunks.is_pinned(id),
		"failed claim must not steal a pre-existing pin (pins are "
		+ "a reason set, not a refcount)")
	# A failed claim under a NEW reason rolls back only its own.
	var other := coord.claim_chunk(id, "door_approach")
	assert_false(bool(other["ok"]))
	assert_true(coord.chunks.is_pinned(id),
		"original pin survives another reason's failed claim")
	assert_true(coord.unpin_chunk(id, "fast_travel"))
	assert_false(coord.chunks.is_pinned(id),
		"door_approach pin was rolled back, nothing leaks")
	coord.free()


func test_director_prune_of_dead_owner() -> void:
	# queue_redraw() itself is not observable headless (no signal);
	# this pins the prune behaviour the redraw hangs off: killing
	# the sole owner and querying must drop the record at once so
	# _process stops and the redraw clears the painted shape.
	var director := TelegraphDirector.new()
	add_child(director)
	var owner := Dummy.new()
	add_child(owner)
	var polygon := TelegraphDirector.circle_polygon(Vector2.ZERO, 50.0)
	assert_false(director.start_telegraph(owner, polygon, 0.65).is_empty())
	assert_eq(director.active_telegraph_count(), 1)
	owner.hp = 0.0
	assert_eq(director.active_telegraph_count(), 0,
		"dead owner's telegraph pruned on query, token freed")
	assert_eq(director.tokens_used(), 0)
	# tick() path: dead owner pruned, nothing resolves into damage.
	owner.hp = 100.0
	assert_false(director.start_telegraph(owner, polygon, 0.65).is_empty())
	owner.hp = 0.0
	assert_true(director.tick(10.0).is_empty(),
		"dead owner's shape never resolves")
	assert_eq(director.active_telegraph_count(), 0)
	director.free()
	owner.free()


func test_manager_revive_cap_recheck() -> void:
	var manager := TelegraphManager.new()
	add_child(manager)
	var enemies: Array[Dummy] = []
	for i in 6:
		var e := Dummy.new()
		enemies.append(e)
		assert_true(manager.register_enemy(e))
	assert_eq(manager.live_enemy_count(), 6)
	# One dies: slot frees, a replacement registers.
	enemies[0].hp = 0.0
	assert_eq(manager.live_enemy_count(), 5)
	var replacement := Dummy.new()
	assert_true(manager.register_enemy(replacement))
	assert_eq(manager.live_enemy_count(), 6)
	# The dead one revives while still in the registry: cap
	# recheck must evict the revived enemy, never reach 7 live.
	enemies[0].hp = 100.0
	assert_false(manager.register_enemy(enemies[0]),
		"revived enemy loses registration when cap is full")
	assert_eq(manager.live_enemy_count(), 6)
	assert_true(manager.register_enemy(replacement),
		"incumbents keep their slots")
	assert_true(manager.register_enemy(enemies[1]))
	# Once a slot truly frees, the revived enemy may register.
	enemies[1].hp = 0.0
	assert_true(manager.register_enemy(enemies[0]))
	assert_eq(manager.live_enemy_count(), 6)
	manager.free()
	for e: Dummy in enemies:
		e.free()
	replacement.free()


func test_director_revive_cap_recheck() -> void:
	var director := TelegraphDirector.new()
	var enemies: Array[Dummy] = []
	for i in 6:
		var e := Dummy.new()
		enemies.append(e)
		assert_true(director.register_enemy(e))
	enemies[0].hp = 0.0
	var replacement := Dummy.new()
	assert_true(director.register_enemy(replacement))
	enemies[0].hp = 100.0 # revive into a full cap
	assert_false(director.register_enemy(enemies[0]))
	assert_eq(director.live_enemy_count(), 6)
	# And it cannot bypass via telegraph auto-register either.
	var polygon := TelegraphDirector.circle_polygon(Vector2.ZERO, 50.0)
	assert_true(director.start_telegraph(enemies[0], polygon, 0.65).is_empty(),
		"revived 7th enemy cannot telegraph past the cap")
	director.free()
	for e: Dummy in enemies:
		e.free()
	replacement.free()


func test_sanctuary_pos_fallback_clears_stale_pos() -> void:
	var state := SaveGame.default_state()
	state["sanctuary_id"] = "sanctuary_banner_road"
	state["sanctuary_pos"] = [111.0, 222.0] # old anchor's coords
	state["discovered_sanctuaries"] = ["sanctuary_banner_road"]
	var r := SaveGame.respawn_at_sanctuary(state, "fall",
		["western_shrine", "briarford"])
	assert_true(bool(r["sanctuary_fallback"]))
	assert_eq(String(r["sanctuary_id"]), "western_shrine")
	assert_eq(r["sanctuary_pos"], [],
		"fallback must not return the old anchor's position")
	assert_eq(state["sanctuary_pos"], [],
		"state pos cleared, not paired with the fallback id")
	# Cleared pos persists through validate (no default revival).
	var checked := SaveGame.validate(state)
	assert_eq(checked["state"]["sanctuary_pos"], [])
	# Known anchor: pos preserved verbatim.
	var known := SaveGame.default_state()
	known["sanctuary_id"] = "briarford"
	known["sanctuary_pos"] = [10.0, 20.0]
	var r2 := SaveGame.respawn_at_sanctuary(known, "fall",
		["western_shrine", "briarford"])
	assert_false(bool(r2["sanctuary_fallback"]))
	assert_eq(r2["sanctuary_pos"], [10.0, 20.0])
	# Live API: same-id rest keeps pos, re-anchor clears it.
	var save := SaveGame.new()
	save.set_respawn_sanctuary("briarford", Vector2(10.0, 20.0))
	save.set_respawn_sanctuary("briarford")
	assert_eq(save.state["sanctuary_pos"], [10.0, 20.0])
	save.set_respawn_sanctuary("western_shrine")
	assert_eq(save.state["sanctuary_pos"], [],
		"re-anchor without pos clears the old anchor's coords")
	save.free()


func test_skill_milestone_save_fields() -> void:
	# Default + legacy (key absent): all locked, nothing invented.
	var fresh := SaveGame.default_state()
	assert_eq(fresh["skill_milestones"],
		{"dual_blades": 0, "sword": 0, "scythe": 0})
	var legacy := SaveGame.validate({"schema_version": 1})
	assert_eq(legacy["state"]["skill_milestones"],
		{"dual_blades": 0, "sword": 0, "scythe": 0})
	# Valid tiers round-trip; out-of-range clamps.
	var ok := SaveGame.validate({"schema_version": 1,
		"skill_milestones": {"dual_blades": 1, "sword": 2,
			"scythe": 99}})
	assert_eq(ok["state"]["skill_milestones"],
		{"dual_blades": 1, "sword": 2, "scythe": 2})
	assert_true(SaveGame.has_skill_milestone(
		ok["state"], "dual_blades", 1), "S2 recorded")
	assert_false(SaveGame.has_skill_milestone(
		ok["state"], "dual_blades", 2), "S3 not yet")
	assert_true(SaveGame.has_skill_milestone(ok["state"], "sword", 2))
	assert_false(SaveGame.has_skill_milestone(
		ok["state"], "sword", 0), "S1 is never a milestone")
	# Corrupt tiers lock instead of truncating into an unlock;
	# unknown forms dropped.
	var dirty := SaveGame.validate({"schema_version": 1,
		"skill_milestones": {"dual_blades": 1.5, "sword": "2",
			"scythe": true, "laser": 2}})
	assert_eq(dirty["state"]["skill_milestones"],
		{"dual_blades": 0, "sword": 0, "scythe": 0})
	assert_false((dirty["state"]["skill_milestones"] as Dictionary)
		.has("laser"))
	var not_dict := SaveGame.validate({"schema_version": 1,
		"skill_milestones": [2, 2, 2]})
	assert_eq(not_dict["state"]["skill_milestones"],
		{"dual_blades": 0, "sword": 0, "scythe": 0})
	# Instance API: one-way recording, once-only true.
	var save := SaveGame.new()
	assert_true(save.record_skill_milestone("sword", 1))
	assert_false(save.record_skill_milestone("sword", 1),
		"re-recording same tier is not a new unlock")
	assert_true(save.record_skill_milestone("sword", 2))
	assert_false(save.record_skill_milestone("sword", 1),
		"milestones never re-lock")
	assert_eq(save.get_skill_milestone("sword"), 2)
	assert_false(save.record_skill_milestone("laser", 2))
	assert_eq(save.get_skill_milestone("laser"), 0)
	save.free()


func test_consumable_flask_production_model() -> void:
	# D1 decided 2026-12-28: capped refillable flask is production;
	# the behind-flag prep and losing potion model are deleted.
	assert_eq(SysBalance.CONSUMABLE_MODEL, "charges")
	assert_true(SysBalance.validate_all().is_empty())
	var inv := SysInventory.new()
	assert_eq(inv.add("field_poultice", 2), 0,
			"deleted potion item cannot enter inventory")
	var rec := SysRecovery.new()
	assert_eq(rec.flask_charges(), SysBalance.CONSUMABLE_CHARGES_MAX,
			"fresh flask starts full")
	# Refused drink (committed telegraph) never spends a charge.
	var r := rec.use_flask(50.0, 100.0,
			{"telegraph_committed": true})
	assert_false(bool(r["ok"]))
	assert_eq(rec.flask_charges(), SysBalance.CONSUMABLE_CHARGES_MAX)
	# Drink spends exactly one charge at start, heals over time.
	r = rec.use_flask(50.0, 100.0)
	assert_true(bool(r["ok"]))
	assert_eq(rec.flask_charges(),
			SysBalance.CONSUMABLE_CHARGES_MAX - 1)
	var tick := rec.tick_flask(SysBalance.FLASK_HEAL_SECONDS,
			50.0, 100.0)
	assert_almost_eq(float(tick["new_hp"]), 90.0, 0.001,
			"one charge heals 40% of max HP")
	# Empty flask refuses; sanctuary rest refills to cap.
	rec.field_charges = 0
	r = rec.use_flask(50.0, 100.0)
	assert_false(bool(r["ok"]))
	assert_eq(String(r["reason"]), "no_charges")
	var rest := rec.heal("sanctuary_rest", 50.0, 100.0,
			{"at_sanctuary": true})
	assert_true(bool(rest["ok"]))
	assert_eq(rec.flask_charges(), SysBalance.CONSUMABLE_CHARGES_MAX)
