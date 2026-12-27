extends AutoworkTest
## Cycle 8 Q3/Q5/Q9 — Sword/Scythe/ultimates real, telegraph drawn=strike,
## caps ≤3/≤6, boss 66/33, ult self-damage floor 1 HP, 12-pool countable.
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript


class Dummy:
	extends Node2D
	var hp := 1000.0
	var max_hp := 1000.0

	func take_damage(amount: float) -> bool:
		hp = maxf(0.0, hp - amount)
		return true


func _kit(form: int) -> CombatKit:
	var kit := CombatKit.new()
	kit.debug_unlock_all = true
	kit.ultimates_unlocked = true
	kit.current_form = form
	kit.facing = Vector2.RIGHT
	kit.position = Vector2.ZERO
	return kit


func _dummy_at(kit: CombatKit, pos: Vector2) -> Dummy:
	var dummy := Dummy.new()
	dummy.position = pos
	kit.register_target(dummy)
	return dummy


func _capture(kit: CombatKit) -> Array:
	var strikes: Array = []
	kit.strike_requested.connect(
		func(_s: bool, radius: float, arc: float, damage: float,
				id: StringName) -> void:
			strikes.append({"radius": radius, "arc": arc,
				"damage": damage, "id": id}))
	return strikes


func test_twelve_pool_countable_every_form_and_ult() -> void:
	assert_eq(CombatKit.SHARD_COUNT, 12)
	assert_eq(CombatKit.SHARD_SIZE_CLASSES.size(), 12)
	for state: StringName in CombatKit.ROLE_ALLOCATIONS:
		assert_eq(CombatKit.role_total(state), 12)
		assert_false("grip" in (CombatKit.ROLE_ALLOCATIONS[state] as Dictionary))
	# One allocation table: kit rows mirror the drawn ShardForms groups.
	var rest := [&"dual_rest", &"sword_rest", &"scythe_rest"]
	var ults := [&"twin_seraphim", &"cinder_sovereign", &"pale_harvest"]
	for form in 3:
		var rest_row: Dictionary = CombatKit.ROLE_ALLOCATIONS[rest[form]]
		assert_eq(rest_row.values(), ShardForms.allocation_for(form, false))
		var ult_row: Dictionary = CombatKit.ROLE_ALLOCATIONS[ults[form]]
		assert_eq(ult_row.values(), ShardForms.allocation_for(form, true))
	# Size classes agree with the single ShardForms size table.
	for id in 12:
		var expected: String = ["L", "M", "S"][ShardForms.shard_size_class(id)]
		assert_eq(CombatKit.SHARD_SIZE_CLASSES[id], expected)
	for form in 3:
		var kit := _kit(form)
		assert_eq(kit.shard_positions().size(), 12)
		kit.free()


func test_dual_dawnbrand_kept_exact() -> void:
	var kit := _kit(CombatKit.Form.DUAL)
	var strikes := _capture(kit)
	assert_true(kit.try_skill(0))
	assert_eq(strikes.size(), 2) ## Dawnbrand 2x110% AP, CD 5 s.
	assert_almost_eq(float(strikes[0]["damage"]), 22.0, 0.001)
	assert_almost_eq(kit.skill_cooldown_left(0, 0), 5.0, 0.001)
	kit.free()


func test_sword_kit_real_halo_burn_shield_burst() -> void:
	var kit := _kit(CombatKit.Form.SWORD)
	var dummy := _dummy_at(kit, Vector2(80.0, 0.0))
	var strikes := _capture(kit)
	assert_true(kit.try_skill(0)) ## Cinder Halo: shards leave into ring.
	assert_gt(kit.halo_left, 0.0)
	assert_eq(kit.shard_positions().size(), 12)
	assert_true(kit.try_skill(1)) ## Emberfall: burning line zones.
	assert_eq(kit.burn_zone_count(), 3)
	var hp_before := dummy.hp
	kit.tick(0.5)
	assert_lt(dummy.hp, hp_before) ## Burn actually damages over time.
	assert_true(kit.try_skill(2)) ## Forgeheart: 14% max-HP shield.
	assert_almost_eq(kit.shield_hp, 14.0, 0.001)
	assert_almost_eq(kit.absorb_damage(20.0), 6.0, 0.001)
	var burst := strikes.filter(
		func(s: Dictionary) -> bool: return s["id"] == &"forgeheart_burst")
	assert_eq(burst.size(), 1) ## Shield bursts on break.
	kit.free()
	dummy.free()


func test_scythe_kit_real_mark_toll_consume_orbit() -> void:
	var kit := _kit(CombatKit.Form.SCYTHE)
	var dummy := _dummy_at(kit, Vector2(120.0, 0.0))
	var strikes := _capture(kit)
	assert_true(kit.try_skill(0)) ## Umbral Lance marks per-target.
	assert_true(kit.is_marked(dummy))
	assert_true(kit.try_skill(1)) ## Toll: 180% x1.5 marked, consumes.
	var toll: Dictionary = strikes[strikes.size() - 1]
	assert_almost_eq(float(toll["damage"]), 20.0 * 1.8 * 1.5, 0.001)
	assert_false(kit.is_marked(dummy))
	assert_true(kit.try_skill(2)) ## Grave Orbit: timed hits, no basics.
	assert_false(kit.try_basic())
	var before := strikes.size()
	for i in 20:
		kit.tick(0.1)
	assert_eq(strikes.size() - before, 4) ## 4x45% over two orbits.
	kit.free()
	dummy.free()


func test_dual_s2_s3_real_dashthrough_no_iframes_pull() -> void:
	var kit := _kit(CombatKit.Form.DUAL)
	var dummy := _dummy_at(kit, Vector2(90.0, 0.0))
	var moves: Array = []
	kit.movement_requested.connect(
		func(d: Vector2, iframes: bool) -> void: moves.append([d, iframes]))
	assert_true(kit.try_skill(1)) ## Twinfall Cross 3.2u, not a dodge.
	assert_eq(moves.size(), 1)
	assert_almost_eq((moves[0][0] as Vector2).length(), 3.2 * 64.0, 0.01)
	assert_false(moves[0][1])
	assert_true(kit.try_skill(2)) ## Radiant Waltz pulls in.
	assert_lt(dummy.position.x, 90.0)
	kit.free()
	dummy.free()


func test_ultimates_real_enhancements_and_floor() -> void:
	## Self-damage floor: never below 1 HP, never lethal.
	assert_almost_eq(CombatKit.apply_ult_self_damage(5.0, 100.0), 1.0, 0.001)
	assert_almost_eq(CombatKit.apply_ult_self_damage(1.0, 100.0), 1.0, 0.001)
	assert_almost_eq(CombatKit.apply_ult_self_damage(100.0, 100.0), 92.0, 0.001)
	## Dual ult: phantom blade mirrors basic at 40% AP, form locked.
	var dual := _kit(CombatKit.Form.DUAL)
	dual.add_ult_gauge(100.0)
	assert_gt(dual.try_ultimate(100.0), 0.0)
	assert_false(dual.try_switch())
	var strikes := _capture(dual)
	dual.basic_cooldown = 0.0
	assert_true(dual.try_basic())
	assert_eq(strikes.size(), 2)
	assert_almost_eq(float(strikes[1]["damage"]), 20.0 * 0.4 * 1.35, 0.01)
	dual.free()
	## Sword ult: knockback immunity + shield +50%.
	var sword := _kit(CombatKit.Form.SWORD)
	sword.add_ult_gauge(100.0)
	sword.try_ultimate(100.0)
	assert_true(sword.knockback_immune())
	assert_true(sword.try_skill(2))
	assert_almost_eq(sword.shield_hp, 21.0, 0.001)
	sword.free()
	## Scythe ult: burst marks, Toll stops consuming, death spreads.
	var scythe := _kit(CombatKit.Form.SCYTHE)
	var a := _dummy_at(scythe, Vector2(100.0, 0.0))
	var b := _dummy_at(scythe, Vector2(140.0, 0.0))
	scythe.add_ult_gauge(100.0)
	scythe.try_ultimate(100.0)
	assert_true(scythe.is_marked(a))
	assert_true(scythe.try_skill(1))
	assert_true(scythe.is_marked(a)) ## Not consumed in Pale Harvest.
	a.hp = 0.0
	scythe.notify_target_died(a)
	assert_true(scythe.is_marked(b))
	scythe.free()
	a.free()
	b.free()


func test_telegraph_caps_drawn_equals_strike_boss_phases() -> void:
	var director := TelegraphDirector.new()
	var owners: Array[Dummy] = []
	for i in 7:
		var dummy := Dummy.new()
		dummy.position = Vector2(float(i) * 50.0, 0.0)
		owners.append(dummy)
	for i in 6:
		assert_true(director.register_enemy(owners[i]))
	assert_false(director.register_enemy(owners[6])) ## 7th refused: ≤6.
	assert_eq(director.live_enemy_count(), 6)
	var polygon := TelegraphDirector.sector_polygon(
		Vector2.ZERO, Vector2.RIGHT, 150.0, 90.0)
	for i in 3:
		assert_false(director.start_telegraph(owners[i], polygon, 0.1).is_empty())
	assert_true(director.start_telegraph(owners[3], polygon, 0.7).is_empty())
	assert_eq(director.active_telegraph_count(), 3) ## ≤3 simultaneous.
	## Windup floor 0.45 s even when 0.1 requested.
	assert_true(director.tick(0.44).is_empty())
	assert_eq(director.tick(0.02).size(), 3)
	## Drawn = strike: inside point hits, outside/behind points miss.
	assert_true(TelegraphDirector.shape_contains(polygon, Vector2(100.0, 0.0)))
	assert_false(TelegraphDirector.shape_contains(polygon, Vector2(-100.0, 0.0)))
	assert_false(TelegraphDirector.shape_contains(polygon, Vector2(200.0, 0.0)))
	## Boss phases 66/33, crossing cancels live telegraph.
	assert_eq(TelegraphDirector.phase_for(67.0, 100.0), 1)
	assert_eq(TelegraphDirector.phase_for(66.0, 100.0), 2)
	assert_eq(TelegraphDirector.phase_for(33.0, 100.0), 3)
	director.start_telegraph(owners[0], polygon, 0.7)
	assert_eq(director.update_boss_hp(owners[0], 60.0, 100.0), 2)
	assert_eq(director.active_telegraph_count(), 0)
	director.free()
	for dummy: Dummy in owners:
		dummy.free()


func test_vfx_candidate_budget_and_bursts() -> void:
	var vfx := CombatVfx.new()
	vfx._ready()
	assert_eq(CombatVfx.STATUS, "candidate")
	assert_true(vfx.total_particle_budget() <= CombatVfx.MAX_PARTICLES_TOTAL)
	vfx.burst_for_skill(&"cinder_halo", Vector2.ZERO)
	vfx.burst_for_skill(&"umbral_lance", Vector2.ZERO)
	vfx.burst_for_skill(&"pale_harvest", Vector2.ZERO)
	vfx.burst_for_skill(&"unknown_skill", Vector2.ZERO)
	vfx.free()


func test_arena_scene_integrates() -> void:
	var scene: PackedScene = load("res://scenes/combat/combat_arena.tscn")
	assert_true(scene != null)
	var arena: Node = scene.instantiate()
	# AutoworkTest is not in the tree; attach to root so _ready runs
	# (wires kit + director + vfx + 6 dummies).
	var root := (Engine.get_main_loop() as SceneTree).root
	root.add_child(arena)
	if arena.director == null:
		arena._ready() ## Autowork tree never iterates: wire explicitly.
	assert_eq(arena.dummies.size(), 6)
	assert_eq(arena.director.live_enemy_count(), 6)
	assert_eq(arena.kit.shard_positions().size(), 12)
	arena.player_hp = 3.0
	assert_true(arena.fire_ultimate())
	assert_almost_eq(arena.player_hp, 1.0, 0.001) ## Floor in-scene.
	root.remove_child(arena)
	arena.free()


func test_dawnbrand_locked_in_kit_until_unlock() -> void:
	var kit := CombatKit.new() ## No debug unlock: real progression.
	assert_false(kit.is_dawnbrand_unlocked())
	assert_false(kit.try_skill(0))
	kit.unlock_dawnbrand()
	assert_true(kit.try_skill(0))
	kit.free()

func test_cinder_halo_ring_keeps_shard_identities() -> void:
	var kit := _kit(CombatKit.Form.SWORD)
	assert_true(kit.try_skill(0)) ## Cinder Halo.
	var pos := kit.shard_positions()
	assert_eq(pos.size(), 12)
	# Ring (9 weapon shards) + back arc (3 orbit) stays countable.
	assert_gt(ShardForms.layout_min_separation(pos), 11.0)
	kit.free()

func test_kit_tick_negative_delta_and_absorb_guards() -> void:
	var kit := _kit(CombatKit.Form.SWORD)
	assert_true(kit.try_skill(0)) ## Cinder Halo.
	var halo := kit.halo_left
	kit.tick(-1.0)
	assert_almost_eq(kit.halo_left, halo, 0.001) ## No timer growth.
	assert_true(kit.try_skill(2)) ## Shield 14.
	assert_almost_eq(kit.absorb_damage(-50.0), 0.0, 0.001)
	assert_almost_eq(kit.shield_hp, 14.0, 0.001) ## Negative never heals.
	assert_almost_eq(kit.absorb_damage(0.0), 0.0, 0.001)
	assert_almost_eq(kit.shield_hp, 14.0, 0.001)
	kit.free()

func test_grave_orbit_large_tick_emits_all_four_hits() -> void:
	var kit := _kit(CombatKit.Form.SCYTHE)
	var strikes := _capture(kit)
	assert_true(kit.try_skill(2))
	kit.tick(5.0) ## One hitch spanning the whole 1.6 s orbit.
	assert_eq(strikes.size(), 4)
	kit.free()

func test_kit_reset_for_respawn_clears_kit_state() -> void:
	var kit := _kit(CombatKit.Form.SWORD)
	var dummy := _dummy_at(kit, Vector2(80.0, 0.0))
	assert_true(kit.try_skill(1)) ## Burn zones.
	assert_true(kit.try_skill(2)) ## Shield.
	var strikes := _capture(kit)
	kit.reset_for_respawn()
	assert_almost_eq(kit.shield_hp, 0.0, 0.001)
	assert_eq(kit.burn_zone_count(), 0)
	assert_eq(strikes.size(), 0) ## No shield burst on respawn reset.
	kit.free()
	dummy.free()

func test_director_boss_phase_never_regresses_or_on_death() -> void:
	var director := TelegraphDirector.new()
	var boss := Dummy.new()
	director.register_enemy(boss)
	assert_eq(director.update_boss_hp(boss, 60.0, 100.0), 2)
	assert_eq(director.update_boss_hp(boss, 100.0, 100.0), 2) ## No rewind.
	assert_eq(director.update_boss_hp(boss, 0.0, 100.0), 2) ## Death != phase.
	director.reset_boss_phase()
	assert_eq(director.boss_phase(), 1)
	# Dead enemies never register; invalid sector geometry is empty.
	boss.hp = 0.0
	var director2 := TelegraphDirector.new()
	assert_false(director2.register_enemy(boss))
	assert_true(TelegraphDirector.sector_polygon(
			Vector2.ZERO, Vector2.RIGHT, -10.0, 90.0).is_empty())
	assert_true(TelegraphDirector.sector_polygon(
			Vector2.ZERO, Vector2.RIGHT, 100.0, -90.0).is_empty())
	assert_true(TelegraphDirector.circle_polygon(Vector2.ZERO, 0.0).is_empty())
	director.free()
	director2.free()
	boss.free()

func test_director_tick_handler_cancelling_other_is_safe() -> void:
	var director := TelegraphDirector.new()
	var a := Dummy.new()
	var b := Dummy.new()
	director.register_enemy(a)
	director.register_enemy(b)
	var polygon := TelegraphDirector.circle_polygon(Vector2.ZERO, 50.0)
	director.start_telegraph(a, polygon, 0.45)
	director.start_telegraph(b, polygon, 0.45)
	# Resolving a cancels b from inside the signal: tick must not crash
	# or resolve the cancelled shape.
	director.telegraph_resolved.connect(
		func(owner: Node2D, _p: PackedVector2Array) -> void:
			if owner == a:
				director.cancel_telegraph(b))
	var resolved := director.tick(0.5)
	assert_eq(resolved.size(), 1)
	assert_eq(director.active_telegraph_count(), 0)
	director.free()
	a.free()
	b.free()

func test_kit_tick_nan_inf_does_not_poison_timers() -> void:
	var kit := _kit(CombatKit.Form.SWORD)
	var dummy := _dummy_at(kit, Vector2(80.0, 0.0))
	assert_true(kit.try_skill(0)) ## Cinder Halo timer.
	assert_true(kit.try_skill(1)) ## Emberfall burn zones.
	assert_true(kit.try_skill(2)) ## Forgeheart shield timer.
	var halo := kit.halo_left
	var shield_left := kit.shield_left
	var hp_before := dummy.hp
	kit.tick(NAN) ## NaN slips past <=: must be a no-op, not poison.
	kit.tick(INF)
	assert_almost_eq(kit.halo_left, halo, 0.001)
	assert_almost_eq(kit.shield_left, shield_left, 0.001)
	assert_eq(kit.burn_zone_count(), 3)
	assert_almost_eq(dummy.hp, hp_before, 0.001) ## No NaN burn damage.
	# Timers still advance normally afterwards (not wedged at NaN).
	kit.tick(0.1)
	assert_lt(kit.halo_left, halo)
	assert_lt(kit.shield_left, shield_left)
	kit.free()
	dummy.free()

func test_apply_ult_self_damage_nonfinite_is_safe() -> void:
	assert_almost_eq(CombatKit.apply_ult_self_damage(NAN, 100.0), 1.0, 0.001)
	assert_true(is_finite(CombatKit.apply_ult_self_damage(NAN, NAN)))
	assert_almost_eq(CombatKit.apply_ult_self_damage(50.0, NAN), 50.0, 0.001)
	assert_almost_eq(CombatKit.apply_ult_self_damage(50.0, INF), 50.0, 0.001)
	assert_almost_eq(CombatKit.apply_ult_self_damage(100.0, 100.0), 92.0, 0.001)
