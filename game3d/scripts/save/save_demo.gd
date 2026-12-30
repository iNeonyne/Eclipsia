extends Node3D
## Save-system demo/proof scene (candidate, no characters — marker box only).
## Proves in-engine at 640x360: reset -> save slot (position+flags) ->
## scramble marker/flags -> load restores both -> capture -> reset+verify.
## Interactive: WASD/arrows move marker, 1/2/3 pick slot, F5 save,
## F9 load, Delete reset slot, F/G/H toggle the three demo flags.
## CLI: --out=/abs/path.png [--slot=1]  (omit --out = interactive)
## Demo saves live in user://saves_demo so real user://saves is never touched.

const FLAG_NAMES := ["gate_open", "shrine_lit", "bridge_crossed"]
const SAVE_POS := Vector3(2.6, 0.0, -1.4)
const SAVE_YAW := 0.8
const SCRAMBLE_POS := Vector3(-3.4, 0.0, 2.2)

var saves := SaveSystem.new("user://saves_demo")
var slot := 1
var flags := {"gate_open": true, "shrine_lit": true, "bridge_crossed": false}
var marker: MeshInstance3D
var pillars := {}
var log_lines: Array[String] = []
var status_label: Label
var out_path := ""


func _ready() -> void:
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--out="):
			out_path = arg.trim_prefix("--out=")
		elif arg.begins_with("--slot="):
			slot = clampi(int(arg.trim_prefix("--slot=")), 0, SaveSystem.SLOT_COUNT - 1)
	get_window().size = Vector2i(640, 360)
	_build_world()
	_build_hud()
	if out_path != "":
		await _run_proof()
	else:
		_log("interactive: move WASD, F5 save, F9 load, Del reset, F/G/H flags")
		_refresh()


func _mat(color: Color, emission := 0.0) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED if emission > 0.0 \
			else BaseMaterial3D.SHADING_MODE_PER_PIXEL
	if emission > 0.0:
		m.emission_enabled = true
		m.emission = color
		m.emission_energy_multiplier = emission
	return m


func _box(pos: Vector3, size: Vector3, color: Color, emission := 0.0) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := BoxMesh.new()
	mesh.size = size
	mi.mesh = mesh
	mi.material_override = _mat(color, emission)
	mi.position = pos
	add_child(mi)
	return mi


func _build_world() -> void:
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color("#2e3a3a")
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.75, 0.78, 0.82)
	env.ambient_light_energy = 0.7
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.light_energy = 1.2
	sun.shadow_enabled = true
	add_child(sun)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 9.0
	cam.position = Vector3(8, 8, 8)
	cam.current = true
	add_child(cam)
	cam.look_at(Vector3(-2.2, 0, -2.2))  # shift world down-right, clear of HUD

	_box(Vector3(0, -0.26, 0), Vector3(14, 0.5, 10), Color("#5c6626"))  # ground
	_box(Vector3(0, 0.02, 0.6), Vector3(11, 0.06, 1.4), Color("#9a7f56"))  # path
	for i in range(-5, 6):  # grid ticks so position change is readable
		_box(Vector3(i, 0.03, -3.2), Vector3(0.08, 0.06, 0.5), Color("#e6d7b4"))
	# Flag pillars: lit = flag true, grey = false. Labels via HUD legend order.
	var pillar_colors := [Color("#e8b23a"), Color("#4fc3d9"), Color("#c95d8f")]
	for i in FLAG_NAMES.size():
		var p := _box(Vector3(-3.6 + i * 3.6, 0.9, -3.6), Vector3(0.55, 1.8, 0.55),
				pillar_colors[i], 1.0)
		pillars[FLAG_NAMES[i]] = {"node": p, "color": pillar_colors[i]}
		_box(Vector3(-3.6 + i * 3.6, 0.15, -3.6), Vector3(0.9, 0.3, 0.9), Color("#878579"))
	# Player marker (NOT a character): glowing box + nose cone showing yaw.
	marker = _box(SAVE_POS + Vector3(0, 0.55, 0), Vector3(0.55, 1.1, 0.55),
			Color("#f2ead8"), 0.6)
	marker.rotation.y = SAVE_YAW
	var nose := MeshInstance3D.new()
	var prism := PrismMesh.new()
	prism.size = Vector3(0.4, 0.4, 0.7)
	nose.mesh = prism
	nose.material_override = _mat(Color("#9c4034"), 0.8)
	nose.position = Vector3(0, 0.25, -0.55)
	marker.add_child(nose)
	_refresh_pillars()


func _build_hud() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var panel := PanelContainer.new()
	panel.position = Vector2(8, 8)
	var style := StyleBoxFlat.new()
	style.bg_color = Color(0.08, 0.09, 0.1, 0.82)
	style.set_corner_radius_all(6)
	style.set_content_margin_all(10)
	panel.add_theme_stylebox_override("panel", style)
	layer.add_child(panel)
	status_label = Label.new()
	status_label.add_theme_font_size_override("font_size", 13)
	status_label.add_theme_color_override("font_color", Color("#f2ead8"))
	panel.add_child(status_label)


func _log(line: String) -> void:
	log_lines.append(line)
	print("SAVE-DEMO ", line)
	if log_lines.size() > 5:
		log_lines.pop_front()


func _refresh_pillars() -> void:
	for name in FLAG_NAMES:
		var entry: Dictionary = pillars[name]
		var lit: bool = flags.get(name, false)
		(entry["node"] as MeshInstance3D).material_override = \
				_mat(entry["color"], 1.0) if lit else _mat(Color("#5a5a55"))


func _refresh() -> void:
	_refresh_pillars()
	var pos := marker.position - Vector3(0, 0.55, 0)
	var info := saves.slot_info(slot)
	var slot_text := "empty" if not info["exists"] else \
			("%s flags_set=%d" % [info["scene_id"], int(info["flags_set"])]) \
			if info["ok"] else "unreadable"
	status_label.text = "SAVE DEMO  slot %d/%d [%s]  (user://saves_demo)\n" % [
			slot + 1, SaveSystem.SLOT_COUNT, slot_text] \
		+ "marker pos (%.2f, %.2f, %.2f) yaw %.2f\n" % [pos.x, pos.y, pos.z, marker.rotation.y] \
		+ "flags: gate_open=%s shrine_lit=%s bridge_crossed=%s\n" % [
			flags["gate_open"], flags["shrine_lit"], flags["bridge_crossed"]] \
		+ "pillars L->R: gate / shrine / bridge   F5 save  F9 load  Del reset\n" \
		+ "\n".join(log_lines)


func _apply_state(data: Dictionary) -> void:
	marker.position = SaveSystem.state_position(data) + Vector3(0, 0.55, 0)
	marker.rotation.y = float(data["player_yaw"])
	flags = (data["flags"] as Dictionary).duplicate(true)
	for name in FLAG_NAMES:
		if not flags.has(name):
			flags[name] = false


func _do_save() -> Dictionary:
	var pos := marker.position - Vector3(0, 0.55, 0)
	return saves.save_slot(slot, SaveSystem.make_state(pos, marker.rotation.y, flags))


func _do_load() -> Dictionary:
	var r := saves.load_slot(slot)
	if r["ok"]:
		_apply_state(r["data"])
	return r


func _run_proof() -> void:
	var failures := 0
	var r := saves.reset_slot(slot)
	_log("1 reset slot %d ok=%s" % [slot + 1, r["ok"]])
	failures += 0 if r["ok"] and not saves.has_save(slot) else 1

	marker.position = SAVE_POS + Vector3(0, 0.55, 0)
	marker.rotation.y = SAVE_YAW
	flags = {"gate_open": true, "shrine_lit": true, "bridge_crossed": false}
	r = _do_save()
	_log("2 saved pos=%s gate+shrine ok=%s" % [SAVE_POS, r["ok"]])
	failures += 0 if r["ok"] else 1

	marker.position = SCRAMBLE_POS + Vector3(0, 0.55, 0)
	marker.rotation.y = -2.0
	flags = {"gate_open": false, "shrine_lit": false, "bridge_crossed": true}
	_log("3 scrambled pos=%s bridge-only" % SCRAMBLE_POS)
	_refresh()
	for i in 10:
		await get_tree().process_frame

	r = _do_load()
	var restored_pos := marker.position - Vector3(0, 0.55, 0)
	var restored: bool = r["ok"] and restored_pos.is_equal_approx(SAVE_POS) \
			and is_equal_approx(marker.rotation.y, SAVE_YAW) \
			and flags["gate_open"] == true and flags["shrine_lit"] == true \
			and flags["bridge_crossed"] == false
	_log("4 loaded ok=%s restored=%s pos=%s" % [r["ok"], restored, restored_pos])
	failures += 0 if restored else 1
	_refresh()

	for i in 30:
		await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var size_ok := img.get_size() == Vector2i(640, 360)
	var save_err := img.save_png(out_path)
	_log("5 still size=%s err=%d out=%s" % [img.get_size(), save_err, out_path])
	failures += 0 if size_ok and save_err == OK else 1

	r = saves.reset_slot(slot)
	var reset_ok: bool = r["ok"] and not saves.has_save(slot) \
			and not saves.load_slot(slot)["ok"]
	_log("6 reset after proof ok=%s slot_empty=%s" % [r["ok"], reset_ok])
	failures += 0 if reset_ok else 1

	print("SAVE-DEMO ", "PASS" if failures == 0 else "FAIL", " failures=", failures)
	get_tree().quit(1 if failures else 0)


func _process(delta: float) -> void:
	if out_path != "":
		return
	var move := Vector3.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
		move.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
		move.x += 1
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
		move.z -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
		move.z += 1
	if move != Vector3.ZERO:
		marker.position += move.normalized() * 3.0 * delta
		marker.rotation.y = atan2(-move.x, -move.z)
		_refresh()


func _unhandled_input(event: InputEvent) -> void:
	if out_path != "" or not (event is InputEventKey) or not event.pressed or event.echo:
		return
	match (event as InputEventKey).keycode:
		KEY_1, KEY_2, KEY_3:
			slot = (event as InputEventKey).keycode - KEY_1
			_log("slot -> %d" % (slot + 1))
		KEY_F5:
			_log("save slot %d ok=%s" % [slot + 1, _do_save()["ok"]])
		KEY_F9:
			var r := _do_load()
			_log("load slot %d ok=%s %s" % [slot + 1, r["ok"], r["error"]])
		KEY_DELETE:
			_log("reset slot %d ok=%s" % [slot + 1, saves.reset_slot(slot)["ok"]])
		KEY_F:
			flags["gate_open"] = not flags["gate_open"]
		KEY_G:
			flags["shrine_lit"] = not flags["shrine_lit"]
		KEY_H:
			flags["bridge_crossed"] = not flags["bridge_crossed"]
	_refresh()
