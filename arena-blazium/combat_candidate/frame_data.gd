extends RefCounted
## Single frame-data table (combat-frame-data skill). Seconds authoritative,
## 60fps frames derived. Candidate numbers preserved from existing blade/
## enemy timings; tune on device. A-114: Ch1 one crystal blade only.

const ROWS := {
	&"blade_slash_1": {"actor": &"elyra", "startup_s": 0.12, "active_s": 0.14,
		"recovery_s": 0.18, "cooldown_s": 0.0, "cooldown_anchor": &"from_recovery_end",
		"telegraph_s": 0.0, "telegraph_shape": &"none", "cancel_into": [&"blade_slash_2", &"dash"],
		"cancel_from_s": 0.26, "cancel_to_s": 0.44, "buffer_s": 0.10, "hitstop_s": 0.03,
		"move_speed_mult": 0.4, "status": &"candidate"},
	&"blade_slash_2": {"actor": &"elyra", "startup_s": 0.08, "active_s": 0.14,
		"recovery_s": 0.18, "cooldown_s": 0.0, "cooldown_anchor": &"from_recovery_end",
		"telegraph_s": 0.0, "telegraph_shape": &"none", "cancel_into": [&"blade_slash_3", &"dash"],
		"cancel_from_s": 0.22, "cancel_to_s": 0.40, "buffer_s": 0.10, "hitstop_s": 0.03,
		"move_speed_mult": 0.0, "status": &"candidate"},
	&"blade_slash_3": {"actor": &"elyra", "startup_s": 0.10, "active_s": 0.18,
		"recovery_s": 0.32, "cooldown_s": 0.45, "cooldown_anchor": &"from_recovery_end",
		"telegraph_s": 0.0, "telegraph_shape": &"none", "cancel_into": [&"dash"],
		"cancel_from_s": 0.28, "cancel_to_s": 0.60, "buffer_s": 0.10, "hitstop_s": 0.06,
		"move_speed_mult": 0.0, "status": &"candidate"},
	&"dash": {"actor": &"elyra", "startup_s": 0.03, "active_s": 0.22,
		"recovery_s": 0.12, "cooldown_s": 0.45, "cooldown_anchor": &"from_start",
		"telegraph_s": 0.0, "telegraph_shape": &"none", "cancel_into": [],
		"cancel_from_s": 0.0, "cancel_to_s": 0.0, "buffer_s": 0.12, "hitstop_s": 0.0,
		"move_speed_mult": 2.8, "status": &"candidate"},
	&"enemy_swipe": {"actor": &"enemy", "startup_s": 0.65, "active_s": 0.18,
		"recovery_s": 0.70, "cooldown_s": 1.20, "cooldown_anchor": &"from_recovery_end",
		"telegraph_s": 0.65, "telegraph_shape": &"red_wedge", "cancel_into": [],
		"cancel_from_s": 0.0, "cancel_to_s": 0.0, "buffer_s": 0.0, "hitstop_s": 0.03,
		"move_speed_mult": 0.0, "status": &"candidate"},
}

static func row(id: StringName) -> Dictionary:
	return ROWS.get(id, {})

static func total_s(id: StringName) -> float:
	var r := row(id)
	return float(r.get("startup_s", 0.0)) + float(r.get("active_s", 0.0)) \
			+ float(r.get("recovery_s", 0.0))

static func frames(seconds: float) -> int:
	return int(round(seconds * 60.0))

static func validate() -> Array[String]:
	var errors: Array[String] = []
	for id: StringName in ROWS:
		var r: Dictionary = ROWS[id]
		if float(r["telegraph_s"]) > float(r["startup_s"]):
			errors.append("%s telegraph>startup" % id)
		if float(r["startup_s"]) < 0.0 or float(r["active_s"]) <= 0.0 \
				or float(r["recovery_s"]) < 0.0 or float(r["cooldown_s"]) < 0.0:
			errors.append("%s negative/zero phase" % id)
		if not (r["cooldown_anchor"] in [&"from_start", &"from_active_end", &"from_recovery_end"]):
			errors.append("%s unanchored cooldown" % id)
		if not (r["cancel_into"] as Array).is_empty():
			if float(r["cancel_from_s"]) < float(r["startup_s"]):
				errors.append("%s cancel before active" % id)
			if float(r["cancel_to_s"]) > total_s(id):
				errors.append("%s cancel after total" % id)
		if float(r["cancel_to_s"]) < float(r["cancel_from_s"]):
			errors.append("%s cancel window inverted" % id)
		for target: StringName in r["cancel_into"]:
			if not ROWS.has(target):
				errors.append("%s cancel target missing %s" % [id, target])
		if float(r["buffer_s"]) < 0.0 or float(r["hitstop_s"]) < 0.0:
			errors.append("%s negative buffer/hitstop" % id)
		if r["actor"] == &"enemy" and r["telegraph_shape"] == &"none":
			errors.append("%s enemy telegraph shape missing" % id)
		if r["actor"] == &"enemy" and float(r["telegraph_s"]) < 0.35:
			errors.append("%s enemy telegraph too short" % id)
	return errors
