extends AutoworkTest
## NPC routes cycle6 (CAST8-04 follow-up): the 6 detailed NPCs
## walk role-local ambient loops in Briarford, so their walk
## anims play in the shipped town via NpcSpriteLayer route
## sync. Covers route design invariants (home-anchored, dwell,
## plaza lazy-bind radius, POI/leg clearance from town props,
## buildings, ramp corridor, named posts and service prompts),
## pose movement + dwell, talk-freeze for detailed ids (incl.
## main's freeze "all"), sprite walk/idle sync + sidestep, and
## lazy-bind measuring to the live pose, not the home post.
## Leg-vs-collision was physics-probed against the model town
## in the maker lane (evidence npc-routes-cycle6; cycle7 scout
## home moved out of cottage_a collision and all detailed legs
## re-probed zero hits, evidence cycle7-fixes); the curated
## clearance table here keeps POIs/legs honest if they move.
## Headless logic only: look/device/playtest NOT RUN.

const DETAILED := ["shrine_keeper", "guard_captain", "innkeeper",
		"scout_cartographer", "smith", "messenger_boy"]
const PLAZA := Vector3(0, 0, 2)
## [pos, min leg/POI distance] town solids: well, stalls,
## crates, table, signpost, lamps, banner poles, buildings.
## Building radius is centre distance (footprints are yawed
## rects; legs were physics-probed, this is the drift guard).
const OBSTACLES := [
	[Vector3(0, 0, 0), 1.15], # well
	[Vector3(7.2, 0, -0.8), 1.0], [Vector3(-7.6, 0, 1.2), 1.0],
	[Vector3(6.0, 0, 3.8), 0.9], # market stalls
	[Vector3(9.8, 0, 2.2), 1.0], [Vector3(1.8, 0, 6.2), 1.0],
	[Vector3(-3.2, 0, 7.2), 1.2], # crates, shared table
	[Vector3(9.5, 0, 8), 0.5], # SE signpost
	[Vector3(7.5, 0, 11), 0.5], # S dressing banner (cycle7)
	[Vector3(3.8, 0, 7.5), 0.5], [Vector3(-5.8, 0, -3.2), 0.5],
	[Vector3(-7.5, 0, -3), 0.5], [Vector3(6.5, 0, 5), 0.5],
	[Vector3(-4.5, 0, 9), 0.5], # lamps
	[Vector3(4.38, 0, 4.38), 0.5], [Vector3(-4.38, 0, 4.38), 0.5],
	[Vector3(-4.38, 0, -4.38), 0.5],
	[Vector3(4.38, 0, -4.38), 0.5], # plaza banner poles
	[Vector3(0.5, 0, -9.5), 1.4], [Vector3(8.0, 0, -7.0), 1.4],
	[Vector3(-12.6, 0, 0.6), 1.4], [Vector3(-5.6, 0, 10.8), 1.4],
	[Vector3(10.2, 0, 9.6), 1.4], [Vector3(13.8, 0, -1.8), 1.4],
	[Vector3(-3.0, 0, 17.4), 1.4], # building centres
]
## Service prompts a POI may sit inside 2.6 m of, per id: the
## intended counter/bench adjacencies from placement cycle3.
const PROMPT_OK := {
	"smith": ["briarford.bench.repairer",
			"briarford.vendor.repairer"],
	"innkeeper": ["briarford.vendor.inn", "briarford.hearth.inn"],
}


func _seg_dist(p: Vector3, a: Vector3, b: Vector3) -> float:
	var ab := Vector2(b.x - a.x, b.z - a.z)
	var ap := Vector2(p.x - a.x, p.z - a.z)
	var t := clampf(ap.dot(ab) / maxf(ab.length_squared(), 0.0001),
			0.0, 1.0)
	return (ap - ab * t).length()


func _find_time(id: String, want_moving: bool,
		poi: Vector3 = Vector3.INF) -> float:
	var t := 0.0
	while t < NpcStaging.route_period(id):
		var pose := NpcStaging.route_pose(id, t)
		if bool(pose["moving"]) == want_moving and (
				poi == Vector3.INF
				or (pose["pos"] as Vector3).distance_to(poi) < 0.01):
			return t + 0.4
		t += 0.1
	return -1.0


func _make() -> Array:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	return [staging, layer]


func test_detailed_routes_design_invariants() -> void:
	var registry := InteractableRegistry.default_west()
	for id: String in DETAILED:
		assert_true(NpcStaging.ROUTES.has(id), id + " has a route")
		assert_true(NpcStaging.WALK_SPEED.has(id),
				id + " has a walk speed")
		var speed := float(NpcStaging.WALK_SPEED[id])
		assert_true(speed >= 0.8 and speed <= 1.15,
				"%s amble speed %.2f" % [id, speed])
		assert_true(speed > NpcSpriteLayer.WALK_ENTER_SPEED_MPS,
				id + " speed clears the walk gate")
		var legs: Array = NpcStaging.ROUTES[id]
		var home: Vector3 = NpcStaging.DETAILED_STAGED[id]
		assert_eq(legs[0][0], home, id + " first POI is home")
		var period := NpcStaging.route_period(id)
		assert_true(period >= 25.0 and period <= 50.0,
				"%s period %.1fs" % [id, period])
		for i in legs.size():
			var poi: Vector3 = legs[i][0]
			var dwell := float(legs[i][1])
			assert_true(dwell >= 3.0,
					"%s POI %d dwell %.0fs" % [id, i, dwell])
			if i > 0:
				assert_true(dwell <= float(legs[0][1]),
						id + " home dwell is the anchor")
			assert_true(NpcStaging.flat_gap(poi, PLAZA)
					<= NpcSpriteLayer.LAZY_BIND_RADIUS_M,
					"%s POI %d inside plaza bind radius" % [id, i])
			assert_true(NpcStaging.flat_gap(poi, home) <= 4.5,
					"%s POI %d role-local" % [id, i])
			# Never on the shrine ramp corridor / landing.
			assert_false(poi.x > -13.8 and poi.x < -11.4
					and poi.z > -9.5 and poi.z < -4.1,
					"%s POI %d off shrine ramp" % [id, i])
			for named: String in NpcStaging.NAMES:
				assert_true(NpcStaging.flat_gap(poi,
						NpcStaging.STAGED[named]) >= 1.0,
						"%s POI %d clear of %s post"
						% [id, i, named])
			for prompt_id: String in NpcStaging.SERVICE_PROMPT_IDS:
				if not registry._entries.has(prompt_id):
					continue
				var gap := NpcStaging.flat_gap(poi,
						registry._entries[prompt_id]["position"])
				if gap <= NpcStaging.PROMPT_REACHABLE_M:
					assert_true(prompt_id in
							PROMPT_OK.get(id, []),
							"%s POI %d near %s is intended"
							% [id, i, prompt_id])
			var next_poi: Vector3 = legs[(i + 1) % legs.size()][0]
			assert_true(poi.distance_to(next_poi) >= 1.2,
					"%s leg %d is a real walk" % [id, i])
			for obstacle: Array in OBSTACLES:
				assert_true(_seg_dist(obstacle[0], poi, next_poi)
						>= float(obstacle[1]),
						"%s leg %d clear of %s (%.2f m)"
						% [id, i, obstacle[0],
						_seg_dist(obstacle[0], poi, next_poi)])


func test_scout_home_clear_of_cottage() -> void:
	# Cycle7 (qc-cycle6 FAIL): old home (10.8,7.8) sat inside
	# cottage_a main collision; centre-distance table alone
	# (1.4 m) did not catch the yawed rect footprint, so pin
	# the stronger scout-specific clearances the physics
	# re-probe verified (all legs 0/41 hits, r0.30, y0.9).
	var home: Vector3 = NpcStaging.DETAILED_STAGED[
			"scout_cartographer"]
	assert_eq(home, Vector3(9.6, 0, 6.2),
			"scout home on SE junction N verge")
	assert_true(NpcStaging.flat_gap(home, Vector3(9.5, 0, 8))
			<= 2.0, "scout home by the SE signpost")
	assert_true(NpcStaging.flat_gap(home, Vector3(10.2, 0, 9.6))
			>= 3.0, "scout home clear of cottage_a centre")
	for leg: Array in NpcStaging.ROUTES["scout_cartographer"]:
		assert_true(NpcStaging.flat_gap(leg[0],
				Vector3(10.2, 0, 9.6)) >= 2.5,
				"scout POI %s clear of cottage_a" % str(leg[0]))
	assert_almost_eq(NpcStaging.route_period(
			"scout_cartographer"), 33.4, 0.1,
			"scout period after cycle7 move")


func test_route_poses_move_and_dwell() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	for id: String in DETAILED:
		var home: Vector3 = NpcStaging.DETAILED_STAGED[id]
		var max_from_home := 0.0
		var t := 0.0
		while t < NpcStaging.route_period(id):
			var pose := NpcStaging.route_pose(id, t)
			max_from_home = maxf(max_from_home,
					(pose["pos"] as Vector3).distance_to(home))
			t += 0.25
		assert_true(max_from_home > 1.5,
				"%s actually leaves home (%.1f m)"
				% [id, max_from_home])
		staging._time = _find_time(id, true)
		var walk := staging.ambient_pose(id)
		assert_true(bool(walk["moving"]), id + " leg pose moving")
		assert_almost_eq(float(walk["speed"]),
				float(NpcStaging.WALK_SPEED[id]), 0.0001,
				id + " leg speed = authored speed")
		staging._time = _find_time(id, false)
		var dwell := staging.ambient_pose(id)
		assert_false(bool(dwell["moving"]), id + " dwell pose")
		assert_eq(float(dwell["speed"]), 0.0,
				id + " dwell speed zero (idle side of gate)")
		# Placeholder body node follows the ambient pose (idle
		# bob/sway only, < 0.05 m).
		assert_true(staging.npc_world_pos(id).distance_to(
				dwell["pos"]) < 0.05,
				id + " world pos follows ambient pose")
	staging.queue_free()


func test_talk_freeze_covers_detailed() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	staging._time = _find_time("messenger_boy", true)
	var held: Vector3 = staging.ambient_pose("messenger_boy")["pos"]
	staging.set_talk_freeze("messenger_boy", true)
	assert_true(staging.is_talk_frozen("messenger_boy"),
			"detailed id talk-freezes")
	staging._time += 9.0
	var frozen := staging.ambient_pose("messenger_boy")
	assert_eq(frozen["pos"], held, "frozen walker holds mid-leg")
	assert_eq(float(frozen["speed"]), 0.0, "frozen speed zero")
	assert_false(bool(frozen["moving"]), "frozen not moving")
	staging.set_talk_freeze("messenger_boy", false)
	assert_false(staging.is_talk_frozen("messenger_boy"),
			"freeze releases")
	# Main freezes "all" for dialogue: detailed included.
	staging.set_talk_freeze("all", true)
	for id: String in DETAILED:
		assert_true(staging.is_talk_frozen(id),
				id + " frozen by freeze-all")
	staging.set_talk_freeze("all", false)
	for id: String in DETAILED:
		assert_false(staging.is_talk_frozen(id),
				id + " released by freeze-all off")
	staging.queue_free()


func test_sprite_sync_walk_dwell_sidestep() -> void:
	var pair := _make()
	var staging := pair[0] as NpcStaging
	var layer := pair[1] as NpcSpriteLayer
	layer.bind(staging, 2.07, PLAZA)
	for id: String in DETAILED:
		# Re-approach from the plaza per id: ticking focus to
		# another NPC's leg legitimately lazy-releases far ids.
		staging._time = 0.0
		layer.tick(PLAZA)
		assert_eq(String(layer.status[id]), "bound",
				id + " binds from plaza (all POIs in radius)")
		var spr := layer.get_node("NPCSprite_" + id) \
				as AnimatedSprite3D
		# Leg: walk anim engages, sprite+blob follow the pose.
		staging._time = _find_time(id, true)
		var pose := staging.ambient_pose(id)
		layer.tick((pose["pos"] as Vector3)
				+ NpcSpriteLayer.TOWARD_CAMERA * 3.0)
		assert_true(layer.is_moving(id), id + " moving on leg")
		assert_true(String(spr.animation).begins_with("walk_"),
				"%s plays walk on leg: %s" % [id, spr.animation])
		assert_almost_eq(spr.position.x,
				(pose["pos"] as Vector3).x, 0.01,
				id + " sprite x on pose")
		assert_almost_eq(spr.position.z,
				(pose["pos"] as Vector3).z, 0.01,
				id + " sprite z on pose")
		# Dwell at a non-home POI: sector idle, sprite parked.
		var poi: Vector3 = NpcStaging.ROUTES[id][1][0]
		staging._time = _find_time(id, false, poi)
		layer.tick(poi + NpcSpriteLayer.TOWARD_CAMERA * 2.0)
		assert_false(layer.is_moving(id), id + " stopped on dwell")
		assert_true(String(spr.animation).begins_with("idle_"),
				"%s idles on dwell: %s" % [id, spr.animation])
		assert_almost_eq(spr.position.x, poi.x, 0.01,
				id + " dwell sprite x")
		assert_almost_eq(spr.position.z, poi.z, 0.01,
				id + " dwell sprite z")
	# Sidestep: dwelling innkeeper yields off her POI when
	# Elyra stands on it, bounded, still idling (never blocks).
	staging._time = 1.0
	var home: Vector3 = NpcStaging.DETAILED_STAGED["innkeeper"]
	for i in 24:
		layer.tick(home + Vector3(0.5, 0, 0))
	var inn := layer.get_node("NPCSprite_innkeeper") \
			as AnimatedSprite3D
	var offset := Vector2(inn.position.x - home.x,
			inn.position.z - home.z).length()
	assert_true(offset > 0.1 and offset <= 0.56,
			"innkeeper sidesteps Elyra (%.2f m)" % offset)
	assert_true(String(inn.animation).begins_with("idle_"),
			"sidestepping innkeeper still idles")
	layer.queue_free()
	staging.queue_free()


func test_lazy_bind_follows_live_pose() -> void:
	var pair := _make()
	var staging := pair[0] as NpcStaging
	var layer := pair[1] as NpcSpriteLayer
	# Messenger dwells at his S-street POI (1.4, 11.2), 4.3 m
	# from home. Focus 15 m south of the POI is inside bind
	# radius of the pose but 17.6 m from home: binds only if
	# proximity measures to the live pose.
	var poi: Vector3 = NpcStaging.ROUTES["messenger_boy"][4][0]
	staging._time = _find_time("messenger_boy", false, poi)
	layer.bind(staging, 2.07, Vector3(100, 0, 100))
	assert_eq(String(layer.status["messenger_boy"]),
			"lazy:unbound", "messenger deferred when far")
	layer.tick(poi + Vector3(0, 0, 15))
	assert_eq(String(layer.status["messenger_boy"]), "bound",
			"messenger binds by live pose, not home")
	var spr := layer.get_node("NPCSprite_messenger_boy") \
			as AnimatedSprite3D
	assert_almost_eq(spr.position.x, poi.x, 0.01,
			"rebound sprite spawns at pose x, not home")
	assert_almost_eq(spr.position.z, poi.z, 0.01,
			"rebound sprite spawns at pose z, not home")
	# Focus 21 m north of the pose is beyond unbind radius of
	# the pose but only ~18 m from home: releases only if
	# proximity follows the pose.
	layer.tick(poi + Vector3(0, 0, -21))
	assert_eq(String(layer.status["messenger_boy"]),
			"lazy:unbound", "messenger releases by live pose")
	layer.queue_free()
	staging.queue_free()
