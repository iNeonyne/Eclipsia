extends SceneTree
## Screenshot proof: dusk (lamps on) + day. Run non-headless under xvfb:
## xvfb-run -a ~/workspace/tools/bin/blazium --path . --resolution 1280x720 \
##   --script res://iso_candidate/tests/shot_iso_greybox.gd
const Scene := preload("res://iso_candidate/briarford_iso_greybox.tscn")
func _init() -> void:
	var inst: Node2D = Scene.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	await process_frame
	inst.dn.hour = 18.8
	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	img.save_png(OS.get_environment("HOME") + "/workspace/your_files/iso-code/proof_briarford_iso_dusk_1280x720.png")
	inst.dn.hour = 10.0
	await process_frame
	await process_frame
	var img2 := root.get_texture().get_image()
	img2.save_png(OS.get_environment("HOME") + "/workspace/your_files/iso-code/proof_briarford_iso_day_1280x720.png")
	print("SHOTS DONE")
	quit(0)
