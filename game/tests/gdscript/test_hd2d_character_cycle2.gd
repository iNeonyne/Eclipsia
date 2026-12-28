extends AutoworkTest
## Character-art cycle2 lane: per-crystal shard metadata prep
## (Hd2dShardMetadata) + crystal-field snapshot. Code/metadata
## only -- no art created or edited, Elyra look verdict, skin
## hands and navy gates stay with Neonyne (NOT RUN here).

const ShardMeta := preload("res://scripts/hd2d/shard_metadata.gd")
const Controller := preload(
	"res://scripts/hd2d/elyra_hd2d_controller.gd")


func _synthetic_table() -> Dictionary:
	var data := {}
	for action in ShardMeta.FRAMES_PER_ACTION:
		for dir in ShardMeta.DIRS8:
			for frame in int(ShardMeta.FRAMES_PER_ACTION[action]):
				var entry: Array = []
				for i in ShardMeta.COUNT:
					entry.append({"i": i, "x": 28.0 + i * 18.0,
						"y": 100.0 + i * 10.0,
						"rot_deg": float(i * 30), "scale": 1.0})
				data[ShardMeta.make_key(action, dir, frame)] = entry
	return data


func test_parse_key_roundtrip_and_rejects() -> void:
	var parsed := ShardMeta.parse_key("attack_dual_sw_3")
	assert_eq(parsed.get("action"), "attack_dual", "action split")
	assert_eq(parsed.get("dir"), "sw", "dir split")
	assert_eq(parsed.get("frame"), 3, "frame split")
	assert_true(ShardMeta.parse_key("idle_xx_0").is_empty(),
		"bad dir rejected")
	assert_true(ShardMeta.parse_key("idle_s").is_empty(),
		"missing frame rejected")
	assert_eq(ShardMeta.make_key("ultimate", "ne", 5),
		"ultimate_ne_5", "make_key")


func test_synthetic_table_validates_clean() -> void:
	var report := ShardMeta.validate(_synthetic_table())
	assert_true(report["ok"], "synthetic errors: %s"
		% str(report["errors"]))
	assert_eq(report["stats"]["entries"], 376,
		"12 actions x 8 dirs frame entries")
	assert_eq(report["stats"]["shards"], 376 * 12, "12 per frame")
	assert_eq(report["stats"]["out_of_cell"], 0, "all in cell")
	# v1 shape has no v2 fields: warnings must name every one.
	for field in ShardMeta.V2_FIELDS:
		assert_eq(report["stats"]["missing_v2"][field], 376 * 12,
			"v2 %s reported missing, not invented" % field)


func test_validator_catches_count_and_coverage_breaks() -> void:
	var data := _synthetic_table()
	data.erase("idle_s_0")
	var short: Array = data["walk_e_1"].duplicate()
	short.pop_back()
	data["walk_e_1"] = short
	var dup: Array = data["dash_n_0"].duplicate(true)
	dup[1]["i"] = dup[0]["i"]
	data["dash_n_0"] = dup
	var report := ShardMeta.validate(data)
	assert_true(not report["ok"], "broken table must fail")
	var joined := " | ".join(report["errors"])
	assert_true("missing entry idle_s_0" in joined, joined)
	assert_true("11 shards" in joined, joined)
	assert_true("duplicate" in joined, joined)


func test_landed_shard_json_conformance() -> void:
	var data := ShardMeta.load_json()
	assert_true(not data.is_empty(),
		"elyra_shard_forms.json loads (metadata, not art)")
	var report := ShardMeta.validate(data)
	assert_true(report["ok"], "landed errors: %s"
		% str(report["errors"].slice(0, 4)))
	assert_eq(report["stats"]["entries"], 376, "376 entries")
	# Known candidate-set facts, pinned so an approved art pass
	# flips them deliberately: 34 centres overflow the cell
	# (baked sheet clips them) and the closest pair nearly
	# touches (countability warning, not a silent pass).
	assert_eq(report["stats"]["out_of_cell"], 34,
		"out-of-cell shard centres pinned")
	assert_true(report["stats"]["min_pair_px"] < 8.0,
		"closest pair %.2f px warns"
		% report["stats"]["min_pair_px"])
	assert_true(report["warnings"].size() >= 3,
		"warnings surface v2 gaps: %s" % str(report["warnings"]))


func test_frame_specs_feet_relative() -> void:
	var data := ShardMeta.load_json()
	var specs := ShardMeta.frame_specs(data, "idle", "s", 0)
	assert_eq(specs.size(), 12, "exactly 12 specs")
	for n in specs.size():
		assert_eq(specs[n]["i"], n, "sorted by shard i")
		var rel: Vector2 = specs[n]["feet_rel_px"]
		var cell: Vector2 = specs[n]["cell_pos"]
		assert_true(absf(rel.x - (cell.x - 128.0)) < 0.001,
			"feet_rel x from pivot 128")
		assert_true(absf(rel.y - (368.0 - cell.y)) < 0.001,
			"feet_rel y up-positive from baseline 368")
		assert_eq(specs[n]["depth_band"], "unknown",
			"depth not invented without art metadata")
	assert_true(ShardMeta.frame_specs(data, "idle", "s", 99).is_empty(),
		"missing frame yields no specs, not a crash")


func test_metadata_constants_match_controller() -> void:
	assert_eq(ShardMeta.COUNT, Controller.SHARD_COUNT,
		"12 shards agree with controller")
	assert_eq(ShardMeta.CELL, Controller.CELL, "256x384 cell")
	assert_eq(ShardMeta.FEET_PIVOT, Controller.FEET_PIVOT,
		"feet pivot (128,368)")
	assert_eq(ShardMeta.ACTIONS, Controller.ACTIONS,
		"12 actions agree")
	for action in ShardMeta.ACTIONS:
		assert_true(action in ShardMeta.FRAMES_PER_ACTION,
			"frame table covers " + action)


func test_crystal_field_snapshot_shape() -> void:
	var field := Hd2dCrystalField2D.new()
	field.build()
	field.advance(0.05)
	var snap := field.shard_metadata_snapshot()
	assert_eq(snap.size(), 12, "snapshot has 12 crystals")
	for n in snap.size():
		assert_eq(snap[n]["i"], n, "snapshot index")
		assert_true(snap[n]["depth_band"] in ["front", "back"],
			"live depth band from z_index")
		assert_true(float(snap[n]["scale"]) > 0.0, "live scale")
	field.free()
