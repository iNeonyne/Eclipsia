class_name PortraitDialogueOverlay
extends CanvasLayer
## Candidate portrait / nameplate slot supplementing DialogueBox.
## Binds to DialogueBox.line_shown / dialogue_finished (duck-typed, no
## edit to scripts/dialogue.gd). Text only, no voice.
##
## Modes:
## - Default (nameplate_only = false): candidate portrait + nameplate
##   for speakers with art (Elyra/Nia/Maren); nameplate-only for known
##   speakers without art (Alba/Repairer/Trader — never a substitute
##   face); hidden for stage/choice/empty/unknown speakers.
## - nameplate_only = true (integration mode): DialogueBox owns the
##   internal portrait slot, so this overlay is ONLY the nameplate
##   supplement for Alba/Repairer/Trader and hides for
##   Elyra/Nia/Maren/stage/choice — no double portrait.
##
## Layout is safe-area aware and responsive (see layout_rect): the
## frame stays inside the display safe area and shrinks on small
## screens instead of using fixed offsets. Candidate, not final;
## device visual/touch proof NOT RUN.

const Catalog := preload("res://scripts/ui/cast_catalog.gd")

## Legacy fixed recommendation at the 1280x720 design size. Prefer
## recommended_panel_left(view, safe, has_portrait) for real screens.
const RECOMMENDED_PANEL_LEFT := 264.0
const PORTRAIT_PX := 192.0 ## 464px candidate art, nearest-filtered slot
const NAMEPLATE_HEIGHT := 48.0
const BOTTOM_MARGIN := 36.0 ## matches DialogueBox panel bottom offset
const HIDDEN_SPEAKERS: Array[String] = ["", "stage", "choice"]

## Integration flag: true = nameplate supplement only (see header).
var nameplate_only := false:
	set(value):
		nameplate_only = value
		_refresh()

var _frame: PanelContainer
var _texture: TextureRect
var _name_label: Label
var _current_speaker := ""
var _mode := "hidden" ## "hidden" | "portrait" | "nameplate"


func _ready() -> void:
	layer = 31 ## above DialogueBox (30), below nothing interactive
	_build()
	hide_portrait()
	var viewport := get_viewport()
	if viewport != null and not viewport.size_changed.is_connected(_layout):
		viewport.size_changed.connect(_layout)


func _build() -> void:
	if _frame != null:
		return
	_frame = PanelContainer.new()
	_frame.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
	var box := StyleBoxFlat.new()
	box.bg_color = Color(0.05, 0.04, 0.10, 0.92)
	box.border_color = Color(1.0, 0.78, 0.28)
	box.set_border_width_all(2)
	box.set_corner_radius_all(10)
	box.set_content_margin_all(8.0)
	_frame.add_theme_stylebox_override("panel", box)
	_frame.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_frame)
	var vbox := VBoxContainer.new()
	vbox.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_frame.add_child(vbox)
	_texture = TextureRect.new()
	_texture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_texture.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_texture.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_texture.mouse_filter = Control.MOUSE_FILTER_IGNORE
	vbox.add_child(_texture)
	_name_label = Label.new()
	_name_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_name_label.add_theme_font_size_override("font_size", 20)
	_name_label.add_theme_color_override("font_color", Color(1.0, 0.85, 0.45))
	_name_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	vbox.add_child(_name_label)
	_layout()


## Connect to a DialogueBox (or any node with the same signals).
func bind(dialogue: Node) -> void:
	if dialogue.has_signal("line_shown") \
			and not dialogue.is_connected("line_shown", _on_line_shown):
		dialogue.connect("line_shown", _on_line_shown)
	if dialogue.has_signal("dialogue_finished") \
			and not dialogue.is_connected("dialogue_finished",
				_on_dialogue_finished):
		dialogue.connect("dialogue_finished", _on_dialogue_finished)


func _on_line_shown(_line_id: String, speaker: String) -> void:
	show_speaker(speaker)


func _on_dialogue_finished(_sequence_id: String, _skipped: bool) -> void:
	hide_portrait()


## Pure mode decision, testable without a scene. Returns
## "portrait" | "nameplate" | "hidden".
static func mode_for(speaker: String, nameplate_only_mode: bool,
		has_portrait_art: bool) -> String:
	if speaker in HIDDEN_SPEAKERS:
		return "hidden"
	if not Catalog.SPEAKER_NAMES.has(speaker):
		return "hidden" ## unknown id: never leak it as a nameplate
	if String(Catalog.SPEAKER_NAMES[speaker]) == "":
		return "hidden"
	if has_portrait_art:
		## DialogueBox shows these portraits itself in supplement mode.
		return "hidden" if nameplate_only_mode else "portrait"
	return "nameplate"


## Returns true when the overlay is visible (portrait or nameplate).
func show_speaker(speaker: String) -> bool:
	_current_speaker = speaker
	_refresh()
	return is_showing()


func _refresh() -> void:
	if _current_speaker == "":
		_mode = "hidden"
		if _frame != null:
			_frame.visible = false
		return
	var tex := Catalog.load_portrait(_current_speaker)
	_mode = mode_for(_current_speaker, nameplate_only, tex != null)
	if _mode == "hidden":
		if _frame != null:
			_frame.visible = false
		return
	_build()
	_texture.texture = tex if _mode == "portrait" else null
	_texture.visible = _mode == "portrait"
	_name_label.text = Catalog.speaker_name(_current_speaker)
	_frame.visible = true
	_layout()


func hide_portrait() -> void:
	_current_speaker = ""
	_mode = "hidden"
	if _frame != null:
		_frame.visible = false


func is_showing() -> bool:
	return _frame != null and _frame.visible


func current_speaker() -> String:
	return _current_speaker


## "hidden" | "portrait" | "nameplate" for the current speaker.
func mode() -> String:
	return _mode


## Frame rect (viewport units) inside `safe` for a `view`-sized
## viewport. Pure/static for QA: safe insets are honoured, the
## portrait shrinks on small/short screens (never below a legible
## floor unless the safe area itself is smaller), and the nameplate
## is a short wide strip. Degenerate safe rects fall back to `view`.
static func layout_rect(view: Vector2, safe: Rect2,
		has_portrait: bool) -> Rect2:
	var full := Rect2(Vector2.ZERO, view)
	var area := safe.intersection(full)
	if area.size.x <= 100.0 or area.size.y <= 100.0:
		area = full
	var margin := clampf(area.size.x * 0.02, 8.0, 24.0)
	var bottom := area.position.y + area.size.y \
		- minf(BOTTOM_MARGIN, area.size.y * 0.1)
	var width: float
	var height: float
	if has_portrait:
		width = minf(PORTRAIT_PX, minf(area.size.x * 0.30,
			area.size.y * 0.42))
		width = maxf(width, minf(96.0, area.size.x - margin * 2.0))
		height = width + NAMEPLATE_HEIGHT
	else:
		width = clampf(area.size.x * 0.24, 144.0, 264.0)
		width = minf(width, area.size.x - margin * 2.0)
		height = NAMEPLATE_HEIGHT
	height = minf(height, area.size.y - margin)
	# Nameplate supplement sits ABOVE the DialogueBox panel
	# (220 high, 36 bottom margin) — never occluding text/choices.
	var top := bottom - height
	if not has_portrait:
		top = bottom - 220.0 - 8.0 - height
	return Rect2(area.position.x + margin, maxf(top, area.position.y + margin), width, height)


## Where the dialogue panel's left edge should sit (viewport units)
## so text never runs under this overlay on the current screen.
static func recommended_panel_left(view: Vector2, safe: Rect2,
		has_portrait: bool) -> float:
	var rect := layout_rect(view, safe, has_portrait)
	return rect.position.x + rect.size.x + 16.0


func _layout() -> void:
	if _frame == null:
		return
	var view := Vector2(1280.0, 720.0)
	var safe := Rect2(Vector2.ZERO, view)
	if is_inside_tree():
		view = get_viewport().get_visible_rect().size
		safe = TouchControls.safe_rect_units(view,
			Vector2(DisplayServer.window_get_size()),
			DisplayServer.get_display_safe_area())
	var rect := layout_rect(view, safe, _mode == "portrait")
	## Anchored bottom-left: offsets are relative to (0, view.y).
	_frame.offset_left = rect.position.x
	_frame.offset_top = rect.position.y - view.y
	_frame.offset_right = rect.position.x + rect.size.x
	_frame.offset_bottom = rect.position.y + rect.size.y - view.y
	if _texture != null:
		var side := maxf(rect.size.x - 16.0, 0.0)
		_texture.custom_minimum_size = Vector2(side, side)
	if _name_label != null:
		_name_label.add_theme_font_size_override("font_size",
			int(clampf(rect.size.x * 0.11, 14.0, 20.0)))
