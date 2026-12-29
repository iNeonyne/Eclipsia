extends AutoworkTest
## COMBAT-01: telegraph drawn area/time == strike area/time, form-switch
## shard counts (12 = Dual 6+6 / Sword 10+2 / Scythe 9+3), 200 ms
## buffer + cancel matrix spot checks. Playbooks 07/25/70/76.
## Deterministic: injected msec, fixed 1/60 ticks, grid sampling.

const STEP := 1.0 / 60.0

# Grid-sample drawn vs strike over the shape's bounding box (+margin).
# Returns [mismatches, samples]. Boundary points excluded (eps band)
# so polygon tessellation of the circle disc is not counted as a lie.
func _grid_mismatch(t: Combat3DTelegraphDecal) -> Array:
	var mismatches := 0
	var samples := 0
	var ext := t.radius * 1.15
	var n := 41
	for i in n:
		for j in n:
			var x := -ext + 2.0 * ext * float(i) / float(n - 1)
			var z := -ext + 2.0 * ext * float(j) / float(n - 1)
			var p := t.global_transform * Vector3(x, 0.0, z)
			# Skip near-boundary band: circle r, lane |x|=hw / |z|=r.
			if t.shape == "lane":
				if absf(absf(x) - t.radius * 0.45) < 0.03 \
						or absf(absf(z) - t.radius) < 0.03:
					continue
			elif absf(Vector2(x, z).length() - t.radius) < 0.03:
				continue
			samples += 1
			if t.drawn_contains(p) != t.contains(p):
				mismatches += 1
	return [mismatches, samples]

func test_drawn_area_equals_strike_area_circle_and_lane() -> void:
	var t := Combat3DTelegraphDecal.new()
	add_child(t)
	# Circle r=1.7 (frontline): drawn disc == strike disc.
	t.start(1.7, 0.65, "circle")
	assert_true(t._outer.mesh is CylinderMesh)
	assert_almost_eq(t.drawn_area(), PI * 1.7 * 1.7, 0.001)
	assert_almost_eq(t.strike_area(), t.drawn_area(), 0.001)
	var g := _grid_mismatch(t)
	assert_eq(g[0], 0, "circle drawn/strike grid mismatches")
	assert_true(g[1] > 1000)
	# Lane r=2.8 (boss P2): drawn must be the rectangle contains()
	# strikes, corners included — an ellipse disc would under-draw
	# by 27.3% (pi*0.45 vs 1.8, in r^2) and hide corner hits.
	t.start(2.8, 0.7, "lane", Vector3(0, 0, -1))
	assert_true(t._outer.mesh is BoxMesh, "lane drawn as rectangle")
	assert_true(t._fill.mesh is BoxMesh, "lane fill as rectangle")
	assert_almost_eq(t.strike_area(), 1.8 * 2.8 * 2.8, 0.001)
	assert_almost_eq(t.drawn_area(), t.strike_area(), 0.001)
	g = _grid_mismatch(t)
	assert_eq(g[0], 0, "lane drawn/strike grid mismatches")
	# Corner is drawn AND struck; just outside is neither.
	var corner := t.global_transform * Vector3(2.8 * 0.44, 0, 2.8 * 0.99)
	assert_true(t.contains(corner) and t.drawn_contains(corner))
	var outside := t.global_transform * Vector3(2.8 * 0.46, 0, 0)
	assert_false(t.contains(outside) or t.drawn_contains(outside))
	# Rotated lane (rusher toward +X): drawn/strike rotate together.
	t.position = Vector3(3, 0.03, -2)
	t.start(1.4, 0.5, "lane", Vector3(1, 0, 0))
	g = _grid_mismatch(t)
	assert_eq(g[0], 0, "rotated lane grid mismatches")
	# Back to circle restores disc mesh.
	t.start(2.0, 0.9, "circle")
	assert_true(t._outer.mesh is CylinderMesh)
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	t.free()

func test_telegraph_time_floor_and_fire_frame_all_archetypes() -> void:
	var t := Combat3DTelegraphDecal.new()
	add_child(t)
	for arch in ["frontline", "rusher", "caster", "bruiser", "boss"]:
		var d := Combat3DRemnantDummy.new()
		add_child(d)
		d.configure(arch)
		var phases := [1, 2, 3] if arch == "boss" else [1]
		for ph in phases:
			d.phase = ph
			var params := d.attack_params()
			var dur := float(params["telegraph"])
			assert_true(dur >= 0.45, "%s p%d floor" % [arch, ph])
			t.start(float(params["radius"]), dur,
					String(params["shape"]), Vector3(0, 0, -1))
			# Never fires before duration; fires within one 60 Hz
			# frame after it (drawn time == strike time +- 1 frame).
			var elapsed := 0.0
			var fired_at := -1.0
			for k in 200:
				elapsed += STEP
				if t.tick(STEP):
					fired_at = elapsed
					break
				assert_true(elapsed < dur + STEP)
			assert_true(fired_at >= dur - 0.0001,
					"%s p%d fired %.4f < %.2f" % [arch, ph, fired_at, dur])
			assert_true(fired_at < dur + STEP + 0.0001)
			assert_false(t.active)
		d.free()
	# Below-floor request clamps to exactly 0.45, fires at frame 27.
	t.start(1.7, 0.1)
	assert_almost_eq(t.duration, 0.45, 0.0001)
	for k in 26:
		assert_false(t.tick(STEP))
	assert_true(t.tick(STEP)) # 27/60 = 0.45
	t.free()

func test_arena_caps_six_enemies_three_telegraphs() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	while arena.alive_enemies() < 6:
		assert_not_null(arena.spawn_enemy("frontline",
				Vector3(randf_range(-3, 3), 0, -3)))
	assert_eq(arena.alive_enemies(), 6)
	assert_null(arena.spawn_enemy("frontline", Vector3.ZERO))
	arena.player.global_position = Vector3(0, 0.1, -1.0)
	for i in arena.dummies.size():
		arena.dummies[i].position = Vector3(-2.5 + float(i), 0, -2.5)
		arena._cooldowns[i] = 0.0
	var max_active := 0
	var max_tokens := 0
	for k in 900: # 15 s deterministic
		arena.player.hp = Combat3DPlayerProto.MAX_HP
		arena.tick(STEP)
		max_active = maxi(max_active, arena.active_telegraphs())
		max_tokens = maxi(max_tokens, arena.tokens_used())
		assert_true(arena.alive_enemies() <= 6)
	assert_true(max_active >= 1, "telegraphs actually ran")
	assert_true(max_active <= 3, "active telegraphs %d" % max_active)
	assert_true(max_tokens <= 3, "tokens %d" % max_tokens)
	arena.free()

func test_form_switch_shard_counts() -> void:
	var expect := {Combat3DFormKit.Form.DUAL: [6, 6],
			Combat3DFormKit.Form.SWORD: [10, 2],
			Combat3DFormKit.Form.SCYTHE: [9, 3]}
	for form in expect:
		assert_eq(Combat3DFormKit.ALLOCATIONS[form], expect[form])
		assert_eq(Combat3DFormKit.allocation_sum(form), 12)
		assert_eq(Combat3DFormKit.SKILLS[form].size(), 3)
	var p := Combat3DPlayerProto.new()
	p.debug_unlock_all = true # QA: story gating tested separately
	add_child(p)
	p._build()
	# Cycle Dual->Sword->Scythe->Dual: 12 instances throughout,
	# cluster split matches allocation once assembled (0.25 s).
	for form in [Combat3DFormKit.Form.DUAL, Combat3DFormKit.Form.SWORD,
			Combat3DFormKit.Form.SCYTHE, Combat3DFormKit.Form.DUAL]:
		assert_true(p.set_form(form))
		for k in 20:
			p.tick(STEP)
		assert_eq(p.shards.shard_count(), 12)
		assert_eq(p.shards._mmi.multimesh.instance_count, 12)
		assert_true(p.shards.is_assembled())
		var pos := p.shards.shard_positions()
		assert_eq(pos.size(), 12)
		if form == Combat3DFormKit.Form.DUAL:
			for i in 6:
				assert_true(pos[i].x < 0.0 and pos[i + 6].x > 0.0)
		elif form == Combat3DFormKit.Form.SWORD:
			for i in 10: # blade line, forward -Z, monotonic
				assert_almost_eq(pos[i].x, 0.35, 0.001)
				if i > 0:
					assert_true(pos[i].z < pos[i - 1].z)
			for i in [10, 11]: # counterweight off the blade line
				assert_true(pos[i].x < 0.0)
		else: # scythe: 9 crescent (wide) + 3 inner counter-arc
			var wide := 0
			for i in 9:
				if absf(pos[i].x) > 0.5:
					wide += 1
			assert_true(wide >= 6, "crescent spread %d/9" % wide)
			for i in [9, 10, 11]:
				assert_true(absf(pos[i].x) <= 0.45)
	p.free()

func test_ultimate_self_damage_floor_1hp() -> void:
	var p := Combat3DPlayerProto.new()
	p.debug_unlock_all = true # QA: ult is Ch.8-gated in story
	add_child(p)
	p._build()
	p.hp = 5.0 # full cost 15 -> pays only down to floor
	assert_true(p.try_ultimate())
	assert_almost_eq(p.hp, 1.0, 0.001)
	p.ult_left = 0.0
	p.ult_cooldown_left = 0.0
	assert_false(p.try_ultimate()) # at 1 HP: refused, no death
	assert_almost_eq(p.hp, 1.0, 0.001)
	p.free()

func test_buffer_matrix_200ms() -> void:
	var b := Combat3DInputBuffer.new()
	for action in [&"attack", &"dash", &"form_switch", &"ultimate"]:
		b.push(action, 1000)
		assert_true(b.has(action, 1199))
		assert_true(b.consume(action, 1200)) # exactly 200 ms valid
		assert_false(b.consume(action, 1200)) # exactly once
		b.push(action, 1000)
		assert_false(b.consume(action, 1201)) # 201 ms expired
		assert_false(b.has(action, 1201))
	# Re-press refreshes the window; clear drops everything.
	b.push(&"attack", 1000)
	b.push(&"attack", 1150)
	assert_true(b.consume(&"attack", 1350))
	b.push(&"dash", 1000)
	b.clear()
	assert_false(b.has(&"dash", 1000))

func test_buffered_press_survives_until_legal_frame() -> void:
	# Dash pressed during dash cooldown must not be eaten: it fires
	# on the first legal frame inside 200 ms, expires after it.
	var p := Combat3DPlayerProto.new()
	add_child(p)
	p._build()
	p.dash_cooldown_left = 0.1
	p.buffer.push(&"dash", 1000)
	p.consume_buffered(1000, Vector3(0, 0, -1))
	assert_false(p.is_dashing())
	assert_true(p.buffer.has(&"dash", 1000), "press retained")
	p.dash_cooldown_left = 0.0
	p.consume_buffered(1150, Vector3(0, 0, -1))
	assert_true(p.is_dashing(), "fires when legal, 150 ms in")
	# Expired buffered ult never fires late.
	p.dash_left = 0.0
	p.buffer.push(&"ultimate", 2000)
	p.consume_buffered(2201, Vector3.ZERO)
	assert_false(p.ult_active())
	# Attack buffered during attack cooldown, via arena consumer.
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	arena.player.attack_cooldown_left = 0.1
	arena.player.buffer.push(&"attack", 3000)
	arena.consume_buffered(3000)
	assert_true(arena.player.buffer.has(&"attack", 3000))
	arena.player.attack_cooldown_left = 0.0
	arena.consume_buffered(3199)
	assert_true(arena.player.attack_cooldown_left > 0.0,
			"buffered attack executed")
	arena.free()
	p.free()

func test_cancel_matrix_spot_checks() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	var p := arena.player
	# Dash-cancel and form-switch during attack recovery: legal.
	assert_true(p.try_attack(arena.candidates()))
	assert_true(p.attack_cooldown_left > 0.0)
	assert_false(p.try_attack(arena.candidates())) # no self-cancel
	assert_true(p.try_dash(Vector3(0, 0, -1)), "dash-cancel")
	assert_true(p.cycle_form(), "form-switch cancel")
	assert_eq(p.form, Combat3DFormKit.Form.SWORD)
	# Enemy windup cancelled by poise break: marker+token freed,
	# no strike after the would-be fire time.
	var d := arena.dummies[0]
	d.position = p.position + Vector3(0, 0, -2.0)
	p.global_position = Vector3(0, 0.1, 0.5)
	p.iframe_left = 0.0
	arena._cooldowns[0] = 0.0
	arena.tick(STEP)
	assert_true(arena._telegraphs[0].active)
	assert_eq(arena.tokens_used(), 1)
	d._break_poise()
	arena.tick(STEP)
	assert_false(arena._telegraphs[0].active, "telegraph cancelled")
	assert_eq(arena.tokens_used(), 0)
	var hp := p.hp
	for k in 60:
		arena.tick(STEP)
	assert_almost_eq(p.hp, hp, 0.001, "cancelled strike never lands")
	arena.free()
