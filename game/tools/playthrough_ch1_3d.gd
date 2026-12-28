extends SceneTree
## Cycle7: full Chapter 1 headless playthrough on real 3D main,
## WALKED with real Input actions + move_and_slide collision along
## the authored route (spawn -> plaza -> ford pocket -> shrine ->
## boss pocket -> Alba -> Millow -> ford -> cart -> Alba). No
## teleports: per-frame displacement is asserted < 0.5 m. Dialogue
## is finished programmatically and boss death is dealt directly
## (reading/combat damage NOT proven here); player HP is topped up
## per leg so route proof is not a combat-balance claim. Persist
## OFF (no real save). Exit frees Main and drains frames so audio
## players/streams do not leak at exit (cycle6: 12 leaked).
## Usage: blazium --headless --path . -s tools/playthrough_ch1_3d.gd

var _fails: Array[String] = []
var _main: Main3D
var _max_step := 0.0
var _last_pos := Vector3.ZERO


func _check(name: String, ok: bool) -> void:
	print("PLAYTHROUGH ", name, " ", "PASS" if ok else "FAIL")
	if not ok:
		_fails.append(name)


func _finish() -> void:
	_main.dialogue.call("_finish", false)


func _release_inputs() -> void:
	for action in ["move_left", "move_right", "move_up", "move_down"]:
		Input.action_release(action)


## Steer with the real InputMap toward each waypoint in turn.
## Screen vector solved from Main3D's iso axes (move = RIGHT*vx
## - UP*vy). Fails the leg on timeout (stuck on collision).
func _walk(name: String, waypoints: Array,
		finish_interruptions := false) -> bool:
	_main.player.hp = 9999.0 # route proof, not combat balance
	for target_v in waypoints:
		var target: Vector3 = target_v
		var frames := 0
		var budget := int(360.0 + _flat(target) * 14.0)
		var best := _flat(target)
		var stale := 0
		var escape := 0
		var escape_side := 1.0
		while _flat(target) > 0.7 and frames < budget:
			var to := target - _main.player.global_position
			to.y = 0.0
			var dir := to.normalized()
			# Collision escape: no progress for 1.5 s sim (stall/well
			# on the street line) -> sidestep perpendicular, alternate
			# sides. Real move_and_slide throughout, never a teleport.
			if _flat(target) < best - 0.05:
				best = _flat(target)
				stale = 0
			else:
				stale += 1
			if stale > 90 and escape <= 0:
				escape = 50
				escape_side = -escape_side
				stale = 0
			if escape > 0:
				escape -= 1
				dir = Vector3(-dir.z, 0, dir.x) * escape_side \
						+ dir * 0.35
				dir = dir.normalized()
			var vx := dir.dot(Main3D.SCREEN_RIGHT)
			var vy := -dir.dot(Main3D.SCREEN_UP)
			Input.action_press("move_right", maxf(vx, 0.0))
			Input.action_press("move_left", maxf(-vx, 0.0))
			Input.action_press("move_down", maxf(vy, 0.0))
			Input.action_press("move_up", maxf(-vy, 0.0))
			await physics_frame
			frames += 1
			var step := _main.player.global_position \
					.distance_to(_last_pos)
			_max_step = maxf(_max_step, step)
			_last_pos = _main.player.global_position
			if bool(_main.dialogue.call("is_active")):
				if finish_interruptions:
					# Early-visit scene on the route: finish and
					# keep walking the same leg.
					_finish()
					continue
				break # proximity beat fired; leg goal reached
		_release_inputs()
		if _flat(target) > 0.7 \
				and not bool(_main.dialogue.call("is_active")):
			_check("walk_" + name, false)
			print("PLAYTHROUGH stuck at ",
					_main.player.global_position, " target ", target)
			return false
	_check("walk_" + name, true)
	return true


func _flat(target: Vector3) -> float:
	var d := target - _main.player.global_position
	d.y = 0.0
	return d.length()


func _initialize() -> void:
	# Headless physics is realtime; x3 keeps the walked route lean
	# (step ~0.26 m/frame, still asserted < 0.5 m, no tunnelling
	# through the town's >=0.5 m colliders at this speed).
	Engine.time_scale = 3.0
	_main = (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	_main.load_save_on_ready = false
	_main.persist_enabled = false
	root.add_child(_main)
	for i in 10:
		await process_frame
	_last_pos = _main.player.global_position
	_main.front_end.emit_signal("new_game_requested", 0)
	_check("wake_starts", bool(_main.dialogue.call("is_active")))
	_finish()
	_check("wake_flag", _main._flag("flag_ch1_wake_done"))
	_check("meal_gate_closed_early",
			_main.try_story_trigger("ch1_briarford")
			.begins_with("gate_closed"))
	# Walk spawn -> plaza -> ford pocket; proximity fires the fight.
	await _walk("to_ford", [Vector3(0, 0, 13), Vector3(0, 0, 6),
			Vector3(2, 0, 2), Vector3(8, 0, 2.5),
			Vector3(16, 0, 3.5), Vector3(21, 0, 5),
			Vector3(25, 0, 5)])
	_check("first_fight", bool(_main.dialogue.call("is_active")))
	_finish() # found chains
	_check("found_chained", bool(_main.dialogue.call("is_active")))
	_finish()
	_check("found_flag", _main._flag("flag_ch1_found_done"))
	# Walk back through town to the shrine terrace.
	await _walk("to_shrine", [Vector3(16, 0, 3.5), Vector3(8, 0, 2.5),
			Vector3(2, 0, -2), Vector3(-4, 0, -5),
			Vector3(-9.2, 0, -8.2)], true)
	_check("early_briarford_escort_seen",
			_main._flag("flag_early_briarford_escort_seen"))
	_check("sanctuary", _main.try_story_trigger("ch1_sanctuary")
			== "ch1_sanctuary")
	_finish() # naming chains, boss stages
	_finish()
	_check("named_flag", _main._flag("flag_elyra_named"))
	_check("boss_staged", _main._dummy.is_boss and _main._dummy.alive)
	# Walk to the boss pocket; proximity fires the intro.
	await _walk("to_boss", [Vector3(-6, 0, -9), Vector3(-2, 0, -6),
			Vector3(2, 0, -2),
			Vector3(8, 0, 2.5), Vector3(16, 0, 3.5),
			Vector3(21, 0, 5), Vector3(25, 0, 5)])
	_check("boss_intro", bool(_main.dialogue.call("is_active")))
	_finish()
	_main._dummy.take_damage(99999.0) # real died -> outro trigger
	for i in 3:
		await process_frame
	_check("boss_dead", not _main._dummy.alive)
	_check("outro_starts", bool(_main.dialogue.call("is_active")))
	_finish()
	_check("outro_flag", _main._flag("flag_remnant_boss_outro_done"))
	_check("west_shut_before_meal",
			not _main._flag("flag_region_west_open"))
	# Alba's door: meal, offer, pot.
	await _walk("to_alba", [Vector3(16, 0, 3.5), Vector3(8, 0, 2.5),
			Vector3(2, 0, -2), Vector3(1.8, 0, -5.2)], true)
	_check("meal", _main.try_alba_interact() == "ch1_briarford")
	_finish()
	_check("meal_flag_west_open", _main._flag("flag_first_meal_done")
			and _main._flag("flag_region_west_open"))
	_check("offer", _main.try_alba_interact() == "sq_second_bowl_offer")
	_main.dialogue.emit_signal("choice_made", "choice_offer",
			"accept", {"quest_state": "active"})
	_finish()
	_check("take_pot", _main.try_alba_interact() == "take_pot")
	# Second Bowl deliveries, walked in order.
	await _walk("to_millow", [Vector3(0, 0, 2), Vector3(-6, 0, 5),
			Vector3(-11, 0, 8), Vector3(-14, 0, 10)])
	_check("sq_second_bowl_millow",
			_main.try_story_point_interact() == "sq_second_bowl_millow")
	_finish()
	await _walk("to_ford_delivery", [Vector3(-6, 0, 5),
			Vector3(2, 0, 2), Vector3(10, 0, 3),
			Vector3(20.5, 0, 2.2)])
	_check("sq_second_bowl_ford",
			_main.try_story_point_interact() == "sq_second_bowl_ford")
	_finish()
	# Ford lane centre (z~5) is the wadeable crossing;
	# off-lane deep water blocks by design (TraversalWater).
	await _walk("to_cart", [Vector3(21.5, 0, 5), Vector3(24.2, 0, 4.6)])
	_check("sq_second_bowl_cart",
			_main.try_story_point_interact() == "sq_second_bowl_cart")
	_finish()
	await _walk("to_alba_home", [Vector3(20.5, 0, 5),
			Vector3(16, 0, 3.5),
			Vector3(8, 0, 2.5), Vector3(2, 0, -2),
			Vector3(1.8, 0, -5.2)])
	_check("complete", _main.try_alba_interact()
			== "sq_second_bowl_complete")
	_finish()
	_check("quest_complete", String(_main.quest.call("quest",
			_main.save.get("state")).get("state", "")) == "complete")
	_check("close", _main.try_alba_interact() == "ch1_close")
	_finish()
	_check("chapter2", int((_main.save.get("state") as Dictionary)
			.get("chapter", 1)) == 2)
	_check("no_teleport_max_step_lt_0.5m", _max_step < 0.5)
	print("PLAYTHROUGH max_step_m=", snappedf(_max_step, 0.001))
	print("PLAYTHROUGH ", "PASS" if _fails.is_empty()
			else "FAIL " + str(_fails))
	# Leak-free exit: free Main (stops audio players) and drain.
	_release_inputs()
	var code := 0 if _fails.is_empty() else 1
	_main.queue_free()
	_main = null
	for i in 15:
		await process_frame
	quit(code)
