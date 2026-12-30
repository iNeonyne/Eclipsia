extends Control
## HUD on its own CanvasLayer (layer 10) with unshaded material: day/night
## CanvasModulate + PointLight2D must never tint/dim HUD (mobile readability).
## Touch placeholders: virtual joystick (left), attack/dash (right).
## joystick_vector is fed by touch drag here, read by slice movement.

var hp_frac := 0.82
var clock_text := "Day 10:00"
var joystick_vector := Vector2.ZERO
var attack_pressed := false
var dash_pressed := false
var _joy_touch := -1
var _joy_origin := Vector2(150, 570)
var _joy_knob := Vector2(150, 570)


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	var sh := Shader.new()
	sh.code = "shader_type canvas_item;\nrender_mode unshaded;\n"
	var mat := ShaderMaterial.new()
	mat.shader = sh
	material = mat


func _input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		var vp := get_viewport_rect().size
		if t.pressed and t.position.distance_to(Vector2(vp.x - 130, vp.y - 140)) < 64:
			attack_pressed = true
		elif t.pressed and t.position.distance_to(Vector2(vp.x - 262, vp.y - 88)) < 52:
			dash_pressed = true
		elif t.pressed and t.position.x < 420 and t.position.y > 360 and _joy_touch == -1:
			_joy_touch = t.index
			_joy_origin = t.position
			_joy_knob = t.position
		elif not t.pressed and t.index == _joy_touch:
			_joy_touch = -1
			joystick_vector = Vector2.ZERO
			_joy_knob = _joy_origin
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


func _draw() -> void:
	var font := ThemeDB.fallback_font
	# HP bar top-left
	draw_rect(Rect2(24, 22, 264, 26), Color(0.08, 0.05, 0.04, 0.85))
	draw_rect(Rect2(27, 25, 258 * hp_frac, 20), Color("#8E2F35"))
	draw_rect(Rect2(27, 25, 258 * hp_frac, 7), Color("#C04A52"))
	draw_string(font, Vector2(34, 42), "ELYRA", HORIZONTAL_ALIGNMENT_LEFT, -1, 17, Color.WHITE)
	# Clock top-right
	var vp := get_viewport_rect().size
	draw_rect(Rect2(vp.x - 234, 22, 210, 34), Color(0.08, 0.05, 0.04, 0.85))
	draw_string(font, Vector2(vp.x - 218, 46), clock_text, HORIZONTAL_ALIGNMENT_LEFT, -1, 20, Color("#FFC46B"))
	# Joystick
	draw_circle(_joy_origin, 72, Color(1, 1, 1, 0.10))
	draw_arc(_joy_origin, 72, 0, TAU, 48, Color(1, 1, 1, 0.45), 3.0)
	draw_circle(_joy_knob, 34, Color(1, 1, 1, 0.28))
	# Attack / dash buttons
	draw_circle(Vector2(vp.x - 130, vp.y - 140), 58, Color(0.55, 0.16, 0.18, 0.55))
	draw_arc(Vector2(vp.x - 130, vp.y - 140), 58, 0, TAU, 48, Color(1, 1, 1, 0.5), 3.0)
	draw_string(font, Vector2(vp.x - 158, vp.y - 132), "ATK", HORIZONTAL_ALIGNMENT_LEFT, -1, 22, Color.WHITE)
	draw_circle(Vector2(vp.x - 262, vp.y - 88), 44, Color(0.25, 0.3, 0.55, 0.55))
	draw_arc(Vector2(vp.x - 262, vp.y - 88), 44, 0, TAU, 40, Color(1, 1, 1, 0.5), 3.0)
	draw_string(font, Vector2(vp.x - 288, vp.y - 80), "DASH", HORIZONTAL_ALIGNMENT_LEFT, -1, 18, Color.WHITE)
