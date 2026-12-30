extends SceneTree
## Headless: blazium --headless --path . --script res://combat_iso_candidate/tests/test_combat_iso.gd
const C := preload("res://combat_iso_candidate/combat_iso.gd")
const FD := preload("res://combat_candidate/frame_data.gd")
const IM := preload("res://iso_candidate/iso_math.gd")
var _p := 0
var _f := 0
var evs: Array = []

func check(n: String, ok: bool) -> void:
	if ok: _p += 1; print("PASS ", n)
	else: _f += 1; print("FAIL ", n)

func step(sim, secs: float, move: Vector2 = Vector2.ZERO) -> void:
	for i in int(round(secs * 60.0)):
		evs.append_array(sim.tick(1.0 / 60.0, {"move": move}))

func count_type(t: StringName) -> int:
	var n := 0
	for e in evs:
		if e["type"] == t: n += 1
	return n

func reach_slash3(sim) -> bool:
	sim.press_attack(); step(sim, 0.30)
	sim.press_attack(); step(sim, 0.10)
	step(sim, 0.20)
	sim.press_attack(); step(sim, 0.10)
	return sim.elyra_state()["action"] == &"blade_slash_3"

func first_of(t: StringName) -> Dictionary:
	for e in evs:
		if e["type"] == t: return e
	return {}

func _init() -> void:
	# ---- frame data authority ----
	check("frame data validates", FD.validate().is_empty())
	check("enemy telegraph >= 0.35s", float(FD.row(&"enemy_swipe")["telegraph_s"]) >= 0.35)
	check("dash cooldown anchored from_start", FD.row(&"dash")["cooldown_anchor"] == &"from_start")

	# ---- telegraph contains == damage volume (all 3 RED shapes) ----
	var shapes := [
		C.make_telegraph(&"wedge", Vector2.ZERO, Vector2(1, 0), 0.0),
		C.make_telegraph(&"diamond", Vector2(2, 2), Vector2(1, 0), 1.0),
		C.make_telegraph(&"lane", Vector2.ZERO, Vector2(1, 1).normalized(), 0.0),
	]
	var mismatch := 0
	for t in shapes:
		for gx in range(-8, 25):
			for gy in range(-8, 25):
				for dz in [0.0, 0.5, 1.0]:
					var pt := Vector2(gx, gy) * 0.25
					var z: float = float(t["z"]) + float(dz)
					if C.would_damage(t, pt, z) != C.telegraph_contains(t, pt, z):
						mismatch += 1
	check("contains==damage sampled 3 shapes x grid x dz", mismatch == 0)
	var wedge: Dictionary = shapes[0]
	check("wedge hits ahead in range", C.telegraph_contains(wedge, Vector2(1.5, 0), 0.0))
	check("wedge misses behind", not C.telegraph_contains(wedge, Vector2(-1, 0), 0.0))
	check("wedge misses out of range", not C.telegraph_contains(wedge, Vector2(2.0, 0), 0.0))
	check("wedge misses wide angle", not C.telegraph_contains(wedge, Vector2(0.5, 1.2), 0.0))
	check("diamond contains corner-ish", C.telegraph_contains(shapes[1], Vector2(3.2, 3.2), 1.0))
	check("diamond rejects outside", not C.telegraph_contains(shapes[1], Vector2(3.5, 2), 1.0))
	check("lane contains ahead", C.telegraph_contains(shapes[2], Vector2(1.5, 1.7), 0.0))
	check("lane rejects side", not C.telegraph_contains(shapes[2], Vector2(0.2, 1.5), 0.0))
	check("telegraphs are RED", (wedge["color"] as Color).r > 0.9 and (wedge["color"] as Color).g < 0.2)
	check("polygons non-empty", C.telegraph_polygon(wedge).size() >= 3
			and C.telegraph_polygon(shapes[1]).size() == 4
			and C.telegraph_polygon(shapes[2]).size() == 4)
	# elevation tolerance: stair-height ok, full cliff level blocked
	check("elevation +0.5 inside volume", C.telegraph_contains(wedge, Vector2(1, 0), 0.5))
	check("elevation +1.0 blocked", not C.telegraph_contains(wedge, Vector2(1, 0), 1.0))

	# ---- A-114: no shards idle, shards on attack ----
	evs.clear()
	var sim = C.new()
	step(sim, 1.0)
	check("no idle crystals/shards", count_type(&"shards") == 0 and count_type(&"slash_start") == 0)

	# ---- combo chain 1->2->3 via cancel windows ----
	evs.clear()
	sim = C.new()
	sim.press_attack(); step(sim, 0.30) # slash1 cancel opens 0.26
	sim.press_attack(); step(sim, 0.10)
	check("combo reached slash2", sim.elyra_state()["action"] == &"blade_slash_2")
	step(sim, 0.20) # slash2 cancel opens +0.22
	sim.press_attack(); step(sim, 0.10)
	check("combo reached slash3", sim.elyra_state()["action"] == &"blade_slash_3")
	var order: Array = []
	for e in evs:
		if e["type"] == &"slash_start": order.append(e["action"])
	check("combo order 1,2,3", order == [&"blade_slash_1", &"blade_slash_2", &"blade_slash_3"])
	check("shards on every slash", count_type(&"shards") == 3)
	step(sim, 1.2)
	check("combo ends free", sim.elyra_state()["state"] == &"free")

	# ---- input buffer: early press chains, stale press expires ----
	evs.clear()
	sim = C.new()
	sim.press_attack(); step(sim, 13.0 / 60.0) # t=0.217, cancel opens 0.26
	sim.press_attack() # buffered 0.10s -> alive at window open
	step(sim, 0.15)
	check("buffered press chains", sim.elyra_state()["action"] == &"blade_slash_2")
	evs.clear()
	sim = C.new()
	sim.press_attack(); step(sim, 0.10)
	sim.press_attack() # expires 0.20, before cancel window 0.26
	step(sim, 0.60)
	check("stale buffer does not chain", count_type(&"slash_start") == 1
			and sim.elyra_state()["state"] == &"free")

	# ---- cancel into dash ----
	evs.clear()
	sim = C.new()
	sim.press_attack(); step(sim, 0.30)
	sim.press_dash(); step(sim, 0.05, Vector2(1, 0))
	check("cancel slash into dash", sim.elyra_state()["state"] == &"dash"
			and count_type(&"dash_start") == 1)

	# ---- dash i-frames, afterimages, cooldown ----
	evs.clear()
	sim = C.new()
	sim.press_dash(); step(sim, 0.10, Vector2(1, 0))
	check("dash i-frames during active", sim.is_elyra_iframe())
	step(sim, 0.30) # dash done (0.37), cooldown until 0.45 from start
	check("i-frames end after dash", not sim.is_elyra_iframe())
	check("afterimage events spawned", count_type(&"afterimage") >= 3)
	sim.press_dash(); step(sim, 0.03, Vector2(1, 0)) # t~0.43 < 0.45
	check("dash blocked on cooldown", sim.elyra_state()["state"] == &"free")
	step(sim, 0.10, Vector2(1, 0)) # buffered dash fires once cooldown ends
	check("dash allowed after cooldown", count_type(&"dash_start") == 2)

	# ---- blade hit: damage, hitstop, knockback direction (iso SE) ----
	evs.clear()
	sim = C.new()
	var hid: int = sim.add_husk(Vector2(0.8, 0.8))
	sim.press_attack(); step(sim, 1.0 / 60.0, Vector2(1, 1))
	step(sim, 0.35)
	var hit := first_of(&"husk_hit")
	check("slash damages husk", not hit.is_empty()
			and absf(float(sim.husk_state(hid)["hp"]) - 48.0) < 0.01)
	check("hitstop event on hit", not hit.is_empty() and float(hit["hitstop_s"]) > 0.0)
	var kb: Vector2 = hit.get("knockback", Vector2.ZERO)
	check("knockback along grid SE facing", kb.x > 0.0 and kb.y > 0.0
			and absf(kb.x - kb.y) < 0.01)
	check("knockback screen dir is down (iso SE)", IM.grid_dir_to_screen_dir(kb).y > 0.9)
	check("husk pushed SE in grid", (sim.husk_state(hid)["pos"] as Vector2).x > 0.8
			and (sim.husk_state(hid)["pos"] as Vector2).y > 0.8)

	# ---- blade misses: behind / out of range / elevation ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(-1, 0))
	sim.press_attack(); step(sim, 1.0 / 60.0, Vector2(1, 0)); step(sim, 0.4)
	check("slash misses husk behind", count_type(&"husk_hit") == 0)
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(2.5, 0))
	sim.press_attack(); step(sim, 1.0 / 60.0, Vector2(1, 0)); step(sim, 0.4)
	check("slash misses out of range", count_type(&"husk_hit") == 0)
	evs.clear()
	sim = C.new(Vector2.ZERO, 0.0)
	hid = sim.add_husk(Vector2(1, 0), 1.0) # one cliff level up
	sim.press_attack(); step(sim, 1.0 / 60.0, Vector2(1, 0)); step(sim, 0.4)
	check("slash blocked by elevation", count_type(&"husk_hit") == 0)

	# ---- husk AI: approach->windup(telegraph)->active->recover, hits ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0))
	step(sim, 0.10)
	check("husk windup with RED telegraph", sim.husk_state(hid)["state"] == &"windup"
			and sim.active_telegraphs().size() == 1)
	step(sim, 0.80)
	var tg := first_of(&"telegraph_start")
	var act := first_of(&"husk_active")
	check("telegraph duration >=0.35s", not tg.is_empty() and not act.is_empty()
			and float(act["at"]) - float(tg["at"]) >= 0.35)
	check("standing in telegraph takes damage", absf(float(sim.elyra_state()["hp"]) - 85.0) < 0.01)
	step(sim, 1.0)
	check("husk recovers to approach", sim.husk_state(hid)["state"] == &"approach")
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(5, 0))
	step(sim, 0.5)
	check("husk approaches from aggro range", sim.husk_state(hid)["state"] == &"approach"
			and (sim.husk_state(hid)["pos"] as Vector2).x < 5.0)
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(9, 0))
	step(sim, 0.5)
	check("husk idle out of aggro", sim.husk_state(hid)["state"] == &"idle")

	# ---- dash i-frame through the telegraph ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0))
	step(sim, 0.55) # windup running, active at ~0.67
	sim.press_dash(); step(sim, 0.50, Vector2(1, 0)) # dash east through husk
	check("dash through telegraph: no damage", float(sim.elyra_state()["hp"]) == 100.0)
	check("evaded event emitted", count_type(&"elyra_evaded") == 1)

	# ---- attack token: only one husk attacks, gap respected ----
	evs.clear()
	sim = C.new()
	var h1: int = sim.add_husk(Vector2(1.2, 0))
	var h2: int = sim.add_husk(Vector2(-1.2, 0))
	step(sim, 0.30)
	var windups := 0
	for id in [h1, h2]:
		if sim.husk_state(id)["state"] == &"windup": windups += 1
	check("token: exactly one windup", windups == 1)
	step(sim, 1.40) # first recover ends ~1.55, token gap 0.30
	check("token gap: second not yet started", count_type(&"telegraph_start") == 1)
	step(sim, 0.40)
	check("second husk attacks after gap", count_type(&"telegraph_start") == 2)

	# ---- stagger interrupts windup; death releases token ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0))
	step(sim, 0.20)
	check("pre-stagger windup", sim.husk_state(hid)["state"] == &"windup")
	sim.apply_hit_to_husk(hid, 5.0, 30.0, Vector2(2, 0), &"blade_slash_3")
	check("poise break staggers", sim.husk_state(hid)["state"] == &"stagger"
			and sim.active_telegraphs().is_empty())
	step(sim, 0.80)
	check("staggered swipe never lands", count_type(&"elyra_hit") == 0)
	evs.clear()
	sim = C.new()
	h1 = sim.add_husk(Vector2(1.2, 0))
	h2 = sim.add_husk(Vector2(-1.2, 0))
	step(sim, 0.20)
	sim.apply_hit_to_husk(h1, 999.0, 0.0, Vector2.ZERO)
	evs.append_array(sim.drain_events()) # external hits queue until drained
	check("lethal hit kills husk", sim.husk_state(h1)["state"] == &"dead"
			and count_type(&"husk_dead") == 1)
	step(sim, 0.60)
	check("death frees token for other husk", count_type(&"telegraph_start") == 2)

	# ---- elyra hurt/death, move resolver hook, determinism ----
	evs.clear()
	sim = C.new()
	sim.apply_hit_to_elyra(30.0, Vector2(1, 0), &"enemy_swipe")
	check("elyra hurt state", sim.elyra_state()["state"] == &"hurt"
			and absf(float(sim.elyra_state()["hp"]) - 70.0) < 0.01)
	step(sim, 0.70) # hurt invulnerability (0.60s) must expire first
	sim.apply_hit_to_elyra(999.0, Vector2.ZERO)
	check("elyra death", sim.elyra_state()["state"] == &"dead")
	sim = C.new()
	sim.move_resolver = func(_from: Vector2, to: Vector2) -> Vector2:
		return Vector2(minf(to.x, 0.5), to.y)
	step(sim, 0.5, Vector2(1, 0))
	check("move_resolver clamps (IsoWorld hook)", (sim.elyra_state()["pos"] as Vector2).x <= 0.5)
	var a = C.new(); a.add_husk(Vector2(2.5, 0.5))
	var b = C.new(); b.add_husk(Vector2(2.5, 0.5))
	for s in [a, b]:
		s.press_attack(); step(s, 0.3, Vector2(1, 0))
		s.press_dash(); step(s, 0.7, Vector2(0, 1))
	check("deterministic same inputs same state",
			(a.elyra_state()["pos"] as Vector2).is_equal_approx(b.elyra_state()["pos"])
			and a.elyra_state()["hp"] == b.elyra_state()["hp"]
			and a.husk_state(1)["hp"] == b.husk_state(1)["hp"])

	# ---- QC fix 1: actor z update API + resolver receives actor/z ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1, 0), 1.0)
	check("set_husk_z updates elevation", sim.set_husk_z(hid, 0.0)
			and float(sim.husk_state(hid)["z"]) == 0.0)
	check("set_elyra_z updates elevation", sim.set_elyra_z(0.5)
			and float(sim.elyra_state()["z"]) == 0.5)
	sim.set_elyra_z(0.0)
	check("set_actor_z unknown id rejected", not sim.set_actor_z(999, 1.0))
	check("set_actor_z non-finite rejected", not sim.set_actor_z(0, NAN)
			and float(sim.elyra_state()["z"]) == 0.0)
	sim.press_attack(); step(sim, 1.0 / 60.0, Vector2(1, 0)); step(sim, 0.4)
	check("slash hits after z brought into tolerance", count_type(&"husk_hit") >= 1)
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(3, 0), 0.5)
	sim.set_elyra_z(0.25)
	var resolver_calls: Array = []
	sim.move_resolver = func(actor_id: int, _from: Vector2, to: Vector2, z: float) -> Variant:
		resolver_calls.append([actor_id, z])
		if actor_id == 0:
			return Vector3(to.x, to.y, 1.0) # terrace step: pos+z atomically
		return to
	step(sim, 0.3, Vector2(1, 0))
	var saw_elyra := false
	var saw_husk := false
	for c in resolver_calls:
		if int(c[0]) == 0 and absf(float(c[1]) - 0.25) < 0.001: saw_elyra = true
		if int(c[0]) == hid and absf(float(c[1]) - 0.5) < 0.001: saw_husk = true
	check("move_resolver receives actor id and z", saw_elyra and saw_husk)
	check("move_resolver Vector3 sets terrace z", float(sim.elyra_state()["z"]) == 1.0)

	# ---- QC fix 2: slash-3 cooldown on dash-cancel and on hurt ----
	evs.clear()
	sim = C.new()
	check("reach slash3 (dash-cancel case)", reach_slash3(sim))
	step(sim, 0.25) # inside slash-3 cancel window
	sim.press_dash(); step(sim, 0.05, Vector2(1, 0))
	check("dash-cancelled slash3", sim.elyra_state()["state"] == &"dash")
	step(sim, 0.40) # dash over; slash-3 cooldown still running
	sim.press_attack(); step(sim, 0.05)
	check("slash3 cooldown blocks attack after dash-cancel",
			count_type(&"slash_start") == 3 and sim.elyra_state()["state"] == &"free")
	step(sim, 0.30)
	sim.press_attack(); step(sim, 0.05)
	check("attack allowed after slash3 cooldown (dash-cancel)",
			count_type(&"slash_start") == 4)
	evs.clear()
	sim = C.new()
	check("reach slash3 (hurt case)", reach_slash3(sim))
	sim.apply_hit_to_elyra(10.0, Vector2.ZERO)
	step(sim, 0.40) # hurt over, cooldown still running
	sim.press_attack(); step(sim, 0.05)
	check("slash3 cooldown blocks attack after hurt interrupt",
			count_type(&"slash_start") == 3 and sim.elyra_state()["state"] == &"free")
	step(sim, 0.70)
	sim.press_attack(); step(sim, 0.05)
	check("attack allowed after slash3 cooldown (hurt)",
			count_type(&"slash_start") == 4)

	# ---- QC fix 3: hurt invulnerability, anti-stunlock ----
	evs.clear()
	sim = C.new()
	check("first hit lands", sim.apply_hit_to_elyra(10.0, Vector2.ZERO)
			and absf(float(sim.elyra_state()["hp"]) - 90.0) < 0.01)
	step(sim, 0.20)
	check("hit during hurt ignored (no stunlock)",
			not sim.apply_hit_to_elyra(10.0, Vector2.ZERO)
			and absf(float(sim.elyra_state()["hp"]) - 90.0) < 0.01)
	step(sim, 0.20) # t=0.40: hurt ended on original timer, grace remains
	check("hurt timer not reset by blocked hit",
			sim.elyra_state()["state"] == &"free" and sim.elyra_state()["invulnerable"])
	check("hit during invuln grace ignored",
			not sim.apply_hit_to_elyra(10.0, Vector2.ZERO))
	step(sim, 0.30) # t=0.70 > 0.60 window
	check("hit lands after invulnerability expires",
			sim.apply_hit_to_elyra(10.0, Vector2.ZERO)
			and absf(float(sim.elyra_state()["hp"]) - 80.0) < 0.01)

	# ---- QC fix 4: husk elevation stalemate repositions/disengages ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0), 1.0) # at range, one cliff level up
	var start_pos: Vector2 = sim.husk_state(hid)["pos"]
	step(sim, 0.5)
	check("elevation-blocked husk repositions (orbits), no telegraph",
			(sim.husk_state(hid)["pos"] as Vector2).distance_to(start_pos) > 0.5
			and count_type(&"telegraph_start") == 0)
	sim.set_husk_z(hid, 0.0) # integrator brings it down the stairs
	step(sim, 0.2)
	check("husk attacks once elevation resolves",
			count_type(&"telegraph_start") == 1)
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0), 1.0)
	step(sim, 4.3) # full orbit search, no route
	check("elevation-blocked husk disengages instead of freezing",
			sim.husk_state(hid)["state"] == &"idle"
			and count_type(&"husk_disengage") == 1
			and count_type(&"telegraph_start") == 0)
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(5, 0))
	step(sim, 0.3)
	sim.apply_hit_to_elyra(999.0, Vector2.ZERO)
	var dead_pos: Vector2 = sim.husk_state(hid)["pos"]
	step(sim, 0.5)
	check("husk does not chase dead Elyra",
			sim.husk_state(hid)["state"] == &"idle"
			and (sim.husk_state(hid)["pos"] as Vector2).is_equal_approx(dead_pos))

	# ---- QC fix 5: stagger respects enemy cooldown, no chain-stagger ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0))
	step(sim, 0.95) # windup+active done, in recover
	check("pre-stagger recover", sim.husk_state(hid)["state"] == &"recover")
	sim.apply_hit_to_husk(hid, 5.0, 30.0, Vector2.ZERO)
	check("stagger during recover keeps cooldown schedule",
			sim.husk_state(hid)["state"] == &"stagger"
			and float(sim.husk_state(hid)["cooldown_remaining"]) > 1.0)
	step(sim, 0.70) # stagger over; canon cooldown still running
	check("no immediate re-windup after stagger",
			count_type(&"telegraph_start") == 1)
	step(sim, 0.80)
	check("cooldown still blocks re-windup", count_type(&"telegraph_start") == 1)
	step(sim, 0.50) # projected recovery end + 1.20s cooldown passed
	check("husk re-attacks after cooldown", count_type(&"telegraph_start") == 2)
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0))
	step(sim, 0.20)
	sim.apply_hit_to_husk(hid, 1.0, 30.0, Vector2.ZERO) # stagger (windup)
	step(sim, 0.40)
	sim.apply_hit_to_husk(hid, 1.0, 999.0, Vector2.ZERO) # poise break again
	step(sim, 0.30) # 0.70 total > 0.60 stagger if timer was not reset
	check("poise break during stagger does not reset stagger timer",
			sim.husk_state(hid)["state"] != &"stagger")

	# ---- QC fix 6: active_telegraphs / husk_state return copies ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0))
	step(sim, 0.10)
	var tg_copy: Dictionary = sim.active_telegraphs()[0]
	tg_copy["range"] = 99.0
	tg_copy["origin"] = Vector2(99, 99)
	var tg_fresh: Dictionary = sim.active_telegraphs()[0]
	check("mutating active_telegraphs copy cannot change damage volume",
			absf(float(tg_fresh["range"]) - 1.7) < 0.001
			and (tg_fresh["origin"] as Vector2).distance_to(Vector2(1.2, 0)) < 0.1
			and C.would_damage(tg_fresh, Vector2.ZERO, 0.0))
	var hs_copy: Dictionary = sim.husk_state(hid)["telegraph"]
	hs_copy["range"] = 99.0
	check("mutating husk_state telegraph copy is harmless",
			absf(float(sim.husk_state(hid)["telegraph"]["range"]) - 1.7) < 0.001)

	# ---- QC fix 7: unknown husk shape errors + wedge fallback ----
	evs.clear()
	sim = C.new()
	hid = sim.add_husk(Vector2(1.2, 0), 0.0, &"bogus_shape")
	evs.append_array(sim.drain_events())
	check("unknown husk shape falls back to wedge (not silent)",
			sim.husk_state(hid)["shape"] == &"wedge"
			and count_type(&"husk_shape_fallback") == 1)
	step(sim, 0.10)
	check("fallback wedge telegraph is live and damaging",
			sim.active_telegraphs().size() == 1
			and sim.active_telegraphs()[0]["shape"] == &"wedge"
			and C.would_damage(sim.active_telegraphs()[0], Vector2.ZERO, 0.0))
	var bogus_tg := C.make_telegraph(&"nope", Vector2.ZERO, Vector2(1, 0), 0.0)
	check("make_telegraph unknown shape falls back to wedge",
			bogus_tg["shape"] == &"wedge"
			and C.telegraph_contains(bogus_tg, Vector2(1, 0), 0.0))

	# ---- QC fix 8: variable-dt determinism (fixed-step accumulator) ----
	var partitions := []
	var p30: Array = []; for i in 60: p30.append(1.0 / 30.0)
	var p60: Array = []; for i in 120: p60.append(1.0 / 60.0)
	var p144: Array = []; for i in 288: p144.append(1.0 / 144.0)
	var pirr: Array = []
	for i in 40: pirr.append_array([0.021, 0.007, 0.013, 0.009])
	partitions = [p30, p60, p144, pirr]
	var finals: Array = []
	for part in partitions:
		var vsim = C.new()
		vsim.add_husk(Vector2(2.5, 0.5))
		vsim.press_attack()
		for dt in part:
			vsim.tick(float(dt), {"move": Vector2(1, 0)})
		finals.append([vsim.elyra_state()["pos"], vsim.elyra_state()["hp"],
				vsim.husk_state(1)["pos"], vsim.husk_state(1)["hp"], vsim.now])
	var var_ok := true
	for f in finals:
		if (f[0] as Vector2).distance_to(finals[0][0]) > 0.0001: var_ok = false
		if f[1] != finals[0][1] or f[3] != finals[0][3]: var_ok = false
		if (f[2] as Vector2).distance_to(finals[0][2]) > 0.0001: var_ok = false
		if absf(float(f[4]) - float(finals[0][4])) > 0.0001: var_ok = false
	# now < 2.0 equally in every partition: hitstop froze sim time.
	check("variable-dt partitions give same result (2s at 30/60/144/irregular)",
			var_ok and float(finals[0][4]) > 1.9 and float(finals[0][4]) < 2.0)

	print("RESULT %d/%d PASS" % [_p, _p + _f])
	quit(1 if _f > 0 else 0)
