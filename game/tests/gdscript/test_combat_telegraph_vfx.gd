extends AutoworkTest
## Blazium Autowork tests — combat telegraph / shard VFX fairness contract.
## Maker D (tests/benchmark only; no production code changed by this file).
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript
##
## Contract under test (canon caps, design-specs.md / vfx-deep-merge.md):
## - <= 6 live enemies, <= 3 simultaneous telegraphs (Main token pool).
## - Telegraph windup floor 0.45 s in every phase; never below it.
## - Drawn shape = strike shape: one polygon is drawn and struck.
## - 12 discrete white shards per form, countable, with visible gaps.
## - Particle budget <=300 live normal / <=500 absolute / <=~100 per
##   emitter: NO registry or emitter API exists yet, so that test is
##   PENDING (see test_pending_* below) — it must not fake-pass.

const MainScript := preload("res://scripts/main.gd")

# --- Caps -------------------------------------------------------------------

func test_enemy_and_telegraph_caps_are_canon_values() -> void:
	assert_eq(MainScript.MAX_ENEMIES, 6)
	assert_eq(MainScript.MAX_SIMULTANEOUS_TELEGRAPHS, 3)

func test_telegraph_token_pool_refuses_fourth_and_release_frees() -> void:
	# Main is not added to the tree: _ready() (world build) must not run;
	# the token pool is plain state and is exercised read-only.
	var main: Node = MainScript.new()
	var holders: Array[Node] = []
	for i in 4:
		holders.append(Node.new())
	assert_true(main.try_acquire_telegraph(holders[0]))
	assert_true(main.try_acquire_telegraph(holders[1]))
	assert_true(main.try_acquire_telegraph(holders[2]))
	assert_eq(main.active_telegraph_count(), 3)
	# The 4th simultaneous telegraph is refused, not queued or stacked.
	assert_false(main.try_acquire_telegraph(holders[3]))
	assert_eq(main.active_telegraph_count(), 3)
	# Re-acquiring as an existing holder is idempotent (no extra slot).
	assert_true(main.try_acquire_telegraph(holders[0]))
	assert_eq(main.active_telegraph_count(), 3)
	# Releasing a non-holder is a no-op; releasing a holder frees a slot.
	main.release_telegraph(holders[3])
	assert_eq(main.active_telegraph_count(), 3)
	main.release_telegraph(holders[0])
	assert_eq(main.active_telegraph_count(), 2)
	assert_true(main.try_acquire_telegraph(holders[3]))
	assert_eq(main.active_telegraph_count(), 3)
	for h in holders:
		main.release_telegraph(h)
		h.free()
	assert_eq(main.active_telegraph_count(), 0)
	main.free()

# --- Windup floor -------------------------------------------------------------

func test_windup_floor_is_045_and_never_undercut() -> void:
	assert_almost_eq(CorruptedRemnant.MIN_WINDUP_TIME, 0.45, 0.001)
	assert_gt(CorruptedRemnant.WINDUP_TIME, CorruptedRemnant.MIN_WINDUP_TIME)
	var normal := CorruptedRemnant.new()
	assert_gt(normal.windup_time(), CorruptedRemnant.MIN_WINDUP_TIME)
	normal.free()
	var boss := CorruptedRemnant.new()
	boss.is_boss = true
	var previous := INF
	for p in [1, 2, 3]:
		boss.phase = p
		# Every phase at or above the floor; phases may only get faster
		# down TO the floor, never through it.
		assert_true(boss.windup_time() >= CorruptedRemnant.MIN_WINDUP_TIME)
		assert_true(boss.windup_time() <= previous)
		previous = boss.windup_time()
	boss.phase = 3
	assert_almost_eq(boss.windup_time(), 0.45, 0.001)
	boss.free()

# --- Drawn shape = strike shape ---------------------------------------------
# _make_attack_shape() is the single shape definition production draws
# (Polygon2D/Line2D in _show_telegraph) and strikes against
# (Geometry2D.is_point_in_polygon in _shape_contains). Main's greybox
# check already calls it the same way. A public accessor does not exist
# yet — see test_pending_public_strike_shape_accessor.

func test_circle_shape_boundary_is_exactly_telegraph_radius() -> void:
	var enemy := CorruptedRemnant.new()
	var shape := enemy._make_attack_shape(
		CorruptedRemnant.AttackKind.CIRCLE, Vector2.RIGHT)
	assert_eq(shape.size(), 48)
	for point in shape:
		assert_almost_eq(point.length(), CorruptedRemnant.TELEGRAPH_RADIUS, 0.01)
	var r := CorruptedRemnant.TELEGRAPH_RADIUS
	assert_true(Geometry2D.is_point_in_polygon(Vector2(r - 2.0, 0.0), shape))
	assert_false(Geometry2D.is_point_in_polygon(Vector2(r + 2.0, 0.0), shape))
	assert_true(Geometry2D.is_point_in_polygon(Vector2.ZERO, shape))
	enemy.free()

func test_sector_shape_matches_drawn_cone() -> void:
	var enemy := CorruptedRemnant.new()
	for dir in [Vector2.RIGHT, Vector2.DOWN, Vector2(-1.0, -1.0).normalized()]:
		var shape := enemy._make_attack_shape(
			CorruptedRemnant.AttackKind.SECTOR, dir)
		# Inside: along facing, inside radius and half-angle.
		assert_true(Geometry2D.is_point_in_polygon(dir * 100.0, shape))
		assert_true(Geometry2D.is_point_in_polygon(
			dir.rotated(CorruptedRemnant.SECTOR_HALF_ANGLE - 0.05) * 100.0, shape))
		# Outside: behind, beyond radius, beyond half-angle. No hidden reach.
		assert_false(Geometry2D.is_point_in_polygon(-dir * 100.0, shape))
		assert_false(Geometry2D.is_point_in_polygon(
			dir * (CorruptedRemnant.SECTOR_RADIUS + 2.0), shape))
		assert_false(Geometry2D.is_point_in_polygon(
			dir.rotated(CorruptedRemnant.SECTOR_HALF_ANGLE + 0.05) * 100.0, shape))
		# Every drawn vertex lies on/inside the stated sector radius.
		for point in shape:
			assert_true(point.length() <= CorruptedRemnant.SECTOR_RADIUS + 0.01)
	enemy.free()

func test_fissure_shape_matches_drawn_lane() -> void:
	var enemy := CorruptedRemnant.new()
	var dir := Vector2.RIGHT
	var shape := enemy._make_attack_shape(
		CorruptedRemnant.AttackKind.FISSURE, dir)
	var side := dir.rotated(PI * 0.5)
	assert_true(Geometry2D.is_point_in_polygon(dir * 100.0, shape))
	assert_true(Geometry2D.is_point_in_polygon(
		dir * (CorruptedRemnant.FISSURE_LENGTH + 10.0), shape)) # pointed tip
	assert_false(Geometry2D.is_point_in_polygon(
		dir * (CorruptedRemnant.FISSURE_LENGTH + 40.0), shape))
	assert_false(Geometry2D.is_point_in_polygon(
		dir * 100.0 + side * (CorruptedRemnant.FISSURE_HALF_WIDTH + 10.0), shape))
	assert_false(Geometry2D.is_point_in_polygon(-dir * 20.0, shape))
	enemy.free()

func test_drawn_polygon_is_the_strike_polygon() -> void:
	# In-tree so _ready() builds the telegraph Polygon2D/Line2D children,
	# then the public start_telegraph() shows the shape. The drawn fill
	# must equal the shape the strike tests against, point for point.
	var enemy := CorruptedRemnant.new()
	# AutoworkTest itself is not in the tree, so attach to the root or
	# _ready() never builds the telegraph nodes.
	var root := (Engine.get_main_loop() as SceneTree).root
	root.add_child(enemy)
	assert_true(enemy.start_telegraph())
	assert_eq(enemy.state, CorruptedRemnant.State.WINDUP)
	var fill: Polygon2D = null
	var outline: Line2D = null
	for child in enemy.get_children():
		if child is Polygon2D and (child as Polygon2D).visible:
			fill = child
		if child is Line2D and (child as Line2D).visible \
				and (child as Line2D).width > 2.5:
			outline = child
	assert_true(fill != null)
	assert_true(outline != null)
	if fill != null:
		assert_eq(fill.polygon, enemy._current_shape)
		# Telegraph sits below y-sorted actors (above ground only).
		assert_eq(fill.z_index, -1)
	if outline != null and fill != null:
		# Outline is the same polygon, closed back to its first point.
		assert_eq(outline.points.size(), fill.polygon.size() + 1)
		assert_eq(outline.points[0], fill.polygon[0])
		assert_eq(outline.points[outline.points.size() - 1], fill.polygon[0])
	root.remove_child(enemy)
	enemy.free()

# --- Shard counts / gaps ------------------------------------------------------

func test_every_form_layout_has_twelve_discrete_shards() -> void:
	assert_eq(ShardForms.SHARD_COUNT, 12)
	var sf := ShardForms.new()
	for form in [ShardForms.Form.DUAL, ShardForms.Form.SWORD,
			ShardForms.Form.SCYTHE]:
		sf.current_form = form
		for facing in [Vector2.RIGHT, Vector2.DOWN,
				Vector2(-1.0, 1.0).normalized()]:
			sf.facing = facing
			var positions := sf.shard_positions()
			assert_eq(positions.size(), ShardForms.SHARD_COUNT)
			# Discrete, never a solid blade: no two shard centres coincide
			# or sit closer than a shard length (9.5-11 px in _draw), so a
			# still frame shows separated, countable segments (§32).
			for i in positions.size():
				for j in range(i + 1, positions.size()):
					assert_gt(positions[i].distance_to(positions[j]), 4.0)
	sf.free()

func test_shard_count_holds_during_morph_and_ultimate() -> void:
	var sf := ShardForms.new()
	sf.debug_unlock_all = true
	assert_true(sf.try_switch()) # DUAL -> SWORD, morph starts
	assert_true(sf.is_morphing())
	assert_eq(sf.shard_positions().size(), ShardForms.SHARD_COUNT)
	sf.tick(ShardForms.MORPH_TIME * 0.5)
	assert_eq(sf.shard_positions().size(), ShardForms.SHARD_COUNT)
	sf.tick(ShardForms.MORPH_TIME)
	assert_false(sf.is_morphing())
	assert_eq(sf.shard_positions().size(), ShardForms.SHARD_COUNT)
	sf.free()

# --- Pending: APIs that do not exist yet --------------------------------------
# These do NOT assert the budget/contract itself. Each fails the moment
# the named API appears, forcing it to be replaced by a real falsifiable
# test instead of silently staying pending. Until then they print
# PENDING so the gap is visible in every run.

func test_pending_particle_budget_registry_api_absent() -> void:
	# Canonical cap: <=300 live normal, <=500 absolute worst case,
	# <=~100/emitter (performance-and-packages.md). Production currently
	# has no GPUParticles2D/CPUParticles2D emitters and no effect
	# registry / budget constant to assert against (vfx-deep-merge.md
	# requires a registry row per effect). When either lands, replace
	# this with: sum of worst-case emitter amounts <= 300 (500 with
	# ult/boss peak) and each emitter amount <= 100.
	var found := false
	for script in [MainScript, CorruptedRemnant, ShardForms]:
		var constants: Dictionary = (script as Script).get_script_constant_map()
		for key in constants:
			if "PARTICLE" in String(key) or "EMITTER" in String(key):
				found = true
	if not found:
		print("PENDING particle budget: no registry/emitter API yet; ",
			"cap 300/500/100-per-emitter is untestable, not passed.")
	assert_false(found)

func test_public_strike_shape_accessor_matches_drawn() -> void:
	var enemy := CorruptedRemnant.new()
	assert_true(enemy.current_telegraph_shape().is_empty())
	assert_true(enemy.start_telegraph()) ## Pre-tree spawn must not crash.
	var shape := enemy.current_telegraph_shape()
	assert_eq(shape.size(), 48)
	assert_eq(shape, enemy._current_shape)
	# Strike query uses that same drawn polygon: inside hits, outside misses.
	var r := CorruptedRemnant.TELEGRAPH_RADIUS
	assert_true(enemy.telegraph_contains(enemy.global_position + Vector2(r - 2.0, 0.0)))
	assert_false(enemy.telegraph_contains(enemy.global_position + Vector2(r + 2.0, 0.0)))
	enemy.free()

func test_reusable_telegraph_floor_lock_and_drawn_equals_strike() -> void:
	var t := Telegraph.new()
	# Windup below the floor is clamped up to 0.45 s; tracking lock
	# fraction is clamped so the locked shape shows >= half the windup.
	assert_true(t.configure_circle(Vector2.ZERO, 80.0, 0.1, null, 10.0, &"", 0.95))
	assert_almost_eq(t.duration, 0.45, 0.001)
	assert_true(t.lock_fraction <= Telegraph.MAX_LOCK_FRACTION)
	# Drawn polygons are the strike polygons.
	assert_false(t.strike_polygons().is_empty())
	assert_true(t.contains_local_point(Vector2(78.0, 0.0)))
	assert_false(t.contains_local_point(Vector2(84.0, 0.0)))
	# Cancelled telegraph can never damage.
	assert_true(t.cancel(true))
	assert_false(t.contains_local_point(Vector2.ZERO))
	t.free()

func test_telegraph_manager_caps_and_null_source_cancel() -> void:
	var manager := TelegraphManager.new()
	for i in 3:
		assert_true(manager.spawn_circle(Vector2.ZERO, 50.0, 0.1) != null)
	assert_eq(manager.active_telegraph_count(), 3)
	# 4th refused by the ≤3 cap, never queued.
	assert_true(manager.spawn_circle(Vector2.ZERO, 50.0, 0.6) == null)
	# Null source cancels nothing (ownerless shapes are not "owned").
	assert_eq(manager.cancel_all_for_source(null), 0)
	assert_eq(manager.active_telegraph_count(), 3)
	# Enemy cap ≤6.
	var enemies: Array[Node] = []
	for i in 7:
		enemies.append(Node.new())
	for i in 6:
		assert_true(manager.register_enemy(enemies[i]))
	assert_false(manager.register_enemy(enemies[6]))
	assert_eq(manager.live_enemy_count(), 6)
	for e in enemies:
		e.free()
	manager.free()

func test_telegraph_rejects_nonfinite_geometry() -> void:
	var t := Telegraph.new()
	assert_false(t.configure_circle(Vector2.ZERO, INF, 0.6))
	assert_false(t.configure_circle(Vector2.ZERO, 50.0, INF))
	assert_false(t.configure_circle(Vector2(NAN, 0.0), 50.0, 0.6))
	assert_false(t.is_active())
	# A valid configure after refusals still works, floor clamped.
	assert_true(t.configure_circle(Vector2.ZERO, 50.0, 0.1))
	assert_almost_eq(t.duration, 0.45, 0.001)
	t.free()

func test_remnant_strike_uses_drawn_transform_and_lifecycle() -> void:
	var enemy := CorruptedRemnant.new()
	enemy.position = Vector2(100.0, 0.0)
	assert_true(enemy.start_telegraph())
	# Swap in a sector shape and rotate the node: the drawn polygon
	# rotates with it, so the strike test must too (to_local).
	enemy._current_shape = enemy._make_attack_shape(
		CorruptedRemnant.AttackKind.SECTOR, Vector2.RIGHT)
	enemy.rotation = PI * 0.5
	assert_true(enemy.telegraph_contains(Vector2(100.0, 100.0)))
	assert_false(enemy.telegraph_contains(Vector2(200.0, 0.0)))
	enemy.rotation = 0.0
	# Negative/NaN damage never heals; hold_recovery never resurrects.
	var hp_before := enemy.hp
	assert_false(enemy.take_damage(-50.0))
	assert_false(enemy.take_damage(NAN))
	assert_almost_eq(enemy.hp, hp_before, 0.001)
	assert_true(enemy.take_damage(10000.0))
	assert_eq(enemy.state, CorruptedRemnant.State.DEAD)
	enemy.hold_recovery(1.0)
	assert_eq(enemy.state, CorruptedRemnant.State.DEAD)
	enemy.free()

func test_boss_phases_66_33_cancel_telegraph() -> void:
	var boss := CorruptedRemnant.new()
	boss.is_boss = true
	boss.max_hp = CorruptedRemnant.BOSS_MAX_HP
	boss.hp = boss.max_hp
	assert_true(boss.start_telegraph())
	# Cross 66%: phase 2, live telegraph cancelled, roar recovery.
	boss.take_damage(boss.max_hp * 0.34)
	assert_eq(boss.phase, 2)
	assert_eq(boss.state, CorruptedRemnant.State.RECOVERY)
	assert_true(boss.current_telegraph_shape().is_empty())
	# Cross 33%: phase 3, windup exactly on the 0.45 s floor.
	boss.take_damage(boss.max_hp * 0.34)
	assert_eq(boss.phase, 3)
	assert_almost_eq(boss.windup_time(), 0.45, 0.001)
	boss.free()

func test_telegraph_rejects_nan_direction_half_angle_and_damage() -> void:
	# QC: NaN slips past <= / length checks, so each must be refused
	# explicitly and leave the telegraph idle (never drawn, never struck).
	var t := Telegraph.new()
	assert_false(t.configure_cone(Vector2.ZERO, Vector2(NAN, 0.0),
			100.0, 0.5, 0.6))
	assert_false(t.configure_cone(Vector2.ZERO, Vector2(0.0, INF),
			100.0, 0.5, 0.6))
	assert_false(t.configure_cone(Vector2.ZERO, Vector2.RIGHT,
			100.0, NAN, 0.6))
	assert_false(t.configure_cone(Vector2.ZERO, Vector2.RIGHT,
			100.0, INF, 0.6))
	assert_false(t.configure_line(Vector2.ZERO, Vector2(NAN, NAN),
			100.0, 20.0, 0.6))
	assert_false(t.configure_line(Vector2.ZERO, Vector2(INF, 0.0),
			100.0, 20.0, 0.6))
	# NaN/INF damage payload must not reach the strike handler.
	assert_false(t.configure_circle(Vector2.ZERO, 50.0, 0.6, null, NAN))
	assert_false(t.configure_circle(Vector2.ZERO, 50.0, 0.6, null, INF))
	assert_false(t.configure_cone(Vector2.ZERO, Vector2.RIGHT,
			100.0, 0.5, 0.6, null, NAN))
	assert_false(t.is_active())
	# Valid configure still works after the refusals.
	assert_true(t.configure_cone(Vector2.ZERO, Vector2.RIGHT,
			100.0, 0.5, 0.6, null, 10.0))
	assert_true(t.is_active())
	t.free()

func test_telegraph_advance_nan_does_not_wedge_clock() -> void:
	var t := Telegraph.new()
	assert_true(t.configure_circle(Vector2.ZERO, 50.0, 0.6))
	t.advance(NAN)
	t.advance(INF)
	assert_almost_eq(t.elapsed, 0.0, 0.001)
	assert_true(t.is_active())
	t.advance(0.6)
	assert_eq(t.state, Telegraph.State.DONE)
	t.free()

func test_director_rejects_nan_polygon_and_nan_tick_unwedges() -> void:
	var director := TelegraphDirector.new()
	var owner := Node2D.new()
	director.register_enemy(owner)
	var nan_polygon := PackedVector2Array(
			[Vector2.ZERO, Vector2(NAN, 0.0), Vector2(0.0, 50.0)])
	assert_true(director.start_telegraph(owner, nan_polygon, 0.6).is_empty())
	var inf_polygon := PackedVector2Array(
			[Vector2.ZERO, Vector2(INF, 0.0), Vector2(0.0, 50.0)])
	assert_true(director.start_telegraph(owner, inf_polygon, 0.6).is_empty())
	assert_eq(director.active_telegraph_count(), 0) ## No cap slot consumed.
	# Shape builders / strike test refuse non-finite input too.
	assert_true(TelegraphDirector.sector_polygon(
			Vector2.ZERO, Vector2(NAN, 0.0), 100.0, 90.0).is_empty())
	assert_true(TelegraphDirector.circle_polygon(
			Vector2(NAN, 0.0), 100.0).is_empty())
	var polygon := TelegraphDirector.circle_polygon(Vector2.ZERO, 50.0)
	assert_false(TelegraphDirector.shape_contains(polygon, Vector2(NAN, 0.0)))
	assert_false(TelegraphDirector.shape_contains(nan_polygon, Vector2.ZERO))
	# tick(NAN/INF) must not poison "left" and wedge the cap slot:
	# the telegraph stays live, then a real tick still resolves it.
	assert_false(director.start_telegraph(owner, polygon, 0.45).is_empty())
	assert_eq(director.active_telegraph_count(), 1)
	assert_true(director.tick(NAN).is_empty())
	assert_true(director.tick(INF).is_empty())
	assert_eq(director.active_telegraph_count(), 1)
	assert_eq(director.tick(0.5).size(), 1)
	assert_eq(director.active_telegraph_count(), 0)
	director.free()
	owner.free()

func test_briarford_strike_matches_drawn_ellipse_arc() -> void:
	# Drawn arc: ellipse sector (cos a * r, sin a * r * 0.62),
	# a in facing +/- arc/2. Strike must be that shape exactly:
	# no radius+24 reach, no distance<52 angle bypass.
	var r := BriarfordCastCombat.ATTACK_RADIUS
	var arc := BriarfordCastCombat.ATTACK_ARC
	var squash := BriarfordCastCombat.ARC_Y_SQUASH
	assert_almost_eq(squash, 0.62, 0.001)
	# Exact radius along facing: boundary hits, 1 px beyond misses
	# (the old radius+24 check hit at r+24).
	assert_true(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(r, 0.0), r, arc))
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(r + 1.0, 0.0), r, arc))
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(r + 24.0, 0.0), r, arc))
	# Ellipse squash: straight down the drawn reach is r*0.62, so a
	# target 100 px below (geometric distance < r) is outside the arc.
	assert_true(BriarfordCastCombat.strike_contains(
			Vector2.DOWN, Vector2(0.0, r * squash), r, arc))
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.DOWN, Vector2(0.0, 100.0), r, arc))
	# Angle in ellipse space: parametric 50 deg is inside the 56 deg
	# half-arc; parametric 60 deg is outside even though its geometric
	# angle (~47 deg, what the old check used) is inside.
	var inside := Vector2(cos(deg_to_rad(50.0)) * 100.0,
			sin(deg_to_rad(50.0)) * 100.0 * squash)
	assert_true(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, inside, r, arc))
	var outside := Vector2(cos(deg_to_rad(60.0)) * 100.0,
			sin(deg_to_rad(60.0)) * 100.0 * squash)
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, outside, r, arc))
	# No close-range bypass: point-blank behind / beside still misses.
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(-10.0, 0.0), r, arc))
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(0.0, -10.0), r, arc))
	assert_true(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2.ZERO, r, arc)) ## Apex vertex.
	# Non-finite input never hits.
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2(NAN, 0.0), Vector2(10.0, 0.0), r, arc))
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(NAN, 0.0), r, arc))
	assert_false(BriarfordCastCombat.strike_contains(
			Vector2.RIGHT, Vector2(10.0, 0.0), NAN, arc))
