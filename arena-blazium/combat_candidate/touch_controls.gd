extends CanvasLayer
## Touch controls (cycle 2 fix): floating left joystick + right Dodge /
## Interact buttons, now actually DRAWN via a full-rect Control child
## (CanvasLayer cannot draw — cycle 1 controls were invisible), and laid
## out from the live viewport size (cycle 1 hardcoded 1280x720). Layout
## scales with min(w/1280, h/720) clamped, so buttons keep their relative
## thumb positions and never overlap at smaller landscape sizes; at
## 1280x720 the cycle-1 centres/radii are preserved exactly.
## Multi-touch tracked by event.index so move + dodge fingers work
## together. Device feel is NOT RUN (no POCO claim); desktop emulation
## does not count.

signal dodge_pressed
signal interact_pressed

const JOYSTICK_RADIUS := 90.0
const JOYSTICK_DEADZONE := 0.18
const BUTTON_RADIUS := 52.0
const REFERENCE_SIZE := Vector2(1280, 720)
const OverlayScript := preload("res://combat_candidate/touch_overlay_draw.gd")

# Violet/grey UI, never red (red = enemy telegraph only).
const COL_BASE := Color(0.16, 0.10, 0.30, 0.45)
const COL_RING := Color(0.72, 0.55, 1.0, 0.85)
const COL_KNOB := Color(0.85, 0.75, 1.0, 0.75)
const COL_PRESSED := Color(0.45, 0.30, 0.85, 0.80)
const COL_TEXT := Color(0.95, 0.92, 1.0, 0.95)

var move_vector: Vector2 = Vector2.ZERO
## Live viewport size; reference default only until _ready syncs it, so
## pure layout helpers stay deterministic in headless tests.
var viewport_size: Vector2 = REFERENCE_SIZE
var _stick_index: int = -1
var _stick_origin: Vector2 = Vector2.ZERO
var _stick_current: Vector2 = Vector2.ZERO
var _button_index: Dictionary = {}  # touch index -> StringName
var _overlay: Control = null


func _ready() -> void:
	layer = 10
	_overlay = OverlayScript.new()
	_overlay.name = "TouchOverlay"
	_overlay.drawer = self
	add_child(_overlay)
	sync_viewport_size()
	get_viewport().size_changed.connect(sync_viewport_size)


func _exit_tree() -> void:
	if is_inside_tree() and get_viewport().size_changed.is_connected(
			sync_viewport_size):
		get_viewport().size_changed.disconnect(sync_viewport_size)


## Sync from the real viewport (or an explicit size, for tests/proof).
func sync_viewport_size(size: Vector2 = Vector2.ZERO) -> void:
	var next := size
	if next == Vector2.ZERO and is_inside_tree():
		next = get_viewport().get_visible_rect().size
	if next.x > 0.0 and next.y > 0.0:
		viewport_size = next
	_refresh()


func layout_scale() -> float:
	return clampf(minf(viewport_size.x / REFERENCE_SIZE.x,
			viewport_size.y / REFERENCE_SIZE.y), 0.6, 1.3)


func joystick_radius() -> float:
	return JOYSTICK_RADIUS * layout_scale()


func button_radius() -> float:
	return BUTTON_RADIUS * layout_scale()


static func joystick_vector(origin: Vector2, current: Vector2,
		radius: float = JOYSTICK_RADIUS,
		deadzone: float = JOYSTICK_DEADZONE) -> Vector2:
	var v := (current - origin) / radius
	if v.length() < deadzone:
		return Vector2.ZERO
	return v.limit_length(1.0)


static func in_circle(point: Vector2, centre: Vector2, radius: float) -> bool:
	return point.distance_to(centre) <= radius


func joystick_home() -> Vector2:
	var s := layout_scale()
	return Vector2(150.0 * s, viewport_size.y - 150.0 * s)


func dodge_centre() -> Vector2:
	var s := layout_scale()
	return Vector2(viewport_size.x - 110.0 * s, viewport_size.y - 130.0 * s)


func interact_centre() -> Vector2:
	var s := layout_scale()
	return Vector2(viewport_size.x - 230.0 * s, viewport_size.y - 90.0 * s)


func stick_active() -> bool:
	return _stick_index != -1


func button_pressed_now(button: StringName) -> bool:
	return button in _button_index.values()


func _refresh() -> void:
	if _overlay != null:
		_overlay.refresh()


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and not t.canceled:
			if in_circle(t.position, dodge_centre(), button_radius()):
				_button_index[t.index] = &"dodge"
				dodge_pressed.emit()
			elif in_circle(t.position, interact_centre(), button_radius()):
				_button_index[t.index] = &"interact"
				interact_pressed.emit()
			elif t.position.x < viewport_size.x * 0.45 and _stick_index == -1:
				_stick_index = t.index
				_stick_origin = t.position  # floating: origin where thumb lands
				_stick_current = t.position
				move_vector = Vector2.ZERO
		else:
			if t.index == _stick_index:
				_stick_index = -1
				move_vector = Vector2.ZERO
			_button_index.erase(t.index)
		_refresh()
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if d.index == _stick_index:
			_stick_current = d.position
			move_vector = joystick_vector(_stick_origin, d.position,
					joystick_radius())
			_refresh()


## Called by the overlay Control's _draw. Joystick base+knob and both
## buttons are always visible (faint home position when idle) so the
## player can find them before touching; pressed state brightens.
func draw_touch_overlay(canvas: CanvasItem) -> void:
	var s := layout_scale()
	var font := (canvas as Control).get_theme_default_font()
	var base := _stick_origin if stick_active() else joystick_home()
	var knob := base
	if stick_active():
		knob = base + (_stick_current - base).limit_length(joystick_radius())
	canvas.draw_circle(base, joystick_radius(),
			COL_PRESSED if stick_active() else COL_BASE)
	canvas.draw_arc(base, joystick_radius(), 0.0, TAU, 48, COL_RING,
			3.0 * s, true)
	canvas.draw_circle(knob, 34.0 * s, COL_KNOB)
	_draw_button(canvas, font, dodge_centre(), "DODGE",
			button_pressed_now(&"dodge"))
	_draw_button(canvas, font, interact_centre(), "USE",
			button_pressed_now(&"interact"))


func _draw_button(canvas: CanvasItem, font: Font, centre: Vector2,
		label: String, pressed: bool) -> void:
	var s := layout_scale()
	canvas.draw_circle(centre, button_radius(),
			COL_PRESSED if pressed else COL_BASE)
	canvas.draw_arc(centre, button_radius(), 0.0, TAU, 48, COL_RING,
			3.0 * s, true)
	var font_size := int(20.0 * s)
	var text_size := font.get_string_size(label, HORIZONTAL_ALIGNMENT_LEFT,
			-1, font_size)
	canvas.draw_string(font, centre + Vector2(-text_size.x * 0.5,
			text_size.y * 0.35), label, HORIZONTAL_ALIGNMENT_LEFT, -1,
			font_size, COL_TEXT)
