extends SceneTree
## Headless checks for the Briarford Cainos proof scene (Lane A).
## Run: blazium --headless --path arena-blazium \
##   --script res://tests/test_briarford_cainos_proof.gd
## Prints PASS/FAIL per walk/collision/camera/Y-sort/style-structure and
## quits 0 only if all pass. Style look itself = user verdict, not this.

var _failures := 0


func _check(name: String, ok: bool, detail: String) -> void:
	print(("PASS " if ok else "FAIL ") + name + " — " + detail)
	if not ok:
		_failures += 1


func _initialize() -> void:
	_run()


func _run() -> void:
	var scene: PackedScene = load("res://maps/briarford_cainos_proof.tscn")
	_check("scene_loads", scene != null, "briarford_cainos_proof.tscn")
	if scene == null:
		quit(1)
		return
	var town: Node2D = scene.instantiate()
	root.add_child(town)
	await physics_frame
	await physics_frame
	var player: CharacterBody2D = town.player
	_check("style_assets_local", town.missing_assets.is_empty(),
		"missing=" + str(town.missing_assets))
	# Cycle2 town is 60x34 cells / 3840x2176 (cycle1 was 40x23).
	_check("ground_tilemap", town.ground != null
		and town.ground.get_used_cells().size() == 60 * 34
		and town.ground.get_cell_source_id(Vector2i(20, 11)) == 0,
		"cells=" + str(town.ground.get_used_cells().size() if town.ground else -1))
	_check("houses_built", town.houses.size() == 10, "houses=" + str(town.houses.size()))
	# Walk east along the west road toward Market Green.
	player.position = Vector2(1100, 1088)
	town.test_input = Vector2.RIGHT
	var cam_start: Vector2 = town.camera.global_position
	for i in 60:
		await physics_frame
	town.test_input = Vector2.ZERO
	_check("walk", player.position.x > 1100 + 180,
		"x 1100 -> %.0f in 1s" % player.position.x)
	# Camera follows (child Camera2D, smoothing + limits on).
	_check("camera_follow", town.camera.position_smoothing_enabled
		and town.camera.limit_right == 3840
		and town.camera.global_position.distance_to(cam_start) > 120
		and town.camera.global_position.distance_to(player.position) < 220,
		"cam=%s player=%s" % [str(town.camera.global_position), str(player.position)])
	# Collision: walk north into the Shop front wall, must be blocked.
	var shop_base := Vector2(1856, 896)
	player.position = Vector2(shop_base.x, 986)
	town.test_input = Vector2.UP
	for i in 90:
		await physics_frame
	town.test_input = Vector2.ZERO
	_check("collision_house", player.position.y > 886.0
		and player.position.y < 960.0,
		"blocked at y=%.0f, shop base y=896" % player.position.y)
	# Collision: briar landmark tree trunk north of green.
	player.position = Vector2(2080, 730)
	town.test_input = Vector2.UP
	for i in 90:
		await physics_frame
	town.test_input = Vector2.ZERO
	_check("collision_tree", player.position.y > 630.0,
		"blocked at y=%.0f, briar base y=650" % player.position.y)
	# Y-sort walk-behind structure: same Y-sorted parent, origins at feet,
	# so draw order flips with relative Y (north = behind, south = front).
	var shop_node: Node2D = town.ysort.get_node("Shop")
	player.position = Vector2(shop_base.x, shop_base.y - 120)
	var behind: bool = player.global_position.y < shop_node.global_position.y
	player.position = Vector2(shop_base.x, shop_base.y + 60)
	var front: bool = player.global_position.y > shop_node.global_position.y
	_check("ysort_walk_behind", town.ysort.y_sort_enabled
		and player.get_parent() == town.ysort
		and shop_node.get_parent() == town.ysort and behind and front,
		"ysort on, shared parent, order key flips N/S of shop base")
	print("RESULT ", "PASS" if _failures == 0 else "FAIL (%d)" % _failures)
	quit(0 if _failures == 0 else 1)
