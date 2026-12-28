extends AutoworkTest
## Blazium Autowork unit tests — candidate audio wiring: cue paths in
## sfx/music/ambience subdirs, buses, HUD volume API clamp, looping
## music/ambience crossfade/stop, dialogue duck restore.
## Listening/mix verdict: NOT RUN (no ear/speaker proof here).
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript


func _make_wiring() -> AudioWiring:
	var wiring := AudioWiring.new()
	## Autowork runs off-tree (root not iterating), so playback defers:
	## these tests assert cue/stream/loop/volume state, which
	## _resume_channels() turns into playing players on tree entry.
	add_child(wiring)
	return wiring


func _free_wiring(wiring: AudioWiring) -> void:
	wiring.stop_music(0.0)
	wiring.stop_ambience(0.0)
	remove_child(wiring)
	wiring.free()


func test_every_cue_file_exists_in_subdir() -> void:
	var wiring := _make_wiring()
	assert_true(AudioWiring.CUES.size() > 0)
	for cue: String in AudioWiring.CUES:
		var paths := wiring.cue_paths(cue)
		assert_true(paths.size() > 0)
		for path: String in paths:
			assert_true(path.begins_with("res://assets/audio/sfx/")
				or path.begins_with("res://assets/audio/music/")
				or path.begins_with("res://assets/audio/ambience/"))
			assert_true(ResourceLoader.exists(path))
			assert_true(FileAccess.file_exists(path))
	assert_eq(wiring.missing_cues().size(), 0)
	assert_eq(wiring.missing_paths().size(), 0)
	_free_wiring(wiring)


func test_validate_passes_and_fails_on_missing_cue() -> void:
	var wiring := _make_wiring()
	var result := wiring.validate()
	assert_true(bool(result["ok"]))
	assert_eq((result["failures"] as Array).size(), 0)
	assert_eq(String(result["listening"]), "NOT RUN")
	## The failure path validate() relies on: a cue map naming a clip
	## that is not in the tree must be reported, never silently ok.
	var fake := {"ghost_cue": ["sfx/sfx_does_not_exist.wav"]}
	var missing := AudioWiring.missing_paths_for(fake)
	assert_eq(missing.size(), 1)
	assert_true(missing[0].contains("ghost_cue"))
	_free_wiring(wiring)


func test_buses_exist_and_send_to_master() -> void:
	var wiring := _make_wiring()
	for bus_name: String in AudioWiring.BUSES:
		var idx := AudioServer.get_bus_index(bus_name)
		assert_true(idx >= 0)
		assert_eq(String(AudioServer.get_bus_send(idx)), "Master")
	_free_wiring(wiring)


func test_set_volume_clamps_and_maps_perceptually() -> void:
	var wiring := _make_wiring()
	var idx := AudioServer.get_bus_index("Music")
	assert_true(wiring.set_volume(&"Music", 2.5)) ## HUD passes StringName.
	assert_almost_eq(wiring.get_volume(&"Music"), 1.0, 0.001)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), 0.0, 0.001)
	assert_false(AudioServer.is_bus_mute(idx))
	assert_true(wiring.set_volume(&"Music", 0.5))
	assert_almost_eq(wiring.get_volume(&"Music"), 0.5, 0.001)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx),
		linear_to_db(0.25), 0.001) ## squared perceptual mapping
	assert_true(wiring.set_volume(&"Music", -3.0))
	assert_almost_eq(wiring.get_volume(&"Music"), 0.0, 0.001)
	assert_true(AudioServer.is_bus_mute(idx))
	assert_false(wiring.set_volume(&"NoSuchBus", 0.5))
	assert_true(wiring.set_volume(&"Master", 1.0))
	wiring.set_volume(&"Music", 1.0) ## restore for other tests
	_free_wiring(wiring)


func test_music_loops_crossfades_and_stops() -> void:
	var wiring := _make_wiring()
	assert_true(wiring.play_music("music_explore", 0.0))
	assert_eq(wiring.current_music_cue(), "music_explore")
	var player := wiring.current_music_player()
	assert_true(player.stream != null)
	assert_eq(String(player.bus), "Music")
	var stream := player.stream as AudioStreamOggVorbis
	assert_true(stream != null)
	assert_true(stream.loop) ## .import loop=false; runtime forces loop
	## Same cue again: no restart, same player keeps playing.
	assert_true(wiring.play_music("music_explore", 0.0))
	assert_true(wiring.current_music_player() == player)
	## Crossfade (instant) switches cue and player, old one stops.
	assert_true(wiring.play_music("music_combat", 0.0))
	assert_eq(wiring.current_music_cue(), "music_combat")
	assert_true(wiring.current_music_player() != player)
	assert_true(wiring.current_music_player().stream != null)
	assert_false(player.playing)
	## Timed crossfade starts the new cue immediately.
	assert_true(wiring.play_music("music_boss", 0.25))
	assert_eq(wiring.current_music_cue(), "music_boss")
	assert_true(wiring.current_music_player().stream != null)
	wiring.stop_music(0.0)
	assert_eq(wiring.current_music_cue(), "")
	assert_false(wiring.current_music_player().playing)
	assert_false(wiring.play_music("amb_battlefield", 0.0)) ## wrong channel
	_free_wiring(wiring)


func test_ambience_loops_and_stops() -> void:
	var wiring := _make_wiring()
	assert_true(wiring.play_cue("amb_battlefield"))
	assert_eq(wiring.current_ambience_cue(), "amb_battlefield")
	var player := wiring.current_ambience_player()
	assert_true(player.stream != null)
	assert_eq(String(player.bus), "Ambience")
	assert_true((player.stream as AudioStreamOggVorbis).loop)
	assert_true(wiring.play_ambience("amb_briarford", 0.0))
	assert_eq(wiring.current_ambience_cue(), "amb_briarford")
	assert_false(player.playing)
	wiring.stop_ambience(0.0)
	assert_eq(wiring.current_ambience_cue(), "")
	assert_false(wiring.current_ambience_player().playing)
	_free_wiring(wiring)


func test_dialogue_duck_and_restore() -> void:
	var wiring := _make_wiring()
	assert_true(wiring.play_music("music_explore", 0.0))
	assert_almost_eq(wiring.current_music_player().volume_db, 0.0, 0.001)
	wiring.set_dialogue_ducked(true)
	assert_true(wiring.is_ducked())
	assert_almost_eq(wiring.current_music_player().volume_db,
		-8.0, 0.001) ## literal pin: duck mutation must fail
	wiring.set_dialogue_ducked(false)
	assert_false(wiring.is_ducked())
	assert_almost_eq(wiring.current_music_player().volume_db, 0.0, 0.001)
	## Music crossfaded in while ducked starts ducked, then restores.
	wiring.set_dialogue_ducked(true)
	assert_true(wiring.play_music("music_sanctuary", 0.0))
	assert_almost_eq(wiring.current_music_player().volume_db,
		-8.0, 0.001)
	wiring.set_dialogue_ducked(false)
	assert_almost_eq(wiring.current_music_player().volume_db, 0.0, 0.001)
	_free_wiring(wiring)


func test_sfx_cue_off_tree_and_unknown_cue_fail_honestly() -> void:
	var wiring := _make_wiring()
	## One-shots cannot defer to tree entry like music/ambience, and
	## Autowork is off-tree: false, never a fake "played" claim. The
	## in-tree SFX path is exercised by the integrator/QC, not here.
	assert_false(wiring.play_cue("ui_tap"))
	assert_false(wiring.play_cue("no_such_cue"))
	_free_wiring(wiring)


func test_all_113_files_wired_telegraphs_first() -> void:
	## FIX cycle D: audit found 68/111 unwired incl. every telegraph.
	var wiring := _make_wiring()
	var result := wiring.validate()
	assert_true(bool(result["ok"]))
	assert_eq(int(result["wired_files"]), 113)
	for cue: String in ["enemy_frontline_telegraph",
			"enemy_rusher_telegraph", "enemy_shield_telegraph",
			"enemy_swarm_telegraph", "boss_telegraph_slam",
			"boss_telegraph_sweep", "boss_telegraph_pool",
			"boss_telegraph_signature", "boss_signature_strike",
			"death_transition", "music_close", "amb_aldenmere",
			"amb_interior_hearth", "amb_interior_night",
			"amb_corruption_pool", "amb_sanctuary_hum",
			"step_dirt", "step_ford", "step_wood"]:
		assert_true(AudioWiring.CUES.has(cue), cue)
		assert_true(AudioWiring.is_priority_duck_cue(cue)
			or not cue.contains("telegraph"), cue)
	## Every audio file on disk is in the cue map (no orphan clips).
	var wired := {}
	for cue: String in AudioWiring.CUES:
		for rel_path: String in AudioWiring.CUES[cue]:
			wired[rel_path] = true
	for subdir: String in ["sfx", "music", "ambience"]:
		var dir := DirAccess.open("res://assets/audio/" + subdir)
		assert_true(dir != null)
		for file_name: String in dir.get_files():
			if file_name.ends_with(".wav") or file_name.ends_with(".ogg"):
				assert_true(wired.has(subdir + "/" + file_name),
					subdir + "/" + file_name)
	_free_wiring(wiring)


func test_limiter_bus_and_cue_gains() -> void:
	var wiring := _make_wiring()
	assert_true(wiring.has_master_limiter())
	assert_almost_eq(AudioServer.get_bus_volume_db(
		AudioServer.get_bus_index("Ambience")), -5.0, 0.001)
	assert_almost_eq(AudioWiring.cue_gain_db("music_combat"), -6.0, 0.001)
	assert_almost_eq(AudioWiring.cue_gain_db("amb_sanctuary_hum"),
		-3.0, 0.001) ## -8 dB total with the ambience bus
	assert_true(wiring.play_music("music_combat", 0.0))
	assert_almost_eq(wiring.current_music_player().volume_db, -6.0, 0.001)
	assert_true(wiring.play_music("music_close", 0.0))
	assert_eq(wiring.current_music_cue(), "music_close")
	_free_wiring(wiring)


func test_priority_duck_stacks_and_restores() -> void:
	var wiring := _make_wiring()
	assert_true(wiring.play_music("music_explore", 0.0))
	wiring.duck_priority()
	assert_true(wiring.is_priority_ducked())
	assert_almost_eq(wiring.current_music_player().volume_db, -5.0, 0.001)
	wiring.set_dialogue_ducked(true)
	assert_almost_eq(wiring.current_music_player().volume_db, -13.0, 0.001)
	wiring._on_priority_duck_timeout()
	assert_false(wiring.is_priority_ducked())
	assert_almost_eq(wiring.current_music_player().volume_db, -8.0, 0.001)
	wiring.set_dialogue_ducked(false)
	assert_almost_eq(wiring.current_music_player().volume_db, 0.0, 0.001)
	_free_wiring(wiring)
