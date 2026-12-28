extends AutoworkTest
## AUDIO cycle 2: registry events for every previously emitter-less
## one-shot cue (enemy archetypes, boss, Dawnbrand, sanctuary, gate/
## save/pickup/low-hp, UI/movement/steps), emitter API (emit_event/
## emit_enemy/emit_boss), death double-duck fix. Existing 92 cues /
## 111 files only — no new audio. Listening verdict NOT RUN.
## Run: blazium --headless --path . --aw-file=res://tests/gdscript/test_audio04_cycle2.gd


class FakeWiring:
	extends AudioWiring
	var played: Array[String] = []
	func play_cue(cue: String) -> bool:
		played.append(cue)
		return true


func _fake() -> FakeWiring:
	var w := FakeWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	return w


func _free(w: FakeWiring) -> void:
	w.get_parent().remove_child(w)
	w.free()


func test_every_one_shot_cue_has_an_event() -> void:
	assert_eq(AudioWiring.CUES.size(), 94) # +2 Signature cycle16
	assert_eq(AudioEventRegistry.EVENTS.size(), 82)
	var result := AudioEventRegistry.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(String(result["listening"]), "NOT RUN")
	var covered := {}
	for event: StringName in AudioEventRegistry.EVENTS:
		covered[AudioEventRegistry.cue_for(event)] = true
	# 81 one-shot cues covered; 5 music + 8 ambience loop via maps.
	assert_eq(covered.size(), 81)
	for cue: String in AudioWiring.CUES:
		if AudioWiring.MUSIC_CUES.has(cue) \
				or AudioWiring.AMBIENCE_CUES.has(cue):
			continue
		assert_true(covered.has(cue), cue)


func test_enemy_archetype_mapping_and_aliases() -> void:
	for family: StringName in [&"frontline", &"rusher", &"shield",
			&"swarm"]:
		for verb: StringName in AudioEventRegistry.ENEMY_VERBS:
			var event := AudioEventRegistry.enemy_event(family, verb)
			assert_true(AudioEventRegistry.has_event(event),
				"%s/%s" % [family, verb])
	assert_eq(AudioEventRegistry.enemy_event(&"frontline", &"alert"),
		&"enemy_frontline_alert")
	assert_eq(AudioEventRegistry.enemy_event(&"rusher", &"telegraph"),
		&"telegraph_rusher")
	# Game archetypes without a cue family alias by elimination
	# (provisional, ear NOT RUN): bruiser->shield, caster->swarm.
	assert_eq(AudioEventRegistry.enemy_event(&"bruiser", &"defeat"),
		&"enemy_shield_defeat")
	assert_eq(AudioEventRegistry.enemy_event(&"caster", &"telegraph"),
		&"telegraph_swarm")
	# Unknown never silently defaults to frontline.
	assert_eq(AudioEventRegistry.enemy_event(&"boss", &"alert"), &"")
	assert_eq(AudioEventRegistry.enemy_event(&"rusher", &"dance"), &"")
	assert_eq(AudioEventRegistry.enemy_event(&"", &"alert"), &"")


func test_boss_mapping() -> void:
	assert_eq(AudioEventRegistry.boss_event(&"rise"), &"boss_rise")
	assert_eq(AudioEventRegistry.boss_event(&"slam"), &"boss_slam")
	assert_eq(AudioEventRegistry.boss_event(&"sweep"), &"boss_sweep")
	assert_eq(AudioEventRegistry.boss_event(&"stagger"),
		&"boss_stagger")
	assert_eq(AudioEventRegistry.boss_event(&"defeat"), &"boss_defeat")
	assert_eq(AudioEventRegistry.boss_event(&"telegraph_slam"),
		&"telegraph_boss")
	assert_eq(AudioEventRegistry.boss_event(&"telegraph_sweep"),
		&"telegraph_boss_sweep")
	assert_eq(AudioEventRegistry.boss_event(&"telegraph_pool"),
		&"telegraph_boss_pool")
	assert_eq(AudioEventRegistry.boss_event(&"alert"), &"")


func test_emit_enemy_and_boss_dispatch_and_cooldowns() -> void:
	var w := _fake()
	var reg := AudioEventRegistry.new()
	var alert := reg.emit_enemy(&"caster", &"alert", w, null, 10000)
	assert_true(bool(alert["ok"]), str(alert))
	assert_eq(String(alert["cue"]), "enemy_swarm_alert")
	# Same event inside cooldown collapses; another archetype does not.
	assert_eq(String(reg.emit_enemy(&"caster", &"alert", w, null,
		10100)["reason"]), "cooldown")
	assert_true(bool(reg.emit_enemy(&"rusher", &"alert", w, null,
		10100)["ok"]))
	assert_true(bool(reg.emit_boss(&"rise", w, null, 11000)["ok"]))
	assert_true(bool(reg.emit_boss(&"defeat", w, null, 12000)["ok"]))
	var bad := reg.emit_enemy(&"boss", &"alert", w, null, 13000)
	assert_false(bool(bad["ok"]))
	assert_eq(String(bad["reason"]), "unknown_enemy_event")
	assert_eq(String(reg.emit_boss(&"alert", w, null,
		13000)["reason"]), "unknown_boss_event")
	assert_eq(w.played, ["enemy_swarm_alert", "enemy_rusher_alert",
		"boss_rise", "boss_defeat"] as Array[String])
	_free(w)


func test_dawnbrand_sanctuary_gate_save_pickup_low_hp_events() -> void:
	var w := _fake()
	var reg := AudioEventRegistry.new()
	var now := 10000
	for event: StringName in [&"dawnbrand_cast", &"dawnbrand_arc",
			&"dawnbrand_impact", &"dawnbrand_ready",
			&"sanctuary_cleanse", &"sanctuary_secured",
			&"sanctuary_menu_open", &"sanctuary_menu_close",
			&"sanctuary_repair_confirm", &"gate_resonance_open",
			&"gate_resonance_denied", &"repair_start",
			&"repair_complete", &"repair_denied", &"save_confirm",
			&"pickup_material", &"low_hp_warn", &"level_up",
			&"analysis_complete", &"shield_block", &"stagger_break",
			&"landing", &"skid", &"interact_prompt", &"ui_cancel",
			&"ui_denied", &"ui_choice", &"ui_skip", &"step_wood"]:
		var r := reg.emit_event(event, w, null, now)
		assert_true(bool(r["ok"]), "%s %s" % [event, r])
		assert_eq(String(r["cue"]), String(event), String(event))
		now += 2000
	# UI-routed remainder really lands on the UI bus/priority.
	assert_eq(AudioWiring.bus_for_cue("save_confirm"), "UI")
	assert_eq(AudioWiring.bus_for_cue("analysis_complete"), "UI")
	assert_eq(AudioWiring.cue_priority("ui_choice"), 5)
	# Payoff/warning cues outrank footsteps (voice stealing).
	for cue: String in ["dawnbrand_impact", "low_hp_warn",
			"boss_defeat", "enemy_swarm_defeat", "stagger_break"]:
		assert_eq(AudioWiring.cue_priority(cue), 2, cue)
	assert_eq(AudioWiring.cue_priority("step_wood"), 4)
	_free(w)


func test_emit_event_acquires_controller_duck_only() -> void:
	var w := _fake()
	var duck := AudioDuckController.new()
	add_child(duck)
	var reg := AudioEventRegistry.new()
	var ult := reg.emit_event(&"ultimate", w, duck, 10000)
	assert_true(bool(ult["ok"]), str(ult))
	assert_true(bool(ult["duck_acquired"]))
	assert_true(duck.is_active(&"ultimate"))
	duck.release_all()
	var death := reg.emit_event(&"elyra_death", w, duck, 12000)
	assert_true(bool(death["duck_acquired"]))
	assert_true(duck.is_active(&"death"))
	assert_almost_eq(duck.target_offset_db("Music"), -10.0, 0.001)
	assert_almost_eq(duck.target_offset_db("Ambience"), -8.0, 0.001)
	duck.release_all()
	# Wiring-owned telegraph duck is never bus-acquired (double-duck).
	var tele := reg.emit_enemy(&"rusher", &"telegraph", w, duck, 14000)
	assert_true(bool(tele["ok"]), str(tele))
	assert_false(bool(tele["duck_acquired"]))
	assert_true(duck.active_profiles().is_empty())
	# No controller: cue still plays, duck honestly reported unacquired.
	var bare := reg.emit_event(&"ultimate", w, null, 16000)
	assert_true(bool(bare["ok"]))
	assert_false(bool(bare["duck_acquired"]))
	remove_child(duck)
	duck.free()
	_free(w)


func test_death_no_longer_double_ducks() -> void:
	# Wiring priority duck must not stack on the death profile.
	assert_false(AudioWiring.is_priority_duck_cue("death_transition"))
	assert_false(AudioWiring.PRIORITY_DUCK_CUES.has("death_transition"))
	# Telegraphs/hurt/boss-slam still priority-duck.
	for cue: String in ["enemy_rusher_telegraph",
			"boss_telegraph_pool", "player_hit",
			"player_heavy_hit", "boss_slam"]:
		assert_true(AudioWiring.is_priority_duck_cue(cue), cue)
	var profile: Dictionary = \
		AudioEventRegistry.DUCK_PROFILES[&"death"]
	assert_almost_eq(float(profile["Music"]),
		AudioEventRegistry.DEATH_MUSIC_DUCK_DB, 0.001)
	assert_almost_eq(AudioEventRegistry.DEATH_MUSIC_DUCK_DB, -10.0,
		0.001)
	# Death + pause stacking stays capped, never buries the mix.
	assert_almost_eq(AudioEventRegistry.stacked_offset_db(
		[&"death", &"pause"], "Music"), -14.0, 0.001)
