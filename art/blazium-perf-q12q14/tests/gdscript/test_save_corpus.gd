extends AutoworkTest
## Q14 save corpus: every manifest case runs through SaveGame.validate
## (corrupt/non-dict via JSON parse first, mirroring load_state).

const MANIFEST := "res://tests/corpus/manifest.json"


func test_corpus_all_cases() -> void:
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(MANIFEST))
	assert_true(typeof(parsed) == TYPE_DICTIONARY)
	var cases: Array = parsed["cases"]
	assert_gt(cases.size(), 15)
	for c: Dictionary in cases:
		var text := FileAccess.get_file_as_string(
				"res://tests/corpus/" + String(c["file"]))
		var json := JSON.new()
		var state: Dictionary
		var ok: bool
		if json.parse(text) != OK:
			ok = false
			state = SaveGame.default_state()
		else:
			var r: Dictionary = SaveGame.validate(json.data)
			ok = bool(r["ok"])
			state = r["state"]
		assert_eq(ok, bool(c["expect_ok"]))
		for key: String in (c["expect_subset"] as Dictionary):
			var want: Variant = c["expect_subset"][key]
			if typeof(want) in [TYPE_INT, TYPE_FLOAT]:
				assert_almost_eq(float(state[key]), float(want), 0.0001)
			else:
				assert_eq(state[key], want)
		# Invariants every surviving state must hold:
		assert_eq(int(state["schema_version"]), SaveGame.SCHEMA_VERSION)
		assert_true(String(state["form"]) in SaveGame.FORMS)
		assert_true(float(state["hp"]) <= float(state["max_hp"]))


func test_corpus_special_expectations() -> void:
	# Cross-field + sanitisation cases the subset map cannot express.
	var q: Dictionary = _state("04_quest_complete.json")["quests"]["sq_west_second_bowl"]
	assert_true(bool(q["cart_home"]) and bool(q["delivered_millow"]))
	var flags: Dictionary = _state("12_bad_flag_types.json")["quest_flags"]
	assert_true(flags.has("good") and not flags.has("bad"))
	assert_eq((_state("13_seen_dedupe.json")["seen_dialogue"] as Array).size(), 2)
	assert_false(_state("17_unknown_keys_dropped.json").has("cheat_gold"))
	var bad_q: Dictionary = _state("15_bad_quest_fields.json")["quests"]["sq_west_second_bowl"]
	assert_eq(bad_q["state"], "not_offered")
	assert_eq(bad_q["pot"], "kitchen")
	assert_eq(int(bad_q["objective_index"]), 4)


func _state(file: String) -> Dictionary:
	var data: Variant = JSON.parse_string(
			FileAccess.get_file_as_string("res://tests/corpus/" + file))
	return SaveGame.validate(data)["state"]
