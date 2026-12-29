extends SceneTree
## Cycle 2 Lane B regression: touch drawing/viewport, delta remainder,
## blade combo overshoot, try_hit consumption, LIVE Area2D physics.
##   ~/workspace/tools/bin/blazium --headless --path . \
##     --script res://combat_candidate/tests/test_cycle2_laneB.gd

const TouchScript := preload("res://combat_candidate/touch_controls.gd")
const TouchAttack := preload(
		"res://combat_candidate/elyra_blade/touch_attack_button.gd")
const DummyScript := preload("res://combat_candidate/enemy_dummy.gd")
const BladeScript := preload(
		"res://combat_candidate/elyra_blade/elyra_blade.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")
const DamageDataScript := preload("res://combat_candidate/damage_data.gd")
const TokenScript := preload("res://combat_candidate/attack_token_pool.gd")
const ArenaScene := preload("res://combat_candidate/combat_arena.tscn")

var _pass := 0
var _fail := 0


func check(name: String, ok: bool) -> void:
	if ok:
		_pass += 1
		print("PASS ", name)
	else:
		_fail += 1
		print("FAIL ", name)


func _touch(index: int, pos: Vector2, pressed: bool) -> InputEventScreenTouch:
	var event := InputEventScreenTouch.new()
	event.index = index
	event.position = pos
	event.pressed = pressed
	return event


func _init() -> void:
	_run()


func _run() -> void:
	_test_layout()
	_test_enemy_remainder()
	_test_blade_overshoot()
	_test_try_hit_consumption()
	await _test_touch_drawing_live()
	await _test_live_physics()
	print("RESULT pass=%d fail=%d" % [_pass, _fail])
	quit(0 if _fail == 0 else 1)


func _test_layout() -> void:
	var sizes := [Vector2(1280, 720), Vector2(960, 540), Vector2(800, 480),
			Vector2(1920, 1080), Vector2(1024, 600), Vector2(2400, 1080)]
	for size in sizes:
		var touch = TouchScript.new()
		var attack = TouchAttack.new()
		touch.sync_viewport_size(size)
		attack.sync_viewport_size(size)
		var label := "%dx%d" % [int(size.x), int(size.y)]
		check(label + " centres inside viewport",
				Rect2(Vector2.ZERO, size).has_point(touch.dodge_centre())
				and Rect2(Vector2.ZERO, size).has_point(touch.interact_centre())
				and Rect2(Vector2.ZERO, size).has_point(attack.attack_centre())
				and Rect2(Vector2.ZERO, size).has_point(touch.joystick_home()))
		check(label + " buttons do not overlap",
				attack.attack_centre().distance_to(touch.dodge_centre())
						> attack.attack_radius() + touch.button_radius()
				and attack.attack_centre().distance_to(touch.interact_centre())
						> attack.attack_radius() + touch.button_radius()
				and touch.dodge_centre().distance_to(touch.interact_centre())
						> touch.button_radius() * 2.0)
		touch.free()
		attack.free()
	# Cycle-1 geometry preserved at reference size.
	var touch = TouchScript.new()
	var attack = TouchAttack.new()
	check("1280x720 dodge centre unchanged",
			touch.dodge_centre() == Vector2(1170, 590))
	check("1280x720 attack centre unchanged",
			attack.attack_centre() == Vector2(1030, 490))
	touch.sync_viewport_size(Vector2(960, 540))
	check("viewport sync moves centres (not hardcoded)",
			touch.dodge_centre().x < 960.0 and touch.dodge_centre().x > 800.0
			and touch.button_radius() < TouchScript.BUTTON_RADIUS)
	touch.free()
	attack.free()


func _test_enemy_remainder() -> void:
	var dummy = DummyScript.new()
	dummy.global_position = Vector2.ZERO
	dummy.target_position = Vector2(120, 0)
	dummy.try_start_attack()
	dummy.advance(0.66)  # 0.01 into active, not a fresh 0.18
	dummy.advance(0.16)
	check("enemy remainder: active ends on schedule",
			dummy.state_name() == &"active")
	dummy.advance(0.02)
	check("enemy remainder: recovery after total 0.83",
			dummy.state_name() == &"recovery")
	dummy.free()
	var pool = TokenScript.new()
	var dummy2 = DummyScript.new()
	dummy2.token_pool = pool
	dummy2.target_position = Vector2(120, 0)
	dummy2.try_start_attack()
	dummy2.advance(0.65 + 0.18 + 0.70)  # one jump to cooldown
	check("enemy one-jump advance reaches cooldown",
			dummy2.state_name() == &"cooldown")
	check("token release timestamp exact under overshoot",
			absf(pool.next_start_at() - (1.53 + 0.30)) < 0.001)
	dummy2.advance(5.0)
	check("enemy huge advance settles idle, clock exact",
			dummy2.state_name() == &"idle"
			and absf(dummy2.clock - (1.53 + 5.0)) < 0.001)
	dummy2.free()


func _blade_to_finisher_recovery():
	var blade = BladeScript.new()
	blade.try_attack()
	blade.advance(0.13)
	blade.advance(0.05)
	blade.try_attack()  # buffer hit 2
	blade.advance(0.09 + 0.18 + 0.08)  # recovery1 + assemble2
	blade.advance(0.05)
	blade.try_attack()  # buffer finisher (swing2 left ~0.09)
	blade.advance(0.10 + 0.18 + 0.10 + 0.18)  # to finisher recovery
	return blade


func _test_blade_overshoot() -> void:
	var blade = _blade_to_finisher_recovery()
	check("finisher recovery reached", blade.state_name() == &"recovery"
			and blade.combo_index == 2)
	blade.advance(10.0)  # overshoot recovery + cooldown in one call
	check("overshoot: idle with cooldown tracker spent",
			blade.state_name() == &"idle" and blade.cooldown_remaining() == 0.0)
	check("overshoot: can attack again immediately", blade.try_attack())
	blade.free()
	var blade2 = _blade_to_finisher_recovery()
	while blade2.state_name() != &"cooldown":
		blade2.advance(0.01)
	blade2.advance(0.20)  # 0.20 into the 0.45 cooldown
	check("cooldown tracker synced mid-cooldown",
			blade2.state_name() == &"cooldown"
			and absf(blade2.cooldown_remaining() - 0.25) < 0.01)
	blade2.free()
	var blade3 = BladeScript.new()
	blade3.try_attack()
	blade3.advance(0.12 + 0.14 + 0.18 + 0.36)  # hit1 + combo window, one call
	check("combo window spent by overshoot remainder",
			blade3.state_name() == &"idle" and blade3.combo_index == 0)
	blade3.free()


func _test_try_hit_consumption() -> void:
	# Blade: i-frame-blocked / null-health hits do not consume the swing.
	var blade = BladeScript.new()
	blade.global_position = Vector2.ZERO
	var hp = HealthScript.new()
	hp.setup(100.0, 0.60)
	hp.take_damage(DamageDataScript.make(1.0, &"test", 1))  # i-frames up
	blade.try_attack()
	blade.advance(0.13)  # swing
	check("blade hit blocked by i-frames", not blade.try_hit(
			&"dummy", Vector2(80, 0), hp) and hp.health == 99.0)
	check("blade null health does not consume",
			not blade.try_hit(&"dummy", Vector2(80, 0), null))
	hp.advance(0.61)
	check("same swing lands after i-frames expire",
			blade.try_hit(&"dummy", Vector2(80, 0), hp)
			and hp.health == 89.0)
	blade.free()
	hp.free()
	# Enemy dummy: same law.
	var dummy = DummyScript.new()
	dummy.global_position = Vector2.ZERO
	dummy.target_position = Vector2(120, 0)
	var php = HealthScript.new()
	php.setup(100.0, 0.60)
	php.take_damage(DamageDataScript.make(1.0, &"test", 1))
	dummy.try_start_attack()
	dummy.advance(0.66)
	check("enemy hit blocked by i-frames, swing kept",
			not dummy.try_hit(&"player", Vector2(100, 0), php))
	php.advance(0.61)
	check("enemy same swing lands after i-frames",
			dummy.try_hit(&"player", Vector2(100, 0), php)
			and php.health == 87.0)
	dummy.free()
	php.free()


func _test_touch_drawing_live() -> void:
	var touch = TouchScript.new()
	root.add_child(touch)
	var attack = TouchAttack.new()
	root.add_child(attack)
	await process_frame
	var overlay = touch.get_node_or_null("TouchOverlay")
	check("touch overlay Control exists and ignores mouse",
			overlay != null and overlay is Control
			and overlay.mouse_filter == Control.MOUSE_FILTER_IGNORE)
	check("attack overlay Control exists",
			attack.get_node_or_null("AttackOverlay") != null)
	check("viewport synced from live tree (not just default)",
			touch.viewport_size == root.get_visible_rect().size)
	var dodge_hits := [0]
	touch.dodge_pressed.connect(func() -> void: dodge_hits[0] += 1)
	touch._unhandled_input(_touch(1, Vector2(200, 500), true))
	var drag := InputEventScreenDrag.new()
	drag.index = 1
	drag.position = Vector2(290, 500)
	touch._unhandled_input(drag)
	check("joystick drag drives move_vector + stick active",
			touch.stick_active() and touch.move_vector.x > 0.9)
	touch._unhandled_input(_touch(2, touch.dodge_centre(), true))
	check("multi-touch dodge while stick held",
			dodge_hits[0] == 1 and touch.button_pressed_now(&"dodge")
			and touch.stick_active())
	var atk_hits := [0]
	attack.attack_pressed.connect(func() -> void: atk_hits[0] += 1)
	attack._unhandled_input(_touch(3, attack.attack_centre(), true))
	check("attack press registers + pressed visual state",
			atk_hits[0] == 1 and attack.pressed_now())
	touch.queue_free()
	attack.queue_free()
	await process_frame


func _test_live_physics() -> void:
	# Blade Area2D -> enemy hurtbox, in a live scene with real physics.
	var arena = ArenaScene.instantiate()
	root.add_child(arena)
	await physics_frame
	await physics_frame
	arena.player.position = arena.dummy.position + Vector2(-95, 20)
	arena.blade.facing_angle = 0.0
	check("live arena: blade attack starts", arena.blade.try_attack())
	for i in 30:  # 0.5 s: assemble+swing, before dummy active (0.65)
		await physics_frame
	check("LIVE Area2D blade hit damaged dummy (hp %d)"
			% int(arena.dummy.health.health),
			arena.dummy.health.health < 100.0)
	arena.queue_free()
	await physics_frame
	await physics_frame
	# Enemy wedge Area2D -> player hurtbox.
	var arena2 = ArenaScene.instantiate()
	root.add_child(arena2)
	await physics_frame
	await physics_frame
	arena2.player.position = arena2.dummy.position + Vector2(100, 0)
	arena2.dummy.target_position = arena2.player.position
	arena2.dummy.try_start_attack()
	for i in 70:  # windup 0.65 + active, player stands in RED wedge
		await physics_frame
	check("LIVE Area2D telegraph hit damaged player (hp %d)"
			% int(arena2.player_health.health),
			arena2.player_health.health < 100.0)
	arena2.queue_free()
	await process_frame
