extends SceneTree
## Headless pure-function selftest: blazium --headless --path . -s selftest.gd
const Staging := preload("cast_staging.gd")

func _init() -> void:
	var fails := 0
	var chk := func(cond: bool, msg: String) -> void:
		print(("PASS " if cond else "FAIL ") + msg)
		if not cond:
			fails += 1
	chk.call(Staging.entries().size() == 25, "entries=25")
	chk.call(Staging.briarford_npcs().size() == 8, "briarford=8")
	chk.call(Staging.enemy_slots().size() == 7, "enemy+boss slots=7")
	chk.call(Staging.entry("boss_corrupted_remnant")["world_h_m"] == 2.45, "boss h=2.45")
	chk.call(Staging.entry("nope").is_empty(), "unknown id empty")
	var s := Staging.resolve_direction("nia", Vector3(0, 0, 1))
	chk.call(s["use_dir"] == "S" and s["authored"] and not s["flip_h"], "S authored")
	var w := Staging.resolve_direction("nia", Vector3(-1, 0, 0))
	chk.call(w["use_dir"] == "S" and w["flip_h"] and not w["authored"], "W falls back S+flip, not authored")
	var n := Staging.resolve_direction("nia", Vector3(0, 0, -1))
	chk.call(n["sector"] == "N" and n["use_dir"] == "S" and not n["authored"], "N falls back S (known gap)")
	var idle := Staging.motion_at("nia", 1.0)
	var walk := Staging.motion_at("nia", 1.0, 2.0, "walk")
	var tele := Staging.motion_at("enemy_caster", 1.0, 0.0, "telegraph")
	chk.call(idle["bob_m"] >= 0.0 and idle["bob_m"] < 0.03, "idle bob sane")
	chk.call(walk["bob_m"] >= 0.0 and walk["bob_m"] <= 0.04, "walk bob sane")
	chk.call(tele["squash"] == 0.94 and tele["emissive_mul"] > 1.2, "telegraph squash+emissive")
	chk.call(Staging.motion_at("nia", 1.0) == idle, "motion deterministic")
	print("SELFTEST ", "PASS" if fails == 0 else "FAIL %d" % fails)
	quit(1 if fails > 0 else 0)
