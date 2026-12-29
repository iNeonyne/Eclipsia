extends SceneTree
## Independent QC breaker probes (Lane E2) for Lane B2 elyra_blade.
## Not maker tests: edge cases outside the 61-check suite.

const BladeData := preload("res://combat_candidate/elyra_blade/blade_data.gd")
const BladeScript := preload("res://combat_candidate/elyra_blade/elyra_blade.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")


func _init() -> void:
	# 1. Large single advance() overshoot past recovery into combo window:
	#    window should expire if 10 s elapsed, not stay freshly open.
	var b = BladeScript.new()
	b.try_attack()
	b.advance(10.0)
	print("PROBE overshoot10 state=", b.state_name(), " combo_index=",
			b.combo_index, " shards=", b.shards_visible())

	# 2. try_hit consumption when damage is blocked by i-frames:
	#    second attempt same swing after i-frames expire.
	var hp = HealthScript.new()
	hp.setup(100.0, 0.05)
	var primer = BladeScript.new()
	primer.try_attack()
	primer.advance(0.13)
	primer.try_hit(&"dummy", Vector2(80, 0), hp)  # hp 90, iframes 0.05
	var b2 = BladeScript.new()
	b2.try_attack()
	b2.advance(0.13)  # swing, hp still invincible (no hp.advance yet)
	var first: bool = b2.try_hit(&"dummy", Vector2(80, 0), hp)
	hp.advance(0.10)  # i-frames expire, still same swing
	var retry: bool = b2.try_hit(&"dummy", Vector2(80, 0), hp)
	print("PROBE iframe-consume first=", first, " retry_same_swing=", retry,
			" hp=", hp.health)

	# 3. try_hit with null health consumes target for the swing.
	var b3 = BladeScript.new()
	b3.try_attack()
	b3.advance(0.13)
	var null_hit: bool = b3.try_hit(&"dummy", Vector2(80, 0), null)
	var hp3 = HealthScript.new()
	hp3.setup(100.0, 0.0)
	var after_null: bool = b3.try_hit(&"dummy", Vector2(80, 0), hp3)
	print("PROBE null-health null=", null_hit, " after=", after_null,
			" hp=", hp3.health)

	# 4. GOLD_ACCENT red-law (not in maker colour loop).
	var g: Color = BladeData.GOLD_ACCENT
	print("PROBE gold=", g, " reads_red=", g.r > 0.9 and g.g < 0.2 and g.b < 0.2)

	# 5. Forms at later chapters: stubs must stay disabled even in ch.3.
	var b5 = BladeScript.new()
	b5.chapter = 3
	print("PROBE forms ch3 dual=", b5.try_switch_form(&"dual"),
			" scythe=", b5.try_switch_form(&"scythe"),
			" crystal=", b5.try_switch_form(&"crystal_blade"),
			" current=", b5.current_form)

	# 6. Arc edge cases: origin, exact rim, just outside half-angle.
	print("PROBE arc origin=", BladeScript.arc_contains(Vector2.ZERO, 120.0, 50.0),
			" rim=", BladeScript.arc_contains(Vector2(120, 0), 120.0, 50.0),
			" outside_angle=", BladeScript.arc_contains(
					Vector2.from_angle(deg_to_rad(51.0)) * 80.0, 120.0, 50.0))

	# 7. Finisher + huge advance: must end idle, cooldown cleared, no shards.
	var b7 = BladeScript.new()
	for i in 3:
		b7.try_attack()
		b7.advance(0.13)
		b7.advance(0.05)
		if i < 2:
			b7.try_attack()  # buffer next
		b7.advance(0.40)
	b7.advance(10.0)
	print("PROBE finisher-overshoot state=", b7.state_name(),
			" combo=", b7.combo_index, " cd=", b7.cooldown_remaining(),
			" shards=", b7.shards_visible(),
			" can_attack=", b7.try_attack())

	# 8. Aim commit: facing changed mid-swing must not move the arc.
	var b8 = BladeScript.new()
	b8.facing_angle = 0.0
	b8.try_attack()
	b8.advance(0.13)
	b8.facing_angle = PI  # player turns; swing aim stays committed
	var hp8 = HealthScript.new()
	hp8.setup(100.0, 0.0)
	print("PROBE aim-commit hit_original_dir=",
			b8.try_hit(&"dummy", Vector2(80, 0), hp8), " hp=", hp8.health)

	quit(0)
