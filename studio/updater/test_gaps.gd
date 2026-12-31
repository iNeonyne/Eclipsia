extends SceneTree
## Headless: expiry/rollout/kill/telemetry/repair/metered/storage/base
## inventory (spec §7c). Bucket values cross-checked vs test_gaps.py.

var fails := 0

func check(name: String, cond: bool) -> void:
	print(("PASS  " if cond else "FAIL  ") + name)
	if not cond:
		fails += 1

func _init() -> void:
	var now := 1800000000
	var state := {"active": 4, "blacklist": [], "install_id": "install-abc",
		"channel": "preview"}
	# Expiry
	check("no expiry none", UpdateClient.manifest_freshness({}, now) == "none")
	check("fresh", UpdateClient.manifest_freshness(
		{"expires_at": now + 10}, now) == "fresh")
	check("stale", UpdateClient.manifest_freshness(
		{"expires_at": now - 10}, now) == "stale")
	check("expired", UpdateClient.manifest_freshness(
		{"expires_at": now - UpdateClient.EXPIRY_GRACE_SEC - 1},
		now) == "expired")
	check("stale cannot force", not UpdateClient.update_requirement(
		{"version_code": 5, "mandatory": true, "expires_at": now - 10},
		state, now)["forced"])
	check("expired not offered", not UpdateClient.is_offerable(
		{"version_code": 5,
			"expires_at": now - UpdateClient.EXPIRY_GRACE_SEC - 1},
		state, now))
	# Rollout (cross-checked vs python)
	check("bucket abc/5 = 48",
		UpdateClient.rollout_bucket("install-abc", 5) == 48)
	check("bucket abc/6 = 82",
		UpdateClient.rollout_bucket("install-abc", 6) == 82)
	check("inside 50% rollout", UpdateClient.is_offerable(
		{"version_code": 5, "rollout_percent": 50}, state, now))
	check("outside 50% rollout", not UpdateClient.is_offerable(
		{"version_code": 6, "rollout_percent": 50}, state, now))
	# Kill switch
	check("halted not offered", not UpdateClient.is_offerable(
		{"version_code": 5, "halted": true}, state, now))
	check("rollout 0 not offered", not UpdateClient.is_offerable(
		{"version_code": 5, "rollout_percent": 0}, state, now))
	check("halted cannot force", not UpdateClient.update_requirement(
		{"version_code": 5, "mandatory": true, "halted": true},
		state, now)["forced"])
	check("signed blacklist", not UpdateClient.is_offerable(
		{"version_code": 5, "blacklisted_version_codes": [5]}, state, now))
	# Install id
	var st2 := UpdateClient.ensure_install_id(UpdateClient.default_state())
	check("install id generated", String(st2["install_id"]).length() == 32)
	check("install id stable",
		UpdateClient.ensure_install_id(st2)["install_id"] == st2["install_id"])
	# Metered / storage
	var mb := 1024 * 1024
	check("wifi proceeds", UpdateClient.download_gate(
		80 * mb, "wifi", false, 1000000000000)["action"] == "proceed")
	check("metered warns", UpdateClient.download_gate(
		80 * mb, "metered", false, 1000000000000)["action"] == "warn_metered")
	check("metered consent proceeds", UpdateClient.download_gate(
		80 * mb, "metered", true, 1000000000000)["action"] == "proceed")
	var g := UpdateClient.download_gate(80 * mb, "wifi", false, 10 * mb)
	check("storage blocks", g["action"] == "blocked_storage"
		and int(g["required_bytes"]) == 165 * mb)
	# Repair
	var files := [
		{"path": "a.gd", "sha256": "aa".repeat(32), "size": 10},
		{"path": "b.glb", "sha256": "bb".repeat(32), "size": 20},
		{"path": "c.png", "sha256": "cc".repeat(32), "size": 30}]
	var plan := UpdateClient.repair_plan(files,
		{"a.gd": "aa".repeat(32), "b.glb": "dd".repeat(32)})
	check("repair missing+mismatch", not plan["ok"]
		and plan["missing"] == ["c.png"]
		and plan["mismatched"] == ["b.glb"]
		and int(plan["redownload_bytes"]) == 50)
	# Telemetry queue round-trip (user://updates, cleaned after)
	var m := {"version_code": 5, "channel": "preview",
		"pck": {"sha256": "abcdef0123456789"}}
	check("patch id", UpdateClient.patch_id(m) == "preview-5-abcdef01")
	UpdateClient.clear_telemetry_queue()
	var ev := UpdateClient.telemetry_event("download", m, state, "ok", 123, "", now)
	check("telemetry append", UpdateClient.append_telemetry(ev))
	var queue := UpdateClient.load_telemetry_queue()
	check("telemetry queue round-trip", queue.size() == 1
		and queue[0]["patch_id"] == "preview-5-abcdef01"
		and int(queue[0]["bytes"]) == 123)
	UpdateClient.clear_telemetry_queue()
	check("telemetry cleared", UpdateClient.load_telemetry_queue().is_empty())
	# Bundled base inventory
	var bundled := UpdateClient.load_bundled_inventory()
	check("base inventory bundled", bool(bundled.get("bundled", false))
		and bundled["files"].size() > 0)
	check("load_inventory(0) = bundled",
		UpdateClient.load_inventory(0)["files"].size()
			== bundled["files"].size())
	var delta := UpdateClient.delta_plan(bundled["files"],
		{"files": bundled["files"], "deleted": []})
	check("first delta vs itself downloads nothing",
		delta["download"].is_empty() and delta["deleted"].is_empty())
	print("ALL PASS" if fails == 0 else str(fails) + " FAIL")
	quit(1 if fails else 0)
