extends AutoworkTest
## Cycle2 combat lead: player-proto direct-call unlock gating
## (Dual/Dawnbrand@resonance/Sword ch2/Scythe ch4/ult ch8, S2/S3
## locked), canon skill-id inventory, TTK tuning pins, enemy
## windup failsafe + hyperarmor displacement. Playbooks 07/17/48.

const DUAL := Combat3DFormKit.Form.DUAL
const SWORD := Combat3DFormKit.Form.SWORD
const SCYTHE := Combat3DFormKit.Form.SCYTHE


func _proto() -> Combat3DPlayerProto:
	var p := Combat3DPlayerProto.new()
	add_child(p)
	p._build()
	return p


func test_spawn_state_dual_basic_only() -> void:
	var p := _proto()
	assert_true(p.is_form_unlocked(DUAL))
	assert_false(p.is_form_unlocked(SWORD))
	assert_false(p.is_form_unlocked(SCYTHE))
	assert_false(p.is_dawnbrand_unlocked())
	for slot in 3:
		assert_false(p.is_skill_unlocked(DUAL, slot))
	assert_false(p.is_ultimate_unlocked())
	# Direct calls refuse locked verbs, no state consumed.
	assert_false(p.set_form(SWORD))
	assert_false(p.set_form(SCYTHE))
	assert_eq(p.form, DUAL)
	assert_false(p.cycle_form()) # Dual-only: no-op refusal
	assert_eq(p.try_skill(0, []), -1)
	assert_eq(p.skill_cooldown_left(0), 0.0)
	assert_false(p.try_ultimate())
	assert_almost_eq(p.hp, Combat3DPlayerProto.MAX_HP, 0.001)
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	p.free()


func test_unlock_order_resonance_ch2_ch4_ch8() -> void:
	var p := _proto()
	# Dawnbrand is resonance-only: generic skill unlock refuses it.
	assert_false(p.unlock_skill(DUAL, 0))
	assert_false(p.is_dawnbrand_unlocked())
	p.unlock_dawnbrand()
	p.unlock_dawnbrand() # idempotent
	assert_true(p.is_dawnbrand_unlocked())
	assert_false(p.is_skill_unlocked(DUAL, 1)) # S2/S3 stay locked
	assert_false(p.is_skill_unlocked(DUAL, 2))
	# Sword Ch.2 grants form + S1 only; cycle skips locked Scythe.
	assert_true(p.unlock_form(SWORD))
	assert_true(p.is_skill_unlocked(SWORD, 0))
	assert_false(p.is_skill_unlocked(SWORD, 1))
	assert_true(p.cycle_form())
	assert_eq(p.form, SWORD)
	assert_true(p.cycle_form())
	assert_eq(p.form, DUAL) # Scythe skipped, not landed on
	# Scythe Ch.4, S2/S3 by milestone, ult Ch.8.
	assert_true(p.unlock_form(SCYTHE))
	assert_true(p.is_skill_unlocked(SCYTHE, 0))
	assert_false(p.is_skill_unlocked(SCYTHE, 2))
	assert_true(p.unlock_skill(SCYTHE, 2))
	assert_true(p.is_skill_unlocked(SCYTHE, 2))
	assert_false(p.try_ultimate())
	p.unlock_ultimate()
	assert_true(p.try_ultimate())
	assert_true(p.hp >= 1.0) # self-damage floor 1
	p.free()


func test_apply_story_unlocks_sync_and_fallback() -> void:
	var p := _proto()
	p.debug_unlock_all = true
	assert_true(p.set_form(SCYTHE))
	p.debug_unlock_all = false
	# Quest story_unlocks shape, Ch.1 pre-resonance: falls to Dual.
	p.apply_story_unlocks({"forms": ["dual_blades"],
			"skill_slots": {"dual_blades": 0, "sword": 0,
					"scythe": 0},
			"ultimate": false})
	assert_eq(p.form, DUAL)
	assert_false(p.is_dawnbrand_unlocked())
	# Ch.4 + resonance sync widens exactly to the save's state.
	p.apply_story_unlocks({"forms": ["dual_blades", "sword",
					"scythe"],
			"skill_slots": {"dual_blades": 1, "sword": 1,
					"scythe": 1},
			"ultimate": false})
	assert_true(p.is_dawnbrand_unlocked())
	assert_true(p.set_form(SCYTHE))
	assert_false(p.is_skill_unlocked(SCYTHE, 1)) # S2 still locked
	assert_false(p.is_ultimate_unlocked())
	p.free()


func test_buffered_locked_ult_drained_not_late() -> void:
	var p := _proto()
	p.buffer.push(&"ultimate", 1000)
	p.consume_buffered(1000, Vector3.ZERO)
	assert_false(p.buffer.has(&"ultimate", 1000)) # drained
	p.unlock_ultimate()
	p.consume_buffered(1100, Vector3.ZERO)
	assert_false(p.ult_active()) # never fires late after unlock
	p.free()


func test_arena_is_qa_unlocked() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	assert_true(arena.player.debug_unlock_all)
	assert_true(arena.player.set_form(SCYTHE))
	arena.free()


func test_canon_skill_id_inventory() -> void:
	var expect := [
		["dawnbrand_arc", "twinfall_cross", "radiant_waltz"],
		["cinder_halo", "emberfall_cleave", "forgeheart_aegis"],
		["umbral_lance", "reapers_toll", "grave_orbit"],
	]
	for form in 3:
		for slot in 3:
			var s := Combat3DFormKit.skill(form, slot)
			assert_eq(String(s["id"]), expect[form][slot])
			# Cooldown aligned to canon; mechanic honestly flagged.
			assert_almost_eq(float(s["cooldown"]),
					float(s["canon"]["cooldown"]), 0.001)
			assert_eq(String(s["mechanic_status"]),
					"candidate_mismatch")
	assert_eq(Combat3DFormKit.ultimate_id(DUAL), "twin_seraphim")
	assert_eq(Combat3DFormKit.ultimate_id(SWORD), "cinder_sovereign")
	assert_eq(Combat3DFormKit.ultimate_id(SCYTHE), "pale_harvest")


func test_basic_ttk_tuning_pins() -> void:
	# Analytic basic-only TTK (hits x cooldown) inside 48 gates:
	# regular 1-8 s, boss 15-90 s, every form.
	for form in 3:
		var b := Combat3DFormKit.basic(form)
		var dps := float(b["damage"]) / float(b["cooldown"])
		assert_true(60.0 / dps >= 1.0 and 60.0 / dps <= 8.0,
				"frontline ttk form %d" % form)
		assert_true(600.0 / dps >= 15.0 and 600.0 / dps <= 90.0,
				"boss ttk form %d" % form)
	# Scythe/Dual basic DPS ratio = canon chain ratio ~0.82.
	var dual := Combat3DFormKit.basic(DUAL)
	var scythe := Combat3DFormKit.basic(SCYTHE)
	var ratio := (float(scythe["damage"]) / float(scythe["cooldown"])) \
			/ (float(dual["damage"]) / float(dual["cooldown"]))
	assert_true(ratio > 0.78 and ratio < 0.86, "ratio %f" % ratio)
	# Dual/Sword reach ratio = canon radius ratio 92/108 ~0.85.
	var sword := Combat3DFormKit.basic(SWORD)
	var reach_ratio := float(dual["reach"]) / float(sword["reach"])
	assert_true(reach_ratio > 0.82 and reach_ratio < 0.88)


func test_windup_failsafe_self_recovers() -> void:
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	d.configure("frontline")
	d.begin_windup()
	assert_eq(d.state, Combat3DRemnantDummy.State.WINDUP)
	# Owner never resolves: telegraph 0.65 + 0.5 grace, then recovery.
	for i in 90:
		d.tick(0.016, Vector3(0, 0, 2), true)
	assert_eq(d.state, Combat3DRemnantDummy.State.RECOVERY)
	d.free()


func test_hyperarmor_refuses_displacement() -> void:
	var boss := Combat3DRemnantDummy.new()
	add_child(boss)
	boss.configure("boss")
	boss.position = Vector3.ZERO
	boss.begin_windup()
	assert_true(boss.hyperarmor_active())
	assert_false(boss.apply_displacement(Vector3(1, 0, 0), 2.0))
	assert_almost_eq(boss.position.x, 0.0, 0.001)
	# Non-armored frontline still gets pulled (counterplay kept).
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	d.configure("frontline")
	d.position = Vector3.ZERO
	assert_true(d.apply_displacement(Vector3(1, 0, 0), 1.0))
	assert_almost_eq(d.position.x, 1.0, 0.001)
	boss.free()
	d.free()
