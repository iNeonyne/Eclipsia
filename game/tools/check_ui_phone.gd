extends SceneTree
## Headless Audio/UI lane check (no renderer): v3 dialogue portrait
## resolution, UiKit cue helper with/without manager, touch arc at
## POCO density, audio registry/wiring completeness. Listening and
## device touch-feel: NOT RUN. Exit 0 = PASS.

var _failures: Array[String] = []

func _check(cond: bool, label: String) -> void:
	print(("PASS " if cond else "FAIL ") + label)
	if not cond:
		_failures.append(label)

class FakeAudioManager:
	extends Node
	var cues: Array[String] = []

	func play_cue(cue: String) -> bool:
		cues.append(cue)
		return true

func _initialize() -> void:
	await process_frame # children enter tree
	var dlg := DialogueBox.new()
	dlg.load_data()
	_check(dlg.portrait_path_for("elyra")
		== "res://assets/ui/portraits/portrait_elyra_dialogue_v3.png",
		"elyra dialogue portrait = v3")
	_check(ResourceLoader.exists(dlg.portrait_path_for("elyra")),
		"v3 portrait resource exists")
	_check(dlg.portrait_path_for("stage") == "", "stage has no portrait")
	dlg.free()

	var host := Node.new()
	root.add_child(host)
	_check(not UiKit.play_ui_cue(host, "ui_tap"),
		"ui cue silent without manager")
	var fake := FakeAudioManager.new()
	fake.add_to_group("audio_manager")
	root.add_child(fake)
	_check(UiKit.play_ui_cue(host, "ui_denied")
		and fake.cues.size() == 1 and fake.cues[0] == "ui_denied",
		"ui cue reaches manager")
	fake.remove_from_group("audio_manager")

	var per_dp := MobileTouchCluster.units_per_dp(
		446.0, Vector2(2712, 1220), Vector2(1600, 720))
	var safe := Rect2(0, 0, 1600, 720)
	var layout := MobileTouchCluster.layout_buttons(safe, per_dp)
	var ok := true
	var actions: Array = layout.keys()
	for i in actions.size():
		var a: Dictionary = layout[actions[i]]
		if float(a["radius"]) * 2.0 / per_dp < 47.9:
			ok = false
		for j in range(i + 1, actions.size()):
			var b: Dictionary = layout[actions[j]]
			var gap := (a["pos"] as Vector2).distance_to(b["pos"]) \
				- float(a["radius"]) - float(b["radius"])
			if gap / per_dp < 8.0:
				ok = false
	_check(ok, "touch arc >=48dp targets, >=8dp gaps at POCO density")

	var wiring := AudioWiring.new()
	root.add_child(wiring)
	_check(wiring.missing_paths().is_empty(),
		"audio wiring: no missing cue files (%s)"
		% str(wiring.missing_paths()))
	_check(wiring.missing_cues().is_empty(),
		"audio wiring: no missing cues (%s)"
		% str(wiring.missing_cues()))
	var validation: Dictionary = AudioEventRegistry.validate()
	_check(bool(validation.get("ok", false)),
		"audio event registry validates (%s)" % str(validation))
	for cue: String in ["ui_tap", "ui_confirm", "ui_cancel",
			"ui_denied", "ui_skip", "ui_choice"]:
		_check(AudioWiring.CUES.has(cue), "cue exists: " + cue)

	_check(MobileTouchCluster.units_per_dp(96.0,
		Vector2(1600, 720), Vector2(1600, 720)) == 1.0,
		"per_dp floored at design units on low/unknown DPI")
	_check(DialogueBox.panel_width(1600.0, 48.0) == 1152.0
		and DialogueBox.panel_width(1280.0, 48.0) == 1184.0 - 32.0,
		"dialogue panel width capped at 20:9")
	print("UI PHONE CHECK ", "PASS" if _failures.is_empty() else "FAIL",
		" failures=", _failures)
	quit(0 if _failures.is_empty() else 1)
