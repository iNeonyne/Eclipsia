class_name SafeAreaLayout
extends RefCounted
## Shared safe-area / scaling geometry for front-end screens
## (Playbooks 16 §11, 29 safe areas, 83). Pure statics, headless-
## testable. Design space is the 1280x720 landscape viewport with
## stretch canvas_items + aspect expand: wider phones get more
## horizontal units, never smaller targets. All rects returned are
## inside the safe rect (notch / gesture-bar insets honoured).

const DESIGN_VIEW := Vector2(1280.0, 720.0)
const MIN_TARGET := 56.0 ## units; >=48dp floor at design scale (PB29)
const SCALE_MIN := 0.75
const SCALE_MAX := 1.1


static func clamp_scale(value: float) -> float:
	return clampf(value, SCALE_MIN, SCALE_MAX)


## Safe rect in viewport units from DisplayServer values; falls back
## to the full view when the platform reports nothing usable.
static func safe_rect(view: Vector2, window_px: Vector2,
		safe_px: Rect2i) -> Rect2:
	return MobileTouchCluster.safe_rect_units(view, window_px, safe_px)


## Live safe rect for a node inside the tree.
static func current_safe_rect(node: Node) -> Rect2:
	var view := node.get_viewport().get_visible_rect().size
	if view.x < 10.0 or view.y < 10.0:
		view = DESIGN_VIEW
	return safe_rect(view, Vector2(DisplayServer.window_get_size()),
		DisplayServer.get_display_safe_area())


## Centred panel rect: at most max_size, at least min_size where the
## safe area allows, always inside safe with `margin` breathing room.
## On a small safe area the panel shrinks to fit (content scrolls)
## instead of sliding under a notch.
static func panel_rect(safe: Rect2, max_size: Vector2,
		margin: float = 16.0) -> Rect2:
	var avail := Vector2(maxf(safe.size.x - margin * 2.0, 120.0),
		maxf(safe.size.y - margin * 2.0, 120.0))
	var size := Vector2(minf(max_size.x, avail.x),
		minf(max_size.y, avail.y))
	return Rect2(safe.position + (safe.size - size) * 0.5, size)


## True when every rect is inside safe and every interactive rect
## meets the minimum target size at the given UI scale.
static func targets_ok(rects: Array, safe: Rect2,
		scale: float = 1.0) -> bool:
	var floor_size := MIN_TARGET * clamp_scale(scale)
	for rect_v: Variant in rects:
		var rect: Rect2 = rect_v
		if not safe.encloses(rect):
			return false
		if rect.size.x < floor_size - 0.5 \
				or rect.size.y < floor_size - 0.5:
			return false
	return true


## Font size for a design size at a UI scale, floored so text never
## becomes unreadable on small phones (PB16 §9/§10.2).
static func font_size(design: int, scale: float = 1.0) -> int:
	return maxi(13, int(round(float(design) * clamp_scale(scale))))
