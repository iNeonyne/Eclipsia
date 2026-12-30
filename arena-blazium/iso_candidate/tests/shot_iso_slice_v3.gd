extends SceneTree
## Screenshots v3: day + night + occlusion + attack. xvfb-run blazium --path . --resolution 1280x720 --script res://iso_candidate/tests/shot_iso_slice_v3.gd
const Scene := preload("res://iso_candidate/briarford_iso_slice.tscn")
func _shot(name: String) -> void:
	await process_frame
	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	img.save_png(OS.get_environment("HOME") + "/workspace/your_files/iso-slice-v3/" + name)
	print("SHOT ", name, " ", img.get_size())
func _init() -> void:
	var inst: Node2D = Scene.instantiate()
	root.add_child(inst)
	await process_frame
	inst.dn.pinned = true
	inst.player = Vector2(7.5, 7.5); inst.player_z = 1.0; inst.facing = 7
	inst.cam.pos = inst.M.grid_to_screen(inst.player, inst.player_z)
	inst.dn.hour = 10.0
	await _shot("proof_slice_day_1280x720.png")
	inst.dn.hour = 21.5
	inst._update_night(true)
	await _shot("proof_slice_night_1280x720.png")
	inst.dn.hour = 10.0
	inst._update_night(true)
	inst.facing = 0 # east: crystal crescent over lane, mid-swing frame
	await process_frame
	await process_frame
	inst.try_attack()
	inst.arc_t = 0.09
	inst.arc_node.texture = inst.arc_frames[1]
	inst.arc_node.scale = Vector2.ONE * 0.62
	inst.arc_node.modulate.a = 0.95
	inst.set_process(false)
	await _shot("proof_slice_attack_1280x720.png")
	inst.set_process(true)
	inst.player = Vector2(4.6, 0.7) # behind inn NW, not on roof
	inst.cam.pos = inst.M.grid_to_screen(inst.player, 1.0)
	for i in 40:
		await process_frame
	await _shot("proof_slice_occlusion_1280x720.png")
	print("SHOTS DONE")
	quit(0)
