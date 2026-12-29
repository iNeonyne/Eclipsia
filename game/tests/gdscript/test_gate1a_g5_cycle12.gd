extends AutoworkTest
## Gate 1A cycle12 maker lane: G5 remaining.
## S-10 autosave/manual separation (doc05 own-slot + doc06 never
## clobbers) and S-12 sanctuary repair/skill-reset services
## (doc00 §13, doc03 free respec + crystal ranks permanent).
## Headless only; device/playtest/listening/Neonyne NOT RUN.
## S-12 is NOT PASS overall: no allocatable skill state, no
## crystal-integrity pool in 3D main, stub UI unreachable from
## the live sanctuary interact (see gate1a-cycle12 evidence).
## Slot files are prefix-isolated by the runner env
## (ECLIPSIA_SAVE_SLOT_PREFIX); cleanup removes what we wrote.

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


func _clear_slot_files(slot: int) -> void:
	for path: String in [SaveGame.slot_path(slot),
			SaveGame.autosave_path(slot)]:
		for suffix: String in ["", ".bak", ".tmp"]:
			if FileAccess.file_exists(path + suffix):
				DirAccess.remove_absolute(
					ProjectSettings.globalize_path(path + suffix))


func _read(path: String) -> String:
	var f := FileAccess.open(path, FileAccess.READ)
	return f.get_as_text() if f != null else ""


# --- S-10: autosave never clobbers manual --------------------------

func test_s10_autosave_writes_own_file_manual_byte_identical() -> void:
	_clear_slot_files(1)
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 1)
	_main.persist_enabled = true
	assert_true(_main._persist(true), "manual save point writes")
	assert_eq(_main.last_persist_kind, "manual")
	var manual_bytes := _read(SaveGame.slot_path(1))
	assert_true(manual_bytes != "")
	# Progress after the manual save, then an autosave persist.
	(_main.save.get("state") as Dictionary)["quest_flags"] = \
		{"flag_ch1_wake_done": true}
	_main.player.hp = 37.0
	assert_true(_main._persist(), "autosave writes")
	assert_eq(_main.last_persist_kind, "autosave")
	assert_eq(_read(SaveGame.slot_path(1)), manual_bytes,
		"S-10: autosave never clobbers the manual slot file")
	assert_true(FileAccess.file_exists(SaveGame.autosave_path(1)),
		"autosave lands in its own file")
	# Continue merge: newer autosave wins and says so.
	var merged := SaveGame.load_slot_with_autosave(1)
	assert_true(bool(merged["ok"]))
	assert_eq(String(merged["save_kind"]), "autosave")
	assert_true(bool((merged["state"]["quest_flags"] as Dictionary).get(
		"flag_ch1_wake_done", false)), "autosave progress loadable")
	# Manual load alone still holds the pre-autosave state.
	var manual := SaveGame.load_slot(1)
	assert_true(bool(manual["ok"]))
	assert_false(bool((manual["state"]["quest_flags"] as Dictionary).get(
		"flag_ch1_wake_done", false)),
		"manual save untouched by later autosave")
	_main.persist_enabled = false
	_free_main()
	_clear_slot_files(1)


func test_s10_corrupt_manual_recovers_from_autosave() -> void:
	_clear_slot_files(2)
	var s: Dictionary = SaveGame.default_state()
	s["hp"] = 55.0
	assert_true(bool(SaveGame.save_autosave(s, 2)["ok"]))
	var f := FileAccess.open(SaveGame.slot_path(2), FileAccess.WRITE)
	f.store_string("{corrupt manual")
	f.close()
	var merged := SaveGame.load_slot_with_autosave(2)
	assert_true(bool(merged["ok"]), "autosave carries the slot")
	assert_eq(String(merged["save_kind"]), "autosave")
	assert_true(bool(merged["recovered"]))
	assert_eq(float(merged["state"]["hp"]), 55.0)
	var summary := SaveGame.slot_summary(2)
	assert_eq(String(summary["status"]), "recovered",
		"autosave-only/corrupt-manual slot never reads empty")
	assert_eq(String(summary["save_kind"]), "autosave")
	# New-game claim clears the stale autosave (no resurrection).
	SaveGame.clear_autosave(2)
	assert_false(FileAccess.file_exists(SaveGame.autosave_path(2)))
	assert_false(bool(SaveGame.load_slot_with_autosave(2)["ok"]),
		"cleared autosave + corrupt manual = honest refusal")
	_clear_slot_files(2)


func test_s10_paths_disjoint_and_invalid_slot_refused() -> void:
	for slot in 3:
		assert_ne(SaveGame.autosave_path(slot), SaveGame.slot_path(slot))
	assert_eq(SaveGame.autosave_path(3), "")
	assert_false(bool(SaveGame.save_autosave(
		SaveGame.default_state(), 3)["ok"]))
	assert_false(bool(SaveGame.load_autosave(-1)["ok"]))


# --- S-12: sanctuary repair / skill-reset --------------------------

func test_s12_services_in_closed_list_shrine_refused() -> void:
	assert_true(Sanctuary.SERVICES.has("repair"))
	assert_true(Sanctuary.SERVICES.has("skill_reset"))
	assert_true(Sanctuary.is_service_allowed(
		Sanctuary.KIND_SANCTUARY, "repair"))
	assert_true(Sanctuary.is_service_allowed(
		Sanctuary.KIND_SANCTUARY, "skill_reset"))
	assert_false(Sanctuary.is_service_allowed(
		Sanctuary.KIND_SHRINE, "repair"), "shrines never repair")
	assert_false(Sanctuary.is_service_allowed(
		Sanctuary.KIND_SHRINE, "skill_reset"),
		"resets are sanctuary-only (doc01/doc02)")
	assert_eq(Sanctuary.validate_services(Sanctuary.KIND_SANCTUARY,
		["repair", "skill_reset"]).size(), 0)


func test_s12_repair_full_restore_and_skill_reset_free_permanent() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = ["briarford"]
	state["skill_milestones"] = {"dual_blades": 1, "sword": 2,
		"scythe": 0}
	_main.systems["recovery"].call("note_ultimate_self_damage", 20.0)
	_main.systems["recovery"].set("field_charges", 0)
	_main.player.hp = 10.0
	var repair := _main.try_sanctuary_service("repair", "briarford")
	assert_true(bool(repair["ok"]), str(repair))
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_eq(float(_main.systems["recovery"].get("ult_debt")), 0.0,
		"repair repays ult debt (sanctuary full restore)")
	assert_eq(int(repair["flask_charges"]),
		int(_main.systems["recovery"].call("flask_max")),
		"repair refills flask")
	assert_false(bool(repair["integrity_modelled"]),
		"honest: no crystal-integrity pool in 3D main yet")
	var reset := _main.try_sanctuary_service("skill_reset", "briarford")
	assert_true(bool(reset["ok"]), str(reset))
	assert_eq(int(reset["cost"]), 0, "free respec (doc03)")
	assert_eq(int(reset["allocations_reset"]), 0,
		"no allocatable skill state exists yet — reported, not faked")
	assert_eq(String(reset["allocation_system"]), "none_yet")
	assert_eq(state["skill_milestones"],
		{"dual_blades": 1, "sword": 2, "scythe": 0},
		"crystal ranks permanent: milestones never reset")
	_free_main()


func test_s12_refusals_recorded_never_silent() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = [] # not discovered
	_main.player.hp = 10.0
	var undiscovered := _main.try_sanctuary_service(
		"repair", "briarford")
	assert_false(bool(undiscovered["ok"]))
	assert_eq(String(undiscovered["reason"]), "not_discovered")
	assert_eq(_main.player.hp, 10.0, "refused repair heals nothing")
	var shrine := _main.try_sanctuary_service(
		"skill_reset", "banner_road")
	assert_false(bool(shrine["ok"]))
	assert_eq(String(shrine["reason"]), "not_a_sanctuary")
	var bogus := _main.try_sanctuary_service("shop", "briarford")
	assert_false(bool(bogus["ok"]))
	assert_eq(String(bogus["reason"]), "unknown_service")
	assert_eq(_main.last_sanctuary_service_result, bogus,
		"every verdict recorded, never a silent no-op")
	_free_main()


func test_s12_stub_ui_opens_and_routes_free_services() -> void:
	_main = _make_main()
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = ["briarford"]
	_main.player.hp = 12.0
	assert_true(_main.service_screen.open_sanctuary("briarford"))
	assert_eq(_main.service_screen.mode, "sanctuary")
	# Row buttons call perform_service; drive the same API.
	_main.service_screen.perform_service("repair")
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP,
		"stub UI repair routes to main, free (no vendor payment)")
	assert_true(bool(_main.last_sanctuary_service_result["ok"]))
	_main.service_screen.perform_service("skill_reset")
	assert_true(bool(_main.last_sanctuary_service_result["ok"]))
	assert_eq(int(_main.last_sanctuary_service_result["cost"]), 0)
	_main.service_screen.close()
	_free_main()


# --- G5: persist-failure honesty -----------------------------------
# A sanctuary service whose autosave write did not land must never
# tell the player "(Autosaved.)"; only a landed write may claim it.

func test_s12_persist_failure_never_claims_autosaved() -> void:
	_clear_slot_files(0)
	_main = _make_main() # persist_enabled = false: write cannot land
	_main.front_end.emit_signal("new_game_requested", 0)
	var state: Dictionary = _main.save.get("state")
	state["sanctuary_id"] = "briarford"
	state["discovered_sanctuaries"] = ["briarford"]
	_main.player.hp = 12.0
	assert_true(_main.service_screen.open_sanctuary("briarford"))
	_main.service_screen.perform_service("repair")
	assert_true(bool(_main.last_sanctuary_service_result["ok"]),
		"service itself still applies in-session")
	assert_false(bool(_main.last_sanctuary_service_result["persisted"]),
		"failed/disabled write recorded in the verdict")
	assert_false(_main.service_screen.status_text.contains(
		"(Autosaved.)"), _main.service_screen.status_text)
	assert_true(_main.service_screen.status_text.contains("not saved"),
		_main.service_screen.status_text)
	assert_false(FileAccess.file_exists(SaveGame.autosave_path(0)),
		"no autosave file behind the honest text")
	# Landed write: only now may the UI claim the autosave.
	_main.persist_enabled = true
	_main.service_screen.perform_service("skill_reset")
	assert_true(bool(_main.last_sanctuary_service_result["ok"]))
	assert_true(bool(_main.last_sanctuary_service_result["persisted"]),
		"landed write recorded in the verdict")
	assert_true(_main.service_screen.status_text.contains(
		"(Autosaved.)"), _main.service_screen.status_text)
	assert_true(FileAccess.file_exists(SaveGame.autosave_path(0)),
		"autosave file exists behind the claim")
	_main.persist_enabled = false
	_main.service_screen.close()
	_free_main()
	_clear_slot_files(0)
