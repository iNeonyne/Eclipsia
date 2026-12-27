extends AutoworkTest
## Combat-lead cycle: element/weakness, analysis, repair energy,
## skill-driven form change, Elyra<->CombatKit integration.
## Canon: §3.3 repair converter, §3.4 ult floor, §4.3 weakness
## x1.35/resist x0.65 + analysis 3/8/15, master §7 form change as
## part of skill execution. No art, logic only.

func test_weakness_resist_neutral_multipliers() -> void:
	var e := CorruptedRemnant.new()
	assert_almost_eq(e.element_multiplier(&"radiance"), 1.35, 0.001)
	assert_almost_eq(e.element_multiplier(&"neutral"), 1.0, 0.001)
	assert_almost_eq(e.element_multiplier(&"ember"), 1.0, 0.001)
	assert_almost_eq(e.element_multiplier(&"eclipse"), 1.35, 0.001)
	e.resist_elements = [&"void"]
	assert_almost_eq(e.element_multiplier(&"void"), 0.65, 0.001)
	assert_almost_eq(e.element_multiplier(&"eclipse"), 1.35, 0.001)
	e.free()

func test_take_damage_applies_element_and_analysis() -> void:
	var e := CorruptedRemnant.new()
	e.hp = 1000.0
	e.max_hp = 1000.0
	assert_true(e.take_damage(20.0, &"radiance"))
	assert_almost_eq(e.last_damage_taken, 27.0, 0.001) ## 20 x 1.35.
	assert_true(e.take_damage(20.0)) ## Basic: element-neutral.
	assert_almost_eq(e.last_damage_taken, 20.0, 0.001)
	assert_eq(e.analysis_level(), 0)
	e.take_damage(1.0)
	assert_eq(e.analysis_level(), 1) ## 3 hits: suspected.
	for i in 5:
		e.take_damage(1.0)
	assert_eq(e.analysis_level(), 2) ## 8 hits: confirmed.
	for i in 7:
		e.take_damage(1.0)
	assert_eq(e.analysis_level(), 3) ## 15 hits: exact.
	assert_false(e.take_damage(0.0, &"radiance")) ## No free analysis.
	assert_eq(e.analysis_hits, 15)
	e.free()

func test_strike_elements_basic_neutral_skill_fixed() -> void:
	var kit := CombatKit.new()
	kit.debug_unlock_all = true
	assert_true(kit.try_basic())
	assert_eq(kit.last_strike_element, &"neutral")
	kit.basic_cooldown = 0.0
	kit.unlock_dawnbrand()
	assert_true(kit.try_skill(0))
	assert_eq(kit.last_strike_element, &"radiance")
	kit.free()

func test_skill_in_form_morphs_then_fires() -> void:
	var kit := CombatKit.new()
	kit.debug_unlock_all = true
	var strikes: Array = []
	kit.strike_requested.connect(
		func(_s, _r, _a, _d, id): strikes.append(id))
	# Cinder Halo is Sword S1: asking from Dual morphs first (0.35 s),
	# skill fires only when shards lock into Sword form.
	assert_true(kit.try_skill_in_form(CombatKit.Form.SWORD, 0))
	assert_eq(kit.current_form, CombatKit.Form.SWORD)
	assert_true(kit.is_morphing())
	assert_eq(strikes.size(), 0)
	for t in 21:
		kit.tick(1.0 / 60.0)
	assert_false(kit.is_morphing())
	assert_eq(strikes, [&"cinder_halo"])
	assert_eq(kit.last_strike_element, &"ember")
	kit.free()

func test_skill_in_form_denied_never_queues() -> void:
	var kit := CombatKit.new() ## Real progression: Sword locked Ch.2.
	assert_false(kit.try_skill_in_form(CombatKit.Form.SWORD, 0))
	assert_eq(kit.current_form, CombatKit.Form.DUAL)
	for t in 30:
		kit.tick(1.0 / 60.0)
	assert_false(kit.is_morphing())
	# Cooldown also denies up front instead of queueing a late fire.
	kit.debug_unlock_all = true
	kit.set_skill_cooldown(CombatKit.Form.SCYTHE, 0, 5.0)
	assert_false(kit.try_skill_in_form(CombatKit.Form.SCYTHE, 0))
	assert_eq(kit.current_form, CombatKit.Form.DUAL)
	kit.free()

func test_repair_converter_canon_numbers() -> void:
	var elyra := Elyra.new()
	elyra.hp = 50.0
	elyra.crystal_integrity = 30.0
	assert_false(elyra.try_repair_convert()) ## No energy yet.
	elyra.gain_repair_energy(25.0)
	assert_true(elyra.try_repair_convert())
	assert_almost_eq(elyra.repair_energy, 0.0, 0.001)
	assert_almost_eq(elyra.hp, 68.0, 0.001) ## +18% of 100 max HP.
	assert_almost_eq(elyra.crystal_integrity, 70.0, 0.001) ## +40.
	# Full pools: refuse, spend nothing.
	elyra.hp = Elyra.MAX_HP
	elyra.crystal_integrity = Elyra.CRYSTAL_INTEGRITY_MAX
	elyra.gain_repair_energy(100.0)
	assert_false(elyra.try_repair_convert())
	assert_almost_eq(elyra.repair_energy, 100.0, 0.001)
	elyra.free()

func test_elyra_runs_combat_kit_and_shield_absorbs() -> void:
	var elyra := Elyra.new()
	assert_true(elyra.forms is CombatKit)
	elyra.forms.debug_unlock_all = true
	elyra.forms.current_form = CombatKit.Form.SWORD
	assert_true(elyra.forms.try_skill(2)) ## Forgeheart Aegis.
	assert_almost_eq(elyra.shield_hp, 14.0, 0.001) ## 14% max HP.
	assert_true(elyra.take_damage(20.0))
	assert_almost_eq(elyra.hp, 94.0, 0.001) ## Shield ate 14, HP took 6.
	assert_almost_eq(elyra.shield_hp, 0.0, 0.001)
	elyra.free()

func test_kill_and_clean_dodge_feed_repair_energy() -> void:
	var elyra := Elyra.new()
	var e := CorruptedRemnant.new()
	elyra.register_combat_target(e)
	assert_true(e in elyra.aim_candidates)
	e.strike_evaded.emit()
	assert_almost_eq(elyra.repair_energy,
		Elyra.REPAIR_GAIN_CLEAN_DODGE, 0.001)
	e.hp = 1.0
	assert_true(e.take_damage(50.0, &"radiance"))
	assert_almost_eq(elyra.repair_energy,
		Elyra.REPAIR_GAIN_CLEAN_DODGE + Elyra.REPAIR_GAIN_KILL, 0.001)
	elyra.free()
	e.free()

func test_elyra_dawnbrand_gate_and_ult_floor() -> void:
	var elyra := Elyra.new()
	assert_false(elyra.forms.is_dawnbrand_unlocked())
	assert_false(elyra.forms.try_skill(0))
	elyra.forms.unlock_dawnbrand()
	assert_true(elyra.forms.try_skill(0))
	# Ultimate at 3 HP: self-damage floored, never below 1 HP (§3.4).
	elyra.forms.debug_unlock_all = true
	elyra.forms.add_ult_gauge(CombatKit.ULT_GAUGE_MAX)
	elyra.hp = 3.0
	assert_true(elyra._perform_ultimate())
	assert_almost_eq(elyra.hp, 1.0, 0.001)
	assert_true(elyra.crystal_integrity < Elyra.CRYSTAL_INTEGRITY_MAX)
	elyra.free()
