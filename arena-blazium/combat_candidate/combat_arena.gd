extends Node2D
## Playable combat surface (cycle 2, Lane B candidate): Elyra placeholder
## + crystal blade (A-114: shards on attack only) vs enemy dummy with
## RED telegraph, live Area2D hit/hurtboxes both ways, drawn responsive
## touch controls. Standalone scene — does not edit main/town/story/UI.
## Run: blazium --path . res://combat_candidate/combat_arena.tscn
## Proof: add -- --demo --shot-path=/abs/shot.png --shot-frames=150
##        or -- --demo --sequence-dir=/abs/dir --shot-frames=180
## Candidate only: device/touch/FPS/user verdict NOT RUN.

const Areas := preload("res://combat_candidate/combat_areas.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")
const TokenScript := preload("res://combat_candidate/attack_token_pool.gd")
const DummyScript := preload("res://combat_candidate/enemy_dummy.gd")
const BladeScript := preload("res://combat_candidate/elyra_blade/elyra_blade.gd")
const TouchScript := preload("res://combat_candidate/touch_controls.gd")
const TouchAttackScript := preload(
		"res://combat_candidate/elyra_blade/touch_attack_button.gd")

const WALK_SPEED := 270.0
const DASH_SPEED := 760.0
const DASH_SECONDS := 0.22
const DUMMY_AGGRO_RANGE := 210.0

var viewport_size: Vector2 = Vector2(1280, 720)
var player: Node2D = null
var blade: Node2D = null
var dummy: Node2D = null
var player_health = null
var touch: CanvasLayer = null
var attack_button: CanvasLayer = null

var _token_pool = TokenScript.new()
var _facing_angle: float = 0.0
var _dash_left: float = 0.0
var _dash_cooldown_left: float = 0.0
var _dash_dir: Vector2 = Vector2.RIGHT
var _status: Label = null
var _hp_label: Label = null
var _demo: bool = false
var _demo_time: float = 0.0
var _demo_step: int = 0
var _shot_path: String = ""
var _sequence_dir: String = ""
var _shot_frames: int = 150
var _frames: int = 0


func _ready() -> void:
	for arg in OS.get_cmdline_user_args():
		if arg == "--demo":
			_demo = true
		elif arg.begins_with("--shot-path="):
			_shot_path = arg.trim_prefix("--shot-path=")
		elif arg.begins_with("--sequence-dir="):
			_sequence_dir = arg.trim_prefix("--sequence-dir=")
		elif arg.begins_with("--shot-frames="):
			_shot_frames = int(arg.trim_prefix("--shot-frames="))
	viewport_size = get_viewport().get_visible_rect().size
	_build_player()
	_build_dummy()
	_build_touch()
	_build_hud()
	get_viewport().size_changed.connect(_on_viewport_resized)
	_set_status("Move: joystick/WASD  ATK: crystal blade  DODGE: dash  "
			+ "USE: reset. Leave the RED wedge before it fills!")


func _build_player() -> void:
	player = Node2D.new()
	player.name = "Elyra"
	player.position = Vector2(viewport_size.x * 0.42, viewport_size.y * 0.62)
	add_child(player)
	player_health = HealthScript.new()
	player_health.name = "HealthComponent"
	player_health.setup(100.0, 0.60)  # player i-frames stay 0.60
	player.add_child(player_health)
	var hurtbox := Areas.make_player_hurtbox(24.0)
	hurtbox.position = Vector2(0, -20)
	player.add_child(hurtbox)
	Areas.tag_hurtbox(hurtbox, &"player", player_health)
	blade = BladeScript.new()
	blade.name = "ElyraBlade"
	player.add_child(blade)
	blade.hit_landed.connect(_on_blade_hit)


func _build_dummy() -> void:
	dummy = DummyScript.new()
	dummy.name = "EnemyDummy"
	dummy.position = Vector2(viewport_size.x * 0.66, viewport_size.y * 0.55)
	dummy.token_pool = _token_pool
	add_child(dummy)
	dummy.hit_landed.connect(_on_dummy_hit)
	dummy.health.died.connect(_on_dummy_died)


func _build_touch() -> void:
	touch = TouchScript.new()
	touch.name = "TouchControls"
	add_child(touch)
	touch.dodge_pressed.connect(_start_dash)
	touch.interact_pressed.connect(_reset_fight)
	attack_button = TouchAttackScript.new()
	attack_button.name = "TouchAttackButton"
	add_child(attack_button)
	attack_button.attack_pressed.connect(func() -> void: blade.try_attack())


func _build_hud() -> void:
	var hud := CanvasLayer.new()
	hud.layer = 20
	add_child(hud)
	_hp_label = _make_label(hud, "", Vector2(24, 16), 26)
	_status = _make_label(hud, "", Vector2(24, 50), 20)


func _make_label(parent: Node, text: String, pos: Vector2,
		size: int) -> Label:
	var label := Label.new()
	label.text = text
	label.position = pos
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	label.add_theme_font_size_override("font_size", size)
	label.add_theme_color_override("font_color", Color(0.96, 0.93, 1.0))
	label.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.85))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	parent.add_child(label)
	return label


func _set_status(text: String) -> void:
	if _status != null:
		_status.text = text


func _on_viewport_resized() -> void:
	var next := get_viewport().get_visible_rect().size
	if next.x <= 0.0 or next.y <= 0.0 or viewport_size == Vector2.ZERO:
		return
	var ratio := next / viewport_size
	player.position *= ratio
	dummy.position *= ratio
	viewport_size = next
	queue_redraw()


func _input_vector() -> Vector2:
	var v := Vector2.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
		v.x -= 1.0
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
		v.x += 1.0
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
		v.y -= 1.0
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
		v.y += 1.0
	if v == Vector2.ZERO and touch != null:
		v = touch.move_vector
	return v.limit_length(1.0)


func _start_dash() -> void:
	if _dash_left > 0.0 or _dash_cooldown_left > 0.0:
		return
	_dash_cooldown_left = 0.45  # frame_data dash cooldown from_start
	var v := _input_vector()
	_dash_dir = v.normalized() if v != Vector2.ZERO \
			else Vector2.from_angle(_facing_angle)
	_dash_left = DASH_SECONDS


func _reset_fight() -> void:
	player_health.setup(100.0, 0.60)
	dummy.health.setup(100.0, 0.0)
	dummy.visible = true
	_set_status("Reset. Dummy HP 100, Elyra HP 100.")


func _on_blade_hit(_target_id: StringName, _amount: float,
		_hitstop: float) -> void:
	dummy.position += Vector2.from_angle(blade.aim_angle) * 14.0
	_set_status("Blade hit! Dummy HP %d" % int(dummy.health.health))


func _on_dummy_hit(_target_id: StringName, _amount: float) -> void:
	player.position += Vector2.from_angle(dummy.aim_angle) * 40.0
	_set_status("Hit by telegraph wedge! Elyra HP %d — dodge out of RED."
			% int(player_health.health))


func _on_dummy_died() -> void:
	_set_status("Dummy down. Press USE to reset.")


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		match event.keycode:
			KEY_J:
				blade.try_attack()
			KEY_SPACE, KEY_K:
				_start_dash()
			KEY_E:
				_reset_fight()


func _physics_process(delta: float) -> void:
	var v := _input_vector()
	if v != Vector2.ZERO:
		_facing_angle = v.angle()
	blade.facing_angle = _facing_angle
	_dash_cooldown_left = maxf(0.0, _dash_cooldown_left - delta)
	dummy.neighbour_positions = []  # single-dummy arena; pack injects peers
	if _dash_left > 0.0:
		_dash_left -= delta
		player.position += _dash_dir * DASH_SPEED * delta
	elif v != Vector2.ZERO:
		player.position += Vector2(v.x, v.y * 0.8) * WALK_SPEED \
				* blade.move_speed_factor() * delta
	var centre := Vector2(viewport_size.x * 0.5, viewport_size.y * 0.56)
	var radii := Vector2(viewport_size.x * 0.44, viewport_size.y * 0.36)
	var rel := (player.position - centre) / radii
	if rel.length() > 1.0:
		player.position = centre + rel.normalized() * radii
	dummy.target_position = player.position
	if not dummy.health.is_dead() \
			and player.position.distance_to(dummy.position) < DUMMY_AGGRO_RANGE:
		dummy.try_start_attack()
	attack_button.cooldown_fraction = blade.cooldown_remaining() / 0.45
	_hp_label.text = "ELYRA HP %d/100    DUMMY HP %d/100    combo %d  %s" % [
		int(player_health.health), int(dummy.health.health),
		blade.combo_index + 1, blade.state_name()]
	queue_redraw()


func _process(delta: float) -> void:
	if _demo:
		_run_demo(delta)
	if _shot_path != "" or _sequence_dir != "":
		_frames += 1
		if _sequence_dir != "" and _frames % 4 == 0:
			_save_shot("%s/frame_%03d.png" % [_sequence_dir, _frames / 4])
		if _frames >= _shot_frames:
			if _shot_path != "":
				_save_shot(_shot_path)
			print("COMBAT_SHOT_DONE frames=", _frames,
					" player_hp=", player_health.health,
					" dummy_hp=", dummy.health.health)
			get_tree().quit()


func _save_shot(path: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png(path)
	print("SHOT ", path, " ", img.get_size(), " err=", err)


## Scripted proof input through the real touch path (parse_input_event):
## joystick drag toward dummy, release, ATK taps for the combo while the
## RED telegraph winds up. Only with --demo; never in normal play.
func _run_demo(delta: float) -> void:
	_demo_time += delta
	var scale := clampf(viewport_size.x / 1280.0, 0.6, 1.3)
	var release := 0.25 + 0.77 * scale
	var times := [0.15, 0.25, release, release + 0.10, release + 0.40,
			release + 0.70, release + 1.40]
	if _demo_step >= times.size() or _demo_time < times[_demo_step]:
		return
	var step := _demo_step
	_demo_step += 1
	match step:
		0:
			_touch_event(1, Vector2(180, viewport_size.y - 180), true)
		1:
			_drag_event(1, Vector2(262, viewport_size.y - 196))
		2:
			_touch_event(1, Vector2(262, viewport_size.y - 196), false)
		3, 4, 5:
			_touch_event(2, attack_button.attack_centre(), true)
			_touch_event(2, attack_button.attack_centre(), false)
		6:
			_touch_event(3, touch.dodge_centre(), true)
			_touch_event(3, touch.dodge_centre(), false)


func _touch_event(index: int, pos: Vector2, pressed: bool) -> void:
	var event := InputEventScreenTouch.new()
	event.index = index
	event.position = pos
	event.pressed = pressed
	Input.parse_input_event(event)


func _drag_event(index: int, pos: Vector2) -> void:
	var event := InputEventScreenDrag.new()
	event.index = index
	event.position = pos
	Input.parse_input_event(event)


func _draw() -> void:
	# Flat candidate ground (Cainos-style placeholder, not final art).
	draw_rect(Rect2(Vector2.ZERO, viewport_size), Color(0.10, 0.14, 0.11))
	var centre := Vector2(viewport_size.x * 0.5, viewport_size.y * 0.56)
	var radii := Vector2(viewport_size.x * 0.44, viewport_size.y * 0.36)
	var ground := PackedVector2Array()
	for i in 64:
		var a := TAU * float(i) / 64.0
		ground.append(centre + Vector2(cos(a) * radii.x, sin(a) * radii.y))
	draw_colored_polygon(ground, Color(0.23, 0.34, 0.20))
	var ring := ground.duplicate()
	ring.append(ground[0])
	draw_polyline(ring, Color(0.55, 0.48, 0.30), 4.0, true)
	_draw_player()
	_draw_hp_bar(player.position + Vector2(-42, -118),
			player_health.health / 100.0, Color(0.55, 0.9, 0.55))
	_draw_hp_bar(dummy.position + Vector2(-42, -96),
			dummy.health.health / 100.0, Color(0.95, 0.75, 0.35))


func _draw_player() -> void:
	var p := player.position
	var shadow := PackedVector2Array()
	for i in 32:
		var a := TAU * float(i) / 32.0
		shadow.append(p + Vector2(cos(a) * 30.0, sin(a) * 11.0))
	draw_colored_polygon(shadow, Color(0, 0, 0, 0.35))
	# Violet cloak placeholder (no shards here: A-114, blade draws them
	# only while attacking), gold trim, pale head, dark hair cap.
	draw_colored_polygon(PackedVector2Array([
			p + Vector2(-26, 0), p + Vector2(-16, -62), p + Vector2(16, -62),
			p + Vector2(26, 0), p + Vector2(8, -8), p + Vector2(-8, -8)]),
			Color(0.32, 0.18, 0.58))
	draw_line(p + Vector2(-16, -62), p + Vector2(16, -62),
			Color(1.0, 0.82, 0.35), 4.0, true)
	draw_circle(p + Vector2(0, -78), 17.0, Color(0.96, 0.85, 0.72))
	draw_arc(p + Vector2(0, -80), 17.0, PI, TAU, 24,
			Color(0.16, 0.10, 0.30), 9.0, true)
	var facing := Vector2.from_angle(_facing_angle)
	draw_circle(p + Vector2(0, -46) + facing * 20.0, 5.0,
			Color(0.45, 0.85, 1.0))


func _draw_hp_bar(top_left: Vector2, fraction: float, colour: Color) -> void:
	draw_rect(Rect2(top_left, Vector2(84, 10)), Color(0, 0, 0, 0.6))
	draw_rect(Rect2(top_left + Vector2(1, 1),
			Vector2(82.0 * clampf(fraction, 0.0, 1.0), 8)), colour)
