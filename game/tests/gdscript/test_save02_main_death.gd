extends AutoworkTest
## SAVE-02: main death hook. Death clears ult_debt before persist;
## respawn ok=false (unvalidatable/newer-schema state) is honest:
## no silent wipe/sync/teleport, refusal surfaced, slot/title/
## continue state untouched. Persist disabled: never touches disk.
## D1 flask (cycle12 QC gap): death-respawn refills charges to cap
## live AND persisted; refused respawn (in-session wake, no
## sanctuary) must NOT refill.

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
	main._bind_hud()
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func _debt() -> float:
	return float(_main.systems["recovery"].get("ult_debt"))


func _flask() -> int:
	return int(_main.systems["recovery"].call("flask_charges"))


func _flask_max() -> int:
	return int(_main.systems["recovery"].call("flask_max"))


func test_death_ok_clears_ult_debt_and_persists_zero() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = ["briarford"]
	state["quest_flags"] = {"flag_ch1_wake_done": true}
	_main.systems["recovery"].call("note_ultimate_self_damage", 18.0)
	assert_true(_debt() > 0.0)
	# D1: flask partly spent before death (1 charge left, cap > 1).
	_main.systems["recovery"].set("field_charges", 1)
	assert_eq(_flask(), 1)
	assert_true(_flask_max() > 1)
	_main.player.hp = 5.0
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(50.0)) # died -> hook
	assert_true(bool(_main.last_respawn.get("ok", false)))
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_eq(_debt(), 0.0, "death is a full restore: debt cleared")
	assert_true(_main.last_respawn_refusal.is_empty())
	# _persist synced live state: persisted ult_debt is 0, not 18.
	var sys: Dictionary = (state["world_deltas"] as Dictionary)["systems"]
	assert_eq(float(sys["ult_debt"]), 0.0)
	# D1: death-respawn refills the flask to cap, live + persisted.
	assert_eq(_flask(), _flask_max(), "death respawn refills flask")
	assert_eq(int(sys["flask_charges"]), _flask_max(),
			"persisted flask charges at cap after death")
	assert_true(bool(state["quest_flags"].get("flag_ch1_wake_done", false)),
			"story preserved")
	assert_eq((state["death_log"] as Array).size(), 1)
	assert_true(_main.player.global_position.distance_to(
			Vector3(-12.2, 2.2, -10.6)) < 0.01, "wakes at sanctuary")
	_free_main()


func test_death_refused_no_wipe_surfaced_slot_safe() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 2)
	var state: Dictionary = _main.save.get("state")
	# Newer-schema state this build cannot validate (SAVE-01 case).
	state["schema_version"] = SaveGame.SCHEMA_VERSION + 1
	state["sanctuary_id"] = "briarford"
	state["max_hp"] = 80.0
	state["hp"] = 3.0
	state["quest_flags"] = {"flag_ch1_wake_done": true,
			"flag_future_story": true}
	state["future_field"] = {"keep": [1, 2, 3]}
	var before := JSON.stringify(state)
	_main.systems["recovery"].call("note_ultimate_self_damage", 12.0)
	_main.systems["recovery"].set("field_charges", 1) # D1: spent flask
	_main.player.global_position = Vector3(9.0, 1.0, 9.0)
	_main.player.velocity = Vector3(1.0, 0.0, 1.0)
	_main.player.hp = 3.0
	_main.player.iframe_left = 0.0
	assert_true(_main.player.take_damage(50.0))
	assert_false(bool(_main.last_respawn.get("ok", true)))
	# No silent wipe/sync: caller dict byte-identical, future data kept.
	assert_eq(JSON.stringify(_main.save.get("state")), before)
	# In-session wake only: returned hp, no sanctuary teleport.
	assert_eq(_main.player.hp, 80.0)
	assert_eq(_main.player.global_position, Vector3(9.0, 1.0, 9.0))
	assert_eq(_main.player.velocity, Vector3.ZERO)
	assert_eq(_debt(), 0.0, "live debt cleared; disk state untouched")
	# D1: refused respawn wakes in-session, no sanctuary reached,
	# so the flask must NOT refill.
	assert_eq(_flask(), 1, "refused respawn never refills flask")
	# Surfaced, not silent.
	assert_eq(String(_main.last_respawn_refusal.get("reason", "")),
			"state_not_validatable")
	assert_eq(int(_main.last_respawn_refusal.get("slot", -9)), 2)
	assert_false((_main.last_respawn_refusal.get("errors", []) as Array)
			.is_empty())
	assert_true(_main._current_objective_text().contains("could not"),
			_main._current_objective_text())
	# Title/continue safety: slot + started state unchanged, and a
	# later save-and-title persist still cannot mutate/wipe state.
	assert_eq(_main.current_slot, 2)
	assert_true(_main.game_started)
	_main._on_save_and_title()
	assert_eq(JSON.stringify(_main.save.get("state")), before)
	assert_false(_main.game_started)
	# Continue into a loadable slot clears the refusal and starts.
	_main.load_slot_override = func(_slot: int) -> Dictionary:
		return {"ok": true, "source": "primary", "errors": [],
				"state": SaveGame.default_state()}
	_main._on_front_load(0)
	assert_true(_main.game_started)
	assert_eq(_main.current_slot, 0)
	assert_true(_main.last_respawn_refusal.is_empty())
	assert_false(_main._current_objective_text().contains("could not"))
	_free_main()


func test_death_without_save_still_full_restore() -> void:
	_main = _make_main()
	_main.systems["recovery"].call("note_ultimate_self_damage", 7.0)
	_main.systems["recovery"].set("field_charges", 0) # D1: empty flask
	_main.save = null
	_main.player.hp = 1.0
	_main._on_player_died()
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_eq(_debt(), 0.0)
	assert_eq(_flask(), _flask_max(),
			"no-save death wake still refills flask (full restore)")
	_free_main()
