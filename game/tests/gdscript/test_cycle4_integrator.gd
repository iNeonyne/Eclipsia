extends AutoworkTest
## Cycle4 integrator: Ch3-12 authored data, NPC staging bodies
## (NPC-01 merged meshes), culled draw-call measure, save soak,
## residency diet config. No real save touched (temp user path).


func test_chapter_authoring_valid_and_ordered() -> void:
	assert_eq(ChapterAuthoring.validate(), [])
	var state := {"chapter": 3, "quest_flags": {}}
	# Skip refused; full chain 3->12 closes into epilogue chapter 13.
	assert_false(bool(ChapterAuthoring.advance(
			state, "flag_ch3_close_done")["ok"]))
	for chapter in range(3, 13):
		assert_eq(int(state["chapter"]), chapter)
		for beat: Array in ChapterAuthoring.beats(chapter):
			assert_true(bool(ChapterAuthoring.advance(
					state, String(beat[0]))["ok"]), String(beat[0]))
	assert_eq(int(state["chapter"]), 13)
	# Ch8 no boss; every spawn archetype exists (validate covers).
	assert_eq(ChapterAuthoring.spawns_for_chapter(8).size(), 2)
	assert_true(ChapterAuthoring.spawns_for_chapter(1).is_empty())


func test_npc_staging_merged_bodies_culled() -> void:
	# NPC-01 contract + only-3D placeholders (2026-12-29): 8 kit
	# bodies + 6 detailed placeholder bodies, all merged
	# vertex-colour MeshInstance3D (NOT Sprite3D billboards),
	# nameplates for named cast + placeholder role labels, one
	# contact-disc MultiMesh, all actor-culled.
	var npcs := NpcStaging.new()
	add_child(npcs)
	npcs.build()
	assert_eq(npcs.missing, [])
	assert_eq(npcs.staged_ids.size(), 8)
	assert_eq(CastCatalog.validate_bodies(npcs.staged_ids), [])
	for id: String in NpcStaging.STAGED:
		assert_true(id in npcs.staged_ids, "staged " + id)
	var bodies := 0
	var plates := 0
	var discs := 0
	var shared_material: Material = null
	for child: Node in npcs.get_children():
		var gi := child as GeometryInstance3D
		assert_not_null(gi, "staging child %s" % child.name)
		assert_false(child is Sprite3D,
				"no billboard body " + String(child.name))
		if gi != null:
			assert_eq(gi.visibility_range_end, NpcStaging.CULL_END,
					String(child.name) + " cull")
		if child.name.begins_with("NPC_"):
			bodies += 1
			var id := String(child.name).trim_prefix("NPC_")
			var body := child as MeshInstance3D
			assert_not_null(body, "merged body " + id)
			if body == null:
				continue
			assert_not_null(body.mesh, id + " mesh")
			assert_eq(body.cast_shadow,
					GeometryInstance3D.SHADOW_CASTING_SETTING_ON,
					id + " casts shadow")
			var mat := body.material_override as StandardMaterial3D
			assert_not_null(mat, id + " material")
			if mat != null:
				assert_true(mat.vertex_color_use_as_albedo,
						id + " vertex-colour albedo")
				if shared_material == null:
					shared_material = mat
				assert_true(mat == shared_material,
						id + " shares staging material")
			if body.mesh != null:
				# One merged surface = one draw per NPC, carrying
				# real geometry + per-part vertex colours.
				assert_eq(body.mesh.get_surface_count(), 1,
						id + " single merged surface")
				var arrays := body.mesh.surface_get_arrays(0)
				var verts: PackedVector3Array = \
						arrays[Mesh.ARRAY_VERTEX]
				var colors: PackedColorArray = \
						arrays[Mesh.ARRAY_COLOR]
				assert_true(verts.size() > 100,
						"%s verts %d" % [id, verts.size()])
				assert_eq(colors.size(), verts.size(),
						id + " colour per vertex")
				var distinct := {}
				for col: Color in colors:
					distinct[col] = true
				assert_true(distinct.size() >= 4,
						"%s palette slots %d" % [id, distinct.size()])
				var spec := CastCatalog.npc_body_spec(id)
				var want_h := float(spec.get("height",
						1.45 if id == "messenger_boy" else 1.7))
				var aabb := body.mesh.get_aabb()
				assert_true(aabb.size.y > 0.85 * want_h
						and aabb.size.y < 1.15 * want_h,
						"%s height %.2f spec %.2f" % [id,
						aabb.size.y, want_h])
				assert_true(aabb.size.x > 0.3 and aabb.size.z > 0.3,
						id + " 3D volume, not flat")
			# Feet stay at the unchanged staging point (idle bob only).
			var base: Vector3 = NpcStaging.STAGED.get(id,
					NpcStaging.DETAILED_STAGED.get(id, Vector3.ZERO))
			assert_almost_eq(body.position.x, base.x, 0.021, id + " x")
			assert_almost_eq(body.position.z, base.z, 0.001, id + " z")
			assert_true(body.position.y >= 0.0
					and body.position.y <= NpcStaging.BOB_M, id + " bob")
		elif child.name.begins_with("Nameplate_"):
			plates += 1
		elif child.name == "NpcShadowDiscs":
			discs += 1
	var placeholders := NpcStaging.DETAILED_STAGED.size() \
			if CastVisualConfig.USE_3D_PLACEHOLDERS else 0
	assert_eq(bodies, 8 + placeholders)
	assert_eq(plates, NpcStaging.NAMES.size() + placeholders)
	assert_eq(discs, 1)
	# Draws: bodies + plates + 1 disc MultiMesh, no more.
	assert_eq(npcs.get_child_count(),
			8 + placeholders * 2 + NpcStaging.NAMES.size() + 1)
	assert_eq(int(SysPerfBudget.audit(npcs)["counts"]["draw_calls"]),
			8 + placeholders * 2 + NpcStaging.NAMES.size() + 1)
	npcs.queue_free()


func test_culled_audit_below_all_resident() -> void:
	var root := Node3D.new()
	add_child(root)
	for i in 40:
		var mi := MeshInstance3D.new()
		mi.mesh = BoxMesh.new()
		mi.position = Vector3(float(i) * 10.0, 0, 0) # spread 390 m
		mi.visibility_range_end = 45.0
		root.add_child(mi)
	var all := SysPerfBudget.audit(root)
	var culled := SysPerfBudget.culled_audit(root, Vector3.ZERO)
	assert_eq(int(all["counts"]["draw_calls"]), 40)
	assert_true(int(culled["draw_calls"]) < 40)
	assert_true(int(culled["culled_instances"]) > 0)
	assert_true(bool(culled["ok"]))
	root.queue_free()


func test_save_streaming_soak() -> void:
	# Streaming: 2000 ticks walking + teleports, residency bounded.
	var core := ResourceStreaming.new()
	assert_true(core.set_delta(
			"ch3_corrupted_sanctuary", {"cleansed": true}))
	for i in 2000:
		var cell := Vector2i(i % 40 - 20, (i / 40) % 20 - 10)
		if i % 500 == 499:
			cell = Vector2i(1000, -1000) # fast-travel teleport
		var plan := core.update(cell.x, cell.y)
		for id: String in plan.get("load", []):
			core.mark_resident(id)
		assert_true(core.resident_ids().size()
				<= ResourceStreaming.DEFAULT_MAX_RESIDENT)
	# Save: 200 round-trips on a temp path, flags/deltas intact.
	var path := "user://cycle4_soak_%d.json" % OS.get_process_id()
	var state := SaveGame.default_state()
	state["chapter"] = 7
	(state["quest_flags"] as Dictionary)["flag_ch7_morvain_killed"] = true
	state["world_deltas"] = core.export_deltas()
	for i in 200:
		state["playtime_sec"] = float(i)
		assert_true(bool(SaveGame.save_state(state, path)["ok"]))
		var loaded := SaveGame.load_state(path)
		assert_true(bool(loaded["ok"]))
		assert_eq(int(loaded["state"]["chapter"]), 7)
	DirAccess.remove_absolute(
			ProjectSettings.globalize_path(path))


func test_residency_diet_config() -> void:
	var presets := FileAccess.get_file_as_string(
			"res://export_presets.cfg")
	for pat: String in ["*assets/characters/elyra/*.png",
			"*assets/world/west/enemies/*.png",
			"*assets/world/west/cast/*_normal.png",
			"*assets/ui/screens/*"]:
		assert_true(pat in presets, pat)
	# NPC cast bases + registry models still ship.
	assert_false("*assets/world/west/cast/*," in presets)
	assert_false("*assets/models/registry/*" in presets)
	assert_true(ResourceLoader.exists(
			"res://assets/world/west/cast/char_nia.png"))
