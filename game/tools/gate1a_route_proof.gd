extends SceneTree
## Gate 1A non-art code proof (headless): the three legs the older
## proofs each skipped, in ONE fresh-save route on real Main3D.
##  1. Boss in-route: walked to the ford pocket and killed through
##     the real Input path only (move/attack/dash, Dual, story
##     gating intact). No direct damage, no HP top-up anywhere in
##     the run, no teleport staging (per-frame step < 0.5 m).
##  2. Fresh-save playthrough: persist ON in an isolated slot
##     (ECLIPSIA_SAVE_SLOT_PREFIX required, fail-closed so a real
##     player save can never be touched), slot claimed by New
##     Game, autosave checked after the boss outro, and the final
##     state reloaded into a second Main3D via load_requested.
##  3. Branch any-order: Second Bowl deliveries walked in the
##     REVERSE branch (Ford before Millow; the baseline route
##     walks Millow first), with the cart probed early — it must
##     refuse until both deliveries are done, then succeed.
## Dialogue is still finished programmatically (reading is not
## proven) and this is scripted input, not a human playthrough:
## G1 human / device / listening / look stay NOT RUN.
## Usage: ECLIPSIA_SAVE_SLOT_PREFIX=gate1a_<uniq> \
##   blazium --headless --path . -s tools/gate1a_route_proof.gd
## (run_blazium.sh gate1a sets the prefix and imports first.)

var _fails: Array[String] = []
var _main: Main3D
var _max_step := 0.0
var _max_walk_step := 0.0
var _last_pos := Vector3.ZERO
var _min_hp := 9999.0


func _check(name: String, ok: bool) -> void:
	print("GATE1A ", name, " ", "PASS" if ok else "FAIL")
	if not ok:
		_fails.append(name)


func _finish() -> void:
	_main.dialogue.call("_finish", false)


func _release_inputs() -> void:
	for action in ["move_left", "move_right", "move_up",
			"move_down", "attack", "dash"]:
		Input.action_release(action)


func _steer(dir: Vector3) -> void:
	var vx := dir.dot(Main3D.SCREEN_RIGHT)
	var vy := -dir.dot(Main3D.SCREEN_UP)
	Input.action_press("move_right", maxf(vx, 0.0))
	Input.action_press("move_left", maxf(-vx, 0.0))
	Input.action_press("move_down", maxf(vy, 0.0))
	Input.action_press("move_up", maxf(-vy, 0.0))


func _track() -> float:
	var step := _main.player.global_position.distance_to(_last_pos)
	_max_step = maxf(_max_step, step)
	_last_pos = _main.player.global_position
	_min_hp = minf(_min_hp, _main.player.hp)
	return step


func _flat(target: Vector3) -> float:
	var d := target - _main.player.global_position
	d.y = 0.0
	return d.length()


## Same walked steering as playthrough_ch1_3d.gd, minus its HP
## top-up: whatever the route costs, the fresh save pays.
func _walk(name: String, waypoints: Array,
		finish_interruptions := false) -> bool:
	for target_v in waypoints:
		var target: Vector3 = target_v
		var frames := 0
		var budget := int(540.0 + _flat(target) * 21.0)
		var best := _flat(target)
		var stale := 0
		var escape := 0
		var escape_side := 1.0
		while _flat(target) > 0.7 and frames < budget:
			var to := target - _main.player.global_position
			to.y = 0.0
			var dir := to.normalized()
			if _flat(target) < best - 0.05:
				best = _flat(target)
				stale = 0
			else:
				stale += 1
			# Sim-time scaled (baseline tuned at time_scale 3):
			# 90/50 frames there = 135/75 here at time_scale 2.
			if stale > 135 and escape <= 0:
				escape = 75
				escape_side = -escape_side
				stale = 0
			if escape > 0:
				escape -= 1
				dir = Vector3(-dir.z, 0, dir.x) * escape_side \
						+ dir * 0.35
				dir = dir.normalized()
			_steer(dir)
			await physics_frame
			frames += 1
			_max_walk_step = maxf(_max_walk_step, _track())
			if bool(_main.dialogue.call("is_active")):
				if finish_interruptions:
					_finish()
					continue
				break
		_release_inputs()
		if _flat(target) > 0.7 \
				and not bool(_main.dialogue.call("is_active")):
			_check("walk_" + name, false)
			print("GATE1A stuck at ",
					_main.player.global_position, " target ", target)
			return false
	_check("walk_" + name, true)
	return true


## Fight the staged boss where the route left it: real Input only,
## dash out of telegraphs (combat_balance_playthrough steering),
## no staging, no direct damage, no heal.
func _fight_boss() -> Dictionary:
	var entry: Dictionary = {}
	for e: Dictionary in _main.region_enemies:
		if e["node"] == _main._dummy:
			entry = e
	var boss := _main._dummy
	if _flat(boss.global_position) > 12.0:
		# Route never arrived: fail fast, do not burn the budget
		# steering at a boss in another pocket.
		return {"ttk": 0.0, "hits": 0, "phases": [boss.phase],
				"died": false,
				"player_alive": _main.player.hp > 0.0}
	var hits := 0
	var min_dist := 9999.0
	var last_hp := boss.hp
	var phases := {boss.phase: true}
	var sim_t := 0.0
	var frames := 0
	var budget := int(60.0 * 150.0 / Engine.time_scale)
	while boss.alive and _main.player.hp > 0.0 and frames < budget:
		if bool(_main.dialogue.call("is_active")):
			_finish()
		var to := boss.global_position \
				- _main.player.global_position
		to.y = 0.0
		var dist := to.length()
		min_dist = minf(min_dist, dist)
		var dir := to.normalized() if dist > 0.01 else Vector3.FORWARD
		var windup := boss.state \
				== Combat3DRemnantDummy.State.WINDUP
		if windup and not entry.is_empty() \
				and float(entry["telegraph_left"]) < 0.38:
			_steer(-dir)
			if not Input.is_action_pressed("dash"):
				Input.action_press("dash")
		else:
			Input.action_release("dash")
			_steer(dir if dist > 1.9 else Vector3.ZERO)
			if dist <= 2.6 \
					and _main.player.attack_cooldown_left <= 0.0 \
					and not Input.is_action_pressed("attack"):
				Input.action_press("attack")
			elif Input.is_action_pressed("attack"):
				Input.action_release("attack")
		await physics_frame
		frames += 1
		sim_t += (1.0 / 60.0) * Engine.time_scale
		_track()
		if last_hp - boss.hp >= 5.0:
			hits += 1
		last_hp = boss.hp
		phases[boss.phase] = true
	_release_inputs()
	return {"ttk": sim_t, "hits": hits, "phases": phases.keys(),
			"min_dist": min_dist,
			"died": not boss.alive,
			"player_alive": _main.player.hp > 0.0}


## Interact helpers: a bark/early-visit dialogue can interrupt a
## walked leg; finish it before interacting (run 4 cart flake).
func _interact_point() -> String:
	if bool(_main.dialogue.call("is_active")):
		_finish()
	return _main.try_story_point_interact()


func _interact_alba() -> String:
	if bool(_main.dialogue.call("is_active")):
		_finish()
	return _main.try_alba_interact()


func _saved() -> Dictionary:
	return SaveGame.load_slot_with_autosave(0)


func _saved_flag(result: Dictionary, flag: String) -> bool:
	var state: Dictionary = result.get("state", {})
	var flags: Dictionary = state.get("quest_flags", {})
	return bool(flags.get(flag, false))


func _initialize() -> void:
	var prefix := OS.get_environment("ECLIPSIA_SAVE_SLOT_PREFIX")
	if not prefix.is_valid_identifier():
		print("GATE1A FAIL refused: set ECLIPSIA_SAVE_SLOT_PREFIX ",
				"(isolated slot; real saves are never touched)")
		quit(2)
		return
	Engine.time_scale = 2.0
	_main = (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	_main.load_save_on_ready = false
	_main.persist_enabled = true # fresh-save leg: real writes
	root.add_child(_main)
	for i in 10:
		await process_frame
	_last_pos = _main.player.global_position
	# Fresh slot: delete whatever the isolated prefix held, prove
	# empty, then New Game claims it with a default state.
	_main.front_end.emit_signal("delete_slot_requested", 0)
	_check("fresh_slot_empty",
			not FileAccess.file_exists(SaveGame.slot_path(0))
			and not FileAccess.file_exists(
					SaveGame.autosave_path(0)))
	_main.front_end.emit_signal("new_game_requested", 0)
	for i in 5:
		await process_frame
	var claimed := _saved()
	_check("fresh_save_claimed", bool(claimed.get("ok", false))
			and FileAccess.file_exists(SaveGame.slot_path(0))
			and int((claimed["state"] as Dictionary)
					.get("chapter", 0)) == 1
			and not _saved_flag(claimed, "flag_ch1_wake_done"))
	_check("fresh_player_full_hp_dual_gated",
			_main.player.hp == Combat3DPlayerProto.MAX_HP
			and _main.player.form == 0
			and not _main.player.debug_unlock_all)
	_min_hp = _main.player.hp
	_check("wake_starts", bool(_main.dialogue.call("is_active")))
	_finish()
	_check("wake_flag", _main._flag("flag_ch1_wake_done"))
	_check("meal_gate_closed_early",
			_main.try_story_trigger("ch1_briarford")
			.begins_with("gate_closed"))
	await _walk("to_ford", [Vector3(0, 0, 13), Vector3(0, 0, 6),
			Vector3(2, 0, 2), Vector3(8, 0, 2.5),
			Vector3(16, 0, 3.5), Vector3(21, 0, 5),
			Vector3(25, 0, 5)])
	_check("first_fight", bool(_main.dialogue.call("is_active")))
	_finish()
	_finish()
	_check("found_flag", _main._flag("flag_ch1_found_done"))
	await _walk("to_shrine", [Vector3(16, 0, 3.5), Vector3(8, 0, 2.5),
			Vector3(2, 0, -2), Vector3(-4, 0, -5),
			Vector3(-9.2, 0, -8.2)], true)
	_check("sanctuary", _main.try_story_trigger("ch1_sanctuary")
			== "ch1_sanctuary")
	_finish()
	_finish()
	_check("named_flag", _main._flag("flag_elyra_named"))
	_check("boss_staged_full_hp", _main._dummy.is_boss
			and _main._dummy.alive
			and _main._dummy.hp == _main._dummy.max_hp)
	print("GATE1A hp_before_boss_walk=", snappedf(_main.player.hp, 0.1),
			" boss_max_hp=", _main._dummy.max_hp)
	await _walk("to_boss", [Vector3(-6, 0, -9), Vector3(-2, 0, -6),
			Vector3(2, 0, -2), Vector3(5, 0, 0.5),
			Vector3(8, 0, 2.5), Vector3(12, 0, 3.2),
			Vector3(16, 0, 3.5),
			Vector3(21, 0, 5), Vector3(25, 0, 5)])
	_check("boss_intro", bool(_main.dialogue.call("is_active")))
	_finish()
	# Intro fires at <9 m, off the wadeable ford lane (z~5); walk
	# the lane into the pocket first or fight steering wedges on
	# deep water between player and boss (run 2: 0 hits, stalemate).
	await _walk("into_boss_pocket", [Vector3(24.2, 0, 4.6),
			Vector3(26.0, 0, 5.0)], true)
	print("GATE1A boss_pocket player=", _main.player.global_position,
			" boss=", _main._dummy.global_position)
	# Boss in-route: Input-only kill, phases must actually cycle.
	var hp_at_boss := _main.player.hp
	var fight := await _fight_boss()
	print("GATE1A boss_ttk_s=", snappedf(float(fight["ttk"]), 0.1),
			" hits=", fight["hits"], " phases=", fight["phases"],
			" hp_at_boss=", snappedf(hp_at_boss, 0.1),
			" hp_after_boss=", snappedf(_main.player.hp, 0.1),
			" min_dist=", snappedf(float(fight.get("min_dist", -1.0)), 0.01))
	_check("boss_killed_in_route_input_only",
			bool(fight["died"]) and int(fight["hits"]) >= 5)
	_check("boss_phases_cycled", (fight["phases"] as Array).has(2)
			and (fight["phases"] as Array).has(3))
	_check("player_survived_boss_no_topup",
			bool(fight["player_alive"]) and _min_hp > 0.0)
	# The fight requests the boss attack SpriteFrames; load it
	# synchronously so a quit-race parse error cannot hide a
	# genuinely broken resource (runs 1/5 logged one at exit).
	var boss_frames := ResourceLoader.load(
			"res://assets/characters/split/"
			+ "corrupted_remnant_boss_attack_dirhalf_spriteframes.tres"
			) as SpriteFrames
	_check("boss_attack_spriteframes_load", boss_frames != null
			and boss_frames.has_animation("attack_s"))
	for i in 3:
		await process_frame
	_check("outro_starts", bool(_main.dialogue.call("is_active")))
	_finish()
	_check("outro_flag", _main._flag("flag_remnant_boss_outro_done"))
	_check("west_shut_before_meal",
			not _main._flag("flag_region_west_open"))
	var after_boss := _saved()
	_check("autosave_persisted_boss_outro",
			bool(after_boss.get("ok", false))
			and _saved_flag(after_boss,
					"flag_remnant_boss_outro_done"))
	await _walk("to_alba", [Vector3(16, 0, 3.5), Vector3(12, 0, 3.2),
			Vector3(8, 0, 2.5), Vector3(5, 0, 0.5),
			Vector3(2, 0, -2), Vector3(1.8, 0, -5.2)], true)
	_check("meal", _interact_alba() == "ch1_briarford")
	_finish()
	_check("meal_flag_west_open", _main._flag("flag_first_meal_done")
			and _main._flag("flag_region_west_open"))
	_check("offer", _interact_alba() == "sq_second_bowl_offer")
	_main.dialogue.emit_signal("choice_made", "choice_offer",
			"accept", {"quest_state": "active"})
	_finish()
	_check("take_pot", _interact_alba() == "take_pot")
	# Branch any-order, reverse of the baseline route: Ford first.
	await _walk("to_ford_delivery_first", [Vector3(2, 0, -2),
			Vector3(8, 0, 2.5), Vector3(16, 0, 3.5),
			Vector3(20.5, 0, 2.2)])
	_check("branch_ford_first",
			_interact_point() == "sq_second_bowl_ford")
	_finish()
	# Cart is gated, not any-order: probe it with Millow pending.
	await _walk("to_cart_early", [Vector3(21.5, 0, 5),
			Vector3(24.3, 0, 3.8)])
	_check("cart_refuses_before_both_deliveries",
			_interact_point() == "")
	await _walk("to_millow_second", [Vector3(21.5, 0, 5),
			Vector3(16, 0, 3.5), Vector3(8, 0, 2.5),
			Vector3(2, 0, 2), Vector3(0, 0, 2),
			Vector3(-6, 0, 5), Vector3(-11, 0, 8),
			Vector3(-14, 0, 10)])
	_check("branch_millow_second",
			_interact_point()
			== "sq_second_bowl_millow")
	_finish()
	await _walk("to_cart", [Vector3(-6, 0, 5), Vector3(2, 0, 2),
			Vector3(10, 0, 3), Vector3(20.5, 0, 5),
			Vector3(21.5, 0, 5), Vector3(24.3, 0, 3.8)])
	_check("cart_after_both_deliveries",
			_interact_point() == "sq_second_bowl_cart")
	_finish()
	await _walk("to_alba_home", [Vector3(20.5, 0, 5),
			Vector3(16, 0, 3.5),
			Vector3(8, 0, 2.5), Vector3(2, 0, -2),
			Vector3(1.8, 0, -5.2)])
	_check("complete", _interact_alba()
			== "sq_second_bowl_complete")
	_finish()
	_check("quest_complete_reverse_branch",
			String(_main.quest.call("quest",
					_main.save.get("state")).get("state", ""))
			== "complete")
	_check("close", _interact_alba() == "ch1_close")
	_finish()
	_check("chapter2", int((_main.save.get("state") as Dictionary)
			.get("chapter", 1)) == 2)
	# Walked legs keep the baseline <0.5 m bound; the fight adds
	# dash/knockback steps (run 3: 0.537 m), still two orders
	# below any teleport across the route.
	_check("walk_no_teleport_max_step_lt_0.5m", _max_walk_step < 0.5)
	_check("no_teleport_max_step_lt_1m", _max_step < 1.0)
	_check("player_alive_end_no_topup", _main.player.hp > 0.0
			and _min_hp > 0.0)
	print("GATE1A max_step_m=", snappedf(_max_step, 0.001),
			" max_walk_step_m=", snappedf(_max_walk_step, 0.001),
			" min_hp=", snappedf(_min_hp, 0.1),
			" end_hp=", snappedf(_main.player.hp, 0.1))
	# Fresh-save round-trip: file state, then a second Main3D load.
	var final_saved := _saved()
	_check("saved_state_chapter2_complete",
			bool(final_saved.get("ok", false))
			and int((final_saved["state"] as Dictionary)
					.get("chapter", 0)) == 2
			and _saved_flag(final_saved, "flag_first_meal_done")
			and _saved_flag(final_saved,
					"flag_remnant_boss_outro_done"))
	_release_inputs()
	_main.queue_free()
	_main = null
	for i in 15:
		await process_frame
	var main2 := (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	main2.load_save_on_ready = false
	main2.persist_enabled = true
	root.add_child(main2)
	for i in 10:
		await process_frame
	main2.front_end.emit_signal("load_requested", 0)
	for i in 5:
		await process_frame
	_check("reload_into_second_main", main2.current_slot == 0
			and int((main2.save.get("state") as Dictionary)
					.get("chapter", 0)) == 2
			and main2._flag("flag_first_meal_done")
			and main2._flag("flag_remnant_boss_outro_done"))
	print("GATE1A ", "PASS" if _fails.is_empty()
			else "FAIL " + str(_fails))
	var code := 0 if _fails.is_empty() else 1
	main2.queue_free()
	for i in 15:
		await process_frame
	quit(code)
