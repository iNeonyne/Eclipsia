extends AutoworkTest
## Ch2 PROTO/PREP: quest order protection + greybox scene structure.

func _ch2_state() -> Dictionary:
	var s := SaveGame.default_state()
	s["chapter"] = 2
	return s


func test_ch1_early_visit_fires_nothing() -> void:
	var s := SaveGame.default_state()
	assert_false(bool(Ch2CinderHaloQuest.on_event(
		s, "enter_millow_route")["ok"]))
	assert_eq(Ch2CinderHaloQuest.current_objective(s), "")


func test_order_idempotent_and_unknown_refused() -> void:
	var s := _ch2_state()
	assert_false(bool(Ch2CinderHaloQuest.on_event(
		s, "cinder_halo_shield_succeeds")["ok"])) # out of order
	assert_false(bool(Ch2CinderHaloQuest.on_event(s, "nope")["ok"]))
	for event in ["enter_millow_route", "enter_aldenmere_ruin",
			"masonry_threat", "protect_nia_choice",
			"cinder_halo_shield_succeeds", "gate_widow_defeated",
			"ch2_close"]:
		assert_true(bool(Ch2CinderHaloQuest.on_event(s, event)["ok"]), event)
	assert_true(Ch2CinderHaloQuest.has(s, Ch2CinderHaloQuest.FLAG_CINDER_HALO))
	assert_true(bool(Ch2CinderHaloQuest.on_event(
		s, "ch2_close")["already_done"]))
	assert_eq(Ch2CinderHaloQuest.current_objective(s), "")


func test_greybox_scene_markers_triggers_collision() -> void:
	var packed := load("res://scenes/greybox_ch2_route.tscn") as PackedScene
	assert_not_null(packed)
	var world := packed.instantiate()
	world.call("_build") # AutoworkTest node is not in-tree; _ready won't fire
	for marker in ["Marker_Spawn_Player", "Marker_Ch2_MillowRoute",
			"Marker_Ch2_AldenmereGate", "Marker_Ch2_MasonryThreat",
			"Marker_Ch2_NiaProtect", "Marker_Ch2_CinderHaloShield",
			"Marker_Ch2_GateWidowArena", "Marker_Ch2_CloseReturn",
			"Marker_SanctuaryCandidate_AldenmereApproach"]:
		assert_not_null(world.find_child(marker, true, false), marker)
	for event in Ch2CinderHaloQuest.EVENTS:
		var t := world.find_child("Trigger_" + event, true, false)
		assert_not_null(t, event)
		assert_true(t is Area3D, event)
	# Duplicate sibling names get auto-renamed, so count by type not name.
	assert_true(world.find_children("*", "StaticBody3D",
		true, false).size() >= 20)
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	world.free()
