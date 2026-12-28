class_name SafeAreaLayout
extends RefCounted
## Shared safe-area / scaling geometry for front-end screens
## (Playbooks 16 §11, 29 safe areas, 83). Pure statics, headless-
## testable. Design space is the 1280x720 landscape viewport with
## stretch canvas_items + aspect expand: wider phones get more
## horizontal units, never smaller targets. All rects returned are
## inside the safe rect (notch / gesture-bar insets honoured).
##
## Density rule (2026-12-28 UI/touch audit): a fixed design-unit
## size is NOT a dp size. On a POCO-class phone (446dpi, expand
## view 1600x720) 1dp = ~1.65 units, so 56 units is only ~34dp and
## a 16-unit font is ~9.7dp — both under the PB16/29 floors
## (48dp targets, >=8dp gaps, >=11dp smallest text). Callers that
## know the screen pass per_dp (MobileTouchCluster.units_per_dp)
## and use target_units()/font_units() so floors hold in dp, not
## in design units. per_dp <= 0 keeps legacy design-unit geometry
## for off-device callers/tests.

const DESIGN_VIEW := Vector2(1280.0, 720.0)
const MIN_TARGET := 56.0 ## design units; see MIN_TARGET_DP for phones
const MIN_TARGET_DP := 48.0 ## PB16/29 floor
const MIN_GAP_DP := 8.0 ## PB16/29 spacing floor
const MIN_FONT_DP := 12.0 ## PB16 §9: >=11pt phone floor, +1 margin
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
	if not node.is_inside_tree(): # off-tree tests/captures
		return Rect2(Vector2.ZERO, DESIGN_VIEW)
	var view := node.get_viewport().get_visible_rect().size
	if view.x < 10.0 or view.y < 10.0:
		view = DESIGN_VIEW
	return safe_rect(view, Vector2(DisplayServer.window_get_size()),
		DisplayServer.get_display_safe_area())


## Live units-per-dp for a node inside the tree (1.0 off-device).
static func current_per_dp(node: Node) -> float:
	var view := DESIGN_VIEW
	if node.is_inside_tree():
		view = node.get_viewport().get_visible_rect().size
	return MobileTouchCluster.units_per_dp(
		float(DisplayServer.screen_get_dpi()),
		Vector2(DisplayServer.window_get_size()), view)


## Viewport units for a target of `design` units that must also be
## at least `min_dp` dp on the real screen.
static func target_units(design: float, per_dp: float,
		min_dp: float = MIN_TARGET_DP) -> float:
	return maxf(design, min_dp * maxf(per_dp, 0.0))


## Viewport units for the minimum gap between targets.
static func gap_units(per_dp: float, design: float = 8.0) -> float:
	return target_units(design, per_dp, MIN_GAP_DP)


## Centred panel rect: at most max_size, always inside safe.
## The margin shrinks on a small safe area instead of pushing the
## panel under a notch (content scrolls); the panel itself never
## exceeds the safe rect.
static func panel_rect(safe: Rect2, max_size: Vector2,
		margin: float = 16.0) -> Rect2:
	var m := Vector2(
		clampf(margin, 0.0, maxf(safe.size.x * 0.25, 0.0)),
		clampf(margin, 0.0, maxf(safe.size.y * 0.25, 0.0)))
	var avail := Vector2(maxf(safe.size.x - m.x * 2.0, 0.0),
		maxf(safe.size.y - m.y * 2.0, 0.0))
	var size := Vector2(minf(max_size.x, avail.x),
		minf(max_size.y, avail.y))
	return Rect2(safe.position + (safe.size - size) * 0.5, size)


## True when every rect is inside safe and every interactive rect
## meets the minimum target size. With per_dp > 0 the floor is
## 48dp on the real screen; without it, the legacy design-unit
## floor at the given UI scale (off-device geometry only — a pass
## here is not a phone pass).
static func targets_ok(rects: Array, safe: Rect2,
		scale: float = 1.0, per_dp: float = 0.0) -> bool:
	var floor_size := MIN_TARGET * clamp_scale(scale)
	if per_dp > 0.0:
		floor_size = maxf(floor_size, MIN_TARGET_DP * per_dp)
	for rect_v: Variant in rects:
		var rect: Rect2 = rect_v
		if not safe.encloses(rect):
			return false
		if rect.size.x < floor_size - 0.5 \
				or rect.size.y < floor_size - 0.5:
			return false
	return true


## Font size for a design size at a UI scale. With per_dp > 0 the
## result is also floored at min_dp dp so text never becomes
## unreadable on dense phones (PB16 §9/§10.2); the design size
## still wins on low-density screens.
static func font_size(design: int, scale: float = 1.0,
		per_dp: float = 0.0, min_dp: float = MIN_FONT_DP) -> int:
	var sized := float(design) * clamp_scale(scale)
	if per_dp > 0.0:
		sized = maxf(sized, min_dp * per_dp)
	return maxi(13, int(ceil(sized)))
