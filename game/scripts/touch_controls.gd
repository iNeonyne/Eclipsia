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
	var held: Array[StringName] = []
	for action: StringName in _button_touches.values():
		if action not in held:
			held.append(action)
	for action: StringName in held:
		action_released.emit(action)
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
	if not _enabled or not is_visible_in_tree():
		return # hidden under title/dialogue: _input ignores visibility
	if event is InputEventScreenTouch:
		var touch := event as InputEventScreenTouch
		if touch.pressed and not touch.canceled:
			_on_press(touch.index, touch.position)
		else:
			_on_release(touch.index) # release or OS cancel
	elif event is InputEventScreenDrag:
		var drag := event as InputEventScreenDrag
		if drag.index == _joystick_touch:
			_update_joystick(drag.position)


func _on_press(index: int, pos: Vector2) -> void:
	for rect: Rect2 in excluded_rects:
		if rect.has_point(pos):
			return ## HUD tap: never a button, never the joystick.
	# Slop capped at 4dp: a fixed +10 units bridges the gap to the
	# neighbouring button on dense screens (first-match mis-tap).
	var hit := button_radius() + minf(10.0, _units(4.0))
	for button: Dictionary in _buttons():
		if pos.distance_to(button["pos"]) <= hit:
			var action: StringName = button["action"]
			var already := action in _button_touches.values()
			_button_touches[index] = action
			_pressed_visual[action] = 0.18
			set_process(true)
			if not already:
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
		var action: StringName = _button_touches[index]
		_button_touches.erase(index)
		if action not in _button_touches.values():
			action_released.emit(action)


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



# PERF-04: merged triangle batches (geometry 1 draw + labels 1
# draw) instead of plate/ring/outline/label per button; the font
# outline second pass is gone (dark plate gives contrast, as in
# perf03 CompactHud). Non-ASCII labels fall back to draw_string.
# Sizes, layout and routing untouched. Scratch batch:
var _w_pts := PackedVector2Array()
var _w_cols := PackedColorArray()
var _w_idx := PackedInt32Array()


func _disc(centre: Vector2, radius: float, colour: Color,
		seg: int = 32) -> void:
	var base := _w_pts.size()
	_w_pts.append(centre)
	_w_cols.append(colour)
	var fade := Color(colour, 0.0)
	for i in seg + 1:
		var dir := Vector2.from_angle(TAU * float(i) / float(seg))
		_w_pts.append(centre + dir * radius)
		_w_cols.append(colour)
		_w_pts.append(centre + dir * (radius + 1.25))
		_w_cols.append(fade)
	for i in seg:
		var a := base + 1 + i * 2
		_w_idx.append_array(PackedInt32Array([base, a, a + 2,
			a, a + 1, a + 3, a, a + 3, a + 2]))


func _ring(centre: Vector2, radius: float, width: float,
		colour: Color, seg: int = 40) -> void:
	var base := _w_pts.size()
	var fade := Color(colour, 0.0)
	var r0 := radius - width * 0.5
	var r1 := radius + width * 0.5
	for i in seg + 1:
		var dir := Vector2.from_angle(TAU * float(i) / float(seg))
		_w_pts.append(centre + dir * maxf(r0 - 1.25, 0.0))
		_w_cols.append(fade)
		_w_pts.append(centre + dir * r0)
		_w_cols.append(colour)
		_w_pts.append(centre + dir * r1)
		_w_cols.append(colour)
		_w_pts.append(centre + dir * (r1 + 1.25))
		_w_cols.append(fade)
	for i in seg:
		var a := base + i * 4
		for k in 3:
			_w_idx.append_array(PackedInt32Array([a + k, a + k + 1,
				a + k + 5, a + k, a + k + 5, a + k + 4]))


func _draw() -> void:
	if size == Vector2.ZERO or not _enabled:
		return
	if _joystick_touch == -1:
		_layout()
	_w_pts.clear()
	_w_cols.clear()
	_w_idx.clear()
	var jr := joystick_radius()
	_disc(_joystick_centre, jr, Color(0.05, 0.04, 0.1, 0.35))
	_ring(_joystick_centre, jr, 2.0, Color(1.0, 1.0, 1.0, 0.35))
	_disc(_joystick_knob, knob_radius(), Color(0.85, 0.8, 1.0, 0.45))
	_ring(_joystick_knob, knob_radius(), 2.0,
		Color(1.0, 1.0, 1.0, 0.6))
	var font := get_theme_default_font()
	var font_size := int(clampf(button_diameter() * 0.22, 18.0, 30.0))
	var labels: Array[Dictionary] = []
	for button: Dictionary in _buttons():
		var pos: Vector2 = button["pos"]
		var color: Color = button["color"]
		var pressed := _pressed_visual.has(button["action"])
		# Darker plate than the old translucent colour fill so the
		# white label keeps contrast without the outline pass.
		_disc(pos, button_radius(),
			Color(0.04, 0.06, 0.14, 0.85 if pressed else 0.62))
		_ring(pos, button_radius(), 3.0,
			Color(color.r, color.g, color.b, 0.95 if pressed else 0.9))
		labels.append({"pos": pos + Vector2(0.0, font_size * 0.35),
			"text": String(button["label"])})
	RenderingServer.canvas_item_add_triangle_array(get_canvas_item(),
		_w_idx, _w_pts, _w_cols, PackedVector2Array(),
		PackedInt32Array(), PackedFloat32Array(), RID(), -1)
	# All labels as glyph quads from the font atlas, one batch per
	# atlas page (normally one); draw_string fallback per label.
	var ts := TextServerManager.get_primary_interface()
	var rids := font.get_rids()
	var font_rid: RID = rids[0] if not rids.is_empty() else RID()
	var batches: Array[Dictionary] = []
	for entry: Dictionary in labels:
		if ts == null or not font_rid.is_valid() \
				or not _glyph_label(ts, font_rid, batches,
					entry["text"], entry["pos"], font_size):
			var text_w := font.get_string_size(entry["text"],
				HORIZONTAL_ALIGNMENT_LEFT, -1.0, font_size).x
			draw_string(font,
				(entry["pos"] as Vector2) - Vector2(text_w * 0.5, 0.0),
				entry["text"], HORIZONTAL_ALIGNMENT_LEFT, -1.0,
				font_size, Color.WHITE)
	for batch: Dictionary in batches:
		RenderingServer.canvas_item_add_triangle_array(
			get_canvas_item(), batch["idx"], batch["pts"],
			batch["cols"], batch["uvs"], PackedInt32Array(),
			PackedFloat32Array(), batch["tex"], -1)


## Append one ASCII label's glyph quads to `batches` (grouped by
## atlas texture). False = caller uses draw_string fallback; no
## partial quads are emitted on failure.
func _glyph_label(ts: TextServer, font_rid: RID,
		batches: Array[Dictionary], text: String,
		baseline: Vector2, font_size: int) -> bool:
	var size_key := Vector2i(font_size, 0)
	var glyphs: Array[int] = []
	var width := 0.0
	for i in text.length():
		var code := text.unicode_at(i)
		if code > 127:
			return false
		var glyph := ts.font_get_glyph_index(font_rid, font_size,
			code, 0)
		if glyph == 0 and code != 32:
			return false
		ts.font_render_glyph(font_rid, size_key, glyph)
		if not ts.font_get_glyph_texture_rid(font_rid, size_key,
				glyph).is_valid():
			return false
		glyphs.append(glyph)
		width += ts.font_get_glyph_advance(font_rid, font_size,
			glyph).x
	var pen := baseline - Vector2(width * 0.5, 0.0)
	for glyph: int in glyphs:
		var advance := ts.font_get_glyph_advance(font_rid,
			font_size, glyph).x
		var gsize := ts.font_get_glyph_size(font_rid, size_key, glyph)
		if gsize.x > 0.0 and gsize.y > 0.0:
			var tex := ts.font_get_glyph_texture_rid(font_rid,
				size_key, glyph)
			var tex_size := ts.font_get_glyph_texture_size(font_rid,
				size_key, glyph)
			var top_left := pen + ts.font_get_glyph_offset(font_rid,
				size_key, glyph)
			var uv := ts.font_get_glyph_uv_rect(font_rid, size_key,
				glyph)
			var batch: Dictionary = {}
			for b: Dictionary in batches:
				if b["tex"] == tex:
					batch = b
					break
			if batch.is_empty():
				batch = {"tex": tex, "pts": PackedVector2Array(),
					"cols": PackedColorArray(),
					"uvs": PackedVector2Array(),
					"idx": PackedInt32Array()}
				batches.append(batch)
			var pts: PackedVector2Array = batch["pts"]
			var cols: PackedColorArray = batch["cols"]
			var uvs: PackedVector2Array = batch["uvs"]
			var idx: PackedInt32Array = batch["idx"]
			var base := pts.size()
			var corners := [top_left,
				top_left + Vector2(gsize.x, 0.0),
				top_left + gsize,
				top_left + Vector2(0.0, gsize.y)]
			var uv_corners := [uv.position,
				uv.position + Vector2(uv.size.x, 0.0),
				uv.position + uv.size,
				uv.position + Vector2(0.0, uv.size.y)]
			for k in 4:
				pts.append(corners[k])
				cols.append(Color.WHITE)
				uvs.append(uv_corners[k] / tex_size)
			idx.append_array(PackedInt32Array([base, base + 1,
				base + 2, base, base + 2, base + 3]))
			batch["pts"] = pts
			batch["cols"] = cols
			batch["uvs"] = uvs
			batch["idx"] = idx
		pen.x += advance
	return true
