extends AutoworkTest
## Ch.1 non-art code/QA: HUD/input dash-lock, journal/codex hooks,
## chapter increment, bounded streaming adoption, main.gd extraction
## (telegraph pool), save pin. Run via tools/run_blazium.sh autowork.


func test_dash_lock_input_lock_cancels_dash_and_buffer() -> void:
	var elyra := Elyra.new()
	elyra.is_dashing = true
	elyra.velocity = Vector2(640.0, 0.0)
	elyra.buffer_action(&"attack")
	elyra.set_input_locked(true)
	assert_false(elyra.is_dashing)
	assert_eq(elyra.velocity, Vector2.ZERO)
	# Presses while locked never queue behind dialogue/journal.
	elyra.buffer_action(&"dash")
	elyra.set_input_locked(false)
	assert_false(elyra.is_dashing)
	elyra.free()


func test_dash_lock_hitstop_extends_existing_buffer() -> void:
	var elyra := Elyra.new()
	elyra.buffer_action(&"attack")
	var before := int(elyra._buffered[&"attack"]["expiry_frame"])
	elyra.apply_hitstop(0.1) # 6 physics frames
	var after := int(elyra._buffered[&"attack"]["expiry_frame"])
	assert_eq(after - before, 6)
	elyra.free()


func test_hud_cooldown_ready_dash_lock() -> void:
	assert_true(Hud.cooldown_ready(1.0, 0.0, false))
	assert_false(Hud.cooldown_ready(0.5, 0.6, false)) # dash on cooldown
	assert_false(Hud.cooldown_ready(1.0, 0.0, true)) # locked skill
	assert_false(Hud.cooldown_ready(1.0, 0.1, false))


func test_touch_excluded_rect_never_starts_stick() -> void:
	var touch := TouchControls.new()
	touch.size = Vector2(1280.0, 720.0)
	touch.excluded_rects = [Rect2(0.0, 0.0, 300.0, 200.0)]
	touch._on_press(0, Vector2(100.0, 100.0)) # joystick half, but HUD rect
	assert_eq(touch.joystick_vector, Vector2.ZERO)
	assert_eq(touch._joystick_touch, -1)
	touch.free()


func _side_data() -> Dictionary:
	var dialogue := DialogueBox.new()
	dialogue.load_data()
	var side := dialogue.side_quest_data()
	dialogue.free()
	return side


func test_journal_codex_locked_text_never_leaks() -> void:
	var state := SaveGame.default_state()
	var data := JournalCodex.entries(state, _side_data())
	assert_gt((data["journal"] as Array).size(), 0)
	for entry: Dictionary in data["journal"]:
		assert_false(bool(entry["unlocked"]))
		assert_eq(String(entry["text"]), "")
	for entry: Dictionary in data["codex"]:
		assert_eq(String(entry["text"]), "")
		assert_eq(String(entry["title"]), "")
	assert_false(JournalCodex.render_text(data).contains("Alba fed me"))


func test_journal_codex_unlocked_readable_past_chapter_close() -> void:
	var state := SaveGame.default_state()
	state["chapter"] = 2
	state["journal_unlocked"] = [SaveGame.JOURNAL_SECOND_BOWL_COMPLETE]
	state["codex_unlocked"] = [SaveGame.CODEX_SECOND_BOWL, "codex_future_x"]
	var data := JournalCodex.entries(state, _side_data())
	var text := JournalCodex.render_text(data)
	assert_true(text.contains("Alba fed me"))
	assert_true(text.contains("Chapter 2"))
	# Unknown future unlock preserved, not dropped.
	var ids: Array = []
	for entry: Dictionary in data["codex"]:
		ids.append(String(entry["id"]))
	assert_true(ids.has("codex_future_x"))


func test_chapter_increment_once_and_legacy_migration() -> void:
	var save := SaveGame.new()
	assert_eq(save.advance_chapter(1), 2)
	assert_eq(save.advance_chapter(1), 2) # replayed close: no skip
	assert_eq(int(save.state["chapter"]), 2)
	save.free()
	# Legacy save: close flag set, chapter still 1 -> validates to 2.
	var legacy := SaveGame.validate({"schema_version": 1, "chapter": 1,
		"quest_flags": {SaveGame.FLAG_CH1_CLOSE_DONE: true}})
	assert_eq(int(legacy["state"]["chapter"]), 2)
	# No close flag: stays Chapter 1.
	var fresh := SaveGame.validate({"schema_version": 1, "chapter": 1})
	assert_eq(int(fresh["state"]["chapter"]), 1)


func test_save_pin_exact_ids() -> void:
	assert_eq(SaveGame.PINNED_IDS["skill_dawnbrand_arc"], "dawnbrand_arc")
	assert_eq(SaveGame.PINNED_IDS["sanctuary_western_shrine"], "western_shrine")
	assert_eq(SaveGame.PINNED_IDS["sanctuary_briarford"], "briarford")
	assert_eq(SaveGame.PINNED_IDS["flag_ch1_close_done"], "flag_ch1_close_done")
	assert_eq(int(SaveGame.PINNED_IDS["schema_version"]), SaveGame.SCHEMA_VERSION)
	assert_eq(SaveGame.CODEX_SECOND_BOWL, "codex_west_alba_soup")


func test_streaming_coordinator_bounded_and_delta_mirror() -> void:
	var player := Node2D.new()
	player.position = Vector2(380.0, 860.0) # West spawn cell
	var save := SaveGame.new()
	save.state["world_deltas"] = {"pool_west_1": {"cleansed": true}}
	var coord := StreamingCoordinator.new()
	coord.bind(player, save)
	var stats := coord.stats()
	assert_gt(int(stats["resident"]), 0)
	assert_lte(int(stats["resident"]), int(stats["max_resident"]))
	assert_true(coord.core.is_resident(
		ResourceStreaming.cell_id(0, 1))) # spawn cell resident
	assert_true(bool(coord.core.get_delta("pool_west_1").get("cleansed", false)))
	assert_true(coord.set_delta("camp_road_1", {"cleared": true}))
	coord.sync_to_save()
	assert_true(bool(save.get_world_delta("camp_road_1").get("cleared", false)))
	# Teleport: far cells unload, player cell loads (hysteresis plan).
	player.position = Vector2(3200.0, 700.0)
	coord.tick_now()
	assert_true(coord.core.is_resident(ResourceStreaming.cell_id(5, 1)))
	coord.free()
	save.free()
	player.free()


func test_telegraph_pool_extraction_cap() -> void:
	var pool := TelegraphPool.new()
	var nodes: Array[Node] = []
	for i in 4:
		nodes.append(Node.new())
	assert_true(pool.try_acquire(nodes[0]))
	assert_true(pool.try_acquire(nodes[0])) # re-acquire is idempotent
	assert_true(pool.try_acquire(nodes[1]))
	assert_true(pool.try_acquire(nodes[2]))
	assert_false(pool.try_acquire(nodes[3])) # canon cap 3
	pool.release(nodes[0])
	assert_true(pool.try_acquire(nodes[3]))
	assert_eq(pool.active_count(), 3)
	for n: Node in nodes:
		n.free()
