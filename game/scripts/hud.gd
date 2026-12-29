class_name Hud
extends CanvasLayer
## Elyra candidate portrait (single asset, HP state via frame tint +
## label — legacy elyra_portrait_* expressions are inconsistent and
## must not be mixed in, per data/portraits.json), HP bar (+ damage
## ghost), cooldown bars (ATK / DASH / Dawnbrand), crystal form,
## objective, centre message, volume panel, debug overlay.
## Surfaces are ink/gold UI-kit textures via UiKit (D14; candidate kit,
## independent QC pending); no plain flat plate remains.
## Built from Controls in code so the scene file stays tiny.
##
## Layout: one full-rect Control root under this CanvasLayer; every
## element is positioned from the display safe area (punch-hole / notch
## insets converted to viewport units) and recomputed on viewport resize,
## never from hard-coded screen corners. Critical HUD sits inside the
## safe area on a dark scrim plate so text keeps contrast over bright
## and dark scenes alike (ui-systems-specs readability floor).
##
## Event-driven where a signal exists: HP (Elyra.health_changed + initial
## push on bind), form (Elyra.form_changed), message expiry (Timer
## timeout), volume sliders (value_changed). Cooldowns are the exception:
## Elyra exposes cooldown timers but no cooldown_changed signal, so while
## an Elyra is bound _process refreshes the bars and only touches label
## text/modulate when the displayed value actually changes; ready is
## announced as "✓ READY" text + a gold flash, never colour alone. Low HP
## is colour pulse + "⚠ LOW" text + numeric HP. Integrator follow-up:
## a cooldown_changed signal on Elyra would let this drop _process too.
##
## Integrator API: bind(elyra), set_objective(text), show_message(text),
## set_form("dual_blades"), set_cooldowns({&"attack": 0.5, ...}) as a
## manual override when no Elyra is bound, toggle_debug(),
## toggle_volume_panel(), set_volume(&"Music", 0.8), volume(&"Music"),
## portrait_state() -> &"neutral"/&"low"/&"critical".
## Volume hooks call an AudioManager node/autoload if one exists
## (set_volume(bus, linear) / set_<bus>_volume(linear) /
## set_bus_volume(bus, linear), all guarded by has_method); with no
## AudioManager they fall back to the matching AudioServer bus, squared
## for perceptual mapping (ui-systems-specs). AudioWiring joins the audio_manager group;
## AudioServer fallback remains for standalone HUD.
## Volume panel persists to user://settings.cfg, section
## "settings", keys volume_<bus> -- the SAME keys PauseSettingsPanel
## owns, so both panels read/write one truth and neither clobbers
## the other (load-modify-save). Persisted value wins at build;
## every set_volume (slider or integrator) writes through.

signal volume_changed(bus: StringName, linear: float)
signal journal_toggled(open: bool) ## Main locks input while open.

const FORM_NAMES := {
	"dual_blades": "Dual Blades · Radiance", "sword": "Sword · Ember",
	"scythe": "Scythe · Void",
}
const FORM_IDS: Array[String] = ["dual_blades", "sword", "scythe"]
const COOLDOWN_ROWS: Array = [
	[&"attack", "ATK", Color(0.72, 0.50, 1.0)],
	[&"dash", "DASH", Color(0.35, 0.85, 0.90)],
	[&"skill_dawnbrand", "Dawnbrand", Color(1.0, 0.78, 0.25)],
]
const VOLUME_BUSES: Array[StringName] = [&"Master", &"Music", &"SFX",
	&"UI", &"Ambience"] ## 14 §5.2: every named bus gets a slider
const SETTINGS_PATH := "user://settings.cfg"
## Candidate portrait wired by integrator 2026-12-27 (was null after the
## art reset, leaving an empty black box in Main). Candidate, not final:
## independent QC owed. Single asset; HP state is frame tint + label.
const PORTRAIT_PATH := "res://assets/ui/portraits/portrait_elyra.png"
const PORTRAIT_TEXTURE: Texture2D = preload(PORTRAIT_PATH)
const PORTRAIT_SIZE := 96.0 ## display px; source is 256x256 candidate.
const PORTRAIT_GAP := 12.0
const LOW_FRACTION := 0.30 ## matches the existing "⚠ LOW" threshold.
const CRITICAL_FRACTION := 0.15
const PORTRAIT_FRAME_COLORS := {
	&"neutral": Color(1.0, 0.78, 0.28, 0.90),
	&"low": Color(1.0, 0.55, 0.15, 0.95),
	&"critical": Color(1.0, 0.22, 0.18, 1.0),
}
const PORTRAIT_STATE_LABELS := {
	&"neutral": "Elyra", &"low": "⚠ LOW", &"critical": "✕ CRITICAL",
}
const MIN_TARGET_DP := 64.0 ## ui-systems-specs: touch targets 64-84dp.

var _elyra: Elyra = null
var _root: Control
var _plate: Panel
var _portrait_frame: Panel
var _portrait: TextureRect
var _portrait_label: Label
var _portrait_state: StringName = &"neutral"
var _hp_bar: ProgressBar
var _hp_ghost: ProgressBar
var _hp_fill: StyleBoxTexture
var _hp_label: Label
var _form_label: Label
var _objective_label: Label
var _message_label: Label
var _debug_label: Label
var _volume_button: Button
var _journal_button: Button
var _journal_panel: PanelContainer
var _journal_label: Label
var _journal_provider: Callable ## () -> Dictionary (JournalCodex.entries)
var journal_open := false
var settings_path := SETTINGS_PATH ## overridable for tests
var _volume_panel: PanelContainer
var _volume_sliders: Dictionary = {} ## bus -> HSlider
var _volume_values: Dictionary = {} ## bus -> linear 0..1 (UI value)
var _message_timer: Timer
var _cd_bars: Dictionary = {} ## action -> ProgressBar
var _cd_labels: Dictionary = {} ## action -> Label
var _cd_override: Dictionary = {} ## action -> fraction 0..1 (manual mode)
var _cd_prev: Dictionary = {} ## action -> last fraction (ready-pop edge)
var _cd_flash: Dictionary = {} ## action -> seconds of ready flash left
var _hp_fraction := 1.0
var _ghost_fraction := 1.0
var _pulse := 0.0
var debug_visible := false


func _ready() -> void:
	layer = 10
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_root)

	_plate = Panel.new()
	_plate.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_plate.add_theme_stylebox_override("panel", UiKit.panel_style(&"hud", 0.0))
	_root.add_child(_plate)

	_portrait_frame = Panel.new()
	_portrait_frame.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_portrait_frame.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"portrait", 0.0))
	_root.add_child(_portrait_frame)
	_portrait = TextureRect.new()
	_portrait.texture = PORTRAIT_TEXTURE
	_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	_portrait.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_root.add_child(_portrait)
	_portrait_label = _make_label(16, Color(1.0, 0.88, 0.55))
	_portrait_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_portrait_label.text = PORTRAIT_STATE_LABELS[&"neutral"]

	_hp_ghost = _make_bar(&"ghost")
	_hp_bar = _make_bar(&"hp")
	_hp_fill = _hp_bar.get_theme_stylebox("fill") as StyleBoxTexture
	_hp_label = _make_label(20, Color.WHITE)
	_form_label = _make_label(20, Color(1.0, 0.85, 0.45))
	_form_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	set_form("dual_blades")
	for row: Array in COOLDOWN_ROWS:
		var action: StringName = row[0]
		_cd_labels[action] = _make_label(17, Color(0.90, 0.88, 1.0))
		# Dawnbrand reads gold (ult fill); ATK/DASH tint the pale
		# energy fill. Red stays danger-only, per kit palette law.
		_cd_bars[action] = _make_bar(&"ult") if action == &"skill_dawnbrand" \
			else _make_bar(&"energy", row[2])
		_cd_prev[action] = 1.0
	_objective_label = _make_label(19, Color(1.0, 0.88, 0.55))
	_objective_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_message_label = _make_label(26, Color.WHITE)
	_message_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_message_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_debug_label = _make_label(17, Color(0.55, 1.0, 0.7))
	_debug_label.visible = false

	_message_timer = Timer.new()
	_message_timer.one_shot = true
	_message_timer.timeout.connect(func() -> void: _message_label.text = "")
	add_child(_message_timer)

	_build_volume_ui()
	_build_journal_ui()
	set_objective("Objective: cleanse the corrupted remnant")
	_refresh_cooldowns()
	var vp := get_viewport() # idempotent _ready (see dialogue.gd)
	if vp != null and not vp.size_changed.is_connected(_layout):
		vp.size_changed.connect(_layout)
	_layout()
	_update_process_state()


# ---------------------------------------------------------------- layout

## Safe area in viewport units. Pure/static so QA can check phone
## profiles headless. Empty/degenerate OS rects (headless, mid-rotation)
## fall back to the full view rather than collapsing the HUD.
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


func _safe_rect() -> Rect2:
	return safe_rect_units(get_viewport().get_visible_rect().size,
		Vector2(DisplayServer.window_get_size()),
		DisplayServer.get_display_safe_area())


## Viewport units for a dp length; same formula as TouchControls.dp_units.
func _dp_units(dp: float) -> float:
	var dpi := float(DisplayServer.screen_get_dpi())
	if dpi <= 0.0:
		dpi = 160.0
	var window_px := Vector2(DisplayServer.window_get_size())
	var view := get_viewport().get_visible_rect().size
	var scale := window_px.y / maxf(view.y, 1.0) if window_px.y >= 200.0 else 1.0
	return dp * (dpi / 160.0) / maxf(scale, 0.01)


## HP fraction -> portrait state. Pure/static for Autowork.
static func portrait_state_for(fraction: float) -> StringName:
	var f := clampf(fraction, 0.0, 1.0)
	if f <= CRITICAL_FRACTION:
		return &"critical"
	if f <= LOW_FRACTION:
		return &"low"
	return &"neutral"


## Plate geometry for a safe rect. Pure/static for Autowork: portrait
## column sits left of the HP/cooldown column, objective spans the full
## plate width below both, so nothing overlaps. On very narrow safe
## areas the portrait shrinks, then hides, rather than squeezing the
## cooldown bars or pushing the plate outside the safe area.
static func plate_layout(safe: Rect2) -> Dictionary:
	var plate_w := minf(540.0 + PORTRAIT_SIZE + PORTRAIT_GAP,
		maxf(safe.size.x - 24.0, 200.0))
	var plate := Rect2(safe.position + Vector2(12.0, 12.0),
		Vector2(plate_w, 212.0))
	var portrait_size := PORTRAIT_SIZE
	if plate_w < 520.0:
		portrait_size = 64.0
	if plate_w < 400.0:
		portrait_size = 0.0
	var portrait := Rect2(plate.position + Vector2(16.0, 16.0),
		Vector2(portrait_size, portrait_size))
	var content_x := plate.position.x + 20.0
	if portrait_size > 0.0:
		content_x = portrait.end.x + PORTRAIT_GAP
	var content_w := plate.end.x - 20.0 - content_x
	var objective := Rect2(
		Vector2(plate.position.x + 20.0, plate.position.y + 164.0),
		Vector2(plate_w - 40.0, 44.0))
	return {"plate": plate, "portrait": portrait,
		"content_x": content_x, "content_w": content_w,
		"objective": objective}


## Top-right controls geometry. Pure/static for Autowork overlap
## proofs: JOURNAL/VOL sit right of the HUD plate, or below it when
## the safe area is too narrow for both; journal/volume panels hang
## below the buttons and never cover the plate (the old centred
## journal hid the objective + cooldowns). All rects stay in safe.
static func top_controls_layout(safe: Rect2, target: float,
		gap: float = 12.0) -> Dictionary:
	var plate: Rect2 = plate_layout(safe)["plate"]
	var vol_size := Vector2(target + 32.0, target)
	var journal_size := Vector2(target + 80.0, target)
	var vol_x := safe.end.x - gap - vol_size.x
	var journal_x := vol_x - gap - journal_size.x
	var buttons_y := safe.position.y + 12.0
	if journal_x < plate.end.x + 12.0:
		buttons_y = plate.end.y + 12.0 # narrow: stack below the plate
	var buttons_bottom := buttons_y + target
	var journal_w := minf(620.0, safe.size.x - 24.0)
	var journal_pos := Vector2(safe.end.x - 12.0 - journal_w,
		buttons_bottom + 12.0)
	if journal_pos.x < plate.end.x + 12.0 \
			and journal_pos.y < plate.end.y + 12.0:
		journal_pos.y = plate.end.y + 12.0
	var journal_h := minf(580.0, safe.end.y - 12.0 - journal_pos.y)
	var volume_w := minf(340.0, safe.size.x - 24.0)
	var volume_pos := Vector2(safe.end.x - 12.0 - volume_w,
		buttons_bottom + 12.0)
	if volume_pos.x < plate.end.x + 12.0 \
			and volume_pos.y < plate.end.y + 12.0:
		volume_pos.y = plate.end.y + 12.0
	return {
		"journal_button": Rect2(Vector2(journal_x, buttons_y), journal_size),
		"volume_button": Rect2(Vector2(vol_x, buttons_y), vol_size),
		"journal_panel": Rect2(journal_pos,
			Vector2(journal_w, maxf(journal_h, 120.0))),
		"volume_panel_pos": volume_pos, "volume_panel_w": volume_w,
	}


## Estimated volume-panel rect (height from row count) for a safe rect.
## Pure/static so QA can prove the Ambience row still fits on screen.
static func volume_panel_rect(safe: Rect2, target: float,
		row_h: float = 68.0) -> Rect2:
	var height := 16.0 * 2.0 + 28.0 + 4.0 \
		+ float(VOLUME_BUSES.size()) * row_h
	var geo := top_controls_layout(safe, target)
	return Rect2(geo["volume_panel_pos"],
		Vector2(float(geo["volume_panel_w"]), height))


func _layout() -> void:
	if _root == null:
		return
	var safe := _safe_rect()
	var geo := plate_layout(safe)
	var plate: Rect2 = geo["plate"]
	var plate_w := plate.size.x
	var plate_pos := plate.position
	_plate.position = plate_pos
	_plate.size = plate.size
	var portrait: Rect2 = geo["portrait"]
	var show_portrait := portrait.size.x > 0.0
	_portrait_frame.visible = show_portrait
	_portrait.visible = show_portrait
	_portrait_label.visible = show_portrait
	if show_portrait:
		_portrait_frame.position = portrait.position
		_portrait_frame.size = portrait.size
		_portrait.position = portrait.position + Vector2(3.0, 3.0)
		_portrait.size = portrait.size - Vector2(6.0, 6.0)
		_portrait_label.position = Vector2(
			portrait.position.x - 8.0, portrait.end.y + 4.0)
		_portrait_label.size = Vector2(portrait.size.x + 16.0, 24.0)
	var inner_x: float = geo["content_x"]
	var inner_w: float = geo["content_w"]
	_hp_ghost.position = Vector2(inner_x, plate_pos.y + 16.0)
	_hp_ghost.size = Vector2(inner_w, 28.0)
	_hp_bar.position = _hp_ghost.position
	_hp_bar.size = _hp_ghost.size
	_hp_label.position = Vector2(inner_x, plate_pos.y + 48.0)
	_hp_label.size = Vector2(inner_w * 0.44, 28.0)
	_form_label.position = Vector2(inner_x + inner_w * 0.46, plate_pos.y + 48.0)
	_form_label.size = Vector2(inner_w * 0.54, 28.0)
	var y := plate_pos.y + 82.0
	for row: Array in COOLDOWN_ROWS:
		var action: StringName = row[0]
		var label := _cd_labels[action] as Label
		label.position = Vector2(inner_x, y - 2.0)
		label.size = Vector2(200.0, 24.0) ## "Dawnbrand 🔒 LOCKED" must fit
		var bar := _cd_bars[action] as ProgressBar
		bar.position = Vector2(inner_x + 208.0, y)
		# 20px tall: 14px squashed the kit bar 9-slice to a line.
		bar.size = Vector2(maxf(inner_w - 208.0, 60.0), 20.0)
		y += 27.0
	var objective: Rect2 = geo["objective"]
	_objective_label.position = objective.position
	_objective_label.size = objective.size
	_debug_label.position = Vector2(plate_pos.x, plate.end.y + 8.0)
	_debug_label.size = Vector2(plate_w, 52.0)
	# Centre message below the plate (and below debug when shown),
	# never over either.
	var msg_w := clampf(safe.size.x - 96.0, 200.0, 820.0)
	_message_label.position = Vector2(
		safe.position.x + (safe.size.x - msg_w) * 0.5,
		plate.end.y + (68.0 if debug_visible else 16.0))
	_message_label.size = Vector2(msg_w, 72.0)
	# JOURNAL/VOL + panels: top-right inside the safe area, clear of
	# the plate and of the touch button arc (bottom-right).
	var target := maxf(72.0, _dp_units(MIN_TARGET_DP))
	# >=8dp between top targets; 12 units is ~7.3dp on POCO.
	var top := top_controls_layout(safe, target,
		maxf(12.0, _dp_units(8.0)))
	# Font floors in dp (fixed 16-20 units = 9.7-12dp on POCO).
	_portrait_label.add_theme_font_size_override("font_size",
		int(ceil(maxf(16.0, _dp_units(12.0)))))
	_hp_label.add_theme_font_size_override("font_size",
		int(ceil(maxf(20.0, _dp_units(13.0)))))
	_form_label.add_theme_font_size_override("font_size",
		int(ceil(maxf(20.0, _dp_units(13.0)))))
	_objective_label.add_theme_font_size_override("font_size",
		int(ceil(maxf(19.0, _dp_units(13.0)))))
	_message_label.add_theme_font_size_override("font_size",
		int(ceil(maxf(26.0, _dp_units(15.0)))))
	_journal_button.add_theme_font_size_override("font_size",
		int(ceil(maxf(20.0, _dp_units(14.0)))))
	_volume_button.add_theme_font_size_override("font_size",
		int(ceil(maxf(20.0, _dp_units(14.0)))))
	for action: StringName in _cd_labels:
		(_cd_labels[action] as Label).add_theme_font_size_override(
			"font_size", int(ceil(maxf(17.0, _dp_units(12.0)))))
	var vol_btn: Rect2 = top["volume_button"]
	_volume_button.position = vol_btn.position
	_volume_button.size = vol_btn.size
	_volume_panel.size = Vector2(float(top["volume_panel_w"]), 0.0)
	_volume_panel.position = top["volume_panel_pos"]
	var journal_btn: Rect2 = top["journal_button"]
	_journal_button.position = journal_btn.position
	_journal_button.size = journal_btn.size
	var journal_rect: Rect2 = top["journal_panel"]
	_journal_panel.position = journal_rect.position
	_journal_panel.size = journal_rect.size
	for bus: StringName in _volume_sliders:
		(_volume_sliders[bus] as HSlider).custom_minimum_size.y = \
			_dp_units(MIN_TARGET_DP) ## 64dp floor, no discount


# -------------------------------------------------------------- public API

func bind(elyra: Elyra) -> void:
	if _hp_bar == null:
		bind.call_deferred(elyra)
		return
	if _elyra != null:
		if _elyra.health_changed.is_connected(_on_health_changed):
			_elyra.health_changed.disconnect(_on_health_changed)
		if _elyra.form_changed.is_connected(_on_form_changed):
			_elyra.form_changed.disconnect(_on_form_changed)
	_elyra = elyra
	if elyra != null:
		elyra.health_changed.connect(_on_health_changed)
		elyra.form_changed.connect(_on_form_changed)
		_on_health_changed(elyra.hp, Elyra.MAX_HP) # initial push; events don't replay
		_refresh_cooldowns()
	_update_process_state()


func set_objective(text: String) -> void:
	if _objective_label == null:
		set_objective.call_deferred(text)
		return
	_objective_label.text = text if text.begins_with("◆") else "◆ " + text


func set_form(form: String) -> void:
	if _form_label == null:
		set_form.call_deferred(form)
		return
	_form_label.text = "◆ " + String(FORM_NAMES.get(form, form))


func show_message(text: String, seconds: float = 3.0) -> void:
	if _message_label == null:
		show_message.call_deferred(text, seconds)
		return
	_message_label.text = text
	_message_timer.start(maxf(seconds, 0.1))


## Manual cooldown fractions (0 = just used, 1 = ready) for when the HUD
## is driven without a bound Elyra. Cleared by bind().
func set_cooldowns(fractions: Dictionary) -> void:
	_cd_override = fractions.duplicate()
	if _cd_bars.is_empty():
		set_cooldowns.call_deferred(fractions)
		return
	_refresh_cooldowns()


## Current portrait HP state: &"neutral" / &"low" / &"critical".
func portrait_state() -> StringName:
	return _portrait_state


func toggle_debug() -> void:
	debug_visible = not debug_visible
	if _debug_label != null:
		_debug_label.visible = debug_visible
	_layout() # message moves below/above the debug block
	_update_process_state()


# ------------------------------------------------------- journal / codex

## Integrator hook: provider returns JournalCodex.entries(state, side).
## The HUD renders text only; unlock truth stays in SaveGame.
func bind_journal(provider: Callable) -> void:
	_journal_provider = provider
	refresh_journal()


func _build_journal_ui() -> void:
	_journal_button = Button.new()
	_journal_button.text = "JOURNAL"
	_journal_button.add_theme_font_size_override("font_size", 20)
	UiKit.style_button(_journal_button)
	_journal_button.pressed.connect(toggle_journal)
	_root.add_child(_journal_button)
	_journal_panel = PanelContainer.new()
	# Parchment journal panel: dark ink text, no white-on-paper.
	_journal_panel.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"journal", 28.0))
	_journal_panel.visible = false
	_root.add_child(_journal_panel)
	var scroll := ScrollContainer.new()
	_journal_panel.add_child(scroll)
	_journal_label = _make_label(19, UiKit.INK, false)
	_journal_label.add_theme_constant_override("outline_size", 0)
	_journal_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_journal_label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.add_child(_journal_label)


func toggle_journal() -> void:
	set_journal_open(not journal_open)


func set_journal_open(open: bool) -> void:
	journal_open = open
	if _journal_panel != null:
		_journal_panel.visible = open
	if open:
		refresh_journal()
	journal_toggled.emit(open)


## Re-render from the provider (call after unlocks/dialogue finish).
func refresh_journal() -> void:
	if _journal_label == null or not _journal_provider.is_valid():
		return
	var data: Variant = _journal_provider.call()
	if typeof(data) == TYPE_DICTIONARY:
		_journal_label.text = JournalCodex.render_text(data)


## Screen rects TouchControls must not treat as joystick/buttons
## (a tap on VOL/JOURNAL must never start the stick, left-handed too).
func ui_excluded_rects() -> Array[Rect2]:
	var rects: Array[Rect2] = []
	for button: Button in [_volume_button, _journal_button]:
		if button != null:
			rects.append(Rect2(button.position, button.size))
	if journal_open and _journal_panel != null:
		rects.append(Rect2(_journal_panel.position, _journal_panel.size))
	return rects


## Cooldown ready truth: full fraction, no time left, not locked.
## Pure/static so dash-lock HUD state is Autowork-testable.
static func cooldown_ready(fraction: float, left: float, locked: bool) -> bool:
	return not locked and fraction >= 1.0 and left <= 0.0


# ------------------------------------------------------------------ volume

func _build_volume_ui() -> void:
	_volume_button = Button.new()
	_volume_button.text = "VOL"
	_volume_button.add_theme_font_size_override("font_size", 20)
	UiKit.style_button(_volume_button)
	_volume_button.pressed.connect(toggle_volume_panel)
	_root.add_child(_volume_button)

	_volume_panel = PanelContainer.new()
	_volume_panel.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"settings", 24.0))
	_volume_panel.visible = false
	_root.add_child(_volume_panel)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 4)
	_volume_panel.add_child(vbox)
	var title := _make_label(20, Color(1.0, 0.85, 0.45), false)
	title.text = "Volume"
	vbox.add_child(title)
	for bus: StringName in VOLUME_BUSES:
		var row := HBoxContainer.new()
		row.add_theme_constant_override("separation", 10)
		vbox.add_child(row)
		var label := _make_label(18, Color.WHITE, false)
		label.text = String(bus)
		label.custom_minimum_size.x = 96.0
		row.add_child(label)
		var slider := HSlider.new()
		UiKit.style_slider(slider)
		slider.min_value = 0.0
		slider.max_value = 1.0
		slider.step = 0.01
		slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		_volume_values[bus] = _initial_volume(bus)
		slider.set_value_no_signal(float(_volume_values[bus]))
		slider.value_changed.connect(
			func(value: float) -> void: set_volume(bus, value))
		row.add_child(slider)
		_volume_sliders[bus] = slider
	# Persisted values must reach the bus/manager, not only the
	# slider (standalone HUD has no pause panel applying them).
	for bus: StringName in VOLUME_BUSES:
		if _persisted_volume(bus) >= 0.0:
			set_volume(bus, float(_volume_values[bus]))


func toggle_volume_panel() -> void:
	if _volume_panel != null:
		_volume_panel.visible = not _volume_panel.visible


func volume(bus: StringName) -> float:
	return float(_volume_values.get(bus, 1.0))


## Set one bus from UI/integrator. Guarded AudioManager call first,
## AudioServer fallback second; never errors when neither bus exists.
func set_volume(bus: StringName, linear: float) -> void:
	var value := clampf(linear, 0.0, 1.0)
	_volume_values[bus] = value
	_persist_volume(bus, value)
	if _volume_sliders.has(bus):
		(_volume_sliders[bus] as HSlider).set_value_no_signal(value)
	var manager := _audio_manager()
	if manager != null:
		if manager.has_method("set_volume"):
			manager.call("set_volume", bus, value)
			volume_changed.emit(bus, value)
			return
		var named := "set_%s_volume" % String(bus).to_lower()
		if manager.has_method(named):
			manager.call(named, value)
			volume_changed.emit(bus, value)
			return
		if manager.has_method("set_bus_volume"):
			manager.call("set_bus_volume", bus, value)
			volume_changed.emit(bus, value)
			return
	var index := AudioServer.get_bus_index(bus)
	if index >= 0:
		# Perceptual mapping: square the 0..1 UI value before dB.
		# Slider 1.0 = audit bus gain (Ambience -5 dB), matching
		# AudioWiring.set_volume; the old fallback stomped it to 0.
		AudioServer.set_bus_mute(index, value <= 0.001)
		if value > 0.001:
			AudioServer.set_bus_volume_db(index,
				linear_to_db(value * value)
				+ float(AudioWiring.BUS_GAIN_DB.get(String(bus), 0.0)))
	volume_changed.emit(bus, value)


func _initial_volume(bus: StringName) -> float:
	var persisted := _persisted_volume(bus)
	if persisted >= 0.0:
		return persisted
	var manager := _audio_manager()
	if manager != null and manager.has_method("get_volume"):
		return clampf(float(manager.call("get_volume", bus)), 0.0, 1.0)
	var index := AudioServer.get_bus_index(bus)
	if index < 0 or AudioServer.is_bus_mute(index):
		return 1.0 if index < 0 else 0.0
	# Relative to audit bus gain, so Ambience at -5 dB reads 1.0.
	var relative_db := AudioServer.get_bus_volume_db(index) \
		- float(AudioWiring.BUS_GAIN_DB.get(String(bus), 0.0))
	return clampf(sqrt(db_to_linear(relative_db)), 0.0, 1.0)


static func volume_setting_key(bus: StringName) -> String:
	return "volume_" + String(bus).to_lower()


## Persisted linear volume, or -1 when settings.cfg has no key.
func _persisted_volume(bus: StringName) -> float:
	var config := ConfigFile.new()
	if config.load(settings_path) != OK:
		return -1.0
	var key := volume_setting_key(bus)
	if not config.has_section_key("settings", key):
		return -1.0
	return clampf(float(config.get_value("settings", key, 1.0)),
		0.0, 1.0)


## Load-modify-save: other settings keys (pause panel) survive.
func _persist_volume(bus: StringName, value: float) -> void:
	var config := ConfigFile.new()
	config.load(settings_path) # missing file: fresh config is fine
	config.set_value("settings", volume_setting_key(bus), value)
	config.save(settings_path)


func _audio_manager() -> Node:
	if not is_inside_tree():
		return null
	var node := get_tree().root.get_node_or_null("AudioManager")
	if node == null:
		node = get_tree().get_first_node_in_group("audio_manager")
	return node


# ----------------------------------------------------------------- updates

func _update_process_state() -> void:
	# _process only runs for bound-cooldown refresh, low-HP pulse, the
	# damage ghost, ready flashes, or the debug overlay.
	set_process(_elyra != null or debug_visible
		or (_hp_fraction <= 0.30 and _hp_fraction > 0.0)
		or not is_equal_approx(_ghost_fraction, _hp_fraction)
		or not _cd_flash.is_empty())


func _process(delta: float) -> void:
	if _hp_fraction <= 0.30 and _hp_fraction > 0.0:
		_pulse += delta * 6.0
		# Red danger fill (boss-fill texture) pulses in brightness.
		var glow := 0.65 + 0.35 * (0.5 + 0.5 * sin(_pulse))
		_hp_fill.modulate_color = Color(glow, glow, glow)
	if not is_equal_approx(_ghost_fraction, _hp_fraction):
		# Ghost drains toward real HP so recent loss stays readable.
		_ghost_fraction = move_toward(_ghost_fraction, _hp_fraction,
			delta * 0.35)
		_hp_ghost.value = _ghost_fraction
	if not _cd_flash.is_empty():
		for action: StringName in _cd_flash.keys():
			_cd_flash[action] = float(_cd_flash[action]) - delta
			if float(_cd_flash[action]) <= 0.0:
				_cd_flash.erase(action)
				(_cd_labels[action] as Label).modulate = Color.WHITE
	if _elyra != null:
		_refresh_cooldowns()
		if debug_visible:
			var fps := Engine.get_frames_per_second()
			_debug_label.text = "FPS %d  frame %.2f ms  physics tick %d (60 Hz)\nElyra pos %s  facing %d/16  HP %.0f  i-frames %.2fs" % [
				fps, 1000.0 / maxf(float(fps), 1.0), Engine.get_physics_frames(),
				str(_elyra.position.round()), _elyra.facing_index, _elyra.hp, _elyra.iframe_left,
			]
	_update_process_state()


func _refresh_cooldowns() -> void:
	for row: Array in COOLDOWN_ROWS:
		var action: StringName = row[0]
		var fraction := 1.0
		var left := 0.0
		if _elyra != null:
			fraction = clampf(_elyra.cooldown_fraction(action), 0.0, 1.0)
			left = _cooldown_left(action)
		elif _cd_override.has(action):
			fraction = clampf(float(_cd_override[action]), 0.0, 1.0)
		var bar := _cd_bars[action] as ProgressBar
		if not is_equal_approx(float(bar.value), fraction):
			bar.value = fraction
		var label := _cd_labels[action] as Label
		# Dawnbrand is locked until sanctuary resonance (canon Ch.1):
		# never show READY for a skill Elyra cannot use yet.
		var locked := action == &"skill_dawnbrand" and _elyra != null \
			and not _elyra.forms.is_skill_unlocked(0, 0)
		if locked:
			fraction = 0.0
			bar.value = 0.0
		var ready := cooldown_ready(fraction, left, locked)
		var text := "%s %s" % [row[1],
			"🔒 LOCKED" if locked else
			"✓ READY" if ready else "%.1fs" % maxf(left, 0.0)]
		if label.text != text:
			label.text = text
		# Ready pop: gold flash on the not-ready -> ready edge only.
		if ready and float(_cd_prev.get(action, 1.0)) < 1.0:
			_cd_flash[action] = 0.4
			label.modulate = Color(1.0, 0.85, 0.35)
			_update_process_state()
		elif not _cd_flash.has(action):
			label.modulate = Color.WHITE if ready else Color(0.65, 0.63, 0.75)
		_cd_prev[action] = fraction


func _cooldown_left(action: StringName) -> float:
	match action:
		&"attack":
			return _elyra.attack_cooldown_left
		&"dash":
			return _elyra.dash_cooldown_left
		&"skill_dawnbrand":
			return _elyra.skill_cooldown_left
	return 0.0


func _on_health_changed(current: float, maximum: float) -> void:
	_hp_bar.max_value = maximum
	_hp_bar.value = current
	_hp_ghost.max_value = 1.0
	_hp_fraction = clampf(current / maxf(maximum, 1.0), 0.0, 1.0)
	if _hp_fraction > _ghost_fraction:
		_ghost_fraction = _hp_fraction # healing snaps the ghost up at once
		_hp_ghost.value = _ghost_fraction
	var suffix := ""
	if _hp_fraction <= 0.0:
		suffix = "  ✕ DOWN"
	elif _hp_fraction <= 0.30:
		suffix = "  ⚠ LOW"
	_hp_label.text = "Elyra  HP %.0f / %.0f%s" % [current, maximum, suffix]
	_update_portrait_state()
	# Kit HP fill is green; red is danger-only, so low/down swaps to
	# the red boss-fill texture instead of tinting green muddy.
	var want_low := _hp_fraction <= 0.30
	var want_path: String = UiKit.BAR_PATHS[&"hp_low"][1] if want_low \
		else UiKit.BAR_PATHS[&"hp"][1]
	if _hp_fill.texture == null \
			or _hp_fill.texture.resource_path != UiKit.UI + want_path:
		_hp_fill.texture = load(UiKit.UI + want_path) as Texture2D
	_hp_fill.modulate_color = Color(0.45, 0.45, 0.45) \
		if _hp_fraction <= 0.0 else Color.WHITE
	_update_process_state()


## Single candidate portrait; HP state is frame tint + text label,
## never colour alone and never a swapped legacy expression.
func _update_portrait_state() -> void:
	var state := portrait_state_for(_hp_fraction)
	if state == _portrait_state and _portrait_label != null \
			and _portrait_label.text != "":
		return
	_portrait_state = state
	if _portrait_frame != null:
		# Kit frame tinted by HP state; label carries the same state
		# in text, never colour alone.
		_portrait_frame.modulate = Color.WHITE if state == &"neutral" \
			else PORTRAIT_FRAME_COLORS[state]
	if _portrait_label != null:
		_portrait_label.text = PORTRAIT_STATE_LABELS[state]
		_portrait_label.add_theme_color_override("font_color",
			PORTRAIT_FRAME_COLORS[state])


func _on_form_changed(form: int) -> void:
	if form >= 0 and form < FORM_IDS.size():
		set_form(FORM_IDS[form])


# ------------------------------------------------------------------ makers

func _make_label(font_size: int, color: Color,
		add_to_root: bool = true) -> Label:
	var label := Label.new()
	label.add_theme_font_size_override("font_size", font_size)
	label.add_theme_color_override("font_color", color)
	label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.95))
	label.add_theme_constant_override("outline_size", 6)
	label.add_theme_color_override("font_shadow_color", Color(0.0, 0.0, 0.0, 0.9))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	if add_to_root:
		_root.add_child(label)
	return label


func _make_bar(kind: StringName, tint: Color = Color.WHITE) -> ProgressBar:
	var bar := ProgressBar.new()
	bar.min_value = 0.0
	bar.max_value = 1.0
	bar.value = 1.0
	bar.show_percentage = false
	bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	UiKit.style_bar(bar, kind, tint)
	_root.add_child(bar)
	return bar
