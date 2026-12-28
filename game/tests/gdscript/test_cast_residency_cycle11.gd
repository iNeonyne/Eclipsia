extends AutoworkTest
## Cycle11 maker test: per-state cast residency planner
## (scripts/world/cast_residency.gd). Pure logic, no art loads;
## group MiB verified against real pages by
## tools/cast_residency_model.py. Device VRAM NOT RUN.

const Planner := preload("res://scripts/world/cast_residency.gd")


func test_group_costs_match_page_math() -> void:
	assert_eq(Planner.group_rgba_mib("cast:alba:idle"), 12.0)
	assert_eq(Planner.group_rgba_mib("cast:alba:talk"), 18.0)
	assert_eq(Planner.group_rgba_mib(
			"cast:remnant_soldier:attack"), 21.0)
	assert_eq(Planner.group_rgba_mib("elyra:ultimate"), 18.0)
	assert_eq(Planner.group_rgba_mib("page:full8dir:x"), 72.0)
	assert_eq(Planner.group_rgba_mib("cast:alba:bogus"), -1.0)
	assert_eq(Planner.group_rgba_mib("bogus"), -1.0)
	# Per-state split sums to the whole page it replaces.
	var full := 0.0
	for state in ["idle", "walk", "attack", "hurt", "death"]:
		full += Planner.group_rgba_mib("cast:x:" + state)
	assert_eq(full, 72.0, "5-state split == 4096x4608 page")
	var named := Planner.group_rgba_mib("cast:x:idle") \
			+ Planner.group_rgba_mib("cast:x:talk")
	assert_eq(named, 30.0, "idle+talk split == 2048x3840 page")


func test_lossless_combat_working_set_defers_over_hard() -> void:
	# Lossless, explicit 80 MiB cap (mechanics test;
	# D27 guide is ~512, see cycle12 bound test). Elyra loco+attack pinned
	# (48) leaves 32: one enemy idle+walk (30) fits, the second
	# type's walk defers instead of silently exceeding cap.
	var p := Planner.new()
	p.configure(80.0, 1.0)
	var plan := p.request(
			["elyra:idle", "elyra:walk", "elyra:run",
			"elyra:attack", "cast:remnant_soldier:idle",
			"cast:remnant_soldier:walk",
			"cast:husk_runner:idle", "cast:husk_runner:walk"],
			["elyra:attack", "cast:remnant_soldier:idle"])
	assert_true(p.resident_effective_mib() <= 80.0,
			"resident %.2f <= explicit cap" % p.resident_effective_mib())
	assert_true(not plan["over_budget"])
	assert_gt((plan["deferred"] as Array).size(), 0,
			"excess defers with reason, not dropped")
	assert_eq(plan["deferred"][0]["reason"],
			"over_budget_no_evictable")


func test_astc4_same_working_set_fits_target() -> void:
	# Same request at ASTC4/ETC2 divisor 4, explicit 64 MiB
	# cap (mechanics test; D27 guide is ~512): S2 set fits.
	var p := Planner.new()
	p.configure(64.0, 4.0)
	var wanted: Array = ["elyra:idle", "elyra:walk", "elyra:run",
			"elyra:ultimate"]
	for set_id in ["remnant_soldier", "husk_runner"]:
		for state in ["idle", "walk", "attack", "hurt", "death"]:
			wanted.append("cast:" + set_id + ":" + state)
	var plan := p.request(wanted, ["elyra:ultimate"])
	# Elyra cap 54 + two full enemy sets 144 = 198 RGBA = 49.5
	# effective, under the explicit cap before eviction.
	assert_eq((plan["deferred"] as Array).size(), 0)
	assert_true(absf(p.resident_effective_mib() - 49.5) < 0.01,
			"effective %.2f" % p.resident_effective_mib())


func test_pinned_never_evicted_and_overflow_flagged() -> void:
	var p := Planner.new()
	p.configure(30.0, 1.0)
	p.request(["cast:a:idle", "cast:b:idle"], ["cast:a:idle"])
	# New pinned attack (21) + pinned idle (12) = 33 > 30:
	# pinned loads anyway (displayed state), flagged, and the
	# unpinned b:idle is the eviction victim.
	var plan := p.request(["cast:a:idle", "cast:a:attack"],
			["cast:a:idle", "cast:a:attack"])
	assert_true(p.is_resident("cast:a:idle"))
	assert_true(p.is_resident("cast:a:attack"))
	assert_true(not p.is_resident("cast:b:idle"))
	assert_true(plan["over_budget"], "pinned overflow is flagged")


func test_lru_eviction_and_release() -> void:
	var p := Planner.new()
	p.configure(36.0, 1.0)
	p.request(["cast:a:idle", "cast:b:idle", "cast:c:idle"], [])
	# Touch a (recent), then request d: b is LRU victim.
	p.request(["cast:a:idle"], [])
	var plan := p.request(["cast:d:idle"], [])
	assert_true(p.is_resident("cast:a:idle"))
	assert_true(p.is_resident("cast:d:idle"))
	assert_true(not p.is_resident("cast:b:idle"),
			"LRU victim evicted")
	assert_eq((plan["evict"] as Array).size(), 1)
	var freed := p.release(["cast:a:idle", "cast:zz:idle"])
	assert_eq(freed.size(), 1, "release reports only resident")
	assert_true(p.resident_effective_mib() <= 36.0)


func test_configure_clamps() -> void:
	var p := Planner.new()
	var notes := p.configure(999.0, 999.0)
	assert_eq(p.budget_mib, Planner.HARD_MIB)
	assert_eq(p.compression_divisor, Planner.MAX_DIVISOR)
	assert_gt(notes.size(), 0)
	p.configure(NAN, NAN)
	assert_eq(p.budget_mib, Planner.HARD_MIB,
			"NaN budget rejected, kept")
