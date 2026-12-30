extends Control
## HUD on its own CanvasLayer (layer 10) with unshaded material: day/night
## CanvasModulate + PointLight2D must never tint/dim HUD (mobile readability).
## Touch: virtual joystick (left), ATK/DASH (right). All positions are
## viewport-relative (no hardcoded 1280x720 coords); relayout on resize.
## Redraw only on change: clock minute, hp, joystick, cooldown bucket.
## attack_pressed/dash_pressed are one-shot flags: slice consumes + resets.

var hp_frac := 0.82
var clock_text := "Day 10:00"
var joystick_vector := Vector2.ZERO
var attack_pressed := false
var dash_pressed := false
var atk_cd_frac := 0.0 # 1 = just used, 0 = ready (dim overlay)
var dash_cd_frac := 0.0
var draw_count := 0 # test hook: proves no per-frame redraw
var _joy_touch := -1
var _joy_origin := Vector2.ZERO
var _joy_knob := Vector2.ZERO
var _joy_home := Vector2.ZERO


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	var sh := Shader.new()
	sh.code = "shader_type canvas_item;\nrender_mode unshaded;\n"
	var mat := ShaderMaterial.new()
	mat.shader = sh
	material = mat
	relayout()
	get_tree().root.size_changed.connect(relayout)


## Viewport-relative layout anchors (also used by tests at other sizes).
func joystick_home(vp: Vector2) -> Vector2:
	return Vector2(maxf(96.0, vp.x * 0.09), vp.y - maxf(96.0, vp.y * 0.15))


func attack_center(vp: Vector2) -> Vector2:
	return Vector2(vp.x - maxf(96.0, vp.x * 0.085), vp.y - maxf(110.0, vp.y * 0.19))


func dash_center(vp: Vector2) -> Vector2:
	return Vector2(vp.x - maxf(200.0, vp.x * 0.17), vp.y - maxf(76.0, vp.y * 0.12))


func relayout() -> void:
	var vp := get_viewport_rect().size
	if vp.x <= 0.0:
		vp = Vector2(1280, 720)
	_joy_home = joystick_home(vp)
	if _joy_touch == -1:
		_joy_origin = _joy_home
		_joy_knob = _joy_home
	queue_redraw()


func set_clock(text: String) -> void:
	if text != clock_text:
		clock_text = text
		queue_redraw()


func set_hp(frac: float) -> void:
	if absf(frac - hp_frac) > 0.001:
		hp_frac = frac
		queue_redraw()


func set_cooldowns(atk: float, dash: float) -> void:
	# Bucket to 5% steps so cooldown sweep redraws ~20x, not per frame.
	var a := snappedf(clampf(atk, 0.0, 1.0), 0.05)
	var d := snappedf(clampf(dash, 0.0, 1.0), 0.05)
	if a != atk_cd_frac or d != dash_cd_frac:
		atk_cd_frac = a
		dash_cd_frac = d
		queue_redraw()


func _input(event: InputEvent) -> void:
	var vp := get_viewport_rect().size
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and t.position.distance_to(attack_center(vp)) < 64:
			attack_pressed = true
		elif t.pressed and t.position.distance_to(dash_center(vp)) < 54:
			dash_pressed = true
		elif t.pressed and t.position.x < vp.x * 0.38 and t.position.y > vp.y * 0.42 and _joy_touch == -1:
			_joy_touch = t.index
			_joy_origin = t.position
			_joy_knob = t.position
			queue_redraw()
		elif not t.pressed and t.index == _joy_touch:
			_joy_touch = -1
			joystick_vector = Vector2.ZERO
			_joy_origin = _joy_home
			_joy_knob = _joy_home
			queue_redraw()
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if d.index == _joy_touch:
			var off: Vector2 = d.position - _joy_origin
			if off.length() > 64.0:
				off = off.normalized() * 64.0
			_joy_knob = _joy_origin + off
			joystick_vector = off / 64.0
			queue_redraw()
	elif event is InputEventMouseButton:
		# Desktop proof: click ATK/DASH (touch is the real path, device NOT RUN).
		var mb := event as InputEventMouseButton
		if mb.pressed and mb.button_index == MOUSE_BUTTON_LEFT:
			if mb.position.distance_to(attack_center(vp)) < 64:
				attack_pressed = true
			elif mb.position.distance_to(dash_center(vp)) < 54:
				dash_pressed = true


func _draw() -> void:
	draw_count += 1
	var font := ThemeDB.fallback_font
	var vp := get_viewport_rect().size
	# HP bar top-left (width scales with viewport, capped)
	var hp_w := clampf(vp.x * 0.22, 180.0, 300.0)
	draw_rect(Rect2(24, 22, hp_w, 26), Color(0.08, 0.05, 0.04, 0.85))
	draw_rect(Rect2(27, 25, (hp_w - 6) * hp_frac, 20), Color("#8E2F35"))
	draw_rect(Rect2(27, 25, (hp_w - 6) * hp_frac, 7), Color("#C04A52"))
	draw_string(font, Vector2(34, 42), "ELYRA", HORIZONTAL_ALIGNMENT_LEFT, -1, 17, Color.WHITE)
	# Clock top-right
	draw_rect(Rect2(vp.x - 234, 22, 210, 34), Color(0.08, 0.05, 0.04, 0.85))
	draw_string(font, Vector2(vp.x - 218, 46), clock_text, HORIZONTAL_ALIGNMENT_LEFT, -1, 20, Color("#FFC46B"))
	# Joystick
	draw_circle(_joy_origin, 72, Color(1, 1, 1, 0.10))
	draw_arc(_joy_origin, 72, 0, TAU, 48, Color(1, 1, 1, 0.45), 3.0)
	draw_circle(_joy_knob, 34, Color(1, 1, 1, 0.28))
	# Attack / dash buttons + cooldown dim sweep
	var ac := attack_center(vp)
	var dc := dash_center(vp)
	draw_circle(ac, 58, Color(0.55, 0.16, 0.18, 0.55))
	if atk_cd_frac > 0.0:
		draw_circle(ac, 58, Color(0, 0, 0, 0.45 * atk_cd_frac))
	draw_arc(ac, 58, 0, TAU, 48, Color(1, 1, 1, 0.5), 3.0)
	draw_string(font, ac + Vector2(-28, 8), "ATK", HORIZONTAL_ALIGNMENT_LEFT, -1, 22, Color.WHITE)
	draw_circle(dc, 44, Color(0.25, 0.3, 0.55, 0.55))
	if dash_cd_frac > 0.0:
		draw_circle(dc, 44, Color(0, 0, 0, 0.45 * dash_cd_frac))
	draw_arc(dc, 44, 0, TAU, 40, Color(1, 1, 1, 0.5), 3.0)
	draw_string(font, dc + Vector2(-26, 7), "DASH", HORIZONTAL_ALIGNMENT_LEFT, -1, 18, Color.WHITE)
