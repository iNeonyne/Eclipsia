extends SceneTree
## Cycle 3 integration headless test: story triggers/staging +
## combat arena inside the Briarford town candidate.
## Run: blazium --headless --path arena-blazium \
##   --script res://tests/test_cycle3_integration.gd
## Candidate only: device/touch feel/FPS/playtest/user verdict and
## canon dialogue text playback NOT RUN (game/ runner owns text).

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
	_check("story_integrated", story != null and town.external_touch,
		"story_world wired, touch owned by combat controls")
	_check("triggers_registered", story.TRIGGERS.size() >= 8,
		"triggers=%d" % story.TRIGGERS.size())
	_check("combat_in_town", story.blade != null
		and story.boss_dummy != null and story.pocket_dummy != null
		and story.touch != null and story.attack_button != null,
		"blade+boss+pocket+touch in town scene")
	_check("a114_idle_no_shards", not story.blade.shards_visible()
		and not story.blade.blade_visible(),
		"no blade/shards idle (A-114)")
	_check("objective_gate_first",
		story.objective_text() == "Open the resonance gate.",
		story.objective_text())

	# Staging honesty: pre-found, companions never stage/teleport.
	story.set_flag("flag_ch1_found_done", false)
	player.position = Vector2(420, 800)
	await physics_frame
	_check("prefound_banner_refused",
		not bool(story.fire("banner_shrine_examine", 0)["ok"])
		and story.staged_actors().is_empty(),
		"banner requires found; no Nia/Maren staging pre-found")
	story.set_flag("flag_ch1_found_done", true)
	await physics_frame
	_check("found_staging_actors",
		"nia" in story.staged_actors()
		and "maren" in story.staged_actors(),
		"actors=%s" % str(story.staged_actors()))
	_check("prompt_banner",
		story.prompt_text().contains("fallen banner"),
		story.prompt_text())

	# Choice pending lands nothing; skip keeps it retryable.
	var pending: Dictionary = story.fire("banner_shrine_examine")
	_check("choice_pending_no_flags",
		bool(pending["ok"])
		and not story.has_flag("flag_banner_raised")
		and story.pending_trigger_id == "banner_shrine_examine",
		"pending only, no half-landing")
	story.pending_trigger_id = ""
	var raised: Dictionary = story.fire("banner_shrine_examine", 0)
	_check("banner_raised_exclusive", bool(raised["ok"])
		and story.has_flag("flag_banner_raised")
		and not story.has_flag("flag_banner_left_resting"),
		"raise lands, sibling clear")
	player.position = Vector2(420, 1408)
	var tended: Dictionary = story.fire("graves_examine", 0)
	_check("graves_tended_swap", bool(tended["ok"])
		and story.has_flag("flag_graves_tended")
		and story._grave_flowers.visible,
		"tended + flower swap visible")

	# Corruption pocket: mark -> engage -> loss retry -> cleanse.
	player.position = Vector2(760, 1408)
	story.fire("corruption_pocket_interact", 1)
	_check("pocket_marked", story.corruption_pocket_state() == "marked"
		and not story.pocket_dummy.visible, "marked, no fight yet")
	story.fire("corruption_pocket_interact", 0)
	_check("pocket_engaged", story.corruption_pocket_state() == "engaged"
		and story.pocket_dummy.visible, "engaged, dummy live")
	story.resolve_corruption_pocket(false)
	_check("pocket_loss_retryable",
		story.corruption_pocket_state() == "dormant"
		and not story.has_flag("flag_corruption_pocket_cleansed"),
		"loss clears engaged only, retryable")
	story.fire("corruption_pocket_interact", 0)
	story.pocket_dummy.health.setup(1.0, 0.0)
	town.facing = 0 # south, toward pocket dummy below player
	player.position = Vector2(760, 1318)
	await physics_frame
	story.blade.facing_angle = PI * 0.5
	_check("blade_attack_starts", story.blade.try_attack(),
		"one crystal blade swing")
	for i in 50:
		await physics_frame
	_check("pocket_cleansed_by_blade",
		story.corruption_pocket_state() == "cleansed",
		"live Area2D blade kill resolves pocket, state=%s"
			% story.corruption_pocket_state())

	# Boss entry hard-requires the gate (trigger exists here).
	player.position = Vector2(3420, 1088)
	_check("boss_refused_before_gate",
		not bool(story.fire("remnant_boss_arena_enter")["ok"])
		and not story.boss_dummy.visible,
		"gate hard-require, no arena before gate")
	_check("east_blocked_before_gate",
		not town._reachable(Vector2(1856, 1216), Vector2(3720, 1088)),
		"BFS: barrier blocks arena pocket")
	var gate: Dictionary = story.fire("resonance_gate_interact", 1)
	await physics_frame
	await physics_frame
	_check("gate_crank_quiet_open", bool(gate["ok"])
		and story.has_flag("flag_gate_opened_by_crank")
		and story.gate_is_open(),
		"crank choice, barrier swap open")
	_check("east_reachable_after_gate",
		town._reachable(Vector2(1856, 1216), Vector2(3680, 1088)),
		"BFS: arena reachable after gate opens")
	_check("objective_boss",
		story.objective_text() == "Face the Remnant.",
		story.objective_text())

	# Live boss combat both ways in town.
	player.position = Vector2(3590, 1088)
	town.facing = 2 # east
	await physics_frame
	await physics_frame
	_check("boss_arena_auto_enter", story.boss_dummy.visible
		and story.boss_variant == "quiet",
		"auto trigger, quiet staging, variant=%s" % story.boss_variant)
	var player_hp_before: float = story.player_health.health
	for i in 110:
		await physics_frame
		if story.player_health.health < player_hp_before:
			break
	_check("telegraph_hits_player_in_town",
		story.player_health.health < player_hp_before,
		"RED wedge live Area2D: hp %.0f -> %.0f"
			% [player_hp_before, story.player_health.health])
	story.player_health.setup(100.0, 0.60)
	story.boss_dummy.health.setup(10.0, 0.0)
	player.position = Vector2(3590, 1088)
	town.facing = 2
	await physics_frame
	story.blade.facing_angle = 0.0
	_check("boss_blade_swing_starts", story.blade.try_attack(),
		"swing vs Remnant")
	for i in 60:
		await physics_frame
	_check("boss_defeated_outro_flags",
		story.has_flag("flag_remnant_boss_defeated")
		and story.has_flag("flag_remnant_boss_outro_done"),
		"blade kill sets defeated+outro hp=%.0f player=%s dummy=%s"
			% [story.boss_dummy.health.health, player.position,
				story.boss_dummy.position])
	_check("objective_meal",
		story.objective_text() == "Go to Alba's table.",
		story.objective_text())

	# Meal + ordered readers + Second Bowl offer/complete staging.
	player.position = Vector2(1280, 1580)
	await physics_frame
	_check("alba_staged_at_hearth", "alba" in story.staged_actors(),
		"actors=%s" % str(story.staged_actors()))
	var meal: Dictionary = story.fire("alba_kitchen_interact")
	_check("meal_flags_and_readers", bool(meal["ok"])
		and story.has_flag("flag_first_meal_done")
		and story.has_flag("flag_region_west_open")
		and story.readers_played.size() == 3
		and String(story.readers_played[0]["speaker"]) == "alba"
		and String(story.readers_played[1]["speaker"]) == "maren"
		and String(story.readers_played[2]["speaker"]) == "nia",
		"meal atomic + readers graves/banner/gate ordered")
	var offer: Dictionary = story.fire("alba_kitchen_interact")
	_check("second_bowl_offer", bool(offer["ok"])
		and String(offer["sequence"]) == "sq_second_bowl_offer",
		"offer after meal")
	var early_complete: Dictionary = story.fire("alba_kitchen_interact")
	_check("complete_refused_unstaged", not bool(early_complete["ok"])
		and not story.has_flag("flag_shared_table_set"),
		"no teleporting speakers: complete needs staging")
	story.set_flag("flag_second_bowl_cart_home")
	story.set_flag("flag_second_bowl_staged")
	var complete: Dictionary = story.fire("alba_kitchen_interact")
	_check("second_bowl_complete_table_swap", bool(complete["ok"])
		and story.has_flag("flag_shared_table_set")
		and story._table.visible,
		"staged complete + table swap")
	var rest: Dictionary = story.fire("alba_house_rest_interact")
	_check("rest_close", bool(rest["ok"])
		and story.has_flag("flag_ch1_close_done"), "close flag")

	# Touch overlay really drawn (control child) + responsive sync.
	_check("touch_overlay_drawn",
		story.touch.get_node_or_null("TouchOverlay") != null
		and story.attack_button.get_child_count() > 0,
		"drawn touch controls present in town")
	print("RESULT ", "PASS" if _failures == 0
		else "FAIL (%d)" % _failures)
	quit(0 if _failures == 0 else 1)
