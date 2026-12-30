extends CanvasLayer
## Minimal custom dialogue balloon for Dialogue Manager 4.3.0 (scratch).
## Contract: start(resource, cue, extra_game_states) — called by
## DialogueManager.show_dialogue_balloon_scene(). Typewriter text,
## response buttons, advance on click / ui_accept / E / Space.
## UI is built in code so the candidate is one reviewable file.

signal line_shown(line: DialogueLine)
signal finished

const OUTLINE := Color("#4f2913") # Cainos outline, never black
const PARCHMENT := Color("#e6d7b4")
const INK := Color("#3a2415")
const ACCENT := Color("#6b3fa0")

var _resource: DialogueResource
var _extra_states: Array = []
var _line: DialogueLine
var _typing: bool = false
var _chars_shown: float = 0.0

var _panel: PanelContainer
var _name_label: Label
var _text_label: RichTextLabel
var _hint_label: Label
var _responses_box: VBoxContainer


func _ready() -> void:
	layer = 10
	_panel = PanelContainer.new()
	_panel.set_anchors_preset(Control.PRESET_BOTTOM_WIDE)
	_panel.offset_left = 24
	_panel.offset_right = -24
	_panel.offset_top = -172
	_panel.offset_bottom = -16
	var style := StyleBoxFlat.new()
	style.bg_color = Color(PARCHMENT, 0.96)
	style.border_color = OUTLINE
	style.set_border_width_all(3)
	style.set_corner_radius_all(6)
	style.set_content_margin_all(10)
	_panel.add_theme_stylebox_override("panel", style)
	add_child(_panel)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 4)
	_panel.add_child(vbox)

	_name_label = Label.new()
	_name_label.add_theme_color_override("font_color", ACCENT)
	_name_label.add_theme_font_size_override("font_size", 15)
	vbox.add_child(_name_label)

	_text_label = RichTextLabel.new()
	_text_label.bbcode_enabled = true
	_text_label.fit_content = true
	_text_label.scroll_active = false
	_text_label.add_theme_color_override("default_color", INK)
	_text_label.add_theme_font_size_override("normal_font_size", 16)
	vbox.add_child(_text_label)

	_responses_box = VBoxContainer.new()
	_responses_box.add_theme_constant_override("separation", 2)
	vbox.add_child(_responses_box)

	_hint_label = Label.new()
	_hint_label.text = "E / Space / click ▸"
	_hint_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_hint_label.add_theme_color_override("font_color", Color(INK, 0.65))
	_hint_label.add_theme_font_size_override("font_size", 12)
	vbox.add_child(_hint_label)
	_panel.hide()


func start(resource: DialogueResource, cue: String = "", extra_game_states: Array = []) -> void:
	_resource = resource
	_extra_states = extra_game_states
	_panel.show()
	_show_line(await DialogueManager.get_next_dialogue_line(_resource, cue, _extra_states))


func _show_line(line: DialogueLine) -> void:
	_line = line
	if _line == null:
		_panel.hide()
		finished.emit()
		queue_free()
		return
	_name_label.text = _line.character
	_text_label.text = _line.text
	_text_label.visible_characters = 0
	_chars_shown = 0.0
	_typing = true
	for child in _responses_box.get_children():
		child.queue_free()
	_hint_label.visible = _line.responses.is_empty()
	line_shown.emit(_line)


func _process(delta: float) -> void:
	if not _typing or _line == null:
		return
	_chars_shown += delta * 55.0 # chars per second
	_text_label.visible_characters = int(_chars_shown)
	if _chars_shown >= _line.text.length():
		_finish_typing()


func _finish_typing() -> void:
	_typing = false
	_text_label.visible_characters = -1
	if _line != null and not _line.responses.is_empty() and _responses_box.get_child_count() == 0:
		for i in _line.responses.size():
			var response: DialogueResponse = _line.responses[i]
			var button := Button.new()
			button.text = "▸ " + response.text
			button.alignment = HORIZONTAL_ALIGNMENT_LEFT
			button.add_theme_color_override("font_color", INK)
			button.add_theme_color_override("font_hover_color", INK)
			button.add_theme_color_override("font_focus_color", INK)
			for state in ["normal", "hover", "focus", "pressed"]:
				var bs := StyleBoxFlat.new()
				bs.bg_color = Color("#d9c69c") if state == "normal" else Color("#c9a86a")
				bs.border_color = OUTLINE
				bs.set_border_width_all(2)
				bs.set_corner_radius_all(4)
				bs.content_margin_left = 8
				button.add_theme_stylebox_override(state, bs)
			button.add_theme_font_size_override("font_size", 14)
			button.custom_minimum_size = Vector2(0, 26)
			button.pressed.connect(choose.bind(i))
			_responses_box.add_child(button)
		if _responses_box.get_child_count() > 0:
			(_responses_box.get_child(0) as Button).grab_focus()


## Advance: first press completes typing, second moves to the next line.
func advance() -> void:
	if _line == null:
		return
	if _typing:
		_finish_typing()
		return
	if not _line.responses.is_empty():
		return # must pick a response
	_show_line(await DialogueManager.get_next_dialogue_line(_resource, _line.next_id, _extra_states))


func choose(index: int) -> void:
	if _line == null or index < 0 or index >= _line.responses.size():
		return
	var next_id: String = _line.responses[index].next_id
	_show_line(await DialogueManager.get_next_dialogue_line(_resource, next_id, _extra_states))


func is_typing() -> bool:
	return _typing


func current_line() -> DialogueLine:
	return _line


func _unhandled_input(event: InputEvent) -> void:
	if not _panel.visible:
		return
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		advance()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("ui_accept"):
		advance()
		get_viewport().set_input_as_handled()
