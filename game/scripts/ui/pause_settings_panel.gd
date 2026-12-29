class_name PauseSettingsPanel
extends CanvasLayer
## Pause + settings front-end skeleton (Playbook 83; HUD system PB16,
## touch sizes PB29). One layer, explicit back stack:
##   game -> pause -> settings -> back to pause -> resume.
## Android Back / ui_cancel pops one level, never quits from settings.
## Opening pauses the tree (restores the prior state on close);
## this layer runs PROCESS_MODE_ALWAYS so it works while paused.
##
## Settings are few, honest, immediate: every change emits
## setting_changed(key, value), applies what it safely can itself
## (bus volumes via AudioWiring.set_volume, guarded), and persists to
## user://settings.cfg — separate from save slots (PB83 §4).
## Integrator owns applying graphics/FPS/controls values (PB52/29/77)
## by connecting setting_changed; defaults below are the designed
## experience and reset is per whole panel in this skeleton.
##
## Signals: resume_requested, journal_requested, map_requested,
## save_and_title_requested, setting_changed, opened, closed.

signal resume_requested
signal journal_requested
signal map_requested
signal save_and_title_requested
signal setting_changed(key: StringName, value: Variant)
signal opened
signal closed

const SETTINGS_PATH := "user://settings.cfg"
const DEFAULTS := {
	&"graphics_preset": "Medium", ## Low | Medium | High
	&"fps_cap": 60, ## 60 | 90 | 120 (device-gated by integrator)
	&"volume_master": 1.0,
	&"volume_music": 0.8,
	&"volume_sfx": 0.9,
	&"volume_ui": 1.0, ## 1.0 = audit bus gain (14 §5.2)
	&"volume_ambience": 1.0,
	&"joystick_scale": 0.92,
	&"joystick_opacity": 0.75,
	&"left_handed": false, ## mirror touch cluster (PB16/29, G8)
	&"haptics": true,
	&"aim_assist": 0.5,
	&"marker_mode": "Full", ## Full | Direction | Off
	&"damage_numbers": true,
	&"camera_shake": 0.5,
	&"text_speed": 1.0,
}
const VOLUME_BUSES := {
	&"volume_master": &"Master", &"volume_music": &"Music",
	&"volume_sfx": &"SFX", &"volume_ui": &"UI",
	&"volume_ambience": &"Ambience",
}

var settings_path := SETTINGS_PATH ## overridable for tests
## Test/capture seam: >0 simulates a phone density (units per
## dp) headlessly. 0 = live density. Set before building/opening.
var per_dp_override := 0.0
## Integrator seams (main sets both): volume routing + pause duck
## without tree searches; group/name lookup remains the fallback.
var audio_manager: Node = null ## AudioWiring, guarded
var duck_controller: Node = null ## AudioDuckController, guarded
var _settings: Dictionary = {}
var _root: Control
var _panel: PanelContainer
var _dim: ColorRect
var _pause_box: VBoxContainer
var _settings_box: VBoxContainer
var _scroll: ScrollContainer
var _title: Label
var _controls: Dictionary = {} ## key -> Control (slider/option/check)
var _screen: StringName = &"closed" ## closed | pause | settings
var _was_paused := false
var _settings_standalone := false ## opened from title, no pause beneath


func _ready() -> void:
	layer = 30
	process_mode = Node.PROCESS_MODE_ALWAYS
	_load_settings()
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.visible = false
	add_child(_root)
	_dim = ColorRect.new()
	_dim.color = Color(UiKit.SCRIM, 0.72)
	_dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.add_child(_dim)

	_panel = PanelContainer.new()
	var panel := _panel
	panel.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"settings", 28.0))
	# Safe-area laid out in _layout() (notch/gesture insets, G8);
	# a centre preset centres on the full view, not the safe rect,
	# and a fixed height can clip Back under a gesture inset.
	panel.custom_minimum_size = Vector2(560.0, 0.0)
	_root.add_child(panel)
	var outer := VBoxContainer.new()
	outer.add_theme_constant_override("separation", 12)
	panel.add_child(outer)
	_title = Label.new()
	_title.text = "Paused"
	_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_title.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(28, 1.0, _per_dp(), 18.0))
	_title.add_theme_color_override("font_color", UiKit.GOLD)
	outer.add_child(_title)

	_pause_box = VBoxContainer.new()
	_pause_box.add_theme_constant_override("separation", 10)
	outer.add_child(_pause_box)
	_pause_box.add_child(_menu_button("Resume", func() -> void:
		close()
		resume_requested.emit()))
	_pause_box.add_child(_menu_button("Journal", func() -> void:
		journal_requested.emit()))
	_pause_box.add_child(_menu_button("Map", func() -> void:
		map_requested.emit()))
	_pause_box.add_child(_menu_button("Settings", func() -> void:
		_show(&"settings")))
	# S-10: this is the manual save point; say so on the button.
	_pause_box.add_child(_menu_button("Save & Title (manual save)", func() -> void:
		save_and_title_requested.emit()))

	_scroll = ScrollContainer.new()
	_scroll.custom_minimum_size = Vector2(0.0, 420.0)
	_scroll.horizontal_scroll_mode = \
		ScrollContainer.SCROLL_MODE_DISABLED
	_scroll.visible = false
	outer.add_child(_scroll)
	_settings_box = VBoxContainer.new()
	_settings_box.add_theme_constant_override("separation", 8)
	_settings_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_scroll.add_child(_settings_box)
	_build_settings_rows()
	var back := _menu_button("Back", func() -> void: handle_back())
	back.visible = false
	back.name = "SettingsBack"
	outer.add_child(back)
	if is_inside_tree() and not get_viewport().size_changed.is_connected(_layout):
		get_viewport().size_changed.connect(_layout)
	_layout()
	# This panel can be built before AudioWiring creates its buses
	# (MobileHud precedes the audio lane in main); re-apply persisted
	# volumes once the tree is up so they are not silently dropped.
	apply_volumes.call_deferred()


func _per_dp() -> float:
	return per_dp_override if per_dp_override > 0.0 \
		else SafeAreaLayout.current_per_dp(self)


## Panel inside the display safe area, re-laid-out on resize.
## Height is capped to the safe rect; the settings scroll absorbs
## the difference so Back/resume rows never clip off-screen.
func _layout() -> void:
	if _panel == null:
		return
	var safe := SafeAreaLayout.current_safe_rect(self)
	var rect := SafeAreaLayout.panel_rect(safe,
		Vector2(maxf(560.0, 340.0 * _per_dp()), safe.size.y),
		SafeAreaLayout.target_units(16.0, _per_dp(), 12.0))
	_panel.position = rect.position
	_panel.size = Vector2(rect.size.x,
		minf(_panel.get_combined_minimum_size().y, rect.size.y))
	_panel.position.y = safe.position.y \
		+ (safe.size.y - _panel.size.y) * 0.5
	var gap := int(ceil(SafeAreaLayout.gap_units(_per_dp())))
	if _settings_box != null:
		_settings_box.add_theme_constant_override("separation", gap)
	if _pause_box != null:
		_pause_box.add_theme_constant_override("separation",
			maxi(gap, 10))
	if _scroll != null:
		# Title + Back + margins/separations around the scroll.
		var chrome := _target_h(60.0) + 140.0
		_scroll.custom_minimum_size.y = clampf(
			safe.size.y - chrome, 160.0, 420.0)


## Row height: design units, never under 48dp (PB16/29; 56-60
## units is only ~34-36dp on a POCO-class screen).
func _target_h(design: float) -> float:
	return SafeAreaLayout.target_units(design, _per_dp())


func _menu_button(text: String, on_pressed: Callable) -> Button:
	var button := Button.new()
	button.text = text
	button.custom_minimum_size = Vector2(0.0, _target_h(60.0))
	button.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(20, 1.0, _per_dp(), 14.0))
	UiKit.style_button(button)
	button.pressed.connect(func() -> void:
		UiKit.play_ui_cue(self, "ui_tap")
		on_pressed.call())
	return button


func _build_settings_rows() -> void:
	_option_row(&"graphics_preset", "Graphics",
		["Low", "Medium", "High"])
	_option_row(&"fps_cap", "FPS cap", ["60", "90", "120"])
	_slider_row(&"volume_master", "Master volume", 0.0, 1.0)
	_slider_row(&"volume_music", "Music volume", 0.0, 1.0)
	_slider_row(&"volume_sfx", "SFX volume", 0.0, 1.0)
	_slider_row(&"volume_ui", "UI volume", 0.0, 1.0)
	_slider_row(&"volume_ambience", "Ambience volume", 0.0, 1.0)
	_slider_row(&"joystick_scale", "Joystick / HUD size", 0.86, 1.1) # <0.86 would break 48dp floor
	_slider_row(&"joystick_opacity", "Joystick opacity", 0.3, 1.0)
	_check_row(&"left_handed", "Left-handed controls")
	_check_row(&"haptics", "Haptics")
	_slider_row(&"aim_assist", "Aim assist", 0.0, 1.0)
	_option_row(&"marker_mode", "Quest markers",
		["Full", "Direction", "Off"])
	_check_row(&"damage_numbers", "Damage numbers")
	_slider_row(&"camera_shake", "Camera shake", 0.0, 1.0)
	_slider_row(&"text_speed", "Text speed", 0.5, 2.0)
	_settings_box.add_child(_menu_button("Reset to defaults",
		func() -> void: reset_defaults()))


func _row(label_text: String) -> HBoxContainer:
	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 12)
	row.custom_minimum_size.y = _target_h(56.0)
	var label := Label.new()
	label.text = label_text
	label.custom_minimum_size.x = maxf(220.0, 132.0 * _per_dp())
	label.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(18, 1.0, _per_dp()))
	label.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
	row.add_child(label)
	_settings_box.add_child(row)
	return row


func _slider_row(key: StringName, label_text: String,
		lo: float, hi: float) -> void:
	var slider := HSlider.new()
	slider.min_value = lo
	slider.max_value = hi
	slider.step = 0.01
	slider.custom_minimum_size.y = _target_h(56.0)
	slider.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	UiKit.style_slider(slider)
	slider.set_value_no_signal(float(_settings[key]))
	slider.value_changed.connect(
		func(value: float) -> void: set_setting(key, value))
	_row(label_text).add_child(slider)
	_controls[key] = slider


func _option_row(key: StringName, label_text: String,
		options: Array) -> void:
	var option := OptionButton.new()
	option.custom_minimum_size = Vector2(
		maxf(180.0, 108.0 * _per_dp()), _target_h(56.0))
	option.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(18, 1.0, _per_dp()))
	for item: String in options:
		option.add_item(item)
	var current := str(_settings[key])
	for i: int in options.size():
		if options[i] == current:
			option.select(i)
	option.item_selected.connect(func(index: int) -> void:
		var picked: String = options[index]
		set_setting(key, int(picked) if picked.is_valid_int() else picked))
	_row(label_text).add_child(option)
	_controls[key] = option


func _check_row(key: StringName, label_text: String) -> void:
	var check := CheckBox.new()
	check.custom_minimum_size = Vector2(_target_h(56.0), _target_h(56.0))
	check.button_pressed = bool(_settings[key])
	check.toggled.connect(
		func(on: bool) -> void: set_setting(key, on))
	_row(label_text).add_child(check)
	_controls[key] = check


# -------------------------------------------------------------- flow/API
func is_open() -> bool:
	return _screen != &"closed"


func screen() -> StringName:
	return _screen


func open_pause() -> void:
	if _screen != &"closed":
		return
	visible = true # title flow may have hidden the whole HUD layer
	layer = 30
	_settings_standalone = false
	if is_inside_tree():
		_was_paused = get_tree().paused
		get_tree().paused = true
	if _root != null:
		_root.visible = true
	_layout()
	_show(&"pause")
	_set_pause_duck(true)
	opened.emit()


## Settings straight from the title front-end (PB83): Back closes
## instead of returning to a pause menu that was never opened.
func open_settings() -> void:
	if _screen != &"closed":
		return
	visible = true # HUD layer is hidden while the title is up
	layer = 45 # above FrontEndFlow (40), else settings is buried
	_settings_standalone = true
	if is_inside_tree():
		_was_paused = get_tree().paused
		get_tree().paused = true
	if _root != null:
		_root.visible = true
	_layout()
	_show(&"settings")
	_set_pause_duck(true)
	opened.emit()


func close() -> void:
	if _screen == &"closed":
		return
	_screen = &"closed"
	if _root != null:
		_root.visible = false
	layer = 30
	if is_inside_tree():
		get_tree().paused = _was_paused
	_set_pause_duck(false)
	closed.emit()


## One back step: settings -> pause -> closed. Returns true if handled.
func handle_back() -> bool:
	if _screen == &"settings":
		if _settings_standalone:
			close()
		else:
			_show(&"pause")
		return true
	if _screen == &"pause":
		close()
		resume_requested.emit()
		return true
	return false


func _unhandled_input(event: InputEvent) -> void:
	if _screen == &"closed":
		return
	var back_key: bool = event is InputEventKey and event.pressed \
		and (event as InputEventKey).keycode == KEY_BACK
	if back_key or event.is_action_pressed("ui_cancel"):
		if handle_back():
			get_viewport().set_input_as_handled()


func _show(screen_name: StringName) -> void:
	_screen = screen_name
	if _root == null: # opened before _ready built the UI
		return
	_title.text = "Settings" if screen_name == &"settings" else "Paused"
	_pause_box.visible = screen_name == &"pause"
	_scroll.visible = screen_name == &"settings"
	var back := _root.find_child("SettingsBack", true, false) as Control
	if back != null:
		back.visible = screen_name == &"settings"
	# Panel height differs per screen (settings scroll+Back vs
	# pause rows): re-centre/cap inside the safe rect on every
	# transition, or pause->settings grows downward from the
	# pause-centred position and clips Back off a 720-high view.
	_layout()


func get_setting(key: StringName) -> Variant:
	return _settings.get(key, DEFAULTS.get(key))


## Immediate apply + persist + signal. Unknown keys are ignored.
func set_setting(key: StringName, value: Variant) -> void:
	if not DEFAULTS.has(key):
		return
	_settings[key] = value
	_apply_volume(key)
	_save_settings(key)
	setting_changed.emit(key, value)


func reset_defaults() -> void:
	for key: StringName in DEFAULTS:
		_settings[key] = DEFAULTS[key]
		_apply_volume(key)
		_sync_control(key)
		setting_changed.emit(key, DEFAULTS[key])
	_save_settings(&"__all__")


func _sync_control(key: StringName) -> void:
	var control: Control = _controls.get(key)
	if control is HSlider:
		(control as HSlider).set_value_no_signal(float(_settings[key]))
	elif control is CheckBox:
		(control as CheckBox).set_pressed_no_signal(bool(_settings[key]))
	elif control is OptionButton:
		var option := control as OptionButton
		for i: int in option.item_count:
			if option.get_item_text(i) == str(_settings[key]):
				option.select(i)


## Re-apply every persisted volume (integrator calls this after
## AudioWiring exists; _ready also defers it).
func apply_volumes() -> void:
	for key: StringName in VOLUME_BUSES:
		_apply_volume(key)


func _audio_manager() -> Node:
	if audio_manager != null:
		return audio_manager
	if not is_inside_tree():
		return null
	return get_tree().get_first_node_in_group("audio_manager")


## Route through AudioWiring.set_volume (slider 1.0 = audit bus
## gain, Ambience -5 dB preserved). Standalone fallback applies the
## same audit offset itself instead of stomping it to 0 dB.
func _apply_volume(key: StringName) -> void:
	if not VOLUME_BUSES.has(key):
		return
	var bus: StringName = VOLUME_BUSES[key]
	var linear := clampf(float(_settings[key]), 0.0, 1.0)
	var manager := _audio_manager()
	if manager != null and manager.has_method("set_volume"):
		manager.call("set_volume", bus, linear)
		return
	var idx := AudioServer.get_bus_index(bus)
	if idx >= 0:
		AudioServer.set_bus_mute(idx, linear <= 0.001)
		if linear > 0.001:
			AudioServer.set_bus_volume_db(idx,
				linear_to_db(linear * linear)
				+ float(AudioWiring.BUS_GAIN_DB.get(String(bus), 0.0)))


## Pause duck (14 §5.3, controller-owned profile): held while this
## panel is open, released on close. Guarded lookup by the name main
## gives AudioDuckController; absent controller = no duck, no error.
func _set_pause_duck(held: bool) -> void:
	var controller := duck_controller
	if controller == null and is_inside_tree():
		controller = get_tree().root.find_child(
			"AudioDuckController", true, false)
	if controller == null:
		return
	if held and controller.has_method("acquire"):
		controller.call("acquire", &"pause") # held until release
	elif not held and controller.has_method("release"):
		controller.call("release", &"pause")


func _exit_tree() -> void:
	# Never leave the pause duck held by a freed panel. The tree may
	# already be tearing down, so this is best-effort guarded.
	if _screen != &"closed":
		_set_pause_duck(false)


func _load_settings() -> void:
	_settings = DEFAULTS.duplicate()
	var config := ConfigFile.new()
	if config.load(settings_path) == OK:
		for key: StringName in DEFAULTS:
			if config.has_section_key("settings", String(key)):
				_settings[key] = config.get_value(
					"settings", String(key), DEFAULTS[key])
	for key: StringName in VOLUME_BUSES:
		_apply_volume(key)


## Load-modify-save. Volume keys another panel (legacy HUD volume
## panel, same settings.cfg keys) wrote since this panel loaded
## are newer than our in-memory copy -- this panel saves on every
## change, so a differing disk value can only be another writer.
## Adopt those (except the key being changed / a full reset)
## instead of stomping them back.
func _save_settings(changed: StringName = &"") -> void:
	var config := ConfigFile.new()
	if config.load(settings_path) == OK and changed != &"__all__":
		for key: StringName in VOLUME_BUSES:
			if key != changed and config.has_section_key(
					"settings", String(key)):
				_settings[key] = config.get_value(
					"settings", String(key),
					_settings.get(key, DEFAULTS[key]))
	for key: StringName in _settings:
		config.set_value("settings", String(key), _settings[key])
	config.save(settings_path)
