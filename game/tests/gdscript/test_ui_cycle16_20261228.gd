extends AutoworkTest
## UI lane cycle16 (2026-12-28): sanctuary service UI reachable
## from the live interact, autosave/manual UI distinction (S-10),
## touch dp audit at POCO density via per_dp_override seams.
## Headless code metrics + captures only — device verdict NOT RUN.

var _main: Main3D


func _make_main() -> Main3D:
	var packed := load("res://scenes/main.tscn") as PackedScene
	assert_not_null(packed)
	var main := packed.instantiate() as Main3D
	main.load_save_on_ready = false
	main.persist_enabled = false # never touch real slots
	main.boot_front_end = false
	add_child(main)
	main._ready()
	main._bind_hud()
	main.front_end.emit_signal("new_game_requested", 0)
	return main


func _free_main() -> void:
	if is_instance_valid(_main):
		if _main.service_screen != null:
			_main.service_screen.close()
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		_main.free()
	_main = null


func _buttons(root: Node) -> Array:
	var out: Array = []
	for child: Node in root.get_children():
		if child is Button:
			out.append(child)
		out.append_array(_buttons(child))
	return out


func _button_texts(root: Node) -> Array:
	var out: Array = []
	for b: Button in _buttons(root):
		out.append(b.text)
	return out


func _poco_per_dp() -> float:
	return MobileTouchCluster.units_per_dp(
		446.0, Vector2(2712, 1220), Vector2(1600, 720))


# --- sanctuary service UI reachable from the live interact --------

func test_sanctuary_interact_rests_then_opens_service_menu() -> void:
	_main = _make_main()
	# Wake is a first viewing (skip refused): finish, then skip.
	_main.dialogue.emit_signal("dialogue_finished", "ch1_wake", false)
	_main.dialogue.call("skip")
	assert_false(bool(_main.dialogue.call("is_active")))
	_main.player.global_position = Vector3(-12.2, 1.2, -10.6)
	_main.player.hp = 40.0
	_main._tick_world(0.3)
	assert_eq(String(_main.current_interactable.get("kind", "")),
		"sanctuary")
	assert_eq(_main.try_world_interact(), "rest:briarford",
		"rest contract unchanged")
	assert_true(_main.player.hp > 40.0, "rest still heals")
	var screen := _main.service_screen
	assert_true(screen.is_open(), "service menu opens after rest")
	assert_eq(screen.mode, "sanctuary")
	assert_eq(screen.sanctuary_id, "briarford")
	assert_true(screen.sanctuary_rested)
	# persist disabled in tests: no manual write landed, and the
	# screen must say so instead of claiming a manual save.
	assert_false(screen.sanctuary_manual_saved)
	assert_true(screen.status_text.contains("No manual save"),
		screen.status_text)
	var texts := _button_texts(screen)
	assert_true(texts.any(func(t: String) -> bool:
		return t.begins_with("Repair")), str(texts))
	assert_true(texts.any(func(t: String) -> bool:
		return t.begins_with("Reset skills")), str(texts))
	assert_true(texts.has("Leave sanctuary"), str(texts))
	assert_true(texts.has("Close"), str(texts))
	# Repair row API routes to main, free. Persist is disabled in
	# tests, so no autosave landed: the verdict must say so and
	# never claim "Autosaved" after a failed write (G5 honesty).
	_main.player.hp = 12.0
	screen.perform_service("repair")
	assert_eq(_main.player.hp, Combat3DPlayerProto.MAX_HP)
	assert_true(bool(_main.last_sanctuary_service_result["ok"]))
	assert_false(bool(_main.last_sanctuary_service_result["persisted"]))
	assert_false(screen.status_text.contains("Autosaved"),
		screen.status_text)
	assert_true(screen.status_text.contains("not saved"),
		screen.status_text)
	screen.perform_service("skill_reset")
	assert_true(bool(_main.last_sanctuary_service_result["ok"]))
	assert_eq(int(_main.last_sanctuary_service_result["cost"]), 0)
	assert_false(bool(_main.last_sanctuary_service_result["persisted"]))
	assert_false(screen.status_text.contains("Autosaved"),
		screen.status_text)
	assert_true(screen.status_text.contains("not saved"),
		screen.status_text)
	# Leave row closes and unpauses.
	for b: Button in _buttons(screen):
		if b.text == "Leave sanctuary":
			b.pressed.emit()
	assert_false(screen.is_open())
	_free_main()


func test_resonance_dialogue_takes_precedence_over_menu() -> void:
	_main = _make_main()
	_main.dialogue.call("skip")
	var state: Dictionary = _main.save.get("state")
	var flags: Dictionary = state.get("quest_flags", {})
	flags["flag_ch1_found_done"] = true
	flags.erase("flag_dawnbrand_resonance_done")
	state["quest_flags"] = flags
	_main.player.global_position = Vector3(-12.2, 1.2, -10.6)
	_main.player.hp = 40.0
	_main._tick_world(0.3)
	assert_eq(_main.try_world_interact(), "rest:briarford")
	assert_true(_main.player.hp > 40.0, "rest still happens")
	assert_true(bool(_main.dialogue.call("is_active")),
		"resonance dialogue started")
	assert_false(_main.service_screen.is_open(),
		"menu must not cover the resonance dialogue")
	_free_main()


# --- autosave / manual UI distinction ------------------------------

func test_slot_text_names_autosave_vs_manual() -> void:
	var base := {"chapter": 1, "place": "Briarford",
		"playtime_sec": 3725.0, "saved_at_unix": 1798000000,
		"form": "sword"}
	var auto := base.duplicate()
	auto["save_kind"] = "autosave"
	var manual := base.duplicate()
	manual["save_kind"] = "manual"
	var recovered := auto.duplicate()
	recovered["status"] = "recovered"
	assert_true(FrontEndFlow.slot_summary_text(auto, 0)
		.contains("Slot 1 · Autosave ·"))
	assert_true(FrontEndFlow.slot_summary_text(manual, 1)
		.contains("Slot 2 · Manual save ·"))
	assert_true(FrontEndFlow.slot_summary_text(recovered, 2)
		.contains("Autosave (recovered) ·"))
	# Unknown kind stays unlabelled, never guessed.
	assert_false(FrontEndFlow.slot_summary_text(base, 0)
		.contains("save"))
	assert_eq(FrontEndFlow.save_kind_label({}), "")


func test_slot_screens_explain_and_confirm_both_files() -> void:
	var front := FrontEndFlow.new()
	front.set_slot_summaries([
		{"chapter": 1, "place": "Briarford", "playtime_sec": 60.0,
			"saved_at_unix": 1798000000, "save_kind": "autosave"},
		{"chapter": 1, "place": "Briarford", "playtime_sec": 30.0,
			"saved_at_unix": 1797990000, "save_kind": "manual"},
		{}])
	add_child(front)
	front._ready() # Autowork runs off-tree; _ready is manual
	front.show_title()
	# Continue status line names the kind it would load.
	assert_true(front._status.text.contains("Autosave"),
		front._status.text)
	front._show(&"slots_load")
	assert_true(front._status.text.contains("Manual save"),
		front._status.text)
	assert_true(front._status.text.contains(
		"never overwrite a manual save"), front._status.text)
	var texts := _button_texts(front)
	assert_true(texts.any(func(t: String) -> bool:
		return t.contains("Autosave")), str(texts))
	assert_true(texts.any(func(t: String) -> bool:
		return t.contains("Manual save")), str(texts))
	front._ask_confirm(&"delete", 0)
	assert_true(front._status.text.contains(
		"manual save and its autosave"), front._status.text)
	assert_true(front._status.text.contains("deleted"),
		front._status.text)
	front._ask_confirm(&"overwrite", 1)
	assert_true(front._status.text.contains("replaced"),
		front._status.text)
	front.free()


func test_pause_save_and_title_is_labelled_manual() -> void:
	var panel := PauseSettingsPanel.new()
	panel.settings_path = "user://ui_cycle16_settings.cfg"
	add_child(panel)
	panel._ready()
	var texts := _button_texts(panel)
	assert_true(texts.has("Save & Title (manual save)"), str(texts))
	panel.free()


# --- touch dp audit at POCO density --------------------------------

func test_touch_dp_audit_poco() -> void:
	var per_dp := _poco_per_dp()
	assert_true(per_dp > 1.6 and per_dp < 1.7, str(per_dp))
	# Sanctuary service screen: every row + Close >= 48dp tall,
	# body gap >= 8dp, header/row fonts >= 12dp.
	var screen := ServiceScreen.new()
	screen.per_dp_override = per_dp
	add_child(screen)
	screen._ready()
	assert_true(screen.open_sanctuary("briarford", true, true))
	assert_true(screen.status_text.contains("manual save written"),
		screen.status_text)
	for b: Button in _buttons(screen):
		assert_true(b.custom_minimum_size.y / per_dp >= 47.9,
			"%s %.1fdp" % [b.text,
				b.custom_minimum_size.y / per_dp])
		var font := b.get_theme_font_size("font_size")
		assert_true(float(font) / per_dp >= 11.9,
			"%s font %.1fdp" % [b.text, float(font) / per_dp])
	var gap := screen._body.get_theme_constant("separation")
	assert_true(float(gap) / per_dp >= 7.9, "gap %d" % gap)
	assert_true(float(screen._status.get_theme_font_size(
		"font_size")) / per_dp >= 11.9, "status font floored")
	assert_true(float(screen._title.get_theme_font_size(
		"font_size")) / per_dp >= 17.9, "title font floored")
	screen.close()
	screen.free()
	# Front-end slot rows at the same density.
	var front := FrontEndFlow.new()
	front.per_dp_override = per_dp
	front.set_slot_summaries([{}, {}, {}])
	add_child(front)
	front._ready()
	front._show(&"slots_load")
	for b: Button in _buttons(front):
		assert_true(b.custom_minimum_size.y / per_dp >= 47.9,
			"front %s %.1fdp" % [b.text,
				b.custom_minimum_size.y / per_dp])
	var fgap := front._body.get_theme_constant("separation")
	assert_true(float(fgap) / per_dp >= 7.9, "front gap %d" % fgap)
	front.free()
	# Pause rows (built with the override in place).
	var panel := PauseSettingsPanel.new()
	panel.settings_path = "user://ui_cycle16_settings.cfg"
	panel.per_dp_override = per_dp
	add_child(panel)
	panel._ready()
	panel.open_pause()
	for b: Button in _buttons(panel):
		assert_true(b.custom_minimum_size.y / per_dp >= 47.9,
			"pause %s %.1fdp" % [b.text,
				b.custom_minimum_size.y / per_dp])
	panel.close()
	panel.free()
