extends SceneTree
## Occlusion proof shots + MP4 frames: Elyra behind house/tree/prop, day+night.
## xvfb-run blazium --path . --resolution 1280x720 --script res://iso_candidate/tests/shot_iso_occlusion.gd
const Scene := preload("res://iso_candidate/briarford_iso_slice.tscn")
var _dir := ""
func _shot(name: String) -> void:
	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	img.save_png(_dir + name)
	print("SHOT ", name, " ", img.get_size())
func _place(inst: Node2D, pos: Vector2, hour: float) -> void:
	inst.player = pos; inst.player_z = 1.0; inst.facing = 7
	inst.cam.pos = inst.M.grid_to_screen(pos, 1.0)
	inst.dn.hour = hour
	inst._update_night(true)
	for i in 45: await process_frame # fade + silhouette settle
func _init() -> void:
	_dir = OS.get_environment("HOME") + "/workspace/your_files/iso-occlusion-elyra/"
	DirAccess.make_dir_recursive_absolute(_dir + "frames")
	var inst: Node2D = Scene.instantiate()
	root.add_child(inst)
	await process_frame
	inst.dn.pinned = true
	await _place(inst, Vector2(8.5, 7.5), 10.0)
	await _shot("proof_open_day_1280x720.png")
	await _place(inst, Vector2(5.5, 0.7), 10.0) # behind inn
	await _shot("proof_house_day_1280x720.png")
	await _place(inst, Vector2(5.5, 0.7), 21.5)
	await _shot("proof_house_night_1280x720.png")
	await _place(inst, Vector2(3.5, 2.55), 10.0) # behind tree (3,3)
	await _shot("proof_tree_day_1280x720.png")
	await _place(inst, Vector2(6.3, 8.55), 21.5) # behind stall prop
	await _shot("proof_prop_night_1280x720.png")
	# MP4 frames: day walk behind inn -> open; night behind stall -> open.
	var segs := [
		[Vector2(8.6, 2.2), Vector2(4.6, 0.6), 10.0], # day, slides behind inn
		[Vector2(4.6, 0.6), Vector2(8.6, 2.2), 10.0], # day, emerges
		[Vector2(8.2, 8.4), Vector2(5.6, 8.7), 21.5], # night, behind stall/well lane
		[Vector2(5.6, 8.7), Vector2(8.2, 8.4), 21.5], # night, emerges
	]
	var frame := 0
	for seg in segs:
		inst.dn.hour = seg[2]
		inst._update_night(true)
		for i in 45:
			var t := float(i) / 44.0
			inst.player = (seg[0] as Vector2).lerp(seg[1], t)
			inst.facing = 7
			inst.cam.pos = inst.M.grid_to_screen(inst.player, 1.0)
			await process_frame
			await process_frame
			var img := root.get_texture().get_image()
			img.save_png(_dir + "frames/f%04d.png" % frame)
			frame += 1
	print("FRAMES ", frame)
	quit(0)
