extends AutoworkTest
## Non-art perf/residency audit 2026-12-29: chunk-streaming guard
## residuals (neighbours cast, register field types, in-flight byte
## projection, non-finite focus, cache-cap shrink) + cast residency
## invalid-id handling. Headless logic only; device NOT RUN.

const Planner := preload("res://scripts/world/cast_residency.gd")
const Adapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
const SCENE := "res://scenes/greybox_ch3.tscn"


func _def(id: String, extra: Dictionary = {}) -> Dictionary:
	var d := {"id": id, "scene_path": SCENE,
			"bounds": Rect2(0, 0, 64, 64)}
	d.merge(extra, true)
	return d


func test_neighbours_non_array_rejected_not_crash() -> void:
	var chunks := ChunkStreaming.new()
	for bad: Variant in ["chunk_b", 42, {"chunk_b": true}, null]:
		var r := chunks.register(_def("a", {"neighbours": bad}))
		assert_false(bool(r["ok"]),
				"non-Array neighbours rejected: " + str(bad))
	assert_eq(chunks.stats()["chunks"], 0, "nothing half-registered")


func test_neighbours_entries_validated_and_deduped() -> void:
	var chunks := ChunkStreaming.new()
	assert_false(bool(chunks.register(_def("a",
			{"neighbours": [42]}))["ok"]), "non-string neighbour")
	assert_false(bool(chunks.register(_def("a",
			{"neighbours": [""]}))["ok"]), "empty neighbour")
	assert_false(bool(chunks.register(_def("a",
			{"neighbours": ["a"]}))["ok"]), "self neighbour")
	assert_true(bool(chunks.register(_def("a",
			{"neighbours": ["b", "b", &"c"]}))["ok"]),
			"forward refs + StringName accepted")
	var stored: Array = chunks._chunks["a"]["neighbours"]
	assert_eq(stored.size(), 2, "duplicates deduped")
	# PackedStringArray is the other authored spelling.
	assert_true(bool(chunks.register(_def("b",
			{"neighbours": PackedStringArray(["a"])}))["ok"]))
	var errors := chunks.validate_manifest()
	assert_eq(errors.size(), 1, "only unknown c reported")
	assert_true(errors[0].contains("unknown neighbour c"))


func test_register_field_types_not_coerced() -> void:
	var chunks := ChunkStreaming.new()
	assert_false(bool(chunks.register(_def("a",
			{"id": 123}))["ok"]), "int id not coerced to \"123\"")
	assert_false(bool(chunks.register({"id": "a",
			"scene_path": 42,
			"bounds": Rect2(0, 0, 64, 64)})["ok"]))
	assert_false(bool(chunks.register(_def("a",
			{"proxy_path": 42}))["ok"]))
	assert_false(bool(chunks.register(_def("a",
			{"auto": "false"}))["ok"]),
			"bool(\"false\") must not silently mean auto=true")
	assert_true(bool(chunks.register(_def("a",
			{"auto": false}))["ok"]))


func test_inflight_bytes_count_against_byte_budget() -> void:
	var chunks := ChunkStreaming.new()
	chunks.configure({"max_resident_bytes": 10 * 1024 * 1024,
			"max_loads_per_tick": 1})
	var cost := 6 * 1024 * 1024
	chunks.register(_def("a", {"cost_bytes": cost}))
	chunks.register(_def("b", {"cost_bytes": cost,
			"bounds": Rect2(64, 0, 64, 64)}))
	var focus := Vector3(32, 0, 32) # inside a; b 32 m away, wanted
	var plan1 := chunks.update(focus)
	assert_eq((plan1["load"] as Array).size(), 1, "one load tick 1")
	assert_eq(chunks.inflight_bytes(), cost, "queued cost committed")
	# Tick 2: a still QUEUED (adapter has not reported). b must
	# defer on byte_budget: 6 MiB in flight + 6 MiB > 10 MiB cap.
	# Before the fix projected was resident-only (0) and b queued.
	var plan2 := chunks.update(focus)
	assert_eq((plan2["load"] as Array).size(), 0,
			"second load deferred while first in flight")
	var reasons: Array = []
	for d: Dictionary in plan2["deferred"]:
		reasons.append(String(d["reason"]))
	assert_true("byte_budget" in reasons, "named byte_budget defer")
	assert_eq(chunks.stats()["inflight_bytes"], cost)


func test_nonfinite_focus_fails_safe() -> void:
	var chunks := ChunkStreaming.default_west()
	var tick_before: int = chunks.stats()["tick"]
	var plan := chunks.update(Vector3(NAN, 0, 0))
	assert_eq((plan["load"] as Array).size(), 0)
	assert_eq((plan["unload"] as Array).size(), 0)
	assert_eq(chunks.stats()["tick"], tick_before,
			"tick not advanced on non-finite focus")
	assert_eq(String(plan["deferred"][0]["reason"]),
			"nonfinite_focus")


func test_cache_cap_shrink_trims_immediately() -> void:
	var chunks := ChunkStreaming.new()
	chunks.register(_def("a"))
	chunks.request_load("a")
	chunks.begin_load("a")
	chunks.complete_load("a")
	chunks.begin_unload("a")
	chunks.complete_unload("a")
	assert_eq(chunks.state_of("a"), ChunkStreaming.CACHED)
	assert_true(chunks.cached_bytes() > 0, "cached footprint visible")
	chunks.configure({"cache_cap": 0})
	assert_eq(chunks.state_of("a"), ChunkStreaming.UNLOADED,
			"shrunken cache cap evicts now, not next entry")
	assert_eq(chunks.cached_bytes(), 0)


func test_cast_planner_invalid_ids_defer_not_crash() -> void:
	var planner = Planner.new()
	planner.configure(80.0, 1.0)
	var plan: Dictionary = planner.request(
			[[1, 2], {"x": 1}, 42, "cast:x:idle"],
			[[1], "cast:x:idle"])
	assert_true("cast:x:idle" in plan["load"],
			"valid pinned group still loads")
	var unknown := 0
	for d: Dictionary in plan["deferred"]:
		if String(d["reason"]) == "unknown_group":
			unknown += 1
	# Invalid entries have no group id (_gid == ""), so they
	# collapse to a single unknown_group deferral (dedupe in
	# request()); they cannot be deferred "by name" distinctly.
	assert_eq(unknown, 1, "invalid ids collapse to one deferral")
	assert_eq(planner.release([[1], 42]).size(), 0)
	assert_eq(Planner.group_rgba_mib("cast::idle"), -1.0,
			"empty set id is not a group")
	assert_eq(Planner.group_rgba_mib("page:cast8dir:"), -1.0)
	var verdict: Dictionary = Planner.validate_encounter(
			[[1], "a", "b", "c", "d"])
	assert_eq((verdict["distinct"] as Array).size(), 4,
			"invalid archetype ignored, cap still enforced")
	assert_false(bool(verdict["ok"]))


func test_cast_adapter_invalid_inputs_guarded() -> void:
	var a = Adapter.new()
	a.enabled = true
	a.configure(80.0, 1.0)
	assert_false(a.register_group("cast:x:idle", "not_res_path"),
			"non-res:// path refused")
	var plan: Dictionary = a.request(
			[[1], "cast:x:idle"], [[2]],
			{42: "res://x.tres", "cast:x:idle": [1]})
	assert_true("cast:x:idle" in plan["load"],
			"valid group planned despite hostile neighbours")
	var enc: Dictionary = a.request_encounter(
			{42: ["cast:y:idle"], "a": "cast:z:idle",
			"b": [[3], "cast:w:idle"]}, [])
	var reasons: Array = []
	for d: Dictionary in enc["deferred"]:
		reasons.append(String(d["reason"]))
	assert_true("invalid_archetype_groups" in reasons,
			"non-Array archetype groups named")
	assert_true("unknown_group" in reasons,
			"invalid group entry named")
	assert_true(a.planner.is_resident("cast:w:idle"),
			"valid group in mixed encounter still planned")
