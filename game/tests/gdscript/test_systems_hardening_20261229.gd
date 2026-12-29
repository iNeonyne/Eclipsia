extends AutoworkTest
## Non-art lane 2026-12-29: corrupt-save / hostile-config hardening
## for systems + chunk streaming. A plain-sanitised save can still
## carry wrong inner types; every from_dict must fail closed, vendor
## stock must never read as infinite, gains never de-level, and
## chunk-streaming config must reject non-finite values like
## ResourceStreaming already does. Headless logic only.


func test_inventory_stock_left_sanitised_on_load() -> void:
	var inv := SysInventory.new()
	inv.from_dict({"coin": 50, "items": {"honey": 2}, "stock_left": {
		"vendor_briarford_market/honey": -5}})
	assert_eq(inv.stock_left("vendor_briarford_market", "honey"), 0,
			"negative stock_left clamps to 0, never infinite staple")
	inv.from_dict({"stock_left": {
		"vendor_briarford_market/honey": 9999,
		"vendor_briarford_market/barley": 3,
		"nope/nope": 3, "badkey": 3}})
	assert_eq(inv.stock_left("vendor_briarford_market", "honey"), 6,
			"over-limit stock_left clamps to authored limit")
	assert_eq(inv.stock_left("vendor_briarford_market", "barley"), -1,
			"staple stays infinite regardless of saved value")


func test_inventory_from_dict_wrong_types_fail_closed() -> void:
	var inv := SysInventory.new()
	inv.from_dict({"coin": "rich", "items": "honey",
			"stock_left": [1, 2, 3]})
	assert_eq(inv.coin, 0)
	assert_eq(inv.count("honey"), 0)
	inv.from_dict({"coin": NAN, "items": {"honey": "two",
			"barley": 3.0}})
	assert_eq(inv.coin, 0, "NaN coin fails closed")
	assert_eq(inv.count("honey"), 0, "string count dropped")
	assert_eq(inv.count("barley"), 3, "numeric count kept")


func test_cooking_buff_clamped_and_types_guarded() -> void:
	var cook := SysCooking.new()
	cook.from_dict({"learned": "hearty_stew", "active_buff": "hearty",
			"buff_remaining": 999999.0, "shared_meals": "many"})
	assert_true(cook.learned.is_empty(), "string learned dropped")
	assert_almost_eq(cook.buff_remaining,
			SysBalance.MEAL_DURATION_SECONDS, 0.001,
			"buff clamped to one meal, never permanent")
	assert_eq(cook.shared_meals, 0)


func test_crafting_learned_type_guarded() -> void:
	var craft := SysCrafting.new()
	craft.from_dict({"learned": 42})
	assert_true(craft.learned.is_empty())


func test_progression_negative_gain_never_delevels() -> void:
	var p := SysProgression.new()
	p.gain_xp(SysProgression.xp_to_next(1))
	assert_eq(p.level(), 2)
	assert_eq(p.gain_xp(-100000.0), 0, "negative XP gain ignored")
	assert_eq(p.level(), 2, "level kept")
	var fresh := p.gain_resonance(3)
	assert_false(fresh.is_empty())
	var tier := p.crystal_tier()
	assert_true(p.gain_resonance(-99).is_empty())
	assert_eq(p.crystal_tier(), tier, "unlocks kept")
	p.from_dict({"xp": [1], "resonance": "lots"})
	assert_almost_eq(p.xp, 0.0, 0.001)
	assert_eq(p.resonance, 0)


func test_balance_validate_still_clean() -> void:
	assert_eq(SysBalance.validate_all().size(), 0,
			"authored tables pass the extended validator: "
			+ str(SysBalance.validate_all()))


func test_chunk_streaming_rejects_nonfinite_config() -> void:
	var chunks := ChunkStreaming.new()
	var load_before := chunks.load_radius_m
	var notes := chunks.configure({"load_radius_m": NAN,
			"unload_radius_m": INF, "max_loads_per_tick": "fast",
			"max_resident_bytes": 1e308, "cache_cap": -3})
	assert_almost_eq(chunks.load_radius_m, load_before, 0.001,
			"NaN radius rejected, current kept")
	assert_true(is_finite(chunks.unload_radius_m))
	assert_true(chunks.unload_radius_m > chunks.load_radius_m,
			"hysteresis intact")
	assert_eq(chunks.max_loads_per_tick, 2, "string cap rejected")
	assert_eq(chunks.max_resident_bytes, 512 * 1024 * 1024,
			"huge bytes clamp without int overflow")
	assert_eq(chunks.cache_cap, 0)
	assert_false(notes.is_empty(), "rejections are reported")


func test_chunk_register_rejects_nan_bounds_and_cost() -> void:
	var chunks := ChunkStreaming.new()
	var bad := chunks.register({"id": "nan_chunk",
			"scene_path": "res://scenes/world/regions/west_ch1.tscn",
			"bounds": Rect2(NAN, 0, 64, 64), "cost_bytes": NAN})
	assert_false(bool(bad["ok"]), "NaN bounds rejected")
	var good := chunks.register({"id": "ok_chunk",
			"scene_path": "res://scenes/world/regions/west_ch1.tscn",
			"bounds": Rect2(0, 0, 64, 64), "cost_bytes": NAN})
	assert_true(bool(good["ok"]), "finite bounds accepted")
	var wrong_type := chunks.register({"id": "str_bounds",
			"scene_path": "res://scenes/world/regions/west_ch1.tscn",
			"bounds": "big"})
	assert_false(bool(wrong_type["ok"]), "non-Rect2 bounds rejected")
