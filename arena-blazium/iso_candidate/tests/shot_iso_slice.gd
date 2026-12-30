extends SceneTree
## Screenshots: day + night + occlusion. xvfb-run blazium --path . --resolution 1280x720 --script res://iso_candidate/tests/shot_iso_slice.gd
const Scene := preload("res://iso_candidate/briarford_iso_slice.tscn")
func _shot(name: String) -> void:
	await process_frame
	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	img.save_png(OS.get_environment("HOME") + "/workspace/your_files/iso-slice/" + name)
	print("SHOT ", name, " ", img.get_size())
func _init() -> void:
	var inst: Node2D = Scene.instantiate()
	root.add_child(inst)
	await process_frame
	inst.player = Vector2(8.5, 7.5); inst.player_z = 1.0; inst.facing = 7
	inst.cam.pos = inst.M.grid_to_screen(inst.player, inst.player_z)
	inst.dn.hour = 10.0; inst.dn.pinned = true
	await _shot("proof_slice_day_1280x720.png")
	inst.dn.hour = 21.5
	await _shot("proof_slice_night_1280x720.png")
	inst.player = Vector2(5.6, 1.3) # behind inn -> occlusion fade
	inst.cam.pos = inst.M.grid_to_screen(inst.player, 1.0)
	for i in 30:
		await process_frame
	await _shot("proof_slice_occlusion_1280x720.png")
	print("SHOTS DONE")
	quit(0)
