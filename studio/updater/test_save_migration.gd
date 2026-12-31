extends SceneTree
## Save migration across updates: v0 -> v1, future-version reject,
## corrupt main -> .bak fallback, updater rollback never touches saves.

var fails := 0

func check(name: String, cond: bool) -> void:
	print(("PASS  " if cond else "FAIL  ") + name)
	if not cond:
		fails += 1

func _write(path: String, text: String) -> void:
	DirAccess.make_dir_recursive_absolute(
		ProjectSettings.globalize_path(path.get_base_dir()))
	var f := FileAccess.open(path, FileAccess.WRITE)
	f.store_string(text)
	f.close()

func _init() -> void:
	var dir := "user://test_saves_migration"
	var saves := SaveSystem.new(dir)
	# v0 save (pre-version shape) migrates to v1, flags/pos preserved.
	_write(saves.slot_path(0), JSON.stringify({
		"pos": {"x": 1.5, "y": 2.0, "z": -3.0},
		"flags": {"met_alba": true, "coins": 7}}))
	var r := saves.load_slot(0)
	check("v0 migrates", r["ok"] and int(r["data"]["version"]) == 1)
	check("v0 position preserved",
		SaveSystem.state_position(r["data"]) == Vector3(1.5, 2.0, -3.0))
	check("v0 flags preserved", r["data"]["flags"]["met_alba"] == true
		and int(r["data"]["flags"]["coins"]) == 7)
	# Re-saving migrated data round-trips as v1.
	check("migrated re-save", saves.save_slot(0, r["data"])["ok"])
	var r2 := saves.load_slot(0)
	check("v1 round-trip", r2["ok"] and int(r2["data"]["version"]) == 1
		and r2["data"]["flags"]["met_alba"] == true)
	# Future save version (downgrade after rollback) fails closed, no crash,
	# and the file is left untouched for the newer build.
	var future := JSON.stringify({"version": 99, "flags": {}})
	_write(saves.slot_path(1), future)
	var r3 := saves.load_slot(1)
	check("future save rejected", not r3["ok"])
	check("future save untouched",
		FileAccess.get_file_as_string(saves.slot_path(1)) == future)
	# Corrupt main falls back to .bak.
	saves.save_slot(2, SaveSystem.make_state(Vector3(9, 0, 9), 0.5,
		{"gate_open": true}))
	saves.save_slot(2, SaveSystem.make_state(Vector3(10, 0, 10), 0.5,
		{"gate_open": true}))
	_write(saves.slot_path(2), "{corrupt")
	var r4 := saves.load_slot(2)
	check("corrupt main recovers backup", r4["ok"]
		and r4["recovered_from_backup"]
		and SaveSystem.state_position(r4["data"]) == Vector3(9, 0, 9))
	# Updater rollback (bad pending pack) leaves saves fully intact.
	var state := {"active": 4, "previous": 3, "pending": 5,
		"boot_attempts": 1, "blacklist": [], "channel": "preview"}
	var decision := UpdateClient.begin_boot(state)
	check("rollback decision", decision["action"] == "rollback"
		and decision["version_code"] == 4)
	var r5 := saves.load_slot(0)
	check("saves intact after rollback", r5["ok"]
		and r5["data"]["flags"]["met_alba"] == true)
	print("ALL PASS" if fails == 0 else str(fails) + " FAIL")
	quit(1 if fails else 0)
