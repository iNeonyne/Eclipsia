extends Node3D
## demo-dialogue1 scratch: Area3D interact trigger + custom balloon over
## Dialogue Manager 4.3.0. No characters — the mover is a labelled proxy box.
## Interactive: WASD/arrows move, E talks when the prompt shows.
## Proof:  blazium --path . -- --proof=/abs/dir
##   scripted walk-in -> prompt -> talk -> choice -> mutation -> end,
##   captures 640x360 frames per stage, asserts each step, quits 0/1.

const Balloon := preload("res://dialogue_balloon.gd")
const SIGN_POS := Vector3(0.0, 0.0, 0.0)
const PROXY_START := Vector3(-4.2, 0.45, 0.6)

var _proxy: CharacterBody3D
var _prompt: Label
var _hud: Label
var _in_trigger: bool = false
var _balloon: CanvasLayer = null
var _proof_dir: String = ""
var _proof_walking: bool = false
var _failures: Array[String] = []
var _lines_seen: Array[String] = []


func _ready() -> void:
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--proof="):
			_proof_dir = arg.trim_prefix("--proof=")
	_build_world()
	_build_ui()
	print("DEMO dialogue1 ready proof=", _proof_dir != "",
		" window=", get_window().size,
		" renderer=", RenderingServer.get_current_rendering_method())
	if _proof_dir != "":
		_run_proof()


func _box(parent: Node, pos: Vector3, size: Vector3, color: Color, rot_y: float = 0.0) -> MeshInstance3D:
	var mesh := BoxMesh.new()
	mesh.size = size
	var mat := StandardMaterial3D.new()
	mat.albedo_color = color
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_PER_PIXEL
	mesh.material = mat
	var inst := MeshInstance3D.new()
	inst.mesh = mesh
	inst.position = pos
	inst.rotation.y = rot_y
	parent.add_child(inst)
	return inst


func _build_world() -> void:
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color("#9db8b2")
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color("#cfd8c8")
	e.ambient_light_energy = 0.75
	env.environment = e
	add_child(env)

	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.light_energy = 1.1
	sun.shadow_enabled = true
	add_child(sun)

	var rig := Node3D.new()
	rig.position = Vector3(-0.6, 0.6, 0.2)
	rig.rotation_degrees = Vector3(-30, 45, 0) # dimetric-ish, matches game3d proof
	add_child(rig)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 6.4
	cam.position = Vector3(0, 0, 40)
	cam.far = 120.0
	cam.current = true
	rig.add_child(cam)

	_box(self, Vector3(0, -0.26, 0), Vector3(26, 0.5, 26), Color("#72751b")) # grass
	for i in range(9): # dirt path to the sign
		_box(self, Vector3(-4.4 + i * 0.62, 0.02, 0.6 - i * 0.07),
			Vector3(0.66, 0.05, 0.66), Color("#9a7f56") if i % 2 == 0 else Color("#8d7350"))
	_box(self, Vector3(2.6, 0.5, -2.4), Vector3(1.6, 1.0, 1.2), Color("#878579")) # stones
	_box(self, Vector3(-3.4, 0.35, -2.8), Vector3(0.5, 0.7, 0.5), Color("#4f6423")) # bush blocks
	_box(self, Vector3(3.8, 0.35, 1.8), Vector3(0.6, 0.7, 0.6), Color("#687c2c"))

	# Signpost prop (boxes only, no character): post + two boards + cap.
	_box(self, SIGN_POS + Vector3(0, 0.75, 0), Vector3(0.14, 1.5, 0.14), Color("#50351f"))
	_box(self, SIGN_POS + Vector3(-0.28, 1.32, 0), Vector3(0.95, 0.24, 0.07), Color("#8a6238"), 0.12)
	_box(self, SIGN_POS + Vector3(0.3, 1.02, 0), Vector3(0.95, 0.24, 0.07), Color("#7a5630"), -0.1)
	_box(self, SIGN_POS + Vector3(0, 1.58, 0), Vector3(0.3, 0.1, 0.3), Color("#9c4034"))

	# Interact trigger around the signpost.
	var area := Area3D.new()
	area.name = "SignTrigger"
	area.position = SIGN_POS
	var shape := CollisionShape3D.new()
	var cyl := CylinderShape3D.new()
	cyl.radius = 1.5
	cyl.height = 2.0
	shape.shape = cyl
	shape.position = Vector3(0, 1.0, 0)
	area.add_child(shape)
	add_child(area)
	area.body_entered.connect(func(body: Node3D) -> void:
		if body == _proxy:
			_in_trigger = true
			_update_prompt())
	area.body_exited.connect(func(body: Node3D) -> void:
		if body == _proxy:
			_in_trigger = false
			_update_prompt())

	# Mover proxy — deliberately a plain box, NOT a character.
	_proxy = CharacterBody3D.new()
	_proxy.name = "Proxy"
	_proxy.position = PROXY_START
	var pshape := CollisionShape3D.new()
	var capsule := CapsuleShape3D.new()
	capsule.radius = 0.28
	capsule.height = 0.9
	pshape.shape = capsule
	_proxy.add_child(pshape)
	_box(_proxy, Vector3.ZERO, Vector3(0.5, 0.9, 0.5), Color("#6b3fa0"))
	_box(_proxy, Vector3(0, 0.32, -0.26), Vector3(0.34, 0.12, 0.04), Color("#e6d7b4")) # facing marker
	add_child(_proxy)


func _build_ui() -> void:
	var layer := CanvasLayer.new()
	layer.layer = 5
	add_child(layer)
	_hud = Label.new()
	_hud.position = Vector2(10, 8)
	_hud.add_theme_color_override("font_color", Color("#2c1c0e"))
	_hud.add_theme_font_size_override("font_size", 13)
	layer.add_child(_hud)
	_prompt = Label.new()
	_prompt.text = "[E]  Read the signpost"
	_prompt.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	_prompt.position = Vector2(-90, -150)
	_prompt.size = Vector2(180, 24)
	_prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_prompt.add_theme_color_override("font_color", Color("#e6d7b4"))
	_prompt.add_theme_color_override("font_shadow_color", Color("#4f2913"))
	_prompt.add_theme_constant_override("shadow_offset_x", 2)
	_prompt.add_theme_constant_override("shadow_offset_y", 2)
	_prompt.add_theme_font_size_override("font_size", 16)
	layer.add_child(_prompt)
	_update_prompt()
	_update_hud()


func _update_prompt() -> void:
	if _prompt:
		_prompt.visible = _in_trigger and _balloon == null


func _update_hud() -> void:
	if _hud:
		_hud.text = "demo-dialogue1 (scratch)  proxy box, no character\nGameState: visits=%d  read_sign=%s" % [
			GameState.visits, str(GameState.read_sign)]


func _talk() -> void:
	if _balloon != null or not _in_trigger:
		return
	var resource: DialogueResource = load("res://signpost.dialogue")
	_balloon = Balloon.new()
	_balloon.line_shown.connect(func(line: DialogueLine) -> void:
		_lines_seen.append(line.character + ": " + line.text)
		print("LINE ", line.character, ": ", line.text,
			" responses=", line.responses.size()))
	_balloon.finished.connect(func() -> void:
		_balloon = null
		_update_prompt()
		_update_hud()
		print("DIALOGUE finished visits=", GameState.visits,
			" read_sign=", GameState.read_sign))
	DialogueManager.show_dialogue_balloon_scene(_balloon, resource, "start", [GameState])
	_update_prompt()


func _physics_process(_delta: float) -> void:
	if _balloon != null:
		_proxy.velocity = Vector3.ZERO
		return
	if _proof_dir != "":
		if _proof_walking:
			_proxy.velocity = Vector3(2.2, 0, -0.25)
			_proxy.move_and_slide()
			_proxy.position.y = 0.45
		return
	var input_dir := Vector2(
		float(Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT))
		- float(Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT)),
		float(Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN))
		- float(Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP)))
	# Screen-relative on the dimetric ground plane.
	var move := (Vector3(1, 0, -1) * input_dir.x + Vector3(1, 0, 1) * input_dir.y)
	_proxy.velocity = move.normalized() * 2.6 if move.length() > 0.01 else Vector3.ZERO
	_proxy.move_and_slide()
	_proxy.position.y = 0.45


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo and event.keycode == KEY_E:
		if _balloon != null:
			_balloon.advance()
		else:
			_talk()


# --- proof harness -------------------------------------------------------

func _check(cond: bool, label: String) -> void:
	print("CHECK ", "PASS " if cond else "FAIL ", label)
	if not cond:
		_failures.append(label)


func _capture(name: String) -> void:
	await RenderingServer.frame_post_draw
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var path := _proof_dir.path_join(name)
	var err := img.save_png(path)
	print("FRAME ", name, " size=", img.get_size(), " err=", err)
	_check(err == OK and img.get_size() == Vector2i(640, 360), "frame " + name + " is 640x360")


func _wait(sec: float) -> void:
	await get_tree().create_timer(sec).timeout


func _run_proof() -> void:
	# 01 approach: proxy walking, no prompt yet
	_proof_walking = true
	await _wait(0.55)
	await _capture("01-approach.png")
	# walk until the Area3D trigger fires (bounded)
	var waited := 0.0
	while not _in_trigger and waited < 8.0:
		await _wait(0.1)
		waited += 0.1
	_proof_walking = false
	_proxy.velocity = Vector3.ZERO
	_check(_in_trigger, "proxy entered signpost trigger")
	_check(_prompt.visible, "prompt visible inside trigger")
	await _capture("02-prompt.png")
	# open dialogue; capture mid-typewriter
	await _wait(0.4)
	_talk()
	_check(_balloon != null, "balloon opened from trigger")
	await _wait(0.8)
	await _capture("03-dialogue-typing.png")
	_balloon.advance() # complete typing -> responses appear
	await _wait(0.4)
	var line: DialogueLine = _balloon.current_line()
	_check(line != null and line.responses.size() == 2, "two responses offered")
	await _capture("04-choices.png")
	_balloon.choose(0) # read the smaller carving -> mutation branch
	await _wait(2.2) # let the branch line finish typing
	await _capture("05-branch-line.png")
	if _balloon != null and _balloon.is_typing():
		_balloon.advance()
	await _wait(0.3)
	if _balloon != null:
		_balloon.advance() # -> END
	await _wait(0.6)
	_check(_balloon == null, "balloon closed at END")
	_check(GameState.read_sign, "mutation GameState.read_sign=true applied")
	_check(GameState.visits == 1, "mutation GameState.visits=1 applied")
	await _capture("06-ended-state.png")
	# re-talk: conditional line must reflect read_sign
	await _wait(0.4)
	_talk()
	await _wait(2.0)
	var last := _lines_seen[_lines_seen.size() - 1] if _lines_seen.size() > 0 else ""
	_check(last.contains("familiar"), "second talk shows conditional line: " + last)
	await _capture("07-second-talk-conditional.png")
	_finish_proof()


func _finish_proof() -> void:
	if _failures.is_empty():
		print("PROOF PASS demo-dialogue1 lines=", _lines_seen.size())
		get_tree().quit(0)
	else:
		print("PROOF FAIL demo-dialogue1 failures=", _failures)
		get_tree().quit(1)
