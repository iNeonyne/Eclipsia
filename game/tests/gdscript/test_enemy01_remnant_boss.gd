extends AutoworkTest
## ENEMY-01: remnant aggro/chase/attack/poise/death, boss phases
## 66/33, token/telegraph caps under load, spawn/reset/leash.
## Playbooks 17 (states/tokens/leash), 18 (phases), 76 (poise/status).
## Deterministic fixed 1/60 ticks, no RNG.

const STEP := 1.0 / 60.0
const St := Combat3DRemnantDummy.State

class FakeCoordinator:
	extends Node
	var held := 0
	var _costs := {}
	func try_acquire_telegraph(_e: Node, token_cost: int = 1) -> bool:
		if held + token_cost > 3:
			return false
		held += token_cost
		_costs[_e] = token_cost
		return true
	func release_telegraph(_e: Node) -> void:
		held = maxi(held - int(_costs.get(_e, 1)), 0)
		_costs.erase(_e)

func _dummy(arch: String, pos: Vector3) -> Combat3DRemnantDummy:
	var d := Combat3DRemnantDummy.new()
	d.position = pos
	add_child(d)
	d.configure(arch)
	return d

func test_aggro_chase_attack_recovery_death() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	var d := arena.dummies[0] # home (0,0,-2.5), aggro 9
	arena.player.global_position = Vector3(0, 0.1, 8.0)
	var home := d.position
	for k in 60:
		arena.tick(STEP)
	assert_eq(d.state, St.IDLE, "no aggro beyond 9 m")
	assert_almost_eq(d.position.distance_to(home), 0.0, 0.001)
	arena.player.global_position = Vector3(0, 0.1, 3.5)
	arena.tick(STEP)
	assert_eq(d.state, St.CHASE, "aggro inside 9 m")
	var z0 := d.position.z
	for k in 30:
		arena.tick(STEP)
	assert_true(d.position.z > z0 + 0.5, "chase closes distance")
	# Attack cycle: windup telegraph -> strike 14 -> recovery.
	arena._cooldowns[0] = 0.0
	var saw_windup := false
	var hp0 := arena.player.hp
	for k in 600:
		arena.tick(STEP)
		if arena._telegraphs[0].active:
			saw_windup = true
			assert_eq(d.state, St.WINDUP)
		if saw_windup and d.state == St.RECOVERY:
			break
	assert_true(saw_windup, "windup happened")
	assert_almost_eq(hp0 - arena.player.hp, 14.0, 0.001,
			"stationary player takes frontline strike")
	assert_false(d.can_windup(), "recovery is the punish window")
	for k in 60: # 0.8 s recovery expires back to chase
		arena.tick(STEP)
	assert_true(d.state in [St.CHASE, St.WINDUP])
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	arena.free()
	# Death mid-windup cancels marker/token, died once, corpse inert.
	arena = Combat3DArena.new()
	add_child(arena)
	arena.build()
	d = arena.dummies[0]
	arena.player.global_position = Vector3(0, 0.1, -0.5)
	arena._cooldowns[0] = 0.0
	arena.tick(STEP)
	assert_true(arena._telegraphs[0].active)
	var deaths := [0]
	d.died.connect(func() -> void: deaths[0] += 1)
	assert_true(d.take_damage(999.0))
	assert_eq(d.state, St.DEAD)
	arena.tick(STEP)
	assert_false(arena._telegraphs[0].active, "death cancels telegraph")
	assert_eq(arena.tokens_used(), 0)
	assert_false(d.take_damage(10.0))
	var corpse := d.position
	for k in 60:
		arena.tick(STEP)
	assert_eq(deaths[0], 1)
	assert_almost_eq(d.position.distance_to(corpse), 0.0, 0.001)
	arena.free()

func test_leash_return_reset_and_damage_reaggro() -> void:
	var d := _dummy("frontline", Vector3.ZERO)
	d.tick(STEP, Vector3(0, 0, -8), true)
	assert_eq(d.state, St.CHASE)
	for k in 60: # chase away from home first
		d.tick(STEP, Vector3(0, 0, -8), true)
	d.take_hit(30.0) # hp 30, still chasing
	d.status.apply(Combat3DStatus.Kind.BURN, 60.0)
	# Player escapes past lose range (aggro 9 x1.5 = 13.5): return.
	d.tick(STEP, Vector3(0, 0, 20), true)
	assert_eq(d.state, St.RETURN, "leash break returns home")
	# Return ignores the player stepping back into aggro range.
	var pos := d.position
	d.tick(STEP, d.position + Vector3(0, 0, -2), true)
	assert_eq(d.state, St.RETURN)
	assert_true(d.position.distance_to(Vector3.ZERO)
			< pos.distance_to(Vector3.ZERO), "walks home")
	for k in 600:
		d.tick(STEP, Vector3(0, 0, 20), true)
		if d.state == St.IDLE:
			break
	assert_eq(d.state, St.IDLE, "arrives home and resets")
	assert_almost_eq(d.position.length(), 0.0, 0.01)
	assert_almost_eq(d.hp, d.max_hp, 0.001, "reset restores HP")
	assert_almost_eq(d.status.buildup_frac(
			Combat3DStatus.Kind.BURN), 0.0, 0.001)
	# Damage during return re-aggros (17: return ignores stimuli
	# except damage); damage from idle also aggros.
	d.tick(STEP, Vector3(0, 0, -8), true)
	for k in 60:
		d.tick(STEP, Vector3(0, 0, -8), true)
	d.tick(STEP, Vector3(0, 0, 20), true)
	assert_eq(d.state, St.RETURN)
	d.take_hit(1.0)
	assert_eq(d.state, St.CHASE, "damage re-aggros from return")
	d.free()
	var e := _dummy("frontline", Vector3.ZERO)
	e.take_hit(1.0)
	assert_eq(e.state, St.CHASE, "damage aggros from idle")
	# No target (player dead / main-driven): deaggro, never returns
	# on its own (main owns authored leash movement).
	e.tick(STEP)
	assert_eq(e.state, St.IDLE)
	e.free()
	# Home leash: dragged far from home, player adjacent -> return.
	var f := _dummy("frontline", Vector3.ZERO)
	f.position = Vector3(20, 0, 0)
	f.tick(STEP, Vector3(22, 0, 0), true) # aggro
	f.tick(STEP, Vector3(22, 0, 0), true)
	assert_eq(f.state, St.RETURN, "home leash exceeded")
	f.free()

func test_poise_decay_break_immunity_hyperarmor() -> void:
	var d := _dummy("frontline", Vector3.ZERO)
	var out := d.take_hit(1.0, 20.0) # poise 40 -> 20 left
	assert_false(bool(out["staggered"]))
	assert_almost_eq(d.poise_left, 20.0, 0.001)
	for k in 120: # 2 s quiet: no decay yet
		d.tick(STEP)
	assert_almost_eq(d.poise_left, 20.0, 0.001)
	for k in 180: # +3 s: decay refills the gauge (76)
		d.tick(STEP)
	assert_almost_eq(d.poise_left, 40.0, 0.001, "poise decays back")
	# Break: stagger + vuln window + post-break immunity.
	d.begin_windup()
	out = d.take_hit(5.0, 999.0)
	assert_true(bool(out["staggered"]))
	assert_eq(d.state, St.STAGGERED)
	out = d.take_hit(10.0, 999.0)
	assert_almost_eq(float(out["dealt"]), 13.0, 0.001, "x1.3 vuln")
	assert_false(bool(out["staggered"]), "no re-break while staggered")
	for k in 60 * 8: # break 2.5 s + immunity 4 s, then some
		d.tick(STEP)
	out = d.take_hit(1.0, 999.0)
	assert_true(bool(out["staggered"]), "breakable again after immunity")
	d.free()
	# Hyperarmor: bruiser windup ignores poise entirely; outside
	# windup the gauge still accumulates.
	var b := _dummy("bruiser", Vector3.ZERO)
	b.begin_windup()
	out = b.take_hit(5.0, 999.0)
	assert_false(bool(out["staggered"]))
	assert_almost_eq(b.poise_left, 120.0, 0.001)
	b.begin_active()
	out = b.take_hit(5.0, 999.0)
	assert_false(bool(out["staggered"]))
	b.begin_recovery()
	assert_false(b.can_windup())
	for k in 60:
		b.tick(STEP)
	out = b.take_hit(5.0, 60.0)
	assert_almost_eq(b.poise_left, 60.0, 0.001, "poise builds unarmored")
	b.free()

func test_boss_phases_exact_double_cross_death() -> void:
	var boss := _dummy("boss", Vector3.ZERO)
	var phases: Array[int] = []
	boss.phase_changed.connect(func(p: int) -> void: phases.append(p))
	boss.take_hit(203.0) # 397/600 = 66.17% still phase 1
	assert_eq(boss.phase, 1)
	boss.take_hit(1.0) # 396/600 = 66.0% exactly -> phase 2
	assert_eq(boss.phase, 2)
	assert_eq(boss.state, St.RECOVERY, "transition respite")
	assert_false(boss.can_windup())
	boss.take_hit(197.0) # 199/600 = 33.17%
	assert_eq(boss.phase, 2)
	boss.take_hit(1.0) # 198/600 = 33.0% exactly -> phase 3
	assert_eq(boss.phase, 3)
	assert_eq(phases, [2, 3])
	# Q-9 (cycle11): phase-3 entry arms the Signature (token 3,
	# alone under the cap); normal phase params stay token 2.
	assert_true(boss.signature_pending)
	assert_eq(int(boss.attack_params()["token_cost"]), 3)
	boss.signature_pending = false
	for ph in [1, 2, 3]:
		boss.phase = ph
		var params := boss.attack_params()
		assert_true(float(params["telegraph"]) >= 0.45)
		assert_eq(int(params["token_cost"]), 2)
	boss.free()
	# One burst crossing both thresholds emits both, lands phase 3.
	boss = _dummy("boss", Vector3.ZERO)
	phases.clear()
	boss.phase_changed.connect(func(p: int) -> void: phases.append(p))
	boss.take_hit(402.0)
	assert_eq(boss.phase, 3)
	assert_eq(phases, [2, 3])
	boss.free()
	# Killing blow from phase 1: death, no phase signals.
	boss = _dummy("boss", Vector3.ZERO)
	phases.clear()
	boss.phase_changed.connect(func(p: int) -> void: phases.append(p))
	boss.take_hit(9999.0)
	assert_false(boss.alive)
	assert_eq(boss.phase, 1)
	assert_eq(phases.size(), 0)
	boss.free()

func test_boss_phase_hit_during_hyperarmor_windup() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	for d in arena.dummies:
		d.take_damage(999.0) # clear adds (pending respawn)
	var boss := arena.spawn_boss(Vector3(0, 0, -2))
	assert_not_null(boss)
	arena.player.global_position = Vector3(0, 0.1, 0.5)
	arena._cooldowns[3] = 0.0
	arena.tick(STEP)
	assert_true(arena._telegraphs[3].active, "boss windup live")
	assert_eq(arena.tokens_used(), 2)
	# Phase-crossing hit with huge poise: hyperarmor was active at
	# hit time, so no stagger; transition cancels the telegraph.
	var out := boss.take_hit(204.0, 999.0)
	assert_eq(boss.phase, 2)
	assert_false(bool(out["staggered"]))
	assert_almost_eq(boss.poise_left, 200.0, 0.001)
	assert_eq(boss.state, St.RECOVERY)
	arena.tick(STEP)
	assert_false(arena._telegraphs[3].active)
	assert_eq(arena.tokens_used(), 0, "token freed on transition")
	arena.free()

func test_caps_under_load_mixed_roster() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	assert_not_null(arena.spawn_enemy("bruiser", Vector3(2, 0, -1)))
	assert_not_null(arena.spawn_boss(Vector3(-2, 0, -1)))
	assert_not_null(arena.spawn_enemy("rusher", Vector3(0, 0, -3)))
	assert_eq(arena.alive_enemies(), 6)
	assert_null(arena.spawn_enemy("frontline", Vector3.ZERO))
	arena.player.global_position = Vector3(0, 0.1, 0)
	for i in arena.dummies.size():
		var ang := TAU * float(i) / 6.0
		arena.dummies[i].position = Vector3(cos(ang), 0, sin(ang)) * 2.0
		arena.dummies[i].home_position = arena.dummies[i].position
		arena._cooldowns[i] = 0.0
	var starts: Array[float] = []
	var prev: Array[bool] = []
	prev.resize(arena.dummies.size())
	var wound := {}
	var max_tokens := 0
	var max_active := 0
	for k in 1800: # 30 s under load
		arena.player.hp = Combat3DPlayerProto.MAX_HP
		arena.tick(STEP)
		assert_true(arena.alive_enemies() <= 6)
		assert_true(arena.tokens_used() <= 3, "token cap")
		assert_true(arena.active_telegraphs() <= 3, "telegraph cap")
		max_tokens = maxi(max_tokens, arena.tokens_used())
		max_active = maxi(max_active, arena.active_telegraphs())
		for i in arena.dummies.size():
			var active: bool = arena._telegraphs[i].active
			if active and not prev[i]:
				starts.append(float(k) * STEP)
				wound[i] = true
			prev[i] = active
	assert_true(max_active >= 2, "pressure actually happened")
	assert_true(max_tokens >= 2)
	assert_true(wound.has(3), "bruiser (cost 2) got a token")
	assert_true(wound.has(4), "boss (cost 2) not starved")
	# Grant spacing (17 §8.1): no two windups start <0.3 s apart,
	# so impacts cannot stack on one frame.
	for i in range(1, starts.size()):
		assert_true(starts[i] - starts[i - 1] >= 0.3 - STEP,
				"grant spacing %.3f" % (starts[i] - starts[i - 1]))
	arena.free()

func test_spawn_cap_counts_pending_respawn_and_reset() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	while arena.alive_enemies() < 6:
		assert_not_null(arena.spawn_enemy("frontline",
				Vector3(3, 0, -3)))
	var d := arena.dummies[0]
	var home: Vector3 = d.home_position
	d.position = Vector3(6, 0, 6) # dies far from home
	arena.player.global_position = Vector3(6, 0.1, 6)
	d.take_damage(999.0)
	assert_eq(arena.alive_enemies(), 5)
	# Dead add will respawn: its slot is not free for a 7th enemy.
	assert_null(arena.spawn_enemy("frontline", Vector3.ZERO),
			"pending respawn holds the cap slot")
	for k in 60 * 4: # respawn timer 3 s; stop the frame it returns
		arena.player.hp = Combat3DPlayerProto.MAX_HP
		arena.tick(STEP)
		assert_true(arena.alive_enemies() <= 6, "cap after respawn")
		if d.alive:
			break
	assert_true(d.alive)
	assert_eq(arena.alive_enemies(), 6)
	assert_almost_eq(d.position.distance_to(home), 0.0, 0.01,
			"respawn at home, not on the corpse/player")
	assert_almost_eq(d.hp, d.max_hp, 0.001)
	# Spawn-in grace: no instant telegraph even if player stands
	# at the home post the frame it respawns.
	for i in range(1, arena.dummies.size()): # isolate token pool
		arena.dummies[i].position = Vector3(-10, 0, 10)
		arena._cooldowns[i] = 99.0
	arena.player.global_position = home + Vector3(0, 0.1, 1.0)
	for k in 42: # 0.7 s < 0.8 s spawn cooldown
		arena.tick(STEP)
	assert_false(arena._telegraphs[0].active, "spawn grace")
	var fired := false
	for k in 60:
		arena.tick(STEP)
		if arena._telegraphs[0].active:
			fired = true
			break
	assert_true(fired, "attacks after spawn grace")
	arena.free()

func test_status_slow_icons_dot_phase_and_death() -> void:
	# Slow cuts chase speed to 55%.
	var d := _dummy("frontline", Vector3.ZERO)
	d.tick(STEP, Vector3(0, 0, -8), true)
	var z0 := d.position.z
	for k in 60:
		d.tick(STEP, Vector3(0, 0, -8), true)
	var fast := z0 - d.position.z
	d.position = Vector3.ZERO
	assert_true(d.status.apply(Combat3DStatus.Kind.SLOW, 100.0))
	z0 = d.position.z
	for k in 60:
		d.tick(STEP, Vector3(0, 0, -8), true)
	var slow := z0 - d.position.z
	assert_almost_eq(slow / fast, 0.55, 0.02, "slow speed mult")
	# Icons: max 3, priority control > vuln > DoT.
	for kind in [Combat3DStatus.Kind.BURN, Combat3DStatus.Kind.SEVER,
			Combat3DStatus.Kind.EXPOSED]:
		d.status.apply(kind, 100.0)
	var icons := d.status.shown_icons()
	assert_eq(icons.size(), 3)
	assert_eq(icons[0], Combat3DStatus.Kind.SLOW)
	assert_eq(icons[1], Combat3DStatus.Kind.EXPOSED)
	d.free()
	# DoT crosses a boss phase threshold and cancels the windup.
	var boss := _dummy("boss", Vector3.ZERO)
	boss.hp = 400.0
	assert_true(boss.status.apply(Combat3DStatus.Kind.BURN, 200.0))
	boss.begin_windup()
	for k in 60: # 6 dps -> 394 <= 396
		boss.tick(STEP)
	assert_eq(boss.phase, 2, "DoT phase crossing")
	assert_eq(boss.state, St.RECOVERY)
	boss.free()
	# DoT death in arena frees marker/token.
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	var e := arena.dummies[0]
	arena.player.global_position = Vector3(0, 0.1, -0.5)
	arena._cooldowns[0] = 0.0
	arena.tick(STEP)
	assert_true(arena._telegraphs[0].active)
	e.hp = 3.0
	e.status.apply(Combat3DStatus.Kind.BURN, 100.0)
	for k in 60:
		arena.tick(STEP)
		if not e.alive:
			break
	assert_false(e.alive, "DoT kills")
	arena.tick(STEP)
	assert_false(arena._telegraphs[0].active)
	assert_eq(arena.tokens_used(), 0)
	arena.free()

func test_nonfinite_inputs_do_not_poison() -> void:
	var d := _dummy("frontline", Vector3(1, 0, 1))
	assert_false(bool(d.take_hit(NAN)["landed"]))
	assert_false(bool(d.take_hit(INF)["landed"]))
	assert_almost_eq(d.hp, 60.0, 0.001)
	var out := d.take_hit(5.0, NAN, Combat3DStatus.Kind.BURN, NAN)
	assert_true(bool(out["landed"]))
	assert_almost_eq(d.poise_left, 40.0, 0.001)
	assert_almost_eq(d.status.buildup_frac(
			Combat3DStatus.Kind.BURN), 0.0, 0.001)
	var pos := d.position
	d.tick(NAN, Vector3.ZERO, true)
	d.tick(-1.0, Vector3.ZERO, true)
	assert_true(d.position.is_equal_approx(pos))
	assert_true(is_finite(d.hp))
	assert_false(d.status.apply(Combat3DStatus.Kind.BURN, NAN))
	assert_almost_eq(d.status.tick(NAN), 0.0, 0.001)
	d.free()

func test_corrupted_remnant_2d_phase_token_death() -> void:
	var coord := FakeCoordinator.new()
	add_child(coord)
	var boss := CorruptedRemnant.new()
	boss.is_boss = true
	boss.max_hp = CorruptedRemnant.BOSS_MAX_HP # _ready may not fire
	boss.hp = boss.max_hp
	boss.position = Vector2(500, 500)
	add_child(boss)
	boss.telegraph_coordinator = coord
	var target := Node2D.new()
	target.position = Vector2(560, 500)
	add_child(target)
	boss.target = target
	assert_true(boss.start_telegraph())
	assert_eq(coord.held, 2, "boss major costs 2 telegraph tokens")
	var phases: Array[int] = []
	boss.phase_changed.connect(func(p: int) -> void: phases.append(p))
	boss.take_damage(300.0) # 120/420 = 28.6%: crosses 66 and 33
	assert_eq(boss.phase, 3)
	assert_eq(phases, [2, 3], "both crossings signalled")
	assert_eq(coord.held, 0, "phase change releases token")
	assert_almost_eq(boss.windup_time(), 0.45, 0.001,
			"phase 3 sits on the floor, never below")
	assert_true(boss.start_telegraph())
	assert_eq(coord.held, 2, "boss major costs 2 telegraph tokens")
	boss.take_damage(9999.0)
	assert_eq(boss.state, CorruptedRemnant.State.DEAD)
	assert_eq(coord.held, 0, "death releases token")
	boss.revive(Vector2(500, 500))
	assert_eq(boss.phase, 1)
	assert_almost_eq(boss.hp, CorruptedRemnant.BOSS_MAX_HP, 0.001)
	boss.free()
	target.free()
	coord.free()
