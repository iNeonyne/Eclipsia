extends AutoworkTest
## Only-3D cast placeholders (user 2026-12-29): NPCs/mobs show
## simple 3D shape bodies, no sprite visuals, gameplay intact.
## Single swap point CastVisualConfig.


func test_config_placeholder_on() -> void:
	assert_true(CastVisualConfig.USE_3D_PLACEHOLDERS)


func test_npcs_all_3d_bodies_no_sprites() -> void:
	var npcs := NpcStaging.new()
	add_child(npcs)
	npcs.build()
	assert_eq(npcs.staged_ids.size(), 8)
	assert_eq(npcs.placeholder_ids.size(),
			NpcStaging.DETAILED_STAGED.size())
	for id: String in NpcStaging.STAGED:
		var body := npcs.get_node_or_null("NPC_" + id) \
				as MeshInstance3D
		assert_not_null(body, id + " kit body")
		assert_true(body.visible, id + " visible")
	for id: String in NpcStaging.DETAILED_STAGED:
		var body := npcs.get_node_or_null("NPC_" + id) \
				as MeshInstance3D
		assert_not_null(body, id + " placeholder body")
		assert_true(body.visible, id + " visible")
		assert_not_null(body.mesh, id + " mesh")
		var plate := npcs.get_node_or_null("Nameplate_" + id) \
				as Label3D
		assert_not_null(plate, id + " role label")
		assert_eq(plate.text, id)
	for child: Node in npcs.get_children():
		assert_false(child is Sprite3D,
				"no sprite body " + String(child.name))
		assert_false(child is AnimatedSprite3D,
				"no animated sprite " + String(child.name))
	# Route movement still drives a detailed placeholder body.
	var smith := npcs.get_node("NPC_smith") as MeshInstance3D
	var home: Vector3 = NpcStaging.DETAILED_STAGED["smith"]
	npcs.tick_animation(20.0)
	assert_true(smith.position.distance_to(home) > 0.5,
			"smith placeholder walks its route")
	npcs.queue_free()


func test_enemies_capsule_placeholder_all_archetypes() -> void:
	for archetype: String in Combat3DRemnantDummy.ARCHETYPES:
		var enemy := Combat3DRemnantDummy.new()
		add_child(enemy)
		enemy._build()
		enemy.configure(archetype)
		assert_eq(enemy.sprite_status, "placeholder_3d",
				archetype)
		assert_false(enemy.sprite_bound(), archetype)
		assert_null(enemy.get_node_or_null("EnemySpriteLayer"),
				archetype + " no sprite layer")
		assert_true(enemy._mesh.visible,
				archetype + " capsule visible")
		assert_true(enemy._dressing.visible,
				archetype + " dressing visible")
		# Combat verbs still work on the capsule body.
		assert_true(enemy.alive, archetype)
		enemy.begin_windup()
		assert_true(enemy.telegraphing, archetype + " windup")
		enemy.queue_free()
