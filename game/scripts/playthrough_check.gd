extends Node
## Chapter 1 playthrough smoke (--playthrough-check, agents/CI only).
##
## ADAPT/rewrite reference (2D Main deleted 2026-12-27; beat order + gates
## pin what the 3D playthrough must restore). Walks the authored beat order:
## wake -> first fight -> Nia/Maren found -> shrine resonance
## (Dawnbrand lock/unlock) -> naming -> banner road -> boss intro ->
## barrier blocks Briarford -> boss cleansed -> gate opens -> outro
## (west still shut) -> first meal (skip-retry, then watched; west
## opens only then) -> Second Bowl (offer/accept/pot/Millow/ford/
## cart/shared table) -> close. Between beats Elyra really walks the
## route with physics (debug move override steering), so a prop,
## house foot-box or barrier sealing the critical path fails here
## instead of soft-locking a player. Dialogue itself never starts
## (test mode pauses nothing and reads/writes no real save): each
## beat asserts the registry/quest gate would fire at that point,
## then drives Main's real finish handler. Combat numbers, dialogue
## data and Second Bowl state rules stay covered by --autotest and
## Autowork; device/listening/Neonyne playtest remain NOT RUN.
## Prints PLAYTHROUGH CHECK lines, then PLAYTHROUGH PASS (exit 0)
## or PLAYTHROUGH FAIL (exit 1).

var _failures: Array[String] = []
var _main: Node
var _elyra: Elyra
var _save: SaveGame
var _registry: DialogueTriggerRegistry


func run(main: Node) -> void:
	_main = main
	await _frames(3)
	_elyra = main.get("elyra")
	_save = main.get("save_game")
	_registry = main.get("dialogue_registry")
	var enemy: CorruptedRemnant = main.get("enemy")
	var boss: CorruptedRemnant = main.get("boss")
	var sanctuary: Sanctuary = main.get("sanctuary")
	# Route/flag proof, not combat proof: freeze enemy AI so a chase
	# cannot kill Elyra mid-walk and respawn her off-route. Damage
	# and death signals stay live (boss/first-remnant kills below go
	# through the real died -> Main handler path).
	for e: CorruptedRemnant in main.get("enemies"):
		e.set_physics_process(false)
		e.velocity = Vector2.ZERO

	_check_actors_visible(main)

	# --- Wake: fresh state, Dawnbrand locked, later beats shut. ---
	_check("wake_can_fire", _can_fire("ch1_wake"))
	_check("found_shut_before_first_fight", not _can_fire("ch1_found"))
	_check("meal_shut_before_outro", not _can_fire("ch1_briarford"))
	_check("dawnbrand_locked_at_spawn", not main.dawnbrand_unlocked())
	_finish("ch1_wake")
	_check("wake_flag", _save.get_flag("flag_ch1_wake_done"))

	# --- First fight: walk into the first remnant's ground. ---
	_check("walk_to_first_fight", await _walk([
		Vector2(700.0, 780.0), Vector2(860.0, 680.0)]))
	_check("first_fight_trigger_radius",
		_elyra.position.distance_to(enemy.home_position)
			<= main.FIRST_FIGHT_RADIUS)
	_check("first_fight_can_fire", _can_fire("ch1_first_fight"))
	_finish("ch1_first_fight")
	enemy.take_damage(9999.0)
	await _frames(2)
	_check("first_remnant_cleansed",
		enemy.state == CorruptedRemnant.State.DEAD)

	# --- Found: Nia/Maren on the banner road. ---
	_check("walk_to_found", await _walk([main.FOUND_POS]))
	_check("found_can_fire", _can_fire("ch1_found"))
	_finish("ch1_found")
	_check("naming_shut_before_resonance", not _can_fire("ch1_naming"))

	# --- Shrine resonance: walk back west, rest, Dawnbrand wakes. ---
	_check("walk_back_to_shrine", await _walk([Vector2(700.0, 780.0)])
		and await _walk([sanctuary.position + Vector2(0.0, 40.0)], 14.0))
	_check("shrine_in_range", sanctuary.is_in_range(_elyra.position))
	_check("sanctuary_can_fire", _can_fire("ch1_sanctuary"))
	main.rest_at_sanctuary(sanctuary)
	_finish("ch1_sanctuary")
	_check("dawnbrand_unlocked_after_resonance",
		main.dawnbrand_unlocked()
		and _save.get_flag("flag_dawnbrand_resonance_done"))
	_check("naming_can_fire", _can_fire("ch1_naming"))
	_finish("ch1_naming")
	_check("elyra_named", _save.get_flag("flag_elyra_named"))

	# --- Banner road to the boss; barrier seals Briarford. ---
	_check("walk_banner_road_to_boss", await _walk([
		Vector2(700.0, 780.0), Vector2(1150.0, 700.0),
		Vector2(1550.0, 760.0), Vector2(1850.0, 720.0),
		Vector2(1980.0, 700.0)]))
	_check("boss_intro_trigger_radius",
		_elyra.position.distance_to(main.BOSS_POS)
			<= main.BOSS_INTRO_RADIUS)
	_check("boss_intro_can_fire", _can_fire("ch1_boss_intro"))
	_finish("ch1_boss_intro")
	_check("barrier_present_before_boss",
		main.get("_boss_barrier") != null)
	# Try to walk through the gate east, around the living boss's
	# body: barrier collision itself must stop Elyra at the gate
	# (x 2420-2480) while the boss lives.
	await _walk([Vector2(2100.0, 860.0), Vector2(2350.0, 700.0)])
	await _walk([Vector2(2620.0, 700.0)], 42.0, 300, true)
	_check("barrier_blocks_briarford",
		_elyra.position.x > 2300.0 and _elyra.position.x < 2420.0)
	# Back into the arena and cleanse the boss (real death path).
	_check("walk_back_to_boss", await _walk([
		Vector2(2100.0, 860.0), Vector2(1980.0, 700.0)]))
	boss.take_damage(9999.0)
	await _frames(3)
	_check("boss_cleansed_barrier_open",
		boss.state == CorruptedRemnant.State.DEAD
		and main.get("_boss_barrier") == null
		and _save.get_flag("flag_remnant_boss_defeated"))
	_check("west_shut_after_boss", not _save.get_flag("flag_region_west_open"))
	_check("boss_outro_can_fire", _can_fire("ch1_boss_outro"))
	_finish("ch1_boss_outro")
	_check("west_shut_after_outro",
		not _save.get_flag("flag_region_west_open")
		and _save.get_flag("flag_remnant_boss_outro_done"))

	# --- Through the gate to Alba's kitchen; first meal opens west. ---
	_check("walk_gate_to_briarford", await _walk([
		Vector2(2450.0, 700.0), Vector2(2750.0, 720.0),
		main.ALBA_KITCHEN_POS]))
	_check("meal_can_fire", _can_fire("ch1_briarford"))
	_finish("ch1_briarford", true) ## Skipped unseen: retry, no flags.
	_check("meal_skip_retry",
		not _save.get_flag("flag_first_meal_done")
		and not _save.get_flag("flag_region_west_open")
		and _can_fire("ch1_briarford"))
	_finish("ch1_briarford")
	_check("west_open_after_meal",
		_save.get_flag("flag_first_meal_done")
		and _save.get_flag("flag_region_west_open"))

	# --- Second Bowl: offer/accept, pot, both doors, cart, table. ---
	_check("second_bowl_can_offer", SecondBowlQuest.can_offer(_save.state))
	_finish("sq_second_bowl_offer", true) ## Skip = defer, never strands.
	main._on_dialogue_choice("sq_second_bowl_offer_choice",
		"dlg_sq_west_second_bowl_choice_accept",
		{"quest_state": "active", "objective_index": 0})
	_check("second_bowl_active",
		String(_save.quest_state().get("state", "")) == "active")
	var points: Dictionary = main.second_bowl_points()
	_check("walk_to_pot", await _walk([points["pot"]]))
	main._on_interact()
	_check("pot_carried",
		String(_save.quest_state().get("pot", "")) == "carried")
	_check("walk_to_millow", await _walk([
		Vector2(2750.0, 720.0), Vector2(2450.0, 700.0),
		Vector2(2100.0, 760.0), Vector2(1850.0, 900.0),
		points["millow"]]))
	_check("millow_can_start", bool(SecondBowlQuest.can_start_sequence(
		_save.state, "sq_second_bowl_millow")["ok"]))
	main._on_interact()
	_finish("sq_second_bowl_millow")
	_check("walk_to_ford", await _walk([points["ford"]]))
	main._on_interact()
	_finish("sq_second_bowl_ford", true) ## Skip still applies delivery.
	_check("both_doors_fed",
		bool(_save.quest_state().get("delivered_millow", false))
		and bool(_save.quest_state().get("delivered_ford", false)))
	_check("walk_to_cart", await _walk([points["cart"]]))
	_check("cart_can_start", bool(SecondBowlQuest.can_start_sequence(
		_save.state, "sq_second_bowl_cart")["ok"]))
	main._on_interact()
	_finish("sq_second_bowl_cart")
	_check("cart_home_speakers_present",
		bool(_save.quest_state().get("cart_home", false))
		and _save.get_flag("npc_trader_at_briarford")
		and _save.get_flag("npc_repairer_at_briarford"))
	_check("walk_to_shared_table", await _walk([
		Vector2(2450.0, 700.0), Vector2(2750.0, 720.0),
		points["table"]]))
	_check("complete_can_start", bool(SecondBowlQuest.can_start_sequence(
		_save.state, "sq_second_bowl_complete")["ok"]))
	main._on_interact()
	_finish("sq_second_bowl_complete")
	_check("second_bowl_complete",
		String(_save.quest_state().get("state", "")) == "complete"
		and bool(_save.quest_state().get("reward_granted", false)))

	# --- Close at Alba's house: chapter advances, no soft-lock. ---
	_check("walk_to_alba_house", await _walk([
		main.ALBA_KITCHEN_POS, Vector2(2960.0, 960.0),
		main.ALBA_HOUSE_POS]))
	_check("close_can_fire", _can_fire("ch1_close"))
	_finish("ch1_close")
	_check("chapter1_closed",
		_save.get_flag("flag_ch1_close_done")
		and int(_save.state.get("chapter", 1)) == 2)

	_elyra.use_debug_move_override = false
	_elyra.debug_move_override = Vector2.ZERO
	if _failures.is_empty():
		print("PLAYTHROUGH PASS")
		get_tree().quit(0)
	else:
		print("PLAYTHROUGH FAIL: ",
			", ".join(PackedStringArray(_failures)))
		get_tree().quit(1)


## Elyra body/shards, cast NPCs and enemies must render (candidate
## art is usable per Neonyne 2026-12-27; invisibility is a blocker).
func _check_actors_visible(main: Node) -> void:
	var body := _elyra.get_node_or_null("BodySprite") as AnimatedSprite2D
	var shards := _elyra.get_node_or_null("ShardSprite") as AnimatedSprite2D
	_check("elyra_visible", body != null and body.visible
		and body.sprite_frames != null
		and shards != null and shards.visible
		and shards.sprite_frames != null)
	var npcs_ok := true
	var npcs: Array = main.get("npcs")
	for npc: Node in npcs:
		var sprite := npc.get_node_or_null("CastSprite") as AnimatedSprite2D
		npcs_ok = npcs_ok and sprite != null and sprite.visible \
			and sprite.sprite_frames != null
	_check("cast_npcs_visible", npcs.size() == 3 and npcs_ok)
	var enemies_ok := true
	for e: CorruptedRemnant in main.get("enemies"):
		enemies_ok = enemies_ok and e.visible and e.get("_sprite") != null
	_check("enemies_visible", enemies_ok)


func _can_fire(sequence_id: String) -> bool:
	return bool(_registry.can_fire_main_sequence(sequence_id,
		_save.state.get("seen_dialogue", []),
		_save.state.get("quest_flags", {}))["ok"])


func _finish(sequence_id: String, skipped := false) -> void:
	_main._on_dialogue_finished(sequence_id, skipped)


## Steer Elyra through waypoints with real physics/collision.
## Returns false (and prints where she stopped) if a waypoint is not
## reached inside its frame budget: that is a route soft-lock.
func _walk(waypoints: Array, arrive_radius := 42.0,
		max_frames_override := 0, expect_blocked := false) -> bool:
	_elyra.use_debug_move_override = true
	for target_v: Variant in waypoints:
		var target: Vector2 = target_v
		var budget := max_frames_override if max_frames_override > 0 \
			else int(_elyra.position.distance_to(target)
				/ (Elyra.MOVE_SPEED / 60.0) * 2.2) + 240
		var frames := 0
		while _elyra.position.distance_to(target) > arrive_radius \
				and frames < budget:
			_elyra.debug_move_override = \
				(target - _elyra.position).normalized()
			await get_tree().physics_frame
			frames += 1
		if _elyra.position.distance_to(target) > arrive_radius:
			print("PLAYTHROUGH ", "BLOCKED-PROBE" if expect_blocked
				else "STUCK", " at ", _elyra.position,
				" heading to ", target, " after ", frames, " frames")
			_elyra.debug_move_override = Vector2.ZERO
			return false
	_elyra.debug_move_override = Vector2.ZERO
	await _frames(2)
	return true


func _frames(count: int) -> void:
	for i in count:
		await get_tree().physics_frame


func _check(name: String, ok: bool) -> void:
	print("PLAYTHROUGH CHECK ", name, ": ", "ok" if ok else "FAILED")
	if not ok:
		_failures.append(name)
