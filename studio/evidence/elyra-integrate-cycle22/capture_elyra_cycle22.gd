extends SceneTree
## Elyra cycle22 in-engine capture (PREP ONLY -- not run by the
## integrate-cycle22 lane; no game/ edits were made to prepare it).
##
## At apply time: copy to game/tools/capture_elyra_cycle22.gd, set
## EXPECTED_FRAMES from the chosen remap (integrate report.json
## remap.rows), then run under Xvfb (real renderer, not --headless):
##   blazium --path game -s tools/capture_elyra_cycle22.gd -- <out_prefix>
## Captures idle/walk/hurt/attack_dual/death x 8 dirs at a mid frame
## in real Briarford (production ortho 9 + one close pass), plus an
## s-dir frame sequence per action. Asserts: main hook bound, anim
## present with EXPECTED frame count for every action/dir, display
## cell 2.07 m. Crystal count / residency status are REPORTED, not
## asserted (D24 idle-crystal decision is not the integrator's).
## Exit 0 only if every assert + capture passes.

const Controller := preload("res://scripts/hd2d/elyra_hd2d_controller.gd")
const Facing16 := preload("res://scripts/hd2d/facing16.gd")

const DIRS8 := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
## UPDATE AT APPLY from remap.rows (adopt: idle4 walk8 hurt4
## attack_dual6 death4; downsample: runtime counts). A mismatch here
## is an integrated FAIL, never silently re-pinned to whatever loaded.
const EXPECTED_FRAMES := {
	"idle": 4, "walk": 8, "hurt": 4, "attack_dual": 6, "death": 4,
}
const FPS := {
	"idle": 6.0, "walk": 8.0, "hurt": 10.0, "attack_dual": 14.0,
	"death": 6.0,
}

var _fails: Array[String] = []


func _check(label: String, ok: bool, detail: String = "") -> void:
	print("CYCLE22 ", label, " ", "PASS" if ok else "FAIL", " ", detail)
	if not ok:
		_fails.append(label)


func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for c in node.get_children():
		_hide_ui(c)


func _shot(prefix: String, name: String) -> bool:
	for i in 3:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var path := prefix + "_" + name + ".png"
	var err := img.save_png(path)
	print("CAPTURE ", path, " ", "PASS" if err == OK else "FAIL")
	return err == OK


func _step(ctrl: Node3D, seconds: float) -> void:
	var steps := maxi(1, int(round(seconds * 60.0)))
	for i in steps:
		ctrl.call("advance", 1.0 / 60.0)


func _face(ctrl: Node3D, dir8: String) -> void:
	var angle := deg_to_rad(45.0 * float(DIRS8.find(dir8)))
	ctrl.call("tick", 0.0, Vector3.ZERO,
			Facing16.screen_angle_to_world(angle), 0)


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://elyra_cycle22"
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 60:
		await process_frame
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 90:
		await process_frame
	_hide_ui(main)
	main.set_process(false)

	var player := main.get_node("ElyraProto") as Node3D
	player.global_position = Vector3(1.1, 0.05, 3.1) ## Briarford plaza
	_check("main_hook_bound", str(main.get("hd2d_status")) == "bound",
			"hd2d_status=%s" % str(main.get("hd2d_status")))
	var ctrl := main.get("elyra_hd2d") as Node3D
	if ctrl == null or not is_instance_valid(ctrl):
		ctrl = Controller.new()
		ctrl.name = "ElyraHd2d"
		main.add_child(ctrl)
		ctrl.call("bind_player", player)
	ctrl.set("manual_mode", true)
	ctrl.global_position = player.global_position
	_check("display_cell_2_07",
			is_equal_approx(float(ctrl.get("display_height_m")), 2.07),
			"display=%s" % str(ctrl.get("display_height_m")))
	print("CYCLE22 report crystals=", ctrl.call("crystal_count"),
			" residency_status=", str(ctrl.get("residency_status")))

	var rig := main.get_node("CameraRig") as Node3D
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	rig.global_position = player.global_position
	cam.size = 9.0 ## production ortho lock

	var body := ctrl.get_node("ElyraBillboard") as AnimatedSprite3D
	var ok := true
	for action in EXPECTED_FRAMES:
		var expected: int = EXPECTED_FRAMES[action]
		for dir8 in DIRS8:
			_face(ctrl, dir8)
			_check("play_" + action + "_" + dir8,
					bool(ctrl.call("play_action", action)))
			_step(ctrl, 0.05) ## streamed actions load on demand
			var anim := action + "_" + dir8
			var frames: SpriteFrames = body.sprite_frames
			var count := frames.get_frame_count(anim) \
					if frames != null and frames.has_animation(anim) else -1
			_check("frames_" + anim, count == expected,
					"count=%d expected=%d" % [count, expected])
			# Mid-frame capture: restart, advance half the clip.
			ctrl.call("play_action", action)
			_step(ctrl, float(expected) * 0.5 / float(FPS[action]))
			ok = await _shot(prefix, action + "_" + dir8) and ok
		# s-dir full sequence at production framing.
		_face(ctrl, "s")
		ctrl.call("play_action", action)
		for f in expected:
			ok = await _shot(prefix, "%s_s_f%d" % [action, f]) and ok
			_step(ctrl, 1.0 / float(FPS[action]))
	# Death from >=4 facing sectors is covered above (all 8 dirs);
	# close pass for identity read (not production scale).
	cam.size = 6.0
	_face(ctrl, "se")
	ctrl.call("play_action", "idle")
	_step(ctrl, 0.3)
	ok = await _shot(prefix, "hero_idle_se_close") and ok
	_check("captures", ok)
	print("CYCLE22 RESULT ",
			"PASS" if _fails.is_empty() else "FAIL " + str(_fails))
	main.queue_free()
	for i in 10:
		await process_frame
	quit(0 if _fails.is_empty() else 1)
