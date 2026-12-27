class_name TouchControls
extends Control
## Virtual joystick (left, floating) + ATK / DASH / SKILL / SK2 / SK3 /
## FORM / ULT / USE buttons (right; SK2/SK3/FORM/ULT are canon-locked
## until their chapters/milestones, so presses are denied by ShardForms
## in Gate 1A). Multi-touch tracked per touch index; focus loss / cancel
## releases everything so no stick or button can stick.
##
## Every target is >=64dp (ui-systems-specs: 64-84dp): sizes are computed
## from the real screen DPI and the viewport scale, with the 1280x720
## design sizes as a floor, so high-DPI phones get bigger targets, never
## smaller ones. Desktop testing works through emulate_touch_from_mouse,
## one input path, no double-firing.
##
## Layout is computed inside the display safe area (punch-hole / notch
## insets converted to viewport units, recomputed on resize): button arc,
## joystick home and the floating joystick centre all stay clear of the
## cutout, and the arc compresses vertically rather than sliding under
## the top inset on short screens. _process runs only while a pressed-
## button flash is decaying; input itself is event-driven.
##
## Integrator API: joystick_vector, action_pressed(action),
## action_released(action), set_enabled(false) while dialogue is open,
## left_handed mirror, smallest_target_dp() / safe_rect() /
## buttons_within_safe_area() for QA.

signal action_pressed(action: StringName)
signal action_released(action: StringName)

const MIN_TARGET_DP := 64.0
const DESIGN_BUTTON_DIAMETER := 96.0 ## viewport units at 1280x720
const DESIGN_JOYSTICK_DIAMETER := 168.0
const DEADZONE := 0.12

var joystick_vector := Vector2.ZERO
var excluded_rects: Array[Rect2] = [] ## HUD buttons/panels (Main wires). ## -1..1, screen-space (pre-iso-transform).
var left_handed := false:
	set(value):
		left_handed = value
		_layout()
		queue_redraw()

var _enabled := true
var _joystick_touch := -1
var _joystick_centre := Vector2.ZERO
var _joystick_knob := Vector2.ZERO
var _button_touches: Dictionary = {} ## touch index -> action name
var _pressed_visual: Dictionary = {} ## action name -> seconds left


func _ready() -> void:
	set_process(false) # enabled only while a pressed flash decays
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	# _input still receives events with MOUSE_FILTER_IGNORE; we hit-test
	# manually so HUD labels underneath stay readable and non-blocking.
	_layout()


func set_enabled(value: bool) -> void:
	_enabled = value
	if not value:
		release_all()
	queue_redraw()


func release_all() -> void:
	for index: int in _button_touches.keys():
		action_released.emit(_button_touches[index])
	_button_touches.clear()
	_pressed_visual.clear()
	set_process(false)
	_joystick_touch = -1
	joystick_vector = Vector2.ZERO
	_layout()
	queue_redraw()


# ---------------------------------------------------------------- sizing

## Viewport units for a dp length on this screen. Pure/static so QA can
## check phone profiles without a device. Keep in sync with DialogueBox.
static func dp_units(dp: float, dpi: float, window_px: Vector2, view_units: Vector2) -> float:
	var use_dpi := dpi if dpi > 0.0 else 160.0
	# Headless reports a 64x64 window; only trust real window sizes.
	var scale := window_px.y / maxf(view_units.y, 1.0) if window_px.y >= 200.0 else 1.0
	return dp * (use_dpi / 160.0) / maxf(scale, 0.01)


func _units(dp: float) -> float:
	return dp_units(dp, float(DisplayServer.screen_get_dpi()),
		Vector2(DisplayServer.window_get_size()), size if size != Vector2.ZERO else Vector2(1280.0, 720.0))


func button_diameter() -> float:
	return maxf(DESIGN_BUTTON_DIAMETER, _units(MIN_TARGET_DP))


func button_radius() -> float:
	return button_diameter() * 0.5


func joystick_radius() -> float:
	return maxf(DESIGN_JOYSTICK_DIAMETER, _units(96.0)) * 0.5


func knob_radius() -> float:
	return maxf(36.0, _units(MIN_TARGET_DP) * 0.5)


## QA helper: actions with an on-screen button, in layout order.
func button_actions() -> Array[StringName]:
	var actions: Array[StringName] = []
	for button: Dictionary in _buttons():
		actions.append(button["action"])
	return actions


## QA helper: smallest target on screen, in dp. Must stay >= 64.
func smallest_target_dp() -> float:
	var per_dp := _units(1.0)
	if per_dp <= 0.0:
		return 0.0
	return minf(button_diameter(), knob_radius() * 2.0) / per_dp


## Safe area in viewport units. Pure/static so QA can check phone
## profiles headless; degenerate OS rects fall back to the full view.
static func safe_rect_units(view: Vector2, window_px: Vector2,
		safe_px: Rect2i) -> Rect2:
	var full := Rect2(Vector2.ZERO, view)
	if safe_px.size.x <= 0 or safe_px.size.y <= 0 \
			or window_px.x < 200.0 or window_px.y < 200.0:
		return full
	var scale := Vector2(view.x / window_px.x, view.y / window_px.y)
	var rect := Rect2(Vector2(safe_px.position) * scale,
		Vector2(safe_px.size) * scale).intersection(full)
	return rect if rect.size.x > 100.0 and rect.size.y > 100.0 else full


func safe_rect() -> Rect2:
	var view := size if size != Vector2.ZERO else Vector2(1280.0, 720.0)
	return safe_rect_units(view, Vector2(DisplayServer.window_get_size()),
		DisplayServer.get_display_safe_area())


## QA helper: every button circle fully inside the safe area.
func buttons_within_safe_area() -> bool:
	var safe := safe_rect()
	var r := button_radius()
	for button: Dictionary in _buttons():
		var pos: Vector2 = button["pos"]
		if pos.x - r < safe.position.x - 0.5 \
				or pos.y - r < safe.position.y - 0.5 \
				or pos.x + r > safe.position.x + safe.size.x + 0.5 \
				or pos.y + r > safe.position.y + safe.size.y + 0.5:
			return false
	return true


# ---------------------------------------------------------------- layout

func _notification(what: int) -> void:
	if what == NOTIFICATION_RESIZED:
		_layout()
		queue_redraw()
	elif what == NOTIFICATION_APPLICATION_FOCUS_OUT \
			or what == NOTIFICATION_WM_WINDOW_FOCUS_OUT:
		release_all()


func _layout() -> void:
	if size == Vector2.ZERO:
		return
	if _joystick_touch == -1:
		var safe := safe_rect()
		var r := joystick_radius()
		var x := safe.position.x + safe.size.x - r - 40.0 if left_handed \
			else safe.position.x + r + 40.0
		_joystick_centre = Vector2(x,
			safe.position.y + safe.size.y - r - 40.0)
		_joystick_knob = _joystick_centre


func _buttons() -> Array[Dictionary]:
	var r := button_radius()
	var safe := safe_rect()
	# Compress the arc's vertical pitch on short screens so the topmost
	# button (ULT, 2.6 gaps up) never slides under the top safe inset;
	# diameter itself never shrinks below the 64dp floor.
	var gap := minf(button_diameter() * 1.22,
		maxf((safe.size.y - button_diameter() - 32.0) / 2.6, button_diameter()))
	var edge_x := safe.position.x + r + 24.0 if left_handed \
		else safe.position.x + safe.size.x - r - 24.0
	var inward := 1.0 if left_handed else -1.0
	var bottom := safe.position.y + safe.size.y - r - 40.0
	# Two staggered columns plus FORM/ULT above: every centre stays at
	# least one diameter from its neighbours at the design size, and the
	# innermost column (2 gaps in) stays clear of the joystick half.
	return [
		{"action": &"attack", "label": "ATK", "pos": Vector2(edge_x, bottom - gap * 0.35), "color": Color(0.62, 0.35, 1.0)},
		{"action": &"dash", "label": "DASH", "pos": Vector2(edge_x + inward * gap, bottom), "color": Color(0.35, 0.8, 0.85)},
		{"action": &"skill_dawnbrand", "label": "SKILL", "pos": Vector2(edge_x + inward * gap * 0.85, bottom - gap * 1.05), "color": Color(1.0, 0.78, 0.25)},
		{"action": &"skill_2", "label": "SK2", "pos": Vector2(edge_x + inward * gap * 2.0, bottom - gap * 0.35), "color": Color(1.0, 0.62, 0.3)},
		{"action": &"skill_3", "label": "SK3", "pos": Vector2(edge_x + inward * gap * 2.0, bottom - gap * 1.4), "color": Color(0.55, 0.45, 1.0)},
		{"action": &"interact", "label": "USE", "pos": Vector2(edge_x, bottom - gap * 1.55), "color": Color(0.45, 0.9, 0.55)},
		{"action": &"form_switch", "label": "FORM", "pos": Vector2(edge_x + inward * gap, bottom - gap * 2.1), "color": Color(0.95, 0.95, 1.0)},
		{"action": &"ultimate", "label": "ULT", "pos": Vector2(edge_x, bottom - gap * 2.6), "color": Color(1.0, 0.45, 0.45)},
	]


# ----------------------------------------------------------------- input

func _input(event: InputEvent) -> void:
	if not _enabled:
		return
	if event is InputEventScreenTouch:
		var touch := event as InputEventScreenTouch
		if touch.pressed:
			_on_press(touch.index, touch.position)
		else:
			_on_release(touch.index)
	elif event is InputEventScreenDrag:
		var drag := event as InputEventScreenDrag
		if drag.index == _joystick_touch:
			_update_joystick(drag.position)


func _on_press(index: int, pos: Vector2) -> void:
	for rect: Rect2 in excluded_rects:
		if rect.has_point(pos):
			return ## HUD tap: never a button, never the joystick.
	var hit := button_radius() + 10.0 # small slop; visual already >=64dp
	for button: Dictionary in _buttons():
		if pos.distance_to(button["pos"]) <= hit:
			var action: StringName = button["action"]
			_button_touches[index] = action
			_pressed_visual[action] = 0.18
			set_process(true)
			action_pressed.emit(action)
			queue_redraw()
			return
	# Anything on the joystick half becomes the (floating) joystick.
	var on_stick_half := pos.x > size.x * 0.55 if left_handed else pos.x < size.x * 0.45
	if on_stick_half and _joystick_touch == -1:
		_joystick_touch = index
		# Floating base clamps inside the safe area so the stick never
		# anchors under a punch-hole/notch.
		var safe := safe_rect()
		var r := joystick_radius()
		_joystick_centre = Vector2(
			clampf(pos.x, safe.position.x + r,
				safe.position.x + safe.size.x - r),
			clampf(pos.y, safe.position.y + r,
				safe.position.y + safe.size.y - r))
		_update_joystick(pos)


func _on_release(index: int) -> void:
	if index == _joystick_touch:
		_joystick_touch = -1
		joystick_vector = Vector2.ZERO
		_layout()
		queue_redraw()
	if _button_touches.has(index):
		action_released.emit(_button_touches[index])
		_button_touches.erase(index)


func _update_joystick(pos: Vector2) -> void:
	var offset := pos - _joystick_centre
	var r := joystick_radius()
	if offset.length() > r:
		offset = offset.normalized() * r
	_joystick_knob = _joystick_centre + offset
	joystick_vector = offset / r
	if joystick_vector.length() < DEADZONE:
		joystick_vector = Vector2.ZERO
	queue_redraw()


func _process(delta: float) -> void:
	var dirty := false
	for action: StringName in _pressed_visual.keys():
		_pressed_visual[action] = float(_pressed_visual[action]) - delta
		if float(_pressed_visual[action]) <= 0.0:
			_pressed_visual.erase(action)
		dirty = true
	if dirty:
		queue_redraw()
	if _pressed_visual.is_empty():
		set_process(false)


func _draw() -> void:
	if size == Vector2.ZERO or not _enabled:
		return
	if _joystick_touch == -1:
		_layout()
	var jr := joystick_radius()
	draw_circle(_joystick_centre, jr, Color(0.05, 0.04, 0.1, 0.35))
	draw_arc(_joystick_centre, jr, 0.0, TAU, 48, Color(1.0, 1.0, 1.0, 0.35), 2.0)
	draw_circle(_joystick_knob, knob_radius(), Color(0.85, 0.8, 1.0, 0.45))
	draw_arc(_joystick_knob, knob_radius(), 0.0, TAU, 40, Color(1.0, 1.0, 1.0, 0.6), 2.0)
	var font := get_theme_default_font()
	var font_size := int(clampf(button_diameter() * 0.22, 18.0, 30.0))
	for button: Dictionary in _buttons():
		var pos: Vector2 = button["pos"]
		var color: Color = button["color"]
		var pressed := _pressed_visual.has(button["action"])
		var fill := Color(color.r, color.g, color.b, 0.65 if pressed else 0.32)
		draw_circle(pos, button_radius(), fill)
		draw_arc(pos, button_radius(), 0.0, TAU, 48, Color(color.r, color.g, color.b, 0.9), 3.0)
		var label: String = button["label"]
		var text_size := font.get_string_size(label, HORIZONTAL_ALIGNMENT_LEFT, -1.0, font_size)
		var text_pos := pos - Vector2(text_size.x * 0.5, -font_size * 0.35)
		draw_string_outline(font, text_pos, label, HORIZONTAL_ALIGNMENT_LEFT,
			-1.0, font_size, 8, Color(0.0, 0.0, 0.0, 0.9))
		draw_string(font, text_pos, label,
			HORIZONTAL_ALIGNMENT_LEFT, -1.0, font_size, Color.WHITE)
