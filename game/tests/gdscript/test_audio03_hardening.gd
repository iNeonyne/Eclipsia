extends AutoworkTest
## AUDIO-03 hardening (2026-12-28 audit): non-finite inputs must not
## poison bus volumes or stick ducks on, priority-duck expiry runs in
## pause, duck acquired before its bus exists applies once it appears,
## release_all uses the slowest release, recreated buses keep audit
## gain, limiter self-heals, bind_dialogue is single-owner.
## Listening verdict NOT RUN (headless dummy driver hears nothing).
## Run: blazium --headless --path . --aw-file=res://tests/gdscript/test_audio03_hardening.gd


func _wiring() -> AudioWiring:
	var w := AudioWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	return w


func _free_wiring(w: AudioWiring) -> void:
	w.stop_music(0.0)
	w.stop_ambience(0.0)
	w.get_parent().remove_child(w)
	w.free()


func test_non_finite_volume_inputs_rejected() -> void:
	var w := _wiring()
	var idx := AudioServer.get_bus_index("Music")
	assert_true(w.set_volume(&"Music", 0.5))
	var before_db := AudioServer.get_bus_volume_db(idx)
	# NaN previously returned true and poisoned get_volume/_volumes;
	# set_bus_volume_db(NaN) set the actual bus volume to NaN.
	assert_false(w.set_volume(&"Music", NAN))
	assert_false(w.set_bus_volume_db("Music", NAN))
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), before_db, 0.001)
	assert_almost_eq(w.get_volume(&"Music"), 0.5, 0.001)
	assert_false(is_nan(AudioServer.get_bus_volume_db(idx)))
	# Inf still clamps like an out-of-range slider value.
	assert_true(w.set_volume(&"Music", INF))
	assert_almost_eq(w.get_volume(&"Music"), 1.0, 0.001)
	assert_true(w.set_bus_volume_db("Music", -INF))
	assert_true(AudioServer.is_bus_mute(idx))
	w.set_volume(&"Music", 1.0) ## restore for other tests
	_free_wiring(w)


func test_set_bus_volume_db_emits_volume_changed() -> void:
	var w := _wiring()
	var seen: Array = []
	w.volume_changed.connect(
		func(bus: StringName, linear: float) -> void:
			seen.append([bus, linear]))
	assert_true(w.set_bus_volume_db("SFX", linear_to_db(0.25)))
	assert_eq(seen.size(), 1)
	assert_eq(seen[0][0], &"SFX")
	assert_almost_eq(float(seen[0][1]), 0.5, 0.001)
	w.set_volume(&"SFX", 1.0)
	_free_wiring(w)


func test_fade_and_duck_seconds_sanitized() -> void:
	assert_almost_eq(AudioWiring.sanitize_fade_seconds(NAN),
		AudioWiring.DEFAULT_FADE_SECONDS, 0.001)
	assert_almost_eq(AudioWiring.sanitize_fade_seconds(NAN, 0.0), 0.0, 0.001)
	assert_almost_eq(AudioWiring.sanitize_fade_seconds(INF), 30.0, 0.001)
	assert_almost_eq(AudioWiring.sanitize_fade_seconds(-2.0), 0.0, 0.001)
	assert_almost_eq(AudioWiring.sanitize_duck_seconds(NAN),
		AudioWiring.PRIORITY_DUCK_SECONDS, 0.001)
	assert_almost_eq(AudioWiring.sanitize_duck_seconds(INF), 30.0, 0.001)
	var w := _wiring()
	# NaN fade must not leave a stuck/silent channel.
	assert_true(w.play_music("music_explore", NAN))
	assert_eq(w.current_music_cue(), "music_explore")
	w.stop_music(NAN)
	assert_eq(w.current_music_cue(), "")
	_free_wiring(w)


func test_priority_duck_timer_runs_in_pause() -> void:
	var w := _wiring()
	# Music players are PROCESS_MODE_ALWAYS; a pausable expiry timer
	# left music priority-ducked for the whole pause.
	assert_eq(w._priority_timer.process_mode, Node.PROCESS_MODE_ALWAYS)
	_free_wiring(w)


func test_duck_rejects_nan_and_inf_is_held() -> void:
	var w := _wiring()
	var duck := AudioDuckController.new()
	add_child(duck)
	assert_false(duck.acquire(&"ultimate", NAN))
	assert_false(duck.is_active(&"ultimate"))
	assert_true(duck.acquire(&"ultimate", INF)) ## held, like seconds < 0
	duck.update(10.0)
	assert_true(duck.is_active(&"ultimate"))
	assert_almost_eq(duck.offset_db("Ambience"), -3.0, 0.01)
	duck.update(NAN) ## must not poison offsets
	assert_almost_eq(duck.offset_db("Ambience"), -3.0, 0.01)
	duck.release_all()
	duck.update(10.0)
	assert_almost_eq(duck.offset_db("Ambience"), 0.0, 0.01)
	remove_child(duck)
	duck.free()
	_free_wiring(w)


func test_release_all_uses_slowest_release() -> void:
	var w := _wiring()
	var duck := AudioDuckController.new()
	add_child(duck)
	# Death (release 1.5 s) acquired first, pause (0.4 s) second:
	# last-noted-wins released the stack at the pause rate.
	assert_true(duck.acquire(&"death"))
	assert_true(duck.acquire(&"pause"))
	duck.update(5.0)
	assert_almost_eq(duck.offset_db("Music"), -14.0, 0.01) ## stack cap
	duck.release_all()
	for i: int in 3:
		duck.update(0.1)
	assert_true(duck.offset_db("Music") < -9.0,
		"release_all let go too fast: %s" % duck.offset_db("Music"))
	duck.update(10.0)
	assert_almost_eq(duck.offset_db("Music"), 0.0, 0.01)
	remove_child(duck)
	duck.free()
	_free_wiring(w)


func test_duck_before_bus_exists_and_recreated_bus_gain() -> void:
	var w := _wiring()
	var duck := AudioDuckController.new()
	add_child(duck)
	var amb := AudioServer.get_bus_index("Ambience")
	AudioServer.remove_bus(amb)
	assert_eq(AudioServer.get_bus_index("Ambience"), -1)
	assert_true(duck.acquire(&"ultimate"))
	duck.update(1.0) ## bus absent: nothing to apply yet, no crash
	w.ensure_buses()
	amb = AudioServer.get_bus_index("Ambience")
	assert_true(amb >= 0)
	# Recreated bus keeps the -5 dB audit gain, not 0 dB.
	assert_almost_eq(AudioServer.get_bus_volume_db(amb), -5.0, 0.01)
	duck.update(1.0)
	# Lazy capture: the held duck now applies on the new bus.
	assert_almost_eq(duck.offset_db("Ambience"), -3.0, 0.01)
	assert_almost_eq(AudioServer.get_bus_volume_db(amb), -8.0, 0.01)
	duck.release_all()
	duck.update(10.0)
	assert_almost_eq(AudioServer.get_bus_volume_db(amb), -5.0, 0.01)
	w.set_volume(&"Ambience", 1.0) ## restore for other tests
	remove_child(duck)
	duck.free()
	_free_wiring(w)


func test_master_limiter_self_heals() -> void:
	var w := _wiring()
	assert_true(w.has_master_limiter())
	var master := AudioServer.get_bus_index("Master")
	for i: int in AudioServer.get_bus_effect_count(master):
		if AudioServer.get_bus_effect(master, i) is AudioEffectLimiter:
			AudioServer.remove_bus_effect(master, i)
			break
	assert_false(w.has_master_limiter())
	w.ensure_buses()
	assert_true(w.has_master_limiter())
	_free_wiring(w)


func test_bind_dialogue_single_owner() -> void:
	var dlg := Node.new()
	dlg.add_user_signal("dialogue_started",
		[{"name": "id", "type": TYPE_STRING}])
	dlg.add_user_signal("dialogue_finished",
		[{"name": "id", "type": TYPE_STRING},
		{"name": "skipped", "type": TYPE_BOOL}])
	dlg.add_user_signal("line_shown",
		[{"name": "line", "type": TYPE_STRING},
		{"name": "speaker", "type": TYPE_STRING}])
	add_child(dlg)
	var w1 := _wiring()
	var w2 := _wiring()
	w1.bind_dialogue(dlg)
	w1.bind_dialogue(dlg) ## same owner twice: still one connection
	assert_eq(dlg.get_signal_connection_list("line_shown").size(), 1)
	w2.bind_dialogue(dlg) ## second live owner refused: no double cue
	assert_eq(dlg.get_signal_connection_list("line_shown").size(), 1)
	_free_wiring(w1)
	w2.bind_dialogue(dlg) ## owner freed: rebinding works
	assert_eq(dlg.get_signal_connection_list("line_shown").size(), 1)
	remove_child(dlg)
	dlg.free()
	_free_wiring(w2)


func test_one_shot_stream_cache_and_pool_busy_unknown() -> void:
	var w := _wiring()
	var first := w._load_cue_stream("blade_hit")
	assert_true(first != null)
	for i: int in 3:
		w._load_cue_stream("blade_hit")
	# Variant rotation wraps to the cached first stream object.
	assert_true(w._load_cue_stream("blade_hit") == first)
	assert_eq(w.pool_busy_count("NoSuchBus"), -1)
	assert_eq(w.pool_busy_count("SFX"), 0)
	_free_wiring(w)
