extends AutoworkTest
## Chapter 1 residency 2026-12-29: planner LRU bookkeeping must
## stay bounded by the resident set. Before the fix, every
## deferred/unknown/evicted group id kept a _last_used entry
## for the whole session, and duplicate wanted ids deferred
## twice. Pure logic; device VRAM NOT RUN.

const Planner := preload("res://scripts/world/cast_residency.gd")


func test_deferred_and_unknown_ids_leave_no_lru_bookkeeping() -> void:
	var p := Planner.new()
	p.configure(12.0, 1.0) # room for exactly one idle page
	var plan := p.request(
			["cast:a:idle", "cast:b:idle", "cast:c:attack",
			"bogus", "cast::idle", 42, null],
			["cast:a:idle"])
	assert_true(p.is_resident("cast:a:idle"))
	assert_gt((plan["deferred"] as Array).size(), 0,
			"excess/unknown still defer with reasons")
	assert_eq(p._last_used.size(), 1,
			"only the resident group keeps an LRU entry")
	assert_true(p._last_used.has("cast:a:idle"))


func test_varied_deferred_ids_do_not_grow_bookkeeping() -> void:
	var p := Planner.new()
	p.configure(12.0, 1.0)
	p.request(["cast:a:idle"], ["cast:a:idle"])
	for i in range(50):
		p.request(["cast:a:idle", "cast:x%d:attack" % i,
				"unknown_%d" % i], ["cast:a:idle"])
	assert_eq(p._last_used.size(), 1,
			"50 varied deferred/unknown ids add no entries")
	assert_eq(p.resident_ids().size(), 1)


func test_evicted_group_lru_entry_pruned_and_lru_still_works() -> void:
	var p := Planner.new()
	p.configure(36.0, 1.0)
	p.request(["cast:a:idle", "cast:b:idle", "cast:c:idle"], [])
	p.request(["cast:a:idle"], []) # touch a; b becomes LRU
	var plan := p.request(["cast:d:idle"], [])
	assert_eq((plan["evict"] as Array).size(), 1)
	assert_false(p.is_resident("cast:b:idle"), "LRU victim evicted")
	assert_false(p._last_used.has("cast:b:idle"),
			"evicted group keeps no LRU entry")
	assert_eq(p._last_used.size(), p.resident_ids().size(),
			"bookkeeping == resident set")


func test_duplicate_wanted_ids_defer_once() -> void:
	var p := Planner.new()
	p.configure(12.0, 1.0)
	var plan := p.request(
			["cast:a:idle", "cast:a:idle", "bogus", "bogus",
			42, 42, &"cast:a:idle"],
			["cast:a:idle", "cast:a:idle"])
	var deferred: Array = plan["deferred"]
	assert_eq(deferred.size(), 2,
			"one unknown_group per distinct invalid id")
	assert_eq((plan["load"] as Array).size(), 1,
			"resident group loads once")
	assert_eq(p._last_used.size(), 1)
