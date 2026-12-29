extends AutoworkTest
## Integrator cycle2 (maker tests, independent QC owed): story
## unlock sync into the 3D proto (load/new-game/unlock beats),
## S2/S3 skill_milestones in story_unlocks, quest_abandon_requested
## consumer, audio emit_event routing (audio-cycle2 21-row table,
## rows with a real hook). Persist off: no real save touched.
## Audio assertions read main.audio_event_history (routing attempts):
## off-tree play_cue refuses, so audibility stays NOT RUN.

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	main.boot_front_end = false
	add_child(main)
	main._ready()
	if main.mobile_hud.get("hud") == null:
		main.mobile_hud.call("_ready")
	main._bind_hud()
	_main = main
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func _state() -> Dictionary:
	return _main.save.get("state")


func _heard(event: StringName) -> bool:
	return _main.audio_event_history.has(event)


func test_story_unlocks_read_skill_milestones() -> void:
	var base := SaveGame.default_state()
	# No resonance: milestone recorded but Dawnbrand never leaks.
	base["skill_milestones"] = {"dual_blades": 2, "sword": 2,
			"scythe": 2}
	var locked := SecondBowlQuest.story_unlocks(base)
	assert_eq(int(locked["skill_slots"]["dual_blades"]), 0)
	assert_eq(int(locked["skill_slots"]["sword"]), 0)
	assert_false(SecondBowlQuest.can_use_skill(base, "dual_blades", 0))
	# Resonance + tier1 = S1+S2; tier2 = all three.
	base["quest_flags"] = {"flag_dawnbrand_resonance_done": true}
	base["skill_milestones"] = {"dual_blades": 1, "sword": 0,
			"scythe": 0}
	assert_eq(int(SecondBowlQuest.story_unlocks(base)["skill_slots"]
			["dual_blades"]), 2)
	assert_true(SecondBowlQuest.can_use_skill(base, "dual_blades", 1))
	assert_false(SecondBowlQuest.can_use_skill(base, "dual_blades", 2))
	base["skill_milestones"] = {"dual_blades": 2, "sword": 1,
			"scythe": 2}
	assert_eq(int(SecondBowlQuest.story_unlocks(base)["skill_slots"]
			["dual_blades"]), 3)
	# Sword milestone waits for Ch.2, then S2 opens (S3 still locked).
	assert_eq(int(SecondBowlQuest.story_unlocks(base)["skill_slots"]
			["sword"]), 0)
	base["chapter"] = 2
	assert_eq(int(SecondBowlQuest.story_unlocks(base)["skill_slots"]
			["sword"]), 2)
	assert_eq(int(SecondBowlQuest.story_unlocks(base)["skill_slots"]
			["scythe"]), 0)
	base["chapter"] = 4
	assert_eq(int(SecondBowlQuest.story_unlocks(base)["skill_slots"]
			["scythe"]), 3)
	# Corrupt tiers lock S2/S3, never truncate into an unlock.
	base["skill_milestones"] = {"dual_blades": 1.5, "sword": "2",
			"scythe": true}
	var dirty := SecondBowlQuest.story_unlocks(base)
	assert_eq(int(dirty["skill_slots"]["dual_blades"]), 1)
	assert_eq(int(dirty["skill_slots"]["sword"]), 1)
	assert_eq(int(dirty["skill_slots"]["scythe"]), 1)


func test_load_new_game_and_abandon_consumer() -> void:
	_make_main()
	# Load sync: Ch.2 + Sword S2 milestone reaches the proto.
	var state := _state()
	state["chapter"] = 2
	state["form"] = "sword"
	state["skill_milestones"] = {"dual_blades": 0, "sword": 1,
			"scythe": 0}
	_main._apply_loaded_state(false)
	assert_eq(_main.player.form, Combat3DFormKit.Form.SWORD)
	assert_true(_main.player.is_skill_unlocked(
			Combat3DFormKit.Form.SWORD, 1))
	assert_false(_main.player.is_skill_unlocked(
			Combat3DFormKit.Form.SWORD, 2))
	assert_false(_main.player.is_dawnbrand_unlocked())
	# New game resets proto gating to Dual-only.
	_main.front_end.emit_signal("new_game_requested", 0)
	assert_eq(_main.player.form, Combat3DFormKit.Form.DUAL)
	assert_false(_main.player.is_form_unlocked(
			Combat3DFormKit.Form.SWORD))
	assert_false(_main.player.debug_unlock_all)
	# Abandon consumer: wrong id no-op, right id abandons once.
	state = _state()
	state["quest_flags"] = {"flag_first_meal_done": true,
			"flag_region_west_open": true}
	assert_true(bool(_main.quest.call("accept", state)["ok"]))
	_main.mobile_hud.emit_signal("quest_abandon_requested",
			"sq_other")
	assert_eq(String(_main.quest.call("quest", state)["state"]),
			"active")
	_main.mobile_hud.emit_signal("quest_abandon_requested",
			"sq_west_second_bowl")
	assert_eq(String(_main.quest.call("quest", state)["state"]),
			"abandoned")
	assert_true(_heard(&"quest_update"), "quest_update")
	_main.mobile_hud.emit_signal("quest_abandon_requested",
			"sq_west_second_bowl")
	assert_true(_heard(&"ui_denied"), "second abandon refused")
	_free_main()


func test_audio_combat_routing() -> void:
	_make_main()
	var entry: Dictionary = {}
	for e: Dictionary in _main.region_enemies:
		if String(e["id"]) == "ch1_ford_frontline":
			entry = e
	assert_false(entry.is_empty())
	var enemy: Combat3DRemnantDummy = entry["node"]
	enemy.configure("frontline")
	enemy.revive()
	enemy.global_position = entry["home"]
	_main.player.global_position = (entry["home"] as Vector3) \
			+ Vector3(0, 0, 2.0)
	_main.player.hp = Combat3DPlayerProto.MAX_HP
	_main.audio_event_history.clear()
	# Aggro edge -> alert; windup grant -> per-archetype telegraph.
	_main._update_aggro_leash(0.016)
	assert_true(_heard(&"enemy_frontline_alert"), "enemy_frontline_alert")
	entry["cooldown"] = 0.0
	_main._telegraph_grant_left = 0.0
	_main._tick_one_enemy(entry, 0.016, 0)
	assert_true(enemy.telegraphing)
	assert_true(_heard(&"telegraph_frontline"), "telegraph_frontline")
	# Strike resolution -> attack; hurt -> hit; poise -> stagger.
	entry["telegraph_left"] = 0.001
	_main._tick_one_enemy(entry, 0.016, 0)
	assert_true(_heard(&"enemy_frontline_attack"), "enemy_frontline_attack")
	_main._on_enemy_hurt(5.0, 20.0, entry)
	assert_true(_heard(&"enemy_frontline_hit"), "enemy_frontline_hit")
	enemy.poise_broken.emit()
	assert_true(_heard(&"stagger_break"), "stagger_break")
	# Boss phase -> rise (not telegraph); boss poise -> stagger.
	enemy.configure("boss")
	enemy.phase_changed.emit(2)
	assert_true(_heard(&"boss_rise"), "boss_rise")
	enemy.poise_broken.emit()
	assert_true(_heard(&"boss_stagger"), "boss_stagger")
	# Death -> defeat + coin pickup + level_up on a real level.
	_main.systems["progression"].set("xp", 90.0)
	_main._on_region_enemy_died(entry)
	assert_true(_heard(&"boss_defeat"), "boss_defeat")
	assert_true(_heard(&"level_up"), "level_up")
	assert_true(_heard(&"pickup_material"), "pickup_material")
	# Dawnbrand family + ready edge + low-HP edge/re-arm.
	_main.audio_event_history.clear()
	_main._on_player_skill(Combat3DFormKit.Form.DUAL, 0, 1)
	assert_true(_heard(&"dawnbrand_cast"), "dawnbrand_cast")
	assert_true(_heard(&"dawnbrand_arc"), "dawnbrand_arc")
	assert_true(_heard(&"dawnbrand_impact"), "dawnbrand_impact")
	_main.player.apply_story_unlocks({"forms": ["dual_blades"],
			"skill_slots": {"dual_blades": 1}, "ultimate": false})
	_main.player.skill_cooldowns[0] = 0.1
	_main._tick_audio_state(0.016)
	assert_false(_heard(&"dawnbrand_ready"))
	_main.player.skill_cooldowns[0] = 0.0
	_main._tick_audio_state(0.016)
	assert_true(_heard(&"dawnbrand_ready"), "dawnbrand_ready")
	_main.player.hp = 20.0
	_main._on_player_health(20.0, Combat3DPlayerProto.MAX_HP)
	_main._on_player_health(20.0, Combat3DPlayerProto.MAX_HP)
	assert_eq(_main.audio_event_history.count(&"low_hp_warn"), 1)
	_main.player.hp = 60.0
	_main._on_player_health(60.0, Combat3DPlayerProto.MAX_HP)
	_main.player.hp = 10.0
	_main._on_player_health(10.0, Combat3DPlayerProto.MAX_HP)
	assert_eq(_main.audio_event_history.count(&"low_hp_warn"), 2)
	_free_main()


func test_audio_world_and_ui_routing() -> void:
	_make_main()
	_main.audio_event_history.clear()
	# Interact prompt edge only.
	_main._on_current_interactable({"id": "x.vendor", "kind": "vendor"})
	_main._on_current_interactable({"id": "x.vendor", "kind": "vendor"})
	assert_eq(_main.audio_event_history.count(&"interact_prompt"), 1)
	_main._on_current_interactable({})
	# Locked touch skill -> ui_denied, never buffered.
	_main.mobile_hud.emit_signal("action_pressed", &"skill_dawnbrand")
	assert_true(_heard(&"ui_denied"), "ui_denied")
	assert_eq(_main.player.skill_cooldown_left(0), 0.0)
	# Choice success -> ui_choice (defer needs meal + west open).
	_state()["quest_flags"] = {"flag_first_meal_done": true,
			"flag_region_west_open": true}
	_main._on_choice_made("c", "defer", {"quest_state": "offered"})
	assert_true(_heard(&"ui_choice"), "ui_choice")
	# Gate denied while sealed, resonance-open once flag set.
	_main.player.global_position = Vector3(48.0, 0.1, -36.0)
	_main.current_interactable = {"id": "veywatch.gate",
			"kind": "door", "verb": "Sealed"}
	assert_true(_main.try_world_interact().begins_with("blocked:"))
	assert_true(_heard(&"gate_resonance_denied"), "gate_resonance_denied")
	var state := _state()
	state["quest_flags"] = {"flag_veywatch_open": true}
	assert_eq(_main.try_world_interact(), "toggle:veywatch.gate")
	assert_true(_heard(&"gate_resonance_open"), "gate_resonance_open")
	# Services: cleanse/repair confirm, refusal denied by service.
	var inv: RefCounted = _main.systems["inventory"]
	inv.set("coin", 100)
	_main._on_service_requested("service_maren_healer", "cleanse")
	assert_true(_heard(&"sanctuary_cleanse"), "sanctuary_cleanse")
	_main._on_service_requested("vendor_briarford_repairer",
			"repair_town_object")
	assert_true(_heard(&"repair_complete"), "repair_complete")
	inv.set("coin", 0)
	_main._on_service_requested("vendor_briarford_repairer",
			"repair_town_object")
	assert_true(_heard(&"repair_denied"), "repair_denied")
	# Service-screen back path -> ui_cancel.
	_main.service_screen.closed.emit()
	assert_true(_heard(&"ui_cancel"), "ui_cancel")
	# Footstep routes through registry step_* (grass off-plaza).
	_main.player.global_position = Vector3(30.0, 0.1, 0.0)
	_main._step_accum = 1.0
	_main._tick_surface(0.016, true)
	assert_true(_heard(&"step_grass"), "step_grass")
	# Explicit-save confirm never fires while persist is disabled,
	# and ordinary persists never confirm.
	assert_false(_main._persist(true))
	assert_false(_heard(&"save_confirm"))
	_free_main()
