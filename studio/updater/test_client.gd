extends SceneTree
## Headless GDScript client tests. Fixtures (throwaway key, fake PCK,
## Python-signed envelopes) prepared by test_local.py in a /tmp dir.
## Usage: blazium --headless --path game3d --script <this> -- <fixture_dir> <phase>
## Phase 1: verify cases + rollback + create real PCK + manifest request.
## Phase 2: verify Python-signed real PCK, load_resource_pack, read marker.

var failures := 0


func check(name: String, cond: bool, detail: String = "") -> void:
	print(("PASS  " if cond else "FAIL  ") + name + ("  (" + detail + ")" if detail else ""))
	if not cond:
		failures += 1


func _init() -> void:
	var args := OS.get_cmdline_user_args()
	var dir := args[0]
	var phase := args[1]
	var pub := FileAccess.get_file_as_string(dir.path_join("public.pem"))
	var trusted := {"test-key-1": pub}
	if phase == "1":
		_phase1(dir, trusted)
	else:
		_phase2(dir, trusted)
	print("GDSCRIPT-TEST failures=", failures)
	quit(1 if failures else 0)


func _env(dir: String, name: String) -> Dictionary:
	var p: Variant = JSON.parse_string(
		FileAccess.get_file_as_string(dir.path_join(name)))
	return p if p is Dictionary else {}


func _phase1(dir: String, trusted: Dictionary) -> void:
	var pck := dir.path_join("preview.2.pck")
	var good := UpdateClient.verify(_env(dir, "good.json"), pck, trusted, 1, "preview", 1)
	check("python-signed manifest verifies in GDScript (canonical byte-match)",
		good["ok"], good["reason"])
	var tampered := UpdateClient.verify(_env(dir, "good.json"),
		dir.path_join("tampered.pck"), trusted, 1, "preview", 1)
	check("tampered PCK rejected", not tampered["ok"]
		and "sha256" in tampered["reason"], tampered["reason"])
	var forged := UpdateClient.verify(_env(dir, "forged.json"),
		dir.path_join("tampered.pck"), trusted, 1, "preview", 1)
	check("manifest edited to match tampered PCK rejected (signature)",
		not forged["ok"] and "signature" in forged["reason"], forged["reason"])
	var unsigned := UpdateClient.verify(_env(dir, "unsigned.json"), pck, trusted, 1, "preview", 1)
	check("unsigned rejected", not unsigned["ok"], unsigned["reason"])
	var wrong_key := UpdateClient.verify(_env(dir, "wrongkey.json"), pck, trusted, 1, "preview", 1)
	check("unknown key_id rejected", not wrong_key["ok"], wrong_key["reason"])
	var high_base := UpdateClient.verify(_env(dir, "highbase.json"), pck, trusted, 1, "preview", 1)
	check("min-base too high rejected", not high_base["ok"], high_base["reason"])
	var replay := UpdateClient.verify(_env(dir, "replay.json"), pck, trusted, 1, "preview", 1)
	check("downgrade/replay rejected", not replay["ok"], replay["reason"])
	var channel: Dictionary = UpdateClient.verify(_env(dir, "channel.json"), pck, trusted, 1, "preview", 1)
	check("cross-channel rejected", not channel["ok"], channel["reason"])
	# Canonical form exact bytes vs Python reference string.
	var canon: String = UpdateClient.canonical_json({"b": 1, "a": [true, "x"], "c": {"z": 2.0}})
	check("canonical_json sorted/compact/int-float", canon == '{"a":[true,"x"],"b":1,"c":{"z":2}}', canon)
	# Rollback state machine incl. persistence.
	var state := {"active": 1, "previous": 0, "pending": 2, "boot_attempts": 0, "blacklist": []}
	var d1: Dictionary = UpdateClient.begin_boot(state)
	check("pending boot 1 loads pending", d1["action"] == "load_pending")
	var d2: Dictionary = UpdateClient.begin_boot(d1["state"])
	check("pending boot 2 without boot-ok rolls back + blacklists",
		d2["action"] == "rollback" and d2["version_code"] == 1
		and 2 in d2["state"]["blacklist"], str(d2["state"]))
	check("blacklisted version never re-offered",
		not UpdateClient.is_offerable({"version_code": 2}, d2["state"]))
	var ok_state: Dictionary = UpdateClient.mark_boot_ok(
		{"active": 1, "previous": 0, "pending": 2, "boot_attempts": 1, "blacklist": []})
	check("boot-ok promotes pending, keeps previous",
		ok_state["active"] == 2 and ok_state["previous"] == 1 and ok_state["pending"] == 0)
	var state_path := dir.path_join("state.json")
	UpdateClient.save_state(d2["state"], state_path)
	check("state persists to disk", UpdateClient.load_state(state_path)["blacklist"] == [2])
	# Real PCK via PCKPacker; Python signs its manifest between phases.
	var marker := dir.path_join("marker.txt")
	var mf := FileAccess.open(marker, FileAccess.WRITE)
	mf.store_string("updater-marker-v2")
	mf.close()
	var packer := PCKPacker.new()
	var real_pck := dir.path_join("real.pck")
	check("PCKPacker start", packer.pck_start(real_pck) == OK)
	check("PCKPacker add_file", packer.add_file("res://updater_test_marker.txt", marker) == OK)
	check("PCKPacker flush", packer.flush() == OK)
	var rf := FileAccess.open(real_pck, FileAccess.READ)
	var req := {"file_name": "real.pck", "size_bytes": rf.get_length(),
		"sha256": FileAccess.get_sha256(real_pck)}
	rf.close()
	var out := FileAccess.open(dir.path_join("real_request.json"), FileAccess.WRITE)
	out.store_string(JSON.stringify(req))
	out.close()


func _phase2(dir: String, trusted: Dictionary) -> void:
	var real_pck := dir.path_join("real.pck")
	var result: Dictionary = UpdateClient.verify(_env(dir, "real.json"), real_pck, trusted, 1, "preview", 1)
	check("real PCK python-signed verifies in GDScript", result["ok"], result["reason"])
	check("load_resource_pack(real PCK)",
		ProjectSettings.load_resource_pack(real_pck, false))
	check("marker readable from mounted pack",
		FileAccess.get_file_as_string("res://updater_test_marker.txt") == "updater-marker-v2")
