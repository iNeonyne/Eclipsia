extends AutoworkTest
## Gameplay cycle4 lane: (1) combat-form VISUAL assembly — the actual
## rendered nodes (HD-2D 2D crystal sprites + 3D shard MultiMesh), not
## just form data: 12 countable separate shards, canon allocations
## Dual 6+6 / Sword 10+2 / Scythe 9+3 (Playbook 70 §4.3), same 12
## instances fly between forms, blend completes; (2) enemy telegraph
## drawn == strike — arena-applied damage matches the drawn shape for
## every archetype/boss phase (incl. lane corners), marker never moves
## or rescales during windup, and the main-path TelegraphMarker3D mesh
## extent/area equals its strike shape. No main/UI/town touched.

const STEP := 1.0 / 60.0


# --- visual assembly: HD-2D crystal field (the live Elyra visual) ---

func _settled_field(form: int) -> Hd2dCrystalField2D:
	var field := Hd2dCrystalField2D.new()
	add_child(field)
	field.build()
	field.set_form(form, true)
	for k in 120: # 2 s: blend (3.2/s) + position lerp fully settle
		field.advance(STEP)
	return field


func _min_pairwise_2d(pos: Array) -> float:
	var best := INF
	for i in pos.size():
		for j in range(i + 1, pos.size()):
			best = minf(best, (pos[i] as Vector2).distance_to(pos[j]))
	return best


func _sprite_positions(field: Hd2dCrystalField2D) -> Array:
	var out: Array = []
	for s in field._shards:
		out.append(s.position)
	return out


func test_crystal_field_12_countable_sprites_every_form() -> void:
	for form in 3:
		var field := _settled_field(form)
		assert_eq(field.shard_count(), 12, "form %d count" % form)
		assert_almost_eq(field.blend_amount(), 1.0, 0.001,
				"form %d assembly blend completes" % form)
		var ids := {}
		for s in field._shards:
			assert_true(s.visible, "shard visible form %d" % form)
			assert_not_null(s.texture, "shard textured form %d" % form)
			assert_almost_eq(s.modulate.a, 1.0, 0.001,
					"assembled shards fully opaque")
			assert_eq(s.z_index, 6, "assembled shards in front layer")
			ids[s.get_instance_id()] = true
		assert_eq(ids.size(), 12, "12 distinct sprite instances")
		# Countable freeze-frame: centres stay separated (shard art
		# content is ~36 px wide at assembled scale, so >=30 px centre
		# spacing keeps every crystal individually readable).
		var pos := _sprite_positions(field)
		assert_true(_min_pairwise_2d(pos) >= 30.0,
				"form %d min centre spacing %.1f" % [
					form, _min_pairwise_2d(pos)])
		# Sprites actually arrived at their form slots.
		for i in 12:
			assert_true(pos[i].distance_to(field._form_target(i)) < 2.0,
					"form %d shard %d at slot" % [form, i])
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		field.free()


func test_crystal_field_canon_allocations() -> void:
	# Dual 6+6: left cluster x<0, right cluster x>0, tips up/out.
	var field := _settled_field(Hd2dCrystalField2D.Form.DUAL)
	var pos := _sprite_positions(field)
	for i in 6:
		assert_true(pos[i].x < 0.0, "dual left shard %d" % i)
		assert_true(pos[i + 6].x > 0.0, "dual right shard %d" % i)
	assert_true(pos[5].y < pos[0].y and pos[11].y < pos[6].y,
			"dual tips rise above cluster bases")
	field.free()
	# Sword 10+2: 10 on one blade line, 2 counterweight off the line
	# at the off-shoulder (70 §4.3), never a 12-shard fan.
	field = _settled_field(Hd2dCrystalField2D.Form.SWORD)
	pos = _sprite_positions(field)
	var dir := Vector2(0.52, -0.85).normalized()
	var perp := Vector2(-dir.y, dir.x)
	for i in 10:
		var rel: Vector2 = pos[i] - pos[0]
		assert_true(absf(rel.dot(perp)) < 8.0,
				"sword blade shard %d on the line" % i)
		if i > 0:
			assert_true(rel.dot(dir) > (pos[i - 1] - pos[0]).dot(dir),
					"sword blade order %d" % i)
	for i in [10, 11]:
		assert_true(absf((pos[i] - pos[0]).dot(perp)) > 80.0,
				"sword counterweight %d visibly off blade line" % i)
		assert_true(pos[i].x < 0.0, "counterweight at off-shoulder")
	field.free()
	# Scythe 9+3: 9 crescent on one arc (empty centre), 3 inner
	# counter-arc well inside the crescent radius, no shaft line.
	field = _settled_field(Hd2dCrystalField2D.Form.SCYTHE)
	pos = _sprite_positions(field)
	var centre := Vector2(30.0, -70.0)
	for i in 9:
		assert_almost_eq(pos[i].distance_to(centre), 252.0, 3.0,
				"scythe crescent shard %d on arc" % i)
	assert_true(pos[0].distance_to(pos[8]) > 380.0,
			"crescent spans wide, centre empty")
	for i in [9, 10, 11]:
		assert_true(pos[i].distance_to(centre) < 170.0,
				"scythe inner shard %d inside crescent" % i)
		assert_true(pos[i].distance_to(Vector2.ZERO) < 150.0,
				"inner counter-arc near guiding hand, no shaft")
	field.free()


func test_crystal_field_same_12_fly_between_forms_and_orbit() -> void:
	var field := Hd2dCrystalField2D.new()
	add_child(field)
	field.build()
	var ids: Array = []
	for s in field._shards:
		ids.append(s.get_instance_id())
	# Mid-assembly: blend strictly between orbit and assembled, and
	# shards have moved toward their slots (visible flight, no pop).
	field.set_form(Hd2dCrystalField2D.Form.SWORD, true)
	var start := _sprite_positions(field)
	for k in 6: # 0.1 s
		field.advance(STEP)
	assert_true(field.blend_amount() > 0.0
			and field.blend_amount() < 1.0, "assembly in flight")
	var mid := _sprite_positions(field)
	var closer := 0
	for i in 12:
		if mid[i].distance_to(field._form_target(i)) \
				< start[i].distance_to(field._form_target(i)):
			closer += 1
	assert_true(closer >= 10, "shards fly toward slots (%d/12)" % closer)
	# Switch form mid-flight, then settle: same 12 instances, no respawn.
	field.set_form(Hd2dCrystalField2D.Form.SCYTHE, true)
	for k in 120:
		field.advance(STEP)
	assert_eq(field.shard_count(), 12)
	for i in 12:
		assert_eq(field._shards[i].get_instance_id(), ids[i],
				"shard %d is the same sprite across forms" % i)
	# Back to orbit: blend returns to 0, still 12 visible sprites.
	field.set_assembled(false)
	for k in 120:
		field.advance(STEP)
	assert_almost_eq(field.blend_amount(), 0.0, 0.001)
	assert_eq(field.shard_count(), 12)
	for s in field._shards:
		assert_true(s.visible)
	# Facing west mirrors the assembly (flip), count unchanged.
	field.set_facing_screen(Vector2(-1, 0))
	field.set_form(Hd2dCrystalField2D.Form.DUAL, true)
	for k in 120:
		field.advance(STEP)
	var pos := _sprite_positions(field)
	assert_true(pos[0].x > 0.0 and pos[6].x < 0.0,
			"dual clusters mirror when facing west")
	field.free()


# --- visual assembly: 3D shard rig MultiMesh (rendered instances) ---

func test_shard_rig_multimesh_transforms_match_form() -> void:
	var rig := Combat3DShardRig.new()
	add_child(rig)
	rig.tick(STEP)
	assert_eq(rig.get_child_count(), 1, "one MultiMesh draw for 12 shards")
	var mmi := rig.get_child(0) as MultiMeshInstance3D
	assert_not_null(mmi)
	assert_true(mmi.visible)
	assert_eq(mmi.multimesh.instance_count, 12)
	var aabb := mmi.multimesh.mesh.get_aabb()
	assert_almost_eq(aabb.size.y, Combat3DShardRig.SHARD_LENGTH, 0.01,
			"crystal mesh length")
	assert_true(aabb.size.x < aabb.size.y * 0.4,
			"elongated crystal, not a box/solid weapon chunk")
	var mat := mmi.multimesh.mesh.surface_get_material(0) \
			as StandardMaterial3D
	assert_not_null(mat)
	assert_true(mat.albedo_color.r > 0.95 and mat.emission_enabled,
			"white emissive crystal material")
	for state in [Combat3DShardRig.State.DUAL,
			Combat3DShardRig.State.SWORD,
			Combat3DShardRig.State.SCYTHE]:
		rig.set_form(state)
		for k in 20:
			rig.tick(STEP)
		assert_true(rig.is_assembled())
		var pos := rig.shard_positions()
		# Rendered-instance readback: the headless dummy renderer
		# discards MultiMesh buffers (buffer size 0, identity
		# readback) — verified correct under Xvfb/opengl3 real
		# renderer. Assert readback whenever a real buffer exists;
		# headless still locks slots/scales/separation below.
		if mmi.multimesh.buffer.size() == 12 * 12:
			for i in 12:
				var xf := mmi.multimesh.get_instance_transform(i)
				assert_true(xf.origin.distance_to(pos[i]) < 0.001,
						"state %d instance %d rendered at slot"
						% [state, i])
				assert_almost_eq(xf.basis.x.length(),
						rig.shard_scale(i), 0.01,
						"state %d instance %d graded scale"
						% [state, i])
		for i in 12:
			assert_true(pos[i].distance_to(rig.target_pos(i)) < 0.001,
					"state %d shard %d settled on slot" % [state, i])
		var best := INF
		for i in 12:
			for j in range(i + 1, 12):
				best = minf(best, pos[i].distance_to(pos[j]))
		assert_true(best > 0.18,
				"state %d countable separation %.3f m" % [state, best])
	# Ultimate enhancement visibly widens the assembled form x1.2.
	rig.set_dual()
	for k in 20:
		rig.tick(STEP)
	var plain := rig.shard_positions()
	rig.set_enhanced(true)
	var wide := rig.shard_positions()
	for i in 12:
		assert_almost_eq(wide[i].x, plain[i].x * 1.2, 0.001)
		assert_almost_eq(wide[i].z, plain[i].z * 1.2, 0.001)
	rig.free()


func test_shard_transform_vfx_lands_exactly_on_slots() -> void:
	var rig := Combat3DShardRig.new()
	add_child(rig)
	rig.tick(STEP)
	var from: Array = []
	for i in 12:
		from.append(rig.orbit_pos(i))
	rig.set_scythe()
	for k in 20:
		rig.tick(STEP)
	var to: Array = []
	for p in rig.shard_positions():
		to.append(p)
	var vfx := ShardTransformVfx.new()
	add_child(vfx)
	assert_true(vfx.play(from, to, 280))
	assert_true(vfx.visible)
	for k in 30: # 0.5 s > 280 ms staging
		vfx.update(STEP)
	assert_false(vfx.is_active())
	for i in 12:
		assert_true(vfx.shard_position(i).distance_to(to[i]) < 0.001,
				"transform shard %d lands on form slot" % i)
	assert_false(vfx.play(from.slice(0, 11), to),
			"bad slot set refused, no partial staging")
	vfx.free()
	rig.free()


# --- telegraph drawn == strike: arena-applied damage ---

## Start one enemy windup in the arena, teleport the player to a point
## given in marker-local radius units, tick to the strike, and report
## drawn/contains at that point vs the HP actually lost.
func _arena_strike(arch: String, phase: int, frac: Vector2) -> Dictionary:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	var d := arena.dummies[0]
	d.configure(arch)
	d.phase = phase
	for i in range(1, arena.dummies.size()):
		arena.dummies[i].position = Vector3(10.0 * float(i), 0, -10)
		arena._cooldowns[i] = 999.0
	arena.player.global_position = d.global_position + Vector3(0, 0.1, 2.0)
	arena.player.iframe_left = 0.0
	arena._cooldowns[0] = 0.0
	arena.tick(STEP) # windup granted, marker placed
	var marker := arena._telegraphs[0]
	var out := {"active": marker.active, "shape": marker.shape,
			"radius": marker.radius,
			"damage": float(d.attack_params()["damage"])}
	assert_true(marker.active, "%s p%d windup started" % [arch, phase])
	var point := marker.global_transform * Vector3(
			frac.x * marker.radius, 0.0, frac.y * marker.radius)
	point.y = 0.1
	arena.player.global_position = point
	out["drawn"] = marker.drawn_contains(point)
	out["contains"] = marker.contains(point)
	var marker_pos := marker.global_position
	var marker_rot := marker.rotation.y
	var outer_scale := marker._outer.scale
	var last_progress := marker.progress
	var hp0 := arena.player.hp
	for k in 200:
		if not marker.active:
			break
		arena.tick(STEP)
		if marker.active:
			# Drawn shape is frozen for the whole windup: what the
			# player dodges is what strikes.
			assert_eq(marker.global_position, marker_pos,
					"marker does not track player")
			assert_almost_eq(marker.rotation.y, marker_rot, 0.0001)
			assert_eq(marker._outer.scale, outer_scale,
					"drawn extent does not grow/shrink")
			assert_true(marker.progress >= last_progress,
					"fill progress monotonic")
			last_progress = marker.progress
	out["hp_loss"] = hp0 - arena.player.hp
	arena.free()
	return out


func _assert_drawn_equals_strike(arch: String, phase: int,
		frac: Vector2) -> void:
	var r := _arena_strike(arch, phase, frac)
	var label := "%s p%d at (%.2f,%.2f)r" % [arch, phase, frac.x, frac.y]
	assert_eq(r["drawn"], r["contains"], label + " drawn==contains")
	if bool(r["drawn"]):
		assert_almost_eq(float(r["hp_loss"]), float(r["damage"]), 0.001,
				label + " inside drawn shape takes exact damage")
	else:
		assert_almost_eq(float(r["hp_loss"]), 0.0, 0.001,
				label + " outside drawn shape takes no damage")


func test_telegraph_drawn_equals_strike_all_archetypes() -> void:
	# Every archetype + boss phases: just inside the drawn edge hits,
	# just outside misses. Lane shapes use the corner (the point an
	# ellipse/disc drawing would hide); circles use the rim.
	for arch in ["frontline", "rusher", "caster", "bruiser", "boss"]:
		var phases := [1, 2, 3] if arch == "boss" else [1]
		for phase in phases:
			var probe := _arena_strike(arch, phase, Vector2.ZERO)
			assert_true(bool(probe["drawn"]),
					"%s p%d centre is drawn" % [arch, phase])
			if String(probe["shape"]) == "lane":
				_assert_drawn_equals_strike(arch, phase,
						Vector2(0.44, 0.97)) # lane corner: drawn+hit
				_assert_drawn_equals_strike(arch, phase,
						Vector2(0.46, 0.97)) # beside corner: safe
				_assert_drawn_equals_strike(arch, phase,
						Vector2(0.0, 1.05)) # past lane end: safe
			else:
				_assert_drawn_equals_strike(arch, phase,
						Vector2(0.95, 0.0)) # inside rim: hit
				_assert_drawn_equals_strike(arch, phase,
						Vector2(1.05, 0.0)) # outside rim: safe
				_assert_drawn_equals_strike(arch, phase,
						Vector2(0.65, 0.65)) # diagonal inside
				_assert_drawn_equals_strike(arch, phase,
						Vector2(0.75, 0.75)) # diagonal outside


# --- telegraph drawn == strike: main-path marker mesh geometry ---

func _mesh_verts(mi: MeshInstance3D) -> PackedVector3Array:
	return mi.mesh.surface_get_arrays(0)[Mesh.ARRAY_VERTEX]


func test_telegraph_marker_mesh_extent_equals_strike() -> void:
	var marker := TelegraphMarker3D.new()
	add_child(marker)
	# Circle (the shape main spawns): fill+edge extent == strike
	# radius, filled polygon area within 1% of the strike disc, and
	# the progress fill reaches exactly full extent at strike time.
	for radius in [1.4, 1.7, 2.0, 2.4, 2.8, 3.0]:
		marker.configure(TelegraphMarker3D.Shape.CIRCLE, radius)
		marker.set_progress(0.5)
		assert_almost_eq(marker._fill.scale.x, 0.5, 0.001,
				"fill scale is the timer")
		marker.set_progress(1.0)
		assert_almost_eq(marker._fill.scale.x, 1.0, 0.001)
		for mi in [marker._fill, marker._edge]:
			var max_r := 0.0
			for v in _mesh_verts(mi):
				max_r = maxf(max_r, Vector2(v.x, v.z).length())
			assert_almost_eq(max_r, radius, 0.001,
					"drawn extent == strike radius %.1f" % radius)
		var area := 0.0
		var verts := _mesh_verts(marker._fill)
		for i in range(0, verts.size(), 3):
			var a := Vector2(verts[i].x, verts[i].z)
			var b := Vector2(verts[i + 1].x, verts[i + 1].z)
			var c := Vector2(verts[i + 2].x, verts[i + 2].z)
			area += absf((b - a).cross(c - a)) * 0.5
		var ratio: float = area / (PI * radius * radius)
		assert_true(ratio > 0.99 and ratio <= 1.0,
				"drawn disc area %.4f of strike disc" % ratio)
	# Line: drawn fill AND edge stay inside the strike rectangle
	# (x 0..length, |z| <= width/2) and reach its exact extent.
	marker.configure(TelegraphMarker3D.Shape.LINE, 2.8, 2.52)
	marker.set_progress(1.0)
	for mi in [marker._fill, marker._edge]:
		var max_x := -INF
		var max_z := 0.0
		for v in _mesh_verts(mi):
			assert_true(v.x >= -0.001 and v.x <= 2.801,
					"line drawn x inside strike")
			assert_true(absf(v.z) <= 1.261, "line drawn z inside strike")
			max_x = maxf(max_x, v.x)
			max_z = maxf(max_z, absf(v.z))
		assert_almost_eq(max_x, 2.8, 0.001, "line drawn length == strike")
		assert_almost_eq(max_z, 1.26, 0.001, "line drawn width == strike")
	# Ring: nothing drawn in the safe centre, extent == outer radius.
	marker.configure(TelegraphMarker3D.Shape.RING, 2.0, 1.0, 70.0, 0.55)
	marker.set_progress(1.0)
	for mi in [marker._fill, marker._edge]:
		for v in _mesh_verts(mi):
			var r := Vector2(v.x, v.z).length()
			assert_true(r >= 2.0 * 0.55 - 0.001 and r <= 2.001,
					"ring drawn only in strike annulus")
	marker.free()
