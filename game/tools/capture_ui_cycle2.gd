extends SceneTree
## Internal QC capture (Audio/UI cycle2): title / HUD cooldown
## strip / dialogue portrait at phone aspect 1600x720 (20:9).
## Bright backdrop on purpose: proves cooldown-strip contrast
## against worst-case bright ground. Real renderer under Xvfb;
## NOT for Neonyne unless asked. No saves touched (front-end is
## presentation-only, summaries injected).
## Usage: blazium --path . --resolution 1600x720 \
##   -s tools/capture_ui_cycle2.gd -- <out_prefix>

func _shot(prefix: String, name: String, frames: int = 20) -> Error:
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(prefix + "_" + name + ".png")
	print("CAPTURE ", name, " ", "PASS" if err == OK else "FAIL",
		" ", img.get_size())
	return err


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var prefix := args[0] if args.size() > 0 else "user://ui_cycle2"
	var bg := ColorRect.new()
	bg.color = Color(0.85, 0.82, 0.70) # bright parchment-like ground
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.add_child(bg)

	var fe := FrontEndFlow.new()
	root.add_child(fe)
	fe.set_slot_summaries([{}, {}, {}])
	fe.show_title()
	var err := await _shot(prefix, "title", 30)
	print("TITLE panel=", fe.get("_panel").size,
		" desired_h=", fe.desired_panel_height())
	fe.hide_flow()

	var hud := CompactHud.new()
	root.add_child(hud)
	hud.set_objective("Bring the second bowl to Alba")
	hud.set_hp_fraction(0.72, "72 / 100")
	hud.set_skill_cooldown(&"skill_dawnbrand", 1.0)
	hud.set_skill_cooldown(&"skill_2", 0.45)
	hud.set_skill_cooldown(&"skill_3", 0.0, true)
	hud.set_skill_cooldown(&"ultimate", 0.8)
	err = await _shot(prefix, "hud", 30) if err == OK else err
	print("HUD cooldown_text=", hud.cooldown_text())

	var dlg := DialogueBox.new()
	root.add_child(dlg)
	dlg.pause_game = false
	dlg.start_sequence("ch1_wake")
	for i in 15:
		await process_frame
	dlg.advance() # complete typewriter (stage line)
	dlg.advance() # -> Elyra line (portrait)
	for i in 15:
		await process_frame
	dlg.advance() # complete typewriter
	err = await _shot(prefix, "dialogue", 20) if err == OK else err
	for speaker: String in ["elyra", "nia", "maren", "alba",
			"repairer", "trader", "stage"]:
		print("PORTRAIT ", speaker, " neutral=",
			dlg.portrait_path_for(speaker, "neutral"),
			" hurt=", dlg.portrait_path_for(speaker, "hurt"))
	dlg.skip()
	quit(0 if err == OK else 1)
