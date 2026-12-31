extends SceneTree
## Headless delta client tests: plan, pack choice, tombstone, inventory
## save/load (rollback keeps previous inventory), state rollback intact.

var fails := 0

func check(name: String, cond: bool) -> void:
	print(("PASS  " if cond else "FAIL  ") + name)
	if not cond:
		fails += 1

func _init() -> void:
	var installed := [
		{"path": "scripts/a.gd", "sha256": "aa", "size": 10},
		{"path": "assets/model.glb", "sha256": "mm", "size": 100000},
		{"path": "scripts/old.gd", "sha256": "oo", "size": 5},
	]
	var manifest := {"schema": 2, "version_code": 4,
		"delta_from_version_code": 3,
		"files": [
			{"path": "scripts/a.gd", "sha256": "bb", "size": 12},
			{"path": "assets/model.glb", "sha256": "mm", "size": 100000},
			{"path": "scripts/new.gd", "sha256": "nn", "size": 7},
		],
		"deleted": ["scripts/old.gd"],
		"pck": {"size_bytes": 19}, "full_pck": {"size_bytes": 100019}}
	var plan := UpdateClient.delta_plan(installed, manifest)
	check("download only changed+added",
		plan["download"] == ["scripts/a.gd", "scripts/new.gd"])
	check("unchanged model skipped", plan["unchanged"] == 1
		and plan["download_bytes"] == 19)
	check("deleted tombstoned", plan["deleted"] == ["scripts/old.gd"])
	check("delta chosen from matching version",
		UpdateClient.choose_pack(manifest, 3) == "pck")
	check("full chosen when skipping version",
		UpdateClient.choose_pack(manifest, 2) == "full_pck")
	var no_full := manifest.duplicate()
	no_full.erase("full_pck")
	check("no full pack -> refuse partial delta",
		UpdateClient.choose_pack(no_full, 2) == "")
	check("schema1 always pck",
		UpdateClient.choose_pack({"schema": 1}, 2) == "pck")
	# Inventory persistence + rollback: previous inventory survives.
	UpdateClient.save_inventory(3, {"files": installed, "deleted": []})
	UpdateClient.save_inventory(4, manifest, "pck")
	var inv4 := UpdateClient.load_inventory(4)
	check("inventory saved", inv4["files"].size() == 3
		and UpdateClient.is_deleted("scripts/old.gd", inv4))
	var state := {"active": 3, "previous": 0, "pending": 4,
		"boot_attempts": 1, "blacklist": []}
	var decision := UpdateClient.begin_boot(state)
	check("second bad boot rolls back + blacklists",
		decision["action"] == "rollback" and 4 in decision["state"]["blacklist"]
		and decision["version_code"] == 3)
	check("previous inventory intact after rollback",
		UpdateClient.load_inventory(3)["files"].size() == 3)
	print("ALL PASS" if fails == 0 else str(fails) + " FAIL")
	quit(1 if fails else 0)
