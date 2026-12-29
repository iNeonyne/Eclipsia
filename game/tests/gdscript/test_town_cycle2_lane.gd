extends AutoworkTest
## Town cycle2 lane (roles 03 level/town + 06 prop/environment;
## Playbooks 06, 43, 53, 60, 04 EF6): every-prop collision (G3),
## route/clipping/occlusion audit, EF6 door constants, D14 ink
## heraldry (navy violation) removal, town draw contribution. Headless
## only: device/visual/user verdicts are NOT RUN, never PASS.

const Greybox := preload("res://scripts/world/greybox_briarford.gd")


func _shapes_under(node: Node) -> int:
	var count := 0
	var stack: Array[Node] = [node]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CollisionShape3D \
				and (n as CollisionShape3D).shape != null \
				and not (n as CollisionShape3D).disabled:
			count += 1
		stack.append_array(n.get_children())
	return count


func test_ef6_greybox_constants_in_band() -> void:
	var h: float = Greybox.FIGURE_H
	assert_true(absf(h - 1.88) < 0.01, "H pin %.2f" % h)
	var door_ratio: float = Greybox.DOOR_H / h
	assert_true(door_ratio >= 1.15 and door_ratio <= 1.35,
			"door %.2fm = %.2fH in EF6 1.15-1.35" % [Greybox.DOOR_H,
			door_ratio])
	assert_true(Greybox.DOOR_H >= 2.16 and Greybox.DOOR_H <= 2.54,
			"door inside 2.16-2.54m needed range")
	assert_true(Greybox.AWNING_Y / h > 1.15,
			"awning clearance %.2fH > 1.15H" % (Greybox.AWNING_Y / h))
	var counter: float = Greybox.COUNTER_H / h
	assert_true(counter >= 0.40 and counter <= 0.45,
			"counter %.2fH in 0.40-0.45" % counter)
	# D14: ink-black is heraldry-only; awning cloth must not be the banner field.
	assert_true(Greybox.C_AWNING != Greybox.C_INK,
			"awning is not reserved heraldic ink")


func test_briarford_every_placement_collides_no_navy_stall() -> void:
	var packed := load("res://scenes/world/briarford_models.tscn") \
			as PackedScene
	assert_not_null(packed)
	var town: Node = packed.instantiate()
	town.call("_ready")
	assert_eq(int(town.get("_placed")), 136, "placed pin")
	assert_eq(int(town.get("merged_instances")), 136,
			"merged == placed (no merge drop)")
	var placements: Array = town.get("_placements")
	assert_eq(placements.size(), 136, "placement records")
	var no_col: Array[String] = []
	var navy: Array[String] = []
	for rec: Dictionary in placements:
		var root := rec["root"] as Node3D
		if _shapes_under(root) == 0:
			no_col.append(String(root.name))
		if "canopy-navy" in String(rec["path"]):
			navy.append(String(root.name))
	assert_true(no_col.is_empty(),
			"every placement collides, missing: %s" % str(no_col))
	assert_true(navy.is_empty(),
			"no navy ordinary-cloth stall: %s" % str(navy))
	assert_true((town.get("_occ_entries") as Dictionary).size() >= 80,
			"tall occluders registered %d"
			% (town.get("_occ_entries") as Dictionary).size())
	town.free()


## G3 walk proof: capsule (player r=0.35) cast from outside each
## placement AABB toward its centre must be blocked before the
## centre. Crater is the one walkable depression (h=0.68, below
## the 0.8 solid threshold) and is asserted separately.
func test_briarford_capsule_cast_blocked_every_prop() -> void:
	var packed := load("res://scenes/world/briarford_models.tscn") \
			as PackedScene
	var town: Node3D = packed.instantiate()
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(town)
	await tree.physics_frame
	await tree.physics_frame
	var space := town.get_world_3d().direct_space_state
	var capsule := CapsuleShape3D.new()
	capsule.radius = 0.35
	capsule.height = 1.7
	var checked := 0
	var walkable: Array[String] = []
	var unblocked: Array[String] = []
	for rec: Dictionary in town.get("_placements"):
		var aabb: AABB = rec["aabb"]
		var name := String((rec["root"] as Node3D).name)
		if aabb.size.y < 0.8:
			walkable.append(name)
			continue
		var centre := aabb.get_center()
		var from := Vector3(aabb.position.x - 2.0, 0.9, centre.z)
		var to := Vector3(centre.x, 0.9, centre.z)
		var query := PhysicsShapeQueryParameters3D.new()
		query.shape = capsule
		query.transform = Transform3D(Basis.IDENTITY, from)
		query.motion = to - from
		var frac := space.cast_motion(query)
		checked += 1
		if frac.is_empty() or float(frac[0]) >= 0.999:
			# Gates are openings: centre passage is design, but
			# both posts must block an off-centre capsule.
			if "gate" in name and _gate_posts_block(space, capsule,
					aabb):
				pass
			else:
				unblocked.append(name)
	assert_true(checked >= 130, "capsule-cast props %d" % checked)
	assert_true(unblocked.is_empty(),
			"capsule blocked before centre, unblocked: %s"
			% str(unblocked))
	assert_eq(walkable.size(), 1,
			"only crater walkable-low: %s" % str(walkable))
	tree.root.remove_child(town)
	town.free()


func test_authored_dressing_solid_collision() -> void:
	var dressing := AuthoredDressing.new()
	dressing.build()
	assert_true(dressing.missing.is_empty(),
			"no missing dressing models %s" % str(dressing.missing))
	var expected := 0
	for id: String in AuthoredDressing.SOLID_IDS:
		expected += (AuthoredDressing.PLACEMENTS[id] as Array).size()
	assert_eq(dressing.solid_bodies, expected,
			"solid bodies == solid placements")
	assert_eq(_shapes_under(dressing), expected,
			"one enabled shape per solid placement")
	assert_true(dressing.draw_groups > 0,
			"dressing draw groups %d (collision adds 0 draws)"
			% dressing.draw_groups)
	dressing.free()


func test_region_fallback_collision_for_no_col_prop() -> void:
	var region := RegionModels.new()
	# west_aldenmere_vista ships no COL; as a region prop it must
	# gain the same authored per-mesh proxy guard as Briarford
	# (17 grounded cube meshes), not the single fallback box.
	region.call("_place", {"id": "vista_probe",
			"path": "res://assets/models/registry/"
					+ "west_aldenmere_vista.glb",
			"lod1": "", "pos": Vector3.ZERO, "yaw": 0.0,
			"scale": 1.0, "kind": "prop"})
	assert_eq(region.fallback_collision, 0, "no fallback box")
	assert_eq(region.authored_proxy_collision, 1,
			"authored proxy once")
	assert_eq(_shapes_under(region), 17,
			"17 grounded-mesh proxy shapes")
	region.free()


func test_occlusion_shadow_restore_after_repeated_fade() -> void:
	var packed := load("res://scenes/world/briarford_models.tscn") \
			as PackedScene
	var town: Node = packed.instantiate()
	var mi := MeshInstance3D.new()
	var bm := BoxMesh.new()
	bm.size = Vector3.ONE
	mi.mesh = bm
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	var rec := {"shadow_off": []}
	for i in 3:
		town.call("_set_visuals", mi, true, 0.22, rec)
	assert_eq((rec["shadow_off"] as Array).size(), 1,
			"repeated fade tracks shadow state once")
	assert_eq(mi.cast_shadow,
			GeometryInstance3D.SHADOW_CASTING_SETTING_OFF,
			"shadow off while faded")
	town.call("_set_visuals", mi, true, 1.0, rec)
	assert_eq(mi.cast_shadow,
			GeometryInstance3D.SHADOW_CASTING_SETTING_ON,
			"shadow restored at alpha 1")
	mi.free()
	town.free()


func _gate_posts_block(space: PhysicsDirectSpaceState3D,
		capsule: CapsuleShape3D, aabb: AABB) -> bool:
	var centre := aabb.get_center()
	for side in [-1.0, 1.0]:
		var z: float = centre.z + side * (aabb.size.z * 0.5 - 0.4)
		var query := PhysicsShapeQueryParameters3D.new()
		query.shape = capsule
		query.transform = Transform3D(Basis.IDENTITY,
				Vector3(aabb.position.x - 2.0, 0.9, z))
		query.motion = Vector3(aabb.size.x * 0.5 + 2.0, 0, 0)
		var frac := space.cast_motion(query)
		if frac.is_empty() or float(frac[0]) >= 0.999:
			return false
	return true
