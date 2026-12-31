class_name EclipsiaTheme
extends RefCounted
## Eclipsia UI theme tokens + skin (Lane 5 candidate, 2026-12-31).
## Greybox -> Theme -> skin: layout code stays plain Controls; this one
## Theme carries the candidate black-plate/gold family (113-sprite set,
## conditional PASS 2026-12-26; owner UI-family verdict still owed, so
## swapping the family later = replacing sprites/tokens here, not layout).
## Provisional EN only: Liberation Sans/Serif (SIL OFL 1.1, licence beside
## fonts). EN vs EN+AR is an owner lock still owed; AR would need a
## fallback font + RTL layout pass before skin lock. Purple is corruption
## only, never UI trim (QC-UI-AUDIO #3).

const PLATE := Color("#101422")
const PLATE2 := Color("#1c243a")
const GOLD := Color("#d9a441")
const GOLD_LIGHT := Color("#f5d68c")
const CRYSTAL := Color("#ffffff")
const CRYSTAL_SHADE := Color("#a8b8e8")
const TEXT := Color("#f4f1e6")
const TEXT_DIM := Color("#b9bdd0")
const SPRITES := "res://assets/ui/sprites/"
const FONTS := "res://assets/ui/fonts/"

static var _cache: Theme
static var _cache_scale := 0.0


static func _tex(name: String) -> Texture2D:
	var path := SPRITES + name + ".png"
	return load(path) if ResourceLoader.exists(path) else null


static func _plate(name: String, margin: float, content: float) -> StyleBox:
	var tex := _tex(name)
	if tex == null:  # greybox fallback: token-coloured flat plate
		var flat := StyleBoxFlat.new()
		flat.bg_color = Color(PLATE, 0.92)
		flat.border_color = GOLD
		flat.set_border_width_all(2)
		flat.set_corner_radius_all(8)
		flat.set_content_margin_all(content)
		return flat
	var sb := StyleBoxTexture.new()
	sb.texture = tex
	sb.texture_margin_left = margin
	sb.texture_margin_right = margin
	sb.texture_margin_top = margin * 0.6
	sb.texture_margin_bottom = margin * 0.6
	sb.set_content_margin_all(content)
	return sb


## text_scale: accessibility S/M/L = 0.9 / 1.0 / 1.2 (settings menu).
static func _flat(bg: Color, border: Color, content: float) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = bg
	sb.border_color = border
	sb.set_border_width_all(2)
	sb.set_corner_radius_all(8)
	sb.set_content_margin_all(content)
	return sb


static func build(text_scale := 1.0) -> Theme:
	if _cache != null and is_equal_approx(_cache_scale, text_scale):
		return _cache
	var t := Theme.new()
	var body: Font = load(FONTS + "LiberationSans-Regular.ttf")
	var bold: Font = load(FONTS + "LiberationSans-Bold.ttf")
	var serif: Font = load(FONTS + "LiberationSerif-Bold.ttf")
	t.default_font = body
	t.default_font_size = int(15.0 * text_scale)
	# Buttons: menu plate skin, gold focus ring, dim disabled (label stays).
	t.set_stylebox("normal", "Button", _flat(Color(PLATE, 0.92), GOLD, 8.0))
	t.set_stylebox("hover", "Button", _flat(Color(PLATE2, 0.95), GOLD_LIGHT, 8.0))
	t.set_stylebox("pressed", "Button", _flat(Color("#3a2c10", 0.95), GOLD_LIGHT, 8.0))
	t.set_stylebox("disabled", "Button", _flat(Color(PLATE, 0.7), TEXT_DIM, 8.0))
	var focus := StyleBoxFlat.new()
	focus.draw_center = false
	focus.border_color = GOLD_LIGHT
	focus.set_border_width_all(2)
	focus.set_corner_radius_all(8)
	t.set_stylebox("focus", "Button", focus)
	t.set_font("font", "Button", bold)
	t.set_font_size("font_size", "Button", int(15.0 * text_scale))
	t.set_color("font_color", "Button", TEXT)
	t.set_color("font_hover_color", "Button", GOLD_LIGHT)
	t.set_color("font_pressed_color", "Button", GOLD_LIGHT)
	t.set_color("font_disabled_color", "Button", TEXT_DIM)
	t.set_constant("h_separation", "Button", 8)
	# Labels / panels.
	t.set_font("font", "Label", body)
	t.set_font_size("font_size", "Label", int(15.0 * text_scale))
	t.set_color("font_color", "Label", TEXT)
	t.set_color("font_shadow_color", "Label", Color(0, 0, 0, 0.8))
	t.set_constant("shadow_offset_x", "Label", 1)
	t.set_constant("shadow_offset_y", "Label", 1)
	t.set_stylebox("panel", "PanelContainer", _plate("dialogue_plate", 20.0, 16.0))
	# Progress (updater / bars): navy track, gold fill.
	var track := StyleBoxFlat.new()
	track.bg_color = PLATE2
	track.border_color = GOLD
	track.set_border_width_all(1)
	track.set_corner_radius_all(4)
	var fill := StyleBoxFlat.new()
	fill.bg_color = GOLD
	fill.set_corner_radius_all(4)
	t.set_stylebox("background", "ProgressBar", track)
	t.set_stylebox("fill", "ProgressBar", fill)
	t.set_font("font", "ProgressBar", bold)
	t.set_color("font_color", "ProgressBar", TEXT)
	# Sliders (settings volumes): candidate track/knob sprites.
	t.set_stylebox("slider", "HSlider", _flat(PLATE2, GOLD, 3.0))
	t.set_stylebox("grabber_area", "HSlider", _flat(GOLD, GOLD, 3.0))
	t.set_stylebox("grabber_area_highlight", "HSlider", _flat(GOLD_LIGHT, GOLD_LIGHT, 3.0))
	var knob := _tex("slider_knob_small")
	if knob != null:
		t.set_icon("grabber", "HSlider", knob)
		t.set_icon("grabber_highlight", "HSlider", knob)
	# CheckBox (mute / toggles): candidate toggle sprites.
	var on := _tex("toggle_on_small")
	var off := _tex("toggle_off_small")
	if on != null and off != null:
		t.set_icon("checked", "CheckBox", on)
		t.set_icon("unchecked", "CheckBox", off)
	t.set_font("font", "CheckBox", body)
	t.set_color("font_color", "CheckBox", TEXT)
	t.set_meta("serif_font", serif)  # titles/name plates pull from here
	_cache = t
	_cache_scale = text_scale
	return t


## Apply at the top Control of each CanvasLayer (CanvasLayer subtrees do
## not inherit the window theme).
static func apply(root: Control, text_scale := 1.0) -> void:
	root.theme = build(text_scale)


## Dialogue balloon SKIN ONLY. Dialogue logic/merge core is Lane 2; the
## integration point is: Lane 2 owns lines/choices/signals, this function
## owns how the panel/name/body/chevron look. Safe to call once at build;
## choice Buttons created later inherit the root theme automatically.
static func skin_dialogue(panel: PanelContainer, name_label: Label,
		body_label: Label, text_scale := 1.0) -> void:
	panel.add_theme_stylebox_override("panel", _plate("dialogue_plate", 20.0, 16.0))
	panel.custom_minimum_size = Vector2(500, 148)
	if panel.position.y + 148.0 > 352.0:
		panel.position.y = 352.0 - 148.0
	panel.size = Vector2(maxf(panel.size.x, 500.0), 148.0)
	name_label.add_theme_stylebox_override("normal",
		_flat(Color(PLATE2, 0.95), GOLD, 6.0))
	name_label.add_theme_font_override("font",
		load(FONTS + "LiberationSerif-Bold.ttf"))
	name_label.add_theme_font_size_override("font_size", int(16.0 * text_scale))
	name_label.add_theme_color_override("font_color", GOLD_LIGHT)
	body_label.add_theme_font_size_override("font_size", int(16.0 * text_scale))
	body_label.add_theme_color_override("font_color", TEXT)
	var host := panel.get_parent()
	if host != null and host.get_node_or_null("AdvanceChevron") == null:
		# Not a panel child: PanelContainer would stretch it full-rect.
		var chev := TextureRect.new()
		chev.name = "AdvanceChevron"
		chev.texture = _tex("dialogue_advance_chevron")
		chev.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		chev.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
		chev.position = panel.position + panel.size - Vector2(38, 38)
		chev.size = Vector2(22, 22)
		chev.mouse_filter = Control.MOUSE_FILTER_IGNORE
		host.add_child(chev)
		panel.visibility_changed.connect(func() -> void:
			chev.visible = panel.visible)
		chev.visible = panel.visible


## Objective/status plate skin (labelled, never colour-alone).
static func skin_objective(label: Label) -> void:
	label.add_theme_stylebox_override("normal",
		_flat(Color(PLATE, 0.85), GOLD, 7.0))
	label.add_theme_color_override("font_color", TEXT)
