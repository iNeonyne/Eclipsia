extends AutoworkTest
## A-118 boss persistence (maker test, independent QC owed): boss
## identity was session-only — configure("boss") ran only in the
## naming-dialogue callback, so a reload past naming downgraded
## the ford boss to a frontline, and a reload past the outro
## respawned it for repeat XP/coin. First defeat is now recorded
## in quest_flags at death and load state derives from the flags.
## Persist off: no real save touched; _apply_loaded_state is the
## load path _start_game drives.

var _main: Main3D


func _make_main() -> Main3D:
	var main := (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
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


func _set_flags(flags: Dictionary) -> void:
	var state: Dictionary = _main.save.get("state")
	state["quest_flags"] = flags


func _entry(enemy_id: String) -> Dictionary:
	for e: Dictionary in _main.region_enemies:
		if String(e.get("id", "")) == enemy_id:
			return e
	return {}


func _set_chapter(chapter: int) -> void:
	var state: Dictionary = _main.save.get("state")
	state["chapter"] = chapter


func _widow() -> Combat3DRemnantDummy:
	return _entry("ch2_gate_widow")["node"]


func _kill(enemy_id: String) -> void:
	var entry := _entry(enemy_id)
	(entry["node"] as Combat3DRemnantDummy).alive = false
	_main._on_region_enemy_died(entry)


## Ch2 beats before the Gate Widow, in ORDER (quest_ch2 file).
func _pre_widow_flags() -> Dictionary:
	return {"flag_ch2_millow_route_seen": true,
			"flag_ch2_aldenmere_ruin_entered": true,
			"flag_ch2_masonry_threat_seen": true,
			"flag_ch2_protect_nia_choice_done": true,
			"flag_ch2_cinder_halo_unlocked": true}


func _coin() -> int:
	return int(_main.systems["inventory"].get("coin"))


func _xp() -> float:
	return float(_main.systems["progression"].get("xp"))


func test_load_past_naming_restores_boss_identity() -> void:
	_make_main()
	assert_eq(_main._dummy.archetype, "frontline", "fresh: first fight")
	_set_flags({"flag_elyra_named": true})
	_main._apply_loaded_state(false) # reload past naming
	assert_true(_main._dummy.is_boss, "boss identity survives load")
	assert_true(_main._dummy.alive and _main._dummy.visible)
	assert_eq(_main._dummy.hp, 600.0, "boss HP, not frontline HP")
	_free_main()


func test_first_defeat_recorded_and_repeat_pays_nothing() -> void:
	_make_main()
	_set_flags({"flag_elyra_named": true})
	_main._apply_loaded_state(false)
	_main._on_region_enemy_died(_entry("ch1_ford_frontline"))
	assert_true(_main._flag("flag_remnant_boss_defeated"),
			"defeat recorded at death, before outro finishes")
	assert_eq(_coin(), 60, "first boss kill pays boss coin")
	assert_eq(_xp(), 25.0, "first boss kill pays XP")
	# Reload with outro unfinished: boss returns for outro recovery
	# but the first-defeat gate blocks repeat reward.
	_main._dummy.alive = false
	_main._apply_loaded_state(false)
	assert_true(_main._dummy.is_boss and _main._dummy.alive,
			"outro recovery respawn is still the boss")
	_main._on_region_enemy_died(_entry("ch1_ford_frontline"))
	assert_eq(_coin(), 60, "repeat boss kill pays no coin")
	assert_eq(_xp(), 25.0, "repeat boss kill pays no XP")
	_free_main()


func test_load_past_outro_does_not_respawn_boss() -> void:
	_make_main()
	_set_flags({"flag_elyra_named": true,
			"flag_remnant_boss_defeated": true,
			"flag_remnant_boss_outro_done": true})
	_main._apply_loaded_state(false)
	assert_true(_main._dummy.is_boss, "identity kept for the record")
	assert_false(_main._dummy.alive, "defeated boss stays defeated")
	assert_false(_main._dummy.visible, "no respawned body on load")
	# New game over the same session restores the first fight.
	_set_flags({})
	_main._apply_loaded_state(false)
	assert_eq(_main._dummy.archetype, "frontline")
	assert_true(_main._dummy.alive and _main._dummy.visible)
	_free_main()


func test_authored_boss_gate_and_spawn_suppression() -> void:
	_make_main()
	_set_flags({"flag_first_defeat_test_boss": true})
	_main._spawn_enemy({"id": "test_boss", "archetype": "boss",
			"pos": Vector3(40, 0, 40), "quest_event": "",
			"aggro_radius": 14.0, "leash_radius": 22.0})
	var retired: Combat3DRemnantDummy = _entry("test_boss")["node"]
	assert_false(retired.alive, "defeated authored boss not respawned")
	assert_false(retired.visible)
	_main._spawn_enemy({"id": "test_boss2", "archetype": "boss",
			"pos": Vector3(44, 0, 40), "quest_event": "",
			"aggro_radius": 14.0, "leash_radius": 22.0})
	_main._on_region_enemy_died(_entry("test_boss2"))
	assert_true(_main._flag("flag_first_defeat_test_boss2"))
	assert_eq(_coin(), 60)
	_main._on_region_enemy_died(_entry("test_boss2"))
	assert_eq(_coin(), 60, "repeat authored-boss kill pays nothing")
	# Gate flags survive save validation (the persist round-trip).
	var checked := SaveGame.validate(_main.save.get("state"))
	assert_true(bool(checked["ok"]))
	var flags: Dictionary = checked["state"]["quest_flags"]
	assert_true(bool(flags.get("flag_first_defeat_test_boss2", false)))
	# Slot switch / new game: authored bosses re-derive from the
	# new save, never stay stale from the previous slot.
	_set_flags({})
	_main._apply_loaded_state(false)
	assert_true(retired.alive and retired.visible,
			"fresh slot: defeated authored boss is back")
	assert_true((_entry("test_boss2")["node"]
			as Combat3DRemnantDummy).alive)
	_set_flags({"flag_first_defeat_test_boss": true,
			"flag_first_defeat_test_boss2": true})
	_main._apply_loaded_state(false)
	assert_false(retired.alive or retired.visible,
			"cleared slot: live authored boss retires")
	_free_main()


func test_gate_widow_out_of_order_kill_respawns_in_session() -> void:
	_make_main()
	_set_chapter(2)
	_set_flags({})
	_main._apply_loaded_state(false)
	assert_true(_widow().alive and _widow().visible)
	# Early kill: beat refused out of order, first defeat + reward
	# recorded. She must not stay dead once her beat comes up.
	_kill("ch2_gate_widow")
	assert_false(_main._flag("flag_ch2_gate_widow_defeated"),
			"out-of-order beat refused")
	assert_true(_main._flag("flag_first_defeat_ch2_gate_widow"))
	assert_eq(_coin(), 60)
	# Walk the ordered beats through the real zone/authored paths.
	_main.player.global_position = Vector3(146, 0.1, 0)
	_main._tick_quest_zones() # millow route
	_main.player.global_position = Vector3(192, 0.1, 0)
	_main._tick_quest_zones() # aldenmere ruin
	_main.player.global_position = Vector3(202, 0.1, -4)
	_main._tick_quest_zones() # masonry threat
	assert_false(_widow().alive, "no instant respawn mid-chain")
	_main.player.global_position = Vector3(204, 0.1, -2)
	assert_true(_main.try_authored_interact().begins_with("authored:"))
	assert_false(_widow().alive, "Widow beat not next yet")
	_main.player.global_position = Vector3(206, 0.1, -2)
	assert_true(_main.try_authored_interact().begins_with("authored:"))
	assert_true(_main._flag("flag_ch2_cinder_halo_unlocked"))
	assert_true(_widow().alive and _widow().visible,
			"Widow respawns in-session when her beat is next")
	assert_eq(_widow().hp, _widow().max_hp, "respawn at full HP")
	# In-order kill lands the beat and pays nothing twice.
	_kill("ch2_gate_widow")
	assert_true(_main._flag("flag_ch2_gate_widow_defeated"),
			"in-order kill completes the beat: no softlock")
	assert_eq(_coin(), 60, "repeat Widow kill pays no coin")
	assert_eq(_xp(), 25.0, "repeat Widow kill pays no XP")
	_main._apply_loaded_state(false) # reload past the beat
	assert_false(_widow().alive or _widow().visible,
			"beat done: Widow stays defeated on load")
	_free_main()


func test_gate_widow_first_defeat_save_reloads_alive() -> void:
	_make_main()
	_set_chapter(2)
	# The softlocked save shape: first defeat recorded, beat not.
	_set_flags({"flag_first_defeat_ch2_gate_widow": true})
	_main._apply_loaded_state(false)
	assert_true(_widow().alive and _widow().visible,
			"first defeat alone does not retire the Widow")
	var flags := _pre_widow_flags()
	flags["flag_first_defeat_ch2_gate_widow"] = true
	_set_flags(flags)
	_widow().alive = false # corpse carried over from the early kill
	_main._apply_loaded_state(false)
	assert_true(_widow().alive and _widow().visible,
			"Widow beat next + first defeat: respawned on load")
	_kill("ch2_gate_widow")
	assert_true(_main._flag("flag_ch2_gate_widow_defeated"))
	assert_eq(_coin(), 0, "in-order recovery kill pays nothing")
	_free_main()


func test_authored_boss_slot_switch_and_new_game() -> void:
	_make_main()
	# Slot A: Ch2 cleared past the Widow.
	_set_chapter(2)
	var cleared := _pre_widow_flags()
	cleared["flag_ch2_gate_widow_defeated"] = true
	cleared["flag_first_defeat_ch2_gate_widow"] = true
	_set_flags(cleared)
	_main._apply_loaded_state(false)
	assert_false(_widow().alive or _widow().visible)
	# New game / fresh slot in the same session: Widow is back.
	_set_chapter(1)
	_set_flags({})
	_main._apply_loaded_state(false)
	assert_true(_widow().alive and _widow().visible,
			"new game: Widow not stale-dead from previous slot")
	assert_eq(_widow().hp, _widow().max_hp)
	# Slot B: Ch5 save spawns its chapter boss in-session.
	_set_chapter(5)
	_set_flags({})
	_main._apply_loaded_state(false)
	assert_false(_entry("ch5_ember_remnant").is_empty(),
			"chapter boss spawns on slot switch into Ch5")
	var ember: Combat3DRemnantDummy = \
			_entry("ch5_ember_remnant")["node"]
	assert_true(ember.alive and ember.visible)
	_set_flags({"flag_ch5_ember_remnant_defeated": true,
			"flag_first_defeat_ch5_ember_remnant": true})
	_main._apply_loaded_state(false)
	assert_false(ember.alive or ember.visible,
			"cleared Ch5 slot: ember remnant retired")
	# Back to a fresh Ch1 slot: Ch5 set gone, Widow alive.
	_set_chapter(1)
	_set_flags({})
	_main._apply_loaded_state(false)
	assert_true(_entry("ch5_ember_remnant").is_empty(),
			"stale chapter enemies removed on slot switch")
	assert_true(_widow().alive and _widow().visible)
	_free_main()
