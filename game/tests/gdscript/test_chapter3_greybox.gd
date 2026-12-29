extends AutoworkTest
## Ch3 proto: ordered flags (doc06 C3), Ashwing survives, scene structure.

func _state() -> Dictionary:
	var s := SaveGame.default_state(); s["chapter"] = 3; return s

func test_order_enforced_and_idempotent() -> void:
	var s := _state()
	assert_false(bool(Chapter3Quest.advance(s, Chapter3Quest.F_NIA)["ok"])) # death cannot fire early
	assert_false(bool(Chapter3Quest.advance(s, "flag_ch3_creator_confirmed")["ok"]))
	for f in Chapter3Quest.ORDER:
		assert_true(bool(Chapter3Quest.advance(s, f)["ok"]), f)
		assert_true(bool(Chapter3Quest.advance(s, f)["ok"]), "idempotent " + f)
	assert_eq(int(s["chapter"]), 4)
	assert_true(bool((s["world_deltas"] as Dictionary)[Chapter3Quest.DELTA_SANCTUARY]["cleansed"]))
	var v := SaveGame.validate(s)
	assert_true(bool((v["state"]["quest_flags"] as Dictionary)[Chapter3Quest.F_CLOSE]))
	assert_true(bool((v["state"]["world_deltas"] as Dictionary).has(Chapter3Quest.DELTA_SANCTUARY)))

func test_wrong_chapter_refused() -> void:
	var s := SaveGame.default_state()
	assert_false(bool(Chapter3Quest.advance(s, Chapter3Quest.F_SCOUTS)["ok"]))

func test_scene_markers_collision_triggers() -> void:
	var scene: Node3D = load("res://scenes/greybox_ch3.tscn").instantiate()
	scene.state = _state()
	scene._build() # AutoworkTest not in-tree; _ready wont fire
	for n in ["Spawn_Elyra", "Marker_Vey", "Marker_MarenSilent", "Spawn_AshwingBoss",
			"Marker_NiaShield", "Trigger_ScoutsNamed", "Trigger_ArenaEntered",
			"Trigger_NiaShield", "ArenaGateCollision"]:
		assert_not_null(scene.find_child(n, true, false), n)
	var bodies := 0; var areas := 0
	for node in scene.find_children("*", "", true, false):
		if node is StaticBody3D: bodies += 1
		if node is Area3D: areas += 1
	assert_gt(bodies, 8); assert_eq(areas, 7)
	# Arena entry locks visible gate; surviving Ashwing reopens it.
	for f in [Chapter3Quest.F_SCOUTS, Chapter3Quest.F_SEVERANCE, Chapter3Quest.F_CLEANSED, Chapter3Quest.F_ARENA]:
		assert_true(bool(scene.advance(f)["ok"]), f)
	assert_true(scene.find_child("PROTO_ArenaGateSlab", true, false).visible)
	assert_true(bool(scene.advance(Chapter3Quest.F_NIA)["ok"]))
	assert_true(bool(scene.advance(Chapter3Quest.F_ENTITY)["ok"]))
	assert_true(bool(scene.resolve_ashwing_survived()["ok"]))
	assert_false(scene.find_child("PROTO_ArenaGateSlab", true, false).visible)
	scene.free() # off-tree root: was never freed (116 orphans)
