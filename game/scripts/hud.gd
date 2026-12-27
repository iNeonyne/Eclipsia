class_name Hud
extends CanvasLayer
## HP bar, cooldown bars (ATK / DASH / Dawnbrand), crystal form, objective,
## centre message, debug overlay. Built from plain Controls in code so the
## scene file stays tiny; layout follows the expanded viewport (20:9 phones).
##
## HP is event-driven (Elyra.health_changed + initial push on bind).
## Cooldowns are timers, so they refresh per frame but only touch labels
## when the displayed text/fill actually changes.
## Integrator API: bind(elyra), set_objective(text), show_message(text),
## set_form("dual_blades"), set_cooldowns({&"attack": 0.5, ...}) as a
## manual override when no Elyra is bound, toggle_debug().

const FORM_NAMES := {
	"dual_blades": "Dual Blades", "sword": "Sword", "scythe": "Scythe",
}
const COOLDOWN_ROWS: Array = [
	[&"attack", "ATK", Color(0.72, 0.50, 1.0)],
	[&"dash", "DASH", Color(0.35, 0.85, 0.90)],
	[&"skill_dawnbrand", "Dawnbrand", Color(1.0, 0.78, 0.25)],
]

var _elyra: Elyra = null
var _hp_bar: ProgressBar
var _hp_fill: StyleBoxFlat
var _hp_label: Label
var _form_label: Label
var _objective_label: Label
var _message_label: Label
var _debug_label: Label
var _cd_bars: Dictionary = {} ## action -> ProgressBar
var _cd_labels: Dictionary = {} ## action -> Label
var _cd_override: Dictionary = {} ## action -> fraction 0..1 (manual mode)
var _message_left := 0.0
var _hp_fraction := 1.0
var _pulse := 0.0
var debug_visible := false


func _ready() -> void:
	layer = 10
	_hp_bar = _make_bar(Vector2(24.0, 22.0), Vector2(320.0, 26.0), Color(0.85, 0.30, 0.30))
	_hp_fill = _hp_bar.get_theme_stylebox("fill") as StyleBoxFlat
	_hp_label = _make_label(Vector2(24.0, 50.0), 20, Color.WHITE)
	_form_label = _make_label(Vector2(360.0, 22.0), 20, Color(1.0, 0.85, 0.45))
	set_form("dual_blades")
	var y := 82.0
	for row: Array in COOLDOWN_ROWS:
		var action: StringName = row[0]
		_cd_labels[action] = _make_label(Vector2(24.0, y - 4.0), 17, Color(0.90, 0.88, 1.0))
		(_cd_labels[action] as Label).size = Vector2(110.0, 24.0)
		_cd_bars[action] = _make_bar(Vector2(138.0, y), Vector2(150.0, 14.0), row[2])
		y += 24.0
	_objective_label = _make_label(Vector2(24.0, y + 6.0), 20, Color(1.0, 0.85, 0.45))
	_objective_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_message_label = _make_label(Vector2(0.0, 150.0), 26, Color.WHITE)
	_message_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_message_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_debug_label = _make_label(Vector2(24.0, y + 40.0), 17, Color(0.55, 1.0, 0.7))
	_debug_label.visible = false
	set_objective("Objective: cleanse the corrupted remnant")
	_refresh_cooldowns()
	get_viewport().size_changed.connect(_layout)
	_layout()


func _layout() -> void:
	var view := get_viewport().get_visible_rect().size
	_objective_label.size = Vector2(maxf(view.x - 48.0, 200.0), 56.0)
	_message_label.position = Vector2(48.0, 150.0)
	_message_label.size = Vector2(maxf(view.x - 96.0, 200.0), 72.0)


func bind(elyra: Elyra) -> void:
	if _hp_bar == null:
		bind.call_deferred(elyra)
		return
	if _elyra != null and _elyra.health_changed.is_connected(_on_health_changed):
		_elyra.health_changed.disconnect(_on_health_changed)
	_elyra = elyra
	if elyra != null:
		elyra.health_changed.connect(_on_health_changed)
		_on_health_changed(elyra.hp, Elyra.MAX_HP) # initial push; events don't replay
		_refresh_cooldowns()


func set_objective(text: String) -> void:
	if _objective_label == null:
		set_objective.call_deferred(text)
		return
	_objective_label.text = text


func set_form(form: String) -> void:
	_form_label.text = "◆ " + String(FORM_NAMES.get(form, form))


func show_message(text: String, seconds: float = 3.0) -> void:
	_message_label.text = text
	_message_left = seconds


## Manual cooldown fractions (0 = just used, 1 = ready) for when the HUD
## is driven without a bound Elyra. Cleared by bind().
func set_cooldowns(fractions: Dictionary) -> void:
	_cd_override = fractions.duplicate()
	_refresh_cooldowns()


func toggle_debug() -> void:
	debug_visible = not debug_visible
	_debug_label.visible = debug_visible


func _process(delta: float) -> void:
	if _message_left > 0.0:
		_message_left -= delta
		if _message_left <= 0.0:
			_message_label.text = ""
	if _hp_fraction <= 0.30 and _hp_fraction > 0.0:
		# Low HP is multi-channel: colour shift + pulse + numeric label.
		_pulse += delta * 6.0
		_hp_fill.bg_color = Color(1.0, 0.25, 0.20).lerp(
			Color(0.55, 0.08, 0.08), 0.5 + 0.5 * sin(_pulse))
	if _elyra != null:
		_refresh_cooldowns()
		if debug_visible:
			var fps := Engine.get_frames_per_second()
			_debug_label.text = "FPS %d  frame %.2f ms  physics tick %d (60 Hz)\nElyra pos %s  facing %d/16  HP %.0f  i-frames %.2fs" % [
				fps, 1000.0 / maxf(float(fps), 1.0), Engine.get_physics_frames(),
				str(_elyra.position.round()), _elyra.facing_index, _elyra.hp, _elyra.iframe_left,
			]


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
		var text := "%s %s" % [row[1], "ready" if left <= 0.0 and fraction >= 1.0 else "%.1fs" % left]
		if label.text != text:
			label.text = text
		label.modulate = Color.WHITE if fraction >= 1.0 else Color(0.65, 0.63, 0.75)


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
	_hp_fraction = current / maxf(maximum, 1.0)
	_hp_label.text = "Elyra  HP %.0f / %.0f" % [current, maximum]
	if _hp_fraction > 0.30:
		_hp_fill.bg_color = Color(0.85, 0.30, 0.30)
	elif _hp_fraction <= 0.0:
		_hp_fill.bg_color = Color(0.35, 0.05, 0.05)


func _make_label(pos: Vector2, font_size: int, color: Color) -> Label:
	var label := Label.new()
	label.position = pos
	label.add_theme_font_size_override("font_size", font_size)
	label.add_theme_color_override("font_color", color)
	label.add_theme_color_override("font_shadow_color", Color(0.0, 0.0, 0.0, 0.9))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(label)
	return label


func _make_bar(pos: Vector2, bar_size: Vector2, fill: Color) -> ProgressBar:
	var bar := ProgressBar.new()
	bar.position = pos
	bar.size = bar_size
	bar.min_value = 0.0
	bar.max_value = 1.0
	bar.value = 1.0
	bar.show_percentage = false
	bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var background := StyleBoxFlat.new()
	background.bg_color = Color(0.05, 0.03, 0.09, 0.85)
	background.border_color = Color(1.0, 0.78, 0.28)
	background.set_border_width_all(2)
	background.set_corner_radius_all(4)
	var fill_box := StyleBoxFlat.new()
	fill_box.bg_color = fill
	fill_box.set_corner_radius_all(4)
	bar.add_theme_stylebox_override("background", background)
	bar.add_theme_stylebox_override("fill", fill_box)
	add_child(bar)
	return bar
