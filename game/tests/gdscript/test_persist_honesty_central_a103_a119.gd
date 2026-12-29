extends AutoworkTest
## Persist honesty, central (maker test, independent QC owed):
## _persist is the single write path, but its verdict was only
## honest per-caller: last_persist_kind kept claiming the last
## SUCCESS after a later failure, the no-slot path wrote the legacy default file,
## paid vendor services reported "done" before/without the write
## result (reload would silently refund), and save-and-title /
## new-game claim ignored failed writes entirely. Now every
## attempt updates last_persist_ok/reason, kind clears on
## failure, and paid services persist before reporting.
## Streaming backoff (A-116) and boss first-defeat duplicate-
## reward gate (A-118) already exist; not re-tested here.
## Slot files are prefix-isolated by the runner env; cleanup
## removes what we wrote. Device NOT RUN.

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
		# free() not queue_free(): off-tree test roots never flush
		# the deletion queue before Autowork counts orphans
		# (whole main subtree, leak triage 2026-12-29).
		_main.free()
	_main = null


func _clear_slot_files(slot: int) -> void:
	for path: String in [SaveGame.slot_path(slot),
			SaveGame.autosave_path(slot)]:
		for suffix: String in ["", ".bak", ".tmp"]:
			if FileAccess.file_exists(path + suffix):
				DirAccess.remove_absolute(
					ProjectSettings.globalize_path(path + suffix))


func test_failed_attempt_clears_stale_success_kind() -> void:
	_clear_slot_files(1)
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 1)
	_main.persist_enabled = true
	assert_true(_main._persist(true), "manual write lands")
	assert_eq(_main.last_persist_kind, "manual")
	assert_true(_main.last_persist_ok)
	assert_eq(_main.last_persist_reason, "ok")
	# Later failure must not keep claiming the earlier success.
	_main.persist_enabled = false
	assert_false(_main._persist())
	assert_eq(_main.last_persist_kind, "",
			"stale kind cleared on failed attempt")
	assert_false(_main.last_persist_ok)
	assert_eq(_main.last_persist_reason, "persist_disabled")
	# Unvalidatable state: refused, recorded, state untouched.
	_main.persist_enabled = true
	var state: Dictionary = _main.save.get("state")
	state["schema_version"] = SaveGame.SCHEMA_VERSION + 1
	var before := JSON.stringify(state)
	assert_false(_main._persist(true))
	assert_eq(_main.last_persist_reason, "state_not_validatable")
	assert_eq(_main.last_persist_kind, "")
	assert_eq(JSON.stringify(_main.save.get("state")), before)
	_main.persist_enabled = false
	_free_main()
	_clear_slot_files(1)


func test_paid_service_persists_before_reporting() -> void:
	_clear_slot_files(0)
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var inv: RefCounted = _main.systems["inventory"]
	inv.set("coin", 100)
	_main.player.hp = 40.0
	# Write cannot land: verdict + player text must say not saved,
	# never a bare "done" behind a silently-refundable payment.
	_main.persist_enabled = true
	_main.current_slot = -1 # no slot: write cannot land
	assert_true(_main.open_service_screen("vendor",
			"vendor_second_bowl_inn"))
	_main._on_service_requested("vendor_second_bowl_inn", "rest")
	assert_true(bool(_main.last_service_result.get("ok", false)),
			"service itself still applies in-session")
	assert_false(bool(_main.last_service_result.get(
			"persisted", true)), "failed write in the verdict")
	assert_true(_main.service_screen.status_text.contains(
			"not saved"), _main.service_screen.status_text)
	assert_false(_main.service_screen.status_text.contains(
			"(Autosaved.)"), _main.service_screen.status_text)
	# Landed write: only now may the text claim the autosave, and
	# the spent coin is in the landed file (no reload refund).
	_main.current_slot = 0
	_main._on_service_requested("vendor_second_bowl_inn", "rest")
	assert_true(bool(_main.last_service_result.get(
			"persisted", false)))
	assert_true(_main.service_screen.status_text.contains(
			"(Autosaved.)"), _main.service_screen.status_text)
	var merged := SaveGame.load_slot_with_autosave(0)
	assert_true(bool(merged.get("ok", false)))
	var deltas: Dictionary = merged["state"].get("world_deltas", {})
	var sys: Dictionary = deltas.get("systems", {})
	var saved_inv: Dictionary = sys.get("inventory", {})
	assert_eq(int(saved_inv.get("coin", -1)), int(inv.get("coin")),
			"landed autosave holds post-payment coin")
	_main.persist_enabled = false
	_main.service_screen.close()
	_free_main()
	_clear_slot_files(0)


func test_save_and_title_failure_recorded_not_claimed() -> void:
	_clear_slot_files(2)
	_make_main()
	_main.front_end.emit_signal("new_game_requested", 2)
	_main.persist_enabled = true
	assert_true(_main._persist(true))
	assert_eq(_main.last_persist_kind, "manual")
	# Break the state so the save-and-title write is refused:
	# exit still happens (no trap), verdict says not saved.
	(_main.save.get("state") as Dictionary)["schema_version"] = SaveGame.SCHEMA_VERSION + 1
	_main._on_save_and_title()
	assert_false(_main.game_started, "exit to title not blocked")
	assert_false(_main.last_persist_ok,
			"failed save-and-title write recorded centrally")
	assert_eq(_main.last_persist_kind, "")
	assert_eq(_main.last_persist_reason, "state_not_validatable")
	_main.persist_enabled = false
	_free_main()
	_clear_slot_files(2)
