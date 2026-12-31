extends CanvasLayer
## Touch controls: left virtual joystick (floating origin in left half),
## right ATK / USE / DODGE buttons. Multi-touch by touch index (finger ownership:
## one finger owns the stick, others own buttons); mouse emulates touch
## for desktop testing. Emits signals, exposes move_vector.
## Skin: candidate stick/btn sprites (Lane 5), circle fallback. Buttons
## fire on press for feel; sliding off a held button cancels its held
## visual. Focus loss / pause resets all touches (no stuck input).
signal attack_pressed
signal interact_pressed
signal dodge_pressed

const JOY_RADIUS := 52.0
const KNOB_RADIUS := 22.0
const BTN_R := 30.0

var move_vector := Vector2.ZERO  # x right, y down-screen, length 0..1
var interact_enabled := false
var mirror := false  # left-handed layout option (settings)
var opacity := 1.0

var _joy_touch := -1
var _joy_origin := Vector2(86, 272)
var _joy_knob := Vector2(86, 272)
var _btn_touch := {}  # index -> "atk"/"use"/"dodge"
var _atk_pos := Vector2(578, 292)
var _use_pos := Vector2(512, 312)
var _dodge_pos := Vector2(578, 214)
var _ui: Control
var _tex := {}

func _ready() -> void:
	for n in ["stick_base", "stick_knob", "btn_basic", "btn_basic_pressed",
			"btn_interact", "btn_interact_pressed", "btn_interact_disabled"]:
		var path: String = "res://assets/ui/sprites/" + n + ".png"
		if ResourceLoader.exists(path):
			_tex[n] = load(path)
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
			elif interact_enabled and t.position.distance_to(_use_pos) <= BTN_R + 8.0:
				_btn_touch[t.index] = "use"
				interact_pressed.emit()
			elif t.position.distance_to(_dodge_pos) <= BTN_R + 8.0:
				_btn_touch[t.index] = "dodge"
				dodge_pressed.emit()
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
		if _btn_touch.has(d.index):
			var centre := _btn_pos(_btn_touch[d.index])
			if d.position.distance_to(centre) > BTN_R + 20.0:
				_btn_touch.erase(d.index)  # slide-off cancel (visual)
				_ui.queue_redraw()
		if d.index == _joy_touch:
			var off := d.position - _joy_origin
			if off.length() > JOY_RADIUS:
				off = off.normalized() * JOY_RADIUS
			_joy_knob = _joy_origin + off
			move_vector = off / JOY_RADIUS
			if move_vector.length() < 0.18:
				move_vector = Vector2.ZERO
			_ui.queue_redraw()

func _notification(what: int) -> void:
	if what == NOTIFICATION_APPLICATION_FOCUS_OUT or what == NOTIFICATION_WM_WINDOW_FOCUS_OUT:
		_joy_touch = -1
		_btn_touch.clear()
		move_vector = Vector2.ZERO
		_joy_origin = Vector2(86, 272)
		_joy_knob = _joy_origin
		if _ui:
			_ui.queue_redraw()


func _btn_pos(name: String) -> Vector2:
	match name:
		"atk":
			return _atk_pos
		"use":
			return _use_pos
		"dodge":
			return _dodge_pos
	return Vector2.ZERO


# Demo/test hook: drive the same state a finger would.
# Back-compat: dodge is last/optional; priority atk > use > dodge.
func demo_set(vector: Vector2, atk := false, use := false,
		dodge := false) -> void:
	move_vector = vector
	_joy_knob = _joy_origin + vector * JOY_RADIUS
	if atk:
		_btn_touch[99] = "atk"
		attack_pressed.emit()
	elif use:
		_btn_touch[99] = "use"
		interact_pressed.emit()
	elif dodge:
		_btn_touch[99] = "dodge"
		dodge_pressed.emit()
	else:
		_btn_touch.erase(99)
	if _ui:
		_ui.queue_redraw()

func _draw_ui() -> void:
	var joy_a := opacity if _joy_touch != -1 else opacity * 0.38
	var base := Color(0.075, 0.045, 0.10, 0.78 * joy_a)  # charcoal-plum
	var rim := Color("#d9a441", 0.9 * joy_a)
	var drawn_r := JOY_RADIUS * 0.82  # drawn < hit/travel area
	if _tex.has("stick_base"):
		_ui.draw_texture_rect(_tex["stick_base"],
			Rect2(_joy_origin - Vector2.ONE * drawn_r, Vector2.ONE * drawn_r * 2.0),
			false, Color(1, 1, 1, joy_a))
	else:
		_ui.draw_circle(_joy_origin, drawn_r, base)
		_ui.draw_arc(_joy_origin, drawn_r, 0, TAU, 48, rim, 2.0)
	if _tex.has("stick_knob"):
		_ui.draw_texture_rect(_tex["stick_knob"],
			Rect2(_joy_knob - Vector2.ONE * KNOB_RADIUS, Vector2.ONE * KNOB_RADIUS * 2.0),
			false, Color(1, 1, 1, joy_a))
	else:
		_ui.draw_circle(_joy_knob, KNOB_RADIUS, Color(0.11, 0.14, 0.23, 0.9 * joy_a))
		_ui.draw_arc(_joy_knob, KNOB_RADIUS, 0, TAU, 40, rim, 2.0)
	_draw_btn(_atk_pos, "ATK", "btn_basic", _btn_touch.values().has("atk"), true)
	if interact_enabled:  # contextual: absent until something can be used
		_draw_btn(_use_pos, "USE", "btn_interact",
			_btn_touch.values().has("use"), true)
	_draw_btn(_dodge_pos, "DODGE", "btn_basic",
		_btn_touch.values().has("dodge"), true)


func _draw_btn(pos: Vector2, label: String, sprite: String, held: bool,
		enabled: bool) -> void:
	var r := BTN_R * 0.82 + (3.0 if held else 0.0)  # drawn < hit area
	var key := sprite + ("_pressed" if held else ("" if enabled else "_disabled"))
	if not _tex.has(key):
		key = sprite
	_ui.draw_circle(pos, r, Color(0.075, 0.045, 0.10,
			(0.92 if held else 0.82) * opacity))  # charcoal-plum, bright-ground safe
	_ui.draw_arc(pos, r, 0, TAU, 48,
			Color("#d9a441", (0.95 if held else 0.65) * opacity), 2.0)
	_draw_verb_glyph(pos, label, held)
	var font := ThemeDB.fallback_font
	var label_y := pos.y - BTN_R - 2.0 if label == "DODGE" else pos.y + BTN_R + 12.0
	var col := Color.WHITE if enabled else Color(0.75, 0.76, 0.82)
	var text_w := font.get_string_size(label, HORIZONTAL_ALIGNMENT_LEFT,
		-1, 12).x
	_ui.draw_string_outline(font, Vector2(pos.x - text_w * 0.5, label_y),
		label, HORIZONTAL_ALIGNMENT_LEFT, -1, 12, 4, Color(0, 0, 0, 0.85))
	_ui.draw_string(font, Vector2(pos.x - text_w * 0.5, label_y), label,
		HORIZONTAL_ALIGNMENT_LEFT, -1, 12, col)


## Distinct parametric verb marks (no hand-drawn icons): slash / chevrons / diamond.
func _draw_verb_glyph(pos: Vector2, label: String, held: bool) -> void:
	var col := Color("#f5d68c", 0.95 if held else 0.85)
	match label:
		"ATK":
			# Crystal blade (A-114): faceted blade + gold guard + hilt.
			# Silhouette differs from DODGE chevrons (open angles) and
			# USE diamond (hollow outline).
			var tip := pos + Vector2(11, -11)
			var blade := PackedVector2Array([tip,
					pos + Vector2(2, -8), pos + Vector2(-4, -2),
					pos + Vector2(-2, 4), pos + Vector2(8, -2)])
			_ui.draw_colored_polygon(blade, Color(0.92, 0.96, 1.0, 0.95))
			_ui.draw_polyline(PackedVector2Array([tip,
					pos + Vector2(-1, 1)]), Color(0.45, 0.62, 0.95, 0.9), 1.5)
			_ui.draw_line(pos + Vector2(-7, -1), pos + Vector2(1, 7),
					Color("#d9a441"), 3.0)  # guard
			_ui.draw_line(pos + Vector2(-3, 3), pos + Vector2(-9, 9),
					col, 3.0)  # hilt
		"DODGE":
			for i in 2:
				var x := pos.x - 8.0 + float(i) * 9.0
				_ui.draw_line(Vector2(x, pos.y - 8), Vector2(x + 7, pos.y), col, 2.5)
				_ui.draw_line(Vector2(x + 7, pos.y), Vector2(x, pos.y + 8), col, 2.5)
		"USE":
			var pts := PackedVector2Array([pos + Vector2(0, -10),
					pos + Vector2(7, 0), pos + Vector2(0, 10),
					pos + Vector2(-7, 0), pos + Vector2(0, -10)])
			_ui.draw_polyline(pts, col, 2.5)
