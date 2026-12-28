extends AutoworkTest
## AUDIO-01 wiring proof: registry vs emitters, ducking, bus volumes,
## pooled players (Playbook 14 §5/§10, 109). Listening verdict NOT RUN
## (Neonyne gate; headless dummy driver hears nothing).
## Run: blazium --headless --path . --aw-file=res://tests/gdscript/test_audio01_wiring.gd


func _wiring() -> AudioWiring:
	var w := AudioWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	return w


func _free_wiring(w: AudioWiring) -> void:
	w.stop_music(0.0)
	w.stop_ambience(0.0)
	w.get_parent().remove_child(w)
	w.free()


func test_registry_covers_emitted_events_and_routing() -> void:
	# main_3d emits quest_update (x3) and interact_confirm; both were
	# unregistered and dispatched to unknown_event silence.
	assert_true(AudioEventRegistry.has_event(&"quest_update"))
	assert_true(AudioEventRegistry.has_event(&"interact_confirm"))
	assert_eq(AudioEventRegistry.EVENTS.size(), 82) # +2 Signature cycle16
	assert_eq(AudioEventRegistry.MUSIC_STATES.size(), 5)
	assert_eq(AudioEventRegistry.AMBIENCE_ZONES.size(), 8)
	var result := AudioEventRegistry.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(String(result["listening"]), "NOT RUN")
	for event: StringName in AudioEventRegistry.EVENTS:
		var e: Dictionary = AudioEventRegistry.EVENTS[event]
		assert_eq(AudioWiring.bus_for_cue(String(e["cue"])),
			String(e["bus"]), String(event))
		assert_eq(AudioWiring.cue_priority(String(e["cue"])),
			int(e["priority"]), String(event))
	assert_eq(AudioWiring.bus_for_cue("interact_confirm"), "UI")
	assert_eq(AudioWiring.bus_for_cue("unlock_card"), "UI")
	assert_eq(AudioWiring.bus_for_cue("blade_hit"), "SFX")
	assert_eq(AudioWiring.bus_for_cue("music_boss"), "Music")
	assert_eq(AudioWiring.bus_for_cue("amb_briarford"), "Ambience")
	assert_eq(AudioWiring.cue_priority("boss_telegraph_slam"), 0)
	assert_eq(AudioWiring.cue_priority("player_hit"), 1)
	assert_eq(AudioWiring.cue_priority("ui_tap"), 5)


class FakeWiring:
	extends AudioWiring
	var played: Array[String] = []
	func play_cue(cue: String) -> bool:
		played.append(cue)
		return true


func test_dispatch_quest_and_interact_events_play() -> void:
	# Autowork is off-tree and real one-shots refuse off-tree by design;
	# dispatch is proven against a recording fake (real pool routing is
	# covered by bus_for_cue/steal_index + headless boot log scan).
	var w := FakeWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	var reg := AudioEventRegistry.new()
	var quest := reg.dispatch(&"quest_update", w, 10000)
	assert_true(bool(quest["ok"]), str(quest))
	assert_eq(String(quest["cue"]), "unlock_card")
	assert_eq(String(quest["bus"]), "UI")
	var again := reg.dispatch(&"quest_update", w, 10100)
	assert_false(bool(again["ok"]))
	assert_eq(String(again["reason"]), "cooldown")
	assert_true(bool(reg.dispatch(&"interact_confirm", w, 11000)["ok"]))
	assert_false(bool(reg.dispatch(&"no_such_event", w, 12000)["ok"]))
	assert_eq(w.played, ["unlock_card", "interact_confirm"]
		as Array[String])
	_free_wiring(w)


func test_ambience_slider_preserves_audit_bus_gain() -> void:
	var w := _wiring()
	var idx := AudioServer.get_bus_index("Ambience")
	assert_true(w.set_volume(&"Ambience", 1.0))
	# Slider full = audit gain -5 dB, not 0 dB (mix offset preserved).
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), -5.0, 0.001)
	assert_almost_eq(w.get_volume(&"Ambience"), 1.0, 0.001)
	assert_true(w.set_volume(&"Ambience", 0.5))
	assert_almost_eq(AudioServer.get_bus_volume_db(idx),
		linear_to_db(0.25) - 5.0, 0.001)
	assert_almost_eq(w.get_volume(&"Ambience"), 0.5, 0.001)
	w.set_volume(&"Ambience", 1.0) ## restore for other tests
	_free_wiring(w)


func test_pool_priority_stealing_and_ui_pool_separation() -> void:
	var w := _wiring()
	assert_eq(int(w.pool_sizes()["SFX"]), AudioWiring.POOL_SIZE)
	assert_eq(int(w.pool_sizes()["UI"]), AudioWiring.UI_POOL_SIZE)
	assert_eq(AudioWiring.STACK_GUARD_MS, 40)
	# Full SFX pool of telegraph/hurt voices (0,0,1,1) + one hit (2):
	# a footstep (4) is refused, an equal hit (2) steals the hit slot,
	# a telegraph (0) steals the oldest lowest-priority voice.
	var priorities := [0, 0, 1, 1, 2]
	var seqs := [1, 2, 3, 4, 5]
	assert_eq(AudioWiring.steal_index(priorities, seqs, 4), -1)
	assert_eq(AudioWiring.steal_index(priorities, seqs, 5), -1)
	assert_eq(AudioWiring.steal_index(priorities, seqs, 2), 4)
	assert_eq(AudioWiring.steal_index(priorities, seqs, 0), 4)
	# Among equal lowest priority, oldest sequence is stolen.
	assert_eq(AudioWiring.steal_index([3, 3, 0], [9, 4, 1], 3), 1)
	assert_eq(AudioWiring.steal_index([], [], 0), -1)
	_free_wiring(w)


func test_duck_release_timing_external_change_and_stale_base() -> void:
	var w := _wiring()
	var duck := AudioDuckController.new()
	add_child(duck)
	assert_eq(duck.process_mode, Node.PROCESS_MODE_ALWAYS)
	var idx := AudioServer.get_bus_index("Ambience")
	var base := AudioServer.get_bus_volume_db(idx)
	# External (HUD) change while ducked is absorbed, not stomped.
	assert_true(duck.acquire(&"ultimate"))
	duck.update(1.0)
	assert_almost_eq(duck.offset_db("Ambience"), -3.0, 0.01)
	AudioServer.set_bus_volume_db(idx, base - 1.0) ## user +2 dB
	duck.release(&"ultimate")
	duck.update(3.0)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), base + 2.0, 0.01)
	AudioServer.set_bus_volume_db(idx, base)
	# Death release (1.5 s profile) is not floored to ~0.3 s.
	assert_true(duck.acquire(&"death"))
	duck.update(2.0)
	assert_almost_eq(duck.offset_db("Ambience"), -8.0, 0.01)
	duck.release(&"death")
	for i: int in 3:
		duck.update(0.1)
	assert_true(duck.offset_db("Ambience") < -4.0,
		"death duck released too fast: %s" % duck.offset_db("Ambience"))
	duck.update(5.0)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), base, 0.01)
	# Acquire+release before any update must not keep a stale base.
	assert_true(duck.acquire(&"ultimate"))
	duck.release(&"ultimate")
	duck.update(0.016)
	AudioServer.set_bus_volume_db(idx, base + 3.0)
	assert_true(duck.acquire(&"ultimate"))
	duck.update(1.0)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), base, 0.01)
	duck.release(&"ultimate")
	duck.update(3.0)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), base + 3.0, 0.01)
	AudioServer.set_bus_volume_db(idx, base)
	remove_child(duck)
	duck.free()
	_free_wiring(w)


func test_pause_process_modes_and_validate() -> void:
	var w := _wiring()
	# Music (ducked) and UI run in pause; ambience/world pause.
	assert_eq(w.current_music_player().process_mode,
		Node.PROCESS_MODE_ALWAYS)
	assert_eq(w.current_ambience_player().process_mode,
		Node.PROCESS_MODE_INHERIT)
	var result := w.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(int(result["cues"]), 94)
	assert_eq(int(result["wired_files"]), 113)
	assert_true(bool(result["limiter"]))
	assert_eq(String(result["listening"]), "NOT RUN")
	_free_wiring(w)
