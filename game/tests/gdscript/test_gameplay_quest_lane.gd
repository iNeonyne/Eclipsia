extends AutoworkTest
## Gameplay/Quest lane (2026-12-28): facing sectors follow movement
## in real Main3D (HD-2D controller bound by integrator hook, 12 2D
## crystals, 8-dir core / 16-sector logic), Ch1 dialogue portraits
## resolve for cast speakers, objective closes on "the light that
## stayed", save/load + sanctuary respawn round-trip. Persist OFF:
## never touches the real save slots (temp slot API only if safe).

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	main.boot_front_end = false
	add_child(main)
	main._ready()
	main._bind_hud()
	return main


func _free_main() -> void:
	for action in ["move_left", "move_right", "move_up", "move_down"]:
		Input.action_release(action)
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func test_placeholder_mc_no_elyra_art() -> void:
	# User 2026-12-29: simple shape 3D placeholder, no Elyra art.
	# McVisualConfig.USE_PLACEHOLDER on => HD-2D controller never
	# bound, placeholder shapes visible, shard visual hidden.
	_main = _make_main()
	assert_true(McVisualConfig.USE_PLACEHOLDER)
	assert_eq(_main.hd2d_status, "placeholder_mc")
	assert_null(_main.elyra_hd2d)
	assert_true(_main.player.is_placeholder_active())
	assert_true(_main.player._mesh.visible, "placeholder body visible")
	assert_false(_main.player.shards.visible, "shard art hidden")
	assert_eq(_main.player.shards.shard_count(), 12,
			"shard logic unchanged")
	_free_main()


func test_facing_sectors_follow_movement_input() -> void:
	_main = _make_main()
	# Placeholder mode: Main3D no longer auto-binds the HD-2D
	# controller, so bind it manually here -- facing-sector logic
	# itself is unchanged and still covered.
	var ctrl := (load(Main3D.ELYRA_HD2D_PATH) as Script).new() as Node3D
	ctrl.name = "ElyraHd2d"
	_main.add_child(ctrl)
	ctrl.call("bind_player", _main.player)
	_main.elyra_hd2d = ctrl
	ctrl.set("manual_mode", true)
	# Screen dirs via real InputMap -> Main3D iso axes -> player.facing
	# -> controller sector. (action, expected 16-sector name)
	var cases := [
		["move_down", "s"], ["move_right", "e"],
		["move_up", "n"], ["move_left", "w"],
	]
	for c in cases:
		Input.action_press(c[0], 1.0)
		for i in 3:
			_main._physics_process(1.0 / 60.0)
		Input.action_release(c[0])
		# Controller tick exactly as its _process does when bound.
		ctrl.call("tick", 1.0 / 60.0, _main.player.velocity,
				_main.player.facing, -1)
		assert_eq(String(ctrl.call("sector_name")), c[1],
				"sector follows " + c[0])
	# Diagonal: down+right = se; odd sector sse via direct facing.
	Input.action_press("move_down", 0.7071)
	Input.action_press("move_right", 0.7071)
	for i in 3:
		_main._physics_process(1.0 / 60.0)
	Input.action_release("move_down")
	Input.action_release("move_right")
	ctrl.call("tick", 1.0 / 60.0, _main.player.velocity,
			_main.player.facing, -1)
	assert_eq(String(ctrl.call("sector_name")), "se")
	var sse_world: Vector3 = (Main3D.SCREEN_RIGHT * sin(PI / 8.0)
			+ Main3D.SCREEN_UP * -cos(PI / 8.0)).normalized()
	ctrl.call("tick", 1.0 / 60.0, sse_world * 3.0, sse_world, -1)
	assert_eq(String(ctrl.call("sector_name")), "sse",
			"16-sector logic (odd sector, 8-dir art fallback)")
	_free_main()


func test_ch1_portraits_resolve_cast_nameplate_others() -> void:
	_main = _make_main()
	for speaker in ["elyra", "nia", "maren", "alba"]:
		var path := String(_main.dialogue.call(
				"portrait_path_for", speaker, "neutral"))
		assert_true(path != "" and ResourceLoader.exists(path),
				speaker + " portrait resolves: " + path)
	# Intentional name-plate only (no art; not silently substituted).
	for speaker in ["stage", "trader", "repairer"]:
		assert_eq(String(_main.dialogue.call(
				"portrait_path_for", speaker, "neutral")), "",
				speaker + " name-plate only")
	_free_main()


func test_objective_arrival_to_light_that_stayed() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var arrival := _main._current_objective_text()
	assert_true(arrival != "", "arrival objective shown")
	_main.dialogue.call("_finish", false)
	# Post-meal + Second Bowl complete -> close objective text.
	var state: Dictionary = _main.save.get("state")
	(state["quest_flags"] as Dictionary)["flag_first_meal_done"] = true
	var quest: Dictionary = _main.quest.call("quest", state)
	quest["state"] = "complete"
	# quest() may return a copy; write back through displayed path by
	# completing via the quest machine's own storage if needed.
	if String(_main.quest.call("quest", state).get("state", "")) \
			!= "complete":
		state["quests"] = {"sq_west_second_bowl": quest}
	assert_true(_main._current_objective_text() \
			.contains("light that stayed"),
			"close objective: " + _main._current_objective_text())
	_free_main()


func test_save_validate_roundtrip_and_respawn() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	_main.dialogue.call("_finish", false)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = ["briarford"]
	(state["quest_flags"] as Dictionary)["flag_ch1_wake_done"] = true
	var checked: Dictionary = SaveGame.validate(state)
	assert_true(bool(checked.get("ok", false)), "state validates")
	var round: Dictionary = SaveGame.validate(checked["state"])
	assert_true(bool(round.get("ok", false)), "round-trip validates")
	assert_true(bool((round["state"]["quest_flags"] as Dictionary) \
			.get("flag_ch1_wake_done", false)), "flags survive")
	# Death -> sanctuary respawn, full HP, story preserved.
	_main.player.hp = 5.0
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(50.0))
	assert_true(bool(_main.last_respawn.get("ok", false)),
			"respawn ok: " + str(_main.last_respawn))
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_true(_main.player.global_position.distance_to(
			Vector3(-12.2, 2.2, -10.6)) < 0.01, "wakes at sanctuary")
	_free_main()
