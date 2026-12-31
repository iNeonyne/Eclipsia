extends SceneTree
## Lane 5 headless proof: buses/limiter/ducking, stem states, SFX pool,
## settings persistence, Theme/skin, pause menu, touch targets.
## Run: blazium --headless --path game3d -s tests/test_audio_ui.gd
## Add --make-layout to (re)generate res://default_bus_layout.tres.
## Dummy audio driver: logic only, listening NOT RUN.

var failures := 0


func check(name: String, ok: bool, detail := "") -> void:
	print(("PASS " if ok else "FAIL ") + name + (" " + detail if detail else ""))
	if not ok:
		failures += 1


func _init() -> void:
	var audio: Node = load("res://scripts/audio/audio_manager.gd").new()
	root.add_child(audio)
	await process_frame
	await process_frame
	var report: Dictionary = audio.bus_report()
	print("REPORT ", report)
	for bus_name in ["Master", "Music", "Ambience", "SFX", "UI", "Telegraph"]:
		check("bus " + bus_name, report[bus_name].index != -1)
	check("master limiter", "AudioEffectHardLimiter" in report["Master"].effects)
	check("music sidechain compressor",
		"AudioEffectCompressor" in report["Music"].effects)
	var comp_ok := false
	var mi := AudioServer.get_bus_index("Music")
	for i in AudioServer.get_bus_effect_count(mi):
		var fx := AudioServer.get_bus_effect(mi, i)
		if fx is AudioEffectCompressor and fx.sidechain == "Telegraph":
			comp_ok = true
	check("sidechain source is Telegraph", comp_ok)
	# Stem states
	audio.set_music_state("explore")
	check("explore stem target", audio.bus_report().stem_target_db[0] == 0.0)
	audio.set_music_state("combat")
	var ct: Array = audio.bus_report().stem_target_db
	check("combat layers over explore", ct[0] == -4.0 and ct[1] == 0.0, str(ct))
	audio.set_music_state("boss")
	var bt: Array = audio.bus_report().stem_target_db
	check("boss replaces explore", bt[0] <= -60.0 and bt[2] == 0.0, str(bt))
	audio.set_music_state("sanctuary")
	check("sanctuary stem", audio.bus_report().stem_target_db[3] == 0.0)
	audio.set_ambience("briarford_day")
	check("ambience set", audio.ambience_id == "briarford_day")
	# Ducking + volumes + persistence
	audio.duck_for_dialogue(true)
	check("dialogue duck -6dB", audio.bus_report().duck_target_db == -6.0)
	audio.duck_for_dialogue(false)
	audio.set_volume("Music", 0.5)
	check("music volume applied",
		absf(AudioServer.get_bus_volume_db(mi) - (linear_to_db(0.5) - 3.0)) < 1.5,
		str(AudioServer.get_bus_volume_db(mi)))
	var cfg := ConfigFile.new()
	check("settings persisted", cfg.load("user://eclipsia_audio.cfg") == OK
		and absf(float(cfg.get_value("audio", "music", 0.0)) - 0.5) < 0.001)
	audio.set_volume("Music", 0.8)  # restore default for the owner
	# SFX pool / families / routing
	check("swing family plays", audio.play_sfx("swing"))
	check("footstep family plays", audio.play_sfx("step_stone"))
	check("ui sound plays", audio.play_ui("sfx_ui_confirm"))
	check("telegraph plays (duck source)",
		audio.play_sfx("sfx_enemy_frontline_telegraph"))
	check("missing sfx fails soft", not audio.play_sfx("sfx_nope_missing"))
	# Theme / skin
	var theme := EclipsiaTheme.build()
	check("theme button stylebox", theme.get_stylebox("normal", "Button") != null)
	check("theme font", theme.default_font != null)
	check("theme slider knob", theme.get_icon("grabber", "HSlider") != null)
	var panel := PanelContainer.new()
	var name_label := Label.new()
	var body_label := Label.new()
	panel.add_child(name_label)
	panel.add_child(body_label)
	root.add_child(panel)
	EclipsiaTheme.skin_dialogue(panel, name_label, body_label)
	check("dialogue skin + chevron",
		panel.get_parent().get_node_or_null("AdvanceChevron") != null
		and panel.has_theme_stylebox_override("panel"))
	# Pause menu builds with sliders bound to buses
	var menu: CanvasLayer = load("res://scripts/ui/pause_menu.gd").new()
	root.add_child(menu)
	await process_frame
	check("pause menu sliders", menu._sliders.size() == 4)
	# Touch targets: 60px buttons / 104px stick at 640x360 design size
	var touch: CanvasLayer = load("res://scripts/demo/touch_controls.gd").new()
	root.add_child(touch)
	await process_frame
	check("touch sprites loaded", touch._tex.size() >= 6, str(touch._tex.keys()))
	check("button diameter >= 48 design px", touch.BTN_R * 2.0 >= 48.0)
	touch.demo_set(Vector2(0.5, 0), true)
	check("touch demo hook", touch.move_vector.x > 0.0)
	touch._notification(NOTIFICATION_APPLICATION_FOCUS_OUT)
	check("focus-out resets touch", touch.move_vector == Vector2.ZERO)
	if "--make-layout" in OS.get_cmdline_user_args():
		var layout := AudioServer.generate_bus_layout()
		var err := ResourceSaver.save(layout, "res://default_bus_layout.tres")
		print("LAYOUT save err=", err)
		check("bus layout saved", err == OK)
	print("RESULT failures=", failures)
	quit(1 if failures > 0 else 0)
