class_name CombatHud
extends CanvasLayer
## Immersive iso HUD (owner 2026-12-31): the world is the interface.
## No permanent dashboard panel. Elyra vitals = small top-left cluster
## (broken-halo mark + slim bar). Objective = fading whisper line
## top-centre. Enemy/stagger plate appears only in combat. Status
## (telegraph/broken/counter) = centred banner, labelled in text,
## never colour-alone. Centre third stays clear; all plates
## MOUSE_FILTER_IGNORE so touch passes through. Caller:
## hud.update_from(combat, quest) per frame / on events.
## Set show_buttons=false BEFORE add_child when TouchControls owns
## the on-screen buttons. POCO feel NOT RUN.

signal atk_pressed
signal dodge_pressed
signal skill_pressed
signal use_pressed

const BTN_MIN := Vector2(72, 72)
const COL_PLAYER := Color(0.55, 0.92, 0.62)
const COL_ENEMY := Color(0.72, 0.48, 0.98)  # corruption purple = enemy only
const COL_STAGGER := Color(0.92, 0.72, 0.32)
const COL_TRACK := Color(0.05, 0.03, 0.07, 0.92)
# Charcoal-plum plate: near-opaque so text survives bright ground
# (QC 68/65 fix; old navy at 0.40-0.62 alpha washed out). Purple here
# is a desaturated plum-charcoal surface, not corruption trim.
const PLATE := Color(0.075, 0.045, 0.10)
const PLATE_ALPHA := 0.86
const COL_TELEGRAPH := Color(1, 0.16, 0.12)
const COL_BROKEN := Color(0.95, 0.74, 0.34)
const COL_COUNTER := Color(0.55, 0.78, 1.0)
const GOLD := Color("#d9a441")
const GOLD_LIGHT := Color("#f5d68c")
const TEXT := Color("#f4f1e6")
const TEXT_DIM := Color("#c9cddd")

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
var _objective_plate: PanelContainer
var _enemy_plate: PanelContainer
var _status_plate: PanelContainer
var _vitals: PanelContainer
var _objective_text := ""
var _objective_age := 99.0
var _pulse := 0.0
var _low_hp := false


func _init() -> void:
	layer = 6


func _ready() -> void:
	var root := Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	EclipsiaTheme.apply(root)
	add_child(root)
	_build_vitals(root)
	_build_objective(root)
	_build_enemy(root)
	_build_status(root)
	if show_buttons:
		_build_buttons()


func _process(delta: float) -> void:
	_pulse += delta
	_objective_age += delta
	if _objective_plate != null:
		# Whisper, then recede: full for 3.5s, settle to 38% ghost.
		var a := 1.0 if _objective_age < 3.5 else maxf(0.38,
				1.0 - (_objective_age - 3.5) * 0.35)
		_objective_plate.modulate.a = a
	if _status_plate != null and _status_plate.visible \
			and _status.text.contains("DODGE!"):
		var s := 1.0 + sin(_pulse * 14.0) * 0.035
		_status_plate.scale = Vector2(s, s)
	if _vitals != null and _low_hp:
		_vitals.modulate.a = 0.82 + sin(_pulse * 6.0) * 0.18
	elif _vitals != null:
		_vitals.modulate.a = 1.0


func _plate(parent: Control, pos: Vector2, alpha: float) -> PanelContainer:
	var p := PanelContainer.new()
	p.position = pos
	p.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var st := StyleBoxFlat.new()
	st.bg_color = Color(PLATE, maxf(alpha, PLATE_ALPHA))
	st.shadow_color = Color(0, 0, 0, 0.55)
	st.shadow_size = 3
	st.shadow_offset = Vector2(0, 2)
	st.border_color = Color(GOLD, 0.8)
	st.set_border_width_all(1)
	st.set_corner_radius_all(7)
	st.set_content_margin_all(7)
	p.add_theme_stylebox_override("panel", st)
	parent.add_child(p)
	return p


func _build_vitals(root: Control) -> void:
	_vitals = _plate(root, Vector2(10, 10), 0.40)
	var row := HBoxContainer.new()
	row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.add_theme_constant_override("separation", 7)
	_vitals.add_child(row)
	var halo := HaloMark.new()  # broken segmented halo, Elyra's sign
	halo.custom_minimum_size = Vector2(30, 30)
	halo.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.add_child(halo)
	var col := VBoxContainer.new()
	col.mouse_filter = Control.MOUSE_FILTER_IGNORE
	col.add_theme_constant_override("separation", 2)
	row.add_child(col)
	_player_caption = _label(col, "ELYRA", 11, GOLD_LIGHT)
	_player_bar = _bar(col, Vector2(128, 7), COL_PLAYER)


func _build_objective(root: Control) -> void:
	_objective_plate = _plate(root, Vector2(182, 10), 0.42)
	_objective_plate.custom_minimum_size = Vector2(276, 0)
	var row := HBoxContainer.new()
	row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.alignment = BoxContainer.ALIGNMENT_CENTER
	row.add_theme_constant_override("separation", 6)
	_objective_plate.add_child(row)
	_label(row, "◆", 11, GOLD_LIGHT)
	_objective = _label(row, "", 11, TEXT)
	_objective.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_objective.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_objective.custom_minimum_size = Vector2(238, 0)


func _build_enemy(root: Control) -> void:
	# Contextual: hidden while exploring, appears when combat is live.
	_enemy_plate = _plate(root, Vector2(220, 292), 0.52)
	_enemy_plate.custom_minimum_size = Vector2(200, 0)
	_enemy_plate.visible = false
	var col := VBoxContainer.new()
	col.mouse_filter = Control.MOUSE_FILTER_IGNORE
	col.add_theme_constant_override("separation", 2)
	_enemy_plate.add_child(col)
	_enemy_caption = _label(col, "SHARDLING", 11, TEXT)
	_enemy_caption.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_enemy_bar = _bar(col, Vector2(186, 7), COL_ENEMY)
	_stagger_caption = _label(col, "STAGGER", 10, TEXT_DIM)
	_stagger_caption.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_stagger_bar = _bar(col, Vector2(186, 5), COL_STAGGER)


func _build_status(root: Control) -> void:
	_status_plate = _plate(root, Vector2(254, 118), 0.88)
	_status_plate.custom_minimum_size = Vector2(132, 0)
	_status_plate.pivot_offset = Vector2(66, 16)
	_status_plate.visible = false
	_status = _label(_status_plate, "", 15, TEXT)
	_status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_status.custom_minimum_size = Vector2(118, 0)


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
		b.modulate.a = 0.88
		var sig: Signal = spec[1]
		b.pressed.connect(func() -> void: sig.emit())
		row.add_child(b)
		buttons[spec[0]] = b


func _label(parent: Control, text: String, font_size: int,
		color: Color) -> Label:
	var l := Label.new()
	l.text = text
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	l.add_theme_font_size_override("font_size", font_size)
	l.add_theme_color_override("font_color", color)
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.85))
	parent.add_child(l)
	return l


func _bar(parent: Control, size: Vector2, fill: Color) -> ProgressBar:
	var bar := ProgressBar.new()
	bar.custom_minimum_size = size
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
	return bar


## Reflect logic state. objective_override (when non-empty) wins over
## quest.objective_text(). Safe to call before _ready / with nulls.
func update_from(combat: CombatGreybox, quest: QuestState,
		objective_override := "") -> void:
	if _objective == null or _status == null or _player_bar == null:
		return
	var obj := objective_override
	if obj == "" and quest != null:
		obj = quest.objective_text()
	if obj != _objective_text:
		_objective_text = obj
		_objective_age = 0.0
	_objective.text = obj
	_objective_plate.visible = obj != ""
	_status.text = ""
	_status.add_theme_color_override("font_color", TEXT)
	if combat == null:
		_enemy_plate.visible = false
		_status_plate.visible = false
		return
	_player_bar.max_value = combat.player_max_hp
	_player_bar.value = combat.player_hp
	_player_caption.text = "ELYRA  %d/%d" % [combat.player_hp,
			combat.player_max_hp]
	_low_hp = combat.player_hp > 0 \
			and combat.player_hp <= combat.player_max_hp / 4
	_enemy_bar.max_value = combat.enemy_max_hp
	_enemy_bar.value = combat.enemy_hp
	_enemy_caption.text = "SHARDLING"  # HP lives on the bar only (no duplicate readout)
	_stagger_bar.max_value = CombatGreybox.BREAK_STAGGER
	_stagger_bar.value = combat.enemy_stagger
	_stagger_caption.text = "STAGGER"
	var combat_live: bool = combat.enemy_hp > 0 and (
			combat.telegraph_active() or combat.enemy_broken_t > 0.0
			or combat.counter_window_t > 0.0 or combat.shards_visible()
			or combat.enemy_hp < combat.enemy_max_hp
			or combat.enemy_stagger > 0.0)
	_enemy_plate.visible = combat_live
	if combat.telegraph_active():
		_status.text = "⚠ DODGE!"
		_status.add_theme_color_override("font_color", COL_TELEGRAPH)
	elif combat.enemy_broken_t > 0.0:
		_status.text = "✦ BROKEN"
		_status.add_theme_color_override("font_color", COL_BROKEN)
	elif combat.counter_window_t > 0.0:
		_status.text = "◎ COUNTER"
		_status.add_theme_color_override("font_color", COL_COUNTER)
	elif combat.shards_visible():
		_status.text = "Shard blade"
	_status_plate.visible = _status.text != ""
	if not _status_plate.visible:
		_status_plate.scale = Vector2.ONE


## Broken-halo motif: gold segmented ring with a gap at top-right and
## one dropped segment (Elyra's broken segmented halo, HUD scale).
class HaloMark:
	extends Control
	func _draw() -> void:
		var c := size * 0.5
		var r := minf(size.x, size.y) * 0.42
		# 7 of 8 segments; segment 1 (top-right) missing = broken.
		for i in 8:
			if i == 1:
				continue
			var a0 := -PI * 0.5 + float(i) * TAU / 8.0 + 0.07
			var a1 := -PI * 0.5 + float(i + 1) * TAU / 8.0 - 0.07
			draw_arc(c, r, a0, a1, 10, Color("#f5d68c"), 2.6, true)
		# Dropped shard of the missing segment, below-right of the gap.
		var shard := c + Vector2(r * 0.95, -r * 0.55)
		draw_circle(shard, 2.2, Color("#d9a441"))
