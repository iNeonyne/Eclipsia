class_name MobileTouchCluster
extends Control
## Landscape two-thumb touch cluster (Playbooks 16/29), replacing the
## oversized uniform 8x96-unit arc in scripts/touch_controls.gd (which
## this file does NOT edit; integrator swaps the node).
##
## Layout contract (PB29): max 6 always-visible combat buttons right
## (Attack, Dash, Skill1-3, Ultimate), Form-swap 7th and smaller on
## the outer arc, Flask (D1, 2026-12-28) 8th at 56dp on the outer
## arc outside the mash arc, with charge pips under its label,
## Interact contextual (hidden until set_interact_available) in a
## fixed slot that never moves other buttons. Differentiated hit
## diameters in dp: ATK 80, Dash/Ult 68, Skills 64, Interact 60,
## Form/Flask 56 (>=48dp Material floor, >=8dp gaps).
## Floating joystick left ~40% width / lower ~65% height, travel
## radius 40dp, deadzone 0.15, ghost ring at rest. Context dimming
## (town/dialogue) changes opacity/enabled only, never positions.
##
## Routing: every press emits action_pressed(action) (same action
## names as project InputMap: attack, dash, skill_dawnbrand, skill_2,
## skill_3, ultimate, form_switch, flask, interact) plus the specific
## form_swap_requested / interact_requested signals. Set
## route_to_input = true INSTEAD of connecting action_pressed if the
## integrator wants Input.action_press()/release() fed directly
## (e.g. Main's InputEvent interact check) — never both, or combat
## verbs double-fire. joystick_vector is screen-space -1..1.

signal action_pressed(action: StringName)
signal action_released(action: StringName)
signal form_swap_requested
signal interact_requested
signal joystick_changed(vector: Vector2)
signal denied(action: StringName) ## locked / on-cooldown press

const COMBAT_ACTIONS: Array[StringName] = [
	&"attack", &"dash", &"skill_dawnbrand", &"skill_2", &"skill_3",
	&"ultimate",
]
## action -> [label, diameter_dp, colour]. Order = layout order.
const BUTTONS := {
	&"attack": ["ATK", 80.0, Color(0.62, 0.35, 1.0)],
	&"dash": ["DASH", 68.0, Color(0.35, 0.8, 0.85)],
	&"skill_dawnbrand": ["SK1", 64.0, Color(1.0, 0.78, 0.25)],
	&"skill_2": ["SK2", 64.0, Color(1.0, 0.62, 0.3)],
	&"skill_3": ["SK3", 64.0, Color(0.55, 0.45, 1.0)],
	&"ultimate": ["ULT", 68.0, Color(1.0, 0.45, 0.45)],
	&"form_switch": ["FORM", 56.0, Color(0.95, 0.95, 1.0)],
	# D1 flask: generic verb only, canon name/flavour not invented.
	&"flask": ["FLASK", 56.0, Color(0.45, 0.95, 0.7)],
	&"interact": ["USE", 60.0, Color(0.45, 0.9, 0.55)],
}
const JOYSTICK_TRAVEL_DP := 40.0
const DEADZONE := 0.15
const GAP_DP := 10.0

var joystick_vector := Vector2.ZERO
var excluded_rects: Array[Rect2] = [] ## HUD chips/buttons (wired by owner)
var route_to_input := false
var left_handed := false:
	set(value):
		left_handed = value
		_layout()
		queue_redraw()
var hud_scale := 0.92: ## player setting; clamped, never balloons (PB29)
	set(value):
		hud_scale = clampf(value, 0.75, 1.1)
		_layout() # joystick home radius/margin scale too
		queue_redraw()
## Player joystick-opacity setting (pause panel 0.3..1.0). STICK
## ONLY: scales the ghost/active stick alphas in _joystick_batch;
## combat buttons, labels and hit areas never dim with it (the old
## MobileHud self_modulate dimmed the whole cluster). 1.0 = the
## designed stick alphas, 0.3 = faint ghost.
var joystick_opacity := 0.75:
	set(value):
		joystick_opacity = clampf(value, 0.3, 1.0)
		queue_redraw()

var _enabled := true
var _context: StringName = &"combat" ## combat | town | dialogue
var _interact_available := false
var _interact_label := "USE"
var _states: Dictionary = {} ## action -> {locked, cooldown 0..1 ready}
var _joystick_touch := -1
var _joystick_centre := Vector2.ZERO
var _joystick_knob := Vector2.ZERO
var _button_touches: Dictionary = {} ## touch index -> action
var _pressed: Dictionary = {} ## action -> true while held
var _flask_charges := 3 ## D1 pips; main pushes truth via setter
var _flask_max := 3


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_layout()


# ---------------------------------------------------------------- sizing
## Viewport units per dp. Pure/static for headless phone-profile QA.
static func units_per_dp(dpi: float, window_px: Vector2,
		view_units: Vector2) -> float:
	var use_dpi := dpi if dpi > 0.0 else 160.0
	var scale := window_px.y / maxf(view_units.y, 1.0) \
		if window_px.y >= 200.0 else 1.0
	return maxf((use_dpi / 160.0) / maxf(scale, 0.01), 1.0)


func _per_dp() -> float:
	var view := size if size != Vector2.ZERO else Vector2(1280.0, 720.0)
	# hud_scale may shrink visuals but never below the 48dp floor:
	# smallest button is FORM 56dp, so effective scale >= 48/56.
	return units_per_dp(float(DisplayServer.screen_get_dpi()),
		Vector2(DisplayServer.window_get_size()), view) \
		* maxf(hud_scale, 48.0 / 56.0)


## Label font size in viewport units. The 12dp floor is against
## the TRUE units-per-dp (before hud_scale shrink): flooring at
## 12 * _per_dp() gave only ~10.3dp at minimum hud_scale. The
## 30-unit cap must also rise with the floor, or clampf inverts
## (min > max) above per_dp 2.5. Pure/static for headless QA.
static func label_font_size(art_radius: float,
		true_per_dp: float) -> int:
	var floor_size := 12.0 * maxf(true_per_dp, 0.0)
	return int(ceil(clampf(art_radius * 0.52, floor_size,
		maxf(30.0, floor_size))))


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


## Pure layout: action -> {pos, radius} in viewport units, inside
## `safe`, pairwise gaps >= GAP_DP, arc anchored bottom-right (or
## bottom-left when left-handed). Interact slot is always reserved
## so showing it never moves a combat button.
static func layout_buttons(safe: Rect2, per_dp: float,
		mirror: bool = false) -> Dictionary:
	var out := {}
	var dir := 1.0 if mirror else -1.0
	var edge_x := safe.position.x if mirror else safe.end.x
	# Column x offsets (dp from edge, centre) and row y offsets (dp
	# from bottom, centre). Pitches exceed mean diameters + gap.
	# Edge margins >=14dp (PB29: safe area +12-16dp before any hit
	# area; dash sat 10dp from the bottom gesture strip).
	var slots := {
		&"attack": Vector2(54.0, 56.0),
		&"dash": Vector2(140.0, 48.0),
		&"skill_dawnbrand": Vector2(132.0, 126.0),
		&"skill_2": Vector2(216.0, 56.0),
		&"skill_3": Vector2(216.0, 134.0),
		&"ultimate": Vector2(52.0, 150.0),
		&"form_switch": Vector2(140.0, 196.0),
		# Flask: outer arc, clear of the ATK/Dash/Skill mash arc
		# (gaps vs SK3/FORM verified in the D1 flask tests).
		&"flask": Vector2(216.0, 212.0),
		&"interact": Vector2(52.0, 228.0),
	}
	for action: StringName in slots:
		var off: Vector2 = slots[action]
		var radius := float(BUTTONS[action][1]) * 0.5 * per_dp
		var pos := Vector2(edge_x + dir * off.x * per_dp,
			safe.end.y - off.y * per_dp)
		pos.x = clampf(pos.x, safe.position.x + radius,
			safe.end.x - radius)
		pos.y = clampf(pos.y, safe.position.y + radius,
			safe.end.y - radius)
		out[action] = {"pos": pos, "radius": radius}
	return out


func buttons() -> Dictionary:
	return layout_buttons(safe_rect(), _per_dp(), left_handed)


func visible_actions() -> Array[StringName]:
	var out: Array[StringName] = []
	out.append_array(COMBAT_ACTIONS)
	out.append(&"form_switch")
	out.append(&"flask") # always visible: count must stay readable
	if _interact_available:
		out.append(&"interact")
	return out


# ------------------------------------------------------------------ API
func set_enabled(value: bool) -> void:
	_enabled = value
	if not value:
		release_all()
	queue_redraw()


## combat: full opacity. town: skills/ult dimmed, interact prominent.
## dialogue: cluster disabled (owner also pauses tree).
func set_context(context: StringName) -> void:
	_context = context
	set_enabled(context != &"dialogue")
	# Cycle7: dialogue/service screens own the bottom of the screen;
	# a merely-disabled cluster peeked out from under the dialogue
	# box (overlap in cycle6 capture). Hide it; positions unchanged.
	visible = context != &"dialogue"
	queue_redraw()


func set_interact_available(available: bool, label: String = "USE") -> void:
	_interact_available = available
	_interact_label = label if label != "" else "USE"
	if not available:
		_release_action(&"interact", true)
	queue_redraw()


## D1 flask charge count (pips under the FLASK label). Clamped;
## 0 charges is shown by empty pips + main's locked action state.
func set_flask_charges(charges: int, max_charges: int) -> void:
	_flask_max = maxi(1, max_charges)
	_flask_charges = clampi(charges, 0, _flask_max)
	queue_redraw()


func flask_charges() -> Vector2i:
	return Vector2i(_flask_charges, _flask_max)


## locked: press emits denied() only. cooldown: 0 just used, 1 ready.
func set_action_state(action: StringName, locked: bool,
		cooldown_ready_fraction: float = 1.0) -> void:
	_states[action] = {"locked": locked,
		"cooldown": clampf(cooldown_ready_fraction, 0.0, 1.0)}
	queue_redraw()


func release_all() -> void:
	var held: Array[StringName] = []
	for action: StringName in _button_touches.values():
		if action not in held:
			held.append(action)
	_button_touches.clear()
	for action: StringName in held:
		_release_action(action, true)
	_joystick_touch = -1
	_set_joystick(Vector2.ZERO)
	_layout()
	queue_redraw()


## QA/integrator simulation entry (also used by real _input).
func simulate_press(index: int, pos: Vector2) -> void:
	_on_press(index, pos)


func simulate_drag(index: int, pos: Vector2) -> void:
	if index == _joystick_touch:
		_update_joystick(pos)


func simulate_release(index: int) -> void:
	_on_release(index)


# ---------------------------------------------------------------- input
func _notification(what: int) -> void:
	if what == NOTIFICATION_RESIZED:
		_layout()
		queue_redraw()
	elif what == NOTIFICATION_APPLICATION_FOCUS_OUT \
			or what == NOTIFICATION_WM_WINDOW_FOCUS_OUT:
		release_all()


func _input(event: InputEvent) -> void:
	# _input runs before GUI and ignores visibility: a cluster hidden
	# under the title (CanvasLayer.visible=false) must not fire
	# attack/form/interact or start the joystick from title taps.
	if not _enabled or not is_visible_in_tree():
		return
	if event is InputEventScreenTouch:
		var touch := event as InputEventScreenTouch
		if touch.pressed and not touch.canceled:
			_on_press(touch.index, touch.position)
		else:
			_on_release(touch.index) # release or OS cancel
	elif event is InputEventScreenDrag:
		var drag := event as InputEventScreenDrag
		simulate_drag(drag.index, drag.position)


func _on_press(index: int, pos: Vector2) -> void:
	if not _enabled:
		return
	for rect: Rect2 in excluded_rects:
		if rect.has_point(pos):
			return ## HUD tap: never a button, never the stick
	var layout := buttons()
	for action: StringName in visible_actions():
		var entry: Dictionary = layout[action]
		if pos.distance_to(entry["pos"]) <= float(entry["radius"]):
			var state: Dictionary = _states.get(action, {})
			if bool(state.get("locked", false)) \
					or float(state.get("cooldown", 1.0)) < 1.0:
				UiKit.play_ui_cue(self, "ui_denied")
				denied.emit(action)
				return
			var already := _pressed.has(action)
			_button_touches[index] = action
			_pressed[action] = true
			# Second finger on a held button: refcount only. The
			# specific signals and Input feed must not double-fire
			# (form would swap twice, interact would re-trigger).
			if not already:
				action_pressed.emit(action)
				if action == &"form_switch":
					form_swap_requested.emit()
				elif action == &"interact":
					interact_requested.emit()
				if route_to_input and InputMap.has_action(action):
					Input.action_press(action)
			queue_redraw()
			return
	# Floating joystick: left 40% (mirrored if left-handed), lower 65%.
	var safe := safe_rect()
	var stick_side := pos.x >= safe.position.x + safe.size.x * 0.6 \
		if left_handed else pos.x <= safe.position.x + safe.size.x * 0.4
	if stick_side and pos.y >= safe.position.y + safe.size.y * 0.35 \
			and _joystick_touch == -1:
		_joystick_touch = index
		var r := JOYSTICK_TRAVEL_DP * _per_dp()
		_joystick_centre = Vector2(
			clampf(pos.x, safe.position.x + r, safe.end.x - r),
			clampf(pos.y, safe.position.y + r, safe.end.y - r))
		_update_joystick(pos)


func _on_release(index: int) -> void:
	if index == _joystick_touch:
		_joystick_touch = -1
		_set_joystick(Vector2.ZERO)
		_layout()
	if _button_touches.has(index):
		var action: StringName = _button_touches[index]
		_button_touches.erase(index) # before refcount check
		_release_action(action)
	queue_redraw()


func _release_action(action: StringName,
		force: bool = false) -> void:
	# Another finger still holds this button: stay pressed
	# (unless forced: release_all / interact withdrawn).
	if not force:
		for held: StringName in _button_touches.values():
			if held == action:
				return
	else:
		for index: int in _button_touches.keys():
			if _button_touches[index] == action:
				_button_touches.erase(index)
	if _pressed.has(action):
		_pressed.erase(action)
		action_released.emit(action)
		if route_to_input and InputMap.has_action(action) \
				and Input.is_action_pressed(action):
			Input.action_release(action)


func _update_joystick(pos: Vector2) -> void:
	var r := JOYSTICK_TRAVEL_DP * _per_dp()
	var offset := (pos - _joystick_centre).limit_length(r)
	_joystick_knob = _joystick_centre + offset
	var vec := offset / r
	_set_joystick(Vector2.ZERO if vec.length() < DEADZONE else vec)
	queue_redraw()


func _set_joystick(vec: Vector2) -> void:
	if vec != joystick_vector:
		joystick_vector = vec
		joystick_changed.emit(vec)


func _layout() -> void:
	if size == Vector2.ZERO or _joystick_touch != -1:
		return
	var safe := safe_rect()
	var r := JOYSTICK_TRAVEL_DP * _per_dp()
	var margin := maxf(28.0, 16.0 * _per_dp())
	var x := safe.end.x - r - margin if left_handed \
		else safe.position.x + r + margin
	_joystick_centre = Vector2(x, safe.end.y - r - margin)
	_joystick_knob = _joystick_centre


# ----------------------------------------------------------------- draw
## PERF-04: the whole cluster is submitted as merged triangle
## batches instead of one draw per plate/ring/label (was 24 draws
## at plaza: joystick 3 + 7 buttons x plate/ring/label). Idle =
## 2 draws (all geometry vertex-coloured in one batch, all labels
## as glyph quads from the font atlas in one batch); +1 joystick
## batch only while the stick is held, +1 slash batch only while
## a locked button is shown, +1 per non-ASCII label (draw_string
## fallback, e.g. a localised interact label). Static button/
## label batches are cached and rebuilt only when layout/state
## signature changes, so joystick drags never rebuild buttons.
## Hit areas, sizes, positions and routing are untouched.
var _st_sig := ""
var _st_pts := PackedVector2Array()
var _st_cols := PackedColorArray()
var _st_idx := PackedInt32Array()
var _st_slash_pts := PackedVector2Array()
var _st_slash_cols := PackedColorArray()
var _st_slash_idx := PackedInt32Array()
var _st_labels: Array[Dictionary] = [] ## {tex, pts, cols, uvs, idx}
var _st_fallback: Array[Dictionary] = [] ## {pos, text, font_size, color}
# Scratch batch the _disc/_ring/_line_quad helpers append into.
var _w_pts := PackedVector2Array()
var _w_cols := PackedColorArray()
var _w_idx := PackedInt32Array()


func _alpha_for(action: StringName) -> float:
	if _context == &"town" and action not in [&"attack", &"dash",
			&"interact", &"form_switch", &"flask"]:
		return 0.35
	return 0.95 if _pressed.has(action) else 0.68


func _w_reset() -> void:
	_w_pts.clear()
	_w_cols.clear()
	_w_idx.clear()


## Filled disc with a 1.25u alpha-feather rim (draw_circle's AA).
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


## Ring (annulus) centred on `radius`, feathered both sides.
func _ring(centre: Vector2, radius: float, width: float,
		colour: Color, seg: int = 40, start: float = 0.0,
		sweep: float = TAU) -> void:
	var base := _w_pts.size()
	var fade := Color(colour, 0.0)
	var r0 := radius - width * 0.5
	var r1 := radius + width * 0.5
	for i in seg + 1:
		var dir := Vector2.from_angle(start + sweep * float(i)
			/ float(seg))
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


func _line_quad(a: Vector2, b: Vector2, width: float,
		colour: Color) -> void:
	var base := _w_pts.size()
	var n := (b - a).normalized().orthogonal() * width * 0.5
	for p: Vector2 in [a + n, a - n, b - n, b + n]:
		_w_pts.append(p)
		_w_cols.append(colour)
	_w_idx.append_array(PackedInt32Array([base, base + 1, base + 2,
		base, base + 2, base + 3]))


func _submit(pts: PackedVector2Array, cols: PackedColorArray,
		idx: PackedInt32Array, uvs := PackedVector2Array(),
		tex := RID()) -> void:
	if idx.is_empty():
		return
	RenderingServer.canvas_item_add_triangle_array(get_canvas_item(),
		idx, pts, cols, uvs, PackedInt32Array(),
		PackedFloat32Array(), tex, -1)


## Append one ASCII label as glyph quads into _st_labels, grouped
## by font-atlas texture. Returns false when the label needs the
## draw_string fallback (non-ASCII / missing glyph / no font RID).
func _glyph_label(ts: TextServer, font_rid: RID, text: String,
		baseline: Vector2, font_size: int, colour: Color) -> bool:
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
		# Pre-render + validate atlas page before emitting any quad,
		# so a fallback never double-draws a partial label.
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
			ts.font_render_glyph(font_rid, size_key, glyph)
			var tex := ts.font_get_glyph_texture_rid(font_rid,
				size_key, glyph)
			var tex_size := ts.font_get_glyph_texture_size(font_rid,
				size_key, glyph)
			if not tex.is_valid() or tex_size.x <= 0.0:
				return false
			var top_left := pen + ts.font_get_glyph_offset(font_rid,
				size_key, glyph)
			var uv := ts.font_get_glyph_uv_rect(font_rid, size_key,
				glyph)
			var batch: Dictionary = {}
			for b: Dictionary in _st_labels:
				if b["tex"] == tex:
					batch = b
					break
			if batch.is_empty():
				batch = {"tex": tex, "pts": PackedVector2Array(),
					"cols": PackedColorArray(),
					"uvs": PackedVector2Array(),
					"idx": PackedInt32Array()}
				_st_labels.append(batch)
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
				cols.append(colour)
				uvs.append(uv_corners[k] / tex_size)
			idx.append_array(PackedInt32Array([base, base + 1,
				base + 2, base, base + 2, base + 3]))
			batch["pts"] = pts
			batch["cols"] = cols
			batch["uvs"] = uvs
			batch["idx"] = idx
		pen.x += advance
	return true


func _static_signature() -> String:
	return str([size, _per_dp(), left_handed, _context,
		_interact_available, _interact_label, _pressed.keys(),
		_states, _flask_charges, _flask_max,
		get_theme_default_font().get_instance_id()])


## Rebuild cached button geometry + labels (never the joystick).
func _build_static() -> void:
	_st_sig = _static_signature()
	_st_labels.clear()
	_st_fallback.clear()
	var font := get_theme_default_font()
	var ts := TextServerManager.get_primary_interface()
	var rids := font.get_rids()
	var font_rid: RID = rids[0] if not rids.is_empty() else RID()
	_w_reset()
	var slash_pts := PackedVector2Array()
	var slash_cols := PackedColorArray()
	var slash_idx := PackedInt32Array()
	var layout := buttons()
	for action: StringName in visible_actions():
		var entry: Dictionary = layout[action]
		var pos: Vector2 = entry["pos"]
		var radius := float(entry["radius"]) * 0.85 ## art < hit area
		var colour: Color = BUTTONS[action][2]
		var alpha := _alpha_for(action)
		var state: Dictionary = _states.get(action, {})
		var locked := bool(state.get("locked", false))
		var cooldown := float(state.get("cooldown", 1.0))
		_disc(pos, radius, Color(UiKit.SCRIM, alpha))
		_ring(pos, radius, 3.0, Color(colour, alpha))
		if cooldown < 1.0: ## radial sweep remaining
			_ring(pos, radius - 4.0, 4.0, Color(1, 1, 1, 0.75),
				32, -PI / 2.0, TAU * cooldown)
		var label := _interact_label if action == &"interact" \
			else String(BUTTONS[action][0])
		# Undo the hud_scale factor in _per_dp(): the 12dp label
		# floor is in real dp, not shrunk-visual dp.
		var true_per_dp := _per_dp() \
			/ maxf(hud_scale, 48.0 / 56.0)
		var font_size := label_font_size(radius, true_per_dp)
		var label_colour := Color(0.55, 0.58, 0.66, alpha) \
			if locked else Color(1, 1, 1, alpha)
		var baseline := pos + Vector2(0.0, font_size * 0.36)
		if action == &"flask":
			# Label rides up; charge pips (lit = held) sit under it
			# inside the same static geometry batch (no extra draw).
			baseline.y -= radius * 0.34
			var pip_r := maxf(radius * 0.11, 2.0)
			var pip_gap := pip_r * 2.8
			var pip_x := pos.x - pip_gap * float(_flask_max - 1) * 0.5
			for i in _flask_max:
				var pip_pos := Vector2(pip_x + pip_gap * float(i),
						pos.y + radius * 0.42)
				if i < _flask_charges:
					_disc(pip_pos, pip_r, Color(colour, alpha), 12)
				else:
					_ring(pip_pos, pip_r, 1.5,
							Color(0.55, 0.58, 0.66, alpha), 12)
		if ts == null or not font_rid.is_valid() \
				or not _glyph_label(ts, font_rid, label, baseline,
					font_size, label_colour):
			_st_fallback.append({"pos": baseline, "text": label,
				"font_size": font_size, "color": label_colour})
		if locked: ## colour-independent lock cue: slash, over label
			var d := radius * 0.62
			var keep_pts := _w_pts
			var keep_cols := _w_cols
			var keep_idx := _w_idx
			_w_pts = slash_pts
			_w_cols = slash_cols
			_w_idx = slash_idx
			_line_quad(pos + Vector2(-d, d), pos + Vector2(d, -d),
				3.0, Color(0.8, 0.8, 0.85, alpha))
			slash_pts = _w_pts
			slash_cols = _w_cols
			slash_idx = _w_idx
			_w_pts = keep_pts
			_w_cols = keep_cols
			_w_idx = keep_idx
	# duplicate(): Packed arrays share on assignment, and the next
	# _w_reset() would otherwise clear the cached batch too.
	_st_pts = _w_pts.duplicate()
	_st_cols = _w_cols.duplicate()
	_st_idx = _w_idx.duplicate()
	_st_slash_pts = slash_pts.duplicate()
	_st_slash_cols = slash_cols.duplicate()
	_st_slash_idx = slash_idx.duplicate()


func _joystick_batch() -> void:
	_w_reset()
	var jr := JOYSTICK_TRAVEL_DP * _per_dp()
	var active := _joystick_touch != -1
	var fade := joystick_opacity # stick-only, see property doc
	_disc(_joystick_centre, jr,
		Color(0.05, 0.04, 0.1, (0.35 if active else 0.16) * fade))
	_ring(_joystick_centre, jr, 2.0,
		Color(1, 1, 1, (0.4 if active else 0.22) * fade))
	_disc(_joystick_knob, jr * 0.45,
		Color(0.85, 0.8, 1.0, (0.5 if active else 0.28) * fade))


func _draw() -> void:
	if size == Vector2.ZERO or not _enabled:
		return ## inactive cluster costs 0 draws
	if _static_signature() != _st_sig:
		_build_static()
	_joystick_batch()
	if _joystick_touch == -1:
		# Idle: ghost stick merges into the static geometry batch.
		var pts := _st_pts.duplicate()
		var cols := _st_cols.duplicate()
		var idx := _st_idx.duplicate()
		var base := pts.size()
		pts.append_array(_w_pts)
		cols.append_array(_w_cols)
		for i: int in _w_idx:
			idx.append(i + base)
		_submit(pts, cols, idx)
	else:
		_submit(_st_pts, _st_cols, _st_idx)
		_submit(_w_pts, _w_cols, _w_idx)
	for batch: Dictionary in _st_labels:
		_submit(batch["pts"], batch["cols"], batch["idx"],
			batch["uvs"], batch["tex"])
	if not _st_fallback.is_empty():
		var font := get_theme_default_font()
		for f: Dictionary in _st_fallback:
			var text_w := font.get_string_size(f["text"],
				HORIZONTAL_ALIGNMENT_LEFT, -1, f["font_size"]).x
			draw_string(font,
				(f["pos"] as Vector2) - Vector2(text_w * 0.5, 0.0),
				f["text"], HORIZONTAL_ALIGNMENT_LEFT, -1,
				f["font_size"], f["color"])
	_submit(_st_slash_pts, _st_slash_cols, _st_slash_idx)
