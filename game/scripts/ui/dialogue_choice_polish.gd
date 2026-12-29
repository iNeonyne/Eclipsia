class_name DialogueChoicePolish
extends CanvasLayer
## Dialogue choice UI polish (Playbooks 16 §6, 29, 51) as a
## duck-typed overlay: bind(dialogue) to any node exposing
## line_shown(line_id, speaker) / choice_made(...) /
## dialogue_finished(...) (DialogueBox today) WITHOUT editing
## dialogue.gd. When a choice line shows, the existing choice
## buttons are polished in place:
##   numbered labels ("1. …"), focus neighbours up/down wired,
##   minimum 56dp target height enforced (PB29), focused option
##   gets a "▸"
##   prefix + gold tint (never colour alone, PB51), and the first
##   press disables every option so a double-tap cannot double-fire
##   choice_made. A hint line ("Tap an answer", see HINT) shows
##   only while choices are up; keys 1-9 also pick (key_index).
## Signals: choice_highlighted(index), choice_confirmed(index).

signal choice_highlighted(index: int)
signal choice_confirmed(index: int)

const MIN_CHOICE_H := 64.0 ## design units; see MIN_CHOICE_DP
const MIN_CHOICE_DP := 56.0 ## PB29 dialogue choice rows >=56dp
const HINT := "Tap an answer"

var _dialogue: Node = null
var _buttons: Array[Button] = []
var _labels: Array[String] = [] ## original option texts
var _hint: Label
var _confirmed := false


func _ready() -> void:
	layer = 25 ## above dialogue panel, below pause (30)
	process_mode = Node.PROCESS_MODE_ALWAYS
	_hint = Label.new()
	_hint.text = HINT
	_hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_hint.add_theme_font_size_override("font_size", 16)
	_hint.add_theme_color_override("font_color", UiKit.GOLD)
	_hint.add_theme_color_override("font_outline_color",
		Color(UiKit.SCRIM, 0.9))
	_hint.add_theme_constant_override("outline_size", 4)
	_hint.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_hint.visible = false
	add_child(_hint)
	var vp := get_viewport() # idempotent _ready (see dialogue.gd)
	if vp != null and not vp.size_changed.is_connected(_layout_hint):
		vp.size_changed.connect(_layout_hint)
	_layout_hint()


func _per_dp() -> float:
	return SafeAreaLayout.current_per_dp(self)


## Choice-row height floor in units: 64 design units is only
## ~39dp on a POCO-class screen, under the 56dp PB29 floor.
func min_choice_height() -> float:
	return SafeAreaLayout.target_units(MIN_CHOICE_H, _per_dp(),
		MIN_CHOICE_DP)


func _layout_hint() -> void:
	if _hint == null:
		return
	var safe := SafeAreaLayout.current_safe_rect(self)
	var per_dp := _per_dp()
	var hint_h := SafeAreaLayout.target_units(32.0, per_dp, 24.0)
	_hint.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(16, 1.0, per_dp))
	_hint.position = Vector2(safe.position.x,
		safe.end.y - hint_h
			- SafeAreaLayout.target_units(8.0, per_dp, 8.0))
	_hint.size = Vector2(safe.size.x, hint_h)


## Duck-typed bind; safe to rebind or pass null.
func bind(dialogue: Node) -> void:
	if _dialogue != null and is_instance_valid(_dialogue):
		if _dialogue.has_signal("line_shown") and _dialogue \
				.line_shown.is_connected(_on_line_shown):
			_dialogue.line_shown.disconnect(_on_line_shown)
		if _dialogue.has_signal("dialogue_finished") and _dialogue \
				.dialogue_finished.is_connected(_on_finished):
			_dialogue.dialogue_finished.disconnect(_on_finished)
	_dialogue = dialogue
	_clear()
	if dialogue == null:
		return
	if dialogue.has_signal("line_shown"):
		dialogue.line_shown.connect(_on_line_shown)
	if dialogue.has_signal("dialogue_finished"):
		dialogue.dialogue_finished.connect(_on_finished)


func choice_count() -> int:
	return _buttons.size()


func is_showing_choices() -> bool:
	return not _buttons.is_empty() and _hint.visible


## Programmatic pick (tests / accessibility switch input). Returns
## false when out of range or already confirmed.
func pick(index: int) -> bool:
	if index < 0 or index >= _buttons.size() or _confirmed:
		return false
	_buttons[index].pressed.emit()
	return true


func _on_line_shown(_line_id: String, speaker: String) -> void:
	if speaker == "choice":
		# Buttons are built before line_shown emits; defer one frame
		# so layout/focus from the dialogue box has settled.
		_polish.call_deferred()
	else:
		_clear()


func _on_finished(_sequence_id: String, _skipped: bool) -> void:
	_clear()


func _clear() -> void:
	_buttons.clear()
	_labels.clear()
	_confirmed = false
	if _hint != null:
		_hint.visible = false


func _polish() -> void:
	_buttons = _find_choice_buttons()
	_labels.clear()
	_confirmed = false
	if _buttons.is_empty():
		_hint.visible = false
		return
	for index: int in _buttons.size():
		var button := _buttons[index]
		_labels.append(button.text)
		button.text = numbered_label(index, button.text)
		button.custom_minimum_size.y = maxf(
			button.custom_minimum_size.y, min_choice_height())
		button.focus_mode = Control.FOCUS_ALL
		var prev := _buttons[(index - 1 + _buttons.size())
			% _buttons.size()]
		var next := _buttons[(index + 1) % _buttons.size()]
		button.focus_neighbor_top = button.get_path_to(prev)
		button.focus_neighbor_bottom = button.get_path_to(next)
		if not button.focus_entered.is_connected(_on_focus):
			button.focus_entered.connect(_on_focus.bind(index))
		if not button.pressed.is_connected(_on_pressed):
			button.pressed.connect(_on_pressed.bind(index))
	_hint.visible = true
	_layout_hint()
	_on_focus(0)


func _find_choice_buttons() -> Array[Button]:
	var out: Array[Button] = []
	if _dialogue == null or not is_instance_valid(_dialogue):
		return out
	# Preferred: DialogueBox's own choice container (duck-typed).
	var box: Variant = _dialogue.get("_choice_box")
	if box is Container:
		for child: Node in (box as Container).get_children():
			if child is Button:
				out.append(child as Button)
		return out
	# Fallback: visible buttons under the dialogue, minus Skip.
	var stack: Array[Node] = [_dialogue]
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		for child: Node in node.get_children():
			stack.append(child)
			if child is Button and (child as Button).visible \
					and (child as Button).text != "Skip":
				out.append(child as Button)
	out.reverse()
	return out


func _on_focus(index: int) -> void:
	for i: int in _buttons.size():
		var button := _buttons[i]
		if not is_instance_valid(button):
			continue
		button.text = ("▸ " if i == index else "") \
			+ numbered_label(i, _labels[i])
		button.modulate = Color(1.15, 1.08, 0.9) if i == index \
			else Color.WHITE
	choice_highlighted.emit(index)


func _on_pressed(index: int) -> void:
	if _confirmed:
		return
	_confirmed = true
	for button: Button in _buttons:
		if is_instance_valid(button):
			button.disabled = true
	_hint.visible = false
	choice_confirmed.emit(index)


func _unhandled_input(event: InputEvent) -> void:
	if _buttons.is_empty() or _confirmed:
		return
	if event is InputEventKey and event.pressed \
			and not (event as InputEventKey).echo:
		var index := key_index((event as InputEventKey).keycode)
		if index >= 0 and index < _buttons.size():
			get_viewport().set_input_as_handled()
			pick(index)


# ---------------------------------------------------------- pure helpers
static func numbered_label(index: int, text: String) -> String:
	return "%d. %s" % [index + 1, text]


## KEY_1..KEY_9 / keypad -> 0..8, else -1.
static func key_index(keycode: int) -> int:
	if keycode >= KEY_1 and keycode <= KEY_9:
		return keycode - KEY_1
	if keycode >= KEY_KP_1 and keycode <= KEY_KP_9:
		return keycode - KEY_KP_1
	return -1


## True when every choice target meets the height floor. With
## per_dp > 0 the floor is 56dp on the real screen; without it,
## design units only (not a phone pass).
static func targets_ok(heights: Array, per_dp: float = 0.0) -> bool:
	var floor_h := SafeAreaLayout.target_units(MIN_CHOICE_H, per_dp,
		MIN_CHOICE_DP)
	for height_v: Variant in heights:
		if float(height_v) < floor_h - 0.5:
			return false
	return true
