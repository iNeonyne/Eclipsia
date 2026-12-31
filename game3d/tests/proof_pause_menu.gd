extends SceneTree
## Screenshot proof for pause/settings menu (Lane 5).
## xvfb-run blazium --path game3d -s tests/proof_pause_menu.gd -- /abs/out.png


func _init() -> void:
	var bg := ColorRect.new()
	bg.color = Color("#2c3a2e")
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.add_child(bg)
	var menu: CanvasLayer = load("res://scripts/ui/pause_menu.gd").new()
	root.add_child(menu)
	await process_frame
	menu.open()
	for i in 5:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var out := OS.get_cmdline_user_args()[0]
	img.save_png(out)
	print("MENU proof saved ", out, " size=", img.get_size())
	quit(0)
