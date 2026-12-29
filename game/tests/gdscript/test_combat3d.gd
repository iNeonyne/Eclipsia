extends AutoworkTest
## Combat3D capsule-proto arena: 12-shard orbit/Dual assembly, dash
## i-frames, soft target, telegraph floor, remnant HP/hurt/death,
## 200 ms input buffer. Playbooks 07/70/77. Deterministic tick()s.

func test_input_buffer_200ms() -> void:
	var b := Combat3DInputBuffer.new()
	b.push(&"attack", 1000)
	assert_true(b.has(&"attack", 1199))
	assert_true(b.consume(&"attack", 1200)) # exactly 200 ms: valid
	assert_false(b.consume(&"attack", 1200)) # consumed once
	b.push(&"dash", 1000)
	assert_false(b.consume(&"dash", 1201)) # 201 ms: expired

func test_soft_target_priority() -> void:
	var origin := Vector3.ZERO
	var facing := Vector3(0, 0, -1)
	var cands := [
		{"id": 1, "pos": Vector3(0, 0, -2), "hp_frac": 1.0, "alive": true, "telegraphing": false},
		{"id": 2, "pos": Vector3(1.5, 0, -3), "hp_frac": 1.0, "alive": true, "telegraphing": true},
		{"id": 3, "pos": Vector3(0, 0, 2), "hp_frac": 0.1, "alive": true, "telegraphing": false},
		{"id": 4, "pos": Vector3(0, 0, -9), "hp_frac": 0.1, "alive": true, "telegraphing": true},
		{"id": 5, "pos": Vector3(0, 0, -1.5), "hp_frac": 0.1, "alive": false, "telegraphing": true},
	]
	# Telegraphing threat beats nearer; behind/out-of-range/dead excluded.
	assert_eq(Combat3DSoftTarget.pick(cands, origin, facing), 2)
	cands[1]["telegraphing"] = false
	assert_eq(Combat3DSoftTarget.pick(cands, origin, facing), 1)
	assert_eq(Combat3DSoftTarget.pick([], origin, facing), -1)

func test_shard_rig_12_orbit_to_dual() -> void:
	var rig := Combat3DShardRig.new()
	add_child(rig)
	rig.tick(0.016)
	assert_eq(rig.shard_count(), 12)
	assert_eq(rig.shard_positions().size(), 12)
	assert_eq(rig._mmi.multimesh.instance_count, 12)
	rig.set_dual()
	for i in 20:
		rig.tick(0.016)
	assert_true(rig.is_assembled())
	var pos := rig.shard_positions()
	# Two separated clusters: left x<0 (0-5), right x>0 (6-11), forward -Z.
	for i in 6:
		assert_true(pos[i].x < 0.0)
		assert_true(pos[i + 6].x > 0.0)
	assert_true(pos[5].z < pos[0].z) # blade line extends forward
	rig.set_orbit()
	for i in 20:
		rig.tick(0.016)
	assert_eq(rig.state, Combat3DShardRig.State.ORBIT)
	assert_true(rig.is_assembled())
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	rig.free()

func test_telegraph_floor_and_fire() -> void:
	var t := Combat3DTelegraphDecal.new()
	add_child(t)
	t.start(1.7, 0.1) # below floor -> clamped to 0.45
	assert_almost_eq(t.duration, 0.45, 0.001)
	assert_true(t.active)
	assert_false(t.tick(0.44))
	assert_true(t.tick(0.02)) # fires at >=0.45
	assert_false(t.active)
	t.free()

func test_remnant_hp_hurt_death_revive() -> void:
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	var deaths := [0]
	d.died.connect(func() -> void: deaths[0] += 1)
	assert_true(d.take_damage(25.0))
	assert_almost_eq(d.hp, 35.0, 0.001)
	assert_true(d.hurt_left > 0.0)
	assert_false(d.take_damage(0.0))
	assert_true(d.take_damage(999.0))
	assert_false(d.alive)
	assert_eq(deaths[0], 1)
	assert_false(d.take_damage(10.0)) # dead takes no damage
	d.revive()
	assert_true(d.alive)
	assert_almost_eq(d.hp, Combat3DRemnantDummy.MAX_HP, 0.001)
	d.free()

func test_player_dash_iframes_and_attack() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	assert_eq(arena.dummies.size(), 3)
	assert_eq(arena.player.shards.shard_count(), 12)
	# Dash grants i-frames: damage negated during, lands after expiry.
	assert_true(arena.player.try_dash(Vector3(0, 0, -1)))
	assert_true(arena.player.is_invulnerable())
	assert_false(arena.player.take_damage(20.0))
	assert_almost_eq(arena.player.hp, 100.0, 0.001)
	assert_false(arena.player.try_dash(Vector3(0, 0, -1))) # cooldown
	for i in 40:
		arena.player.tick(0.016)
	assert_false(arena.player.is_invulnerable())
	assert_true(arena.player.take_damage(20.0))
	assert_almost_eq(arena.player.hp, 80.0, 0.001)
	# Attack: soft-targets nearest dummy in facing cone, damages it,
	# shards assemble into Dual Blades.
	arena.player.iframe_left = 0.0
	arena.player.global_position = Vector3(0, 0.1, 0.5)
	arena.player.facing = Vector3(0, 0, -1)
	var hp_before: float = arena.dummies[0].hp
	assert_true(arena.player.try_attack(arena.candidates()))
	assert_true(arena.dummies[0].hp < hp_before)
	assert_eq(arena.player.shards.state, Combat3DShardRig.State.DUAL)
	assert_false(arena.player.try_attack(arena.candidates())) # cooldown
	arena.free()

func test_arena_telegraph_strike_and_dodge() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	# Stand next to dummy 0; its telegraph marks player position.
	# Isolate dummy 0: the others would add telegraphs while this
	# test ticks out dummy 0's recovery below.
	arena.player.global_position = Vector3(0, 0.1, -0.5)
	arena._cooldowns[1] = 999.0
	arena._cooldowns[2] = 999.0
	arena._cooldowns[0] = 0.0
	arena.tick(0.016)
	assert_eq(arena.active_telegraphs(), 1)
	assert_true(arena.dummies[0].telegraphing)
	# Dash i-frames through the strike: no damage.
	arena.player.try_dash(Vector3(1, 0, 0))
	arena.player.iframe_left = 5.0 # hold through telegraph for the test
	for i in 50:
		arena.tick(0.016)
	assert_almost_eq(arena.player.hp, 100.0, 0.001)
	assert_eq(arena.active_telegraphs(), 0)
	# Recovery is the punish window (Playbook 17: Recovery timer ->
	# Chase, cooldown starts after Recovery): even with the arena
	# cooldown zeroed, dummy 0 must not re-windup until it ends.
	arena._cooldowns[0] = 0.0
	arena.tick(0.016)
	assert_eq(arena.active_telegraphs(), 0)
	assert_false(arena.dummies[0].can_windup())
	# Tick out the 0.8 s recovery (cooldown held so the re-windup
	# timing below stays this test's, not the tick-out's).
	arena._cooldowns[0] = 999.0
	for i in 60:
		arena.tick(0.016)
	assert_true(arena.dummies[0].can_windup())
	# Without i-frames, standing in the circle hurts.
	arena.player.iframe_left = 0.0
	arena.player.dash_cooldown_left = 0.0
	arena.player.dash_left = 0.0
	arena._cooldowns[0] = 0.0
	arena.tick(0.016)
	assert_eq(arena.active_telegraphs(), 1)
	for i in 50:
		arena.tick(0.016)
	assert_true(arena.player.hp < 100.0)
	arena.free()

func test_arena_scene_loads() -> void:
	var scene: PackedScene = load("res://scenes/combat3d_arena.tscn")
	assert_true(scene != null)
	var inst: Node = scene.instantiate()
	add_child(inst)
	assert_true(inst is Combat3DArena)
	(inst as Combat3DArena).build() # _ready may not fire off-tree in Autowork
	assert_eq((inst as Combat3DArena).dummies.size(), 3)
	inst.free()

func _arena_with_player_at(pos: Vector3) -> Combat3DArena:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	arena.player.global_position = pos
	arena.player.facing = Vector3(0, 0, -1)
	return arena

func test_form_kit_structure() -> void:
	for form in 3:
		assert_eq(Combat3DFormKit.allocation_sum(form), 12)
		assert_true(float(Combat3DFormKit.basic(form)["damage"]) > 0.0)
		for slot in 3:
			var s := Combat3DFormKit.skill(form, slot)
			assert_false(s.is_empty())
			assert_true(float(s["cooldown"]) > 0.0)
	assert_true(Combat3DFormKit.skill(0, 3).is_empty())
	# Every archetype telegraph respects the 0.45 s floor.
	for arch in Combat3DRemnantDummy.ARCHETYPES:
		var d := Combat3DRemnantDummy.new()
		add_child(d)
		d.configure(arch)
		assert_true(float(d.attack_params()["telegraph"]) >= 0.45)
		d.free()

func test_shard_sword_scythe_allocations() -> void:
	var rig := Combat3DShardRig.new()
	add_child(rig)
	rig.set_sword()
	for i in 20:
		rig.tick(0.016)
	var pos := rig.shard_positions()
	assert_eq(pos.size(), 12)
	for i in 10: # blade line: one x, extending forward
		assert_almost_eq(pos[i].x, 0.35, 0.001)
	assert_true(pos[9].z < pos[0].z - 1.5)
	assert_true(pos[10].x < 0.0 and pos[11].x < 0.0) # counterweight
	rig.set_scythe()
	for i in 20:
		rig.tick(0.016)
	pos = rig.shard_positions()
	var min_x := INF
	var max_x := -INF
	for i in 9:
		min_x = minf(min_x, pos[i].x)
		max_x = maxf(max_x, pos[i].x)
	assert_true(max_x - min_x > 2.0) # wide crescent
	assert_true(absf(pos[4].x) < 0.1) # crescent apex centred, empty middle
	rig.set_enhanced(true)
	rig.tick(0.016)
	assert_true(rig.shard_positions()[0].x < min_x) # ult spread wider
	rig.free()

func test_forms_attack_and_switch() -> void:
	var arena := _arena_with_player_at(Vector3(0, 0.1, 0.5))
	var p := arena.player
	assert_true(p.set_form(Combat3DFormKit.Form.SWORD))
	assert_eq(p.shards.state, Combat3DShardRig.State.SWORD)
	var hp0: float = arena.dummies[0].hp
	assert_true(p.try_attack(arena.candidates()))
	assert_almost_eq(hp0 - arena.dummies[0].hp, 18.0, 0.01) # sword basic
	p.attack_cooldown_left = 0.0
	assert_true(p.cycle_form())
	assert_eq(p.form, Combat3DFormKit.Form.SCYTHE)
	# Scythe arc hits both dummies placed in front.
	arena.dummies[1].global_position = Vector3(-1.5, 0, -1.5)
	arena.dummies[2].global_position = Vector3(1.5, 0, -1.5)
	var hp1: float = arena.dummies[1].hp
	var hp2: float = arena.dummies[2].hp
	assert_true(p.try_attack(arena.candidates()))
	assert_true(arena.dummies[1].hp < hp1 and arena.dummies[2].hp < hp2)
	assert_false(p.set_form(7))
	arena.free()

func test_skills_per_form() -> void:
	var arena := _arena_with_player_at(Vector3(0, 0.1, 0.5))
	var p := arena.player
	# Dual S1 gap-close from 3 m: moves in, damages.
	p.global_position = Vector3(0, 0.1, 0.5)
	var hp0: float = arena.dummies[0].hp
	assert_eq(p.try_skill(0, arena.candidates()), 1)
	assert_true(arena.dummies[0].hp < hp0)
	assert_true(p.global_position.z < 0.0)
	assert_eq(p.try_skill(0, arena.candidates()), -1) # cooldown refusal
	# Dual S3 counter negates next hit.
	assert_eq(p.try_skill(2, arena.candidates()), 0)
	p.iframe_left = 0.0 # isolate counter from gap-close i-frames
	assert_false(p.take_damage(30.0))
	assert_almost_eq(p.hp, 100.0, 0.001)
	# Sword S1 lane hits dummy straight ahead; S2 breaks poise hard.
	p.set_form(Combat3DFormKit.Form.SWORD)
	p.global_position = Vector3(0, 0.1, 1.5)
	p.facing = Vector3(0, 0, -1)
	hp0 = arena.dummies[0].hp
	assert_true(p.try_skill(0, arena.candidates()) >= 1)
	assert_true(arena.dummies[0].hp < hp0)
	arena.dummies[0].revive()
	p.global_position = Vector3(0, 0.1, -0.5)
	assert_eq(p.try_skill(1, arena.candidates()), 1)
	assert_eq(arena.dummies[0].state,
			Combat3DRemnantDummy.State.STAGGERED) # 60 poise > 40 pool
	# Scythe S2 pull drags a far dummy in; S3 ring burns.
	p.set_form(Combat3DFormKit.Form.SCYTHE)
	arena.dummies[1].global_position = Vector3(0, 0, -5.0)
	p.global_position = Vector3(0, 0.1, 0.0)
	p.facing = Vector3(0, 0, -1)
	assert_true(p.try_skill(1, arena.candidates()) >= 1)
	assert_true(arena.dummies[1].global_position.z > -2.0)
	assert_true(p.try_skill(2, arena.candidates()) >= 1)
	assert_true(arena.dummies[1].status.is_active(
			Combat3DStatus.Kind.BURN))
	arena.free()

func test_ultimate_self_damage_floor() -> void:
	var arena := _arena_with_player_at(Vector3(0, 0.1, 3.5))
	var p := arena.player
	p.hp = 10.0
	p.iframe_left = 5.0 # cost bypasses i-frames
	assert_true(p.try_ultimate())
	assert_almost_eq(p.hp, 1.0, 0.001) # paid 9 of 15, floor 1 HP
	assert_true(p.ult_active())
	assert_true(p.ult_damage_mult > 1.0 and p.ult_damage_mult < 1.5)
	assert_true(p.shards.enhanced)
	assert_false(p.try_ultimate()) # already active / cooldown
	for i in 600:
		p.tick(0.016)
	assert_false(p.ult_active())
	assert_false(p.shards.enhanced)
	p.ult_cooldown_left = 0.0
	assert_false(p.try_ultimate()) # at 1 HP: nothing to pay
	p.hp = 100.0
	assert_true(p.try_ultimate())
	assert_almost_eq(p.hp, 85.0, 0.001) # full 15% cost
	assert_almost_eq(p.ult_damage_mult, 1.5, 0.001)
	arena.free()

func test_status_buildup_trigger_decay() -> void:
	var s := Combat3DStatus.new()
	assert_false(s.apply(Combat3DStatus.Kind.BURN, 60.0))
	assert_almost_eq(s.buildup_frac(Combat3DStatus.Kind.BURN), 0.6, 0.001)
	for i in 300: # 4.8 s quiet: decay drains buildup
		s.tick(0.016)
	assert_true(s.buildup_frac(Combat3DStatus.Kind.BURN) < 0.6)
	assert_true(s.apply(Combat3DStatus.Kind.BURN, 100.0))
	assert_true(s.is_active(Combat3DStatus.Kind.BURN))
	var dot := 0.0
	for i in 60:
		dot += s.tick(0.016)
	assert_true(dot > 4.0) # ~6 dps for ~1 s
	assert_false(s.apply(Combat3DStatus.Kind.EXPOSED, 50.0))
	assert_true(s.apply(Combat3DStatus.Kind.EXPOSED, 50.0))
	assert_almost_eq(s.damage_taken_mult(), 1.25, 0.001)
	assert_true(s.shown_icons().size() <= Combat3DStatus.MAX_ICONS)
	assert_eq(s.shown_icons()[0], Combat3DStatus.Kind.EXPOSED)

func test_poise_break_interrupt_and_hyperarmor() -> void:
	var arena := _arena_with_player_at(Vector3(0, 0.1, -0.5))
	arena._cooldowns[0] = 0.0
	arena.tick(0.016)
	assert_eq(arena.active_telegraphs(), 1)
	# Break poise mid-windup: telegraph cancelled, token freed.
	var out := arena.dummies[0].take_hit(5.0, 999.0)
	assert_true(bool(out["staggered"]))
	arena.tick(0.016)
	assert_eq(arena.active_telegraphs(), 0)
	assert_eq(arena.tokens_used(), 0)
	# Post-break immunity: no immediate re-stagger.
	for i in 200:
		arena.dummies[0].tick(0.016)
	out = arena.dummies[0].take_hit(1.0, 999.0)
	assert_false(bool(out["staggered"]))
	# Bruiser hyperarmor: windup cannot be poise-interrupted.
	var bruiser := arena.spawn_enemy("bruiser", Vector3(2, 0, -2))
	bruiser.begin_windup()
	out = bruiser.take_hit(5.0, 999.0)
	assert_false(bool(out["staggered"]))
	assert_eq(bruiser.state, Combat3DRemnantDummy.State.WINDUP)
	arena.free()

func test_enemy_ai_chase_and_caps() -> void:
	var arena := _arena_with_player_at(Vector3(0, 0.1, 3.5))
	var d := arena.dummies[0]
	d.global_position = Vector3(0, 0, -4.0)
	var z0 := d.global_position.z
	for i in 60:
		arena.tick(0.016)
	assert_true(d.global_position.z > z0) # chased toward player
	assert_true(d.state in [Combat3DRemnantDummy.State.CHASE,
			Combat3DRemnantDummy.State.WINDUP,
			Combat3DRemnantDummy.State.RECOVERY])
	# Alive cap: fill to 6, 7th refused.
	while arena.alive_enemies() < Combat3DArena.MAX_ENEMIES:
		assert_true(arena.spawn_enemy("rusher",
				Vector3(3, 0, 0)) != null)
	assert_true(arena.spawn_enemy("rusher", Vector3(3, 0, 0)) == null)
	assert_eq(arena.alive_enemies(), 6)
	# Telegraph token cap: everyone in range, never >3 tokens.
	arena.player.global_position = Vector3(0, 0.1, 0)
	for i in arena.dummies.size():
		arena.dummies[i].global_position = Vector3(
				float(i) * 0.5 - 1.25, 0, -1.5)
		arena._cooldowns[i] = 0.0
	arena.tick(0.016)
	assert_true(arena.tokens_used() <= Combat3DArena.MAX_TELEGRAPHS)
	assert_true(arena.active_telegraphs() <= 3)
	arena.free()

func test_boss_phases_66_33() -> void:
	var arena := _arena_with_player_at(Vector3(0, 0.1, 3.5))
	var boss := arena.spawn_boss(Vector3(0, 0, -3))
	assert_true(boss != null and boss.is_boss)
	assert_eq(boss.phase, 1)
	var phases: Array[int] = []
	arena.boss_phase_changed.connect(
			func(ph: int) -> void: phases.append(ph))
	var base_radius := float(boss.attack_params()["radius"])
	boss.take_hit(boss.max_hp * 0.34) # -> 66% boundary crossed
	assert_eq(boss.phase, 2)
	assert_eq(phases, [2])
	assert_true(float(boss.attack_params()["radius"]) > base_radius)
	assert_eq(int(boss.attack_params()["token_cost"]), 2)
	boss.take_hit(boss.max_hp * 0.34) # -> below 33%
	assert_eq(boss.phase, 3)
	assert_eq(phases, [2, 3])
	boss.take_hit(10.0)
	assert_eq(phases.size(), 2) # hooks fire once each
	assert_true(float(boss.attack_params()["telegraph"]) >= 0.45)
	arena.free()
