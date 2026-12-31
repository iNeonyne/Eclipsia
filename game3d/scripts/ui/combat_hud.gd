class_name CombatHud
extends CanvasLayer
## Lane D greybox combat/quest HUD (candidate, programmatic Controls —
## no hand-drawn art). Native-res CanvasLayer per eclipsia-ui-ux skill;
## skin later via EclipsiaTheme tokens, layout stays. Touch buttons are
## >=64 design px; real finger feel on POCO NOT RUN.
## Caller: hud.update_from(combat, quest) per frame / on events;
## connect atk_pressed/dodge_pressed/skill_pressed/use_pressed.

signal atk_pressed
signal dodge_pressed
signal skill_pressed
signal use_pressed

const BTN_MIN := Vector2(72, 72)

var _player_bar: ProgressBar
var _enemy_bar: ProgressBar
var _stagger_bar: ProgressBar
var _objective: Label
var _status: Label
var buttons: Dictionary = {}


func _ready() -> void:
	var root := VBoxContainer.new()
	root.set_anchors_preset(Control.PRESET_TOP_WIDE)
	root.add_theme_constant_override("separation", 4)
	add_child(root)
	_objective = _label(root, "")
	_player_bar = _bar(root, "Elyra")
	_enemy_bar = _bar(root, "Enemy")
	_stagger_bar = _bar(root, "Stagger")
	_status = _label(root, "")
	var row := HBoxContainer.new()
	row.set_anchors_preset(Control.PRESET_BOTTOM_WIDE)
	row.alignment = BoxContainer.ALIGNMENT_END
	add_child(row)
	for spec in [["ATK", atk_pressed], ["DODGE", dodge_pressed],
			["SKILL", skill_pressed], ["USE", use_pressed]]:
		var b := Button.new()
		b.text = spec[0]
		b.custom_minimum_size = BTN_MIN
		b.pressed.connect(func() -> void: (spec[1] as Signal).emit())
		row.add_child(b)
		buttons[spec[0]] = b


func _label(parent: Control, text: String) -> Label:
	var l := Label.new()
	l.text = text
	parent.add_child(l)
	return l


func _bar(parent: Control, caption: String) -> ProgressBar:
	_label(parent, caption)
	var bar := ProgressBar.new()
	bar.custom_minimum_size = Vector2(240, 18)
	bar.show_percentage = false
	parent.add_child(bar)
	return bar


## Reflect logic state; telegraph is labelled in text, never colour-alone.
func update_from(combat: CombatGreybox, quest: QuestState) -> void:
	_player_bar.max_value = combat.player_max_hp
	_player_bar.value = combat.player_hp
	_enemy_bar.max_value = combat.enemy_max_hp
	_enemy_bar.value = combat.enemy_hp
	_stagger_bar.max_value = CombatGreybox.BREAK_STAGGER
	_stagger_bar.value = combat.enemy_stagger
	_objective.text = quest.objective_text()
	if combat.telegraph_active():
		_status.text = "TELEGRAPH — dodge or guard"
	elif combat.enemy_broken_t > 0.0:
		_status.text = "BROKEN — strike now"
	elif combat.counter_window_t > 0.0:
		_status.text = "COUNTER WINDOW"
	elif combat.shards_visible():
		_status.text = "Shard blade"
	else:
		_status.text = ""
