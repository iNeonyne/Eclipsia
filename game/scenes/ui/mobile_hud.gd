class_name MobileHud
extends Node
## Drop-in landscape mobile HUD assembly (Playbooks 16/29/83):
## CompactHud (slim plate + objective chip + pause/journal) +
## MobileTouchCluster (floating joystick, 6 combat buttons, smaller
## form-swap, contextual interact) + PauseSettingsPanel (pause /
## settings skeleton). Instance scenes/ui/mobile_hud.tscn once;
## integrator connects the re-emitted signals to combat/quest/main
## and reads joystick_vector per physics frame. No main/combat/
## dialogue edits are made by this scene.
##
## Wiring done here: pause button -> pause panel; settings
## joystick_scale -> HUD + cluster scale, left_handed -> cluster
## mirror, joystick_opacity -> cluster alpha, marker_mode ->
## screen data (stored here, main also consumes setting_changed);
## haptics/text_speed are stored + re-emitted for main (dialogue
## reveal / vibration live there). HUD chip/pause/journal/plate
## rects -> cluster excluded_rects (refreshed on resize and
## objective change); dialogue context disables the cluster.

signal action_pressed(action: StringName)
signal action_released(action: StringName)
signal form_swap_requested
signal interact_requested
signal objective_tapped
signal journal_requested
signal map_requested
signal save_and_title_requested
signal setting_changed(key: StringName, value: Variant)
signal fast_travel_requested(place_id: String)
signal objective_track_requested(objective_id: String)
signal skill_ready(action: StringName)

var hud: CompactHud
var touch: MobileTouchCluster
var pause_panel: PauseSettingsPanel
var screens: MapObjectiveJournalScreen
var choice_polish: DialogueChoicePolish
## Pause-menu Journal/Map open the data-bound screen here (tree is
## already paused; closing returns to pause) and still emit their
## signals. HUD journal/objective taps only emit, unless the
## integrator opts into auto_open_screens (pauses gameplay).
var auto_open_screens := false
var auto_open_from_pause := true
## Settings consumers (integrator 2026-12-28): live values mirrored
## from PauseSettingsPanel so main/screen data never hardcode them.
var marker_mode := "Full" ## Full | Direction | Off
var haptics_enabled := true
var text_speed := 1.0
var joystick_opacity := 0.75


func _ready() -> void:
	hud = CompactHud.new()
	hud.name = "CompactHud"
	add_child(hud)

	var touch_layer := CanvasLayer.new()
	touch_layer.name = "TouchLayer"
	touch_layer.layer = 5
	add_child(touch_layer)
	touch = MobileTouchCluster.new()
	touch.name = "MobileTouchCluster"
	touch_layer.add_child(touch)
	touch.set_anchors_preset(Control.PRESET_FULL_RECT)

	pause_panel = PauseSettingsPanel.new()
	pause_panel.name = "PauseSettingsPanel"
	add_child(pause_panel)

	screens = MapObjectiveJournalScreen.new()
	screens.name = "MapObjectiveJournalScreen"
	add_child(screens)
	screens.fast_travel_requested.connect(
		func(id: String) -> void: fast_travel_requested.emit(id))
	screens.objective_track_requested.connect(
		func(id: String) -> void: objective_track_requested.emit(id))

	choice_polish = DialogueChoicePolish.new()
	choice_polish.name = "DialogueChoicePolish"
	add_child(choice_polish)
	hud.skill_ready.connect(
		func(action: StringName) -> void: skill_ready.emit(action))

	hud.pause_requested.connect(func() -> void:
		touch.release_all()
		pause_panel.open_pause())
	hud.journal_requested.connect(func() -> void:
		journal_requested.emit()
		if auto_open_screens:
			screens.open(&"journal"))
	hud.objective_tapped.connect(func() -> void:
		objective_tapped.emit()
		if auto_open_screens:
			screens.open(&"objectives"))
	touch.action_pressed.connect(
		func(action: StringName) -> void: action_pressed.emit(action))
	touch.action_released.connect(
		func(action: StringName) -> void: action_released.emit(action))
	touch.form_swap_requested.connect(
		func() -> void: form_swap_requested.emit())
	touch.interact_requested.connect(
		func() -> void: interact_requested.emit())
	pause_panel.journal_requested.connect(func() -> void:
		journal_requested.emit()
		if auto_open_from_pause:
			screens.open(&"journal"))
	pause_panel.map_requested.connect(func() -> void:
		map_requested.emit()
		if auto_open_from_pause:
			screens.open(&"map"))
	pause_panel.save_and_title_requested.connect(
		func() -> void: save_and_title_requested.emit())
	pause_panel.setting_changed.connect(_on_setting_changed)
	# Apply persisted settings at boot, not only on later changes:
	# a left-handed / marker-mode player must not start mirrored
	# wrong until they reopen settings.
	for key: StringName in [&"joystick_scale", &"left_handed",
			&"joystick_opacity", &"marker_mode", &"haptics",
			&"text_speed"]:
		_apply_setting(key, pause_panel.get_setting(key))
	if is_inside_tree(): # off-tree tests build children manually
		get_viewport().size_changed.connect(_refresh_excluded)
	_refresh_excluded.call_deferred()


func _on_setting_changed(key: StringName, value: Variant) -> void:
	_apply_setting(key, value)
	setting_changed.emit(key, value)


## One settings consumer table, used for boot-apply and live
## changes alike. Unknown keys are stored nowhere and only
## re-emitted (main owns graphics/fps/aim-assist consumers).
func _apply_setting(key: StringName, value: Variant) -> void:
	match key:
		&"joystick_scale":
			_apply_hud_scale(float(value))
		&"left_handed":
			if touch != null:
				touch.left_handed = bool(value)
			_refresh_excluded()
		&"joystick_opacity":
			joystick_opacity = clampf(float(value), 0.3, 1.0)
			if touch != null:
				# MobileTouchCluster has no joystick-only opacity
				# property (its file is outside this lane), so the
				# setting dims the whole cluster via self_modulate.
				# Hit areas/positions are untouched.
				touch.self_modulate = Color(1.0, 1.0, 1.0,
						joystick_opacity)
		&"marker_mode":
			marker_mode = String(value) if String(value) in \
					["Full", "Direction", "Off"] else "Full"
		&"haptics":
			haptics_enabled = bool(value)
		&"text_speed":
			text_speed = clampf(float(value), 0.5, 2.0)


## Live setting value for the integrator (panel is source of
## truth; stored mirrors cover the pre-_ready window).
func get_setting(key: StringName) -> Variant:
	if pause_panel != null:
		return pause_panel.get_setting(key)
	var stored := {&"marker_mode": marker_mode,
			&"haptics": haptics_enabled, &"text_speed": text_speed,
			&"joystick_opacity": joystick_opacity,
			&"left_handed": touch.left_handed if touch != null else false}
	return stored.get(key)


func _apply_hud_scale(value: float) -> void:
	hud.hud_scale = value
	touch.hud_scale = value
	if screens != null:
		screens.ui_scale = value
	_refresh_excluded()


func _refresh_excluded() -> void:
	if hud != null and touch != null:
		touch.excluded_rects = hud.ui_excluded_rects()


# ------------------------------------------------------- integrator API
var joystick_vector: Vector2:
	get:
		return touch.joystick_vector if touch != null else Vector2.ZERO


func bind_elyra(node: Node) -> void:
	hud.bind(node)


func set_objective(text: String) -> void:
	hud.set_objective(text)
	_refresh_excluded.call_deferred()


func set_context(context: StringName) -> void:
	touch.set_context(context)


func set_interact_available(available: bool, label: String = "USE") -> void:
	touch.set_interact_available(available, label)


func set_action_state(action: StringName, locked: bool,
		cooldown_ready_fraction: float = 1.0) -> void:
	touch.set_action_state(action, locked, cooldown_ready_fraction)
	hud.set_skill_cooldown(action, cooldown_ready_fraction, locked)


## ShardForms node (morph/gauge/form signals) -> HUD form/shard row.
func bind_shard_forms(node: Node) -> void:
	hud.bind(node)


## DialogueBox node -> numbered/keyboard choice polish overlay.
func bind_dialogue(node: Node) -> void:
	choice_polish.bind(node)


func set_shards(lit: int, total: int = CompactHud.SHARD_TOTAL) -> void:
	hud.set_shards(lit, total)


func set_form_state(form: String, next_form: String = "",
		swap_ready_fraction: float = 1.0,
		morphing: bool = false) -> void:
	hud.set_form_state(form, next_form, swap_ready_fraction, morphing)


## Feed the map/objective/journal screen (see its data shape) or a
## provider Callable returning that Dictionary, refreshed on open.
func set_screen_data(data: Dictionary) -> void:
	# Marker mode always comes from the live setting, never a
	# caller-side hardcode (integrator 2026-12-28).
	var bound := data.duplicate()
	bound["marker_mode"] = marker_mode
	screens.set_data(bound)


func set_screen_data_provider(provider: Callable) -> void:
	screens.data_provider = provider


func open_map() -> void:
	screens.open(&"map")


func open_journal() -> void:
	screens.open(&"journal")


func open_objectives() -> void:
	screens.open(&"objectives")
