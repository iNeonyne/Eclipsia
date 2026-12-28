extends AutoworkTest
## Candidate cast catalogue + NPC prompt: measured texture/cell/foot/
## idle/portrait contracts and scale-aware prompt placement.
## Candidate, NOT final; no substitute faces (empty portrait stays empty).
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript


func test_validate_measures_real_resources_and_passes() -> void:
	var result := CastCatalog.validate()
	assert_eq(result["status"], "candidate_not_final")
	## Integrator 2026-12-27: NPC bodies + 4 portraits wired; the two
	## legacy Elyra catalogue entries still honestly report missing.
	assert_eq((result["failures"] as Array).size(), 2)
	assert_false(result["ok"])
	var checked: Dictionary = result["checked"]
	assert_eq(checked["portraits"], 4)
	assert_eq(checked["cast"], 3)
	assert_eq(checked["animations"], 3)
	assert_eq(checked["frames"], 3)


func test_portraits_exact_size_and_no_substitute_faces() -> void:
	for speaker: String in ["elyra", "nia", "maren", "alba"]:
		assert_not_null(CastCatalog.load_portrait(speaker))
	for speaker: String in ["repairer", "trader", "stage", "nobody"]:
		assert_eq(CastCatalog.portrait_path(speaker), "")
		assert_null(CastCatalog.load_portrait(speaker))
	assert_eq(CastCatalog.speaker_name("maren"), "Maren Holt")
	assert_eq(CastCatalog.speaker_name("stage"), "")
	assert_gt(CastCatalog.check_portrait_size(Vector2(464, 464)).size(), 0)
	assert_eq(CastCatalog.check_portrait_size(
		CastCatalog.PORTRAIT_SIZE).size(), 0)


func test_every_frame_texture_matches_declared_cell() -> void:
	for cast_id: String in ["nia", "maren", "alba"]:
		var frames := CastCatalog.load_frames(cast_id)
		assert_not_null(frames)
		assert_eq(frames.get_frame_texture(&"idle", 0).get_size(),
			CastCatalog.cell_size(cast_id))
	for cast_id: String in ["elyra_dash", "elyra_legacy16"]:
		assert_null(CastCatalog.load_frames(cast_id)) ## Legacy, absent.


func test_foot_inside_cell_and_geometry_rejects_bad_pivots() -> void:
	for cast_id: String in CastCatalog.CAST:
		assert_eq(CastCatalog.check_geometry(CastCatalog.cell_size(cast_id),
			CastCatalog.foot_point(cast_id)).size(), 0)
	var cell := Vector2(200, 300)
	assert_gt(CastCatalog.check_geometry(cell, Vector2(100, 301)).size(), 0)
	assert_gt(CastCatalog.check_geometry(cell, Vector2(100, 40)).size(), 0)
	assert_gt(CastCatalog.check_geometry(cell, Vector2(10, 290)).size(), 0)
	assert_gt(CastCatalog.check_geometry(Vector2.ZERO, Vector2.ZERO).size(), 0)


func test_idle_contract_per_cast() -> void:
	for cast_id: String in ["nia", "maren", "alba"]:
		var frames := CastCatalog.load_frames(cast_id)
		assert_not_null(frames)
		## Honest static candidate: 1 frame passes, 2-frame floor fails.
		assert_eq(CastCatalog.check_idle(frames, &"idle", 1).size(), 0)
		assert_gt(CastCatalog.check_idle(frames, &"idle", 2).size(), 0)
	for cast_id: String in ["elyra_dash", "elyra_legacy16"]:
		assert_null(CastCatalog.load_frames(cast_id))


func test_check_idle_rejects_fast_static_and_non_looping() -> void:
	var frames := SpriteFrames.new()
	frames.add_animation(&"idle")
	var img := Image.create(8, 8, false, Image.FORMAT_RGBA8)
	frames.add_frame(&"idle", ImageTexture.create_from_image(img))
	frames.set_animation_speed(&"idle", 25.0) ## Dash speed posing as idle.
	frames.set_animation_loop(&"idle", false)
	assert_gt(CastCatalog.check_idle(frames, &"idle", 2).size(), 0)
	assert_gt(CastCatalog.check_idle(frames, &"missing", 2).size(), 0)
	assert_gt(CastCatalog.check_idle(null, &"idle", 2).size(), 0)


func test_foot_offset_and_prompt_position_track_cell_and_scale() -> void:
	# cycle7 256x320 diet: cell centre (128,160) - foot (128,308).
	assert_eq(CastCatalog.foot_offset("nia", 1.0), Vector2(0, 160 - 308))
	assert_eq(CastCatalog.foot_offset("unknown", 1.0), Vector2.ZERO)
	var size := Vector2(180, 36)
	var nia := CastCatalog.prompt_position("nia", 0.55, size)
	var maren := CastCatalog.prompt_position("maren", 0.55, size)
	assert_almost_eq(nia.x, -90.0, 0.001) ## Centred over the head.
	## Same candidate cell -> same prompt height; gap above the head.
	assert_almost_eq(maren.y, nia.y, 0.001)
	assert_almost_eq(nia.y + size.y,
		CastCatalog.head_top_y("nia", 0.55) - CastCatalog.PROMPT_HEAD_GAP,
		0.001)
	## Doubling world scale doubles head height (no hard-coded offset).
	assert_almost_eq(CastCatalog.head_top_y("maren", 1.1),
		CastCatalog.head_top_y("maren", 0.55) * 2.0, 0.001)
	assert_lt(CastCatalog.prompt_position("unknown", 0.55, size).y, 0.0)


func _npc(npc_id: String, trigger_id: String) -> NpcDialogueTrigger:
	var npc := NpcDialogueTrigger.new()
	add_child(npc)
	npc.setup(npc_id, trigger_id)
	return npc


func test_npc_prompt_scrim_footprint_and_proximity() -> void:
	var npc := _npc("maren", "meet_nia_maren")
	assert_false(npc.is_prompt_visible())
	assert_not_null(npc.get_node_or_null("InteractPrompt"))
	assert_not_null(npc.get_node_or_null("FootShadow"))
	var shape := npc.get_node_or_null("FootFootprint") as CollisionShape2D
	assert_not_null(shape)
	assert_eq((shape.shape as RectangleShape2D).size,
		npc.foot_footprint_size())
	assert_eq(npc.collision_layer, 0) ## Inert footprint, no physics change.
	assert_eq(npc.collision_mask, 0)
	assert_false(npc.monitoring)
	var rect := npc.prompt_rect()
	assert_gte(rect.size.x, NpcDialogueTrigger.PROMPT_MIN_WIDTH)
	assert_almost_eq(rect.position.x, -rect.size.x * 0.5, 0.001)
	assert_almost_eq(rect.position.y + rect.size.y,
		CastCatalog.head_top_y("maren", npc.world_scale)
		- CastCatalog.PROMPT_HEAD_GAP, 0.001)
	var fired: Array = []
	npc.dialogue_requested.connect(
		func(seq: String, id: String) -> void: fired.append([seq, id]))
	assert_false(npc.try_interact({})["ok"]) ## Not near yet.
	npc.set_player_position(npc.global_position + Vector2(10, 0))
	assert_true(npc.is_player_near())
	assert_true(npc.is_prompt_visible())
	## meet_nia_maren (ch1_found) requires the first fight done
	## (triggers_ch1.json): near alone must not fire it early.
	assert_false(npc.try_interact({})["ok"])
	assert_eq(fired.size(), 0)
	var verdict := npc.try_interact(
		{"flags": {"flag_ch1_first_fight_done": true}})
	assert_true(verdict["ok"])
	assert_eq(fired.size(), 1)
	assert_eq(fired[0][1], "maren")
	npc.set_player_position(npc.global_position + Vector2(5000, 0))
	assert_false(npc.is_prompt_visible())
	npc.free()


func test_npc_rebuild_and_scale_change_keep_single_prompt() -> void:
	var npc := _npc("nia", "meet_nia_maren")
	var before := npc.prompt_rect()
	npc.setup("alba", "meet_nia_maren") ## Rebuild must not stack children.
	assert_eq(npc.get_child_count(), 4)
	npc.world_scale = 1.1
	assert_eq(npc.get_child_count(), 4)
	assert_lt(npc.prompt_rect().position.y, before.position.y)
	npc.free()
