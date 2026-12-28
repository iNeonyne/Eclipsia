extends AutoworkTest
## Cycle5 integrator: Briarford static merge plaza budget, shared
## region atlas, Ch3-12 triggers through main, NPC idle staging.
## No real save touched (persist off, temp state only).


func _make_main() -> Main3D:
	var main := (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	add_child(main)
	if not main.is_inside_tree():
		# Off-tree: drive composition manually (in-tree _ready
		# already fired; re-calling greybox _ready duplicates it).
		main._ready()
		for child_name in ["GreyboxBriarford", "BriarfordModels"]:
			var child := main.get_node_or_null(child_name)
			if child != null and child.has_method("_ready"):
				child._ready()
	# Off-tree spawn marker global_position is stale; player would
	# audit at the plaza origin with its shard rig.
	main.player.position = Vector3(-15, 1, -10)
	var greybox := main.get_node_or_null("GreyboxBriarford")
	if greybox != null:
		main._hide_greybox_duplicates(greybox)
	return main


func test_plaza_draw_calls_within_budget() -> void:
	var main := _make_main()
	var plaza := SysPerfBudget.culled_audit(main, Vector3.ZERO)
	# BOUNDARIES budget (SysPerfBudget.DRAW_*): <=120 design /
	# >150 review / >300 ship-block, worst view incl. shadow/UI.
	# Static total here excludes UI (lower bound); the probe
	# judges the real total. Plaza is NOT at design tier yet
	# (Perf04 owns the reduction) — the 180/260 ceilings below
	# are historical regression ceilings only, NOT budgets, and
	# must only ever be tightened toward the tiers.
	assert_eq(plaza["draw_tier"],
			SysPerfBudget.draw_tier(int(plaza["total_estimate"])))
	assert_true(int(plaza["total_estimate"])
			<= SysPerfBudget.DRAW_SHIP_BLOCK,
			"plaza total est %d ship-block" % plaza["total_estimate"])
	assert_true(int(plaza["draw_calls"]) <= 180,
			"plaza draws %d (regression ceiling)" % plaza["draw_calls"])
	assert_true(int(plaza["total_estimate"]) <= 260,
			"plaza total est %d (regression ceiling)"
			% plaza["total_estimate"])
	# Merge preserved geometry: merged surfaces carry real tris and
	# collision bodies still exist under BriarfordModels.
	var models := main.get_node("BriarfordModels")
	# 136, not the cycle5-era 127: _outskirts() variant/battlefield
	# placements were authored after this pin (truth rerun
	# 2026-12-28: placed=136 merged=136->295, plaza total_est 69,
	# town route PASS — stale pin, not a placement regression).
	# merged_instances increments once per placement in both merge
	# branches, so merged == placed is the no-drop invariant; the
	# exact count still fails loudly on any placement change.
	assert_eq(int(models.get("merged_instances")), 136)
	assert_eq(int(models.get("merged_instances")),
			int(models.get("_placed")),
			"every placement folded by static merge")
	var bodies := 0
	var merged_tris := 0
	var stack: Array[Node] = [models]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is StaticBody3D:
			bodies += 1
		if n is MeshInstance3D and n.name.begins_with("MergedStatic"):
			merged_tris += SysPerfBudget.mesh_triangles(
					(n as MeshInstance3D).mesh)
		stack.append_array(n.get_children())
	assert_true(bodies > 50, "collision bodies %d" % bodies)
	assert_true(merged_tris > 10000, "merged tris %d" % merged_tris)
	main.queue_free()


func test_atlas_family_shared_one_texture() -> void:
	assert_eq(RegionModels.atlas_family(
			"res://assets/models/registry/x_south_atlas_512.png"),
			"south_atlas_512")
	assert_eq(RegionModels.atlas_family(
			"res://assets/models/props/west_prop_banner_prop_atlas_256.png"),
			"")
	# Two south models end up pointing at the same texture object.
	var texes: Array = []
	for path in ["res://assets/models/registry/south_dustmarket_awning_set.glb",
			"res://assets/models/registry/south_ground_riverbank_sand_tile.glb"]:
		var inst := (load(path) as PackedScene).instantiate()
		RegionModels.share_atlas_textures(inst)
		var stack: Array[Node] = [inst]
		while not stack.is_empty():
			var n: Node = stack.pop_back()
			if n is MeshInstance3D and (n as MeshInstance3D).mesh:
				var mi := n as MeshInstance3D
				for i in mi.mesh.get_surface_count():
					var mat := mi.mesh.surface_get_material(i)
					if mat is BaseMaterial3D and (mat as BaseMaterial3D).albedo_texture \
							and RegionModels.atlas_family(
							(mat as BaseMaterial3D).albedo_texture.resource_path) != "":
						texes.append((mat as BaseMaterial3D).albedo_texture)
			stack.append_array(n.get_children())
		inst.free()
	assert_true(texes.size() >= 2)
	for tex in texes:
		assert_true(tex == texes[0], "atlas texture not shared")


func test_ch3_triggers_through_main() -> void:
	var main := _make_main()
	var state: Dictionary = main.save.get("state")
	state["chapter"] = 3
	state["quest_flags"] = {}
	main._respawn_chapter_enemies()
	var chapter_enemies := 0
	for entry: Dictionary in main.region_enemies:
		chapter_enemies += 1 if int(entry.get("chapter", 0)) == 3 else 0
	assert_eq(chapter_enemies, 3)
	# Walk the beats in order: zone auto-fires, interact needs verb,
	# defeat beat zone-fallback fires only as next beat.
	for point: Dictionary in ChapterAuthoring.trigger_points(3):
		main.player.global_position = (point["pos"] as Vector3) \
				+ Vector3.UP
		if String(point["kind"]) == "interact":
			main._tick_quest_zones()
			assert_false(bool((state["quest_flags"] as Dictionary).get(
					String(point["flag"]), false)),
					"interact beat must not auto-fire")
			assert_eq(main.try_chapter_interact(),
					"chapter:" + String(point["flag"]))
		else:
			main._tick_quest_zones()
		assert_true(bool((state["quest_flags"] as Dictionary).get(
				String(point["flag"]), false)), String(point["flag"]))
	assert_eq(int(state["chapter"]), 4, "close rolls to Ch4")
	# Respawn swapped enemies to Ch4 set.
	var ch4 := 0
	for entry: Dictionary in main.region_enemies:
		ch4 += 1 if int(entry.get("chapter", 0)) == 4 else 0
	assert_eq(ch4, 3)
	main.queue_free()


func test_trigger_at_only_next_beat() -> void:
	var state := {"chapter": 5, "quest_flags": {}}
	var points := ChapterAuthoring.trigger_points(5)
	# Standing on beat 2 while beat 1 is next offers nothing.
	assert_true(ChapterAuthoring.trigger_at(
			state, points[1]["pos"]).is_empty())
	assert_eq(String(ChapterAuthoring.trigger_at(
			state, points[0]["pos"])["flag"]),
			String(points[0]["flag"]))
	assert_eq(ChapterAuthoring.validate(), [])


func _npc_yaw(body: MeshInstance3D) -> float:
	# Model front is +Z; basis also carries breath scale + roll.
	var fwd := body.basis.z
	return atan2(fwd.x, fwd.z)


func test_npc_idle_animation_staging() -> void:
	# NPC-01: idle sway/breath + face-player on merged mesh bodies.
	var npcs := NpcStaging.new()
	add_child(npcs)
	npcs.build()
	assert_eq(npcs.staged_ids.size(), 8)
	assert_eq(npcs.missing, [])
	var alba := npcs.get_node("NPC_alba") as MeshInstance3D
	assert_not_null(alba, "merged mesh body, not Sprite3D")
	assert_false(npcs.get_node("NPC_alba") is Sprite3D)
	if alba == null:
		npcs.queue_free()
		return
	assert_not_null(alba.mesh)
	var base: Vector3 = NpcStaging.STAGED["alba"]
	var base_y := alba.position.y
	npcs.tick_animation(0.7)
	var moved := alba.position.y != base_y \
			or alba.position.x != base.x
	assert_true(moved, "idle pose moves merged body")
	# Deterministic + bounded (staging, not teleporting).
	assert_eq(NpcStaging.pose_at("alba", 0.7),
			NpcStaging.pose_at("alba", 0.7))
	assert_true(NpcStaging.pose_at("alba", 1.3).y <= NpcStaging.BOB_M)
	assert_true(absf(NpcStaging.pose_at("alba", 1.3).x)
			<= NpcStaging.SWAY_M)
	assert_almost_eq(alba.position.x,
			base.x + NpcStaging.pose_at("alba", 0.7).x, 0.001)
	assert_almost_eq(alba.position.z, base.z, 0.001)
	# Face-player: focus 2 m east (inside FACE_RANGE) turns Alba to
	# yaw atan2(2, 0); lerp settles, feet do not travel.
	var near_focus := base + Vector3(2.0, 0, 0)
	assert_true(near_focus.distance_to(base) <= NpcStaging.FACE_RANGE)
	for i in 80:
		npcs.tick_animation(0.7 + float(i) * 0.016, near_focus)
	assert_true(absf(angle_difference(_npc_yaw(alba), PI / 2.0)) < 0.05,
			"faces player yaw %.3f" % _npc_yaw(alba))
	assert_almost_eq(alba.position.z, base.z, 0.001, "turn in place")
	# Beyond FACE_RANGE (or no focus) she returns to home facing:
	# toward plaza centre (0, 0, 2), never tracking a distant player.
	var home_yaw := atan2(0.0 - base.x, 2.0 - base.z)
	var far_focus := base + Vector3(NpcStaging.FACE_RANGE + 4.0, 0, 0)
	for i in 80:
		npcs.tick_animation(2.0 + float(i) * 0.016, far_focus)
	assert_true(absf(angle_difference(_npc_yaw(alba), home_yaw)) < 0.05,
			"home facing yaw %.3f want %.3f" % [_npc_yaw(alba), home_yaw])
	npcs.queue_free()
