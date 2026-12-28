extends SceneTree
## Headless contract self-test (dev only, not shipped gameplay):
##   blazium --headless --path . -s res://scripts/world/world_systems_selftest.gd
## Covers chunk streaming, interactables, ford wade/current,
## occlusion fade, sanctuary ledger/services. Exit 0 = all pass.
## (Autowork suite lives outside this ticket's disjoint scope;
## integrator may port these asserts into tests/gdscript/.)

var _pass := 0
var _fail := 0


func _check(name: String, cond: bool) -> void:
	if cond:
		_pass += 1
	else:
		_fail += 1
		printerr("FAIL: ", name)


func _init() -> void:
	_run()


func _run() -> void:
	_test_chunks()
	_test_interactables()
	_test_water()
	_test_occlusion()
	_test_ledger()
	_test_coordinator_and_scene()
	await _test_threaded_adapter()
	print("WORLD SYSTEMS SELFTEST: %d pass, %d fail" % [_pass, _fail])
	quit(0 if _fail == 0 else 1)


func _test_chunks() -> void:
	var c := ChunkStreaming.default_west()
	_check("manifest valid", c.validate_manifest().is_empty())
	_check("dup rejected", not bool(c.register({"id": "chunk_briarford",
		"scene_path": "res://scenes/greybox_briarford.tscn",
		"bounds": Rect2(0, 0, 1, 1)})["ok"]))
	_check("bad path rejected", not bool(c.register({"id": "x",
		"scene_path": "user://evil.tscn",
		"bounds": Rect2(0, 0, 1, 1)})["ok"]))
	var plan := c.update(Vector3(0, 0, 0))
	_check("focus chunk queued", (plan["load"] as Array).has("chunk_briarford"))
	_check("auto=false not queued",
		not (plan["load"] as Array).has("chunk_briarford_models"))
	_check("illegal activate refused",
		not bool(c.activate("chunk_briarford")["ok"]))
	_check("begin load", bool(c.begin_load("chunk_briarford")["ok"]))
	_check("complete load", bool(c.complete_load("chunk_briarford")["ok"]))
	_check("activate before deltas refused",
		String(c.activate("chunk_briarford")["reason"]) == "deltas_not_applied")
	c.mark_deltas_applied("chunk_briarford")
	_check("activate after deltas", bool(c.activate("chunk_briarford")["ok"]))
	# Hysteresis: just outside load radius stays resident.
	c.update(Vector3(120, 0, 0))
	_check("hysteresis keeps resident",
		c.state_of("chunk_briarford") in [ChunkStreaming.ACTIVE,
			ChunkStreaming.DORMANT])
	# Far away unloads; pin prevents it.
	c.pin("chunk_briarford", "fast_travel")
	plan = c.update(Vector3(600, 0, 600))
	_check("pinned never unloads",
		not (plan["unload"] as Array).has("chunk_briarford"))
	c.unpin("chunk_briarford", "fast_travel")
	plan = c.update(Vector3(600, 0, 600))
	_check("far unloads", (plan["unload"] as Array).has("chunk_briarford"))
	_check("complete unload to cache",
		bool(c.complete_unload("chunk_briarford")["ok"])
		and c.state_of("chunk_briarford") == ChunkStreaming.CACHED)
	_check("cache hit request",
		String(c.request_load("chunk_briarford")["reason"]) == "cache_hit")
	# Failure cooldown + dropped in-flight load.
	var d := ChunkStreaming.new()
	d.register({"id": "a", "scene_path": "res://scenes/greybox_ch3.tscn",
		"bounds": Rect2(0, 0, 10, 10)})
	d.update(Vector3(5, 0, 5))
	d.begin_load("a")
	d.update(Vector3(900, 0, 900)) # focus leaves mid-flight: dropped
	var done := d.complete_load("a")
	_check("dropped load caches, not resident",
		String(done["reason"]) == "dropped_to_cache"
		and d.state_of("a") == ChunkStreaming.CACHED)
	d.request_load("a")
	d.begin_unload("a", true)
	d.complete_unload("a", false)
	d.request_load("a")
	d.fail_load("a")
	_check("failed cooldown blocks retry",
		String(d.request_load("a")["reason"]) == "failure_cooldown")


func _test_interactables() -> void:
	var r := InteractableRegistry.default_west()
	_check("unknown kind rejected", not bool(r.register(
		{"id": "x", "kind": "shop", "position": Vector3.ZERO})["ok"]))
	_check("shrine travel service rejected", not bool(r.register(
		{"id": "y", "kind": "shrine", "position": Vector3.ZERO,
			"services": ["fast_travel"]})["ok"]))
	_check("barred needs pair", not bool(r.register(
		{"id": "z", "kind": "shortcut", "state": "barred_from_this_side",
			"position": Vector3.ZERO})["ok"]))
	var near_gate := {"position": Vector3(-9, 0, 6), "side": "near"}
	var avail := r.availability("briarford.shortcut.orchard_gate", near_gate)
	_check("barred shown blocked with reason",
		String(avail["status"]) == "blocked"
		and String(avail["verb"]) == "Barred")
	_check("barred execute refused",
		not bool(r.execute("briarford.shortcut.orchard_gate", near_gate)["ok"]))
	var far := {"position": Vector3(-10.5, 0, 6), "side": "far"}
	_check("far side opens shortcut",
		bool(r.execute("briarford.shortcut.orchard_gate_far", far)["ok"]))
	_check("paired side opens too",
		r.state_of("briarford.shortcut.orchard_gate") == "open")
	var sealed := {"position": Vector3(18, 0, -14), "flags": {}}
	_check("sealed gate blocked",
		String(r.availability("veywatch.gate", sealed)["reason"])
			== "sealed_by_story")
	sealed["flags"] = {"flag_veywatch_open": true}
	_check("sealed opens with flag",
		bool(r.execute("veywatch.gate", sealed)["ok"]))
	# Lock + key audit.
	r.register({"id": "test.lock", "kind": "lock",
		"state": "locked_by_key", "key_id": "key_brass",
		"position": Vector3(50, 0, 50)})
	var no_key := {"position": Vector3(50, 0, 50), "keys": []}
	_check("locked without key",
		String(r.availability("test.lock", no_key)["verb"]) == "Locked")
	no_key["keys"] = ["key_brass"]
	_check("locked opens with key", bool(r.execute("test.lock", no_key)["ok"]))
	_check("key-behind-own-door audit",
		not InteractableRegistry.audit_keys(r,
			{"key_brass": "test.lock"}).is_empty())
	# One current target: sanctuary band beats nearer shrine.
	var sel := r.select_current({"position": Vector3(-14, 1.2, -10.6)})
	_check("one current target", String(sel.get("id", "")) != "")
	# Sanctuary service closed list at execute.
	var svc := {"position": Vector3(-12.2, 1.2, -10.6),
		"service": "shop", "discovered": ["briarford.sanctuary"]}
	_check("non-closed service refused",
		not bool(r.execute("briarford.sanctuary", svc)["ok"]))
	svc["service"] = "fast_travel"
	_check("travel service ok when discovered",
		bool(r.execute("briarford.sanctuary", svc)["ok"]))
	# Deltas round-trip.
	var deltas := r.export_deltas()
	var r2 := InteractableRegistry.default_west()
	r2.import_deltas(deltas)
	_check("deltas survive reload",
		r2.state_of("briarford.shortcut.orchard_gate") == "open")


func _test_water() -> void:
	var w := TraversalWater.default_briarford_ford()
	_check("dry bank", w.depth_at(Vector3(20, 0, 5)) == 0.0)
	var ford_depth := w.depth_at(Vector3(24.5, 0, 5))
	_check("ford is wadeable", ford_depth > 0.0
		and ford_depth <= TraversalWater.WADE_MAX)
	var deep := w.depth_at(Vector3(24.5, 0, 10))
	_check("off-ford deep blocked", deep > TraversalWater.BLOCK_DEPTH)
	_check("wade factor", is_equal_approx(
		TraversalWater.speed_factor_for_depth(0.3), 0.70))
	_check("nav deep impassable", is_inf(w.nav_cost(Vector3(24.5, 0, 10))))
	_check("nav ford passable", not is_inf(w.nav_cost(Vector3(24.5, 0, 5))))
	var motion := w.apply_motion(Vector3(24.5, 0, 5),
		Vector3(5, 0, 0), 1.0 / 60.0)
	_check("ford motion slowed not stopped",
		(motion["velocity"] as Vector3).x > 2.0
		and (motion["velocity"] as Vector3).x < 5.0)
	# Walking north into deep water: into-deeper component cancelled.
	var into := w.apply_motion(Vector3(24.5, 0, 6.4),
		Vector3(1, 0, 5), 0.2)
	_check("deep entry blocked/slides", bool(into["blocked"])
		or (into["velocity"] as Vector3).z < 5.0)
	var current := w.current_at(Vector3(24.5, 0, 10))
	_check("current capped escapable",
		current.length() <= TraversalWater.MAX_CURRENT + 0.001)
	_check("ford current calmer than deep",
		w.current_at(Vector3(24.5, 0, 5)).length() < current.length())
	_check("rescue point authored", w.rescue_point(Vector3(24.5, 0, 5)) != null)
	_check("step/vault tiers",
		TraversalWater.classify_rise(0.4) == &"step"
		and TraversalWater.classify_rise(0.7) == &"vault"
		and TraversalWater.classify_drop(4.0)
			== &"blocked_or_sanctuary_return")


func _test_occlusion() -> void:
	var o := OcclusionFade.new()
	o.register({"id": "roof", "group": "house",
		"aabb": AABB(Vector3(-2, 2, -2), Vector3(4, 2, 4))})
	o.register({"id": "crystal", "protected": true,
		"aabb": AABB(Vector3(-2, 2, -2), Vector3(4, 2, 4))})
	_check("segment pierces", OcclusionFade.segment_aabb_t(
		Vector3(10, 10, 10), Vector3(0, 0, 0),
		AABB(Vector3(-2, 2, -2), Vector3(4, 2, 4))) > 0.0)
	_check("segment misses", OcclusionFade.segment_aabb_t(
		Vector3(10, 10, 10), Vector3(20, 0, 0),
		AABB(Vector3(-2, 2, -2), Vector3(4, 2, 4))) < 0.0)
	for i in 30:
		o.update(Vector3(12, 12, 12), Vector3(0, 1, 0), 1.0 / 60.0)
	_check("occluder faded", o.alpha_of("roof") < 0.4 and o.is_fading("roof"))
	_check("protected never fades", is_equal_approx(o.alpha_of("crystal"), 1.0))
	for i in 30:
		o.update(Vector3(12, 12, 12), Vector3(30, 1, 0), 1.0 / 60.0)
	_check("occluder recovers", is_equal_approx(o.alpha_of("roof"), 1.0))
	o.set_group_forced("house", true)
	for i in 30:
		o.update(Vector3(12, 12, 12), Vector3(30, 1, 0), 1.0 / 60.0)
	_check("group force fades", o.alpha_of("roof") < 0.4)


func _test_ledger() -> void:
	var ledger := SanctuaryLedger.default_west()
	_check("shop service rejected", not bool(ledger.register(
		{"id": "x", "services": ["shop"]})["ok"]))
	_check("shrine cannot discover", not ledger.discover("banner_road"))
	_check("shrine cannot rest",
		String(ledger.rest("banner_road")["reason"]) == "shrine_not_sanctuary")
	_check("travel undiscovered refused",
		not bool(ledger.can_travel("western_shrine", "briarford")["ok"]))
	ledger.rest("western_shrine")
	ledger.rest("briarford")
	_check("travel discovered pair ok",
		bool(ledger.travel("western_shrine", "briarford")["ok"]))
	_check("travel to shrine refused",
		String(ledger.can_travel("briarford", "banner_road")["reason"])
			== "target_not_sanctuary")
	_check("travel to self refused",
		String(ledger.can_travel("briarford", "briarford")["reason"])
			== "already_there")
	_check("early cleanse earns no credit",
		not bool(ledger.record_cleanse("briarford", "wrong_beat")["ok"])
		and not ledger.is_cleansed("briarford"))
	_check("authored cleanse counts",
		bool(ledger.record_cleanse("briarford",
			"beat_briarford_resonance")["ok"]))
	var state := ledger.export_state()
	var restored := SanctuaryLedger.default_west()
	restored.import_state(state)
	_check("ledger round-trip", restored.is_cleansed("briarford")
		and restored.respawn_id() == "briarford"
		and restored.discovered_ids().size() == 2)
	# Sanctuary node closed list + shrine split.
	_check("sanctuary services closed",
		Sanctuary.is_service_allowed(Sanctuary.KIND_SANCTUARY, "fast_travel")
		and not Sanctuary.is_service_allowed(
			Sanctuary.KIND_SANCTUARY, "shop")
		and not Sanctuary.is_service_allowed(
			Sanctuary.KIND_SHRINE, "respawn_anchor"))


func _test_coordinator_and_scene() -> void:
	var coord := StreamingCoordinator.new()
	root.add_child(coord)
	_check("chunk tick no-op without focus", coord.tick_chunks().is_empty())
	coord.set_focus_3d(Vector3(0, 0, 0))
	var plan := coord.tick_chunks()
	_check("coordinator chunk plan",
		(plan.get("load", []) as Array).has("chunk_briarford"))
	_check("claim pins chunk",
		bool(coord.claim_chunk("chunk_ch2_route")["ok"])
		and coord.chunks.is_pinned("chunk_ch2_route"))
	coord.unpin_chunk("chunk_ch2_route")
	_check("stats include chunks", coord.stats().has("chunks"))
	coord.free()
	var packed := load("res://scenes/world/world_systems.tscn") as PackedScene
	_check("world_systems scene loads", packed != null)
	if packed != null:
		var node := packed.instantiate()
		root.add_child(node)
		var result: Dictionary = node.call("update_focus",
			Vector3(24.5, 0, 5), Vector3(40, 24, 24))
		_check("scene ford query", float(result["water_depth"]) > 0.0)
		_check("scene chunk plan", result.has("chunk_plan"))
		node.free()


## Opt-in threaded adapter end-to-end: claim -> threaded load ->
## instantiate under chunk_root -> deltas -> activate -> far-focus
## unload frees the instance. Default-off in production wiring.
func _test_threaded_adapter() -> void:
	var coord := StreamingCoordinator.new()
	root.add_child(coord)
	var chunk_root := Node3D.new()
	root.add_child(chunk_root)
	coord.chunk_root = chunk_root
	coord.auto_threaded_loads = true
	coord.set_focus_3d(Vector3(0, 0, 0))
	_check("threaded claim queued",
		bool(coord.claim_chunk("chunk_ch3")["ok"]))
	for i in 240:
		coord.poll_threaded()
		if chunk_root.get_node_or_null("chunk_ch3") != null:
			break
		await process_frame
	_check("threaded instance landed",
		chunk_root.get_node_or_null("chunk_ch3") != null)
	_check("threaded state loaded",
		coord.chunks.state_of("chunk_ch3") == ChunkStreaming.LOADED)
	coord.chunks.mark_deltas_applied("chunk_ch3")
	_check("threaded activate", bool(coord.chunks.activate("chunk_ch3")["ok"]))
	coord.unpin_chunk("chunk_ch3")
	coord.set_focus_3d(Vector3(900, 0, 900))
	coord.tick_chunks()
	_check("far focus unloads + frees instance",
		chunk_root.get_node_or_null("chunk_ch3") == null
		and coord.chunks.state_of("chunk_ch3") == ChunkStreaming.CACHED)
	coord.free()
	chunk_root.free()
