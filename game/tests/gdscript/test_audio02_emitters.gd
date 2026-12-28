extends AutoworkTest
## AUDIO-02 emitters: music-state/ambience-zone derivation in main,
## heavy-hurt threshold, pause duck + Ambience/UI sliders routing.
## Listening verdict NOT RUN (Neonyne gate).
## Run: blazium --headless --path . --aw-file=res://tests/gdscript/test_audio02_emitters.gd


func test_music_state_table_all_five() -> void:
	assert_eq(Main3D.music_state_for(true, true, false, false, false),
		&"boss")
	assert_eq(Main3D.music_state_for(false, true, false, false, false),
		&"combat")
	assert_eq(Main3D.music_state_for(false, false, true, false, false),
		&"combat") # exit hold
	assert_eq(Main3D.music_state_for(false, false, false, true, false),
		&"close")
	assert_eq(Main3D.music_state_for(false, false, false, false, true),
		&"sanctuary")
	assert_eq(Main3D.music_state_for(false, false, false, false, false),
		&"explore")
	# Priority: boss beats sanctuary, combat beats close.
	assert_eq(Main3D.music_state_for(true, false, false, true, true),
		&"boss")
	assert_eq(Main3D.music_state_for(false, true, false, true, true),
		&"combat")
	var seen := {}
	for boss: bool in [false, true]:
		for aggro: bool in [false, true]:
			for hold: bool in [false, true]:
				for close: bool in [false, true]:
					for sanc: bool in [false, true]:
						seen[Main3D.music_state_for(
							boss, aggro, hold, close, sanc)] = true
	assert_eq(seen.size(), AudioEventRegistry.MUSIC_STATES.size())
	for state: StringName in AudioEventRegistry.MUSIC_STATES:
		assert_true(seen.has(state), String(state))


func test_ambience_geography_anchors() -> void:
	assert_eq(Main3D.ambience_zone_at(Vector3(1.8, 0, -6.8)),
		&"briarford")
	assert_eq(Main3D.ambience_zone_at(Vector3(4, 0, 22)), &"briarford")
	assert_eq(Main3D.ambience_zone_at(Vector3(-30, 0, -14)),
		&"battlefield")
	assert_eq(Main3D.ambience_zone_at(Vector3(29, 0, 5)),
		&"corruption_pool")
	assert_eq(Main3D.ambience_zone_at(Vector3(218, 0, 0)),
		&"corruption_pool")
	assert_eq(Main3D.ambience_zone_at(Vector3(192, 0, 0)), &"aldenmere")
	assert_eq(Main3D.ambience_zone_at(Vector3(18, 0, -14)),
		&"road_ruins")
	assert_eq(Main3D.ambience_zone_at(Vector3(146, 0, 0)), &"road_ruins")
	# Later-chapter origin far from town: wilds, not town loop.
	assert_eq(Main3D.ambience_zone_at(Vector3(0, 0, 380)), &"road_ruins")


func test_ambience_context_overrides_all_eight() -> void:
	var main := Main3D.new()
	main.player = Combat3DPlayerProto.new()
	main.player.position = Vector3(1.8, 0, -6.8)
	assert_eq(main._desired_ambience_zone(), &"briarford")
	main._audio_dialogue_id = "ch1_briarford" # Alba meal = hearth
	assert_eq(main._desired_ambience_zone(), &"interior_hearth")
	main._audio_dialogue_id = ""
	main.player.position = Vector3(-12.2, 0, -10.6) # sanctuary
	assert_eq(main._desired_ambience_zone(), &"sanctuary_hum")
	assert_eq(main._desired_music_state(), &"sanctuary")
	main._close_hold_left = 5.0 # night close beats sanctuary hum
	assert_eq(main._desired_ambience_zone(), &"interior_night")
	assert_eq(main._desired_music_state(), &"close")
	main._close_hold_left = 0.0
	main._combat_hold_left = 2.0
	assert_eq(main._desired_music_state(), &"combat")
	var zones := {}
	for pos: Vector3 in [Vector3(1.8, 0, -6.8), Vector3(-30, 0, -14),
			Vector3(29, 0, 5), Vector3(192, 0, 0), Vector3(18, 0, -14)]:
		zones[Main3D.ambience_zone_at(pos)] = true
	zones[&"sanctuary_hum"] = true
	zones[&"interior_hearth"] = true
	zones[&"interior_night"] = true
	assert_eq(zones.size(), AudioEventRegistry.AMBIENCE_ZONES.size())
	for zone: StringName in AudioEventRegistry.AMBIENCE_ZONES:
		assert_true(zones.has(zone), String(zone))
	main.player.free()
	main.free()


func test_heavy_hurt_threshold_vs_archetypes() -> void:
	for archetype: String in Combat3DRemnantDummy.ARCHETYPES:
		var damage := float(
			Combat3DRemnantDummy.ARCHETYPES[archetype]["damage"])
		var heavy := damage >= Main3D.HEAVY_HURT_DAMAGE
		assert_eq(heavy, archetype in ["bruiser", "boss"], archetype)
	assert_true(AudioEventRegistry.has_event(&"elyra_heavy_hurt"))
	assert_true(AudioEventRegistry.has_event(&"hit_resist"))
	assert_true(AudioEventRegistry.has_event(&"dialogue_advance"))


func test_pause_duck_and_volume_sliders() -> void:
	var wiring := AudioWiring.new()
	wiring.name = "AudioManager"
	add_child(wiring)
	var duck := AudioDuckController.new()
	duck.name = "AudioDuckController"
	add_child(duck)
	var panel := PauseSettingsPanel.new()
	var cfg_path := "user://test_audio02_settings_%d.cfg" \
			% OS.get_process_id() # parallel-suite isolation
	panel.settings_path = cfg_path
	# Autowork is off-tree: inject the same seams main injects.
	panel.audio_manager = wiring
	panel.duck_controller = duck
	add_child(panel)
	assert_true(PauseSettingsPanel.DEFAULTS.has(&"volume_ambience"))
	assert_true(PauseSettingsPanel.DEFAULTS.has(&"volume_ui"))
	assert_eq(PauseSettingsPanel.VOLUME_BUSES[&"volume_ambience"],
		&"Ambience")
	assert_eq(PauseSettingsPanel.VOLUME_BUSES[&"volume_ui"], &"UI")
	# Slider 1.0 preserves the -5 dB audit gain (was stomped to 0).
	panel.set_setting(&"volume_ambience", 1.0)
	var amb := AudioServer.get_bus_index("Ambience")
	assert_true(amb >= 0)
	assert_almost_eq(AudioServer.get_bus_volume_db(amb), -5.0, 0.01)
	panel.set_setting(&"volume_ambience", 0.5)
	assert_almost_eq(AudioServer.get_bus_volume_db(amb),
		linear_to_db(0.25) - 5.0, 0.01)
	panel.set_setting(&"volume_ui", 1.0)
	assert_almost_eq(AudioServer.get_bus_volume_db(
		AudioServer.get_bus_index("UI")), 0.0, 0.01)
	# Pause duck held while open, released on close.
	assert_false(duck.is_active(&"pause"))
	panel.open_pause()
	assert_true(panel.is_open())
	assert_true(duck.is_active(&"pause"))
	panel.close()
	assert_false(panel.is_open())
	assert_false(duck.is_active(&"pause"))
	# Restore shared bus state for other tests, then clean up.
	for bus: StringName in [&"Master", &"Music", &"SFX", &"UI",
			&"Ambience"]:
		wiring.set_volume(bus, 1.0)
	remove_child(panel)
	panel.free()
	remove_child(duck)
	duck.free()
	remove_child(wiring)
	wiring.free()
	DirAccess.remove_absolute(ProjectSettings.globalize_path(
		cfg_path))


func test_hud_fallback_preserves_ambience_gain() -> void:
	var wiring := AudioWiring.new() # ensures buses exist
	assert_true(Hud.VOLUME_BUSES.has(&"UI"))
	assert_true(Hud.VOLUME_BUSES.has(&"Ambience"))
	var hud := Hud.new() # off-tree: AudioServer fallback path
	hud.set_volume(&"Ambience", 1.0)
	var amb := AudioServer.get_bus_index("Ambience")
	assert_almost_eq(AudioServer.get_bus_volume_db(amb), -5.0, 0.01)
	assert_almost_eq(hud._initial_volume(&"Ambience"), 1.0, 0.01)
	hud.set_volume(&"Ambience", 0.5)
	assert_almost_eq(AudioServer.get_bus_volume_db(amb),
		linear_to_db(0.25) - 5.0, 0.01)
	wiring.set_volume(&"Ambience", 1.0) # restore for other tests
	hud.free()
	wiring.free()
