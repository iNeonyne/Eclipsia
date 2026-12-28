extends Control
## UI kit test scene (candidate, independent QC pending). Internal capture only.
const U := "res://assets/ui/"
func tex(p: String) -> Texture2D: return load(U + p)
func img(p: String, pos: Vector2, size: Vector2) -> TextureRect:
	var t := TextureRect.new(); t.texture = tex(p)
	t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; t.stretch_mode = TextureRect.STRETCH_SCALE
	t.position = pos; t.size = size
	t.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR; add_child(t); return t
func label(txt: String, pos: Vector2, col := Color(0.97, 0.98, 1), sz := 22) -> Label:
	var l := Label.new(); l.text = txt; l.position = pos
	l.add_theme_font_size_override("font_size", sz); l.add_theme_color_override("font_color", col)
	add_child(l); return l
func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var bg := ColorRect.new(); bg.color = Color(0.15, 0.125, 0.094) # UiKit.INK dark neutral (navy removed); bg.set_anchors_preset(Control.PRESET_FULL_RECT); add_child(bg)
	theme = load(U + "theme/eclipsia_ui_theme.tres")
	# HUD top-left: frame + bars (event-driven in production; static here)
	img("hud/hud_frame.png", Vector2(16, 12), Vector2(430, 108))
	img("portraits/portrait_elyra.png", Vector2(28, 22), Vector2(84, 84))
	img("bars/bar_hp_frame.png", Vector2(130, 30), Vector2(300, 26))
	img("bars/bar_hp_fill.png", Vector2(130, 30), Vector2(228, 26))
	img("bars/bar_energy_frame.png", Vector2(130, 62), Vector2(260, 20))
	img("bars/bar_energy_fill.png", Vector2(130, 62), Vector2(190, 20))
	img("bars/bar_ult_frame.png", Vector2(130, 88), Vector2(260, 22))
	img("bars/bar_ult_fill.png", Vector2(130, 88), Vector2(150, 22))
	label("ELYRA  Lv 3", Vector2(132, 4), Color(0.95, 0.85, 0.54), 20)
	# boss bar + compass
	img("bars/bar_boss_frame.png", Vector2(460, 128), Vector2(440, 32))
	img("bars/bar_boss_fill.png", Vector2(460, 128), Vector2(300, 32))
	label("CORRUPTED REMNANT", Vector2(580, 100), Color(1, 0.75, 0.72), 20)
	img("hud/compass_strip.png", Vector2(480, 16), Vector2(420, 52))
	img("markers/marker_sanctuary_marker.png", Vector2(650, 26), Vector2(32, 32))
	img("markers/marker_quest.png", Vector2(770, 26), Vector2(32, 32))
	# minimap top-right
	img("screens/map_west.png", Vector2(1010, 16), Vector2(240, 150))
	img("hud/minimap_frame_square.png", Vector2(1010, 16), Vector2(240, 150))
	img("markers/marker_player_marker.png", Vector2(1112, 76), Vector2(36, 36))
	# joystick + skill buttons (touch targets >=64dp at 720p ref)
	img("hud/joystick_base.png", Vector2(36, 500), Vector2(170, 170))
	img("hud/joystick_knob.png", Vector2(86, 550), Vector2(70, 70))
	var skills := ["icon_dual_blades", "icon_dawnbrand", "icon_skill_locked", "icon_ult_locked"]
	for i in skills.size():
		var p := Vector2(1010 + (i % 2) * 138, 400 + (i / 2) * 138)
		img("buttons/button_round_normal.png", p, Vector2(128, 128))
		img("icons/" + skills[i] + ".png", p + Vector2(24, 24), Vector2(80, 80))
	img("buttons/button_round_small_normal.png", Vector2(880, 560), Vector2(96, 96))
	img("icons/icon_dash.png", Vector2(898, 578), Vector2(60, 60))
	# dialogue bottom-centre
	img("panels/dialogue_box.png", Vector2(270, 566), Vector2(580, 132))
	img("portraits/portrait_nia.png", Vector2(292, 580), Vector2(104, 104))
	img("panels/nameplate.png", Vector2(420, 540), Vector2(170, 44))
	label("NIA", Vector2(478, 550), Color(0.95, 0.85, 0.54), 22)
	label("You came from the crater...\nare you hurt?", Vector2(424, 606), Color(0.15, 0.13, 0.09), 24)
	# menu buttons left-centre (theme 9-slice proof)
	var names := ["Continue", "Sanctuary", "Settings"]
	for i in names.size():
		var b := Button.new(); b.text = names[i]; b.position = Vector2(36, 180 + i * 84); b.size = Vector2(250, 68)
		add_child(b)
		if i == 0: b.grab_focus()
	label("UI KIT TEST - candidate", Vector2(1036, 176), Color(0.95, 0.85, 0.54), 18)
