extends SceneTree
## Headless: resume plan, progress, channels, forced update, part pinning.

var fails := 0

func check(name: String, cond: bool) -> void:
	print(("PASS  " if cond else "FAIL  ") + name)
	if not cond:
		fails += 1

func _init() -> void:
	# Resume
	check("fresh", UpdateClient.resume_plan(0, 100)["action"] == "fresh")
	var r := UpdateClient.resume_plan(40, 100)
	check("resume offset+range", r["action"] == "resume" and r["offset"] == 40
		and r["range_header"] == "Range: bytes=40-")
	check("complete", UpdateClient.resume_plan(100, 100)["action"] == "complete")
	check("oversize restarts", UpdateClient.resume_plan(101, 100)["action"] == "restart")
	# Part pinning: resume only against same signed pack/channel.
	var info := {"version_code": 5, "sha256": "AB", "size_bytes": 100,
		"channel": "beta"}
	check("part matches", UpdateClient.part_matches(info, 5, "ab", 100, "beta"))
	check("part wrong hash refused",
		not UpdateClient.part_matches(info, 5, "cd", 100, "beta"))
	check("part wrong channel refused",
		not UpdateClient.part_matches(info, 5, "ab", 100, "stable"))
	# Channels
	check("beta channel valid", UpdateClient.valid_channel("beta"))
	check("junk channel invalid", not UpdateClient.valid_channel("nightly"))
	check("beta manifest url",
		UpdateClient.manifest_url("beta").ends_with("manifest-beta.json"))
	check("junk channel no url", UpdateClient.manifest_url("nightly") == "")
	var st := UpdateClient.default_state()
	check("default channel preview", st["channel"] == "preview")
	# Forced update
	var state := {"active": 4, "blacklist": []}
	check("optional not forced",
		not UpdateClient.update_requirement({"version_code": 5}, state)["forced"])
	check("mandatory forced", UpdateClient.update_requirement(
		{"version_code": 5, "mandatory": true}, state)["forced"])
	check("below min_supported forced", UpdateClient.update_requirement(
		{"version_code": 5, "min_supported_version_code": 5}, state)["forced"])
	check("not newer never forced", not UpdateClient.update_requirement(
		{"version_code": 4, "mandatory": true}, state)["forced"])
	# Progress
	var info2 := UpdateClient.progress_info(50, 200, 50, 1.0)
	check("progress percent", is_equal_approx(info2["percent"], 25.0))
	check("progress speed", is_equal_approx(info2["speed_bps"], 50.0))
	check("progress eta", is_equal_approx(info2["eta_sec"], 3.0))
	check("format MB", UpdateClient.format_bytes(1048576) == "1.0 MB")
	# Unsigned manifest can never verify (forced gate runs after this).
	var unsigned := UpdateClient.verify_signature(
		{"manifest": {"version_code": 99, "mandatory": true}},
		UpdateClient.TRUSTED_KEYS)
	check("unsigned mandatory rejected", not unsigned["ok"])
	print("ALL PASS" if fails == 0 else str(fails) + " FAIL")
	quit(1 if fails else 0)
