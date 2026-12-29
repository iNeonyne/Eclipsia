extends AutoworkTest
## Gameplay cycle5 lane: (1) boss phase SWAP logic — params swap
## atomically per phase, swap is forward-only/no re-emit, swap from
## any live state lands in the respite (stagger excepted), revive
## re-arms the swap, and the first post-swap arena windup strikes
## with the NEW shape (P2 lane hits down-lane past the P1 circle,
## misses beside the lane inside the P1 circle); (2) main-path lane
## prep — the TelegraphMarker3D LINE mapping in the cycle5 main
## patch draft (origin enemy-dir*0.2r, length 2r, width 0.9r,
## yaw atan2(-dir.z, dir.x)) draws exactly the arena lane rectangle
## Combat3DTelegraphDecal.contains() strikes. Playbooks 07/15/17/18.
## No main edit: main_3d.gd still spawns CIRCLE + circle strike;
## integrator applies docs/cycle5_enemy_lane_main.patch.

const STEP := 1.0 / 60.0
const St := Combat3DRemnantDummy.State


func _boss() -> Combat3DRemnantDummy:
	var b := Combat3DRemnantDummy.new()
	add_child(b)
	b.configure("boss")
	return b


func test_phase_swap_params_atomic() -> void:
	var boss := _boss()
	var p := boss.attack_params() # P1 slam circle
	assert_eq(String(p["shape"]), "circle")
	assert_almost_eq(float(p["radius"]), 2.2, 0.001)
	assert_almost_eq(float(p["telegraph"]), 0.8, 0.001)
	assert_almost_eq(float(p["cooldown"]), 2.0, 0.001)
	assert_almost_eq(float(p["damage"]), 22.0, 0.001)
	boss.take_hit(204.0) # 396/600 = 66% -> P2 sweep lane
	p = boss.attack_params()
	assert_eq(boss.phase, 2)
	assert_eq(String(p["shape"]), "lane")
	assert_almost_eq(float(p["radius"]), 2.8, 0.001)
	assert_almost_eq(float(p["telegraph"]), 0.7, 0.001)
	assert_almost_eq(float(p["cooldown"]), 1.6, 0.001) # x0.8
	assert_almost_eq(float(p["damage"]), 22.0, 0.001)
	boss.take_hit(198.0) # 198/600 = 33% -> P3 bigger slam
	assert_eq(boss.phase, 3)
	# Q-9 (cycle11/13): phase-3 entry first arms the one-shot
	# Signature ring (token 3, alone under the cap); the normal
	# P3 slam params below sit underneath it once it is spent.
	assert_true(boss.signature_pending)
	p = boss.attack_params()
	assert_true(bool(p["signature"]))
	assert_eq(String(p["shape"]), "ring")
	assert_almost_eq(float(p["radius"]), 3.8, 0.001)
	assert_almost_eq(float(p["telegraph"]), 1.05, 0.001)
	assert_almost_eq(float(p["cooldown"]), 2.6, 0.001)
	assert_almost_eq(float(p["damage"]), 30.0, 0.001)
	assert_eq(int(p["token_cost"]), 3)
	assert_almost_eq(float(p["range"]), 5.0, 0.001)
	boss.signature_pending = false
	boss.signature_active = false
	p = boss.attack_params()
	assert_eq(String(p["shape"]), "circle")
	assert_almost_eq(float(p["radius"]), 3.0, 0.001)
	assert_almost_eq(float(p["telegraph"]), 0.6, 0.001)
	assert_almost_eq(float(p["cooldown"]), 1.3, 0.001) # x0.65
	assert_almost_eq(float(p["damage"]), 28.6, 0.001) # x1.3
	# Invariants across every swap: floor, token cost, range.
	for ph in [1, 2, 3]:
		boss.phase = ph
		p = boss.attack_params()
		assert_true(float(p["telegraph"]) >= 0.45, "floor ph%d" % ph)
		assert_eq(int(p["token_cost"]), 2)
		assert_almost_eq(float(p["range"]), 4.2, 0.001)
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	boss.free()


func test_phase_swap_forward_only_no_reemit() -> void:
	var boss := _boss()
	var phases: Array[int] = []
	boss.phase_changed.connect(func(ph: int) -> void: phases.append(ph))
	boss.take_hit(204.0)
	assert_eq(phases, [2])
	boss.take_hit(50.0) # still P2 band: no re-emit
	assert_eq(phases, [2])
	boss.hp = boss.max_hp # heal back over the threshold
	boss.take_hit(1.0) # swap never regresses on heal
	assert_eq(boss.phase, 2)
	assert_eq(phases, [2])
	boss.hp = 199.0
	boss.take_hit(1.0) # -> P3
	assert_eq(phases, [2, 3])
	boss.take_hit(100.0) # P3 hits never re-emit
	assert_eq(boss.phase, 3)
	assert_eq(phases, [2, 3])
	boss.free()
	# Non-boss archetypes never swap, even crossing both bands.
	for arch in ["frontline", "rusher", "caster", "bruiser"]:
		var d := Combat3DRemnantDummy.new()
		add_child(d)
		d.configure(arch)
		var seen: Array[int] = []
		d.phase_changed.connect(func(ph: int) -> void: seen.append(ph))
		d.take_hit(d.max_hp * 0.8)
		assert_eq(d.phase, 1, arch)
		assert_eq(seen.size(), 0, arch)
		d.free()


func test_phase_swap_from_any_live_state() -> void:
	# Swap during WINDUP / ACTIVE / RECOVERY: respite wins, the
	# in-flight attack is annulled (state leaves WINDUP/ACTIVE).
	for setup in ["windup", "active", "recovery", "chase"]:
		var boss := _boss()
		match setup:
			"windup":
				boss.begin_windup()
			"active":
				boss.begin_windup()
				boss.begin_active()
			"recovery":
				boss.begin_windup()
				boss.begin_active()
				boss.begin_recovery()
			"chase":
				boss.tick(STEP, Vector3(0, 0, -5), true)
		boss.take_hit(204.0)
		assert_eq(boss.phase, 2, setup)
		assert_eq(boss.state, St.RECOVERY, setup)
		assert_false(boss.can_windup(), setup)
		assert_false(boss.telegraphing, setup)
		# Respite is 0.8 s, then it may act again (no target: IDLE).
		for k in 42: # 0.7 s
			boss.tick(STEP)
		assert_eq(boss.state, St.RECOVERY, setup + " respite holds")
		for k in 18: # 1.0 s total
			boss.tick(STEP)
		assert_eq(boss.state, St.IDLE, setup + " respite ends")
		assert_true(boss.can_windup(), setup)
		boss.free()


func test_phase_swap_revive_rearms() -> void:
	var boss := _boss()
	var phases: Array[int] = []
	boss.phase_changed.connect(func(ph: int) -> void: phases.append(ph))
	boss.take_hit(402.0) # double-cross to P3
	assert_eq(boss.phase, 3)
	boss.revive() # leash/reset contract: full reset, swap re-armed
	assert_eq(boss.phase, 1)
	assert_eq(String(boss.attack_params()["shape"]), "circle")
	assert_almost_eq(float(boss.attack_params()["radius"]), 2.2, 0.001)
	phases.clear()
	boss.take_hit(204.0)
	assert_eq(boss.phase, 2)
	assert_eq(phases, [2], "swap fires again after revive")
	boss.free()


## Arena end-to-end: P1 circle windup annulled by the swap, next
## windup is the P2 lane and strikes as a lane, not the old circle.
func _arena_boss_p2() -> Combat3DArena:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	for d in arena.dummies:
		d.take_damage(999.0) # clear adds (pending respawn)
	var boss := arena.spawn_boss(Vector3(0, 0, -2))
	arena.player.global_position = Vector3(0, 0.1, 0.5)
	arena._cooldowns[3] = 0.0
	arena.tick(STEP)
	assert_true(arena._telegraphs[3].active, "P1 windup live")
	assert_eq(arena._telegraphs[3].shape, "circle")
	boss.take_hit(204.0) # swap mid-windup
	arena.tick(STEP)
	assert_false(arena._telegraphs[3].active, "swap cancels marker")
	assert_eq(arena.tokens_used(), 0)
	for k in 60: # respite ends
		arena.tick(STEP)
	arena._cooldowns[3] = 0.0
	arena._grant_left = 0.0
	arena.player.hp = Combat3DPlayerProto.MAX_HP
	return arena


func test_post_swap_windup_strikes_as_lane() -> void:
	# Down-lane: 4.5 m from boss — outside P1 circle (2.2), inside
	# P2 lane reach (1.8 * 2.8 = 5.04). Must take P2 damage.
	var arena := _arena_boss_p2()
	arena.tick(STEP) # lane windup starts toward player (+Z)
	assert_true(arena._telegraphs[3].active)
	assert_eq(arena._telegraphs[3].shape, "lane")
	arena.player.global_position = Vector3(0, 0.1, 2.5) # boss z=-2
	var hp0 := arena.player.hp
	for k in 120:
		arena.tick(STEP)
		if arena.player.hp < hp0:
			break
	assert_almost_eq(hp0 - arena.player.hp, 22.0, 0.001,
			"down-lane hit past old circle")
	arena.free()
	# Beside-lane: along 1.5, side 1.6 — inside P1 circle (dist
	# 2.19 < 2.2), outside lane half-width (0.45*2.8 = 1.26). Miss.
	arena = _arena_boss_p2()
	arena.tick(STEP)
	assert_eq(arena._telegraphs[3].shape, "lane")
	arena.player.global_position = Vector3(1.6, 0.1, -0.5)
	hp0 = arena.player.hp
	for k in 120:
		arena.tick(STEP)
	assert_almost_eq(arena.player.hp, hp0, 0.001,
			"beside-lane miss inside old circle")
	arena.free()


## Draft mapping proof: marker LINE rect == decal lane rect, sampled
## on a grid in lane-local (along, side) coordinates for the two
## lane users (rusher r=1.4, boss P2 r=2.8) and four facings.
func test_main_lane_marker_mapping_matches_arena_lane() -> void:
	var enemy := Vector3(3, 0, -4)
	for radius in [1.4, 2.8]:
		for dir in [Vector3(0, 0, -1), Vector3(1, 0, 0),
				Vector3(0.6, 0, 0.8), Vector3(-0.28, 0, -0.96)]:
			var d: Vector3 = dir.normalized()
			var decal := Combat3DTelegraphDecal.new()
			add_child(decal)
			decal.global_position = enemy + d * radius * 0.8
			decal.start(radius, 0.7, "lane", d)
			var marker := TelegraphMarker3D.new()
			add_child(marker)
			var start: Vector3 = enemy - d * radius * 0.2
			marker.position = Vector3(start.x, 0.03, start.z)
			marker.rotation.y = atan2(-d.z, d.x)
			marker.configure(TelegraphMarker3D.Shape.LINE,
					radius * 2.0, radius * 0.9)
			assert_eq(marker.shape, TelegraphMarker3D.Shape.LINE)
			assert_almost_eq(marker.radius, radius * 2.0, 0.001)
			assert_almost_eq(marker.width, radius * 0.9, 0.001)
			var side := Vector3(-d.z, 0, d.x)
			for along_f in [-0.25, -0.19, 0.0, 0.9, 1.79, 1.85]:
				for side_f in [-0.5, -0.44, 0.0, 0.44, 0.5]:
					var pt: Vector3 = enemy + d * along_f * radius \
							+ side * side_f * radius
					var in_lane: bool = along_f >= -0.2 \
							and along_f <= 1.8 and absf(side_f) <= 0.45
					assert_eq(decal.contains(pt), in_lane,
							"decal r=%.1f along=%.2f side=%.2f"
							% [radius, along_f, side_f])
					# Same point in marker-local space must fall in
					# the drawn LINE rect [0,2r] x [-0.45r,0.45r].
					var local: Vector3 = marker.global_transform \
							.affine_inverse() * pt
					var in_rect: bool = local.x >= -0.001 \
							and local.x <= radius * 2.0 + 0.001 \
							and absf(local.z) <= radius * 0.45 + 0.001
					assert_eq(in_rect, in_lane,
							"marker r=%.1f along=%.2f side=%.2f"
							% [radius, along_f, side_f])
			decal.free()
			marker.free()
