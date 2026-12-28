extends SceneTree
## Cycle7 NPC cell-height A/B capture — READY, NOT RUN (prep lane).
## Integrator only, AFTER merge-patch-cycle7.patch is applied and
## headless import/run + Autowork are green. Copy to
## Eclipsia-Godot/tools/capture_npc_ab_cycle7.gd, then (real
## renderer, Xvfb/llvmpipe, 1280x720 — same route as capture_town):
##   xvfb-run -a -s "-screen 0 1280x720x24" \
##     ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
##     --path Eclipsia-Godot --resolution 1280x720 \
##     -s tools/capture_npc_ab_cycle7.gd -- <out_prefix>
## One run shoots all 3 cells (1.8 / 2.07 / 2.9) x 8 framings =
## 24 PNGs <prefix>_cell<180|207|290>_<shot>.png, differing ONLY in
## NPC cell + Elyra parity display (AB-CELL-HEIGHT-CYCLE5.md),
## plus one as-shipped plaza shot (cell 2.07, Elyra at main's
## ELYRA_DISPLAY_CELL_M pin) = 25 PNGs. Elyra parity is
## canvas-adaptive (cycle7): main now hooks Elyra herself
## (_hook_elyra_hd2d, hd2d_status must be "bound" or abort --
## a 3D-fallback Elyra contaminates scale judgement), and the
## controller may land on the 256x384 cell mid-A/B.
## A/B is runtime rebind (unbind_all -> bind(cell)), so main's
## NPC_CELL_M const is never edited for capture; the script
## restores the provisional 2.07 bind before quitting.
## Exit 0 only if every cell binds 9 and every shot saves.
## Judge per CAPTURE-PROTOCOL-CYCLE7.md. Screenshots go to
## Neonyne only on ask (master ruling 1).

const CELLS := [1.8, 2.07, 2.9]
const CELL_TAGS := ["180", "207", "290"]
## Elyra parity, canvas-adaptive (derived at runtime from
## display/pixel_size, never assumed):
##  - 256x384 cell (today, retarget landed 05:21 UTC):
##    display = cell exactly, same pixel_size as NPCs,
##    controller owns feet pivot (offset y176).
##  - 640x1024 canvas (pre-retarget, revert guard only):
##    display = 349*cell/384/0.97. 1.8->1.687, 2.07->1.940,
##    2.9->2.717.
##  - anything else: fail loudly, shoot nothing contaminated.
const ELYRA_FIGURE_PX := 349.0
## Main's as-shipped Elyra pin (ELYRA_DISPLAY_CELL_M in main_3d;
## prep test_cycle7_elyra.py asserts this matches the tree).
const ELYRA_PIN_M := 2.07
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


## Canvas height the controller is actually built on, derived
## from its live display prop / billboard pixel_size. -1 = cannot
## tell (missing node/prop) -> caller must fail, not guess.
func _elyra_canvas_h(main: Node) -> float:
	var ctrl = main.get("elyra_hd2d")
	if ctrl == null:
		return -1.0
	# Duck-typed: Sprite3D today, AnimatedSprite3D after the
	# 256x384 retarget -- both expose pixel_size, neither is a
	# subclass of the other.
	var bb := (ctrl as Node).get_node_or_null("ElyraBillboard")
	if bb == null or bb.get("pixel_size") == null \
			or float(bb.get("pixel_size")) <= 0.0:
		return -1.0
	for prop in ["display_height_m", "display_cell_m",
			"display_cell_height_m"]:
		var v = ctrl.get(prop)
		if v != null and float(v) > 0.0:
			return float(v) / float(bb.get("pixel_size"))
	return -1.0


## Set Elyra display (prop + billboard) for a canvas height.
## 1024: centre-pivot canvas, position.y = display/2 (today's
## controller). 384: feet-pivot cell, position.y is the
## controller's own pivot offset -- never touch it here.
func _set_elyra_display(main: Node, display: float,
		canvas_h: float) -> bool:
	var ctrl = main.get("elyra_hd2d")
	if ctrl == null:
		return false
	var bb := (ctrl as Node).get_node_or_null("ElyraBillboard")
	if bb == null or bb.get("pixel_size") == null:
		return false
	for prop in ["display_height_m", "display_cell_m",
			"display_cell_height_m"]:
		if ctrl.get(prop) != null:
			ctrl.set(prop, display)
			break
	bb.set("pixel_size", display / canvas_h)
	if is_equal_approx(canvas_h, 1024.0):
		(bb as Node3D).position.y = display * 0.5
	return true


func _retune_elyra(main: Node, cell_m: float) -> void:
	var canvas_h := _elyra_canvas_h(main)
	var display := -1.0
	if is_equal_approx(canvas_h, 1024.0):
		display = ELYRA_FIGURE_PX * cell_m / 384.0 / 0.97
	elif is_equal_approx(canvas_h, 384.0):
		display = cell_m ## same cell = automatic parity
	if display <= 0.0 or not _set_elyra_display(main, display,
			canvas_h):
		print("CAPTURE FAIL Elyra parity NOT applied (canvas_h=",
				canvas_h, ") — scale judgement contaminated")
		_failures += 1
		return
	print("CAPTURE elyra parity cell=", cell_m, " display=", display,
			" canvas_h=", canvas_h)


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
				"cycle7 patch not applied; this script is post-apply")
		quit(2)
		return
	# Cycle7: main hooks Elyra herself; a fallback (3D capsule /
	# missing / bad crystal count) contaminates every scale read.
	if str(main.get("hd2d_status")) != "bound":
		print("CAPTURE FAIL hd2d_status=", main.get("hd2d_status"),
				" != bound — Elyra integration not live, abort")
		quit(2)
		return
	var canvas_h := _elyra_canvas_h(main)
	print("CAPTURE elyra canvas_h=", canvas_h)
	if not (is_equal_approx(canvas_h, 1024.0)
			or is_equal_approx(canvas_h, 384.0)):
		print("CAPTURE FAIL unknown Elyra canvas — re-derive parity")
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
	# As-shipped read: provisional cell + Elyra at main's pin.
	# On today's 384 cell this equals cell207 parity (figure
	# 1.88 m) -- regression shot proving pin/alias agree.
	layer.call("unbind_all")
	for i in 5:
		await process_frame
	layer.call("bind", staging, 2.07)
	if not _set_elyra_display(main, ELYRA_PIN_M, canvas_h):
		print("CAPTURE FAIL as-shipped Elyra restore")
		_failures += 1
	layer.call("tick", null)
	rig.global_position = Vector3(0, 0, 2) # plaza framing
	await _shot(prefix, "as_shipped_plaza")
	# Provisional NPC bind + Elyra pin already restored above, so
	# a reused process/tree is sane.
	print("CAPTURE DONE failures=", _failures,
			" (device/touch/FPS/playtest/verdict NOT RUN)")
	main.queue_free()
	for i in 5:
		await process_frame
	quit(0 if _failures == 0 else 1)
