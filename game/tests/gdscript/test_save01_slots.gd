extends AutoworkTest
## SAVE-01 (cycle4): 3-slot isolation, corrupt/recovered/empty/
## occupied, death->sanctuary respawn state, first-meal/west-open
## atomicity, all-systems save round-trip. Playbooks 20 §5-6, 92.
## Real slot files are stashed byte-for-byte and restored after
## every slot test: this suite must never eat a player's save.

var _stash: Dictionary = {} ## path -> String content, absent = no file


func _slot_files() -> Array[String]:
	var paths: Array[String] = []
	for slot: int in SaveGame.MAX_SLOTS:
		for suffix: String in ["", ".bak", ".tmp"]:
			paths.append(SaveGame.slot_path(slot) + suffix)
	return paths


func _stash_slots() -> void:
	_stash.clear()
	for path: String in _slot_files():
		if FileAccess.file_exists(path):
			_stash[path] = FileAccess.get_file_as_string(path)


func _restore_slots() -> void:
	for path: String in _slot_files():
		if _stash.has(path):
			_write_raw(path, String(_stash[path]))
		elif FileAccess.file_exists(path):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path))
	_stash.clear()


func _clear_slots() -> void:
	for path: String in _slot_files():
		if FileAccess.file_exists(path):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path))


func _write_raw(path: String, content: String) -> void:
	var f := FileAccess.open(path, FileAccess.WRITE)
	f.store_string(content)
	f.close()


func _state(hp: float, sanctuary: String) -> Dictionary:
	var s := SaveGame.default_state()
	s["hp"] = hp
	s["sanctuary_id"] = sanctuary
	s["discovered_sanctuaries"] = [sanctuary]
	return s


func test_three_slots_isolated_empty_occupied_corrupt() -> void:
	_stash_slots()
	_clear_slots()
	for slot: int in 3:
		var empty := SaveGame.slot_summary(slot)
		assert_eq(String(empty["status"]), "empty", "slot %d" % slot)
		assert_false(bool(empty["ok"]))
	assert_true(bool(SaveGame.save_slot(_state(11.0, "western_shrine"), 0)["ok"]))
	assert_true(bool(SaveGame.save_slot(_state(22.0, "briarford"), 1)["ok"]))
	var third := _state(33.0, "briarford")
	third["chapter"] = 2
	assert_true(bool(SaveGame.save_slot(third, 2)["ok"]))
	for slot: int in 3:
		assert_eq(String(SaveGame.slot_summary(slot)["status"]), "occupied")
	assert_eq(float(SaveGame.load_slot(0)["state"]["hp"]), 11.0)
	assert_eq(float(SaveGame.load_slot(1)["state"]["hp"]), 22.0)
	assert_eq(int(SaveGame.load_slot(2)["state"]["chapter"]), 2)
	var slot0_bytes := FileAccess.get_file_as_string(SaveGame.slot_path(0))
	var slot2_bytes := FileAccess.get_file_as_string(SaveGame.slot_path(2))
	# Corrupt slot 1 primary+backup: neighbours byte-identical.
	_write_raw(SaveGame.slot_path(1), "{corrupt")
	_write_raw(SaveGame.slot_path(1) + ".bak", "also corrupt")
	var bad := SaveGame.slot_summary(1)
	assert_eq(String(bad["status"]), "corrupt") # never "empty"
	assert_false(bool(bad["ok"]))
	assert_false((bad["errors"] as Array).is_empty())
	assert_false(bool(SaveGame.load_slot(1)["ok"]))
	assert_eq(FileAccess.get_file_as_string(SaveGame.slot_path(0)), slot0_bytes)
	assert_eq(FileAccess.get_file_as_string(SaveGame.slot_path(2)), slot2_bytes)
	assert_eq(float(SaveGame.load_slot(0)["state"]["hp"]), 11.0)
	assert_eq(float(SaveGame.load_slot(2)["state"]["hp"]), 33.0)
	# Invalid slots refuse and never masquerade as empty.
	assert_false(bool(SaveGame.save_slot(_state(1.0, "briarford"), 3)["ok"]))
	assert_false(bool(SaveGame.load_slot(-1)["ok"]))
	assert_eq(String(SaveGame.slot_summary(3)["status"]), "invalid")
	assert_eq(String(SaveGame.slot_summary(-1)["status"]), "invalid")
	_restore_slots()


func test_recovered_from_backup_and_corrupt_primary_keeps_backup() -> void:
	_stash_slots()
	_clear_slots()
	assert_true(bool(SaveGame.save_slot(_state(44.0, "briarford"), 1)["ok"]))
	assert_true(bool(SaveGame.save_slot(_state(55.0, "briarford"), 1)["ok"]))
	# .bak now holds hp=44. Corrupt primary -> recovered, not empty.
	_write_raw(SaveGame.slot_path(1), "{truncated")
	var summary := SaveGame.slot_summary(1)
	assert_eq(String(summary["status"]), "recovered")
	assert_eq(String(summary["source"]), "backup")
	var loaded := SaveGame.load_slot(1)
	assert_true(bool(loaded["ok"]))
	assert_true(bool(loaded["recovered"]))
	assert_eq(float(loaded["state"]["hp"]), 44.0)
	# Saving the recovered state must NOT rotate the corrupt primary
	# over the last good backup (PB20 §6.3 step 5: rotate only a
	# primary that validates).
	assert_true(bool(SaveGame.save_slot(loaded["state"], 1)["ok"]))
	assert_eq(float(SaveGame.load_slot(1)["state"]["hp"]), 44.0)
	_write_raw(SaveGame.slot_path(1), "{corrupt again")
	var again := SaveGame.load_slot(1)
	assert_true(bool(again["ok"]), "backup survived corrupt-primary save")
	assert_eq(float(again["state"]["hp"]), 44.0)
	# Empty (0-byte) primary + corrupt backup = corrupt, not empty.
	_write_raw(SaveGame.slot_path(1), "")
	_write_raw(SaveGame.slot_path(1) + ".bak", "junk")
	assert_eq(String(SaveGame.slot_summary(1)["status"]), "corrupt")
	_restore_slots()


func test_newer_schema_slot_refused_and_never_clobbered() -> void:
	_stash_slots()
	_clear_slots()
	assert_true(bool(SaveGame.save_slot(_state(44.0, "briarford"), 2)["ok"]))
	assert_true(bool(SaveGame.save_slot(_state(55.0, "briarford"), 2)["ok"]))
	var future := _state(99.0, "briarford")
	future["schema_version"] = SaveGame.SCHEMA_VERSION + 1
	_write_raw(SaveGame.slot_path(2), JSON.stringify(future))
	var future_bytes := FileAccess.get_file_as_string(SaveGame.slot_path(2))
	# PB20 §7: newer save refused (not silently downgraded to .bak),
	# and a later save must not clobber it byte-for-byte.
	var loaded := SaveGame.load_slot(2)
	assert_false(bool(loaded["ok"]))
	assert_eq(String(SaveGame.slot_summary(2)["status"]), "corrupt")
	assert_false(bool(SaveGame.save_slot(_state(1.0, "briarford"), 2)["ok"]))
	assert_eq(FileAccess.get_file_as_string(SaveGame.slot_path(2)), future_bytes)
	_restore_slots()


func test_death_respawn_state_preserves_story() -> void:
	var s := _state(0.0, "briarford")
	s["max_hp"] = 130.0
	s["form"] = "scythe"
	s["quest_flags"] = {SaveGame.FLAG_FIRST_MEAL_DONE: true,
		SaveGame.FLAG_REGION_WEST_OPEN: true}
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = {
		"state": "active", "pot": "carried", "delivered_millow": true}
	s["journal_unlocked"] = [SaveGame.JOURNAL_SECOND_BOWL_ACCEPT]
	var r := SaveGame.respawn_at_sanctuary(s, "remnant_boss")
	assert_true(bool(r["ok"]))
	assert_eq(float(s["hp"]), 130.0) # full HP (92)
	assert_eq(String(r["sanctuary_id"]), "briarford")
	assert_eq(String(s["form"]), "scythe") # shards/form restored as-is
	assert_true(bool((s["quest_flags"] as Dictionary)[
		SaveGame.FLAG_FIRST_MEAL_DONE]))
	var q: Dictionary = (s["quests"] as Dictionary)[
		SaveGame.QUEST_ID_SECOND_BOWL]
	assert_eq(String(q["pot"]), "carried") # carried quest item kept
	assert_true(bool(q["delivered_millow"]))
	assert_true((s["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_ACCEPT))
	assert_eq((s["death_log"] as Array).size(), 1)
	assert_false(bool(r["hint"]))
	# Hint at 3rd same cause; log capped; cause sanitised.
	for i: int in 40:
		s["hp"] = 0.0
		r = SaveGame.respawn_at_sanctuary(s, "  remnant_boss  ")
	assert_true(bool(r["hint"]))
	assert_eq(String(r["cause"]), "remnant_boss")
	assert_true((s["death_log"] as Array).size() <= SaveGame.MAX_DEATH_LOG)
	# Unvalidatable state (newer schema) is left untouched, not wiped
	# to a fresh default while claiming story_preserved.
	var future := _state(0.0, "briarford")
	future["schema_version"] = SaveGame.SCHEMA_VERSION + 1
	future["quest_flags"] = {SaveGame.FLAG_FIRST_MEAL_DONE: true}
	var before := future.duplicate(true)
	var refused := SaveGame.respawn_at_sanctuary(future, "fall")
	assert_false(bool(refused["ok"]))
	assert_eq(future, before)


func test_first_meal_west_open_atomicity() -> void:
	# Live API: setting the meal sets west-open in the same call,
	# before any save/load canonicalisation.
	var save := SaveGame.new()
	save.set_flag(SaveGame.FLAG_FIRST_MEAL_DONE, true)
	assert_true(save.get_flag(SaveGame.FLAG_FIRST_MEAL_DONE))
	assert_true(save.get_flag(SaveGame.FLAG_REGION_WEST_OPEN))
	save.free()
	# Validate: meal-only legacy save rehydrates west-open; meal true
	# + west explicitly false can never persist diverged.
	var r := SaveGame.validate({"schema_version": 1, "quest_flags": {
		SaveGame.FLAG_FIRST_MEAL_DONE: true,
		SaveGame.FLAG_REGION_WEST_OPEN: false}})
	assert_true(bool(r["state"]["quest_flags"][SaveGame.FLAG_REGION_WEST_OPEN]))
	# West-only legacy (v0) stays open; neither flag stays shut.
	r = SaveGame.validate({"schema_version": 0,
		"flags": {SaveGame.FLAG_REGION_WEST_OPEN: true}})
	assert_true(bool(r["state"]["quest_flags"][SaveGame.FLAG_REGION_WEST_OPEN]))
	r = SaveGame.validate(SaveGame.default_state())
	assert_false(bool((r["state"]["quest_flags"] as Dictionary).get(
		SaveGame.FLAG_REGION_WEST_OPEN, false)))


func test_all_systems_round_trip_through_slot() -> void:
	_stash_slots()
	_clear_slots()
	# Build live system holders exactly as main_3d syncs them into
	# world_deltas.systems (progression/inventory/cooking/crafting
	# to_dict + recovery ult_debt), plus ledger/interactable deltas.
	var prog := SysProgression.new()
	prog.xp = 1234.5
	prog.resonance = 7
	var inv := SysInventory.new()
	inv.coin = 321
	inv.add("barley", 5)
	inv.add("alba_soup_pot", 1)
	var cook := SysCooking.new()
	cook.learn("alba_soup")
	cook.active_buff = "hearty"
	cook.buff_remaining = 600.0
	cook.shared_meals = 3
	var craft := SysCrafting.new()
	craft.learn("craft_repair_kit")
	var rec := SysRecovery.new()
	rec.note_ultimate_self_damage(8.0)
	var s := _state(66.0, "briarford")
	s["chapter"] = 2
	s["form"] = "sword"
	s["playtime_sec"] = 3723.0
	s["quest_flags"] = {SaveGame.FLAG_FIRST_MEAL_DONE: true,
		SaveGame.FLAG_REGION_WEST_OPEN: true,
		SaveGame.FLAG_CH1_CLOSE_DONE: true}
	(s["quests"] as Dictionary)[SaveGame.QUEST_ID_SECOND_BOWL] = {
		"state": "complete"}
	s["discovered_sanctuaries"] = ["western_shrine", "briarford"]
	s["seen_dialogue"] = ["ch1_wake", "ch1_briarford"]
	s["journal_unlocked"] = [SaveGame.JOURNAL_SECOND_BOWL_COMPLETE]
	s["codex_unlocked"] = [SaveGame.CODEX_SECOND_BOWL]
	s["death_log"] = [{"cause": "fall", "sanctuary_id": "briarford"}]
	s["world_deltas"] = {
		"systems": {"consumable_model": SysBalance.CONSUMABLE_MODEL,
			"progression": prog.to_dict(), "inventory": inv.to_dict(),
			"cooking": cook.to_dict(), "crafting": craft.to_dict(),
			"ult_debt": rec.ult_debt},
		"sanctuary_ledger": {"discovered_sanctuaries":
			["western_shrine", "briarford"], "sanctuary_id": "briarford"},
		"interactables": {"chest_1": {"opened": true}},
		"cell_1_0": {"cleansed": true}}
	assert_true(bool(SaveGame.save_slot(s, 0)["ok"]))
	var loaded := SaveGame.load_slot(0)
	assert_true(bool(loaded["ok"]))
	assert_eq(String(loaded["source"]), "primary")
	var out: Dictionary = loaded["state"]
	assert_eq(int(out["chapter"]), 2)
	assert_eq(String(out["form"]), "sword")
	assert_almost_eq(float(out["playtime_sec"]), 3723.0, 0.001)
	assert_true(bool(out["quest_flags"][SaveGame.FLAG_REGION_WEST_OPEN]))
	assert_eq(String(out["quests"][SaveGame.QUEST_ID_SECOND_BOWL]["state"]),
		"complete")
	assert_true(bool(out["quests"][SaveGame.QUEST_ID_SECOND_BOWL][
		"reward_granted"]))
	assert_eq((out["discovered_sanctuaries"] as Array).size(), 2)
	assert_true((out["seen_dialogue"] as Array).has("ch1_briarford"))
	assert_true((out["journal_unlocked"] as Array).has(
		SaveGame.JOURNAL_SECOND_BOWL_COMPLETE))
	assert_true((out["codex_unlocked"] as Array).has(
		SaveGame.CODEX_SECOND_BOWL))
	assert_eq((out["death_log"] as Array).size(), 1)
	assert_true(bool(out["world_deltas"]["cell_1_0"]["cleansed"]))
	assert_true(bool(out["world_deltas"]["interactables"]["chest_1"]["opened"]))
	# Rehydrate fresh holders from the loaded delta (main's path).
	var sys: Dictionary = out["world_deltas"]["systems"]
	var prog2 := SysProgression.new()
	prog2.from_dict(sys["progression"])
	assert_almost_eq(prog2.xp, 1234.5, 0.001)
	assert_eq(prog2.resonance, 7)
	var inv2 := SysInventory.new()
	inv2.from_dict(sys["inventory"])
	assert_eq(inv2.coin, 321)
	assert_eq(int(inv2.to_dict()["items"].get("barley", 0)), 5)
	assert_eq(int(inv2.to_dict()["items"].get("alba_soup_pot", 0)), 1)
	var cook2 := SysCooking.new()
	cook2.from_dict(sys["cooking"])
	assert_true(cook2.learned.has("alba_soup"))
	assert_eq(cook2.active_buff, "hearty")
	assert_almost_eq(cook2.buff_remaining, 600.0, 0.001)
	assert_eq(cook2.shared_meals, 3)
	var craft2 := SysCrafting.new()
	craft2.from_dict(sys["crafting"])
	assert_true(craft2.learned.has("craft_repair_kit"))
	assert_almost_eq(float(sys["ult_debt"]), 8.0, 0.001)
	_restore_slots()


func test_recovery_sanctuary_clears_ult_debt_and_guards() -> void:
	var rec := SysRecovery.new()
	rec.note_ultimate_self_damage(8.0)
	# Full-HP sanctuary rest: debt is a missing-HP portion; with no
	# HP missing it must not linger as a phantom ceiling.
	var r := rec.heal("sanctuary_rest", 100.0, 100.0,
		{"at_sanctuary": true})
	assert_true(bool(r["ok"]))
	assert_eq(rec.ult_debt, 0.0)
	# Hostile amounts never poison debt/HP with NaN.
	rec.note_ultimate_self_damage(NAN)
	rec.note_ultimate_self_damage(-50.0)
	assert_eq(rec.ult_debt, 0.0)
	assert_false(bool(rec.heal("sanctuary_rest", NAN, 100.0,
		{"at_sanctuary": true})["ok"]))
	assert_false(bool(rec.heal("sanctuary_rest", 50.0, 0.0,
		{"at_sanctuary": true})["ok"]))


func test_sanctuary_restore_discovered_slot_switch_and_shrine() -> void:
	var node := Sanctuary.new()
	node.sanctuary_id = &"briarford"
	assert_true(node.restore_discovered(["western_shrine", "briarford"]))
	assert_true(node.is_discovered)
	# Loading another slot without it must un-discover (no stale
	# fast-travel node leaking across slots).
	assert_false(node.restore_discovered(["western_shrine"]))
	assert_false(node.is_discovered)
	assert_false(node.can_use_service("fast_travel"))
	# A shrine in a saved list never becomes a travel/respawn node.
	node.node_kind = Sanctuary.KIND_SHRINE
	assert_false(node.restore_discovered(["briarford"]))
	assert_false(node.is_discovered)
	node.free()
