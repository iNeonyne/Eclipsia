extends AutoworkTest
## Chapter 1 residency/G6 2026-12-29: the S2 bound
## (Elyra 54 + cast 72 + overhead 37.47 = 163.47 MiB) was
## arithmetic only -- the shared adapter never configured a
## planner budget, so the planner defaulted to the 512 MiB
## D27 guide and non-pinned cast/Elyra groups could stay
## resident up to 512 MiB before eviction/deferral.
## Now the adapter defaults to PLANNER_BUDGET_RGBA_MIB
## (126 = 54+72; overhead reserved outside the planner).
## Streaming working-set budget, not a hard RAM cap:
## pinned displayed groups still load, flagged over_budget.
## Pure logic (no paths registered, no threaded loads);
## device VRAM/FPS NOT RUN.

const Planner := preload("res://scripts/world/cast_residency.gd")
const Adapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")


func test_planner_budget_const_is_elyra_plus_cast() -> void:
	assert_almost_eq(Planner.PLANNER_BUDGET_RGBA_MIB,
			Planner.ELYRA_CAP_RGBA_MIB
			+ Planner.CAST_CACHE_CAP_RGBA_MIB, 0.001)
	assert_almost_eq(Planner.PLANNER_BUDGET_RGBA_MIB
			+ Planner.OVERHEAD_RESERVE_RGBA_MIB,
			163.47, 0.001, "S2 bound unchanged")


func test_adapter_default_budget_is_enforced_not_guide() -> void:
	var a = Adapter.new()
	assert_almost_eq(a.planner.budget_mib, 126.0, 0.001,
			"adapter defaults to S2 planner budget")
	assert_true(a.planner.budget_mib < Planner.GUIDE_MIB,
			"not the 512 MiB guide default")
	Adapter.reset_shared()
	var shared = Adapter.shared()
	assert_almost_eq(shared.planner.budget_mib, 126.0, 0.001,
			"shared adapter enforces the same budget")
	Adapter.reset_shared()


func test_nonpinned_prefetch_bounded_at_126() -> void:
	var a = Adapter.new()
	# 10 cast attack groups x 21 MiB = 210 MiB wanted,
	# none pinned: resident must stay <= 126, rest defer
	# or evict -- never silently resident to the guide.
	var wanted: Array = []
	for i in range(10):
		wanted.append("cast:set%d:attack" % i)
	var plan: Dictionary = a.request(wanted, [])
	assert_true(a.planner.resident_effective_mib() <= 126.0,
			"non-pinned resident bounded at planner budget")
	assert_false(bool(plan["over_budget"]))
	assert_gt((plan["deferred"] as Array).size(), 0,
			"excess prefetch defers with a reason")
	# Elyra + cast together share the one budget.
	var plan2: Dictionary = a.request(
			["elyra:idle", "elyra:walk", "elyra:run",
			"elyra:ultimate"], [])
	assert_true(a.planner.resident_effective_mib() <= 126.0,
			"Elyra prefetch evicts/defers inside same budget")
	assert_false(bool(plan2["over_budget"]))


func test_pinned_displayed_still_loads_over_budget() -> void:
	var a = Adapter.new()
	# Fill with pinned displayed groups past 126: they must
	# load (invisible displayed state is a soft-lock) and
	# be flagged, not deferred.
	var wanted: Array = []
	for i in range(8):
		wanted.append("cast:set%d:attack" % i) # 8 x 21 = 168
	var plan: Dictionary = a.request(wanted, wanted)
	assert_eq(a.planner.resident_ids().size(), 8,
			"all pinned displayed groups resident")
	assert_true(bool(plan["over_budget"]),
			"pinned over-budget is flagged, not hidden")
	assert_eq((plan["deferred"] as Array).size(), 0)
