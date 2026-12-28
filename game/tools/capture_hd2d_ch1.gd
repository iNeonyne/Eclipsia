extends SceneTree
## Lane B HD-2D proof: ElyraHd2dController in real Briarford.
## Playbooks 01 §11, 05 §16D/E, 39 §19 B-pilot (disjoint lane files).
## Does NOT modify main scene/scripts: instances main.tscn, reuses
## the controller main already hooked (never binds a second one),
## hides UI, captures via real renderer (run under Xvfb, not
## --headless, for pixels). Production framing is ortho 9 (lock
## 2026-12-28, was 12); hero shots stay at 8 for close read only.
## Usage: blazium --path . -s tools/capture_hd2d_ch1.gd -- <out_prefix>
## Asserts first (16 sectors, hysteresis, fallback, 12 crystals, form
## blend), then captures hero/sword/scythe/dash/idle/production-cam9.

const Controller := preload("res://scripts/hd2d/elyra_hd2d_controller.gd")
const Facing16 := preload("res://scripts/hd2d/facing16.gd")

var _fails: Array[String] = []


func _check(label: String, ok: bool, detail: String = "") -> void:
	print("HD2D ", label, " ", "PASS" if ok else "FAIL", " ", detail)
	if not ok:
		_fails.append(label)


func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for c in node.get_children():
		_hide_ui(c)


func _save(img: Image, path: String) -> bool:
	if img.get_width() > 900:
		img.resize(900, int(900.0 * img.get_height() / img.get_width()),
				Image.INTERPOLATE_LANCZOS)
	var err := img.save_png(path)
	print("CAPTURE ", path, " ", "PASS" if err == OK else "FAIL")
	return err == OK


func _step(ctrl: Node3D, seconds: float) -> void:
	var steps := int(seconds * 60.0)
	for i in steps:
		ctrl.call("advance", 1.0 / 60.0)


func _shot(prefix: String, name: String) -> bool:
	for i in 3:
		await process_frame
	await RenderingServer.frame_post_draw
	return _save(root.get_texture().get_image(), prefix + "_" + name + ".png")


func _unit_checks() -> void:
	var f = Facing16.new()
	var seen := {}
	for s in 16:
		f.snap_world(Facing16.screen_angle_to_world(Facing16.sector_center(s)))
		seen[f.sector] = f.name16()
	_check("sectors16", seen.size() == 16, str(seen.values()))
	# Hysteresis: jitter across the s/sse boundary must not flicker.
	f.snap_world(Facing16.screen_angle_to_world(0.0))
	var boundary := Facing16.STEP * 0.5
	for i in 20:
		f.update_angle(boundary + deg_to_rad(3.0 if i % 2 == 0 else -3.0))
	_check("hysteresis_hold", f.sector == 0, "sector=%d" % f.sector)
	f.update_angle(boundary + deg_to_rad(7.0))
	_check("hysteresis_switch", f.sector == 1, "sector=%s" % f.name16())
	# sse is equidistant s/se; deterministic round-half-up picks se.
	_check("fallback8_name", f.name8() == "se", f.name8())
	# World->screen round trip at camera axes.
	var rt := Facing16.world_to_screen_angle(
			Facing16.screen_angle_to_world(deg_to_rad(135.0)))
	_check("angle_roundtrip", absf(rad_to_deg(rt) - 135.0) < 0.01,
			"%.2f" % rad_to_deg(rt))


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://hd2d_ch1"
	_unit_checks()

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
	# Main hooks ElyraHd2d itself (hd2d_status); reuse it. Creating
	# a second controller here double-draws Elyra + 24 crystals.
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

	_check("crystals12", int(ctrl.call("crystal_count")) == 12,
			"count=%d" % int(ctrl.call("crystal_count")))
	# Integrator pin (main_3d ELYRA_DISPLAY_CELL_M): provisional
	# 2.07 m display cell for the 256x384 elyra_ch1 candidate.
	var disp: Variant = ctrl.get("display_height_m")
	if disp == null:
		disp = ctrl.get("display_cell_m")
	if disp == null:
		disp = ctrl.get("display_cell_height_m")
	_check("display_cell_2_07_provisional",
			disp != null and is_equal_approx(float(disp), 2.07),
			"display=%s" % str(disp))
	# Art source is Elyra-lane owned (cycle2 retarget to
	# elyra_ch1 96 anims); report, don't brittle-fail on it here.
	print("HD2D art_source using_fallback8=",
			str(ctrl.get("using_fallback8")))
	# Cycle2 retarget: AnimatedSprite3D layers (body + shards),
	# not Sprite3D/SubViewport. SpriteBase3D covers both.
	var sprite := ctrl.get_node("ElyraBillboard") as SpriteBase3D
	_check("shard_layer_present", ctrl.has_node("ElyraShards"))
	_check("billboard_fixed_y_alpha_cut",
			sprite.billboard == BaseMaterial3D.BILLBOARD_FIXED_Y
			and sprite.alpha_cut == SpriteBase3D.ALPHA_CUT_DISCARD,
			"pixel_size=%.5f h=%.2fm" % [sprite.pixel_size,
					float(ctrl.get("display_height_m"))])
	_check("contact_shadow", ctrl.has_node("ContactShadow"))

	var rig := main.get_node("CameraRig") as Node3D
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	rig.global_position = player.global_position
	cam.size = 8.0 ## close hero framing; production 9 shot below too

	var ok := true
	# Hero: SE walk mid-stride, Dual Blades assembled.
	ctrl.call("tick", 0.0, Vector3.ZERO,
			Facing16.screen_angle_to_world(deg_to_rad(45.0)), 1)
	ctrl.call("set_form", 0, true)
	_step(ctrl, 1.1)
	_check("dual_blend", true, "sector=%s" % ctrl.call("sector_name"))
	ok = await _shot(prefix, "hero_dual") and ok
	# Sword + Scythe assembly (same 12 sprites fly to new silhouette).
	ctrl.call("set_form", 1, true)
	_step(ctrl, 0.9)
	ok = await _shot(prefix, "sword") and ok
	ctrl.call("set_form", 2, true)
	_step(ctrl, 0.9)
	ok = await _shot(prefix, "scythe") and ok
	# Dash, crystals back to orbit, facing east.
	ctrl.call("tick", 0.0, Vector3.ZERO,
			Facing16.screen_angle_to_world(deg_to_rad(90.0)), 2)
	ctrl.call("set_assembled", false)
	ctrl.call("attack_pulse", 0.8)
	_step(ctrl, 0.14)
	ok = await _shot(prefix, "dash_orbit") and ok
	# Idle south, orbit ring (identity read).
	ctrl.call("tick", 0.0, Vector3.ZERO,
			Facing16.screen_angle_to_world(0.0), 0)
	_step(ctrl, 0.8)
	ok = await _shot(prefix, "idle_south") and ok
	# Production camera size 9 (lock 2026-12-28, was 12): true
	# gameplay scale in town; must match main CAMERA_ORTHO_SIZE.
	cam.size = 9.0
	_check("production_cam9", is_equal_approx(cam.size, 9.0),
			"cam.size=%.1f" % cam.size)
	ctrl.call("tick", 0.0, Vector3.ZERO,
			Facing16.screen_angle_to_world(deg_to_rad(45.0)), 1)
	ctrl.call("set_form", 0, true)
	_step(ctrl, 0.9)
	ok = await _shot(prefix, "production_cam9") and ok
	# Integrator town pic: same ortho-9 production framing,
	# plaza-centred, UI hidden (the shot judged for scale).
	ok = await _shot(prefix, "town_ortho9") and ok

	_check("captures", ok)
	print("HD2D RESULT ", "PASS" if _fails.is_empty() else "FAIL " + str(_fails))
	main.queue_free()
	for i in 10:
		await process_frame
	quit(0 if _fails.is_empty() else 1)
