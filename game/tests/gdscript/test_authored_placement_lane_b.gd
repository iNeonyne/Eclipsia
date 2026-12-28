extends AutoworkTest
## Lane B cycle2: authored Ch1/Ch2 placement triggers (protect /
## choice / Cinder, explicit action, no invented dialogue), enemy
## aggro triggers, state-alternate swap plan + node application.


func _ch2_state_at_masonry() -> Dictionary:
	var state := {"chapter": 2, "quest_flags": {}}
	for event: String in ["enter_millow_route", "enter_aldenmere_ruin",
			"masonry_threat"]:
		assert_true(bool(Ch2CinderHaloQuest.on_event(state, event)["ok"]))
	return state


func test_authoring_valid_and_enemy_triggers() -> void:
	assert_eq(RegionAuthoring.validate().size(), 0,
		str(RegionAuthoring.validate()))
	# Ford pocket aggro only inside its authored radius.
	var hits := RegionAuthoring.enemy_triggers_at(Vector3(29, 0, 5))
	assert_eq(hits.size(), 1)
	assert_eq(String(hits[0]["id"]), "ch1_ford_frontline")
	assert_true(RegionAuthoring.enemy_triggers_at(
		Vector3(0, 0, 0)).is_empty()) # plaza stays clear
	# Millow pair both trigger, nearest first, under aggro cap.
	var pair := RegionAuthoring.enemy_triggers_at(Vector3(154, 0, 1))
	assert_eq(pair.size(), 2)
	assert_true(pair.size() <= RegionAuthoring.MAX_AGGRO)


func test_protect_choice_cinder_explicit_no_dialogue() -> void:
	var state := _ch2_state_at_masonry()
	var at := Vector3(204, 0, -2)
	# Proximity / wrong action never fire the choice beat.
	for action: String in ["", "enter", "shield_nia"]:
		var refused := RegionAuthoring.try_authored_action(
			state, at, action)
		assert_false(bool(refused["ok"]), action)
		assert_false(bool(refused["dialogue_started"]))
	assert_false(Ch2CinderHaloQuest.has(state,
		Ch2CinderHaloQuest.FLAG_PROTECT_CHOICE))
	# Explicit choice, then explicit shield: ordered, no dialogue.
	var choice := RegionAuthoring.try_authored_action(
		state, at, "choose_protect")
	assert_true(bool(choice["ok"]), str(choice))
	assert_eq(String(choice["sequence_id"]), "")
	assert_false(bool(choice["dialogue_started"]))
	var shield := RegionAuthoring.try_authored_action(
		state, Vector3(206, 0, -2), "shield_nia")
	assert_true(bool(shield["ok"]), str(shield))
	assert_true(Ch2CinderHaloQuest.has(state,
		Ch2CinderHaloQuest.FLAG_CINDER_HALO))
	# Verb is offered by proximity for UI, out-of-range offers none.
	assert_eq(String(RegionAuthoring.authored_trigger_at(at)
		.get("verb", "")), "Protect")
	assert_true(RegionAuthoring.authored_trigger_at(
		Vector3.ZERO).is_empty())
	# Early (Ch1) visit refused by the quest machine, not queued.
	var early := {"chapter": 1, "quest_flags": {}}
	assert_false(bool(RegionAuthoring.try_authored_action(
		early, at, "choose_protect")["ok"]))


func test_state_swap_plan_and_apply() -> void:
	var plan := RegionAuthoring.swap_plan({})
	assert_eq(plan.size(), 3)
	for row: Dictionary in plan:
		assert_false(bool(row["alternate_active"]))
	var ruined := RegionAuthoring.swap_plan(
		{"flag_ch2_masonry_threat_seen": true})
	assert_eq(String(ruined[0]["show"]),
		"ch2_aldenmere_marble_house_ruined")
	assert_eq(String(ruined[0]["hide"]),
		"ch2_aldenmere_marble_house_occupied")
	# Node application: base stub + real alternate instance, exactly
	# one visible each way, transform inherited.
	var root := Node3D.new()
	add_child(root)
	var base := Node3D.new()
	base.name = "ch2_aldenmere_marble_house_occupied"
	base.position = Vector3(10, 0, -3)
	root.add_child(base)
	var errors := RegionAuthoring.apply_state_swaps(root,
		{"flag_ch2_masonry_threat_seen": true})
	assert_eq(errors.size(), 0, str(errors))
	var alt := root.find_child(
		"ch2_aldenmere_marble_house_ruined", true, false) as Node3D
	assert_not_null(alt)
	assert_true(alt.visible)
	assert_false(base.visible)
	assert_eq(alt.position, base.position)
	RegionAuthoring.apply_state_swaps(root, {})
	assert_true(base.visible)
	assert_false(alt.visible)
	root.queue_free()
