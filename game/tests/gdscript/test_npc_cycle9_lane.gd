extends AutoworkTest
## NPC cycle9 lane (Playbook 47): T3 villagers walk authored POI
## loops deterministically, named cast stays findable at story
## posts, bodies sidestep Elyra (never block), talk-freeze holds
## a body for dialogue, far movers logic-LOD hold, contact discs
## follow movers. Disjoint: npc_staging.gd only; main freeze hook
## is docs/cycle9_npc_lane_main.patch for the integrator.


func _npcs() -> NpcStaging:
	var n := NpcStaging.new()
	add_child(n)
	n.build()
	return n


func test_routes_start_home_and_loop() -> void:
	for id: String in NpcStaging.ROUTES:
		# Kit villagers home in STAGED, detailed sprites in
		# DETAILED_STAGED (cycle6 routes); first POI is home.
		var home: Vector3 = NpcStaging.STAGED.get(id,
				NpcStaging.DETAILED_STAGED.get(id, Vector3.ZERO))
		assert_eq(NpcStaging.ROUTES[id][0][0],
				home, id + " route starts home")
		var period := NpcStaging.route_period(id)
		assert_true(period > 20.0 and period < 90.0,
				"%s period %.1fs" % [id, period])
		var a := NpcStaging.route_pose(id, 3.7)
		var b := NpcStaging.route_pose(id, 3.7 + period)
		assert_eq(a["pos"], b["pos"], id + " pose loops")
		assert_eq(a["moving"], b["moving"], id + " moving loops")
		# Visits every POI and both dwells and walks.
		var seen_moving := false
		var seen_dwell := false
		for leg: Array in NpcStaging.ROUTES[id]:
			var found := false
			var t := 0.0
			while t < period:
				var pose := NpcStaging.route_pose(id, t)
				if (pose["pos"] as Vector3).distance_to(leg[0]) < 0.01:
					found = true
				seen_moving = seen_moving or bool(pose["moving"])
				seen_dwell = seen_dwell or not bool(pose["moving"])
				t += 0.25
			assert_true(found, "%s visits POI %s" % [id, leg[0]])
		assert_true(seen_moving and seen_dwell,
				id + " both walks and dwells")


func test_walk_speed_bounded_no_teleport() -> void:
	for id: String in NpcStaging.ROUTES:
		var period := NpcStaging.route_period(id)
		var prev: Vector3 = NpcStaging.route_pose(id, 0.0)["pos"]
		var t := 0.1
		while t <= period:
			var pos: Vector3 = NpcStaging.route_pose(id, t)["pos"]
			var step := pos.distance_to(prev)
			assert_true(step <= float(NpcStaging.WALK_SPEED[id])
					* 0.1 + 0.001,
					"%s step %.3f m in 0.1s" % [id, step])
			prev = pos
			t += 0.1


func test_named_cast_never_wanders() -> void:
	for id: String in NpcStaging.NAMES:
		assert_true(not NpcStaging.ROUTES.has(id),
				id + " named, no ambient route")
		for t in [0.0, 17.0, 61.0]:
			assert_eq(NpcStaging.route_pose(id, t)["pos"],
					NpcStaging.STAGED[id], id + " holds post")


func test_sidestep_yields_never_shoves() -> void:
	var body := Vector3(4, 0, 2)
	assert_eq(NpcStaging.sidestep_offset(body,
			body + Vector3(3, 0, 0)), Vector3.ZERO, "far: no yield")
	var near := NpcStaging.sidestep_offset(body,
			body + Vector3(0.4, 0, 0))
	assert_true(near.x < 0.0, "yields away from Elyra")
	assert_true(near.length() <= NpcStaging.SIDESTEP_MAX,
			"yield capped %.2f" % near.length())
	var dead_on := NpcStaging.sidestep_offset(body, body)
	assert_true(dead_on.length() > 0.0
			and dead_on.length() <= NpcStaging.SIDESTEP_MAX,
			"dead-on still yields, bounded")


func test_bodies_move_and_discs_cover_route() -> void:
	var n := _npcs()
	assert_eq(n.staged_ids.size(), 8)
	assert_eq(n.missing, [])
	var home: Vector3 = n.npc_world_pos("villager_woman")
	n.tick_animation(30.0)
	var away: Vector3 = n.npc_world_pos("villager_woman")
	assert_true(home.distance_to(away) > 0.5,
			"villager left home post (%.1f m)"
			% home.distance_to(away))
	# Named body unmoved by the same tick (idle bob only).
	assert_true(n.npc_world_pos("nia").distance_to(
			NpcStaging.STAGED["nia"]) < 0.1, "Nia holds post")
	var discs := n.get_node_or_null("NpcShadowDiscs") \
			as MultiMeshInstance3D
	assert_true(discs != null, "discs present")
	if discs != null:
		assert_eq(discs.multimesh.instance_count,
				8 + n.placeholder_ids.size())
		for id: String in NpcStaging.ROUTES:
			for leg: Array in NpcStaging.ROUTES[id]:
				assert_true(discs.custom_aabb.has_point(
						(leg[0] as Vector3) + Vector3(0, 0.02, 0)),
						id + " disc bounds cover POI")
	n.queue_free()


func test_talk_freeze_and_logic_lod_hold() -> void:
	var n := _npcs()
	n.tick_animation(12.0)
	n.set_talk_freeze("villager_man", true)
	assert_true(n.is_talk_frozen("villager_man"), "frozen")
	var held: Vector3 = n.npc_world_pos("villager_man")
	n.tick_animation(40.0)
	assert_true(n.npc_world_pos("villager_man").distance_to(held)
			< 0.1, "talk-frozen body holds (bob only)")
	n.set_talk_freeze("villager_man", false)
	assert_true(not n.is_talk_frozen("villager_man"), "released")
	# Far focus: logic LOD holds movers at home, no route advance.
	var n2 := _npcs()
	n2.tick_animation(30.0, Vector3(200, 0, 200))
	assert_true(n2.npc_world_pos("villager_woman").distance_to(
			NpcStaging.STAGED["villager_woman"]) < 0.1,
			"far mover LOD-held at home")
	n.queue_free()
	n2.queue_free()
