extends AutoworkTest
## CAST8-08 (maker lane): facing/dead-path cleanup from
## qc-cycle5 P3 findings G1-G4 + NPC hysteresis alignment.
## G1 empty-placeholder anims read as absent in walk_anim_for /
## anim_flip_for / walk_coverage / anim_for. G2 preset
## talk/walk before bind (or while lazy-unbound) honoured at
## bind, talk survives lazy release/rebind. G3 villager route
## rows already sector8. Hysteresis 5 deg per contract 121 s2
## (was 7.5; enemy layer already 5.0). G4 header comments are
## documentation-only, no test. Headless logic only:
## look/device/playtest NOT RUN.

const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const FAR := Vector3(500.0, 0.0, 500.0)


func _sector_vec(sector: int, speed: float = 0.9) -> Vector3:
	var phi := deg_to_rad(float(sector) * 45.0)
	return (NpcSpriteLayer.TOWARD_CAMERA * cos(phi)
			+ NpcSpriteLayer.SCREEN_RIGHT * sin(phi)) * speed


func _phi_vec(deg: float) -> Vector3:
	var phi := deg_to_rad(deg)
	return (NpcSpriteLayer.TOWARD_CAMERA * cos(phi)
			+ NpcSpriteLayer.SCREEN_RIGHT * sin(phi)) * 2.0


func _smith_frames() -> SpriteFrames:
	return (load(String(NpcSpriteLayer.SPECS["smith"]["path"]))
			as SpriteFrames).duplicate() as SpriteFrames


func test_hysteresis_is_contract_5_deg() -> void:
	assert_eq(NpcSpriteLayer.SECTOR_HYSTERESIS_DEG, 5.0,
			"NPC hysteresis = contract 121 s2 boundary +5 deg")
	assert_eq(NpcSpriteLayer.SECTOR_HYSTERESIS_DEG,
			EnemySpriteLayer.SECTOR_HYSTERESIS_DEG,
			"NPC and enemy layers share the 5 deg band")
	# Inside boundary+5: current sector holds, both sides.
	assert_eq(NpcSpriteLayer.sector_for(_phi_vec(22.5 + 4.0), 0),
			0, "22.5+4 holds s")
	assert_eq(NpcSpriteLayer.sector_for(_phi_vec(-(22.5 + 4.0)), 0),
			0, "-(22.5+4) holds s")
	# Past boundary+5 (would still hold at the old 7.5): switch.
	assert_eq(NpcSpriteLayer.sector_for(_phi_vec(22.5 + 6.0), 0),
			1, "22.5+6 switches s->se (old 7.5 band held)")
	assert_eq(NpcSpriteLayer.sector_for(_phi_vec(-(22.5 + 6.0)), 0),
			7, "-(22.5+6) switches s->sw")
	# Centres and deadzone unchanged.
	for sector in 8:
		assert_eq(NpcSpriteLayer.sector_for(
				_sector_vec(sector, 2.0)), sector,
				"centre %s unchanged" % DIRS[sector])
	assert_eq(NpcSpriteLayer.sector_for(Vector3.ZERO, 4), 4,
			"deadzone keeps current sector")


func test_empty_walk_placeholder_reads_as_absent() -> void:
	# G1: empty walk_w stub must not count as authored while
	# playback mirror-flips walk_e (the qc-cycle5 wrong-way case).
	var frames := _smith_frames()
	frames.add_animation(&"walk_w") # zero frames: placeholder
	assert_eq(frames.get_frame_count(&"walk_w"), 0,
			"walk_w placeholder is empty")
	var cov := NpcSpriteLayer.walk_coverage(frames)
	assert_eq(cov["authored"], ["s", "se", "e", "ne", "n"],
			"empty walk_w not authored in coverage")
	assert_eq(cov["mirrored"], ["nw", "w", "sw"],
			"w still mirror-derived in coverage")
	assert_eq(cov["missing"], [], "no sector loses its walk route")
	assert_eq(NpcSpriteLayer.walk_anim_for(frames, 6), &"walk_e",
			"w playback uses mirror source walk_e")
	assert_true(NpcSpriteLayer.anim_flip_for(
			frames, "sector8", 6, false, true),
			"mirror-derived w flips (not suppressed by stub)")
	assert_eq(NpcSpriteLayer.anim_for(
			frames, "sector8", 6, false, true), &"walk_e",
			"anim_for agrees: walk_e for w")
	# Empty mirror source too: no route at all, honestly missing.
	var frames2 := _smith_frames()
	frames2.remove_animation(&"walk_e")
	frames2.add_animation(&"walk_e") # empty stub
	frames2.add_animation(&"walk_w") # empty stub
	var cov2 := NpcSpriteLayer.walk_coverage(frames2)
	assert_true("e" in cov2["missing"],
			"empty walk_e stub is missing, not authored")
	assert_true("w" in cov2["missing"],
			"w missing when mirror source is an empty stub")
	assert_eq(NpcSpriteLayer.walk_anim_for(frames2, 6), &"",
			"no walk route through empty stubs")
	assert_false(NpcSpriteLayer.anim_flip_for(
			frames2, "sector8", 6, false, true),
			"no flip without a walk route")
	assert_eq(NpcSpriteLayer.anim_for(
			frames2, "sector8", 6, false, true), &"idle_w",
			"moving w idles in sector, no fabricated walk")
	# Empty talk stub: anim_for falls through, validation does
	# not read it as a partial talk_<dir> set.
	var frames3 := _smith_frames()
	frames3.add_animation(&"talk_w") # empty stub, plain talk real
	assert_eq(NpcSpriteLayer.anim_for(
			frames3, "sector8", 6, true, false), &"idle_w",
			"empty talk_w stub not selected")
	var layer := NpcSpriteLayer.new()
	assert_eq(layer._validate_frames(frames3, "sector8"), "",
			"empty talk stub does not reject the set whole")
	layer.free()


func test_preset_walk_and_talk_honoured_at_bind() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	# G2: preset before any bind. Smith walks screen-west
	# (mirror-derived walk_e + flip); alba talks.
	assert_true(layer.set_movement("smith", _sector_vec(6)),
			"preset set_movement accepted pre-bind")
	layer.set_talking("alba")
	# Bind with focus at smith's post: lazy bind happens inside
	# bind(), no tick() yet to re-assert anything.
	layer.bind(staging, 2.07,
			NpcStaging.DETAILED_STAGED["smith"])
	assert_eq(String(layer.status["smith"]), "bound",
			"smith bound at bind focus")
	var smith := layer.get_node("NPCSprite_smith") \
			as AnimatedSprite3D
	assert_true(layer.is_moving("smith"), "preset walk state kept")
	assert_eq(String(smith.animation), "walk_e",
			"preset west walk plays mirror walk_e at bind, "
			+ "not home-sector walk")
	assert_true(smith.flip_h, "preset mirror walk flips at bind")
	var alba := layer.get_node("NPCSprite_alba") \
			as AnimatedSprite3D
	assert_true(String(alba.animation).begins_with("talk_"),
			"preset talk honoured at bind: "
			+ String(alba.animation))
	assert_false(alba.flip_h, "preset talk never flips")
	layer.set_talking("")
	assert_true(String(alba.animation).begins_with("idle_"),
			"talk clear returns alba to sector idle")
	layer.free()
	staging.free()


func test_preset_talk_while_lazy_unbound_survives_rebind() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	layer.bind(staging, 2.07) # no focus: detailed deferred
	assert_eq(String(layer.status["smith"]), "lazy:unbound",
			"smith lazy-unbound before approach")
	# G2: set_talking while unbound was dropped outright.
	layer.set_talking("smith")
	var ground: Vector3 = NpcStaging.DETAILED_STAGED["smith"]
	layer.tick(ground + NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	var smith := layer.get_node_or_null("NPCSprite_smith") \
			as AnimatedSprite3D
	assert_not_null(smith, "smith binds on approach")
	assert_eq(String(smith.animation), "talk",
			"preset talk plays on lazy bind (front arc)")
	# Release far, rebind: dialogue state survives release.
	layer.tick(FAR)
	assert_null(layer.get_node_or_null("NPCSprite_smith"),
			"smith released when far")
	layer.tick(ground + NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	smith = layer.get_node_or_null("NPCSprite_smith") \
			as AnimatedSprite3D
	assert_not_null(smith, "smith rebinds on return")
	assert_eq(String(smith.animation), "talk",
			"talk survives lazy release/rebind mid-dialogue")
	layer.set_talking("")
	assert_eq(String(smith.animation), "idle_s",
			"explicit talk clear ends it after rebind")
	# Unknown speaker still clears, never stores.
	layer.set_talking("nobody")
	assert_eq(String(smith.animation), "idle_s",
			"unknown speaker id does not talk anyone")
	layer.free()
	staging.free()


func test_route_pose_walk_at_bind_without_tick() -> void:
	# A lazy (re)bind mid-leg plays the route walk immediately,
	# same class as G2: no home-sector idle frame until tick().
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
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
	assert_true(bool(pose["moving"]), "smith mid-leg at bind")
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	layer.bind(staging, 2.07, pose["pos"])
	var smith := layer.get_node_or_null("NPCSprite_smith") \
			as AnimatedSprite3D
	assert_not_null(smith, "smith bound at route pose")
	assert_true(layer.is_moving("smith"),
			"route pose speed drives moving state at bind")
	assert_true(String(smith.animation).begins_with("walk_"),
			"mid-leg bind plays walk, not home idle: "
			+ String(smith.animation))
	layer.free()
	staging.free()


func test_villager_sector8_seam_no_set_yet() -> void:
	# G3: rows ready for a landed set; today still kit fallback.
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	layer.bind(staging, 2.07)
	for id: String in ["villager_woman", "villager_man",
			"villager_child"]:
		assert_eq(String(NpcSpriteLayer.SPECS[id]["facing_mode"]),
				"sector8", id + " sector8 row")
		assert_eq(String(NpcSpriteLayer.SPECS[id]["path"]), "",
				id + " no set landed yet (none invented)")
		assert_eq(String(layer.status[id]),
				"kit_fallback:no_detailed_sprite",
				id + " kit body stays until a set lands")
		assert_null(layer.get_node_or_null("NPCSprite_" + id),
				id + " no sprite node without a set")
	# The mode the row selects really does walk: a sector8 set
	# (smith's, as shape proof) validates and selects walk.
	var frames := _smith_frames()
	assert_eq(layer._validate_frames(frames, "sector8"), "",
			"sector8 validation route ready for villager set")
	assert_eq(NpcSpriteLayer.anim_for(
			frames, "sector8", 2, false, true), &"walk_e",
			"sector8 mode selects walk (flip mode never did)")
	layer.free()
	staging.free()
