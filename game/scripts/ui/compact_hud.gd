class_name CompactHud
extends CanvasLayer
## Compact landscape HUD (Playbooks 16/29) replacing the oversized
## scripts/hud.gd plate (648x212 units = >50% of 1280 width, portrait
## 96, three cooldown rows, objective baked into the plate). This file
## does NOT edit hud.gd; integrator swaps the node.
##
## New footprint at 1280x720: slim top-left plate <=344x64 (portrait
## 48, HP bar, HP + form text; cooldowns live on the touch buttons,
## not duplicated here), objective as a separate top-centre chip
## <=420x38 (one line, ellipsis, tap = objective_tapped), pause +
## journal as 52-unit top-right buttons. Centre/bottom stay clear
## for Elyra, telegraphs and thumbs. Safe-area aware, recomputed on
## resize; hud_scale clamped 0.75..1.1.
##
## Integrator API mirrors Hud where sensible: bind(node) duck-typed
## (health_changed(hp,max), form_changed(form) if present),
## set_objective(text), set_form(id), set_hp_fraction(f, text),
## show_message(text), ui_excluded_rects() for the touch cluster.
## Signals: pause_requested, journal_requested, objective_tapped.

signal pause_requested
signal journal_requested
signal objective_tapped
signal skill_ready(action: StringName) ## cooldown crossed to ready
signal shards_changed(lit: int, total: int)

const FORM_NAMES := {
	"dual_blades": "Dual Blades", "sword": "Sword", "scythe": "Scythe",
}
const PLATE_MAX := Vector2(344.0, 64.0)
const CHIP_MAX := Vector2(420.0, 38.0)
const TOP_BUTTON := 56.0 ## >=48dp floor at design scale
const MARGIN := 12.0
const FORM_ORDER: Array[String] = ["dual_blades", "sword", "scythe"]
const SHARD_TOTAL := 12 ## canon shard pool (shard_forms SHARD_COUNT)
## Cooldown strip slots: action -> short label (PB51 label policy;
## the touch buttons carry the radial sweep, this is the glance row).
const SKILL_SLOTS := {
	&"skill_dawnbrand": "SK1", &"skill_2": "SK2",
	&"skill_3": "SK3", &"ultimate": "ULT",
}

var hud_scale := 0.92:
	set(value):
		hud_scale = clampf(value, 0.75, 1.1)
		_layout()

var _root: Control
var _plate: Panel
var _portrait: TextureRect
var _hp_bar: ProgressBar
var _hp_label: Label
var _form_label: Label
var _chip: Button
var _message: Label
var _pause_btn: Button
var _journal_btn: Button
var _message_timer: Timer
var _bound_nodes: Array[Node] = []
var _hp_fraction := 1.0
var _shard_label: Label
var _cooldown_label: Label
var _form := "dual_blades"
var _next_form := ""
var _swap_ready := 1.0
var _morphing := false
var _shards_lit := SHARD_TOTAL
var _shards_total := SHARD_TOTAL
var _cooldowns: Dictionary = {} ## action -> {ready, locked}
## PERF-06 batch state (see _setup_batch/_draw_hud).
var _canvas: Control
var _chip_text := ""
var _fonts := {} ## layout_for font sizes, used by the batch draw
var _btn_hover := {}
var _btn_down := {}
var _btn_focus := {}
var _tex := {} ## name -> Texture2D (kit surfaces, batched)


## PERF-06: one Control whose _draw submits the whole HUD as
## merged batches (TouchLayer precedent, PERF-04).
class HudCanvas:
	extends Control
	var hud: CompactHud

	func _draw() -> void:
		if hud != null:
			hud._draw_hud(self)


func _ready() -> void:
	layer = 10
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_root)

	_plate = Panel.new()
	_plate.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_plate.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"hud", 0.0))
	_root.add_child(_plate)

	_portrait = TextureRect.new()
	var portrait_path := "res://assets/ui/portraits/portrait_elyra.png"
	if ResourceLoader.exists(portrait_path):
		_portrait.texture = load(portrait_path) as Texture2D
	_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_portrait.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_root.add_child(_portrait)

	_hp_bar = ProgressBar.new()
	_hp_bar.min_value = 0.0
	_hp_bar.max_value = 1.0
	_hp_bar.value = 1.0
	_hp_bar.show_percentage = false
	_hp_bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	UiKit.style_bar(_hp_bar, &"hp")
	_root.add_child(_hp_bar)

	_shard_label = _label(11, UiKit.GOLD)
	_shard_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_cooldown_label = _label(14, UiKit.PAPER_TEXT)
	_hp_label = _label(15, Color.WHITE)
	_hp_label.clip_text = true
	_form_label = _label(13, UiKit.GOLD)
	_form_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	# Cycle7: "Dual Blades ▸ Sword" spilled off the plate (right-
	# aligned, unclipped). Clip + ellipsis is the hard guarantee;
	# layout_for also gives the form row the wider share below.
	_form_label.clip_text = true
	_form_label.text_overrun_behavior = \
			TextServer.OVERRUN_TRIM_ELLIPSIS
	set_form("dual_blades")
	set_hp_fraction(1.0, "")
	_refresh_shards()
	_refresh_cooldowns()

	_chip = Button.new()
	_chip.clip_text = true
	_chip.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	_chip.add_theme_font_size_override("font_size", 16)
	UiKit.style_button(_chip)
	_chip.add_theme_constant_override("outline_size", 0)
	_chip.pressed.connect(func() -> void:
		UiKit.play_ui_cue(self, "ui_tap")
		objective_tapped.emit())
	_root.add_child(_chip)
	set_objective("")

	_pause_btn = _top_button("II", func() -> void: pause_requested.emit())
	_journal_btn = _top_button("≡",
		func() -> void: journal_requested.emit())

	_message = _label(20, Color.WHITE, true)
	_message.visible = false # PERF-03: hidden until shown
	_message.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_message.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_message_timer = Timer.new()
	_message_timer.one_shot = true
	_message_timer.timeout.connect(func() -> void:
		_message.text = ""
		_message.visible = false)
	add_child(_message_timer)
	_setup_batch()

	if is_inside_tree() and not get_viewport().size_changed.is_connected(_layout):
		get_viewport().size_changed.connect(_layout)
	_layout()


## PERF-03 draw batching: a font outline is a second full text
## pass, and glyphs outside the default font (check marks,
## triangles, warning signs) split a label into one draw per
## fallback run per pass — the cooldown row alone cost 16 draws.
## Labels on the dark plate / dark button boxes keep contrast
## without an outline; only the free-floating message keeps one.
func _label(font_size: int, colour: Color,
		outline: bool = false) -> Label:
	var label := Label.new()
	label.add_theme_font_size_override("font_size", font_size)
	label.add_theme_color_override("font_color", colour)
	if outline:
		label.add_theme_color_override("font_outline_color",
			Color(UiKit.SCRIM, 0.9))
		label.add_theme_constant_override("outline_size", 4)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_root.add_child(label)
	return label


func _top_button(text: String, on_pressed: Callable) -> Button:
	var button := Button.new()
	button.text = text
	button.add_theme_font_size_override("font_size", 20)
	UiKit.style_button(button)
	button.add_theme_constant_override("outline_size", 0)
	button.pressed.connect(func() -> void:
		UiKit.play_ui_cue(self, "ui_tap")
		on_pressed.call())
	_root.add_child(button)
	return button


# ---------------------------------------------------------------- layout
## Font size in units: design size, floored in dp on dense phones.
## Fixed 11-16 unit fonts are 6.7-9.7dp on POCO-class screens,
## under the PB16 >=11dp text floor (2026-12-28 UI/touch audit).
static func font_units(design: int, per_dp: float,
		min_dp: float) -> int:
	return SafeAreaLayout.font_size(design, 1.0, per_dp, min_dp)


## Pure geometry for a safe rect. Keys: plate, portrait, hp_bar,
## hp_label, form_label, chip, pause, journal, message, fonts,
## margin, gap. per_dp = viewport units per dp on the real screen
## (0 = legacy design geometry for off-device callers; _layout
## always passes the real value, POCO-class ~1.65). With per_dp
## the plate/strip/chip grow so floored fonts fit, margins are
## >=12dp and target gaps >=8dp (PB16/29).
static func layout_for(safe: Rect2, scale: float = 0.92,
		per_dp: float = 0.0) -> Dictionary:
	var s := clampf(scale, 0.75, 1.1)
	var dp := maxf(per_dp, 0.0)
	# Interactive targets never below 48dp (PB16/29) whatever the
	# HUD scale / phone density.
	var target := maxf(TOP_BUTTON * s, 48.0 * dp)
	var margin := maxf(MARGIN, 12.0 * dp)
	var gap := maxf(8.0, 8.0 * dp)
	var fonts := {
		"hp": font_units(15, dp, 13.0),
		"form": font_units(13, dp, 12.0),
		"shard": font_units(11, dp, 11.0),
		"cooldown": font_units(14, dp, 12.0),
		"chip": font_units(16, dp, 14.0),
		"top": font_units(20, dp, 14.0),
		"message": font_units(20, dp, 14.0),
	}
	var pad := maxf(8.0 * s, 6.0 * dp)
	var row_h := maxf(24.0 * s, float(fonts["hp"]) * 1.35)
	var plate_h := maxf(PLATE_MAX.y * s,
		pad * 2.0 + row_h + maxf(16.0 * s,
			float(fonts["shard"]) * 1.2))
	var plate_w := minf(maxf(PLATE_MAX.x * s, 205.0 * dp),
		maxf(safe.size.x * 0.34, 220.0))
	plate_w = minf(plate_w, safe.size.x - margin * 2.0)
	var plate := Rect2(safe.position + Vector2(margin, margin),
		Vector2(plate_w, plate_h))
	var portrait_side := maxf(48.0 * s, plate_h - pad * 2.0)
	var portrait := Rect2(plate.position + Vector2(pad, pad),
		Vector2(portrait_side, portrait_side))
	var content_x := portrait.end.x + maxf(10.0 * s, 6.0 * dp)
	var content_w := maxf(plate.end.x - pad - content_x, 40.0)
	var chip_w := minf(maxf(CHIP_MAX.x * s, 255.0 * dp),
		safe.size.x * 0.42)
	var chip := Rect2(Vector2(
		safe.position.x + (safe.size.x - chip_w) * 0.5,
		safe.position.y + margin),
		Vector2(chip_w, maxf(maxf(CHIP_MAX.y * s, 48.0 * dp),
			float(fonts["chip"]) * 1.9)))
	var strip := Rect2(Vector2(plate.position.x, plate.end.y + gap),
		Vector2(plate.size.x, maxf(26.0 * s,
			float(fonts["cooldown"]) * 1.5)))
	# Never let the chip slide under the plate/strip on narrow screens.
	if chip.position.x < plate.end.x + gap:
		chip.position.y = strip.end.y + gap
	var btn := target
	var pause := Rect2(Vector2(safe.end.x - margin - btn,
		safe.position.y + margin), Vector2(btn, btn))
	var journal := Rect2(Vector2(pause.position.x - gap - btn,
		pause.position.y), Vector2(btn, btn))
	var msg_w := clampf(safe.size.x - 96.0, 200.0, 720.0)
	var top_row_h := maxf(22.0 * s, float(fonts["shard"]) * 1.2)
	return {
		"plate": plate, "portrait": portrait,
		"hp_bar": Rect2(Vector2(content_x, plate.position.y + pad),
			Vector2(content_w * 0.52,
				maxf(16.0 * s, float(fonts["hp"]) * 0.8))),
		"shard_label": Rect2(Vector2(
			content_x + content_w * 0.54, plate.position.y + pad),
			Vector2(content_w * 0.46, top_row_h)),
		"cooldown_strip": strip,
		"hp_label": Rect2(Vector2(content_x,
			plate.end.y - pad - row_h),
			Vector2(content_w * 0.30, row_h)),
		"form_label": Rect2(Vector2(content_x + content_w * 0.32,
			plate.end.y - pad - row_h),
			Vector2(content_w * 0.68, row_h)),
		"chip": chip, "pause": pause, "journal": journal,
		"message": Rect2(Vector2(
			safe.position.x + (safe.size.x - msg_w) * 0.5,
			chip.end.y + gap),
			Vector2(msg_w, maxf(56.0,
				float(fonts["message"]) * 2.4))),
		"fonts": fonts, "margin": margin, "gap": gap,
	}

func _safe_rect() -> Rect2:
	if not is_inside_tree():
		return Rect2(0, 0, 1280, 720) # off-tree tests
	var view := get_viewport().get_visible_rect().size
	return MobileTouchCluster.safe_rect_units(view,
		Vector2(DisplayServer.window_get_size()),
		DisplayServer.get_display_safe_area())


func _layout() -> void:
	if _root == null:
		return
	var view := get_viewport().get_visible_rect().size \
		if is_inside_tree() else Vector2(1280.0, 720.0)
	var per_dp := MobileTouchCluster.units_per_dp(
		float(DisplayServer.screen_get_dpi()),
		Vector2(DisplayServer.window_get_size()), view)
	var geo := layout_for(_safe_rect(), hud_scale, per_dp)
	_fonts = geo["fonts"]
	# Node font sizes track the batch-drawn sizes (accessibility /
	# fallback rendering); message is a real Label. Null-guarded:
	# _layout runs mid-_ready (set_objective) before every node
	# exists, same as _place below.
	for pair: Array in [[_hp_label, "hp"], [_form_label, "form"],
			[_shard_label, "shard"],
			[_cooldown_label, "cooldown"], [_chip, "chip"],
			[_pause_btn, "top"], [_journal_btn, "top"],
			[_message, "message"]]:
		if pair[0] != null:
			(pair[0] as Control).add_theme_font_size_override(
				"font_size", _fonts[pair[1]])
	_place(_plate, geo["plate"])
	_place(_portrait, geo["portrait"])
	_place(_hp_bar, geo["hp_bar"])
	_place(_shard_label, geo["shard_label"])
	_place(_cooldown_label, geo["cooldown_strip"])
	_place(_hp_label, geo["hp_label"])
	_place(_form_label, geo["form_label"])
	_place(_chip, geo["chip"])
	_place(_pause_btn, geo["pause"])
	_place(_journal_btn, geo["journal"])
	_place(_message, geo["message"])
	_redraw()


static func _place(control: Control, rect: Rect2) -> void:
	if control != null:
		control.position = rect.position
		control.size = rect.size


## Rects the touch cluster must never treat as stick/buttons.
func ui_excluded_rects() -> Array[Rect2]:
	var rects: Array[Rect2] = []
	# Plate/strip are batch-drawn (nodes hidden, PERF-06) but
	# still occupy screen: always excluded. Chip only when shown.
	for control: Control in [_pause_btn, _journal_btn, _plate,
			_cooldown_label]:
		if control != null:
			rects.append(Rect2(control.position, control.size))
	if _chip != null and _chip.visible:
		rects.append(Rect2(_chip.position, _chip.size))
	return rects


# ------------------------------------------------------------------- API
## Duck-typed bind: works for Elyra or any node exposing the signals;
## no combat-script edit or type coupling needed.
const _BIND_SIGNALS := {
	"health_changed": "_on_health", "form_changed": "_on_form",
	"gauge_changed": "_on_gauge", "morph_started": "_on_morph_started",
	"morph_finished": "_on_morph_finished",
	"cooldown_changed": "_on_cooldown_changed",
}


## Duck-typed: Elyra (health/form), ShardForms (form/morph/gauge),
## or any node with cooldown_changed(action, ready_fraction).
## Additive: Elyra and ShardForms can both be bound. bind(null)
## disconnects everything.
func bind(node: Node) -> void:
	if node == null:
		for bound: Node in _bound_nodes:
			if is_instance_valid(bound):
				for sig: String in _BIND_SIGNALS:
					var handler := Callable(self, _BIND_SIGNALS[sig])
					if bound.has_signal(sig) \
							and bound.is_connected(sig, handler):
						bound.disconnect(sig, handler)
		_bound_nodes.clear()
		return
	if _bound_nodes.has(node):
		return
	_bound_nodes.append(node)
	for sig: String in _BIND_SIGNALS:
		if node.has_signal(sig):
			node.connect(sig, Callable(self, _BIND_SIGNALS[sig]))


func _on_health(hp: float, max_hp: float) -> void:
	set_hp_fraction(hp / maxf(max_hp, 1.0),
		"%d / %d" % [int(ceil(hp)), int(max_hp)])


func _on_form(form: Variant) -> void:
	set_form(form_id(form))


func _on_gauge(gauge: float, maximum: float) -> void:
	set_skill_cooldown(&"ultimate",
		gauge / maxf(maximum, 1.0), false)


func _on_morph_started(_from_form: int, to_form: int) -> void:
	set_form_state(_form, form_id(to_form), 0.0, true)


func _on_morph_finished(form: int) -> void:
	set_form_state(form_id(form), "", 1.0, false)


func _on_cooldown_changed(action: StringName,
		ready_fraction: float) -> void:
	set_skill_cooldown(action, ready_fraction, false)


## ShardForms.Form int / SaveGame string -> form id string.
static func form_id(form: Variant) -> String:
	if typeof(form) == TYPE_INT:
		var index := clampi(int(form), 0, FORM_ORDER.size() - 1)
		return FORM_ORDER[index]
	return String(form)


func set_hp_fraction(fraction: float, text: String = "") -> void:
	_hp_fraction = clampf(fraction, 0.0, 1.0)
	if _hp_bar != null:
		_hp_bar.value = _hp_fraction
	if _hp_label != null:
		var low := "  ! LOW" if _hp_fraction <= 0.30 else ""
		_hp_label.text = (text if text != ""
			else "%d%%" % int(round(_hp_fraction * 100.0))) + low
		_hp_label.add_theme_color_override("font_color",
			Color(1.0, 0.45, 0.4) if _hp_fraction <= 0.30 else Color.WHITE)
	_redraw()


func set_form(form: String) -> void:
	_form = form
	_refresh_form_label()


## Form-swap state: current form, queued next form, swap cooldown
## ready fraction (0..1) and whether shards are mid-morph. The next
## form + percentage are text, never colour alone (PB51).
func set_form_state(form: String, next_form: String = "",
		swap_ready_fraction: float = 1.0,
		morphing: bool = false) -> void:
	_form = form
	_next_form = next_form
	_swap_ready = clampf(swap_ready_fraction, 0.0, 1.0)
	_morphing = morphing
	_refresh_form_label()


func form_state() -> Dictionary:
	return {"form": _form, "next_form": _next_form,
		"swap_ready": _swap_ready, "morphing": _morphing}


func _refresh_form_label() -> void:
	if _form_label == null:
		return
	var text := String(FORM_NAMES.get(_form, _form))
	if _morphing:
		text += " ..."
	elif _next_form != "" and _next_form != _form:
		text += " > " + String(FORM_NAMES.get(_next_form, _next_form))
		if _swap_ready < 1.0:
			text += " %d%%" % int(round(_swap_ready * 100.0))
	elif _swap_ready < 1.0:
		text += " swap %d%%" % int(round(_swap_ready * 100.0))
	_form_label.text = text
	_redraw()


## HP-shard pips: lit shards of the pool (default 12, canon).
func set_shards(lit: int, total: int = SHARD_TOTAL) -> void:
	_shards_total = maxi(1, total)
	_shards_lit = clampi(lit, 0, _shards_total)
	_refresh_shards()
	shards_changed.emit(_shards_lit, _shards_total)


func shards() -> Vector2i:
	return Vector2i(_shards_lit, _shards_total)


func _refresh_shards() -> void:
	if _shard_label != null:
		_shard_label.text = shard_pips(_shards_lit, _shards_total)
		_shard_label.add_theme_color_override("font_color",
			Color(1.0, 0.45, 0.4) if _shards_lit <= 3 else UiKit.GOLD)
	_redraw()


static func shard_pips(lit: int, total: int) -> String:
	var clamped_total := maxi(1, total)
	var clamped_lit := clampi(lit, 0, clamped_total)
	return "◆".repeat(clamped_lit) \
		+ "◇".repeat(clamped_total - clamped_lit)


## Skill cooldown glance row (SK1/SK2/SK3/ULT). ready 0..1; locked
## shows LOCK text. Emits skill_ready on the crossing to ready.
func set_skill_cooldown(action: StringName, ready_fraction: float,
		locked: bool = false) -> void:
	var ready := clampf(ready_fraction, 0.0, 1.0)
	var was: Dictionary = _cooldowns.get(action, {})
	_cooldowns[action] = {"ready": ready, "locked": locked}
	_refresh_cooldowns()
	if ready >= 1.0 and not locked and not was.is_empty() \
			and float(was.get("ready", 1.0)) < 1.0:
		skill_ready.emit(action)


func skill_cooldown(action: StringName) -> Dictionary:
	return (_cooldowns.get(action,
		{"ready": 1.0, "locked": false}) as Dictionary).duplicate()


func cooldown_text() -> String:
	return format_cooldowns(_cooldowns)


func _refresh_cooldowns() -> void:
	if _cooldown_label != null:
		# Display-only swap: the check glyph is a font-fallback
		# run per slot (16 draws with outline); "OK" batches the
		# row into one draw. cooldown_text() keeps the check.
		_cooldown_label.text = cooldown_text().replace("✓", "OK")
	_redraw()


static func format_cooldowns(cooldowns: Dictionary) -> String:
	var parts: Array[String] = []
	for action: StringName in SKILL_SLOTS:
		var state: Dictionary = cooldowns.get(action, {})
		var label := String(SKILL_SLOTS[action])
		if bool(state.get("locked", false)):
			parts.append(label + " LOCK")
		else:
			var ready := clampf(float(state.get("ready", 1.0)), 0.0, 1.0)
			parts.append(label + " ✓" if ready >= 1.0
				else "%s %d%%" % [label, int(round(ready * 100.0))])
	return "  ".join(parts)


## Empty text hides the chip (no objective = no screen cost).
func set_objective(text: String) -> void:
	if _chip == null:
		set_objective.call_deferred(text)
		return
	_chip_text = text.strip_edges()
	_chip.visible = _chip_text != ""
	_chip.text = "" # batch-drawn (PERF-06); see objective_text()
	_layout()


func objective_text() -> String:
	return _chip_text


func show_message(text: String, seconds: float = 3.0) -> void:
	if _message == null:
		show_message.call_deferred(text, seconds)
		return
	_message.text = text
	_message.visible = text != ""
	_message_timer.start(maxf(seconds, 0.1))


# ------------------------------------------------------- PERF-06 batch
## CompactHud was 14 draws at plaza (plate, portrait, HP frame+
## fill, 4 labels, chip/pause/journal stylebox+text each).
## Batch-drawn like TouchLayer (PERF-04): kit surfaces as 9-slice
## quads grouped by texture (panel, portrait, bar frame, bar
## fill, button states share one texture), shard pips + journal
## bars as one untextured geometry batch, all text as glyph
## quads from a single 16px font-atlas page scaled to each
## label's size (font atlas pages are per-size; native sizes
## would be 5 batches). Idle = 7 draws. Existing nodes keep
## layout/text/state and button hit areas/signals/focus; only
## their own rendering is hidden/emptied. Hover/pressed/focus/
## disabled visuals are tracked and redrawn. The free-floating
## message stays a Label (hidden unless shown, +2 transient).
## Non-ASCII objective text falls back to draw_string (+1).
const GLYPH_ATLAS_SIZE := 16


func _setup_batch() -> void:
	if _canvas != null:
		_redraw()
		return
	_tex = {
		"panel": load(UiKit.UI + UiKit.PANEL_PATHS[&"hud"]),
		"frame": load(UiKit.UI + UiKit.BAR_PATHS[&"hp"][0]),
		"fill": load(UiKit.UI + UiKit.BAR_PATHS[&"hp"][1]),
		"btn_normal": load(UiKit.UI
				+ "buttons/button_primary_normal.png"),
		"btn_hover": load(UiKit.UI
				+ "buttons/button_primary_hover.png"),
		"btn_pressed": load(UiKit.UI
				+ "buttons/button_primary_pressed.png"),
		"btn_disabled": load(UiKit.UI
				+ "buttons/button_primary_disabled.png"),
	}
	for visual: Control in [_plate, _portrait, _hp_bar,
			_shard_label, _cooldown_label, _hp_label,
			_form_label]:
		visual.visible = false
	for button: Button in [_chip, _pause_btn, _journal_btn]:
		button.text = ""
		for state: String in ["normal", "hover", "pressed",
				"focus", "disabled"]:
			button.add_theme_stylebox_override(state,
					StyleBoxEmpty.new())
		button.mouse_entered.connect(func() -> void:
			_btn_hover[button] = true
			_redraw())
		button.mouse_exited.connect(func() -> void:
			_btn_hover[button] = false
			_redraw())
		button.button_down.connect(func() -> void:
			_btn_down[button] = true
			_redraw())
		button.button_up.connect(func() -> void:
			_btn_down[button] = false
			_redraw())
		button.focus_entered.connect(func() -> void:
			_btn_focus[button] = true
			_redraw())
		button.focus_exited.connect(func() -> void:
			_btn_focus[button] = false
			_redraw())
	_canvas = HudCanvas.new()
	(_canvas as HudCanvas).hud = self
	_canvas.set_anchors_preset(Control.PRESET_FULL_RECT)
	_canvas.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_root.add_child(_canvas)
	_root.move_child(_message, -1) # message above the batch


func _redraw() -> void:
	if _canvas != null:
		_canvas.queue_redraw()


func _new_batch() -> Dictionary:
	return {"pts": PackedVector2Array(), "cols": PackedColorArray(),
			"uvs": PackedVector2Array(), "idx": PackedInt32Array()}


func _batch_quad(batch: Dictionary, rect: Rect2, uv: Rect2,
		tint: Color) -> void:
	if rect.size.x <= 0.0 or rect.size.y <= 0.0:
		return
	var pts: PackedVector2Array = batch["pts"]
	var cols: PackedColorArray = batch["cols"]
	var uvs: PackedVector2Array = batch["uvs"]
	var idx: PackedInt32Array = batch["idx"]
	var base := pts.size()
	for corner: Vector2 in [rect.position,
			rect.position + Vector2(rect.size.x, 0.0),
			rect.position + rect.size,
			rect.position + Vector2(0.0, rect.size.y)]:
		pts.append(corner)
		cols.append(tint)
	for corner: Vector2 in [uv.position,
			uv.position + Vector2(uv.size.x, 0.0),
			uv.position + uv.size,
			uv.position + Vector2(0.0, uv.size.y)]:
		uvs.append(corner)
	idx.append_array(PackedInt32Array([base, base + 1, base + 2,
			base, base + 2, base + 3]))
	batch["pts"] = pts
	batch["cols"] = cols
	batch["uvs"] = uvs
	batch["idx"] = idx


## 9-slice quad set matching StyleBoxTexture (margins l,t,r,b in
## texture pixels, clamped to half the rect like the engine).
func _batch_nine(batch: Dictionary, rect: Rect2, tex: Texture2D,
		margins: Vector4, tint: Color = Color.WHITE) -> void:
	if tex == null:
		return
	var ts := Vector2(tex.get_size())
	var l := minf(margins.x, rect.size.x * 0.5)
	var t := minf(margins.y, rect.size.y * 0.5)
	var r := minf(margins.z, rect.size.x * 0.5)
	var b := minf(margins.w, rect.size.y * 0.5)
	var xs := [rect.position.x, rect.position.x + l,
			rect.end.x - r, rect.end.x]
	var ys := [rect.position.y, rect.position.y + t,
			rect.end.y - b, rect.end.y]
	var us := [0.0, margins.x / ts.x, 1.0 - margins.z / ts.x, 1.0]
	var vs := [0.0, margins.y / ts.y, 1.0 - margins.w / ts.y, 1.0]
	for j in 3:
		for i in 3:
			_batch_quad(batch,
					Rect2(xs[i], ys[j], xs[i + 1] - xs[i],
							ys[j + 1] - ys[j]),
					Rect2(us[i], vs[j], us[i + 1] - us[i],
							vs[j + 1] - vs[j]), tint)


func _submit(canvas: Control, batch: Dictionary,
		tex: Texture2D = null) -> void:
	var idx: PackedInt32Array = batch["idx"]
	if idx.is_empty():
		return
	RenderingServer.canvas_item_add_triangle_array(
			canvas.get_canvas_item(), idx, batch["pts"],
			batch["cols"],
			batch["uvs"] if tex != null else PackedVector2Array(),
			PackedInt32Array(), PackedFloat32Array(),
			tex.get_rid() if tex != null else RID(), -1)


func _button_state(button: Button) -> String:
	if button.disabled:
		return "disabled"
	if bool(_btn_down.get(button, false)):
		return "pressed"
	if bool(_btn_hover.get(button, false)) \
			or bool(_btn_focus.get(button, false)):
		return "hover"
	return "normal"


func _draw_hud(canvas: Control) -> void:
	if _plate == null or _tex.is_empty():
		return
	var panel_b := _new_batch()
	_batch_nine(panel_b, Rect2(_plate.position, _plate.size),
			_tex["panel"], Vector4(28, 28, 28, 28))
	# Cooldown strip backing (cycle2 contrast fix): the strip sits
	# below the plate over the world, so PAPER_TEXT alone washed
	# out on bright ground. Same ink panel texture (D14), same batch
	# (no extra draw); text inset below matches the plate padding.
	var strip := Rect2(_cooldown_label.position,
			_cooldown_label.size)
	_batch_nine(panel_b, strip.grow_individual(0.0, 2.0, 0.0, 2.0),
			_tex["panel"], Vector4(28, 28, 28, 28))
	_submit(canvas, panel_b, _tex["panel"])
	if _portrait.texture != null:
		var prect := Rect2(_portrait.position, _portrait.size)
		var ts := Vector2(_portrait.texture.get_size())
		var k := minf(prect.size.x / ts.x, prect.size.y / ts.y)
		var drawn := Rect2(prect.get_center() - ts * k * 0.5,
				ts * k)
		var portrait_b := _new_batch()
		_batch_quad(portrait_b, drawn, Rect2(0, 0, 1, 1),
				Color.WHITE)
		_submit(canvas, portrait_b, _portrait.texture)
	var bar := Rect2(_hp_bar.position, _hp_bar.size)
	var frame_b := _new_batch()
	_batch_nine(frame_b, bar, _tex["frame"], Vector4(28, 8, 28, 8))
	_submit(canvas, frame_b, _tex["frame"])
	if _hp_fraction > 0.0:
		var fill_b := _new_batch()
		_batch_nine(fill_b, Rect2(bar.position,
				Vector2(bar.size.x * _hp_fraction, bar.size.y)),
				_tex["fill"], Vector4(28, 8, 28, 8))
		_submit(canvas, fill_b, _tex["fill"])
	# Buttons grouped by state texture (idle: one batch).
	var btn_batches := {}
	for button: Button in [_chip, _pause_btn, _journal_btn]:
		if button == _chip and not _chip.visible:
			continue
		var state := _button_state(button)
		if not btn_batches.has(state):
			btn_batches[state] = _new_batch()
		_batch_nine(btn_batches[state],
				Rect2(button.position, button.size),
				_tex["btn_" + state], Vector4(24, 18, 24, 18))
	for state: String in btn_batches:
		_submit(canvas, btn_batches[state], _tex["btn_" + state])
	# Geometry: shard pips (diamonds) + journal bars.
	var geo := _new_batch()
	_draw_shard_pips(geo)
	_draw_journal_bars(geo)
	_submit(canvas, geo)
	# Text: one glyph batch + non-ASCII fallbacks.
	var glyphs := {}
	var fallbacks: Array[Dictionary] = []
	var font := canvas.get_theme_default_font()
	_glyph_text(canvas, font, glyphs, fallbacks, _hp_label.text,
			Rect2(_hp_label.position, _hp_label.size),
			int(_fonts.get("hp", 15)),
			_hp_label.get_theme_color("font_color"),
			HORIZONTAL_ALIGNMENT_LEFT)
	_glyph_text(canvas, font, glyphs, fallbacks, _form_label.text,
			Rect2(_form_label.position, _form_label.size),
			int(_fonts.get("form", 13)),
			_form_label.get_theme_color("font_color"),
			HORIZONTAL_ALIGNMENT_RIGHT)
	_glyph_text(canvas, font, glyphs, fallbacks,
			_cooldown_label.text,
			Rect2(_cooldown_label.position + Vector2(12, 0),
					_cooldown_label.size - Vector2(24, 0)),
			int(_fonts.get("cooldown", 14)),
			_cooldown_label.get_theme_color("font_color"),
			HORIZONTAL_ALIGNMENT_LEFT)
	if _chip.visible:
		_glyph_text(canvas, font, glyphs, fallbacks, _chip_text,
				Rect2(_chip.position + Vector2(24, 0),
						_chip.size - Vector2(48, 0)),
				int(_fonts.get("chip", 16)),
				_button_text_colour(_chip),
				HORIZONTAL_ALIGNMENT_CENTER)
	_glyph_text(canvas, font, glyphs, fallbacks, "II",
			Rect2(_pause_btn.position, _pause_btn.size),
			int(_fonts.get("top", 20)),
			_button_text_colour(_pause_btn),
			HORIZONTAL_ALIGNMENT_CENTER)
	for tex_rid: RID in glyphs:
		var batch: Dictionary = glyphs[tex_rid]
		var idx: PackedInt32Array = batch["idx"]
		if not idx.is_empty():
			RenderingServer.canvas_item_add_triangle_array(
					canvas.get_canvas_item(), idx, batch["pts"],
					batch["cols"], batch["uvs"],
					PackedInt32Array(), PackedFloat32Array(),
					tex_rid, -1)
	for f: Dictionary in fallbacks:
		canvas.draw_string(font, f["pos"], f["text"],
				HORIZONTAL_ALIGNMENT_LEFT, -1, f["size"],
				f["colour"])


func _button_text_colour(button: Button) -> Color:
	match _button_state(button):
		"disabled":
			return Color(0.55, 0.58, 0.66)
		"hover", "pressed":
			return UiKit.GOLD
	return UiKit.PAPER_TEXT


func _geo_quad(batch: Dictionary, pts4: Array, tint: Color) -> void:
	var pts: PackedVector2Array = batch["pts"]
	var cols: PackedColorArray = batch["cols"]
	var idx: PackedInt32Array = batch["idx"]
	var base := pts.size()
	for p: Vector2 in pts4:
		pts.append(p)
		cols.append(tint)
	idx.append_array(PackedInt32Array([base, base + 1, base + 2,
			base, base + 2, base + 3]))
	batch["pts"] = pts
	batch["cols"] = cols
	batch["idx"] = idx


func _draw_shard_pips(geo: Dictionary) -> void:
	var rect := Rect2(_shard_label.position, _shard_label.size)
	if _shards_total <= 0 or rect.size.x <= 0.0:
		return
	var colour := _shard_label.get_theme_color("font_color")
	var step := rect.size.x / float(_shards_total)
	var r := minf(4.5, step * 0.42)
	for i in _shards_total:
		var c := Vector2(rect.position.x + step * (float(i) + 0.5),
				rect.get_center().y)
		var diamond := [c + Vector2(0, -r), c + Vector2(r, 0),
				c + Vector2(0, r), c + Vector2(-r, 0)]
		if i < _shards_lit:
			_geo_quad(geo, diamond, colour)
		else:
			var dim := Color(colour, 0.45)
			for k in 4:
				var a: Vector2 = diamond[k]
				var b: Vector2 = diamond[(k + 1) % 4]
				var n := (b - a).normalized().orthogonal() * 0.8
				_geo_quad(geo, [a + n, a - n, b - n, b + n], dim)


func _draw_journal_bars(geo: Dictionary) -> void:
	var rect := Rect2(_journal_btn.position, _journal_btn.size)
	var colour := _button_text_colour(_journal_btn)
	var w := 18.0
	for i in 3:
		var y := rect.get_center().y + float(i - 1) * 6.0
		_geo_quad(geo, [Vector2(rect.get_center().x - w * 0.5,
				y - 1.25), Vector2(rect.get_center().x + w * 0.5,
				y - 1.25), Vector2(rect.get_center().x + w * 0.5,
				y + 1.25), Vector2(rect.get_center().x - w * 0.5,
				y + 1.25)], colour)


## Append text as glyph quads from the 16px atlas page, scaled
## to `size`, aligned in `rect` (vertically centred for chip/
## pause-sized rects, top-aligned label rects use ascent).
## Truncates with "..." to the rect width. Non-ASCII / missing
## glyphs go to the draw_string fallback list (+1 draw each).
func _glyph_text(canvas: Control, font: Font, glyphs: Dictionary,
		fallbacks: Array[Dictionary], text: String, rect: Rect2,
		size: int, colour: Color, align: HorizontalAlignment) -> void:
	if text == "" or rect.size.x <= 0.0:
		return
	var scale := float(size) / float(GLYPH_ATLAS_SIZE)
	var shown := text
	while shown.length() > 1 and font.get_string_size(shown,
			HORIZONTAL_ALIGNMENT_LEFT, -1,
			GLYPH_ATLAS_SIZE).x * scale > rect.size.x:
		shown = shown.substr(0, shown.length() - 1)
	if shown != text:
		shown = shown.substr(0, maxi(shown.length() - 3, 0)) + "..."
	var width := font.get_string_size(shown,
			HORIZONTAL_ALIGNMENT_LEFT, -1,
			GLYPH_ATLAS_SIZE).x * scale
	var x := rect.position.x
	if align == HORIZONTAL_ALIGNMENT_RIGHT:
		x = rect.end.x - width
	elif align == HORIZONTAL_ALIGNMENT_CENTER:
		x = rect.position.x + (rect.size.x - width) * 0.5
	var baseline := rect.position.y \
			+ font.get_ascent(GLYPH_ATLAS_SIZE) * scale
	if rect.size.y > float(size) * 1.6: # button rect: centre text
		baseline = rect.get_center().y \
				+ font.get_ascent(GLYPH_ATLAS_SIZE) * scale * 0.36
	var ts := TextServerManager.get_primary_interface()
	var rids := font.get_rids()
	if ts == null or rids.is_empty():
		fallbacks.append({"pos": Vector2(x, baseline),
				"text": shown, "size": size, "colour": colour})
		return
	var font_rid: RID = rids[0]
	var size_key := Vector2i(GLYPH_ATLAS_SIZE, 0)
	# Validate first so a fallback never double-draws partial text.
	var glyph_ids: Array[int] = []
	for i in shown.length():
		var code := shown.unicode_at(i)
		if code > 127:
			fallbacks.append({"pos": Vector2(x, baseline),
					"text": shown, "size": size,
					"colour": colour})
			return
		var glyph := ts.font_get_glyph_index(font_rid,
				GLYPH_ATLAS_SIZE, code, 0)
		if glyph == 0 and code != 32:
			fallbacks.append({"pos": Vector2(x, baseline),
					"text": shown, "size": size,
					"colour": colour})
			return
		ts.font_render_glyph(font_rid, size_key, glyph)
		if not ts.font_get_glyph_texture_rid(font_rid, size_key,
				glyph).is_valid():
			fallbacks.append({"pos": Vector2(x, baseline),
					"text": shown, "size": size,
					"colour": colour})
			return
		glyph_ids.append(glyph)
	var pen := Vector2(x, baseline)
	for glyph: int in glyph_ids:
		var advance := ts.font_get_glyph_advance(font_rid,
				GLYPH_ATLAS_SIZE, glyph).x * scale
		var gsize := ts.font_get_glyph_size(font_rid, size_key,
				glyph) * scale
		if gsize.x > 0.0 and gsize.y > 0.0:
			var tex := ts.font_get_glyph_texture_rid(font_rid,
					size_key, glyph)
			var tex_size := ts.font_get_glyph_texture_size(
					font_rid, size_key, glyph)
			if tex.is_valid() and tex_size.x > 0.0:
				if not glyphs.has(tex):
					glyphs[tex] = _new_batch()
				var top_left := pen + ts.font_get_glyph_offset(
						font_rid, size_key, glyph) * scale
				var uv := ts.font_get_glyph_uv_rect(font_rid,
						size_key, glyph)
				_batch_quad(glyphs[tex],
						Rect2(top_left, gsize),
						Rect2(uv.position / tex_size,
								uv.size / tex_size), colour)
		pen.x += advance
