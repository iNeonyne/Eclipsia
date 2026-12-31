class_name CombatHud
extends CanvasLayer
## Lane B compact combat/quest HUD for 640x360 (candidate, programmatic
## Controls - no hand-drawn art). Caller: hud.update_from(combat, quest)
## per frame / on events; connect atk/dodge/skill/use_pressed.
## Set show_buttons=false BEFORE add_child when TouchControls owns the
## on-screen buttons (integrated demo): then no button row is built and
## buttons stays empty. Default true keeps 4 buttons of 72x72.
## Panel subtree is MOUSE_FILTER_IGNORE so it never eats touch input.
## Telegraph is labelled in text, never colour-alone. POCO feel NOT RUN.

signal atk_pressed
signal dodge_pressed
signal skill_pressed
signal use_pressed

const BTN_MIN := Vector2(72, 72)
const PANEL_POS := Vector2(8, 8)
const PANEL_WIDTH := 196.0
const INNER_WIDTH := 180.0
const BAR_SIZE := Vector2(180, 12)
const COL_PLAYER := Color(0.35, 0.85, 0.45)
const COL_ENEMY := Color(0.65, 0.40, 0.95)
const COL_STAGGER := Color(0.85, 0.64, 0.25)
const COL_TRACK := Color(0.08, 0.09, 0.13, 0.9)
const COL_TELEGRAPH := Color(1, 0, 0)
const COL_BROKEN := Color(0.85, 0.64, 0.25)
const COL_COUNTER := Color(0.35, 0.65, 1.0)

var show_buttons := true
var buttons: Dictionary = {}

var _player_bar: ProgressBar
var _enemy_bar: ProgressBar
var _stagger_bar: ProgressBar
var _player_caption: Label
var _enemy_caption: Label
var _stagger_caption: Label
var _objective: Label
var _status: Label


func _init() -> void:
	layer = 6


func _ready() -> void:
	var panel := PanelContainer.new()
	panel.position = PANEL_POS
	panel.custom_minimum_size = Vector2(PANEL_WIDTH, 0)
	panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var panel_style := StyleBoxFlat.new()
	panel_style.bg_color = Color(0.04, 0.05, 0.09, 0.72)
	panel_style.set_corner_radius_all(6)
	panel_style.set_content_margin_all(8)
	panel.add_theme_stylebox_override("panel", panel_style)
	add_child(panel)
	var root := VBoxContainer.new()
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_theme_constant_override("separation", 3)
	panel.add_child(root)
	_objective = _label(root, "", 13)
	_objective.custom_minimum_size = Vector2(INNER_WIDTH, 0)
	_objective.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	var player := _bar(root, "Elyra", COL_PLAYER)
	_player_caption = player[0]
	_player_bar = player[1]
	var enemy := _bar(root, "Enemy", COL_ENEMY)
	_enemy_caption = enemy[0]
	_enemy_bar = enemy[1]
	var stagger := _bar(root, "Stagger", COL_STAGGER)
	_stagger_caption = stagger[0]
	_stagger_bar = stagger[1]
	_status = _label(root, "", 13)
	_status.custom_minimum_size = Vector2(INNER_WIDTH, 16)
	if show_buttons:
		_build_buttons()


func _build_buttons() -> void:
	var row := HBoxContainer.new()
	row.set_anchors_preset(Control.PRESET_BOTTOM_WIDE)
	row.alignment = BoxContainer.ALIGNMENT_END
	add_child(row)
	for spec in [["ATK", atk_pressed], ["DODGE", dodge_pressed],
			["SKILL", skill_pressed], ["USE", use_pressed]]:
		var b := Button.new()
		b.text = spec[0]
		b.custom_minimum_size = BTN_MIN
		var sig: Signal = spec[1]
		b.pressed.connect(func() -> void: sig.emit())
		row.add_child(b)
		buttons[spec[0]] = b


func _label(parent: Control, text: String, font_size: int) -> Label:
	var l := Label.new()
	l.text = text
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	l.add_theme_font_size_override("font_size", font_size)
	parent.add_child(l)
	return l


## Returns [caption Label, ProgressBar]; caption text carries the value.
func _bar(parent: Control, caption: String, fill: Color) -> Array:
	var cap := _label(parent, caption, 12)
	cap.custom_minimum_size = Vector2(INNER_WIDTH, 0)
	var bar := ProgressBar.new()
	bar.custom_minimum_size = BAR_SIZE
	bar.show_percentage = false
	bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var track := StyleBoxFlat.new()
	track.bg_color = COL_TRACK
	track.set_corner_radius_all(3)
	var fill_style := StyleBoxFlat.new()
	fill_style.bg_color = fill
	fill_style.set_corner_radius_all(3)
	bar.add_theme_stylebox_override("background", track)
	bar.add_theme_stylebox_override("fill", fill_style)
	parent.add_child(bar)
	return [cap, bar]


## Reflect logic state. objective_override (when non-empty) wins over
## quest.objective_text(). Safe to call before _ready / with nulls.
func update_from(combat: CombatGreybox, quest: QuestState,
		objective_override := "") -> void:
	if _objective == null or _status == null or _player_bar == null:
		return
	if objective_override != "":
		_objective.text = objective_override
	elif quest != null:
		_objective.text = quest.objective_text()
	else:
		_objective.text = ""
	_status.text = ""
	_status.add_theme_color_override("font_color", Color.WHITE)
	if combat == null:
		return
	_player_bar.max_value = combat.player_max_hp
	_player_bar.value = combat.player_hp
	_player_caption.text = "Elyra %d/%d" % [combat.player_hp,
			combat.player_max_hp]
	_enemy_bar.max_value = combat.enemy_max_hp
	_enemy_bar.value = combat.enemy_hp
	_enemy_caption.text = "Enemy %d/%d" % [combat.enemy_hp,
			combat.enemy_max_hp]
	_stagger_bar.max_value = CombatGreybox.BREAK_STAGGER
	_stagger_bar.value = combat.enemy_stagger
	_stagger_caption.text = "Stagger %d/%d" % [int(combat.enemy_stagger),
			int(CombatGreybox.BREAK_STAGGER)]
	if combat.telegraph_active():
		_status.text = "TELEGRAPH — DODGE!"
		_status.add_theme_color_override("font_color", COL_TELEGRAPH)
	elif combat.enemy_broken_t > 0.0:
		_status.text = "BROKEN — strike now"
		_status.add_theme_color_override("font_color", COL_BROKEN)
	elif combat.counter_window_t > 0.0:
		_status.text = "COUNTER WINDOW"
		_status.add_theme_color_override("font_color", COL_COUNTER)
	elif combat.shards_visible():
		_status.text = "Shard blade"
