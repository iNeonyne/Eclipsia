extends SceneTree
## Headless logic tests. Run from arena-blazium/:
##   ~/workspace/tools/bin/blazium --headless --path . \
##     --script res://combat_candidate/tests/test_combat_candidate.gd
## Exit 0 = all pass. Deterministic advance() ticks, no frame waits.

const Telegraph := preload("res://combat_candidate/telegraph_geometry.gd")
const Areas := preload("res://combat_candidate/combat_areas.gd")
const DamageDataScript := preload("res://combat_candidate/damage_data.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")
const TokenScript := preload("res://combat_candidate/attack_token_pool.gd")
const CooldownScript := preload("res://combat_candidate/cooldown_tracker.gd")
const DummyScript := preload("res://combat_candidate/enemy_dummy.gd")
const TouchScript := preload("res://combat_candidate/touch_controls.gd")

var _pass := 0
var _fail := 0


func check(name: String, ok: bool) -> void:
	if ok:
		_pass += 1
		print("PASS ", name)
	else:
		_fail += 1
		print("FAIL ", name)


func _init() -> void:
	# Telegraph geometry: red + shape, wedge == damage volume, ellipse squashed.
	check("telegraph colour is red", Telegraph.RED.r > 0.9 and Telegraph.RED.g < 0.2)
	var ring := Telegraph.ellipse_ring_points(56.0)
	var max_y := 0.0
	for p in ring:
		max_y = maxf(max_y, absf(p.y))
	check("ellipse ring squashed ry=0.45rx", absf(max_y - 56.0 * 0.45) < 0.01)
	check("wedge contains centre-line point",
		Telegraph.contains_point(Vector2(100, 0), 150.0, 35.0))
	check("wedge rejects behind attacker",
		not Telegraph.contains_point(Vector2(-100, 0), 150.0, 35.0))
	check("wedge rejects beyond length",
		not Telegraph.contains_point(Vector2(151, 0), 150.0, 35.0))
	check("wedge rejects outside angle",
		not Telegraph.contains_point(Vector2(50, 80), 150.0, 35.0))
	var fill_half := Telegraph.wedge_fill_points(150.0, 35.0, 0.5)
	var fill_full := Telegraph.wedge_fill_points(150.0, 35.0, 1.0)
	check("fill reaches full shape exactly at progress 1",
		fill_full[13].length() > fill_half[13].length()
		and absf(fill_full[13].x - 150.0) < 0.01)

	# DamageData + health + i-frames.
	var hp = HealthScript.new()
	hp.setup(100.0, 0.60)
	var dmg = DamageDataScript.make(12.0, &"dummy_1", 1)
	check("damage data valid + typed flag", dmg.is_valid() and dmg.damage_types == 1)
	check("first hit applies", hp.take_damage(dmg) and hp.health == 88.0)
	check("i-frames block immediate second hit",
		not hp.take_damage(dmg) and hp.health == 88.0)
	hp.advance(0.61)
	check("hit applies after i-frames expire",
		hp.take_damage(dmg) and hp.health == 76.0)
	check("invalid damage rejected",
		not hp.take_damage(DamageDataScript.make(0.0, &"dummy_1", 2)))

	# Attack token: one at a time + 0.30 s gap.
	var pool = TokenScript.new()
	check("token granted to first", pool.request(&"a", 0.0))
	check("token denied to second while held", not pool.request(&"b", 0.1))
	pool.release(&"a", 1.0)
	check("token denied during 0.30s gap", not pool.request(&"b", 1.2))
	check("token granted after gap", pool.request(&"b", 1.31))

	# Cooldown tracker.
	var cd = CooldownScript.new()
	check("cooldown starts", cd.start(&"dodge", 0.9) and not cd.is_ready(&"dodge"))
	check("cooldown cannot restart while running", not cd.start(&"dodge", 0.9))
	cd.advance(0.91)
	check("cooldown finishes", cd.is_ready(&"dodge"))

	# Enemy dummy full timeline: windup 0.65 / active 0.18 / recovery 0.70 /
	# cooldown 1.20, hit only in active window, once per swing.
	var dummy = DummyScript.new()
	dummy.token_pool = pool  # pool currently held by "b"
	dummy.global_position = Vector2.ZERO
	dummy.target_position = Vector2(120, 0)
	check("dummy blocked while token held by other", not dummy.try_start_attack())
	pool.release(&"b", dummy.clock)
	dummy.advance(0.31)
	check("dummy starts after token gap", dummy.try_start_attack()
		and dummy.state_name() == &"windup")
	var player_hp = HealthScript.new()
	player_hp.setup(100.0, 0.60)
	check("no hit during windup (telegraph only)",
		not dummy.try_hit(&"player", Vector2(100, 0), player_hp)
		and player_hp.health == 100.0)
	dummy.advance(0.66)
	check("active after 0.65s windup", dummy.state_name() == &"active"
		and dummy.is_hitbox_live())
	check("hit lands inside wedge during active",
		dummy.try_hit(&"player", Vector2(100, 0), player_hp)
		and player_hp.health == 88.0)
	check("same swing cannot hit twice",
		not dummy.try_hit(&"player", Vector2(100, 0), player_hp))
	dummy.advance(0.19)
	check("recovery after 0.18s active", dummy.state_name() == &"recovery"
		and not dummy.is_hitbox_live())
	check("no hit during recovery",
		not dummy.try_hit(&"player2", Vector2(100, 0), player_hp))
	dummy.advance(0.71)
	check("cooldown after 0.70s recovery", dummy.state_name() == &"cooldown")
	check("cannot restart during cooldown", not dummy.try_start_attack())
	dummy.advance(1.21)
	check("idle after 1.20s cooldown", dummy.state_name() == &"idle")

	# Aim commits after track half: moving target late in windup must not bend it.
	var dummy2 = DummyScript.new()
	dummy2.global_position = Vector2.ZERO
	dummy2.target_position = Vector2(120, 0)
	dummy2.try_start_attack()
	dummy2.advance(0.1)
	var early_aim: float = dummy2.aim_angle
	dummy2.target_position = Vector2(0, 120)
	dummy2.advance(0.4)  # progress > 0.5, committed
	check("aim committed after track half", dummy2.aim_angle == early_aim)

	# Hitbox/hurtbox layers + active-only monitoring.
	var hb := Areas.make_enemy_hitbox(Telegraph.wedge_points(150.0, 35.0))
	check("hitbox starts non-monitoring, layer/mask set",
		not hb.monitoring and hb.collision_layer == 4 and hb.collision_mask == 8)
	Areas.set_hitbox_active(hb, true)
	check("hitbox monitoring only when activated", hb.monitoring)
	var hurt := Areas.make_player_hurtbox(24.0)
	check("hurtbox monitorable on player layer",
		hurt.monitorable and hurt.collision_layer == 8)

	# Touch helpers: deadzone, clamp, button circles. (Device NOT RUN.)
	check("joystick deadzone", TouchScript.joystick_vector(
		Vector2.ZERO, Vector2(5, 0)) == Vector2.ZERO)
	check("joystick clamped to length 1", absf(TouchScript.joystick_vector(
		Vector2.ZERO, Vector2(900, 0)).length() - 1.0) < 0.001)
	check("joystick direction kept", TouchScript.joystick_vector(
		Vector2(100, 100), Vector2(100, 190)).y > 0.9)
	check("button circle hit/miss",
		TouchScript.in_circle(Vector2(10, 0), Vector2.ZERO, 52.0)
		and not TouchScript.in_circle(Vector2(80, 0), Vector2.ZERO, 52.0))

	print("RESULT pass=%d fail=%d" % [_pass, _fail])
	quit(0 if _fail == 0 else 1)
