extends AutoworkTest
## Cycle8: authored dressing plan, enemy presentation, NPC
## nameplates/shadows, attack candidates cover all authored enemies.
## Real-kill balance proof: tools/combat_balance_playthrough.gd.


func test_dressing_plan_authored_and_clear() -> void:
	var plan := AuthoredDressing.plan()
	var total := 0
	for id: String in plan:
		assert_true(AuthoredDressing.MODELS.has(id), "known model " + id)
		total += (plan[id] as Array).size()
	assert_true(total >= 150, "dressing instances %d" % total)
	# No dressing on NPC staging points or enemy pockets.
	var keep_clear: Array[Vector3] = []
	for id: String in NpcStaging.STAGED:
		# NPC-01: STAGED values are positions (were [texture, pos]).
		keep_clear.append(NpcStaging.STAGED[id])
	for id: String in NpcStaging.DETAILED_STAGED:
		keep_clear.append(NpcStaging.DETAILED_STAGED[id])
	for spawn: Dictionary in RegionAuthoring.ENEMY_SPAWNS:
		keep_clear.append(spawn["pos"])
	for id: String in plan:
		if id in ["grass", "flowers"]:
			continue # soft veg may brush edges, never blocks
		for xf: Transform3D in plan[id]:
			for p in keep_clear:
				var d := Vector2(xf.origin.x - p.x,
						xf.origin.z - p.z).length()
				assert_true(d >= 1.2,
						"%s clear of staging (%.1f m)" % [id, d])


func test_enemy_presentation_per_archetype() -> void:
	for arch in Combat3DRemnantDummy.ARCHETYPES:
		var e := Combat3DRemnantDummy.new()
		add_child(e)
		e._build()
		e.configure(arch) # main builds first, configures after
		var pres := e.get_node_or_null("Presentation")
		assert_true(pres != null, arch + " presentation")
		assert_true(pres.get_node_or_null("Core") != null, arch + " core")
		assert_true(pres.get_node_or_null("CorruptionRing") != null,
				arch + " ring")
		assert_eq(pres.get_node_or_null("CasterOrb") != null,
				arch == "caster", arch + " orb only for caster")
		var bar := e.get_node_or_null("HpBar")
		assert_true(bar != null and not bar.visible,
				arch + " hp bar hidden at full")
		e.take_damage(10.0)
		assert_true(bar.visible, arch + " hp bar shows when damaged")
		e.take_damage(99999.0)
		assert_true(not e.alive and not bar.visible,
				arch + " hp bar hides on death")
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		e.free()


func test_npc_nameplates_and_shadows() -> void:
	var npcs := NpcStaging.new()
	add_child(npcs)
	npcs.build()
	# staged_ids stays the 8 authored kit bodies; the 6 detailed
	# ambient NPCs are placeholder_ids in the only-3D era.
	assert_eq(npcs.staged_ids.size(), NpcStaging.STAGED.size())
	assert_eq(npcs.placeholder_ids.size(),
			NpcStaging.DETAILED_STAGED.size())
	assert_eq(npcs.missing, [])
	# Contact discs fold into one MultiMesh (perf lane), not a
	# node per NPC: one instance under every staged body.
	var discs := npcs.get_node_or_null("NpcShadowDiscs") \
			as MultiMeshInstance3D
	assert_true(discs != null, "ground shadow discs")
	if discs != null:
		# One disc per body: 8 kit + 6 detailed placeholders.
		assert_eq(discs.multimesh.instance_count,
				NpcStaging.STAGED.size()
					+ NpcStaging.DETAILED_STAGED.size())
		assert_eq(discs.visibility_range_end, NpcStaging.CULL_END)
		assert_eq(discs.cast_shadow,
				GeometryInstance3D.SHADOW_CASTING_SETTING_OFF)
		# Headless dummy RS cannot read MultiMesh transforms back
		# (buffer empty, probed NPC-02); the custom AABB is built
		# from those transforms, so it must cover every staged
		# point yet stay tight to the staging spread.
		for id: String in NpcStaging.STAGED:
			assert_true(discs.custom_aabb.has_point(
					NpcStaging.STAGED[id] + Vector3(0, 0.02, 0)),
					id + " contact disc bounds cover feet")
		assert_true(discs.custom_aabb.size.x < 40.0
				and discs.custom_aabb.size.z < 25.0
				and discs.custom_aabb.size.y < 1.0,
				"disc bounds tight %s" % discs.custom_aabb.size)
	# Nameplates for named cast only (villagers anonymous), fixed
	# iso yaw (billboard text mirrored), above the spec height.
	var plates := 0
	for id: String in NpcStaging.STAGED:
		var plate := npcs.get_node_or_null("Nameplate_" + id) \
				as Label3D
		assert_eq(plate != null, NpcStaging.NAMES.has(id),
				id + " nameplate only when named")
		if plate != null:
			plates += 1
			assert_eq(plate.text, NpcStaging.NAMES[id])
			assert_eq(plate.visibility_range_end, NpcStaging.CULL_END)
			assert_eq(plate.billboard,
					BaseMaterial3D.BILLBOARD_DISABLED,
					id + " plate not billboarded")
			assert_almost_eq(plate.rotation_degrees.y, 45.0, 0.001,
					id + " plate iso yaw")
			var base: Vector3 = NpcStaging.STAGED[id]
			assert_almost_eq(plate.position.x, base.x, 0.001)
			assert_almost_eq(plate.position.z, base.z, 0.001)
			assert_true(plate.position.y
					> float(CastCatalog.npc_body_spec(id)["height"]),
					id + " plate above head")
	assert_eq(plates, NpcStaging.NAMES.size())
	npcs.free()
