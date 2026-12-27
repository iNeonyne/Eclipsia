extends AutoworkTest
## Writer wiring (Chapter 1, non-art): boss-before-naming outro
## chain, abandon reachability, Second Bowl staging flags, Alba
## prompt truth, objective guidance, pot bark, church/Tomas absence.
## Source-contract style matches test_dialogue_trigger_coverage.gd;
## gating assertions run the real registry/quest logic.


func _main_source() -> String:
	return FileAccess.get_file_as_string("res://scripts/main.gd")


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


func test_boss_outro_replay_call_sites_exist() -> void:
	var source := _main_source()
	# Death event (direct) + naming-finish chain + load replay
	# (deferred): removing either replay reopens the soft-lock.
	assert_true(source.contains("_play_main_sequence(\"ch1_boss_outro\")"))
	assert_true(source.count(
		"_play_main_sequence.call_deferred(\"ch1_boss_outro\")") >= 2,
		"naming chain + load replay deferred outro call sites")


func test_abandon_reachable_and_pot_returns() -> void:
	var source := _main_source()
	assert_true(source.contains("SecondBowlQuest.abandon("),
		"abandon must have a gameplay call site in main.gd")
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


func test_second_bowl_staging_flags_wired() -> void:
	var source := _main_source()
	# Set on cart finish, backfilled on load, read at the sit gate:
	# complete-scene speakers are present, never teleported.
	assert_true(source.contains(
		"set_flag(\"npc_trader_at_briarford\", true)"))
	assert_true(source.contains(
		"set_flag(\"npc_repairer_at_briarford\", true)"))
	assert_true(source.contains(
		"get_flag(\"npc_trader_at_briarford\")"))
	assert_true(source.contains(
		"get_flag(\"npc_repairer_at_briarford\")"))


func test_alba_prompt_and_objective_guidance() -> void:
	var source := _main_source()
	var prompts := source.find("func _update_cast_prompts")
	assert_true(prompts >= 0)
	assert_true(source.substr(prompts, 1400).contains(
		"flag_first_meal_done"),
		"Alba prompt stays enabled for Second Bowl talk after meal")
	# Every early main beat sets the next objective; found sends
	# Elyra back west to the shrine (resonance), not to the boss.
	for beat: String in ["\"ch1_wake\":", "\"ch1_first_fight\":",
			"\"ch1_found\":", "\"ch1_boss_intro\":"]:
		assert_true(source.contains(beat), "objective case " + beat)
	assert_true(source.contains(
		"rest at the western shrine sanctuary"))


func test_pot_bark_wired_and_church_tomas_absent() -> void:
	var source := _main_source()
	assert_true(source.contains(
		"_play_side_line(\"bark_sq_west_second_bowl_elyra_pot\")"))
	for path: String in ["res://data/dialogue_ch1_main.json",
			"res://data/dialogue_sq_west_second_bowl.json",
			"res://data/dialogue/triggers_ch1.json"]:
		var text := FileAccess.get_file_as_string(path).to_lower()
		assert_false(text.contains("church"), path)
		assert_false(text.contains("tomas"), path)
