extends AutoworkTest
## CAST8-04 (maker lane): detailed-NPC walk playback + ambient
## walk-vs-idle by speed. The 6 detailed sets author walk only
## s/se/e/ne/n (4f); sw/w/nw play the mirror source (se/e/ne)
## with flip_h -- mirror-derived playback, NOT authored 8-dir
## completeness (contract 121 s2 asymmetry/acceptance owed).
## Named cast has no walk art: moving named NPCs keep sector
## idle, nothing invented. T3 route villagers have no sprite
## set, so their kit bodies are unchanged. Cycle6 gave the 6
## detailed ids staging routes; route sync is now also proven
## live on smith here and for all 6 in test_npc_routes_cycle6.
## Headless logic only: look/device/playtest NOT RUN.

const DETAILED := ["shrine_keeper", "guard_captain", "innkeeper",
		"scout_cartographer", "smith", "messenger_boy"]
const NAMED := ["alba", "nia", "maren"]
const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
## Expected walk anim per sector (mirror sources for nw/w/sw).
const WALK_ANIM := ["walk_s", "walk_se", "walk_e", "walk_ne",
		"walk_n", "walk_ne", "walk_e", "walk_se"]
const WALK_FLIP := [false, false, false, false, false,
		true, true, true]


func _sector_vec(sector: int, speed: float = 0.9) -> Vector3:
	var phi := deg_to_rad(float(sector) * 45.0)
	return (NpcSpriteLayer.TOWARD_CAMERA * cos(phi)
			+ NpcSpriteLayer.SCREEN_RIGHT * sin(phi)) * speed


func test_detailed_walk_inventory_5_authored_3_mirrored() -> void:
	for id: String in DETAILED:
		var frames := load(String(
				NpcSpriteLayer.SPECS[id]["path"])) as SpriteFrames
		assert_not_null(frames, id + " frames load")
		var cov := NpcSpriteLayer.walk_coverage(frames)
		assert_eq(cov["authored"], ["s", "se", "e", "ne", "n"],
				id + " authored walk dirs (5, not 8)")
		assert_eq(cov["mirrored"], ["nw", "w", "sw"],
				id + " mirror-derived walk dirs")
		assert_eq(cov["missing"], [],
				id + " every sector has a walk route")
		for dir_name: String in cov["authored"]:
			assert_eq(frames.get_frame_count(
					StringName("walk_" + dir_name)), 4,
					"%s walk_%s 4 frames" % [id, dir_name])
		for dir_name: String in ["nw", "w", "sw"]:
			assert_false(frames.has_animation(
					StringName("walk_" + dir_name)),
					"%s no authored walk_%s (mirror only)"
					% [id, dir_name])
		# Idle completeness gap stays visible: contract
		# background idle is 2f/dir; only s carries 2.
		assert_eq(frames.get_frame_count(&"idle_s"), 2,
				id + " idle_s 2 frames")
		for dir_name: String in ["se", "e", "ne", "n", "nw",
				"w", "sw"]:
			assert_eq(frames.get_frame_count(
					StringName("idle_" + dir_name)), 1,
					"%s idle_%s single frame (gap)"
					% [id, dir_name])


func test_named_walk_absent_not_invented() -> void:
	for id: String in NAMED:
		var frames := load(String(
				NpcSpriteLayer.SPECS[id]["path"])) as SpriteFrames
		var cov := NpcSpriteLayer.walk_coverage(frames)
		assert_eq(cov["authored"], [], id + " no authored walk")
		assert_eq(cov["mirrored"], [], id + " no mirrored walk")
		assert_eq(cov["missing"], DIRS,
				id + " all walk dirs missing (honest)")
		for sector in 8:
			assert_eq(NpcSpriteLayer.anim_for(
					frames, "sector8", sector, false, true),
					StringName("idle_" + DIRS[sector]),
					"%s moving sector %d idles, no fake walk"
					% [id, sector])
			assert_false(NpcSpriteLayer.anim_flip_for(
					frames, "sector8", sector, false, true),
					"%s never flips, sector %d" % [id, sector])


func test_walk_anim_and_flip_per_sector() -> void:
	var frames := load(String(
			NpcSpriteLayer.SPECS["smith"]["path"])) as SpriteFrames
	for sector in 8:
		assert_eq(NpcSpriteLayer.anim_for(
				frames, "sector8", sector, false, true),
				StringName(WALK_ANIM[sector]),
				"smith moving sector %s" % DIRS[sector])
		assert_eq(NpcSpriteLayer.anim_flip_for(
				frames, "sector8", sector, false, true),
				WALK_FLIP[sector],
				"smith flip sector %s" % DIRS[sector])
		assert_eq(NpcSpriteLayer.anim_for(
				frames, "sector8", sector, false, false),
				StringName("idle_" + DIRS[sector]),
				"smith stopped sector %s idles" % DIRS[sector])
		assert_false(NpcSpriteLayer.anim_flip_for(
				frames, "sector8", sector, false, false),
				"smith idle never flips sector %s" % DIRS[sector])
	# Talk wins over walk; flip mode never selects walk.
	assert_eq(NpcSpriteLayer.anim_for(
			frames, "sector8", 0, true, true), &"talk",
			"talk beats walk in front arc")
	assert_eq(NpcSpriteLayer.anim_for(
			frames, "sector8", 6, true, true), &"idle_w",
			"talk facing w keeps sector idle, not walk")
	assert_false(NpcSpriteLayer.anim_flip_for(
			frames, "sector8", 6, true, true),
			"talking clears mirror flip")
	assert_eq(NpcSpriteLayer.anim_for(
			frames, "flip", 2, false, true), &"idle",
			"flip mode has no walk selection")


func test_live_bind_movement_drives_walk_idle_talk() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	layer.bind(staging, 2.07)
	layer.tick(NpcStaging.DETAILED_STAGED["smith"]
			+ NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	assert_eq(String(layer.status["smith"]), "bound",
			"smith binds on approach")
	var smith := layer.get_node("NPCSprite_smith") \
			as AnimatedSprite3D
	# Drive every sector at ambient speed: walk + mirror flip.
	for sector in 8:
		assert_true(layer.set_movement(
				"smith", _sector_vec(sector)),
				"set_movement smith sector %d" % sector)
		assert_true(layer.is_moving("smith"),
				"smith moving sector %s" % DIRS[sector])
		assert_eq(String(smith.animation), WALK_ANIM[sector],
				"smith plays %s" % WALK_ANIM[sector])
		assert_eq(smith.flip_h, WALK_FLIP[sector],
				"smith flip_h sector %s" % DIRS[sector])
	# Cycle6: smith has a staging route, so tick() route sync
	# owns his movement (manual set_movement above is the
	# non-route seam). Advance the staging clock onto a leg:
	# tick() with the player in front must keep walk, not snap
	# to face-player idle, and the sprite follows the pose.
	var leg_t := -1.0
	var scan := 0.0
	while scan < NpcStaging.route_period("smith"):
		if bool(NpcStaging.route_pose("smith", scan)["moving"]):
			leg_t = scan + 0.5
			break
		scan += 0.25
	assert_true(leg_t >= 0.0, "smith route has a travelling leg")
	staging._time = leg_t
	var pose := staging.ambient_pose("smith")
	layer.tick((pose["pos"] as Vector3)
			+ NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	assert_true(layer.is_moving("smith"),
			"route-driven smith moving on tick")
	assert_true(String(smith.animation).begins_with("walk_"),
			"travelling smith keeps walk on tick: "
			+ String(smith.animation))
	assert_almost_eq(smith.position.x,
			(pose["pos"] as Vector3).x, 0.01,
			"sprite x follows route pose")
	assert_almost_eq(smith.position.z,
			(pose["pos"] as Vector3).z, 0.01,
			"sprite z follows route pose")
	staging._time = 0.0
	# Stop: sector idle, flip cleared. First route leg heads
	# screen-east (bench -> repairer side), so last sector = e.
	layer.set_movement("smith", Vector3.ZERO)
	assert_false(layer.is_moving("smith"), "smith stopped")
	assert_eq(String(smith.animation), "idle_e",
			"smith idles in last sector")
	assert_false(smith.flip_h, "stop clears mirror flip")
	# Speed gate hysteresis: 0.15 from rest stays idle, walk
	# entered at ambient speed holds through 0.15, exits low.
	layer.set_movement("smith", _sector_vec(2, 0.15))
	assert_false(layer.is_moving("smith"),
			"0.15 m/s from rest does not start walk")
	assert_eq(String(smith.animation), "idle_e",
			"slow drift faces sector, idles")
	layer.set_movement("smith", _sector_vec(2, 0.9))
	assert_eq(String(smith.animation), "walk_e",
			"ambient speed plays authored walk_e")
	layer.set_movement("smith", _sector_vec(2, 0.15))
	assert_true(layer.is_moving("smith"),
			"0.15 m/s holds walk (exit hysteresis)")
	assert_eq(String(smith.animation), "walk_e",
			"walk held through hysteresis band")
	layer.set_movement("smith", _sector_vec(2, 0.05))
	assert_false(layer.is_moving("smith"),
			"0.05 m/s exits walk")
	assert_eq(String(smith.animation), "idle_e",
			"exit returns to sector idle")
	# Talk precedence live, then walk resumes.
	layer.set_movement("smith", _sector_vec(0, 0.9))
	assert_eq(String(smith.animation), "walk_s", "walk_s live")
	layer.set_talking("smith")
	assert_eq(String(smith.animation), "talk",
			"talk overrides walk live")
	layer.set_talking("")
	assert_eq(String(smith.animation), "walk_s",
			"walk resumes after talk")
	layer.set_movement("smith", Vector3.ZERO)
	# Named NPC moving: sector idle, never flip/walk.
	var alba := layer.get_node("NPCSprite_alba") \
			as AnimatedSprite3D
	layer.set_movement("alba", _sector_vec(2, 0.9))
	assert_true(layer.is_moving("alba"), "alba movement state")
	assert_eq(String(alba.animation), "idle_e",
			"alba moving idles (no walk art invented)")
	assert_false(alba.flip_h, "alba flip_h never set")
	layer.set_movement("alba", Vector3.ZERO)
	assert_false(layer.set_movement("nobody", Vector3.ONE),
			"unknown id refused")
	# Feet-planted placement used by ambient route sync.
	layer._place_sprite("smith", Vector3(1.0, 0.0, 2.0))
	var ps := NpcSpriteLayer.pixel_size_for(2.07)
	assert_almost_eq(smith.position.y, 176.0 * ps, 0.0001,
			"sprite feet offset preserved on move")
	assert_eq(Vector2(smith.position.x, smith.position.z),
			Vector2(1.0, 2.0), "sprite follows ground point")
	layer.queue_free()
	staging.queue_free()


func test_ambient_pose_speed_drives_walk_vs_idle() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	# Dwell at first POI: speed zero -> idle side of the gate.
	staging._time = 1.0
	var dwell := staging.ambient_pose("villager_woman")
	assert_false(bool(dwell["moving"]), "villager dwell pose")
	assert_eq(float(dwell["speed"]), 0.0, "dwell speed zero")
	# Find a travelling instant on the loop.
	var walk_t := -1.0
	var t := 0.0
	while t < NpcStaging.route_period("villager_woman"):
		if bool(NpcStaging.route_pose(
				"villager_woman", t)["moving"]):
			walk_t = t
			break
		t += 0.25
	assert_true(walk_t >= 0.0, "route has a travelling leg")
	staging._time = walk_t + 0.5
	var pose := staging.ambient_pose("villager_woman")
	assert_true(bool(pose["moving"]), "villager travelling")
	assert_almost_eq(float(pose["speed"]),
			float(NpcStaging.WALK_SPEED["villager_woman"]),
			0.0001, "ambient speed = authored walk speed")
	assert_true(float(pose["speed"])
			> NpcSpriteLayer.WALK_ENTER_SPEED_MPS,
			"ambient speed clears walk gate")
	# Velocity direction matches actual pose travel.
	var later := NpcStaging.route_pose(
			"villager_woman", walk_t + 1.5)
	var delta: Vector3 = later["pos"] - pose["pos"]
	assert_true(delta.normalized().dot(
			(pose["velocity"] as Vector3).normalized()) > 0.99,
			"ambient velocity points along the leg")
	# Talk-freeze: speed zero even mid-leg.
	staging.set_talk_freeze("villager_woman", true)
	var frozen := staging.ambient_pose("villager_woman")
	assert_eq(float(frozen["speed"]), 0.0,
			"talk-frozen ambient speed zero")
	assert_false(bool(frozen["moving"]),
			"talk-frozen ambient not moving")
	staging.set_talk_freeze("villager_woman", false)
	# Cycle6: detailed smith HAS an ambient route now — dwell
	# at home speed zero, leg speed = authored walk speed.
	staging._time = 1.0
	var smith := staging.ambient_pose("smith")
	assert_eq(float(smith["speed"]), 0.0,
			"detailed smith dwells at home, speed zero")
	assert_eq(smith["pos"], NpcStaging.DETAILED_STAGED["smith"],
			"smith dwell pose is his staged home")
	var smith_leg := -1.0
	var t2 := 0.0
	while t2 < NpcStaging.route_period("smith"):
		if bool(NpcStaging.route_pose("smith", t2)["moving"]):
			smith_leg = t2 + 0.5
			break
		t2 += 0.25
	staging._time = smith_leg
	smith = staging.ambient_pose("smith")
	assert_almost_eq(float(smith["speed"]),
			float(NpcStaging.WALK_SPEED["smith"]), 0.0001,
			"detailed smith leg speed = authored walk speed")
	staging.queue_free()
