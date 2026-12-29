extends AutoworkTest
## Story lane: fresh save -> Second Bowl -> close through Main3D's
## real triggers (not seeded flags). Persist off: no real save touched.

var _main: Main3D


func _make_main() -> Main3D:
	var main := (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	add_child(main)
	main._ready()
	for child_name in ["GreyboxBriarford", "BriarfordModels"]:
		var child := main.get_node_or_null(child_name)
		if child != null and child.has_method("_ready"):
			child._ready()
	var greybox := main.get_node_or_null("GreyboxBriarford")
	if greybox != null:
		main._hide_greybox_duplicates(greybox)
	main._bind_hud()
	_main = main
	return main


func _finish() -> void: # real DialogueBox finish path (chain hooks)
	_main.dialogue.call("_finish", false)


func test_fresh_save_chain_to_second_bowl_and_close() -> void:
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	assert_true(bool(_main.dialogue.call("is_active")), "wake starts")
	_finish()
	assert_true(_main._flag("flag_ch1_wake_done"))
	assert_eq(_main.try_story_trigger("ch1_briarford").substr(0, 11),
			"gate_closed", "no skipping to meal")
	assert_eq(_main.try_story_trigger("ch1_first_fight"),
			"ch1_first_fight")
	_finish() # found chains automatically
	assert_true(bool(_main.dialogue.call("is_active")), "found chained")
	_finish()
	assert_true(_main._flag("flag_ch1_found_done"))
	assert_eq(_main.try_story_trigger("ch1_sanctuary"), "ch1_sanctuary")
	_finish() # naming chains; boss stages
	assert_true(bool(_main.dialogue.call("is_active")), "naming chained")
	_finish()
	assert_true(_main._flag("flag_elyra_named"))
	assert_true(_main._dummy.is_boss and _main._dummy.alive)
	assert_eq(_main.try_story_trigger("ch1_boss_intro"),
			"ch1_boss_intro")
	_finish()
	_main._on_enemy_died() # outro trigger
	assert_true(bool(_main.dialogue.call("is_active")), "outro starts")
	_finish()
	assert_true(_main._flag("flag_remnant_boss_outro_done"))
	assert_false(_main._flag("flag_region_west_open"))
	# Alba: meal -> offer -> accept -> pot.
	_main.player.global_position = _main._alba_door + Vector3.UP
	assert_eq(_main.try_alba_interact(), "ch1_briarford")
	_finish()
	assert_true(_main._flag("flag_first_meal_done"))
	assert_true(_main._flag("flag_region_west_open"))
	assert_eq(_main.try_alba_interact(), "sq_second_bowl_offer")
	_main.dialogue.emit_signal("choice_made", "choice_offer", "accept",
			{"quest_state": "active"})
	_finish()
	assert_eq(_main.try_alba_interact(), "take_pot")
	# Deliveries + cart at staging points; first errand journals trace.
	for seq in ["sq_second_bowl_millow", "sq_second_bowl_ford",
			"sq_second_bowl_cart"]:
		_main.player.global_position = \
				(Main3D.STORY_POINTS[seq] as Vector3) + Vector3.UP
		assert_eq(_main.try_story_point_interact(), seq)
		_finish()
		if seq == "sq_second_bowl_millow":
			var state: Dictionary = _main.save.get("state")
			assert_true((state["journal_unlocked"] as Array).has(
					"jrnl_sq_west_second_bowl_sanctuary_light"))
			var checked := SaveGame.validate(state)
			assert_true(bool(checked["ok"]))
			assert_true(bool((checked["state"]["quest_flags"]
					as Dictionary).get("flag_first_meal_done", false)))
	# Complete, then close advances to chapter 2 (no Ch2 dialogue).
	_main.player.global_position = _main._alba_door + Vector3.UP
	assert_eq(_main.try_alba_interact(), "sq_second_bowl_complete")
	_finish()
	assert_eq(String(_main.quest.call("quest",
			_main.save.get("state")).get("state", "")), "complete")
	assert_eq(_main.try_alba_interact(), "ch1_close")
	_finish()
	assert_eq(int((_main.save.get("state") as Dictionary)
			.get("chapter", 1)), 2)
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	_main.free()
	_main = null


func test_canon_36_2_and_ch2_dialogue_not_authorised() -> void:
	var main_data := FileAccess.get_file_as_string(
			"res://data/dialogue_ch1_main.json")
	assert_true(main_data.contains("Millow herb run"), "Nia want beat")
	assert_false(main_data.contains("sanctuary light is still lit"),
			"trace not in close")
	var index: Dictionary = JSON.parse_string(FileAccess
			.get_file_as_string("res://data/dialogue_index.json"))
	assert_true(String(index.get("ch2_dialogue", ""))
			.begins_with("MISSING"), "Ch2 dialogue unauthorised")
	assert_false(FileAccess.file_exists(
			"res://data/dialogue_ch2_main.json"))
