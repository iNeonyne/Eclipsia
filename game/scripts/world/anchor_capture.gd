extends SceneTree
## Internal QC anchor captures (real Blazium renderer via Xvfb, NOT
## headless dummy rendering). Screenshots to Neonyne only when asked.
## Usage: blazium --path . --rendering-driver opengl3 \
##   -s res://scripts/world/anchor_capture.gd -- <outdir>

const ANCHORS := {
	"after_spawn": Vector2(380, 860),
	"after_shrine": Vector2(620, 700),
	"after_boss_arena": Vector2(2100, 860),
	"after_gate": Vector2(2320, 700),
	"after_briarford_plaza": Vector2(2960, 850),
	"after_briarford_sanctuary": Vector2(2920, 760),
}

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var outdir := args[0] if args.size() > 0 else "user://anchors"
	DirAccess.make_dir_recursive_absolute(outdir)
	var scene: PackedScene = load("res://scenes/main.tscn")
	var main: Node = scene.instantiate()
	root.add_child(main)
	for i in 30:
		await process_frame
	# Suppress wake dialogue/HUD message for clean ground inspection.
	paused = false
	var dialogue: Node = main.get("dialogue")
	if dialogue:
		dialogue.visible = false
	var elyra: Node2D = main.get("elyra")
	for name in ANCHORS:
		elyra.position = ANCHORS[name]
		elyra.velocity = Vector2.ZERO
		elyra.reset_physics_interpolation()
		var rig: Node = elyra.get("camera_rig")
		if rig and rig.has_method("snap_to_target"):
			rig.call("snap_to_target")
		for i in 20:
			await process_frame
		await RenderingServer.frame_post_draw
		var img := root.get_texture().get_image()
		var path := outdir.path_join(name + ".png")
		var err := img.save_png(path)
		print("ANCHOR CAPTURE ", name, " ", "PASS" if err == OK else "FAIL", " ", path)
	quit(0)
