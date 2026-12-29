extends AutoworkTest
## MC placeholder (user 2026-12-29): simple bright 3D shapes, no
## Elyra art. Single swap point McVisualConfig; existing player
## controller reused unchanged (collision/dash/tick still work).

func test_config_placeholder_on_scene_exists() -> void:
	assert_true(McVisualConfig.USE_PLACEHOLDER)
	assert_true(ResourceLoader.exists(
			McVisualConfig.PLACEHOLDER_SCENE_PATH))
	var packed := load(McVisualConfig.PLACEHOLDER_SCENE_PATH) \
			as PackedScene
	assert_not_null(packed)
	var node := packed.instantiate() as Node3D
	add_child(node)
	for part in ["Body", "Head", "Nose", "BaseDisc"]:
		var mi := node.get_node_or_null(part) as MeshInstance3D
		assert_not_null(mi, part)
		assert_not_null(mi.mesh, part + " mesh")
	var label := node.get_node_or_null("PlaceholderLabel") as Label3D
	assert_not_null(label)
	assert_eq(label.text, "MC PLACEHOLDER")
	# Nose points forward (-Z, the facing contract).
	var nose := node.get_node("Nose") as Node3D
	assert_true(nose.position.z < 0.0)
	node.queue_free()


func test_player_shows_placeholder_hides_elyra_art() -> void:
	var p := Combat3DPlayerProto.new()
	add_child(p)
	p._build()
	assert_true(p.is_placeholder_active())
	assert_not_null(p.placeholder)
	assert_true(p.placeholder.visible)
	assert_true(p._mesh.visible, "placeholder body is _mesh")
	assert_eq(p._mesh.get_parent(), p.placeholder)
	assert_false(p.shards.visible, "shard art hidden")
	assert_eq(p.shards.shard_count(), 12, "shard logic intact")
	assert_false(p.has_visual, "no HQ Elyra visual loaded")
	assert_false(p.try_load_visual(), "placeholder blocks HQ load")
	# Collision unchanged: one capsule shape r0.35 h1.7.
	var shapes := 0
	for child in p.get_children():
		if child is CollisionShape3D:
			shapes += 1
			var cap := (child as CollisionShape3D).shape \
					as CapsuleShape3D
			assert_not_null(cap)
			assert_almost_eq(cap.radius, 0.35, 0.001)
			assert_almost_eq(cap.height, 1.7, 0.001)
	assert_eq(shapes, 1)
	# Controller verbs still work on the placeholder body.
	assert_true(p.try_dash(Vector3(0, 0, -1)))
	p.tick(0.016)
	p.queue_free()


func test_main_hook_placeholder_status_no_hd2d() -> void:
	var main := Main3D.new()
	var p := Combat3DPlayerProto.new()
	add_child(p)
	p._build()
	main.player = p
	main._hook_elyra_hd2d()
	assert_eq(main.hd2d_status, "placeholder_mc")
	assert_null(main.elyra_hd2d)
	assert_true(p.is_placeholder_active())
	main.free()
	p.queue_free()
