extends AutoworkTest
## Front-end / map-journal / HUD-row / choice-polish pure logic
## (Playbooks 83/46/16/29/51). Scene-level signal routing lives in
## scenes/ui/ui_front_end_test.tscn. Device/visual: NOT RUN.
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript


func test_safe_area_panel_and_targets() -> void:
	var safe := Rect2(90, 0, 1510, 720)
	assert_true(safe.encloses(
		SafeAreaLayout.panel_rect(safe, Vector2(620, 640))))
	assert_true(SafeAreaLayout.targets_ok([Rect2(100, 10, 56, 56)], safe))
	assert_false(SafeAreaLayout.targets_ok([Rect2(100, 10, 40, 56)], safe))
	assert_eq(SafeAreaLayout.clamp_scale(2.0), 1.1)


func test_slot_summaries() -> void:
	var summaries: Array = [{}, {"chapter": 1, "place": "Briarford",
		"playtime_sec": 3725.0, "saved_at_unix": 1798000000,
		"form": "sword"}]
	assert_eq(FrontEndFlow.most_recent_slot(summaries), 1)
	assert_eq(FrontEndFlow.most_recent_slot([{}, {}]), -1)
	assert_eq(FrontEndFlow.slot_summary_text({}, 0), "Slot 1 — Empty")
	var text := FrontEndFlow.slot_summary_text(summaries[1], 1)
	assert_true(text.contains("Briarford") and text.contains("Sword"))
	assert_false(FrontEndFlow.is_occupied({"chapter": 3}))


func test_map_rules() -> void:
	var places: Array = [
		{"id": "a", "discovered": true, "sanctuary": true,
			"current": true},
		{"id": "b", "discovered": true, "sanctuary": true},
		{"id": "c", "discovered": false, "sanctuary": true}]
	assert_eq(MapObjectiveJournalScreen.visible_places(places).size(), 2)
	assert_true(MapObjectiveJournalScreen.can_fast_travel(places[1]))
	assert_false(MapObjectiveJournalScreen.can_fast_travel(places[0]))
	assert_eq(MapObjectiveJournalScreen.objective_direction_text(
		Vector2(0.5, 0.5), Vector2(0.5, 0.1), "Direction"),
		"Objective: north.")
	assert_eq(MapObjectiveJournalScreen.objective_direction_text(
		Vector2.ZERO, Vector2.ONE, "Off"), "")


func test_hud_row_formatting() -> void:
	assert_eq(CompactHud.shard_pips(12, 12), "◆".repeat(12))
	assert_eq(CompactHud.shard_pips(0, 12), "◇".repeat(12))
	assert_eq(CompactHud.format_cooldowns(
		{&"ultimate": {"ready": 0.4, "locked": false}}),
		"SK1 ✓  SK2 ✓  SK3 ✓  ULT 40%")
	assert_eq(CompactHud.form_id(0), "dual_blades")
	assert_eq(CompactHud.form_id(9), "scythe")


func test_choice_helpers() -> void:
	assert_eq(DialogueChoicePolish.numbered_label(0, "Stay."), "1. Stay.")
	assert_eq(DialogueChoicePolish.key_index(KEY_9), 8)
	assert_eq(DialogueChoicePolish.key_index(KEY_ESCAPE), -1)
	assert_true(DialogueChoicePolish.targets_ok([64.0]))
	assert_false(DialogueChoicePolish.targets_ok([56.0]))
