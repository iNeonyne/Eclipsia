extends SceneTree
## Internal QC capture of main.tscn (title, then gameplay after a
## no-persist new-game start). Real renderer under Xvfb; NOT for
## Neonyne unless asked. Saved at <=900px wide (cycle7 lean capture).
## Usage: blazium --path . -s tools/capture_main.gd -- <out_prefix>
func _save(img: Image, path: String) -> Error:
	if img.get_width() > 900:
		img.resize(900, int(900.0 * img.get_height()
				/ img.get_width()), Image.INTERPOLATE_LANCZOS)
	return img.save_png(path)
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://main_capture"
	var packed: PackedScene = load("res://scenes/main.tscn")
	var main: Node = packed.instantiate()
	main.set("load_save_on_ready", false)
	main.set("persist_enabled", false) # never touch real slots
	root.add_child(main)
	for i in 90:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := _save(img, prefix + "_title.png")
	print("CAPTURE title ", "PASS" if err == OK else "FAIL", " ", img.get_size())
	main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 90:
		await process_frame
	await RenderingServer.frame_post_draw
	img = root.get_texture().get_image()
	err = _save(img, prefix + "_game.png")
	print("CAPTURE game ", "PASS" if err == OK else "FAIL", " ", img.get_size(),
			" started=", main.get("game_started"))
	# Vendor service screen over gameplay (integrator internal QC).
	main.call("open_service_screen", "vendor",
			"vendor_briarford_market")
	for i in 30:
		await process_frame
	await RenderingServer.frame_post_draw
	img = root.get_texture().get_image()
	err = _save(img, prefix + "_vendor.png")
	print("CAPTURE vendor ", "PASS" if err == OK else "FAIL", " ",
			img.get_size())
	# Leak-free exit: free Main (stops audio) and drain frames.
	var code := 0 if err == OK else 1
	main.queue_free()
	for i in 15:
		await process_frame
	quit(code)
