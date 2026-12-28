extends AutoworkTest
## Audio event registry + duck controller, pooled VFX (fake halo, no post
## glow/dynamic lights), surface response (99). Listening/visual/device
## verdicts NOT RUN. Run: blazium --headless --path . --aw-dir=res://tests/gdscript


func _wiring() -> AudioWiring:
	# Autowork test nodes are off-tree; one-shot SFX needs a real tree,
	# so attach to the SceneTree root like the integrator would.
	var w := AudioWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	return w


func _free_wiring(w: AudioWiring) -> void:
	w.stop_music(0.0)
	w.stop_ambience(0.0)
	w.get_parent().remove_child(w)
	w.free()


func test_registry_validates_against_wiring() -> void:
	var result := AudioEventRegistry.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_true(AudioEventRegistry.EVENTS.size() >= 15)
	for state: StringName in AudioEventRegistry.MUSIC_STATES:
		assert_true(AudioWiring.MUSIC_CUES.has(
			String(AudioEventRegistry.MUSIC_STATES[state])))
	# Stacked duck cap.
	assert_eq(AudioEventRegistry.stacked_offset_db(
		[&"pause", &"ultimate"], "Ambience"), -14.0)
	assert_eq(AudioEventRegistry.stacked_offset_db([&"ultimate"], "Music"), 0.0)


class FakeWiring:
	extends AudioWiring
	var played: Array[String] = []
	func play_cue(cue: String) -> bool:
		played.append(cue)
		return true


func test_registry_dispatch_cooldown_and_unknown() -> void:
	# Real AudioWiring refuses one-shots off-tree (Autowork never iterates);
	# dispatch logic is tested against a recording fake, real wiring via
	# validate + music/ambience state below.
	var w := FakeWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	var reg := AudioEventRegistry.new()
	assert_true(bool(reg.dispatch(&"hit_confirm", w, 1000)["ok"]))
	var suppressed := reg.dispatch(&"hit_confirm", w, 1010)
	assert_false(bool(suppressed["ok"]))
	assert_eq(String(suppressed["reason"]), "cooldown")
	assert_true(bool(reg.dispatch(&"hit_confirm", w, 1100)["ok"]))
	assert_false(bool(reg.dispatch(&"no_such_event", w, 2000)["ok"]))
	assert_true(reg.set_music_state(&"explore", w, 0.0))
	assert_eq(w.current_music_cue(), "music_explore")
	assert_false(reg.set_music_state(&"nope", w, 0.0))
	assert_true(reg.set_ambience_zone(&"briarford", w, 0.0))
	assert_eq(w.played, ["blade_hit", "blade_hit"] as Array[String])
	_free_wiring(w)


func test_duck_controller_owned_profiles_only_and_restores() -> void:
	var w := _wiring()
	var duck := AudioDuckController.new()
	add_child(duck)
	# Wiring-owned profiles refused (no double-duck).
	assert_false(duck.acquire(&"dialogue"))
	assert_false(duck.acquire(&"telegraph"))
	assert_false(duck.acquire(&"nope"))
	var idx := AudioServer.get_bus_index("Ambience")
	var base := AudioServer.get_bus_volume_db(idx)
	assert_true(duck.acquire(&"ultimate"))
	duck.update(1.0)
	assert_almost_eq(duck.offset_db("Ambience"), -3.0, 0.01)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), base - 3.0, 0.01)
	duck.release(&"ultimate")
	duck.update(2.0)
	assert_almost_eq(duck.offset_db("Ambience"), 0.0, 0.01)
	assert_almost_eq(AudioServer.get_bus_volume_db(idx), base, 0.01)
	# Timed duck expires by itself.
	assert_true(duck.acquire(&"death", 0.5))
	duck.update(0.6)
	assert_false(duck.is_active(&"death"))
	duck.update(3.0)
	remove_child(duck)
	duck.free()
	_free_wiring(w)


func _manager() -> VfxManager:
	var m := VfxManager.new()
	add_child(m)
	m.prewarm()
	return m


func _free_manager(m: VfxManager) -> void:
	m.clear_all()
	remove_child(m)
	m.free()


func test_vfx_pools_caps_and_stealing_rules() -> void:
	var m := _manager()
	for i in 20: # sparks steal oldest, never exceed pool
		assert_true(m.spawn_hit_sparks(Vector3.ZERO, Vector3.RIGHT) != null)
	assert_eq(m.active_count(&"hit_sparks"), 16)
	var exhausted := [0]
	m.pool_exhausted.connect(func(_k: StringName) -> void: exhausted[0] += 1)
	for i in 6:
		assert_true(m.spawn_telegraph(Vector3.ZERO,
			TelegraphMarker3D.Shape.CIRCLE, 2.0) != null)
	# 7th telegraph: never stolen, fails loud.
	assert_true(m.spawn_telegraph(Vector3.ZERO,
		TelegraphMarker3D.Shape.CIRCLE, 2.0) == null)
	assert_eq(exhausted[0], 1)
	assert_eq(m.active_count(&"telegraph"), 6)
	for i in 15:
		assert_true(m.spawn_halo(Vector3.ZERO) != null)
	assert_true(m.active_count(&"halo") <= FakeHalo3D.MAX_HALOS)
	var stats := m.stats()
	assert_eq(int(stats["dynamic_lights"]), 0)
	assert_false(bool(stats["post_glow_low"]))
	_free_manager(m)


func test_telegraph_shapes_progress_and_strike() -> void:
	var marker := TelegraphMarker3D.new()
	add_child(marker)
	for shape: TelegraphMarker3D.Shape in [TelegraphMarker3D.Shape.CIRCLE,
			TelegraphMarker3D.Shape.CONE, TelegraphMarker3D.Shape.LINE,
			TelegraphMarker3D.Shape.RING]:
		marker.configure(shape, 2.5, 1.2, 70.0, 0.55)
		assert_true(marker.is_active())
		assert_almost_eq(marker.radius, 2.5, 0.001) # exact damage radius
		marker.set_progress(0.5)
		assert_almost_eq(marker.progress, 0.5, 0.001)
		marker.set_progress(2.0)
		assert_almost_eq(marker.progress, 1.0, 0.001)
	marker.strike()
	marker.update(0.05)
	assert_false(marker.is_active()) # never lingers into damage phase
	remove_child(marker)
	marker.free()


func test_hit_sparks_tiers_and_direction() -> void:
	var sparks := HitSparks3D.new()
	add_child(sparks)
	assert_eq(sparks.burst(Vector3.RIGHT, HitSparks3D.Tier.LIGHT), 12)
	assert_eq(sparks.burst(Vector3.RIGHT, HitSparks3D.Tier.HEAVY,
		HitSparks3D.Source.CORRUPTION), 22)
	assert_true(sparks.burst(Vector3.ZERO, HitSparks3D.Tier.KILL) <= 40)
	assert_eq(sparks.burst(Vector3.RIGHT, HitSparks3D.Tier.LIGHT,
		HitSparks3D.Source.ELYRA, 0.55), 7) # Low amount_ratio
	sparks.update(1.0)
	assert_false(sparks.is_active())
	remove_child(sparks)
	sparks.free()


func test_shard_transform_staging_240_320ms() -> void:
	assert_eq(ShardTransformVfx.clamp_duration_ms(100), 240)
	assert_eq(ShardTransformVfx.clamp_duration_ms(999), 320)
	assert_eq(ShardTransformVfx.stage_at(0.1), ShardTransformVfx.Stage.GATHER)
	assert_eq(ShardTransformVfx.stage_at(0.5), ShardTransformVfx.Stage.TRAVEL)
	assert_eq(ShardTransformVfx.stage_at(0.9), ShardTransformVfx.Stage.LOCK)
	var vfx := ShardTransformVfx.new()
	add_child(vfx)
	var from_pos: Array = []
	var to_pos: Array = []
	for i in ShardTransformVfx.SHARD_COUNT:
		var a := TAU * float(i) / ShardTransformVfx.SHARD_COUNT
		from_pos.append(Vector3(cos(a), 1.0, sin(a)))
		to_pos.append(Vector3(-1.0 + 0.18 * i, 1.2, 0.0))
	assert_false(vfx.play(from_pos.slice(0, 5), to_pos)) # bad slot set
	assert_true(vfx.play(from_pos, to_pos, 100))
	assert_eq(vfx.duration_ms, 240)
	vfx.update(0.12)
	assert_eq(vfx.stage, ShardTransformVfx.Stage.TRAVEL)
	vfx.update(0.12)
	assert_eq(vfx.stage, ShardTransformVfx.Stage.DONE)
	assert_false(vfx.is_active())
	for i in ShardTransformVfx.SHARD_COUNT:
		assert_true(vfx.shard_position(i).distance_to(to_pos[i]) < 0.01)
	remove_child(vfx)
	vfx.free()


func test_sanctuary_glow_fake_halo_no_lights() -> void:
	assert_false(FakeHalo3D.POST_GLOW_LOW)
	assert_false(FakeHalo3D.POST_GLOW_ANY_TIER)
	var glow := SanctuaryGlow3D.new()
	add_child(glow)
	glow.activate(2.2, 1.0)
	assert_true(glow.is_active())
	glow.update(0.5)
	var stack: Array[Node] = [glow]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		assert_false(n is Light3D, "dynamic light in sanctuary glow")
		for c: Node in n.get_children():
			stack.append(c)
	glow.reset()
	assert_false(glow.is_active())
	remove_child(glow)
	glow.free()


func test_surface_response_closed_tags_no_defaults() -> void:
	var result := SurfaceResponse.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	for tag: StringName in SurfaceResponse.TAGS:
		assert_false(SurfaceResponse.response_for(tag).is_empty())
	assert_true(SurfaceResponse.response_for(&"lava").is_empty())
	assert_true(SurfaceResponse.response_for(&"").is_empty())
	assert_true(SurfaceResponse.response_for(&"grass", [&"bogus"]).is_empty())
	# Canon: corruption never in Briarford plaza.
	assert_true(SurfaceResponse.response_for(&"plaza_stone",
		[&"corrupted"], true).is_empty())
	assert_false(SurfaceResponse.response_for(&"grass", [&"corrupted"]).is_empty())
	var ford := SurfaceResponse.response_for(&"ford_bed")
	assert_eq(String(ford["cue"]), "step_ford")
	assert_eq(StringName(ford["particle"]), &"splash")
	assert_almost_eq(float(ford["speed"]), 0.72, 0.001) # wading slow
	var marble := SurfaceResponse.response_for(&"sanctuary_marble")
	assert_true(float(marble["gain_db"]) < 0.0) # safety sounds quieter


func test_surface_trigger_hooks_audio_and_vfx() -> void:
	var w := _wiring()
	var m := _manager()
	var surface := SurfaceResponse.new()
	var r := surface.trigger(&"ford_bed", Vector3.ZERO, w, m)
	assert_false(r.is_empty())
	assert_eq(m.active_count(&"surface"), 1)
	assert_false(m.spawn_surface(&"bogus_kind", Vector3.ZERO))
	assert_true(surface.trigger(&"unknown_tag", Vector3.ZERO, w, m).is_empty())
	m.update(1.0)
	assert_eq(m.active_count(&"surface"), 0)
	_free_manager(m)
	_free_wiring(w)


func test_vfx_scenes_load() -> void:
	for path: String in ["res://scenes/vfx/vfx_manager.tscn",
			"res://scenes/vfx/telegraph_marker.tscn",
			"res://scenes/vfx/hit_sparks.tscn",
			"res://scenes/vfx/sanctuary_glow.tscn",
			"res://scenes/vfx/shard_transform.tscn"]:
		var scene := load(path) as PackedScene
		assert_true(scene != null, path)
		var node := scene.instantiate()
		assert_true(node != null, path)
		node.free()
