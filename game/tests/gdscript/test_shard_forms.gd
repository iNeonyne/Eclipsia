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
