extends Node
## Headless self-test: front-end flow, map/objective/journal screen,
## HUD shard/form/cooldown row, dialogue choice polish, safe area.
## Run: blazium --headless --path . res://scenes/ui/ui_front_end_test.tscn
## Device touch / visual verdict: NOT RUN (headless logic only).

var _failures: Array[String] = []
var _checks := 0


class FakeDialogue:
	extends CanvasLayer
	signal line_shown(line_id: String, speaker: String)
	signal dialogue_finished(sequence_id: String, skipped: bool)
	var _choice_box := VBoxContainer.new()

	func _init() -> void:
		add_child(_choice_box)
		for text: String in ["Stay.", "Go east."]:
			var button := Button.new()
			button.text = text
			_choice_box.add_child(button)


func _check(name: String, ok: bool) -> void:
	_checks += 1
	if not ok:
		_failures.append(name)
	print("UI_FRONT_END_TEST %s %s" % ["PASS" if ok else "FAIL", name])


func _ready() -> void:
	_test_pure()
	await _test_front_end()
	await _test_screens_and_hud()
	await _test_choice_polish()
	get_tree().paused = false
	print("UI_FRONT_END_TEST SUMMARY checks=%d failures=%d" % [
		_checks, _failures.size()])
	get_tree().quit(0 if _failures.is_empty() else 1)


func _test_pure() -> void:
	var safe := Rect2(90, 0, 1510, 720) # notched landscape
	var panel := SafeAreaLayout.panel_rect(safe, Vector2(620, 640))
	_check("panel_inside_safe", safe.encloses(panel))
	_check("targets_floor", SafeAreaLayout.targets_ok(
		[Rect2(100, 10, 56, 56)], safe)
		and not SafeAreaLayout.targets_ok([Rect2(100, 10, 40, 56)], safe))
	_check("scale_clamped", SafeAreaLayout.clamp_scale(2.0) == 1.1
		and SafeAreaLayout.font_size(20, 0.1) >= 13)
	var summaries: Array = [{}, {"chapter": 1, "place": "Briarford",
		"playtime_sec": 3725.0, "saved_at_unix": 1798000000,
		"form": "sword"}, {"chapter": 2, "saved_at_unix": 1799000000,
		"playtime_sec": 60.0}]
	_check("most_recent_slot", FrontEndFlow.most_recent_slot(summaries) == 2)
	_check("slot_text_empty",
		FrontEndFlow.slot_summary_text({}, 0) == "Slot 1 — Empty")
	var text := FrontEndFlow.slot_summary_text(summaries[1], 1)
	_check("slot_text_fields", text.contains("Chapter 1")
		and text.contains("Briarford") and text.contains("1h 02m")
		and text.contains("Sword"))
	_check("playtime_and_date", FrontEndFlow.format_playtime(125.0) == "2m"
		and FrontEndFlow.format_saved_at(0) == ""
		and FrontEndFlow.format_saved_at(1798000000).length() == 16)
	var places: Array = [
		{"id": "shrine", "name": "Shrine", "discovered": true,
			"sanctuary": true, "current": true, "pos": Vector2(0.2, 0.5)},
		{"id": "briarford", "name": "Briarford", "discovered": true,
			"sanctuary": true, "pos": Vector2(0.6, 0.4)},
		{"id": "secret", "name": "Secret", "discovered": false,
			"sanctuary": true, "pos": Vector2(0.9, 0.9)}]
	_check("visible_places_hides_undiscovered",
		MapObjectiveJournalScreen.visible_places(places).size() == 2)
	_check("travel_rules",
		MapObjectiveJournalScreen.can_fast_travel(places[1])
		and not MapObjectiveJournalScreen.can_fast_travel(places[0])
		and not MapObjectiveJournalScreen.can_fast_travel(places[2]))
	_check("project_centre", MapObjectiveJournalScreen.project(
		Vector2(0.5, 0.5), Vector2(800, 400), 1.0, Vector2.ZERO)
		== Vector2(400, 200))
	_check("pan_clamped_at_zoom1",
		MapObjectiveJournalScreen.clamp_pan(Vector2(99, 99),
			Vector2(800, 400), 1.0) == Vector2.ZERO)
	_check("direction_words",
		MapObjectiveJournalScreen.objective_direction_text(
			Vector2(0.2, 0.5), Vector2(0.8, 0.5), "Direction")
			== "Objective: east."
		and MapObjectiveJournalScreen.objective_direction_text(
			Vector2(0.2, 0.5), Vector2(0.8, 0.5), "Off") == "")
	_check("shard_pips", CompactHud.shard_pips(9, 12)
		== "◆◆◆◆◆◆◆◆◆◇◇◇" and CompactHud.shard_pips(99, 12).length() == 12)
	_check("cooldown_text", CompactHud.format_cooldowns({
		&"skill_2": {"ready": 0.5, "locked": false},
		&"ultimate": {"ready": 0.0, "locked": true}})
		== "SK1 ✓  SK2 50%  SK3 ✓  ULT LOCK")
	_check("form_id_int", CompactHud.form_id(2) == "scythe"
		and CompactHud.form_id("sword") == "sword")
	_check("choice_helpers",
		DialogueChoicePolish.numbered_label(1, "Go.") == "2. Go."
		and DialogueChoicePolish.key_index(KEY_3) == 2
		and DialogueChoicePolish.key_index(KEY_A) == -1
		and DialogueChoicePolish.targets_ok([64.0, 72.0])
		and not DialogueChoicePolish.targets_ok([48.0]))
	var geo := CompactHud.layout_for(Rect2(0, 0, 1280, 720))
	_check("hud_strip_below_plate",
		(geo["cooldown_strip"] as Rect2).position.y
			>= (geo["plate"] as Rect2).end.y
		and (geo["plate"] as Rect2).encloses(geo["shard_label"])
		and not (geo["chip"] as Rect2).intersects(geo["cooldown_strip"]))


func _test_front_end() -> void:
	var flow := FrontEndFlow.new()
	add_child(flow)
	await get_tree().process_frame
	var seen: Array[String] = []
	flow.continue_requested.connect(
		func(slot: int) -> void: seen.append("continue:%d" % slot))
	flow.new_game_requested.connect(
		func(slot: int) -> void: seen.append("new:%d" % slot))
	flow.load_requested.connect(
		func(slot: int) -> void: seen.append("load:%d" % slot))
	flow.delete_slot_requested.connect(
		func(slot: int) -> void: seen.append("delete:%d" % slot))
	flow.settings_requested.connect(
		func() -> void: seen.append("settings"))
	flow.set_slot_summaries([{}, {"chapter": 1, "place": "Briarford",
		"saved_at_unix": 1798000000, "playtime_sec": 600.0}, {}])
	flow.show_title()
	_check("title_shows", flow.screen() == &"title" and flow.is_showing())
	_check("back_at_title_stays", not flow.handle_back()
		and flow.screen() == &"title")
	flow._show(&"slots_new")
	flow._pick_new_slot(0, false)
	flow._pick_new_slot(1, true) # occupied -> confirm, no signal yet
	_check("overwrite_needs_confirm", seen == ["new:0"]
		and flow.screen() == &"confirm")
	_check("confirm_back_to_slots", flow.handle_back()
		and flow.screen() == &"slots_new")
	flow._pick_new_slot(1, true)
	flow._build_confirm()
	# Press the confirm button (first in body).
	(flow._body.get_child(0) as Button).pressed.emit()
	_check("overwrite_confirmed", seen == ["new:0", "new:1"])
	flow._show(&"slots_load")
	flow._ask_confirm(&"delete", 1)
	(flow._body.get_child(0) as Button).pressed.emit()
	_check("delete_confirmed", seen.has("delete:1")
		and flow.screen() == &"slots_load")
	flow.hide_flow()
	_check("flow_hidden", not flow.is_showing())
	remove_child(flow)
	flow.free()


func _test_screens_and_hud() -> void:
	var mobile := MobileHud.new()
	add_child(mobile)
	await get_tree().process_frame
	await get_tree().process_frame
	mobile.set_screen_data({
		"places": [
			{"id": "shrine", "name": "Western shrine",
				"discovered": true, "sanctuary": true, "current": true,
				"pos": Vector2(0.25, 0.55)},
			{"id": "briarford", "name": "Briarford",
				"discovered": true, "sanctuary": true,
				"pos": Vector2(0.6, 0.45)},
			{"id": "hidden", "name": "Hidden", "discovered": false,
				"sanctuary": true, "pos": Vector2(0.9, 0.2)}],
		"player_pos": Vector2(0.25, 0.55),
		"objective_pos": Vector2(0.6, 0.45),
		"marker_mode": "Full",
		"objectives": [{"id": "main", "title": "Main quest",
			"place": "Briarford", "person": "Sister Alba",
			"reason": "Rest where you were fed.", "tracked": false}],
		"journal": JournalCodex.entries(
			{"chapter": 1, "quest_flags": {"flag_first_meal_done": true},
				"journal_unlocked": [], "codex_unlocked": []}, {}),
	})
	var travelled: Array[String] = []
	var tracked: Array[String] = []
	mobile.fast_travel_requested.connect(
		func(id: String) -> void: travelled.append(id))
	mobile.objective_track_requested.connect(
		func(id: String) -> void: tracked.append(id))
	mobile.open_map()
	_check("map_opens_and_pauses", mobile.screens.is_open()
		and mobile.screens.tab() == &"map" and get_tree().paused)
	_check("map_canvas_places_filtered",
		mobile.screens._map.places.size() == 2)
	mobile.screens.fast_travel_requested.emit("briarford")
	_check("travel_signal_routed", travelled == ["briarford"])
	mobile.screens.show_tab(&"objectives")
	_check("objectives_tab", mobile.screens.tab() == &"objectives")
	mobile.screens.objective_track_requested.emit("main")
	_check("track_signal_routed", tracked == ["main"])
	mobile.screens.show_tab(&"journal")
	_check("journal_tab", mobile.screens.tab() == &"journal")
	_check("screen_back_closes", mobile.screens.handle_back()
		and not mobile.screens.is_open() and not get_tree().paused)
	# HUD shard / form / cooldown state.
	mobile.set_shards(9)
	_check("hud_shards", mobile.hud.shards() == Vector2i(9, 12)
		and mobile.hud._shard_label.text == "◆◆◆◆◆◆◆◆◆◇◇◇")
	mobile.set_form_state("sword", "scythe", 0.5)
	_check("hud_form_swap_label",
		mobile.hud._form_label.text.contains("Sword")
		and mobile.hud._form_label.text.contains("Scythe")
		and mobile.hud._form_label.text.contains("50%"))
	var ready_seen: Array[String] = []
	mobile.skill_ready.connect(
		func(action: StringName) -> void: ready_seen.append(String(action)))
	mobile.set_action_state(&"skill_2", false, 0.25)
	_check("cooldown_forwarded_to_hud_and_touch",
		mobile.hud.cooldown_text().contains("SK2 25%"))
	mobile.set_action_state(&"skill_2", false, 1.0)
	_check("skill_ready_signal", ready_seen == ["skill_2"])
	# Standalone settings from title: back closes, no pause beneath.
	mobile.pause_panel.open_settings()
	_check("settings_standalone_opens",
		mobile.pause_panel.screen() == &"settings"
		and get_tree().paused)
	_check("settings_standalone_back_closes",
		mobile.pause_panel.handle_back()
		and not mobile.pause_panel.is_open()
		and not get_tree().paused)
	remove_child(mobile)
	mobile.free()


func _test_choice_polish() -> void:
	var dialogue := FakeDialogue.new()
	add_child(dialogue)
	var polish := DialogueChoicePolish.new()
	add_child(polish)
	await get_tree().process_frame
	polish.bind(dialogue)
	var confirmed: Array[int] = []
	polish.choice_confirmed.connect(
		func(index: int) -> void: confirmed.append(index))
	dialogue.line_shown.emit("choice_1", "choice")
	await get_tree().process_frame
	await get_tree().process_frame
	_check("choices_polished", polish.choice_count() == 2
		and polish.is_showing_choices()
		and polish._buttons[0].text.contains("1. Stay.")
		and polish._buttons[0].custom_minimum_size.y >= 64.0)
	_check("choice_pick_once", polish.pick(1)
		and confirmed == [1] and not polish.pick(0)
		and polish._buttons[0].disabled)
	dialogue.dialogue_finished.emit("seq", false)
	_check("choice_clears_on_finish", polish.choice_count() == 0
		and not polish.is_showing_choices())
	remove_child(polish)
	polish.free()
	remove_child(dialogue)
	dialogue.free()
