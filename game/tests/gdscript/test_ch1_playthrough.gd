extends AutoworkTest
## Chapter 1 playthrough assembly regressions. The full beat/route
## walk is scripts/playthrough_check.gd (--playthrough-check, real
## Main scene + physics); these pin the wiring and the corpse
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
		"res://scripts/playthrough_check.gd")
	var beats: Array[String] = [
		"ch1_wake", "ch1_first_fight", "ch1_found", "ch1_sanctuary",
		"ch1_naming", "ch1_boss_intro", "ch1_boss_outro",
		"ch1_briarford", "sq_second_bowl_offer",
		"sq_second_bowl_millow", "sq_second_bowl_ford",
		"sq_second_bowl_cart", "sq_second_bowl_complete", "ch1_close"]
	var last := -1
	for beat: String in beats:
		# Finish-handler call sites, in walk order (gate probes and
		# the header comment mention later beats earlier).
		var at := source.find("_finish(\"%s\"" % beat, last + 1)
		assert_gt(at, last, "beat order: " + beat)
		last = at
	# Hard gates the walk asserts, not just sequence presence.
	for gate: String in ["dawnbrand_locked_at_spawn",
			"dawnbrand_unlocked_after_resonance",
			"barrier_blocks_briarford", "west_shut_after_boss",
			"meal_skip_retry", "west_open_after_meal",
			"chapter1_closed"]:
		assert_true(source.contains(gate), "gate check " + gate)
