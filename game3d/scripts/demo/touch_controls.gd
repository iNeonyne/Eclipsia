extends CanvasLayer
## Touch controls: left virtual joystick (floating origin in left half),
## right ATK / USE buttons. Multi-touch by touch index; mouse emulates
## touch for desktop testing. Emits signals, exposes move_vector.
signal attack_pressed
signal interact_pressed

var move_vector := Vector2.ZERO  # x right, y down-screen, length 0..1
var interact_enabled := false

const JOY_RADIUS := 52.0
const KNOB_RADIUS := 22.0
const BTN_R := 30.0

var _joy_touch := -1
var _joy_origin := Vector2(86, 272)
var _joy_knob := Vector2(86, 272)
var _btn_touch := {}  # index -> "atk"/"use"
var _atk_pos := Vector2(578, 292)
var _use_pos := Vector2(512, 312)
var _ui: Control

func _ready() -> void:
	_ui = Control.new()
	_ui.set_anchors_preset(Control.PRESET_FULL_RECT)
	_ui.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_ui.draw.connect(_draw_ui)
	add_child(_ui)

func _input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed:
			if t.position.distance_to(_atk_pos) <= BTN_R + 8.0:
				_btn_touch[t.index] = "atk"
				attack_pressed.emit()
			elif t.position.distance_to(_use_pos) <= BTN_R + 8.0:
				_btn_touch[t.index] = "use"
				interact_pressed.emit()
			elif t.position.x < 320.0 and _joy_touch == -1:
				_joy_touch = t.index
				_joy_origin = t.position
				_joy_knob = t.position
		else:
			if t.index == _joy_touch:
				_joy_touch = -1
				move_vector = Vector2.ZERO
				_joy_origin = Vector2(86, 272)
				_joy_knob = _joy_origin
			_btn_touch.erase(t.index)
		_ui.queue_redraw()
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if d.index == _joy_touch:
			var off := d.position - _joy_origin
			if off.length() > JOY_RADIUS:
				off = off.normalized() * JOY_RADIUS
			_joy_knob = _joy_origin + off
			move_vector = off / JOY_RADIUS
			if move_vector.length() < 0.18:
				move_vector = Vector2.ZERO
			_ui.queue_redraw()

# Demo/test hook: drive the same state a finger would.
func demo_set(vector: Vector2, atk := false, use := false) -> void:
	move_vector = vector
	_joy_knob = _joy_origin + vector * JOY_RADIUS
	if atk:
		_btn_touch[99] = "atk"
		attack_pressed.emit()
	elif use:
		_btn_touch[99] = "use"
		interact_pressed.emit()
	else:
		_btn_touch.erase(99)
	_ui.queue_redraw()

func _draw_ui() -> void:
	var base := Color(0.08, 0.06, 0.12, 0.45)
	var rim := Color(0.95, 0.9, 0.8, 0.8)
	_ui.draw_circle(_joy_origin, JOY_RADIUS, base)
	_ui.draw_arc(_joy_origin, JOY_RADIUS, 0, TAU, 48, rim, 2.0)
	_ui.draw_circle(_joy_knob, KNOB_RADIUS, Color(0.55, 0.35, 0.85, 0.85))
	_ui.draw_arc(_joy_knob, KNOB_RADIUS, 0, TAU, 40, rim, 2.0)
	_draw_btn(_atk_pos, "ATK", Color(0.75, 0.16, 0.22, 0.8), _btn_touch.values().has("atk"))
	var use_col := Color(0.2, 0.55, 0.35, 0.85) if interact_enabled else Color(0.25, 0.25, 0.3, 0.55)
	_draw_btn(_use_pos, "USE", use_col, _btn_touch.values().has("use"))

func _draw_btn(pos: Vector2, label: String, col: Color, held: bool) -> void:
	_ui.draw_circle(pos, BTN_R + (3.0 if held else 0.0), col)
	_ui.draw_arc(pos, BTN_R, 0, TAU, 48, Color(0.95, 0.9, 0.8, 0.9), 2.0)
	var font := ThemeDB.fallback_font
	_ui.draw_string(font, pos + Vector2(-16, 5), label, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color.WHITE)
