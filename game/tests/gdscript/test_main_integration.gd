extends AutoworkTest
## Integrator: main.tscn composition — Briarford models over greybox,
## capsule player + 12 shards, MobileHud touch dash/attack, and the
## dialogue_finished/choice_made -> Second Bowl wiring at Alba's door.
## Save load/persist are disabled via Main3D test seams: this test
## never reads or writes the player's real save.

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	add_child(main)
	# Autowork tests run off-tree: drive the _ready cascade manually
	# (children main added, then the duplicate-hide pass that in-tree
	# runs inside main._ready after the greybox has built).
	main._ready()
	# DialogueBox/MobileHud _ready need a viewport (off-tree here);
	# their in-tree composition is proven by the headless main run.
	# Dialogue start_* builds its UI pre-ready; HUD signals exist on
	# the node itself, which is what main wires.
	for child_name in ["GreyboxBriarford", "BriarfordModels"]:
		var child := main.get_node_or_null(child_name)
		if child != null and child.has_method("_ready"):
			child._ready()
	var greybox := main.get_node_or_null("GreyboxBriarford")
	if greybox != null:
		main._hide_greybox_duplicates(greybox)
	main._bind_hud()
	main._refresh_objective()
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# Off-tree test root: queue_free() never flushes before
		# Autowork counts orphans, so the whole ~3k-node main
		# subtree was reported orphaned per test. Free now.
		_main.free()
	_main = null


func test_main_composes_models_player_hud() -> void:
	_main = _make_main()
	# Cycle3 truth: 3D Briarford greybox/models deleted in the
	# Cainos pivot; main composes on the proto-ground fallback and
	# reports both layers not loaded (never fakes the town).
	assert_false(_main.greybox_loaded)
	assert_false(_main.models_loaded)
	assert_null(_main.get_node_or_null("BriarfordModels"))
	assert_null(_main.get_node_or_null("GreyboxBriarford"))
	assert_eq(_main.hidden_duplicates, 0)
	# Capsule player with exactly 12 shards, arena clamp disabled.
	assert_not_null(_main.player)
	assert_false(_main.player.is_physics_processing())
	assert_not_null(_main.player.shards)
	assert_eq(_main.player.shards.shard_count(), 12)
	# Compact HUD + dialogue + save + quest all wired.
	assert_not_null(_main.mobile_hud)
	assert_not_null(_main.dialogue)
	assert_not_null(_main.save)
	assert_not_null(_main.quest)
	assert_true(_main.dialogue.is_connected(
			"dialogue_finished", _main._on_dialogue_finished))
	assert_true(_main.dialogue.is_connected(
			"choice_made", _main._on_choice_made))
	assert_true(_main.mobile_hud.is_connected(
			"action_pressed", _main._on_touch_action))
	_free_main()


func test_touch_dash_and_attack_via_hud_signals() -> void:
	_main = _make_main()
	var player := _main.player
	player.global_position = Vector3(29.0, 0.1, 7.0) # by combat dummy
	player.facing = Vector3(0, 0, -1)
	# Touch ATK -> buffer -> main physics consumes -> dummy takes hit.
	_main.mobile_hud.emit_signal("action_pressed", &"attack")
	_main._physics_process(0.016)
	assert_eq(player.shards.state, Combat3DShardRig.State.DUAL)
	assert_true(player.last_attacked_id == 0)
	# Touch DASH -> i-frames dash through the same buffer.
	for i in 60:
		player.tick(0.016) # clear attack/dash cooldowns
	_main.mobile_hud.emit_signal("action_pressed", &"dash")
	_main._physics_process(0.016)
	assert_true(player.is_dashing())
	assert_true(player.is_invulnerable())
	_free_main()


func test_alba_interact_second_bowl_chain() -> void:
	_main = _make_main()
	# Fresh save: meal gate closed (boss outro not done) -> no fake start.
	assert_eq(_main.try_alba_interact(), "gate_closed")
	# Seed the authored chain up to the first meal.
	var state: Dictionary = _main.save.get("state")
	state["quest_flags"] = {"flag_remnant_boss_outro_done": true}
	assert_eq(_main.try_alba_interact(), "ch1_briarford")
	assert_true(bool(_main.dialogue.call("is_active")))
	# First-viewing skip guard (integrator 2026-12-28): skip is
	# refused and the meal flag is never faked.
	assert_true(bool(_main.dialogue.get("first_viewing_skip_guard")))
	assert_false(bool(_main.dialogue.call("can_skip_current")))
	_main.dialogue.call("skip")
	assert_true(bool(_main.dialogue.call("is_active")))
	assert_false(_main._flag("flag_first_meal_done"))
	# Watch it through via the finish signal path main connected;
	# seen sync then allows skip to close the box.
	_main.dialogue.emit_signal("dialogue_finished", "ch1_briarford", false)
	_main.dialogue.call("skip")
	assert_true(_main._flag("flag_first_meal_done"))
	assert_true(_main._flag("flag_region_west_open"))
	# Now the Second Bowl offer triggers at the same door.
	assert_eq(_main.try_alba_interact(), "sq_second_bowl_offer")
	# Accept choice lands through choice_made wiring.
	_main.dialogue.emit_signal("choice_made", "choice_offer", "accept",
			{"quest_state": "active"})
	assert_true(bool(_main.last_choice_result.get("ok", false)))
	_main.dialogue.emit_signal(
			"dialogue_finished", "sq_second_bowl_offer", false)
	_main.dialogue.call("skip")
	# Next interact takes Alba's pot; objective shows player text.
	assert_eq(_main.try_alba_interact(), "take_pot")
	var objectives: Array = _main.quest.call(
			"displayed_objectives", _main.save.get("state"))
	assert_eq(objectives.size(), 2) # Millow + ford, either order
	# Carrying the pot disables dash (quest data rule).
	_main.mobile_hud.emit_signal("action_pressed", &"dash")
	_main._physics_process(0.016)
	assert_false(_main.player.is_dashing())
	_free_main()


func test_six_lane_wiring_present() -> void:
	_main = _make_main()
	for node_name in ["FrontEndFlow", "WorldSystems", "AudioManager",
			"AudioDuckController", "VfxManager"]:
		assert_not_null(_main.get_node_or_null(node_name), node_name)
	assert_not_null(_main.audio_registry)
	assert_not_null(_main.surface)
	assert_not_null(_main.ch2_quest)
	for key in ["progression", "inventory", "cooking", "crafting",
			"recovery"]:
		assert_true(_main.systems.has(key), key)
	assert_true(_main.front_end.is_connected(
			"new_game_requested", _main._on_front_new_game))
	assert_true(_main.front_end.is_connected(
			"load_requested", _main._on_front_load))
	assert_true(_main.player.is_connected("died", _main._on_player_died))
	assert_eq(String(SysBalance.CONSUMABLE_MODEL), "charges")
	_free_main()


func test_front_end_new_game_and_systems_save_roundtrip() -> void:
	_main = _make_main()
	_main.slot_summaries_override = [{}, {}, {}]
	assert_eq(_main._slot_summaries().size(), 3)
	_main.front_end.emit_signal("new_game_requested", 1)
	assert_true(_main.game_started)
	assert_eq(_main.current_slot, 1)
	# Systems state rides world_deltas and survives validate().
	_main.systems["progression"].call("gain_xp", 40.0)
	_main.systems["inventory"].call("add", "barley", 2)
	_main.systems["recovery"].set("field_charges", 1)
	_main._persist() # persist disabled: sync only, no disk write
	var state: Dictionary = _main.save.get("state")
	var sys: Dictionary = (state["world_deltas"] as Dictionary)["systems"]
	assert_eq(String(sys["consumable_model"]), "charges")
	assert_eq(int(sys["flask_charges"]), 1)
	var checked: Dictionary = SaveGame.validate(state)
	assert_true(bool(checked["ok"]))
	_main._reset_systems()
	_main.save.set("state", checked["state"])
	_main._apply_loaded_state(false)
	assert_true(float(_main.systems["progression"].get("xp")) > 0.0)
	assert_eq(int(_main.systems["inventory"].call(
			"count", "barley")), 2)
	assert_eq(int(_main.systems["recovery"].call(
			"flask_charges")), 1)
	_free_main()


func test_death_respawns_at_sanctuary_and_objective_fail_retries() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = ["briarford"]
	_main.player.hp = 5.0
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(50.0)) # died -> respawn routing
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_eq(String(_main.last_respawn.get("sanctuary_id", "")), "briarford")
	assert_true(_main.player.global_position.distance_to(
			Vector3(-12.2, 2.2, -10.6)) < 0.01)
	# Objective fail: no current Second Bowl objective -> honest refusal;
	# Ch2 window routes to the Ch2 machine, flags untouched.
	var refused := _main.fail_current_objective("test")
	assert_false(bool(refused.get("ok", true)))
	state["chapter"] = 2
	var ch2 := _main.fail_current_objective("test")
	assert_true(bool(ch2.get("ok", false)), str(ch2))
	assert_true(bool(ch2.get("retry", false)))
	_free_main()


func test_world_focus_interact_and_enemy_telegraph() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	# Wake is a first viewing: finish it, then skip closes (seen).
	_main.dialogue.emit_signal("dialogue_finished", "ch1_wake", false)
	_main.dialogue.call("skip")
	# WorldSystems focus/camera wired; sanctuary rest via registry.
	assert_eq(String(_main.world_systems.get("focus_path")),
			"../ElyraProto")
	_main.player.global_position = Vector3(-12.2, 1.2, -10.6)
	_main.player.hp = 40.0
	_main._tick_world(0.3)
	assert_false(_main.last_chunk_plan.is_empty())
	assert_eq(String(_main.current_interactable.get("kind", "")),
			"sanctuary")
	assert_eq(_main.try_world_interact(), "rest:briarford")
	assert_true(_main.player.hp > 40.0)
	# Cycle16: rest opens the sanctuary service menu (input
	# gated while open); leave it before the combat checks.
	assert_true(_main.service_screen.is_open())
	_main.service_screen.close()
	# Enemy telegraph: windup marker, then strike damages in radius.
	_main.player.global_position = Vector3(27.5, 0.1, 5.0)
	_main.player.iframe_left = 0.0
	var hp_before := _main.player.hp
	_main._tick_enemy(0.016)
	assert_true(_main._dummy.telegraphing)
	for i in 60:
		_main._tick_enemy(0.016)
	assert_true(_main.player.hp < hp_before)
	# Story unlock gates (integrator 2026-12-28): Ch.1 swap/ult
	# are locked; Ch.8 swap + ult dispatch without error.
	_main.player.global_position = Vector3(4.0, 0.1, 22.0) # away
	# from dummy: proximity starts first-fight dialogue, gating ult
	assert_false(_main._on_form_swap())
	assert_eq(_main.player.form, Combat3DFormKit.Form.DUAL)
	_main.mobile_hud.emit_signal("action_pressed", &"ultimate")
	_main._physics_process(0.016)
	assert_false(_main.player.ult_active())
	var unlock_state: Dictionary = _main.save.get("state")
	unlock_state["chapter"] = 8
	assert_true(_main._on_form_swap())
	assert_eq(_main.player.form, Combat3DFormKit.Form.SWORD)
	_main.mobile_hud.emit_signal("action_pressed", &"ultimate")
	_main._physics_process(0.016)
	assert_true(_main.player.ult_active())
	assert_true(float(_main.systems["recovery"].get("ult_debt")) > 0.0)
	_free_main()


func test_early_visit_zones_and_post_meal_objective() -> void:
	_main = _make_main()
	var state: Dictionary = _main.save.get("state")
	# Solo detour to Millow before found: scene fires, seen flag
	# only, no main-chain flag, no repeat.
	state["quest_flags"] = {"flag_ch1_wake_done": true}
	_main.player.global_position = Vector3(-14.0, 0.0, 10.0)
	_main._tick_early_visit_zones()
	assert_true(bool(_main.dialogue.call("is_active")))
	_main.dialogue.call("_finish", false)
	assert_true(_main._flag("flag_early_millow_seen"))
	assert_false(_main._flag("flag_ch1_found_done"))
	_main._tick_early_visit_zones()
	assert_false(bool(_main.dialogue.call("is_active")))
	# Escort variant at Veywatch gate after found, before meal.
	state["quest_flags"] = {"flag_ch1_wake_done": true,
			"flag_ch1_found_done": true}
	_main.player.global_position = Vector3(18.0, 0.0, -14.0)
	_main._tick_early_visit_zones()
	assert_true(bool(_main.dialogue.call("is_active")))
	_main.dialogue.call("_finish", false)
	assert_true(_main._flag("flag_early_veywatch_escort_seen"))
	assert_false(_main._flag("flag_first_meal_done"))
	# Post-meal, quest not offered: objective points at Alba;
	# complete: objective is the close, never generic explore.
	state["quest_flags"] = {"flag_first_meal_done": true,
			"flag_region_west_open": true}
	assert_eq(_main._current_objective_text(),
			"Talk to Alba in Briarford.")
	var q: Dictionary = _main.quest.call("quest", state).duplicate()
	q["state"] = "complete"
	(state["quests"] as Dictionary)[
			SaveGame.QUEST_ID_SECOND_BOWL] = q
	assert_true(_main._current_objective_text().begins_with(
			"Rest at Alba's house"))
	# Story-point verb only when its gate is open (cart push).
	q["state"] = "active"
	q["pot"] = "carried"
	q["delivered_millow"] = true
	q["delivered_ford"] = true
	(state["quests"] as Dictionary)[
			SaveGame.QUEST_ID_SECOND_BOWL] = q
	_main.player.global_position = Vector3(24.5, 0.0, 2.2)
	assert_eq(_main._story_point_verb(), "PUSH")
	_main.player.global_position = Vector3(0.0, 0.0, 0.0)
	assert_eq(_main._story_point_verb(), "")
	_free_main()
