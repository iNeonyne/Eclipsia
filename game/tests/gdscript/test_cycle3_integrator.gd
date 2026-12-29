extends AutoworkTest
## Cycle3 integrator: authored triggers/state swaps/aggro leash
## wired in main, MultiMesh merge, shard graded sizes, icon/APK
## diet config. Save persist disabled via Main3D test seams.

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	add_child(main)
	main._ready()
	for child_name in ["GreyboxBriarford", "BriarfordModels"]:
		var child := main.get_node_or_null(child_name)
		if child != null and child.has_method("_ready"):
			child._ready()
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func test_shard_graded_sizes_one_draw_call() -> void:
	var rig := Combat3DShardRig.new()
	add_child(rig)
	rig._build()
	assert_eq(rig.shard_count(), 12)
	# 4L / 5M / 3S graded pool, longest crystal 0.62 m x 1.3.
	assert_true(rig.shard_scale(0) > rig.shard_scale(4))
	assert_true(rig.shard_scale(4) > rig.shard_scale(9))
	assert_true(Combat3DShardRig.SHARD_LENGTH >= 0.6)
	var mmi := rig.get_child(0) as MultiMeshInstance3D
	assert_not_null(mmi)
	assert_eq(mmi.multimesh.instance_count, 12)
	assert_true(mmi.multimesh.mesh is ArrayMesh) # crystal, not box
	rig.free()


func test_merge_visuals_folds_instances() -> void:
	var parent := Node3D.new()
	add_child(parent)
	var sample := Node3D.new()
	var mi := MeshInstance3D.new()
	var bm := BoxMesh.new()
	bm.size = Vector3.ONE
	mi.mesh = bm
	sample.add_child(mi)
	var transforms: Array = []
	for i in 7:
		transforms.append(Transform3D(Basis.IDENTITY,
				Vector3(float(i) * 2.0, 0, 0)))
	var made := RegionModels.merge_visuals(parent, "Merged_test",
			sample, transforms, 75.0)
	assert_eq(made, 1) # 7 placements -> 1 draw-call group
	var mmi := parent.get_child(0) as MultiMeshInstance3D
	assert_eq(mmi.multimesh.instance_count, 7)
	parent.free()
	sample.free()


func test_region_ground_tiles_merged() -> void:
	var region := RegionModels.new()
	region.region_id = "ch2"
	add_child(region)
	region._ready()
	assert_true(region.merged_instances > 10,
			"merged %d" % region.merged_instances)
	# Chunk static merge (perf lane): merged_groups now counts
	# chunk surfaces + shadow proxies across all placements, so
	# it can exceed the ground-tile instance count; the culled
	# draw cost is what the perf probe judges.
	assert_true(region.merged_groups > 0)
	var chunk_nodes := 0
	for child: Node in region.get_children():
		if String(child.name).begins_with("ChunkStatic"):
			chunk_nodes += 1
	assert_true(chunk_nodes > 0, "chunk static nodes %d" % chunk_nodes)
	region.free()


func test_main_aggro_leash_reset() -> void:
	_main = _make_main()
	var entry: Dictionary = _main.region_enemies[0]
	var enemy: Combat3DRemnantDummy = entry["node"]
	# Plaza: nobody aggroed. Ford pocket: authored radius aggros.
	_main.player.global_position = Vector3.ZERO
	_main._tick_enemy(0.016)
	assert_false(bool(entry["aggroed"]))
	_main.player.global_position = Vector3(29, 0, 5)
	_main._tick_enemy(0.016)
	assert_true(bool(entry["aggroed"]))
	# Damage + drag out, then player leaves leash: break + return.
	enemy.take_damage(30.0)
	enemy.global_position = Vector3(38, 0, 5)
	_main.player.global_position = Vector3(90, 0, 5)
	_main._tick_enemy(0.016)
	assert_false(bool(entry["aggroed"]))
	assert_true(bool(entry["returning"]))
	for i in 600:
		_main._tick_enemy(0.05)
		if not bool(entry["returning"]):
			break
	assert_false(bool(entry["returning"]))
	assert_eq(enemy.global_position, entry["home"])
	assert_eq(enemy.hp, enemy.max_hp) # reset at post
	_free_main()


func test_main_authored_trigger_and_state_swap() -> void:
	_main = _make_main()
	var state: Dictionary = _main.save.get("state")
	state["chapter"] = 2
	state["quest_flags"] = {}
	_main.save.set("state", state)
	for event: String in ["enter_millow_route",
			"enter_aldenmere_ruin", "masonry_threat"]:
		assert_true(bool(Ch2CinderHaloQuest.on_event(
				state, event)["ok"]), event)
	# Masonry flag swaps the streamed-region house via streaming.
	_main._apply_state_swaps()
	var streaming := _main.get_node_or_null("ModelStreaming")
	assert_not_null(streaming)
	assert_true(bool((streaming.get("state_flags") as Dictionary).get(
			"flag_ch2_masonry_threat_seen", false)))
	# Explicit interact fires protect choice; no dialogue starts.
	_main.player.global_position = Vector3(204, 0, -2)
	assert_eq(_main.try_authored_interact(),
			"authored:trigger_ch2_protect_nia_choice")
	assert_false(bool(_main.last_authored_result.get(
			"dialogue_started", true)))
	assert_true(Ch2CinderHaloQuest.has(state,
			Ch2CinderHaloQuest.FLAG_PROTECT_CHOICE))
	_free_main()


func test_icon_and_apk_diet_config() -> void:
	var project := FileAccess.get_file_as_string(
			"res://project.godot")
	assert_true('config/icon="res://assets/ui/icon_project_512.png"'
			in project)
	for path: String in ["res://assets/ui/icon_project_512.png",
			"res://assets/ui/icon_launcher_192.png",
			"res://assets/ui/icon_adaptive_fg_432.png",
			"res://assets/ui/icon_adaptive_bg_432.png"]:
		assert_true(ResourceLoader.exists(path), path)
	var presets := FileAccess.get_file_as_string(
			"res://export_presets.cfg")
	assert_true("icon_launcher_192" in presets)
	assert_true("*assets/world/west/ground/*" in presets)
	assert_true("*docs/*" in presets)
	# Kept: NPC cast bases + registry models stay in the APK
	# (Cycle4 diet drops only cast normal/emissive + elyra bodies).
	assert_false("*assets/world/west/cast/*.png" in presets)
	assert_false("*assets/models/registry/*" in presets)
