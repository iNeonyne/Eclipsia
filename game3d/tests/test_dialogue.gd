extends GdUnitTestSuite
## gdUnit4 tests for Dialogue Manager integration: DialogueState facade,
## briarford_demo.dialogue branch walk, flag -> save/load roundtrip.
## Logic only — balloon look/touch on POCO NOT RUN.

const DIALOGUE_PATH := "res://dialogue/briarford_demo.dialogue"
const TEST_DIR := "user://test_dialogue_gdunit"


func _resource() -> DialogueResource:
	return load(DIALOGUE_PATH) as DialogueResource


# Walk a cue, picking responses by substring; returns static IDs seen.
func _walk(state: DialogueState, cue: String, choices: Array) -> Array:
	var ids: Array = []
	var line: DialogueLine = await DialogueManager.get_next_dialogue_line(
			_resource(), cue, [state], DMConstants.MutationBehaviour.Wait)
	var steps := 0
	while line != null and steps < 50:
		steps += 1
		if line.static_id != "":
			ids.append(line.static_id)
		var next_id := line.next_id
		if not line.responses.is_empty():
			var pick: String = choices.pop_front() if not choices.is_empty() else ""
			var chosen: DialogueResponse = null
			for response in line.responses:
				if pick == "" or pick in response.text:
					chosen = response
					break
			assert_object(chosen).is_not_null()
			next_id = chosen.next_id
		if next_id == "" or next_id == "END":
			break
		line = await DialogueManager.get_next_dialogue_line(
				_resource(), next_id, [state], DMConstants.MutationBehaviour.Wait)
	return ids


func test_state_rejects_unknown_flag() -> void:
	var flags := {}
	var state := DialogueState.new(flags)
	assert_bool(state.set_flag("bogus_flag", "x")).is_false()
	assert_bool(state.has_flag("bogus_flag")).is_false()
	assert_str(state.flag_value("bogus_flag")).is_equal("")
	assert_int(state.rejected.size()).is_equal(3)
	assert_bool(flags.is_empty()).is_true()


func test_state_shares_flags_dictionary() -> void:
	var flags := {}
	var state := DialogueState.new(flags)
	assert_bool(state.set_flag("met_alba", "Go in")).is_true()
	assert_str(str(flags.get("met_alba", ""))).is_equal("Go in")
	assert_bool(state.has_flag("met_alba")).is_true()
	assert_bool(state.set_flag("met_alba", "  ")).is_false()
	assert_bool(state.clear_flag("met_alba")).is_true()
	assert_bool(flags.has("met_alba")).is_false()


func test_dialogue_resource_cues_and_static_ids() -> void:
	var resource := _resource()
	assert_object(resource).is_not_null()
	var cues: Array = resource.get_cues()
	for cue in ["signpost", "well", "alba"]:
		assert_bool(cue in cues).is_true()
	var static_ids: Array = []
	for key in resource.lines:
		var d: Dictionary = resource.lines[key]
		if d.get("type", "") == "dialogue":
			static_ids.append(d.get("static_id", ""))
	assert_int(static_ids.size()).is_equal(5)
	assert_bool("" in static_ids).is_false()


func test_signpost_choice_sets_flag() -> void:
	var flags := {}
	var state := DialogueState.new(flags)
	var ids := await _walk(state, "signpost", ["Head to the market"])
	assert_array(ids).is_equal(["SIGNPOST_1", "SIGNPOST_2"])
	assert_str(str(flags.get("read_signpost", ""))).is_equal("Head to the market")
	assert_bool(state.rejected.is_empty()).is_true()


func test_well_and_alba_choices_set_flags() -> void:
	var flags := {}
	var state := DialogueState.new(flags)
	assert_array(await _walk(state, "well", ["Leave it"])).is_equal(["WELL_1"])
	assert_str(str(flags.get("well_ribbon", ""))).is_equal("Leave it")
	assert_array(await _walk(state, "alba", ["Not yet"])) \
			.is_equal(["ALBA_HEARTH_1", "ALBA_HEARTH_2"])
	assert_str(str(flags.get("met_alba", ""))).is_equal("Not yet")


func test_dialogue_flag_survives_save_load() -> void:
	var flags := {}
	var state := DialogueState.new(flags)
	await _walk(state, "signpost", ["Rest a moment"])
	var saves := SaveSystem.new(TEST_DIR)
	saves.reset_slot(0)
	var r := saves.save_slot(0, SaveSystem.make_state(
			Vector3(-25, 0.1, 5.6), 0.0, flags, "briarford_demo"))
	assert_bool(r["ok"]).is_true()
	r = saves.load_slot(0)
	assert_bool(r["ok"]).is_true()
	assert_str(str(r["data"]["flags"].get("read_signpost", ""))) \
			.is_equal("Rest a moment")
	saves.reset_slot(0)
