extends SceneTree
## Cycle 4 integration test: tween juice + visible story
## consequences + combat in town (packet recapture lane).
## Run: blazium --headless --path arena-blazium \
##   --script res://tests/test_cycle4_integration.gd
## Candidate only: device/touch feel/FPS/playtest/user verdict and
## canon dialogue text playback NOT RUN.

var _failures := 0


func _check(name: String, ok: bool, detail: String) -> void:
	print(("PASS " if ok else "FAIL ") + name + " — " + detail)
	if not ok:
		_failures += 1


func _initialize() -> void:
	_run()


func _run() -> void:
	var scene: PackedScene = load(
		"res://maps/briarford_cainos_proof.tscn")
	_check("town_scene_loads", scene != null, "briarford proof")
	if scene == null:
		quit(1)
		return
	var town: Node2D = scene.instantiate()
	root.add_child(town)
	await physics_frame
	await physics_frame
	var story: Node2D = town.story
	var player: CharacterBody2D = town.player
	_check("story_and_combat_in_town", story != null
		and story.blade != null and story.boss_dummy != null
		and story.pocket_dummy != null and story.touch != null,
		"blade+boss+pocket+touch inside town scene")

	# Banner consequence: toast + pennant + persistent marker.
	player.position = Vector2(500, 860)
	await physics_frame
	story.fire("banner_shrine_examine", 0)
	_check("banner_consequence_visible",
		story.consequence_text == "Banner raised"
		and story._pennant.visible
		and story._markers["banner"].visible
		and story._markers["banner"].text == "Banner raised"
		and "toast:Banner raised" in story.juice_events
		and "swap_pop:banner" in story.juice_events,
		"toast+pennant+marker, events=%s" % str(story.juice_events))

	# Graves + pocket-mark consequences stay readable in world.
	player.position = Vector2(590, 1408)
	story.fire("graves_examine", 0)
	story.fire("corruption_pocket_interact", 1)
	_check("west_consequences_visible",
		story._grave_flowers.visible
		and story._markers["graves"].text == "Markers tended"
		and story._markers["pocket"].text == "Pocket marked"
		and story.consequence_text == "Pocket marked for later",
		"flowers+markers+toast")

	# Prompt pop + objective pulse are tween juice, logged.
	_check("prompt_pop_logged", "prompt_pop" in story.juice_events,
		"events=%s" % str(story.juice_events))

	# Combat in town with juice: engage pocket, blade hit lands ->
	# hitstop/shake/damage-number, and time_scale always restores.
	story.fire("corruption_pocket_interact", 0)
	_check("pocket_engaged_marker",
		story._markers["pocket"].text == "Pocket engaged"
		and story.pocket_dummy.visible, "engaged marker + dummy live")
	story.pocket_dummy.health.setup(60.0, 0.0)
	player.position = Vector2(420, 1560)
	town.facing = 0
	await physics_frame
	story.blade.facing_angle = PI * 0.5
	_check("blade_swing_starts", story.blade.try_attack(), "swing")
	for i in 50:
		await physics_frame
	_check("hit_juice_fired", "hitstop" in story.juice_events
		and "shake" in story.juice_events
		and story.damage_numbers_spawned >= 1,
		"hitstop+shake+damage_number, hp=%.0f"
			% story.pocket_dummy.health.health)
	_check("hitstop_restores_time_scale", Engine.time_scale == 1.0,
		"time_scale=%s" % str(Engine.time_scale))

	# Player hurt juice: HP pulse/shake/flash via health signal.
	var hp_before: float = story.player_health.health
	story.player_health.setup(100.0, 0.0)
	var data = load("res://combat_candidate/damage_data.gd").make(
		12.0, &"test", 1, Vector2.ZERO)
	story.player_health.take_damage(data)
	_check("player_hurt_juice", "player_hurt" in story.juice_events
		and story.player_health.health < 100.0,
		"hp %.0f -> %.0f" % [hp_before, story.player_health.health])
	story.player_health.setup(100.0, 0.60)

	# Dash squash tween.
	story.start_dash()
	_check("dash_juice", "dash_squash" in story.juice_events
		and story.dash_left > 0.0, "dash_left=%.2f" % story.dash_left)
	for i in 30:
		await physics_frame
	_check("player_scale_restored",
		player.scale.distance_to(Vector2.ONE) < 0.05,
		"scale=%s" % str(player.scale))

	# Gate consequence: marker names the quiet crank choice.
	player.position = Vector2(3420, 1088)
	story.fire("resonance_gate_interact", 1)
	_check("gate_consequence_visible", story.gate_is_open()
		and story._markers["gate"].text == "Gate open — quiet"
		and story.consequence_text
			== "Gate opened by crank — quiet"
		and "objective_pulse" in story.juice_events,
		"gate marker+toast+objective pulse")

	# Boss in town still gated/live after juice changes.
	player.position = Vector2(3590, 1088)
	town.facing = 2
	await physics_frame
	await physics_frame
	_check("boss_live_in_town", story.boss_dummy.visible
		and story.boss_variant == "quiet"
		and story.objective_text() == "Face the Remnant.",
		"quiet staging, objective=%s" % story.objective_text())

	# Meal -> Second Bowl -> shared table consequence visible.
	story.set_flag("flag_remnant_boss_defeated")
	story.set_flag("flag_remnant_boss_outro_done")
	player.position = Vector2(1280, 1580)
	story.fire("alba_kitchen_interact")
	_check("meal_consequence", story.readers_played.size() == 3
		and story.consequence_text
			== "First meal shared — west road open",
		"readers=%d toast=%s" % [story.readers_played.size(),
			story.consequence_text])
	story.fire("alba_kitchen_interact")
	story.set_flag("flag_second_bowl_cart_home")
	story.set_flag("flag_second_bowl_staged")
	story.fire("alba_kitchen_interact")
	_check("table_consequence_visible", story._table.visible
		and story._markers["table"].text == "Shared table set"
		and story.consequence_text == "Shared table set",
		"table swap+marker+toast")
	print("RESULT ", "PASS" if _failures == 0
		else "FAIL (%d)" % _failures)
	quit(0 if _failures == 0 else 1)
