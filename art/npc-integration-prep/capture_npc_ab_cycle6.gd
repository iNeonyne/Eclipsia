extends SceneTree
## Cycle6 NPC cell-height A/B capture — READY, NOT RUN (prep lane).
## Integrator only, AFTER merge-patch-cycle5.patch is applied and
## headless import/run + Autowork are green. Copy to
## Eclipsia-Godot/tools/capture_npc_ab_cycle6.gd, then (real
## renderer, Xvfb/llvmpipe, 1280x720 — same route as capture_town):
##   xvfb-run -a -s "-screen 0 1280x720x24" \
##     ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
##     --path Eclipsia-Godot --resolution 1280x720 \
##     -s tools/capture_npc_ab_cycle6.gd -- <out_prefix>
## One run shoots all 3 cells (1.8 / 2.07 / 2.9) x 8 framings =
## 24 PNGs <prefix>_cell<180|207|290>_<shot>.png, differing ONLY in
## NPC cell + Elyra parity display (AB-CELL-HEIGHT-CYCLE5.md).
## A/B is runtime rebind (unbind_all -> bind(cell)), so main's
## NPC_CELL_M const is never edited for capture; the script
## restores the provisional 2.07 bind before quitting.
## Exit 0 only if every cell binds 9 and every shot saves.
## Judge per CAPTURE-PROTOCOL-CYCLE6.md. Screenshots go to
## Neonyne only on ask (master ruling 1).

const CELLS := [1.8, 2.07, 2.9]
const CELL_TAGS := ["180", "207", "290"]
## Elyra parity: display = 349*cell/384/0.97 (640x1024 canvas,
## figure ~97%). 1.8->1.687, 2.07->1.940, 2.9->2.717.
const ELYRA_FIGURE_PX := 349.0
const EXPECTED_BOUND := 9 ## 3 cast + 6 detailed; 5 kit_fallback
## name, rig XZ (ortho 9 locked, HUD on, home facing via tick(null))
const SHOTS := [
	["plaza", Vector3(0, 0, 2)], ## kit woman/child+man vs bound
	["cast_door", Vector3(0, 0, -4)], ## alba/nia/maren + 1.7m door
	["inn_well", Vector3(3.4, 0, 1.7)], ## innkeeper vs well kits
	["e_road", Vector3(10.9, 0, 6.5)], ## guard/scout pair, lane width
	["shrine_lane", Vector3(-9, 0, -4)], ## keeper, ramp corridor clear
	["smith_west", Vector3(-6.2, 0, 0.5)], ## smith vs kit villager_man
	["messenger_s", Vector3(2.2, 0, 7.5)], ## messenger vs table/street
	["talk_cast", Vector3(0, 0, -4)], ## set_talking("nia") variant
]

var _failures := 0


func _shot(prefix: String, name: String) -> void:
	for i in 4:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL",
			" ", img.get_size())
	if err != OK:
		_failures += 1


func _retune_elyra(main: Node, cell_m: float) -> void:
	var ctrl = main.get("elyra_hd2d")
	if ctrl == null:
		print("CAPTURE WARN elyra_hd2d null — parity NOT applied, ",
				"NPC scale judgement contaminated (see protocol)")
		_failures += 1
		return
	var display := ELYRA_FIGURE_PX * cell_m / 384.0 / 0.97
	ctrl.set("display_height_m", display)
	var bb := (ctrl as Node).get_node_or_null("ElyraBillboard") \
			as Sprite3D
	if bb == null:
		print("CAPTURE WARN ElyraBillboard missing — parity NOT applied")
		_failures += 1
		return
	bb.pixel_size = display / 1024.0 ## CANVAS.y, controller const
	bb.position.y = display * 0.5
	print("CAPTURE elyra parity cell=", cell_m, " display=", display)


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://npc_ab"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false)
	root.add_child(main)
	for i in 10:
		await process_frame
	var fe = main.get("front_end")
	if fe == null:
		print("CAPTURE FAIL front_end null (main script failed?)")
		quit(2)
		return
	fe.emit_signal("new_game_requested", 0)
	for i in 40:
		await process_frame
	# HUD stays ON (protocol: judge roof/HUD occlusion as played).
	main.set_process(false) # rig follows player; freeze for framing
	var cam := main.get_node("CameraRig/Camera3D") as Camera3D
	var rig := main.get_node("CameraRig") as Node3D
	print("CAM size=", cam.size, " rot_deg=", cam.global_rotation_degrees)
	if not is_equal_approx(cam.size, 9.0):
		print("CAPTURE FAIL ortho != 9 locked — A/B invalid, abort")
		quit(2)
		return
	var layer = main.get_node_or_null("NpcSpriteLayer")
	var staging = main.get_node_or_null("NpcStaging")
	if layer == null or staging == null:
		print("CAPTURE FAIL NpcSpriteLayer/NpcStaging missing — ",
				"cycle5 patch not applied; this script is post-apply")
		quit(2)
		return
	layer.set("manual_mode", true) # deterministic home facing
	for c in CELLS.size():
		var cell_m: float = CELLS[c]
		layer.call("unbind_all")
		for i in 5: # queue_free'd sprites must clear before rebind
			await process_frame
		var status: Dictionary = layer.call("bind", staging, cell_m)
		var bound: Array = layer.call("bound_ids")
		print("CAPTURE cell=", cell_m, " bound=", bound.size(),
				" status=", status)
		if bound.size() != EXPECTED_BOUND:
			print("CAPTURE FAIL expected 9 bound at cell ", cell_m)
			_failures += 1
		_retune_elyra(main, cell_m)
		layer.call("tick", null) # home facing, no player chase
		for s in SHOTS:
			var shot_name: String = s[0]
			if shot_name == "talk_cast":
				layer.call("set_talking", "nia")
			rig.global_position = s[1]
			await _shot(prefix, "cell" + CELL_TAGS[c] + "_" + shot_name)
			if shot_name == "talk_cast":
				layer.call("set_talking", "")
	# Restore provisional bind so a reused process/tree is sane.
	layer.call("unbind_all")
	for i in 5:
		await process_frame
	layer.call("bind", staging, 2.07)
	print("CAPTURE DONE failures=", _failures,
			" (device/touch/FPS/playtest/verdict NOT RUN)")
	main.queue_free()
	for i in 5:
		await process_frame
	quit(0 if _failures == 0 else 1)
