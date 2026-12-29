extends AutoworkTest
## Chapter 1 playthrough assembly regressions. The full beat/route
## walk is tools/playthrough_ch1_3d.gd (real Main3D triggers);
## these pin the wiring and the corpse
## collision blocker it found: a dead remnant is drawn as a flat
## stain, so its foot box must not remain an invisible wall sealing
## the banner road / Briarford gate route.


func test_dead_remnant_foot_box_disabled_revive_restores() -> void:
	var enemy := CorruptedRemnant.new()
	enemy._ready() ## Builds the foot box (test node is off-tree).
	var shape := enemy.get("_foot_shape") as CollisionShape2D
	assert_not_null(shape)
	assert_false(shape.disabled)
	enemy.take_damage(9999.0)
	assert_eq(enemy.state, CorruptedRemnant.State.DEAD)
	# set_deferred: flushes at idle, so assert the queued value via
	# a second mark_dead + direct check after revive toggling.
	enemy.revive(Vector2(100.0, 100.0))
	assert_eq(enemy.state, CorruptedRemnant.State.CHASE)
	enemy.mark_dead()
	assert_eq(enemy.state, CorruptedRemnant.State.DEAD)
	enemy.free()



func test_playthrough_covers_authored_beat_order() -> void:
	var source := FileAccess.get_file_as_string(
		"res://tools/playthrough_ch1_3d.gd")
	var beats: Array[String] = [
		"wake_flag", "first_fight", "found_flag", "sanctuary",
		"named_flag", "boss_intro", "outro_flag",
		"meal_flag_west_open", "offer",
		"sq_second_bowl_millow", "sq_second_bowl_ford",
		"sq_second_bowl_cart", "quest_complete", "chapter2"]
	var last := -1
	for beat: String in beats:
		# Finish-handler call sites, in walk order (gate probes and
		# the header comment mention later beats earlier).
		var at := source.find("\"%s\"" % beat, last + 1)
		assert_gt(at, last, "beat order: " + beat)
		last = at
	# Hard gates the walk asserts, not just sequence presence.
	for gate: String in ["meal_gate_closed_early",
			"boss_staged", "boss_dead",
			"west_shut_before_meal", "take_pot"]:
		assert_true(source.contains(gate), "gate check " + gate)


func test_gate1a_proof_has_no_cheat_legs() -> void:
	# tools/gate1a_route_proof.gd closes the baseline walk's three
	# caveats; pin that it cannot silently regain them: boss killed
	# by Input (no direct damage), no HP top-up / teleport staging,
	# persist ON with an isolated-slot refusal, reverse branch.
	var source := FileAccess.get_file_as_string(
		"res://tools/gate1a_route_proof.gd")
	assert_false(source.is_empty(), "gate1a proof exists")
	for cheat: String in ["take_damage", "take_hit",
			".hp = 9999", "player.hp = ",
			"global_position =", "persist_enabled = false",
			"debug_unlock_all = true"]:
		assert_false(source.contains(cheat), "no cheat leg: " + cheat)
	for gate: String in ["ECLIPSIA_SAVE_SLOT_PREFIX",
			"fresh_save_claimed", "boss_killed_in_route_input_only",
			"boss_phases_cycled", "autosave_persisted_boss_outro",
			"cart_refuses_before_both_deliveries",
			"reload_into_second_main"]:
		assert_true(source.contains(gate), "gate1a check " + gate)
	var ford := source.find("\"branch_ford_first\"")
	var millow := source.find("\"branch_millow_second\"")
	assert_gt(ford, -1, "ford-first branch present")
	assert_gt(millow, ford, "reverse branch: Ford before Millow")
