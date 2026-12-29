extends AutoworkTest
## G5 remaining (doc05): payload checksum. Written saves carry a
## SHA-256 over the canonical payload; a present-but-mismatching
## checksum is corruption (fall back to .bak / refuse), never
## sanitised into live state. Pre-checksum legacy saves still load.
## Headless only; device/playtest NOT RUN. Throttle, never-mid-combat
## gating and the rotating backup ring remain NOT implemented.

var _path := ""


func _setup_path() -> void:
	_path = "user://g5_checksum_test_%d.json" % OS.get_process_id()
	_cleanup()


func _cleanup() -> void:
	if _path == "":
		return
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(_path + suffix):
			DirAccess.remove_absolute(
				ProjectSettings.globalize_path(_path + suffix))


func _read_dict(path: String) -> Dictionary:
	var json := JSON.new()
	assert_eq(json.parse(FileAccess.get_file_as_string(path)), OK)
	return json.data as Dictionary


func _write_dict(path: String, data: Dictionary) -> void:
	var f := FileAccess.open(path, FileAccess.WRITE)
	assert_not_null(f)
	f.store_string(JSON.stringify(data, "\t"))
	f.close()


func _state(hp: float) -> Dictionary:
	var s := SaveGame.default_state()
	s["hp"] = hp
	s["quest_flags"] = {SaveGame.FLAG_FIRST_MEAL_DONE: true}
	return s


func test_written_save_carries_verifiable_checksum() -> void:
	_setup_path()
	assert_true(bool(SaveGame.save_state(_state(42.0), _path)["ok"]))
	var on_disk := _read_dict(_path)
	assert_true(on_disk.has(SaveGame.CHECKSUM_KEY),
		"written save carries payload checksum")
	assert_eq(String(on_disk[SaveGame.CHECKSUM_KEY]).length(), 64)
	assert_eq(String(on_disk[SaveGame.CHECKSUM_KEY]),
		SaveGame.payload_checksum(on_disk),
		"stamped checksum verifies over the on-disk payload")
	var loaded := SaveGame.load_state(_path)
	assert_true(bool(loaded["ok"]))
	assert_eq(String(loaded["source"]), "primary")
	assert_eq(float(loaded["state"]["hp"]), 42.0)
	assert_false((loaded["state"] as Dictionary).has(
		SaveGame.CHECKSUM_KEY), "checksum is not live state")
	_cleanup()


func test_tampered_primary_falls_back_to_backup() -> void:
	_setup_path()
	assert_true(bool(SaveGame.save_state(_state(42.0), _path)["ok"]))
	assert_true(bool(SaveGame.save_state(_state(55.0), _path)["ok"]))
	# .bak now holds hp=42; tamper primary payload, checksum goes stale.
	var tampered := _read_dict(_path)
	tampered["hp"] = 99.0
	_write_dict(_path, tampered)
	var loaded := SaveGame.load_state(_path)
	assert_true(bool(loaded["ok"]), "backup carries the slot")
	assert_eq(String(loaded["source"]), "backup")
	assert_true(bool(loaded["recovered"]))
	assert_eq(float(loaded["state"]["hp"]), 42.0,
		"tampered hp never reaches live state")
	assert_true(str(loaded["errors"]).contains("checksum"),
		"checksum failure is reported, not hidden: %s" % str(loaded["errors"]))
	_cleanup()


func test_tampered_save_without_backup_refused() -> void:
	_setup_path()
	assert_true(bool(SaveGame.save_state(_state(42.0), _path)["ok"]))
	var tampered := _read_dict(_path)
	tampered["quest_flags"] = {SaveGame.FLAG_CH1_CLOSE_DONE: true}
	_write_dict(_path, tampered)
	var loaded := SaveGame.load_state(_path)
	assert_false(bool(loaded["ok"]),
		"checksum mismatch with no backup is an honest refusal")
	assert_eq(String(loaded["source"]), "default")
	assert_false(bool((loaded["state"]["quest_flags"] as Dictionary).get(
		SaveGame.FLAG_CH1_CLOSE_DONE, false)),
		"forged chapter-close flag never applies")
	_cleanup()


func test_legacy_save_without_checksum_still_loads() -> void:
	_setup_path()
	_write_dict(_path, _state(37.0))
	var loaded := SaveGame.load_state(_path)
	assert_true(bool(loaded["ok"]),
		"pre-checksum legacy save remains loadable")
	assert_eq(float(loaded["state"]["hp"]), 37.0)
	# Next write upgrades it: checksum stamped from then on.
	assert_true(bool(SaveGame.save_state(loaded["state"], _path)["ok"]))
	assert_true(_read_dict(_path).has(SaveGame.CHECKSUM_KEY))
	_cleanup()


func test_checksum_corrupt_primary_never_rotates_into_backup() -> void:
	_setup_path()
	assert_true(bool(SaveGame.save_state(_state(42.0), _path)["ok"]))
	assert_true(bool(SaveGame.save_state(_state(55.0), _path)["ok"]))
	var tampered := _read_dict(_path)
	tampered["hp"] = 99.0
	_write_dict(_path, tampered)
	# Saving over a checksum-corrupt primary must not rotate it into
	# .bak over the last good backup (hp=42).
	assert_true(bool(SaveGame.save_state(_state(66.0), _path)["ok"]))
	var bak := _read_dict(_path + ".bak")
	assert_eq(float(bak["hp"]), 42.0,
		"last good backup survives a save over corrupt primary")
	assert_eq(String(bak[SaveGame.CHECKSUM_KEY]),
		SaveGame.payload_checksum(bak))
	_cleanup()


func test_canonical_checksum_stable_across_json_number_shapes() -> void:
	assert_eq(
		SaveGame.payload_checksum({"a": 1, "b": [100.0, 1.5]}),
		SaveGame.payload_checksum({"b": [100, 1.5], "a": 1.0}),
		"key order and int/float shape do not change the checksum")
	assert_ne(
		SaveGame.payload_checksum({"a": 1}),
		SaveGame.payload_checksum({"a": 2}),
		"payload change changes the checksum")
