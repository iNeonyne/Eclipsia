extends Node2D
## Eclipsia arena (Blazium) — moved from Unity SimpleArena proof 2026-12-29.
## Whole-sprite chibi Elyra, 8-dir idle/walk, run E/W, dummy + RED telegraph,
## PtDesigns props, mobile joystick + ATK/DASH. No weapon/VFX (parked by user).
## Candidate proof only: Chapter 1 NOT READY, Gate 1A 0/18, final art 0.

const DIRS := ["south", "south-east", "east", "north-east", "north", "north-west", "west", "south-west"]
const WALK_SPEED := 260.0
const RUN_SPEED := 430.0
const ARENA_CENTER := Vector2(640, 420)
const ARENA_RADII := Vector2(520, 240)

var state := "home"
var player: AnimatedSprite2D
var player_pos := Vector2(640, 500)
var facing := 0 # index into DIRS, 0 = south
var dummy: Sprite2D
var telegraph: Sprite2D
var status_label: Label
var home_root: Node2D
var arena_root: Node2D
var hud: CanvasLayer
var joy_base := Vector2.ZERO
var joy_vec := Vector2.ZERO
var joy_id := -1
var joy_draw_base: ColorRect
var joy_draw_knob: ColorRect
var dash_time := 0.0
var dash_dir := Vector2.DOWN
var atk_flash := 0.0
var time := 0.0
var shot_mode := ""
var shot_frames := 0
var btn_home: Button
var btn_atk: Button
var btn_dash: Button
var ground_sprite: Sprite2D
var home_bg: Sprite2D
var content: Dictionary = {}
var update_label: Label


func _load_content() -> void:
	# Content that small PCK patches can override without a new APK.
	content = {"home_note": "", "status_note": "Arena proof — walk / run / dash"}
	if FileAccess.file_exists("res://update_content.json"):
		var json := JSON.new()
		if json.parse(FileAccess.get_file_as_string("res://update_content.json")) == OK \
				and json.data is Dictionary:
			content = json.data


func _ready() -> void:
	_load_content()
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--shot="):
			shot_mode = arg.trim_prefix("--shot=")
	_build_home()
	_build_arena()
	_show_home()
	if shot_mode == "arena":
		_show_arena()
		player_pos = Vector2(560, 520)
		facing = 2
		_play("walk_east")


func _tex(path: String) -> Texture2D:
	return load(path) as Texture2D


func _sprite(parent: Node, path: String, pos: Vector2, scale := Vector2.ONE, centered := true) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = _tex(path)
	s.position = pos
	s.scale = scale
	s.centered = centered
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	parent.add_child(s)
	return s


func _label(parent: Node, text: String, pos: Vector2, size: int, color := Color.WHITE) -> Label:
	var l := Label.new()
	l.text = text
	l.position = pos
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.8))
	l.add_theme_constant_override("shadow_offset_x", 2)
	l.add_theme_constant_override("shadow_offset_y", 2)
	parent.add_child(l)
	return l


func _button(parent: Node, text: String, rect: Rect2, callable: Callable) -> Button:
	var b := Button.new()
	b.text = text
	b.position = rect.position
	b.size = rect.size
	b.add_theme_font_size_override("font_size", 28)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.10, 0.06, 0.20, 0.92)
	sb.border_color = Color(0.85, 0.68, 0.30)
	sb.set_border_width_all(3)
	sb.set_corner_radius_all(10)
	b.add_theme_stylebox_override("normal", sb)
	var sb2 := sb.duplicate() as StyleBoxFlat
	sb2.bg_color = Color(0.30, 0.16, 0.48, 0.95)
	b.add_theme_stylebox_override("hover", sb2)
	b.add_theme_stylebox_override("pressed", sb2)
	b.focus_mode = Control.FOCUS_NONE
	b.pressed.connect(callable)
	parent.add_child(b)
	return b


func _build_home() -> void:
	home_root = Node2D.new()
	add_child(home_root)
	home_bg = _sprite(home_root, "res://assets/ui/home_bg.png", Vector2.ZERO, Vector2.ONE, false)
	_sprite(home_root, "res://assets/ui/elyra_chibi_front.png", Vector2(980, 390), Vector2(0.85, 0.85))
	_label(home_root, "ECLIPSIA", Vector2(90, 90), 84, Color(0.95, 0.88, 0.65))
	_label(home_root, "Arena  •  Blazium proof", Vector2(96, 190), 32, Color(0.85, 0.80, 1.0))
	_button(home_root, "START ARENA", Rect2(96, 300, 320, 72), _show_arena)
	_label(home_root, "Move: joystick / WASD   Dash: DASH / Space   Attack: ATK / J", Vector2(96, 410), 22)
	_button(home_root, "CHECK UPDATES", Rect2(96, 460, 320, 60), _check_updates)
	update_label = _label(home_root, String(content.get("home_note", "")), Vector2(96, 540), 22, Color(0.75, 0.95, 0.85))
	_label(home_root, "v0.1.0-arena-preview.2  •  candidate, not Chapter 1", Vector2(96, 650), 20, Color(0.8, 0.8, 0.85))


func _prop(path: String, pos: Vector2, scale: float) -> Sprite2D:
	var s := _sprite(arena_root, path, pos, Vector2(scale, scale))
	s.z_index = int(pos.y)
	return s


func _build_arena() -> void:
	arena_root = Node2D.new()
	add_child(arena_root)
	ground_sprite = _sprite(arena_root, "res://assets/props/arena_ground.png", Vector2.ZERO, Vector2.ONE, false)
	ground_sprite.z_index = -1000
	# Back props (Y-sorted by feet y)
	_prop("res://assets/props/house.png", Vector2(300, 210), 0.95)
	_prop("res://assets/props/tree_a.png", Vector2(105, 250), 1.0)
	_prop("res://assets/props/tree_b.png", Vector2(1150, 240), 1.0)
	_prop("res://assets/props/pt_market_stall.png", Vector2(520, 230), 0.9)
	_prop("res://assets/props/pt_stone_fountain.png", Vector2(770, 225), 0.9)
	_prop("res://assets/props/pt_signpost.png", Vector2(360, 600), 0.65)
	_prop("res://assets/props/pt_rain_barrel.png", Vector2(1010, 600), 0.65)
	_prop("res://assets/props/tree_a.png", Vector2(180, 620), 1.05)
	# Dummy + RED telegraph (RED reserved for telegraphs)
	telegraph = _sprite(arena_root, "res://assets/props/telegraph.png", Vector2(880, 470), Vector2(1.1, 1.1))
	telegraph.z_index = 400
	dummy = _sprite(arena_root, "res://assets/props/dummy.png", Vector2(880, 400), Vector2(0.95, 0.95))
	dummy.z_index = 470
	# Player
	player = AnimatedSprite2D.new()
	player.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	player.sprite_frames = _make_frames()
	player.scale = Vector2(1.25, 1.25) # figure ~122px -> ~152px at 720p
	arena_root.add_child(player)
	# HUD
	hud = CanvasLayer.new()
	add_child(hud)
	_label(hud, "ELYRA  HP 100/100", Vector2(24, 18), 26, Color(0.95, 0.9, 0.7))
	status_label = _label(hud, String(content.get("status_note", "Arena proof")), Vector2(24, 52), 20, Color(0.9, 0.9, 0.95))
	btn_home = _button(hud, "HOME", Rect2(1130, 16, 126, 52), _show_home)
	btn_atk = _button(hud, "ATK", Rect2(1060, 560, 92, 92), _attack)
	btn_dash = _button(hud, "DASH", Rect2(1164, 560, 92, 92), _dash)
	joy_draw_base = ColorRect.new()
	joy_draw_base.color = Color(1, 1, 1, 0.15)
	joy_draw_base.size = Vector2(140, 140)
	joy_draw_base.visible = false
	hud.add_child(joy_draw_base)
	joy_draw_knob = ColorRect.new()
	joy_draw_knob.color = Color(1, 1, 1, 0.35)
	joy_draw_knob.size = Vector2(56, 56)
	joy_draw_knob.visible = false
	hud.add_child(joy_draw_knob)


func _make_frames() -> SpriteFrames:
	var frames := SpriteFrames.new()
	frames.remove_animation("default")
	for dir_name in DIRS:
		frames.add_animation("idle_" + dir_name)
		frames.set_animation_speed("idle_" + dir_name, 1.0)
		frames.add_frame("idle_" + dir_name, _tex("res://assets/elyra/idle/%s.png" % dir_name))
		frames.add_animation("walk_" + dir_name)
		frames.set_animation_speed("walk_" + dir_name, 10.0)
		frames.set_animation_loop("walk_" + dir_name, true)
		for i in 8:
			frames.add_frame("walk_" + dir_name, _tex("res://assets/elyra/walk/%s/frame_%03d.png" % [dir_name, i]))
	frames.add_animation("run_east")
	frames.set_animation_speed("run_east", 14.0)
	frames.set_animation_loop("run_east", true)
	for i in 8:
		frames.add_frame("run_east", _tex("res://assets/elyra/run/frame_%03d.png" % i))
	return frames


func _show_home() -> void:
	state = "home"
	home_root.visible = true
	arena_root.visible = false
	hud.visible = false


func _show_arena() -> void:
	state = "arena"
	home_root.visible = false
	arena_root.visible = true
	hud.visible = true
	player_pos = Vector2(640, 520)
	facing = 0
	_play("idle_south")


func _play(anim: String) -> void:
	if player.animation != anim or not player.is_playing():
		player.play(anim)


func _attack() -> void:
	if state != "arena":
		return
	if player_pos.distance_to(Vector2(880, 470)) < 240.0:
		atk_flash = 0.25
		status_label.text = "Hit dummy! (no weapon/VFX yet)"
	else:
		status_label.text = "Too far — move closer to dummy"


func _dash() -> void:
	if state != "arena" or dash_time > 0.0:
		return
	dash_time = 0.22
	dash_dir = _input_vec().normalized()
	if dash_dir == Vector2.ZERO:
		dash_dir = _facing_vec()


func _facing_vec() -> Vector2:
	# DIRS[0]=south(down), then clockwise in screen space (y down)
	var table: Array[Vector2] = [Vector2.DOWN, Vector2(1, 1), Vector2.RIGHT, Vector2(1, -1),
		Vector2.UP, Vector2(-1, -1), Vector2.LEFT, Vector2(-1, 1)]
	return table[facing].normalized()


func _input_vec() -> Vector2:
	var v := Vector2.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
		v.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
		v.x += 1
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
		v.y -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
		v.y += 1
	if v == Vector2.ZERO:
		v = joy_vec
	return v.normalized() if v.length() > 1.0 else v


func _unhandled_input(event: InputEvent) -> void:
	if state != "arena":
		return
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and t.position.x < get_viewport_rect().size.x * 0.5 and joy_id == -1:
			joy_id = t.index
			joy_base = t.position
			joy_vec = Vector2.ZERO
			joy_draw_base.visible = true
			joy_draw_knob.visible = true
			joy_draw_base.position = joy_base - Vector2(70, 70)
			joy_draw_knob.position = joy_base - Vector2(28, 28)
		elif not t.pressed and t.index == joy_id:
			joy_id = -1
			joy_vec = Vector2.ZERO
			joy_draw_base.visible = false
			joy_draw_knob.visible = false
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if d.index == joy_id:
			var off := d.position - joy_base
			joy_vec = (off / 60.0).limit_length(1.0)
			if joy_vec.length() < 0.18:
				joy_vec = Vector2.ZERO
			joy_draw_knob.position = joy_base + off.limit_length(55.0) - Vector2(28, 28)
	elif event is InputEventKey and event.pressed and not event.echo:
		if event.keycode == KEY_SPACE or event.keycode == KEY_K:
			_dash()
		elif event.keycode == KEY_J:
			_attack()
		elif event.keycode == KEY_ESCAPE:
			_show_home()


func _layout() -> void:
	var w := get_viewport_rect().size.x
	var h := get_viewport_rect().size.y
	var off := maxf(0.0, (w - 1280.0) * 0.5)
	arena_root.position.x = off
	home_root.position.x = off
	if ground_sprite:
		ground_sprite.position.x = -off
		ground_sprite.scale = Vector2(maxf(1.0, w / 1280.0), maxf(1.0, h / 720.0))
	if home_bg:
		home_bg.position.x = -off
		var bs := home_bg.texture.get_size()
		home_bg.scale = Vector2(maxf(w, 1280.0) / bs.x, maxf(h, 720.0) / bs.y)
	if btn_home:
		btn_home.position.x = w - 150.0
		btn_atk.position = Vector2(w - 220.0, h - 160.0)
		btn_dash.position = Vector2(w - 116.0, h - 160.0)


func _process(delta: float) -> void:
	time += delta
	_layout()
	if shot_mode != "":
		shot_frames += 1
		if shot_frames == 30:
			var img := get_viewport().get_texture().get_image()
			img.save_png(OS.get_user_data_dir() + "/shot_" + shot_mode + ".png")
			print("SHOT_SAVED ", shot_mode, " ", img.get_size())
			get_tree().quit()
	if state != "arena":
		return
	telegraph.scale = Vector2.ONE * (1.05 + 0.10 * sin(time * 4.0))
	telegraph.modulate.a = 0.75 + 0.25 * sin(time * 4.0)
	if atk_flash > 0.0:
		atk_flash -= delta
		dummy.modulate = Color(2.0, 0.6, 0.6)
	else:
		dummy.modulate = Color.WHITE
	var v := _input_vec()
	var running := Input.is_key_pressed(KEY_SHIFT) or joy_vec.length() > 0.92
	if dash_time > 0.0:
		dash_time -= delta
		player_pos += dash_dir * 900.0 * delta
	elif v != Vector2.ZERO:
		var speed := RUN_SPEED if running else WALK_SPEED
		player_pos += Vector2(v.x, v.y * 0.78) * speed * delta # high top-down foreshorten
		# facing: angle -> 8 dirs, DIRS[0]=south
		var ang := rad_to_deg(atan2(v.x, v.y)) # 0=south, 90=east
		facing = int(round(ang / 45.0)) % 8
		if facing < 0:
			facing += 8
		if running and (facing == 2 or facing == 6):
			player.flip_h = facing == 6
			_play("run_east")
		else:
			player.flip_h = false
			_play("walk_" + DIRS[facing])
	else:
		player.flip_h = false
		_play("idle_" + DIRS[facing])
	# clamp inside arena ellipse
	var rel := (player_pos - ARENA_CENTER) / ARENA_RADII
	if rel.length() > 1.0:
		player_pos = ARENA_CENTER + rel.normalized() * ARENA_RADII
	player.position = player_pos + Vector2(0, -76) # feet pivot near cell bottom
	player.z_index = int(player_pos.y)


func _check_updates() -> void:
	var updater := get_node_or_null("/root/Updater")
	if updater == null:
		update_label.text = "Updater not available in this build."
		return
	update_label.text = "Checking GitHub for a small patch..."
	if not updater.update_failed.is_connected(_on_update_failed):
		updater.update_failed.connect(_on_update_failed)
	if not updater.update_available.is_connected(_on_update_available):
		updater.update_available.connect(_on_update_available)
	updater.check_for_update()


func _on_update_failed(reason: String) -> void:
	if is_instance_valid(update_label):
		update_label.text = "Update check: " + reason


func _on_update_available(patch_version: int, size_bytes: int) -> void:
	if is_instance_valid(update_label):
		update_label.text = "Patch v%d available (%d KB) - see prompt." % [patch_version, size_bytes / 1024]
