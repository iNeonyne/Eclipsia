class_name CainosHudCandidate
extends CanvasLayer
## Cycle5 Lane3 candidate (NOT integrated, no self-QC final): additive
## mobile HUD plate/prompts in a flat Cainos-style palette. Readable first:
## parchment plate + ink text/borders, flat fills, 4px corners, no glossy
## gradients/bevels/shadows (no casual-Photoshop look). Elements: HP plate
## with lagging ghost bar + shard pips (top-left), objective chip
## (top-centre), interact prompt pill (bottom-centre, >=52px touch height),
## toast (under chip). Centre and lower corners stay clear for play/thumbs;
## existing CompactHud/MobileTouchCluster are untouched — integrator picks
## this plate OR CompactHud's, and wires the signals/API below.
## Responsive: anchored layout, scale from viewport vs 1280x720 design,
## clamped 0.75..1.15, recomputed on resize. Tween juice: ghost-bar lag,
## chip slide/fade on objective change, prompt pop + gentle pulse, toast
## fade. All tweens are presentation only and safe off-tree (no-ops).

signal objective_tapped
signal interact_tapped

const STATUS := "candidate"
const DESIGN_SIZE := Vector2(1280.0, 720.0)
const MARGIN := 14.0
const MIN_TOUCH := 52.0
const SHARD_TOTAL := 12

const COL_PARCHMENT := Color(0.91, 0.86, 0.74, 0.95)
const COL_PARCHMENT_DIM := Color(0.82, 0.76, 0.62, 0.95)
const COL_INK := Color(0.18, 0.16, 0.20)
const COL_MOSS := Color(0.36, 0.55, 0.30)
const COL_TERRA := Color(0.78, 0.36, 0.24)  ## low HP only
const COL_GHOST := Color(0.96, 0.90, 0.78)
const COL_CRYSTAL := Color(0.55, 0.40, 0.95)
const COL_GOLD := Color(0.85, 0.66, 0.30)

var hud_scale := 1.0:
	set(value):
		hud_scale = clampf(value, 0.75, 1.15)
		_layout()

var _root: Control
var _plate: PanelContainer
var _name_label: Label
var _hp_ghost: ProgressBar
var _hp_bar: ProgressBar
var _hp_label: Label
var _pips: Control
var _chip: Button
var _prompt: Button
var _toast: Label
var _hp_fraction := 1.0
var _shards_lit := SHARD_TOTAL
var _shards_total := SHARD_TOTAL
var _objective := ""
var _built := false
var _pulse_tween: Tween
var _toast_tween: Tween


class ShardPips:
	extends Control
	var lit := 12
	var total := 12
	var pip_size := 9.0

	func _draw() -> void:
		for i in total:
			var cx := pip_size * 0.5 + float(i) * (pip_size + 4.0)
			var cy := pip_size * 0.5
			var r := pip_size * 0.5
			var pts := PackedVector2Array(
				[Vector2(cx, cy - r), Vector2(cx + r, cy), Vector2(cx, cy + r), Vector2(cx - r, cy)]
			)
			if i < lit:
				draw_colored_polygon(pts, CainosHudCandidate.COL_CRYSTAL)
			else:
				var outline := pts.duplicate()
				outline.append(pts[0])
				draw_polyline(outline, CainosHudCandidate.COL_INK, 1.5)


func _ready() -> void:
	layer = 11  ## above CompactHud (10), below nothing interactive here
	_build()
	get_viewport().size_changed.connect(_layout)
	_layout()


func _flat(bg: Color, border: Color = COL_INK, width: int = 2) -> StyleBoxFlat:
	var box := StyleBoxFlat.new()
	box.bg_color = bg
	box.border_color = border
	box.set_border_width_all(width)
	box.set_corner_radius_all(4)  ## flat paper tag, not a glossy pill
	box.content_margin_left = 12.0
	box.content_margin_right = 12.0
	box.content_margin_top = 6.0
	box.content_margin_bottom = 6.0
	return box


func _label(text: String, size: int, color: Color = COL_INK) -> Label:
	var label := Label.new()
	label.text = text
	label.add_theme_font_size_override(&"font_size", size)
	label.add_theme_color_override(&"font_color", color)
	return label


func _build() -> void:
	if _built:
		return
	_built = true
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_root)

	_plate = PanelContainer.new()
	_plate.add_theme_stylebox_override(&"panel", _flat(COL_PARCHMENT))
	_plate.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_root.add_child(_plate)
	var plate_box := VBoxContainer.new()
	plate_box.add_theme_constant_override(&"separation", 3)
	_plate.add_child(plate_box)
	var top_row := HBoxContainer.new()
	top_row.add_theme_constant_override(&"separation", 10)
	plate_box.add_child(top_row)
	_name_label = _label("Elyra · Crystal Blade", 17)
	top_row.add_child(_name_label)
	_hp_label = _label("100 / 100", 15)
	_hp_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_hp_label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	top_row.add_child(_hp_label)
	var bar_stack := Control.new()
	bar_stack.custom_minimum_size = Vector2(264.0, 16.0)
	plate_box.add_child(bar_stack)
	_hp_ghost = _make_bar(COL_GHOST)
	bar_stack.add_child(_hp_ghost)
	_hp_bar = _make_bar(COL_MOSS)
	bar_stack.add_child(_hp_bar)
	_pips = ShardPips.new()
	_pips.custom_minimum_size = Vector2(264.0, 12.0)
	_pips.mouse_filter = Control.MOUSE_FILTER_IGNORE
	plate_box.add_child(_pips)

	_chip = Button.new()
	_chip.text = ""
	_chip.clip_text = true
	_chip.add_theme_stylebox_override(&"normal", _flat(COL_PARCHMENT))
	_chip.add_theme_stylebox_override(&"hover", _flat(COL_PARCHMENT_DIM))
	_chip.add_theme_stylebox_override(&"pressed", _flat(COL_GOLD))
	_chip.add_theme_color_override(&"font_color", COL_INK)
	_chip.add_theme_font_size_override(&"font_size", 17)
	_chip.pressed.connect(func() -> void: objective_tapped.emit())
	_root.add_child(_chip)

	_prompt = Button.new()
	_prompt.text = ""
	_prompt.visible = false
	_prompt.add_theme_stylebox_override(&"normal", _flat(COL_INK, COL_GOLD))
	_prompt.add_theme_stylebox_override(&"hover", _flat(COL_INK, COL_GOLD))
	_prompt.add_theme_stylebox_override(&"pressed", _flat(COL_GOLD, COL_INK))
	_prompt.add_theme_color_override(&"font_color", COL_PARCHMENT)
	_prompt.add_theme_font_size_override(&"font_size", 19)
	_prompt.pressed.connect(func() -> void: interact_tapped.emit())
	_root.add_child(_prompt)

	_toast = _label("", 18)
	_toast.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_toast.modulate.a = 0.0
	_toast.mouse_filter = Control.MOUSE_FILTER_IGNORE
	# Ink outline keeps toast readable over bright Cainos ground.
	_toast.add_theme_color_override(&"font_outline_color", COL_PARCHMENT)
	_toast.add_theme_constant_override(&"outline_size", 6)
	_root.add_child(_toast)
	_layout()  # correct sizes even before first tree frame (tests)


func _make_bar(fill: Color) -> ProgressBar:
	var bar := ProgressBar.new()
	bar.min_value = 0.0
	bar.max_value = 1.0
	bar.value = 1.0
	bar.show_percentage = false
	bar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	bar.set_anchors_preset(Control.PRESET_FULL_RECT)
	var bg := _flat(Color(0.25, 0.23, 0.27), COL_INK, 2)
	bg.content_margin_left = 0.0
	bg.content_margin_right = 0.0
	bg.content_margin_top = 0.0
	bg.content_margin_bottom = 0.0
	bar.add_theme_stylebox_override(&"background", bg)
	var fg := _flat(fill, fill, 0)
	fg.content_margin_left = 0.0
	fg.content_margin_right = 0.0
	fg.content_margin_top = 0.0
	fg.content_margin_bottom = 0.0
	bar.add_theme_stylebox_override(&"fill", fg)
	return bar


func _scale_factor() -> float:
	var view := DESIGN_SIZE
	if is_inside_tree():
		view = get_viewport().get_visible_rect().size
	var fit := minf(view.x / DESIGN_SIZE.x, view.y / DESIGN_SIZE.y)
	return clampf(fit, 0.75, 1.15) * hud_scale


func _layout() -> void:
	if not _built:
		return
	var s := _scale_factor()
	var view := DESIGN_SIZE
	if is_inside_tree():
		view = get_viewport().get_visible_rect().size
	_plate.position = Vector2(MARGIN, MARGIN)
	_plate.size = Vector2(300.0 * s, 84.0 * s)
	_name_label.add_theme_font_size_override(&"font_size", int(17.0 * s))
	_hp_label.add_theme_font_size_override(&"font_size", int(15.0 * s))
	(_pips as ShardPips).pip_size = 9.0 * s
	_pips.queue_redraw()
	var chip_w := minf(460.0 * s, view.x * 0.42)
	_chip.size = Vector2(chip_w, maxf(MIN_TOUCH * 0.8, 42.0 * s))
	_chip.position = Vector2((view.x - chip_w) * 0.5, MARGIN)
	_chip.add_theme_font_size_override(&"font_size", int(17.0 * s))
	var prompt_w := 300.0 * s
	var prompt_h := maxf(MIN_TOUCH, 56.0 * s)
	_prompt.size = Vector2(prompt_w, prompt_h)
	# Above thumbs/bottom edge.
	_prompt.position = Vector2((view.x - prompt_w) * 0.5, view.y - prompt_h - 96.0 * s)
	_prompt.pivot_offset = _prompt.size * 0.5
	_prompt.add_theme_font_size_override(&"font_size", int(19.0 * s))
	_toast.size = Vector2(view.x * 0.7, 30.0 * s)
	_toast.position = Vector2(view.x * 0.15, MARGIN + 54.0 * s)
	_toast.add_theme_font_size_override(&"font_size", int(18.0 * s))


## HP 0..1; fill turns terracotta under 30%, ghost bar lags behind damage.
func set_hp(fraction: float, text: String = "") -> void:
	_build()
	_hp_fraction = clampf(fraction, 0.0, 1.0)
	_hp_bar.value = _hp_fraction
	var fill := COL_TERRA if _hp_fraction < 0.30 else COL_MOSS
	var fg := _flat(fill, fill, 0)
	fg.content_margin_left = 0.0
	fg.content_margin_right = 0.0
	fg.content_margin_top = 0.0
	fg.content_margin_bottom = 0.0
	_hp_bar.add_theme_stylebox_override(&"fill", fg)
	if text != "":
		_hp_label.text = text
	if is_inside_tree() and _hp_ghost.value > _hp_fraction:
		(
			create_tween()
			. tween_property(_hp_ghost, "value", _hp_fraction, 0.55)
			. set_trans(Tween.TRANS_QUAD)
			. set_ease(Tween.EASE_OUT)
		)
	else:
		_hp_ghost.value = _hp_fraction


func set_shards(lit: int, total: int = SHARD_TOTAL) -> void:
	_build()
	_shards_total = clampi(total, 1, 24)
	_shards_lit = clampi(lit, 0, _shards_total)
	var pips := _pips as ShardPips
	pips.lit = _shards_lit
	pips.total = _shards_total
	pips.queue_redraw()


func set_objective(text: String) -> void:
	_build()
	if text == _objective:
		return
	_objective = text
	_chip.text = "◆  " + text
	_chip.visible = text != ""
	if is_inside_tree() and _chip.visible:
		_chip.modulate.a = 0.0
		var target_y := _chip.position.y
		_chip.position.y = target_y - 10.0
		var tween := create_tween().set_parallel(true)
		tween.tween_property(_chip, "modulate:a", 1.0, 0.25)
		(
			tween
			. tween_property(_chip, "position:y", target_y, 0.25)
			. set_trans(Tween.TRANS_QUAD)
			. set_ease(Tween.EASE_OUT)
		)


func show_interact(text: String) -> void:
	_build()
	_prompt.text = text
	if _prompt.visible:
		return
	_prompt.visible = true
	if not is_inside_tree():
		return
	_prompt.scale = Vector2.ONE * 0.85
	(
		create_tween()
		. tween_property(_prompt, "scale", Vector2.ONE, 0.18)
		. set_trans(Tween.TRANS_BACK)
		. set_ease(Tween.EASE_OUT)
	)
	if _pulse_tween != null and _pulse_tween.is_valid():
		_pulse_tween.kill()
	_pulse_tween = create_tween().set_loops()
	_pulse_tween.tween_property(_prompt, "scale", Vector2.ONE * 1.04, 0.7).set_trans(
		Tween.TRANS_SINE
	)
	_pulse_tween.tween_property(_prompt, "scale", Vector2.ONE, 0.7).set_trans(Tween.TRANS_SINE)


func hide_interact() -> void:
	_build()
	_prompt.visible = false
	if _pulse_tween != null and _pulse_tween.is_valid():
		_pulse_tween.kill()


func toast(text: String, seconds: float = 2.4) -> void:
	_build()
	_toast.text = text
	if not is_inside_tree():
		_toast.modulate.a = 1.0
		return
	if _toast_tween != null and _toast_tween.is_valid():
		_toast_tween.kill()
	_toast_tween = create_tween()
	_toast_tween.tween_property(_toast, "modulate:a", 1.0, 0.2)
	_toast_tween.tween_interval(maxf(0.2, seconds))
	_toast_tween.tween_property(_toast, "modulate:a", 0.0, 0.4)


func stats() -> Dictionary:
	_build()
	return {
		"status": STATUS,
		"hp_fraction": _hp_fraction,
		"shards": "%d/%d" % [_shards_lit, _shards_total],
		"objective": _objective,
		"prompt_visible": _prompt.visible,
		"plate_size": _plate.size,
		"prompt_height": _prompt.size.y,
		"scale_factor": _scale_factor(),
		# Flat styleboxes + 2 bars + pips: ~8 canvas draws, 0 textures.
		"draws_est": 8,
	}
