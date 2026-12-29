extends AutoworkTest
## UI/quest wiring 2026-12-29: KEY_BACK parity on ServiceScreen
## (was ui_cancel-only vs front-end/map/pause), map objective_pos
## alias/coercion, stable parametrised quest refusal reasons.
## Headless code proof only; Android Back on device: NOT RUN.


func test_service_screen_key_back_closes() -> void:
	var tree := Engine.get_main_loop() as SceneTree
	var service := ServiceScreen.new()
	tree.root.add_child(service)
	await tree.process_frame
	assert_true(service.open_sanctuary("western_shrine"))
	var back := InputEventKey.new()
	back.keycode = KEY_BACK
	back.pressed = true
	service._unhandled_input(back)
	assert_false(service.is_open(), "KEY_BACK must close service screen")
	# Released / unrelated keys never close it.
	assert_true(service.open_sanctuary("western_shrine"))
	back.pressed = false
	service._unhandled_input(back)
	assert_true(service.is_open())
	var other := InputEventKey.new()
	other.keycode = KEY_A
	other.pressed = true
	service._unhandled_input(other)
	assert_true(service.is_open())
	service.close()
	tree.root.remove_child(service)
	service.free()


func _pos(data: Dictionary) -> Vector2:
	return MapObjectiveJournalScreen.objective_pos_from(data)


func test_map_objective_pos_alias_and_coercion() -> void:
	assert_eq(_pos({"objective_pos": Vector2(0.6, 0.45)}),
		Vector2(0.6, 0.45))
	assert_eq(_pos({"objective_position": Vector2(0.2, 0.3)}),
		Vector2(0.2, 0.3), "alias key")
	assert_eq(_pos({"objective_position": [0.25, 0.75]}),
		Vector2(0.25, 0.75), "JSON array")
	assert_eq(_pos({"objective_pos": {"x": 0.1, "y": 0.9}}),
		Vector2(0.1, 0.9), "JSON dict")
	# Canonical wins over alias, including hiding the pin.
	assert_eq(_pos({"objective_pos": Vector2(-1, -1),
		"objective_position": Vector2(0.5, 0.5)}), Vector2(-1, -1))
	# Missing/malformed/non-finite hide, never crash; >1 clamps.
	assert_eq(_pos({}), Vector2(-1, -1))
	assert_eq(_pos({"objective_pos": "north"}), Vector2(-1, -1))
	assert_eq(_pos({"objective_pos": [0.5]}), Vector2(-1, -1))
	assert_eq(_pos({"objective_pos": Vector2(INF, 0.5)}), Vector2(-1, -1))
	assert_eq(_pos({"objective_pos": Vector2(1.4, 0.5)}), Vector2(1, 0.5))
	# Alias drives the live pin and Direction mode alike.
	var tree := Engine.get_main_loop() as SceneTree
	var screen := MapObjectiveJournalScreen.new()
	tree.root.add_child(screen)
	await tree.process_frame
	screen.set_data({"places": [], "player_pos": Vector2(0.5, 0.5),
		"objective_position": [0.5, 0.1], "marker_mode": "Full"})
	screen.open(&"map")
	assert_eq(screen._map.objective_pos, Vector2(0.5, 0.1))
	screen.close()
	tree.root.remove_child(screen)
	screen.free()


func test_quest_refusals_stable_reason_plus_parameter() -> void:
	var unknown := SecondBowlQuest.apply_choice_sets({},
		{"bogus_key": 1})
	assert_false(bool(unknown["ok"]))
	assert_eq(String(unknown["reason"]), "unknown_choice_set")
	assert_eq(String(unknown["key"]), "bogus_key")
	var bad_index := SecondBowlQuest.apply_choice_sets({},
		{"objective_index": 3})
	assert_eq(String(bad_index["reason"]),
		"unknown_objective_index_set")
	assert_eq(int(bad_index["value"]), 3)
	var bad_state := SecondBowlQuest.apply_choice_sets({},
		{"quest_state": "sideways"})
	assert_eq(String(bad_state["reason"]), "unknown_quest_state_set")
	assert_eq(String(bad_state["value"]), "sideways")
	# Out-of-order: stable reason (Ch2 parity), expected as data.
	var ch3 := Chapter3Quest.advance(
		{"chapter": 3, "quest_flags": {}},
		Chapter3Quest.F_SEVERANCE)
	assert_false(bool(ch3["ok"]))
	assert_eq(String(ch3["reason"]), "out_of_order")
	assert_eq(String(ch3["expected"]), Chapter3Quest.F_SCOUTS)
	assert_eq(String(ch3["flag"]), Chapter3Quest.F_SEVERANCE)
	var authored := ChapterAuthoring.advance(
		{"chapter": 3, "quest_flags": {}}, "flag_ch3_close_done")
	assert_false(bool(authored["ok"]))
	assert_eq(String(authored["reason"]), "out_of_order")
	assert_true(String(authored["expected"]) != "")
	assert_eq(String(authored["flag"]), "flag_ch3_close_done")
