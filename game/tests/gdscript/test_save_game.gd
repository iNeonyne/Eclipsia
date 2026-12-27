extends AutoworkTest
## Blazium Autowork unit tests — save schema validation / corrupt fallback.

func test_default_state_valid() -> void:
	var r: Dictionary = SaveGame.validate(SaveGame.default_state())
	assert_true(r["ok"])
	assert_eq(r["state"]["chapter"], 1)
	assert_eq(r["state"]["form"], "dual_blades")

func test_corrupt_non_dict_rejected_with_default() -> void:
	var r: Dictionary = SaveGame.validate("garbage")
	assert_false(r["ok"])
	assert_eq(r["state"]["schema_version"], SaveGame.SCHEMA_VERSION)

func test_second_bowl_quest_present() -> void:
	var s: Dictionary = SaveGame.default_state()
	assert_has(s["quests"], SaveGame.QUEST_ID_SECOND_BOWL)
	assert_eq(s["quests"][SaveGame.QUEST_ID_SECOND_BOWL]["state"], "not_offered")
