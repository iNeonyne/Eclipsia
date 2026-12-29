extends AutoworkTest
## CAST8-05 (maker lane): per-crystal shard layer. 12 separate
## Sprite3D crystals posed from elyra_shard_forms.json
## (376 entries x 12) with the single-crystal texture, depth
## sorting per crystal vs the body plane, baked shard sheet as
## fallback flag + automatic fallback. Proves (a) inventory:
## ch1 single-crystal art (44x88 palette+tRNS) has real
## runtime alpha and is used; (b) 12-count invariant over every action/dir pose;
## (c) form assembly poses differ per action and match
## metadata positions/rotations; (d) depth bands: n ring
## behind body, s ring split, assembled forms in front,
## authored depth_band override; (e) fallback: bad texture /
## bad metadata / flag off -> baked sheet, count still 12;
## (f) residency: baked shard pages not loaded per-crystal.
## Look / device / playtest NOT RUN. QC owed (maker lane).

const Layer := preload(
	"res://scripts/hd2d/per_crystal_shard_layer.gd")
const ShardMeta := preload("res://scripts/hd2d/shard_metadata.gd")
const Controller := preload(
	"res://scripts/hd2d/elyra_hd2d_controller.gd")
const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const ACTIONS := ["idle", "walk", "run", "dash", "hurt", "talk",
	"attack_dual", "attack_sword", "attack_scythe", "ultimate",
	"kneel", "death"]


func _layer() -> Layer:
	var layer := Layer.new()
	add_child(layer)
	assert_true(layer.build(), "layer builds: " + layer.status)
	return layer


func _elyra(per_crystal: bool = true) -> ElyraHd2dController:
	var ctrl := Controller.new()
	ctrl.manual_mode = true
	ctrl.per_crystal_shards = per_crystal
	add_child(ctrl)
	ctrl.build() # test node is off-tree: _ready never fires
	return ctrl


func _fake_tex(with_alpha: bool) -> Texture2D:
	var img := Image.create(8, 16, false, Image.FORMAT_RGBA8)
	img.fill(Color(1, 1, 1, 1))
	if with_alpha:
		for y in 16:
			for x in 8:
				if x < 2 or x > 5:
					img.set_pixel(x, y, Color(1, 1, 1, 0))
	return ImageTexture.create_from_image(img)


func test_inventory_art_and_metadata() -> void:
	var data := ShardMeta.load_json()
	assert_eq(data.size(), 376, "376 metadata entries")
	var report := ShardMeta.validate(data)
	assert_true(bool(report["ok"]),
		"metadata valid: " + str(report["errors"]))
	assert_eq(int(report["stats"]["shards"]), 376 * 12,
		"12 shards x 376 entries")
	# Single-crystal art: the ch1 44x88 palette PNG carries
	# tRNS transparency (real runtime alpha, verified by the
	# layer's alpha check), so the current-set art is used.
	var layer := _layer()
	assert_eq(layer.texture_path,
		"res://assets/characters/elyra_ch1/shards/crystal_shard_2d.png",
		"current-set single-crystal texture selected")
	assert_eq(layer.rejected.size(), 0,
		"no candidate rejected: " + str(layer.rejected))
	assert_true(layer.metadata_warnings.size() > 0,
		"missing v2 fields stay honest warnings")
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	layer.free()


func test_twelve_count_every_action_dir() -> void:
	var layer := _layer()
	assert_eq(layer.crystal_count(), 12, "12 crystal nodes")
	for action in ACTIONS:
		for dir8 in DIRS:
			assert_true(layer.set_pose(action, dir8, 0),
				"pose resolves " + action + "_" + dir8)
			assert_eq(layer.visible_crystal_count(), 12,
				"12 visible " + action + "_" + dir8)
			assert_eq(layer.last_specs().size(), 12,
				"12 specs " + action + "_" + dir8)
	# Every frame of every action resolves too (376 entries).
	var data := ShardMeta.load_json()
	for key in data:
		var parsed := ShardMeta.parse_key(key)
		assert_true(layer.set_pose(String(parsed["action"]),
			String(parsed["dir"]), int(parsed["frame"])),
			"pose " + key)
	layer.free()


func test_pose_positions_rotations_match_metadata() -> void:
	var layer := _layer()
	layer.set_display_height_m(2.07)
	assert_true(layer.set_pose("idle", "s", 0), "idle_s_0")
	var px_m := 2.07 / 384.0
	var right := Vector3(0.707107, 0, -0.707107)
	for spec in layer.last_specs():
		var i := int(spec["i"])
		var node := layer.crystal_node(i)
		var rel: Vector2 = spec["feet_rel_px"]
		# Screen-right / up components match metadata exactly
		# (depth component is the sorting offset, checked in
		# the depth test).
		assert_almost_eq(node.position.dot(right),
			rel.x * px_m, 0.0001, "crystal %d screen x" % i)
		assert_almost_eq(node.position.y, rel.y * px_m, 0.0001,
			"crystal %d height" % i)
		# Long axis (local +Y) rotated clockwise by rot_deg.
		var th := deg_to_rad(float(spec["rot_deg"]))
		var want_up := right * sin(th) + Vector3.UP * cos(th)
		assert_almost_eq(
			node.transform.basis.y.normalized().dot(want_up),
			1.0, 0.0001, "crystal %d rotation" % i)
		# Size parity: pixel_size from metadata scale.
		assert_almost_eq(node.pixel_size,
			px_m * Layer.BASE_HEIGHT_PX
			* float(spec["scale"]) / 88.0, 0.000001,
			"crystal %d size" % i)
	layer.free()


func test_form_assembly_poses_differ() -> void:
	var layer := _layer()
	var poses := {}
	for action in ["idle", "attack_dual", "attack_sword",
			"attack_scythe", "ultimate", "death"]:
		assert_true(layer.set_pose(action, "s", 2),
			"pose " + action)
		var sig := ""
		for i in 12:
			var p := layer.crystal_node(i).position
			sig += "%.3f,%.3f;" % [p.x + p.z, p.y]
		poses[action] = sig
	var actions: Array = poses.keys()
	for a in actions.size():
		for b in range(a + 1, actions.size()):
			assert_true(poses[actions[a]] != poses[actions[b]],
				"form pose %s differs from %s"
				% [actions[a], actions[b]])
	# Out-of-cell metadata centres are unclipped now (the baked
	# sheet clipped 34 of 4512): some pose puts a crystal
	# beyond the 128px cell half-width.
	var data := ShardMeta.load_json()
	var found := false
	for key in data:
		for shard in data[key]:
			if float(shard["x"]) < 0.0 or float(shard["x"]) >= 256.0:
				var parsed := ShardMeta.parse_key(key)
				layer.set_pose(String(parsed["action"]),
					String(parsed["dir"]),
					int(parsed["frame"]))
				var node := layer.crystal_node(int(shard["i"]))
				var right := Vector3(0.707107, 0, -0.707107)
				assert_true(absf(node.position.dot(right))
					> 128.0 * 2.07 / 384.0,
					"out-of-cell crystal unclipped: " + key)
				found = true
				break
		if found:
			break
	assert_true(found, "out-of-cell entries exist in metadata")
	layer.free()


func test_depth_sorting_per_crystal() -> void:
	var layer := _layer()
	# Facing away (n): whole idle ring behind the body plane.
	assert_true(layer.set_pose("idle", "n", 0), "idle_n")
	for i in 12:
		assert_true(layer.depth_m(i) < 0.0,
			"n ring crystal %d behind body" % i)
		assert_almost_eq(layer.crystal_node(i).sorting_offset,
			layer.depth_m(i), 0.000001,
			"sorting_offset mirrors depth %d" % i)
	# Facing camera (s): lower ring in front, upper arc behind.
	assert_true(layer.set_pose("idle", "s", 0), "idle_s")
	var front := 0
	var back := 0
	for spec in layer.last_specs():
		var y := float((spec["cell_pos"] as Vector2).y)
		if y > 260.0:
			assert_true(layer.depth_m(int(spec["i"])) > 0.0,
				"s lower ring in front")
			front += 1
		elif y < 120.0:
			assert_true(layer.depth_m(int(spec["i"])) < 0.0,
				"s upper arc behind head")
			back += 1
	assert_true(front > 0 and back > 0, "s ring splits front/back")
	# Assembled forms in front in every dir, incl. n.
	for action in ["attack_dual", "attack_sword",
			"attack_scythe", "ultimate"]:
		for dir8 in DIRS:
			layer.set_pose(action, dir8, 1)
			for i in 12:
				assert_true(layer.depth_m(i) > 0.0,
					"%s_%s crystal %d in front"
					% [action, dir8, i])
	# Authored v2 depth_band overrides the derivation.
	assert_almost_eq(Layer.derived_depth_m("idle", "s", 340.0,
		"back"), Layer.DEPTH_BACK_M, 0.000001,
		"authored back wins over derived front")
	assert_almost_eq(Layer.derived_depth_m("attack_sword", "n",
		60.0, "back"), Layer.DEPTH_BACK_M, 0.000001,
		"authored back wins over form front")
	layer.free()


func test_fallback_bad_inputs() -> void:
	var data := ShardMeta.load_json()
	# Opaque texture -> no build, honest status.
	var l1 := Layer.new()
	add_child(l1)
	assert_false(l1.build_with(data, _fake_tex(false)),
		"opaque texture refused")
	assert_true("no_alpha" in l1.status, l1.status)
	assert_eq(l1.crystal_count(), 0, "no nodes on fallback")
	l1.free()
	# Empty / broken metadata -> no build.
	var l2 := Layer.new()
	add_child(l2)
	assert_false(l2.build_with({}, _fake_tex(true)),
		"empty metadata refused")
	assert_true("metadata_invalid" in l2.status, l2.status)
	l2.free()
	var broken := data.duplicate(true)
	broken["idle_s_0"] = (broken["idle_s_0"] as Array).slice(0, 11)
	var l3 := Layer.new()
	add_child(l3)
	assert_false(l3.build_with(broken, _fake_tex(true)),
		"11-shard entry refused (canon is 12)")
	l3.free()
	# Missing pose keeps previous pose, count intact.
	var layer := _layer()
	layer.set_pose("idle", "s", 0)
	assert_false(layer.set_pose("idle", "s", 99),
		"missing frame refused")
	assert_eq(layer.visible_crystal_count(), 12,
		"previous pose kept")
	layer.free()


func test_controller_per_crystal_default_and_residency() -> void:
	var ctrl := _elyra(true)
	assert_eq(ctrl.shard_mode, "per_crystal", "default mode")
	assert_true("per_crystal:" in ctrl.shard_status,
		ctrl.shard_status)
	assert_eq(ctrl.crystal_count(), 12, "12 crystals")
	var baked := ctrl.get_node("ElyraShards") as AnimatedSprite3D
	var crystals := ctrl.get_node("ElyraCrystals") \
		as Layer
	assert_false(baked.visible, "baked sheet hidden")
	assert_true(crystals.visible, "crystal layer visible")
	assert_eq(crystals.visible_crystal_count(), 12, "12 shown")
	# Residency lever: 7 resident body actions x 2 split
	# halves + 1 crystal texture; no baked shard pages.
	assert_eq(ctrl.resident_page_count(), 15,
		"resident pages per-crystal")
	# 75 body + 44x88 crystal texture (0.0148 MiB).
	assert_true(absf(ctrl.resident_mib_estimate()
		- (75.0 + 44.0 * 88.0 * 4.0 / 1048576.0)) < 0.01,
		"resident MiB %.4f (was 138 baked)"
		% ctrl.resident_mib_estimate())
	# Streamed attack loads body page only. In the full
	# suite the shared residency adapter may already hold
	# other streamed groups (ultimate/death; kneel is
	# already one of the 7 resident actions) from
	# earlier tests; advance() merges held groups for free,
	# +2 body halves each. Exact count is therefore
	# 17 + 2 per other held group -- still no shard page.
	assert_true(ctrl.play_action("attack_scythe"), "attack plays")
	ctrl.advance(0.05)
	var adapter = load("res://scripts/world/"
			+ "cast_residency_adapter.gd").shared()
	var held_others := 0
	for gid: String in ["elyra:ultimate", "elyra:death"]:
		if adapter.is_held(gid):
			held_others += 1
	assert_eq(ctrl.resident_page_count(), 17 + 2 * held_others,
		"attack adds two body halves, no shard page")
	assert_eq(crystals.pose_key(), "attack_scythe_s_0",
		"form pose follows action")
	assert_eq(ctrl.crystal_count(), 12, "12 through attack")
	# Facing n poses the n row, ring behind body.
	ctrl.play_action("idle")
	ctrl.facing.update_angle(PI)
	ctrl.advance(0.016)
	assert_eq(ctrl.dir8_name(), "n", "facing n")
	assert_true(crystals.pose_key().begins_with("idle_n_"),
		"n pose: " + crystals.pose_key())
	for i in 12:
		assert_true(crystals.depth_m(i) < 0.0,
			"controller n crystal %d behind" % i)
	ctrl.free()


func test_controller_baked_fallback_flag_and_toggle() -> void:
	var ctrl := _elyra(false)
	assert_eq(ctrl.shard_mode, "baked", "flag off = baked")
	assert_eq(ctrl.crystal_count(), 12, "12 via baked sheet")
	var baked := ctrl.get_node("ElyraShards") as AnimatedSprite3D
	assert_true(baked.visible, "baked sheet visible")
	assert_eq(String(baked.animation), "idle_s",
		"baked anim naming unchanged")
	assert_eq(ctrl.resident_page_count(), 20,
		"baked resident pages (pre-CAST8-05 contract)")
	assert_true(absf(ctrl.resident_mib_estimate() - 138.0) < 0.01,
		"baked resident MiB unchanged")
	# Live toggle to per-crystal releases baked shard pages.
	ctrl.per_crystal_shards = true
	assert_eq(ctrl.shard_mode, "per_crystal", "toggle on")
	assert_eq(ctrl.resident_page_count(), 15,
		"shard pages released on toggle")
	assert_false(baked.visible, "baked hidden after toggle")
	assert_eq(ctrl.crystal_count(), 12, "12 after toggle on")
	# And back: baked pages reload, sheet shows again.
	ctrl.per_crystal_shards = false
	assert_eq(ctrl.shard_mode, "baked", "toggle off")
	assert_eq(ctrl.resident_page_count(), 20,
		"shard pages reloaded on toggle off")
	assert_true(baked.visible, "baked visible again")
	assert_eq(ctrl.crystal_count(), 12, "12 after toggle off")
	ctrl.free()
