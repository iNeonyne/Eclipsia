extends CanvasLayer
## Touch ATTACK button (A-114: one crystal blade, shards on attack only).
## Cycle 2 fix: drawn via a full-rect Control child (CanvasLayer cannot
## draw) and laid out from the live viewport (was hardcoded 1280x720),
## scaling with min(w/1280, h/720) clamped like touch_controls.gd, so it
## never overlaps Dodge/Interact at smaller landscape sizes. At 1280x720
## the cycle-1 centre/radius are preserved exactly. Multi-touch by
## event.index. Device feel NOT RUN (no POCO claim).

signal attack_pressed

const ATTACK_RADIUS := 64.0  # primary action: bigger than Dodge/Interact (52)
const REFERENCE_SIZE := Vector2(1280, 720)
const OverlayScript := preload("res://combat_candidate/touch_overlay_draw.gd")
const COL_BASE := Color(0.20, 0.10, 0.38, 0.55)  # violet, never red
const COL_RING := Color(0.72, 0.45, 1.0, 0.95)
const COL_EDGE := Color(0.45, 0.85, 1.0, 0.95)  # cyan crystal edge
const COL_PRESSED := Color(0.50, 0.32, 0.95, 0.85)
const COL_TEXT := Color(0.97, 0.94, 1.0, 0.98)

## Live viewport size; reference default only until _ready syncs it.
var viewport_size: Vector2 = REFERENCE_SIZE
## 0 = ready, 1 = just used; integrator feeds blade cooldown/combo state
## for the radial sweep. Pure display value, no gameplay effect here.
var cooldown_fraction: float = 0.0:
	set(value):
		cooldown_fraction = clampf(value, 0.0, 1.0)
		_refresh()
var _attack_index: int = -1
var _overlay: Control = null


func _ready() -> void:
	layer = 11
	_overlay = OverlayScript.new()
	_overlay.name = "AttackOverlay"
	_overlay.drawer = self
	add_child(_overlay)
	sync_viewport_size()
	get_viewport().size_changed.connect(sync_viewport_size)


func _exit_tree() -> void:
	if is_inside_tree() and get_viewport().size_changed.is_connected(
			sync_viewport_size):
		get_viewport().size_changed.disconnect(sync_viewport_size)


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


func attack_radius() -> float:
	return ATTACK_RADIUS * layout_scale()


## Non-overlapping with Dodge (x-110s, y-130s, r52s) and Interact
## (x-230s, y-90s, r52s) at every layout scale — tests assert the gaps
## at several viewport sizes.
func attack_centre() -> Vector2:
	var s := layout_scale()
	return Vector2(viewport_size.x - 250.0 * s, viewport_size.y - 230.0 * s)


static func in_circle(point: Vector2, centre: Vector2, radius: float) -> bool:
	return point.distance_to(centre) <= radius


func press_hits_attack(position: Vector2) -> bool:
	return in_circle(position, attack_centre(), attack_radius())


func pressed_now() -> bool:
	return _attack_index != -1


func _refresh() -> void:
	if _overlay != null:
		_overlay.refresh()


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and not t.canceled:
			if _attack_index == -1 and press_hits_attack(t.position):
				_attack_index = t.index
				attack_pressed.emit()
				_refresh()
		elif t.index == _attack_index:
			_attack_index = -1
			_refresh()


## Ring points (kept from cycle 1; cooldown sweep = first
## cooldown_fraction of the ring, drawn in draw_touch_overlay).
static func button_ring_points(centre: Vector2,
		radius: float = ATTACK_RADIUS, segments: int = 40) -> PackedVector2Array:
	var pts := PackedVector2Array()
	for i in segments + 1:
		var a := TAU * float(i) / float(segments) - PI * 0.5
		pts.append(centre + Vector2(cos(a), sin(a)) * radius)
	return pts


func draw_touch_overlay(canvas: CanvasItem) -> void:
	var s := layout_scale()
	var centre := attack_centre()
	var radius := attack_radius()
	canvas.draw_circle(centre, radius, COL_PRESSED if pressed_now() else COL_BASE)
	canvas.draw_arc(centre, radius, 0.0, TAU, 56, COL_RING, 4.0 * s, true)
	if cooldown_fraction > 0.0:
		canvas.draw_arc(centre, radius - 7.0 * s, -PI * 0.5,
				-PI * 0.5 + TAU * cooldown_fraction, 48, COL_EDGE,
				6.0 * s, true)
	# Crystal diamond glyph (violet/cyan, never red) + label.
	var d := 20.0 * s
	canvas.draw_colored_polygon(PackedVector2Array([
			centre + Vector2(0, -d - 8.0 * s), centre + Vector2(d * 0.55, -8.0 * s),
			centre + Vector2(0, d - 8.0 * s), centre + Vector2(-d * 0.55, -8.0 * s)]),
			COL_EDGE)
	var font := (canvas as Control).get_theme_default_font()
	var font_size := int(22.0 * s)
	var text_size := font.get_string_size("ATK", HORIZONTAL_ALIGNMENT_LEFT,
			-1, font_size)
	canvas.draw_string(font, centre + Vector2(-text_size.x * 0.5,
			34.0 * s), "ATK", HORIZONTAL_ALIGNMENT_LEFT, -1, font_size,
			COL_TEXT)
