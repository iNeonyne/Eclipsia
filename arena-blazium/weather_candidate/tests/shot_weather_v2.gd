extends SceneTree
## Weather v2 proofs: same street clear/rain/snow x day/night 1280x720.
## xvfb-run blazium --path . --resolution 1280x720 --script res://weather_candidate/tests/shot_weather_v2.gd
const Scene := preload("res://iso_candidate/briarford_iso_slice.tscn")
const WS := preload("res://weather_candidate/weather_system.gd")
func _shot(name: String) -> void:
	for i in 6:
		await process_frame
	var img := root.get_texture().get_image()
	img.save_png(OS.get_environment("HOME") + "/workspace/your_files/weather-v2/" + name)
	print("SHOT ", name, " ", img.get_size())
func _init() -> void:
	var inst: Node2D = Scene.instantiate()
	root.add_child(inst)
	await process_frame
	inst.dn.pinned = true
	inst.player = Vector2(7.5, 7.5); inst.player_z = 1.0; inst.facing = 7
	inst.cam.pos = inst.M.grid_to_screen(inst.player, inst.player_z)
	for cfg in [[WS.Kind.CLEAR, "clear"], [WS.Kind.RAIN, "rain"], [WS.Kind.SNOW, "snow"]]:
		inst.set_weather(cfg[0], 0.85 if cfg[0] != WS.Kind.CLEAR else 0.0, true)
		inst.dn.hour = 10.0
		inst._update_night(true)
		await _shot("proof_%s_day_1280x720.png" % cfg[1])
		inst.dn.hour = 21.5
		inst._update_night(true)
		await _shot("proof_%s_night_1280x720.png" % cfg[1])
	print("SHOTS DONE")
	quit(0)
