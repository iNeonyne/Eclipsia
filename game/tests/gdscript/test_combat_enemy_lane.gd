extends AutoworkTest
## Combat/enemy lane: Elyra HQ visual socket (capsule fallback, LOD
## later), shard-form re-apply, Dual counter retaliation, lane
## telegraphs, boss phase shapes, enemy separation. Playbooks 07/61/70.

func test_hq_visual_socket_fallback_and_attach() -> void:
	var p := Combat3DPlayerProto.new()
	add_child(p)
	p._build()
	# Cycle2: HQ GLB is opt-in only (HD-2D is the visual; lock: no
	# 3D MC). Default build loads nothing hidden; the capsule is
	# the safe backup visual and stays visible.
	assert_eq(p.visual_scene_path, "")
	assert_eq(p.visual_lod1_path, "")
	assert_false(p.has_visual)
	assert_true(p._mesh.visible)
	assert_not_null(p.visual_socket)
	assert_eq(p.visual_socket.get_child_count(), 0)
	assert_false(p.try_load_visual()) # blank path: honest no-op
	var fake_hq := Node3D.new() # stand-in for optimized HQ scene
	assert_true(p.attach_visual(fake_hq))
	assert_true(p.has_visual)
	assert_false(p._mesh.visible) # capsule hidden, shards remain
	assert_eq(p.shards.shard_count(), 12)
	assert_eq(fake_hq.get_parent(), p.visual_socket)
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	p.free()

func test_form_reapply_does_not_restart_assembly() -> void:
	var p := Combat3DPlayerProto.new()
	p.debug_unlock_all = true # QA: Sword/Scythe story-gated
	add_child(p)
	p.set_form(Combat3DFormKit.Form.SWORD)
	p.tick(0.1) # mid-assembly
	var t := p.shards.assembly_t
	assert_true(t > 0.0 and t < 1.0)
	p.set_form(Combat3DFormKit.Form.SWORD) # attack/skill re-apply path
	assert_almost_eq(p.shards.assembly_t, t, 0.001)
	p.set_form(Combat3DFormKit.Form.SCYTHE) # real switch restarts
	assert_almost_eq(p.shards.assembly_t, 0.0, 0.001)
	p.free()

func test_counter_retaliates_through_arena() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	var enemy := arena.dummies[0]
	enemy.position = arena.player.position + Vector3(0, 0, -2.0)
	var hp_before := enemy.hp
	# Dual S3 counter, then an enemy hit lands inside the window.
	assert_true(arena.player.try_skill(2, arena.candidates()) >= 0)
	assert_false(arena.player.take_damage(14.0)) # negated
	assert_almost_eq(arena.player.hp, Combat3DPlayerProto.MAX_HP, 0.001)
	assert_true(enemy.hp < hp_before) # retaliation dealt damage
	arena.free()

func test_lane_telegraph_exact_area_and_floor() -> void:
	var t := Combat3DTelegraphDecal.new()
	add_child(t)
	t.position = Vector3.ZERO
	t.start(2.8, 0.1, "lane", Vector3(0, 0, -1)) # below floor
	assert_almost_eq(t.duration, 0.45, 0.001)
	assert_true(t.contains(Vector3(0, 0, -2.5))) # down the lane
	assert_true(t.contains(Vector3(1.0, 0, 0))) # inside half-width
	assert_false(t.contains(Vector3(1.6, 0, 0))) # beside the lane
	assert_false(t.contains(Vector3(0, 0, -3.2))) # past the end
	t.start(1.7, 0.65) # circle still exact
	assert_true(t.contains(Vector3(1.6, 0, 0)))
	assert_false(t.contains(Vector3(1.8, 0, 0)))
	t.free()

func test_boss_phase_shapes_and_stagger_survives() -> void:
	var boss := Combat3DRemnantDummy.new()
	add_child(boss)
	boss.configure("boss")
	assert_eq(String(boss.attack_params()["shape"]), "circle")
	boss.take_hit(boss.max_hp * 0.4) # -> phase 2 (<=66%)
	assert_eq(boss.phase, 2)
	assert_eq(String(boss.attack_params()["shape"]), "lane")
	assert_true(float(boss.attack_params()["telegraph"]) >= 0.45)
	# Poise-break, then cross into phase 3: stagger window survives.
	boss._break_poise()
	boss.take_hit(boss.max_hp * 0.35) # -> phase 3 (<=33%)
	assert_eq(boss.phase, 3)
	assert_eq(boss.state, Combat3DRemnantDummy.State.STAGGERED)
	# Q-9 (cycle11/13): phase-3 entry arms the one-shot Signature
	# ring first; the normal P3 slam shape sits underneath it.
	assert_true(boss.signature_pending)
	assert_eq(String(boss.attack_params()["shape"]), "ring")
	boss.signature_pending = false
	boss.signature_active = false
	assert_eq(String(boss.attack_params()["shape"]), "circle")
	assert_true(float(boss.attack_params()["radius"]) >= 3.0)
	assert_true(float(boss.attack_params()["telegraph"]) >= 0.45)
	boss.free()

func test_rusher_lane_and_enemy_separation() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	var rusher := arena.spawn_enemy("rusher", Vector3(2, 0, 2))
	assert_not_null(rusher)
	assert_eq(String(rusher.attack_params()["shape"]), "lane")
	# Stack two enemies; one arena tick pushes them apart.
	arena.dummies[0].position = Vector3(0, 0, -6)
	arena.dummies[1].position = Vector3(0, 0, -6)
	arena.tick(0.016)
	var gap := arena.dummies[0].position.distance_to(
			arena.dummies[1].position)
	assert_true(gap >= 0.85)
	arena.free()
