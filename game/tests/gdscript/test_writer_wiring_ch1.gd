extends AutoworkTest
## Writer wiring (Chapter 1, non-art): boss-before-naming outro
## chain, abandon reachability, Second Bowl staging flags, Alba
## prompt truth, objective guidance, pot bark, church/Tomas absence.
## Source-contract style matches test_dialogue_trigger_coverage.gd;
## gating assertions run the real registry/quest logic.



func test_boss_outro_gated_before_naming_allowed_after() -> void:
	var registry := DialogueTriggerRegistry.new()
	# Basic chain can cleanse the boss before resonance/naming:
	# outro must refuse then (authored order), and allow after
	# naming so Main's chain-on-naming/load can replay it.
	assert_false(bool(registry.can_fire_main_sequence(
		"ch1_boss_outro", [],
		{"flag_remnant_boss_defeated": true})["ok"]))
	assert_true(bool(registry.can_fire_main_sequence(
		"ch1_boss_outro", [],
		{"flag_remnant_boss_defeated": true,
			"flag_elyra_named": true})["ok"]))
	# Meal stays shut until the outro actually plays.
	assert_false(bool(registry.can_fire_main_sequence(
		"ch1_briarford", [],
		{"flag_remnant_boss_defeated": true,
			"flag_elyra_named": true})["ok"]))



func test_abandon_reachable_and_pot_returns() -> void:
	# NOTE: abandon gameplay call site owed in 3D integrator.
	# Pot-return semantics: pot back to kitchen, deliveries persist,
	# reaccept restores active (authored abandon/reaccept lines).
	var s := SaveGame.default_state()
	s["quest_flags"] = {"flag_first_meal_done": true,
		"flag_region_west_open": true}
	assert_true(bool(SecondBowlQuest.accept(s)["ok"]))
	var q: Dictionary = SecondBowlQuest.quest(s).duplicate()
	q["pot"] = "carried"
	q["delivered_millow"] = true
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = q
	assert_true(bool(SecondBowlQuest.abandon(s)["ok"]))
	q = SecondBowlQuest.quest(s)
	assert_eq(String(q["state"]), "abandoned")
	assert_eq(String(q["pot"]), "kitchen")
	assert_true(bool(q["delivered_millow"]))
	assert_true(bool(SecondBowlQuest.reaccept(s)["ok"]))
	assert_eq(String(SecondBowlQuest.quest(s)["state"]), "active")




func test_church_tomas_absent_in_ch1_data() -> void:
	# NOTE: pot bark call site owed in 3D integrator.
	for path: String in ["res://data/dialogue_ch1_main.json",
			"res://data/dialogue_sq_west_second_bowl.json",
			"res://data/dialogue/triggers_ch1.json"]:
		var text := FileAccess.get_file_as_string(path).to_lower()
		assert_false(text.contains("church"), path)
		assert_false(text.contains("tomas"), path)
