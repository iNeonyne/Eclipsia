extends AutoworkTest
## G5 S-10 never-mid-combat autosave gating (maker test,
## independent QC owed): autosave requested while an enemy is
## aggroed writes nothing, records autosave_deferred_combat,
## and flushes on combat exit; manual save bypasses/supersedes.
## Throttle interval ruling still owed. Device NOT RUN.

var _main: Main3D


func _make_main() -> Main3D:
	var main := (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false
	main.boot_front_end = false
	add_child(main)
	main._ready()
	main._bind_hud()
	_main = main
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		_main.free()
	_main = null


func _clear_slot_files(slot: int) -> void:
	for path: String in [SaveGame.slot_path(slot),
			SaveGame.autosave_path(slot)]:
		for suffix: String in ["", ".bak", ".tmp"]:
			if FileAccess.file_exists(path + suffix):
				DirAccess.remove_absolute(
					ProjectSettings.globalize_path(path + suffix))


func test_autosave_deferred_mid_combat_then_flushed() -> void:
	_clear_slot_files(1)
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 1)
	_main.persist_enabled = true
	# Clear claim-time files so "nothing written" is observable.
	_clear_slot_files(1)
	for e: Dictionary in _main.region_enemies:
		e["aggroed"] = false
	var enemy := Combat3DRemnantDummy.new()
	_main.region_enemies.append({"node": enemy, "aggroed": true})
	assert_false(_main._persist(false),
			"autosave refused mid-combat")
	assert_eq(_main.last_persist_reason, "autosave_deferred_combat")
	assert_eq(_main.last_persist_kind, "")
	assert_true(_main.autosave_pending_combat)
	assert_false(FileAccess.file_exists(SaveGame.autosave_path(1)),
			"nothing written mid-combat")
	# Still aggroed: flush tick is a no-op.
	_main._tick_autosave_deferred()
	assert_true(_main.autosave_pending_combat)
	assert_false(FileAccess.file_exists(SaveGame.autosave_path(1)))
	# Combat ends: flush lands the autosave.
	_main.region_enemies[-1]["aggroed"] = false
	_main._tick_autosave_deferred()
	assert_false(_main.autosave_pending_combat)
	assert_true(_main.last_persist_ok)
	assert_eq(_main.last_persist_kind, "autosave")
	assert_true(FileAccess.file_exists(SaveGame.autosave_path(1)))
	_main.persist_enabled = false
	_free_main()
	_clear_slot_files(1)


func test_manual_save_bypasses_and_supersedes_pending() -> void:
	_clear_slot_files(2)
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 2)
	_main.persist_enabled = true
	for e: Dictionary in _main.region_enemies:
		e["aggroed"] = false
	var enemy := Combat3DRemnantDummy.new()
	_main.region_enemies.append({"node": enemy, "aggroed": true})
	assert_false(_main._persist(false))
	assert_true(_main.autosave_pending_combat)
	assert_true(_main._persist(true),
			"manual save point still writes in combat")
	assert_eq(_main.last_persist_kind, "manual")
	assert_false(_main.autosave_pending_combat,
			"manual supersedes pending autosave")
	_main.persist_enabled = false
	_free_main()
	_clear_slot_files(2)
