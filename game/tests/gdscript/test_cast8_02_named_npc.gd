extends AutoworkTest
## CAST8-02 (maker lane): Alba/Nia/Maren sector8 wiring on their
## existing *_cast8dir_spriteframes.tres sets (idle 8x4, talk
## 8x6, no walk art — none invented). Proves: SPECS point at the
## cast8dir sets in sector8 mode, all 8 sectors select the
## matching idle_<dir>/talk_<dir>, a live bind + tick() drive
## drives the sprite through every sector with flip_h never set,
## partial talk_<dir> sets are rejected whole, the detailed
## plain-talk sector8 route still validates/talks front-arc
## only, and ids without an 8-dir set keep the flip fallback.
## Headless logic only: look/device/playtest NOT RUN.

const NAMED := ["alba", "nia", "maren",
		"millow_repairer", "ford_trader"] # +cycle19
const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]


## World vector facing sector i (screen-relative, 2 m long):
## phi from TOWARD_CAMERA toward SCREEN_RIGHT, as sector_for().
func _sector_vec(sector: int) -> Vector3:
	var phi := deg_to_rad(float(sector) * 45.0)
	return (NpcSpriteLayer.TOWARD_CAMERA * cos(phi)
			+ NpcSpriteLayer.SCREEN_RIGHT * sin(phi)) * 2.0


func test_named_specs_are_sector8_cast8dir() -> void:
	for id: String in NAMED:
		var spec: Dictionary = NpcSpriteLayer.SPECS[id]
		assert_eq(String(spec["facing_mode"]), "sector8",
				id + " sector8, not flip")
		assert_true(String(spec["path"]).ends_with(
				id + "_cast8dir_spriteframes.tres"),
				id + " wired to cast8dir set: " + String(spec["path"]))
		assert_true(ResourceLoader.exists(String(spec["path"])),
				id + " cast8dir set exists")
	# Cycle19 figure_px measured from the candidate masters.
	assert_eq(int(NpcSpriteLayer.SPECS["millow_repairer"]
			["figure_px"]), 325, "millow figure_px")
	assert_eq(int(NpcSpriteLayer.SPECS["ford_trader"]
			["figure_px"]), 313, "ford figure_px")
	# CAST8-08 G3: villager route rows are sector8 already, so
	# a landed set needs row values only (path/figure_px), no
	# facing-mode switch; still no set today, kit bodies stay.
	for id: String in ["villager_woman", "villager_man",
			"villager_child"]:
		var spec: Dictionary = NpcSpriteLayer.SPECS[id]
		assert_eq(String(spec["facing_mode"]), "sector8",
				id + " sector8 seam ready for a landed set")
		assert_eq(String(spec["path"]), "",
				id + " still no sprite set")


func test_cast8dir_sets_carry_idle_and_talk_8dir_no_walk() -> void:
	var layer := NpcSpriteLayer.new()
	for id: String in NAMED:
		var frames := load(String(
				NpcSpriteLayer.SPECS[id]["path"])) as SpriteFrames
		assert_not_null(frames, id + " frames load")
		assert_eq(layer._validate_frames(frames, "sector8"), "",
				id + " validates as sector8")
		assert_eq(layer._validate_frames(frames, "flip"),
				"missing_anim:idle",
				id + " cast8dir set has no plain idle (flip n/a)")
		assert_false(frames.has_animation(&"idle"),
				id + " no plain idle anim")
		assert_false(frames.has_animation(&"talk"),
				id + " no plain talk anim")
		for dir_name: String in DIRS:
			var idle := StringName("idle_" + dir_name)
			var talk := StringName("talk_" + dir_name)
			assert_eq(frames.get_frame_count(idle), 4,
					"%s %s 4 frames" % [id, idle])
			assert_eq(frames.get_frame_count(talk), 6,
					"%s %s 6 frames" % [id, talk])
			assert_eq(frames.get_frame_texture(idle, 0).get_size(),
					Vector2(256, 384), "%s %s cell" % [id, idle])
			assert_false(frames.has_animation(
					StringName("walk_" + dir_name)),
					"%s no walk_%s art (not invented)"
					% [id, dir_name])
	layer.free()


func test_sector_selection_all_8_sectors() -> void:
	assert_eq(NpcSpriteLayer.SECTOR_DIRS, DIRS,
			"sector order s,se,e,ne,n,nw,w,sw")
	for sector in 8:
		assert_eq(NpcSpriteLayer.sector_for(_sector_vec(sector)),
				sector, "sector_for centre vector %d -> %s"
				% [sector, DIRS[sector]])
	for id: String in NAMED:
		var frames := load(String(
				NpcSpriteLayer.SPECS[id]["path"])) as SpriteFrames
		for sector in 8:
			assert_eq(NpcSpriteLayer.anim_for(
					frames, "sector8", sector, false),
					StringName("idle_" + DIRS[sector]),
					"%s idle sector %d" % [id, sector])
			assert_eq(NpcSpriteLayer.anim_for(
					frames, "sector8", sector, true),
					StringName("talk_" + DIRS[sector]),
					"%s talk sector %d (full 8-dir talk)"
					% [id, sector])


func test_partial_talk_dir_set_rejected_whole() -> void:
	var layer := NpcSpriteLayer.new()
	var frames := (load(String(NpcSpriteLayer.SPECS["alba"]["path"]))
			as SpriteFrames).duplicate() as SpriteFrames
	frames.remove_animation(&"talk_n")
	assert_eq(layer._validate_frames(frames, "sector8"),
			"missing_anim:talk_n",
			"partial talk_<dir> falls back whole, never pops")
	layer.free()


func test_detailed_plain_talk_route_unchanged() -> void:
	# Detailed lane: idle_<dir> + plain S-facing talk only.
	var layer := NpcSpriteLayer.new()
	var frames := load(String(
			NpcSpriteLayer.SPECS["smith"]["path"])) as SpriteFrames
	assert_eq(layer._validate_frames(frames, "sector8"), "",
			"detailed set still validates as sector8")
	assert_eq(NpcSpriteLayer.anim_for(frames, "sector8", 0, true),
			&"talk", "detailed talks in front arc (s)")
	assert_eq(NpcSpriteLayer.anim_for(frames, "sector8", 1, true),
			&"talk", "detailed talks in front arc (se)")
	assert_eq(NpcSpriteLayer.anim_for(frames, "sector8", 4, true),
			&"idle_n", "detailed facing away keeps sector idle")
	assert_eq(NpcSpriteLayer.anim_for(frames, "flip", 4, true),
			&"talk", "flip fallback talk pair unchanged")
	assert_eq(NpcSpriteLayer.anim_for(frames, "flip", 4, false),
			&"idle", "flip fallback idle pair unchanged")
	layer.free()


func test_bind_and_tick_drive_named_through_8_sectors() -> void:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	var status := layer.bind(staging, 2.07)
	for id: String in NAMED:
		assert_eq(String(status[id]), "bound",
				id + " binds on cast8dir set")
		var spr := layer.get_node_or_null(
				"NPCSprite_" + id) as AnimatedSprite3D
		assert_not_null(spr, id + " sprite spawned")
		assert_true(String(spr.animation).begins_with("idle_"),
				id + " starts on a sector idle: "
				+ String(spr.animation))
		assert_false(spr.flip_h, id + " flip_h untouched at bind")
	# Cycle4 lazy-bind: detailed ids defer at bind() with no
	# focus; approaching binds them (sector8 route unchanged).
	assert_eq(String(status["smith"]), "lazy:unbound",
			"detailed sector8 id deferred until approached")
	layer.tick(NpcStaging.DETAILED_STAGED["smith"]
			+ NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	assert_eq(String(layer.status["smith"]), "bound",
			"detailed sector8 id binds on approach")
	var smith := layer.get_node_or_null(
			"NPCSprite_smith") as AnimatedSprite3D
	assert_not_null(smith, "smith sprite spawned on approach")
	assert_eq(String(smith.animation), "idle_s",
			"smith sector idle after lazy bind")
	assert_eq(String(status["millow_repairer"]), "bound",
			"millow binds cast8dir set (cycle19)")
	assert_eq(String(status["ford_trader"]), "bound",
			"ford binds cast8dir set (cycle19)")
	assert_eq(String(status["villager_woman"]),
			"kit_fallback:no_detailed_sprite",
			"no-set villager keeps kit fallback")
	# Drive Alba's focus around all 8 sector centres (adjacent
	# 45-degree steps clear the 7.5-degree hysteresis band).
	var alba := layer.get_node("NPCSprite_alba") as AnimatedSprite3D
	var ground: Vector3 = NpcStaging.STAGED["alba"]
	for sector in 8:
		layer.tick(ground + _sector_vec(sector))
		assert_eq(String(alba.animation), "idle_" + DIRS[sector],
				"alba tick sector %d" % sector)
		assert_false(alba.flip_h,
				"alba flip_h never set, sector %d" % sector)
	# Talk follows the faced sector, including facing away (n):
	# no snap-around to a front talk pose.
	layer.set_talking("alba")
	assert_eq(String(alba.animation), "talk_sw",
			"alba talks in current sector (sw)")
	layer.tick(ground + _sector_vec(4))
	assert_eq(String(alba.animation), "talk_n",
			"alba talks facing away (talk_n, not snapped)")
	assert_false(alba.flip_h, "alba flip_h never set while talking")
	layer.set_talking("")
	assert_eq(String(alba.animation), "idle_n",
			"talk end returns to sector idle")
	layer.queue_free()
	staging.queue_free()
