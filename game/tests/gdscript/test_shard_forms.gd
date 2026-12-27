extends AutoworkTest
## Blazium Autowork unit tests — shard canon invariants (no scene needed).
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript

func test_shard_pool_is_twelve() -> void:
	assert_eq(ShardForms.SHARD_COUNT, 12)

func test_three_forms_each_three_skills() -> void:
	assert_eq(ShardForms.FORMS.size(), 3)
	for form: Dictionary in ShardForms.FORMS:
		assert_eq((form["skills"] as Array).size(), 3)

func test_dual_unlocked_ch1_sword_scythe_locked() -> void:
	var sf := ShardForms.new()
	assert_true(sf.is_form_unlocked(ShardForms.Form.DUAL))
	assert_false(sf.is_form_unlocked(ShardForms.Form.SWORD))
	assert_false(sf.is_form_unlocked(ShardForms.Form.SCYTHE))
	sf.free()

func test_ult_self_damage_fraction_and_floor_spec() -> void:
	assert_gt(ShardForms.ULT_SELF_DAMAGE_FRACTION, 0.0)
	assert_lt(ShardForms.ULT_SELF_DAMAGE_FRACTION, 1.0)
	assert_almost_eq(ShardForms.MORPH_TIME, 0.35, 0.001)

func test_input_buffer_200ms() -> void:
	assert_almost_eq(Elyra.BUFFER_SECONDS, 0.200, 0.001)
	assert_eq(Elyra.BUFFER_FRAMES, 12)

func test_dawnbrand_locked_until_resonance_unlock() -> void:
	var sf := ShardForms.new()
	# Spawn state (KI-05): Dual form + basic chain, Dawnbrand locked.
	assert_true(sf.is_form_unlocked(ShardForms.Form.DUAL))
	assert_false(sf.is_dawnbrand_unlocked())
	assert_false(sf.is_skill_unlocked(ShardForms.Form.DUAL, 0))
	assert_false(sf.try_skill(0)) ## Locked skill never fires.
	assert_true(sf.try_basic()) ## Basic chain stays available.
	sf.basic_cooldown = 0.0
	# Resonance beat unlocks exactly Dawnbrand, idempotently.
	sf.unlock_dawnbrand()
	sf.unlock_dawnbrand()
	assert_true(sf.is_dawnbrand_unlocked())
	assert_true(sf.try_skill(0))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.DUAL, 1))
	sf.free()

func test_allocation_table_exact_and_pool_valid() -> void:
	assert_true(ShardForms.pool_is_valid())
	assert_eq(ShardForms.allocation_for(ShardForms.Form.DUAL, false), [4, 4, 4])
	assert_eq(ShardForms.allocation_for(ShardForms.Form.SWORD, false), [7, 2, 3])
	assert_eq(ShardForms.allocation_for(ShardForms.Form.SCYTHE, false), [6, 4, 2])
	assert_eq(ShardForms.allocation_for(ShardForms.Form.DUAL, true), [6, 6, 0])
	assert_eq(ShardForms.allocation_for(ShardForms.Form.SWORD, true), [10, 2, 0])
	assert_eq(ShardForms.allocation_for(ShardForms.Form.SCYTHE, true), [6, 6, 0])
	# Stable identities: 4 large / 5 medium / 3 small in every state.
	for form in 3:
		for ult in [false, true]:
			var ids: Array = []
			for group: Array in ShardForms.assignments_for(form, ult):
				ids.append_array(group)
			ids.sort()
			assert_eq(ids, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])

func test_layouts_countable_min_separation() -> void:
	# Freeze-frame test (§32.6): every pair of shard centres stays
	# further apart than the longest shard (11.0 px), idle and at
	# swing extremes, every form/ultimate/facing.
	var longest := ShardForms.shard_dimensions(0).x
	for form in 3:
		for ult in [false, true]:
			for fi in 8:
				var facing := Vector2.from_angle(TAU * float(fi) / 8.0)
				for oi in 4:
					var oa := TAU * float(oi) / 4.0
					for swing in [-1.0, 0.0, 0.5, 1.0]:
						var pos := ShardForms.layout_positions(
								form, facing, oa, swing, 200.0, ult)
						assert_eq(pos.size(), 12)
						assert_gt(ShardForms.layout_min_separation(pos), longest)

func test_morph_travel_stays_countable() -> void:
	var sf := ShardForms.new()
	sf.debug_unlock_all = true
	for step in 3:
		sf.switch_cooldown_left = 0.0
		assert_true(sf.try_switch())
		for t in 22:
			assert_gt(ShardForms.layout_min_separation(
					sf.shard_positions()), 11.0)
			sf.tick(1.0 / 60.0)
	sf.free()

func test_ult_floor_never_raises_hp_or_resurrects() -> void:
	assert_almost_eq(ShardForms.hp_after_ultimate(100.0, 100.0), 92.0, 0.001)
	assert_almost_eq(ShardForms.hp_after_ultimate(5.0, 100.0), 1.0, 0.001)
	assert_almost_eq(ShardForms.hp_after_ultimate(1.0, 100.0), 1.0, 0.001)
	assert_almost_eq(ShardForms.hp_after_ultimate(0.5, 100.0), 0.5, 0.001)
	assert_almost_eq(ShardForms.hp_after_ultimate(0.0, 100.0), 0.0, 0.001)
	assert_almost_eq(ShardForms.ultimate_self_damage(100.0, 3.0), 2.0, 0.001)

func test_skill_locked_until_its_form_unlocks() -> void:
	var sf := ShardForms.new()
	# Sword S1 preset must not read as unlocked before Ch.2 form unlock.
	assert_false(sf.is_skill_unlocked(ShardForms.Form.SWORD, 0))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.SCYTHE, 0))
	sf.current_form = ShardForms.Form.SWORD
	assert_false(sf.try_basic()) ## Locked form cannot act.
	assert_false(sf.try_skill(0))
	# Form unlock grants S1 immediately (§27.2), not S2/S3.
	assert_true(sf.unlock_form(ShardForms.Form.SWORD))
	assert_true(sf.is_form_unlocked(ShardForms.Form.SWORD))
	assert_true(sf.is_skill_unlocked(ShardForms.Form.SWORD, 0))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.SWORD, 1))
	assert_true(sf.unlock_skill(ShardForms.Form.SWORD, 1))
	assert_true(sf.is_skill_unlocked(ShardForms.Form.SWORD, 1))
	# Dual form unlock / milestone API never grants Dawnbrand.
	var fresh := ShardForms.new()
	assert_true(fresh.unlock_form(ShardForms.Form.DUAL))
	assert_false(fresh.unlock_skill(ShardForms.Form.DUAL, 0))
	assert_false(fresh.is_dawnbrand_unlocked())
	fresh.free()
	sf.free()

func test_ult_doubles_skill_cooldown_not_basic_chain() -> void:
	var sf := ShardForms.new()
	sf.debug_unlock_all = true
	sf.add_ult_gauge(ShardForms.ULT_GAUGE_MAX)
	assert_gt(sf.try_ultimate(100.0, 100.0), 0.0)
	sf.basic_cooldown = 0.23
	sf.set_skill_cooldown(ShardForms.Form.DUAL, 0, 1.0)
	sf.tick(0.1)
	assert_almost_eq(sf.basic_cooldown, 0.13, 0.001) ## Chain timing 1x.
	assert_almost_eq(sf.skill_cooldown_left(ShardForms.Form.DUAL, 0),
			0.8, 0.001) ## Skill cooldown 2x in ultimate.
	sf.free()

func test_forms_three_skills_plus_form_enhancing_ult() -> void:
	# Canon §27: Dual/Sword/Scythe, each 3 skills + 1 ultimate, fixed
	# element per form, unlock chapters 1/2/4, ults gated to Ch.8 flag.
	var chapters := [1, 2, 4]
	var elements := ["Radiance", "Ember", "Void"]
	for form in 3:
		var data: Dictionary = ShardForms.FORMS[form]
		assert_eq(int(data["unlock_chapter"]), chapters[form])
		assert_eq(String(data["element"]), elements[form])
		assert_eq((data["skills"] as Array).size(), 3)
		assert_true((data["ultimate"] as Dictionary).has("id"))
	var sf := ShardForms.new()
	sf.add_ult_gauge(ShardForms.ULT_GAUGE_MAX)
	assert_almost_eq(sf.try_ultimate(100.0, 100.0), -1.0, 0.001)
	sf.free()

func test_hp_after_ultimate_nonfinite_is_safe() -> void:
	# QC: hp_after_ultimate(NAN) returned NaN (NaN slips past <= 1).
	assert_almost_eq(ShardForms.hp_after_ultimate(NAN, 100.0), 1.0, 0.001)
	assert_true(is_finite(ShardForms.hp_after_ultimate(NAN, NAN)))
	assert_almost_eq(ShardForms.hp_after_ultimate(50.0, NAN), 50.0, 0.001)
	assert_almost_eq(ShardForms.hp_after_ultimate(50.0, INF), 50.0, 0.001)
	assert_almost_eq(ShardForms.ultimate_self_damage(NAN, 50.0), 0.0, 0.001)
	assert_almost_eq(ShardForms.ultimate_self_damage(100.0, NAN), 0.0, 0.001)
	assert_almost_eq(ShardForms.hp_after_ultimate(100.0, 100.0), 92.0, 0.001)

func test_shard_tick_and_gauge_nan_do_not_poison() -> void:
	var sf := ShardForms.new()
	sf.basic_cooldown = 0.23
	sf.set_skill_cooldown(ShardForms.Form.DUAL, 0, 1.0)
	sf.add_ult_gauge(40.0)
	sf.tick(NAN)
	sf.tick(INF)
	sf.add_ult_gauge(NAN)
	assert_almost_eq(sf.basic_cooldown, 0.23, 0.001)
	assert_almost_eq(sf.skill_cooldown_left(ShardForms.Form.DUAL, 0),
			1.0, 0.001)
	assert_almost_eq(sf.ult_gauge, 40.0, 0.001)
	sf.tick(0.1) ## Still advances after the refused ticks.
	assert_almost_eq(sf.basic_cooldown, 0.13, 0.001)
	sf.free()
