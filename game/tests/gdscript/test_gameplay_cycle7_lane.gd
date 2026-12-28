extends AutoworkTest
## Gameplay cycle7 lane (disjoint tests/docs only, no main edit):
## patch-state validation after the integrator landed cycle5
## (lane strike) + cycle9 (npc staging) into main_3d.gd while
## cycle6 (telegraph token budget) is still a pending patch.
## Pins: (1) the APPLIED Main3D._strike_contains matches arena
## decal geometry point-for-point (lane + circle, boundaries,
## degenerate dir, height ignored); (2) a windup snapshot taken
## before a boss phase swap still strikes as the drawn shape;
## (3) patch seams in main are never half-applied -- cycle5/9
## seams present, cycle6 either fully absent (pending) or fully
## present (integrator applied it), never a partial mix.
## Playbooks 07 combat, 17 enemy-ai, 40 testing. Proof + patch
## apply/reverse checks: docs/cycle7_gameplay_patch_validation.md.

const MAIN_SRC := "res://scripts/main_3d.gd"


func _strike(shape: String, radius: float, origin: Vector3,
		dir: Vector3) -> Dictionary:
	return {"shape": shape, "radius": radius, "origin": origin,
			"dir": dir, "damage": 10.0, "cooldown": 1.0,
			"telegraph": 0.7}


## Applied main hit test == arena decal, sampled grid, both lane
## users (rusher r=1.4, boss P2 r=2.8) and a circle user.
## Samples sit just inside/outside edges: exact-boundary points
## flip on float rounding through the decal transform (both
## implementations are <=-inclusive; verified cycle7, 22/378
## exact-edge samples disagreed by rounding alone).
func test_applied_strike_contains_matches_arena_decal() -> void:
	var enemy := Vector3(3, 0, -4)
	for radius in [1.4, 2.8]:
		for dir in [Vector3(0, 0, -1), Vector3(1, 0, 0),
				Vector3(0.6, 0, 0.8), Vector3(-0.28, 0, -0.96)]:
			var d: Vector3 = dir.normalized()
			var decal := Combat3DTelegraphDecal.new()
			add_child(decal)
			decal.global_position = enemy + d * radius * 0.8
			decal.start(radius, 0.7, "lane", d)
			var strike := _strike("lane", radius, enemy, d)
			var side := Vector3(-d.z, 0, d.x)
			for along_f in [-0.25, -0.19, 0.0, 0.9, 1.79, 1.85]:
				for side_f in [-0.5, -0.44, 0.0, 0.44, 0.5]:
					var pt: Vector3 = enemy \
							+ d * along_f * radius \
							+ side * side_f * radius
					assert_eq(
							Main3D._strike_contains(strike, pt),
							decal.contains(pt),
							"lane r=%.1f along=%.2f side=%.2f"
							% [radius, along_f, side_f])
			decal.queue_free()
	for radius in [1.2, 2.2, 3.0]:
		var decal := Combat3DTelegraphDecal.new()
		add_child(decal)
		decal.global_position = enemy
		decal.start(radius, 0.7, "circle", Vector3(0, 0, -1))
		var strike := _strike("circle", radius, enemy,
				Vector3(0, 0, -1))
		for dx_f in [-1.05, -0.99, -0.5, 0.0, 0.5, 0.99, 1.05]:
			for dz_f in [-1.05, -0.5, 0.0, 0.5, 1.05]:
				var pt: Vector3 = enemy \
						+ Vector3(dx_f, 0, dz_f) * float(radius)
				# Exact-boundary diagonal points can differ by
				# float rounding between the two length paths;
				# only compare clear in/out samples there.
				if absf(Vector2(dx_f, dz_f).length() - 1.0) < 0.01 \
						and dx_f != 0.0 and dz_f != 0.0:
					continue
				assert_eq(Main3D._strike_contains(strike, pt),
						decal.contains(pt),
						"circle r=%.1f dx=%.2f dz=%.2f"
						% [radius, dx_f, dz_f])
		decal.queue_free()


func test_strike_contains_edges() -> void:
	var origin := Vector3(1, 0, 2)
	# Height never decides: iso ground-plane test only.
	var lane := _strike("lane", 2.0, origin, Vector3(0, 0, -1))
	assert_true(Main3D._strike_contains(lane,
			origin + Vector3(0, 5, -3)))
	assert_false(Main3D._strike_contains(lane,
			origin + Vector3(1.5, 5, -3)))
	# Degenerate / vertical dir falls back to -Z, never NaN-empty.
	for bad_dir in [Vector3.ZERO, Vector3(0, 1, 0),
			Vector3(0.001, 0, 0)]:
		var s := _strike("lane", 2.0, origin, bad_dir)
		assert_true(Main3D._strike_contains(s,
				origin + Vector3(0, 0, -3)), str(bad_dir))
		assert_false(Main3D._strike_contains(s,
				origin + Vector3(0, 0, 3)), str(bad_dir))
	# Non-normalised dir is normalised, not a reach multiplier.
	var long_dir := _strike("lane", 2.0, origin, Vector3(0, 0, -9))
	assert_true(Main3D._strike_contains(long_dir,
			origin + Vector3(0, 0, -3.6)))
	assert_false(Main3D._strike_contains(long_dir,
			origin + Vector3(0, 0, -3.7)))
	# Empty/legacy snapshot: radius 0 circle at origin, no crash.
	assert_true(Main3D._strike_contains({}, Vector3.ZERO))
	assert_false(Main3D._strike_contains({}, Vector3(0.1, 0, 0)))
	# Unknown shape degrades to circle, never to lane.
	var odd := _strike("cone", 1.0, origin, Vector3(0, 0, -1))
	assert_true(Main3D._strike_contains(odd,
			origin + Vector3(0, 0, -0.9)))
	assert_false(Main3D._strike_contains(odd,
			origin + Vector3(0, 0, -1.5)))


## Snapshot semantics the cycle5 patch promises: params frozen at
## windup start; a boss P2->P3 swap afterwards cannot move or
## rescale the strike that was drawn as a lane.
func test_snapshot_survives_boss_phase_swap() -> void:
	var boss := Combat3DRemnantDummy.new()
	add_child(boss)
	boss.configure("boss")
	boss.phase = 2
	var p := boss.attack_params()
	var origin := Vector3(-2, 0, 1)
	var dir := Vector3(1, 0, 0)
	var snapshot := {"shape": String(p["shape"]),
			"radius": float(p["radius"]),
			"damage": float(p["damage"]),
			"cooldown": float(p["cooldown"]),
			"telegraph": float(p["telegraph"]),
			"origin": origin, "dir": dir}
	var down_lane := origin + Vector3(4.5, 0, 0) # > P3 circle 3.0
	var beside := origin + Vector3(1.5, 0, 1.6)
	assert_true(Main3D._strike_contains(snapshot, down_lane))
	assert_false(Main3D._strike_contains(snapshot, beside))
	boss.phase = 3 # swap after the marker spawned
	assert_eq(String(boss.attack_params()["shape"]), "circle")
	assert_eq(String(snapshot["shape"]), "lane",
			"snapshot is a copy, not a live view")
	assert_almost_eq(float(snapshot["radius"]), 2.8, 0.001)
	assert_true(Main3D._strike_contains(snapshot, down_lane),
			"drawn lane still strikes down-lane after swap")
	assert_false(Main3D._strike_contains(snapshot, beside))
	boss.queue_free()


## Patch seams are all-or-nothing. Cycle5 + cycle9 are applied
## (their seams must exist); cycle6 is pending at lane time but
## the integrator may land it any cycle, so accept exactly the
## two coherent states and fail on any partial application.
func test_patch_seams_never_half_applied() -> void:
	var src := FileAccess.get_file_as_string(MAIN_SRC)
	assert_false(src.is_empty(), "main source readable")
	# Cycle5 lane strike: applied.
	for seam in ["static func _strike_contains",
			"\"strike\": {}", "TelegraphMarker3D.Shape.LINE",
			"entry[\"strike\"] = {"]:
		assert_true(src.contains(seam), "cycle5 seam: " + seam)
	# Cycle9 npc staging: applied.
	for seam in ["var npc_staging: NpcStaging",
			"npc_staging = npcs",
			"set_talk_freeze(\"all\", true)",
			"set_talk_freeze(\"all\", false)"]:
		assert_true(src.contains(seam), "cycle9 seam: " + seam)
	# Cycle6 token budget: pending XOR applied, never partial.
	var seams := ["var _telegraph_grant_left",
			"active_tokens: int",
			"_telegraph_grant_left = Combat3DArena.GRANT_SPACING",
			"active_tokens + int(params2[\"token_cost\"])"]
	var present := 0
	for seam in seams:
		if src.contains(seam):
			present += 1
	assert_true(present == 0 or present == seams.size(),
			"cycle6 seams %d/%d: partial patch application"
			% [present, seams.size()])
	if present == 0:
		# Pending state must still be the old coherent gate.
		assert_true(src.contains("active_windups: int"))
		assert_true(src.contains(
				"active_windups < RegionAuthoring.MAX_TELEGRAPHS"))
