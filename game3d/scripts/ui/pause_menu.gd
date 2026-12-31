extends CanvasLayer
## Pause/settings menu (Lane 5 candidate): volume sliders wired to the
## EclipsiaAudio autoload buses, mute, text scale. EN provisional.
## Does not pause the tree by default (demo proof drives frames); the
## slice integrator flips pause_tree once pause semantics are locked.
signal text_scale_changed(scale: float)
signal closed
signal save_requested
signal update_requested

var pause_tree := false
var _panel: PanelContainer
var _sliders := {}


func _ready() -> void:
	layer = 20
	process_mode = Node.PROCESS_MODE_ALWAYS
	visible = false
	var root := Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	EclipsiaTheme.apply(root)
	add_child(root)
	_panel = PanelContainer.new()
	_panel.position = Vector2(170, 6)
	_panel.size = Vector2(300, 348)
	_panel.add_theme_stylebox_override("panel",
		EclipsiaTheme._plate("sanctuary_menu_panel", 36.0, 18.0))
	root.add_child(_panel)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 5)
	_panel.add_child(v)
	var title := Label.new()
	title.text = "Eclipsia — Settings"
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(title)
	for bus_name in ["Music", "SFX", "Ambience", "UI"]:
		v.add_child(_volume_row(bus_name))
	var mute := CheckBox.new()
	mute.text = "Mute all"
	mute.custom_minimum_size = Vector2(0, 32)  # touch target
	var audio := _audio()
	mute.button_pressed = audio.muted if audio else false
	mute.toggled.connect(func(on: bool) -> void:
		if _audio():
			_audio().set_muted(on)
			_audio().play_ui("sfx_ui_tap"))
	v.add_child(mute)
	var scale_row := HBoxContainer.new()
	var scale_label := Label.new()
	scale_label.text = "Text size"
	scale_label.custom_minimum_size = Vector2(84, 32)
	scale_row.add_child(scale_label)
	for pair in [["S", 0.9], ["M", 1.0], ["L", 1.2]]:
		var b := Button.new()
		b.text = pair[0]
		b.custom_minimum_size = Vector2(48, 32)
		var s: float = pair[1]
		b.pressed.connect(func() -> void:
			text_scale_changed.emit(s)
			if _audio():
				_audio().play_ui("sfx_ui_tap"))
		scale_row.add_child(b)
	v.add_child(scale_row)
	var actions := HBoxContainer.new()
	actions.add_theme_constant_override("separation", 8)
	v.add_child(actions)
	var save := Button.new()
	save.text = "Save"
	save.custom_minimum_size = Vector2(124, 34)
	save.pressed.connect(func() -> void: save_requested.emit())
	actions.add_child(save)
	var update := Button.new()
	update.text = "Check update"
	update.custom_minimum_size = Vector2(124, 34)
	update.pressed.connect(func() -> void: update_requested.emit())
	actions.add_child(update)
	var resume := Button.new()
	resume.text = "Resume"
	resume.custom_minimum_size = Vector2(0, 34)
	resume.pressed.connect(close)
	v.add_child(resume)


func _volume_row(bus_name: String) -> HBoxContainer:
	var row := HBoxContainer.new()
	var label := Label.new()
	label.text = bus_name
	label.custom_minimum_size = Vector2(84, 28)
	row.add_child(label)
	var slider := HSlider.new()
	slider.min_value = 0.0
	slider.max_value = 1.0
	slider.step = 0.01
	slider.custom_minimum_size = Vector2(150, 28)
	var audio := _audio()
	slider.value = audio.volumes.get(bus_name, 0.8) if audio else 0.8
	slider.value_changed.connect(func(val: float) -> void:
		if _audio():
			_audio().set_volume(bus_name, val))
	row.add_child(slider)
	_sliders[bus_name] = slider
	return row


func _audio() -> Node:
	return get_node_or_null("/root/EclipsiaAudio")


func open() -> void:
	visible = true
	if pause_tree:
		get_tree().paused = true
	if _audio():
		_audio().play_ui("sfx_ui_confirm")


func close() -> void:
	visible = false
	if pause_tree:
		get_tree().paused = false
	if _audio():
		_audio().play_ui("sfx_ui_cancel")
	closed.emit()
