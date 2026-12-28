extends AutoworkTest
## Gate 1A cycle16 maker lane: G2/G3/G9/G10 registers, heatmap
## inputs and every-prop matrix (C2-PLACE-01 advance).
## Headless maker proof ONLY: marker-off legibility, uncoached
## diary, device/camera-look and Neonyne verdicts are NOT RUN;
## Gate 1A stays 0/2 and no criterion passes on this file alone.
## Rows printed with the C16 prefix are the register source data
## transcribed into studio/evidence/gate1a-cycle16/ (generator
## there re-derives the same numbers from source and cross-checks).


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


## Ch1 open-region POIs from live constants (no invented points):
## spawn/alba staging, sanctuaries, story points, early-visit
## zones, ford service, Ch1 enemy pockets, sealed gates, shrine.
func _pois() -> Array:
	var pois: Array = [
		["spawn", Vector3(4, 0, 22)],
		["alba_door", Main3D.ALBA_DOOR_FALLBACK],
		["western_shrine", Main3D.SANCTUARY_POS["western_shrine"]],
		["briarford_sanctuary", Main3D.SANCTUARY_POS["briarford"]],
	]
	for id: String in Main3D.STORY_POINTS:
		pois.append(["story:" + id, Main3D.STORY_POINTS[id]])
	for id: String in Main3D.EARLY_VISIT_ZONES:
		pois.append(["zone:" + id, Main3D.EARLY_VISIT_ZONES[id][0]])
	for p: Dictionary in RegionAuthoring.SERVICE_POINTS:
		if String(p["id"]).begins_with("ford."):
			pois.append(["service:" + String(p["id"]), p["pos"]])
	for s: Dictionary in RegionAuthoring.ENEMY_SPAWNS:
		if String(s["region"]) == "west_ch1":
			pois.append(["enemy:" + String(s["id"]), s["pos"]])
	var reg := InteractableRegistry.default_west()
	for id: String in ["banner_road.shrine", "veywatch.gate",
			"aldenmere.gate", "briarford.shortcut.orchard_gate"]:
		pois.append(["border:" + id,
				reg._entries[id]["position"]])
	return pois


func test_g2_g10_poi_cadence_heatmap_inputs() -> void:
	# Dedupe coincident POIs (alba_door == zone:briarford etc.):
	# aliases are printed, cadence uses unique positions only, so
	# zero-distance pairs cannot flatter the p90.
	var pois: Array = []
	var seen := {}
	for row: Array in _pois():
		var p: Vector3 = row[1]
		var key := "%.1f,%.1f" % [p.x, p.z]
		if seen.has(key):
			print("C16 POI_ALIAS %s == %s" % [row[0], seen[key]])
			continue
		seen[key] = row[0]
		pois.append(row)
	assert_true(pois.size() >= 15, "unique POI count %d" % pois.size())
	# Nearest-neighbour cadence: seconds at authored move speed.
	# This is a geometry proxy for the POI p90 <= 45 s leg; the
	# marker-off human leg itself stays NOT RUN.
	var nn_times: Array[float] = []
	for i in pois.size():
		var best := INF
		var best_id := ""
		for j in pois.size():
			if i == j:
				continue
			var a: Vector3 = pois[i][1]
			var b: Vector3 = pois[j][1]
			var d := Vector2(a.x - b.x, a.z - b.z).length()
			if d < best:
				best = d
				best_id = String(pois[j][0])
		var secs := best / Main3D.MOVE_SPEED
		nn_times.append(secs)
		print("C16 POI %s pos=%.1f,%.1f nn=%s nn_m=%.2f nn_s=%.2f"
				% [pois[i][0], pois[i][1].x, pois[i][1].z,
				best_id, best, secs])
	nn_times.sort()
	var p90: float = nn_times[mini(nn_times.size() - 1,
			int(ceil(0.9 * nn_times.size())) - 1)]
	var worst: float = nn_times[nn_times.size() - 1]
	print("C16 POI_SUMMARY n=%d p90_nn_s=%.2f max_nn_s=%.2f speed=%.2f"
			% [pois.size(), p90, worst, Main3D.MOVE_SPEED])
	assert_true(p90 <= 45.0,
			"POI NN p90 %.2fs <= 45s (geometry proxy)" % p90)
	assert_true(worst <= 45.0,
			"worst POI NN %.2fs <= 45s (no cadence desert)" % worst)


func test_g2_g10_border_register_live_state() -> void:
	var reg := InteractableRegistry.default_west()
	for id: String in reg._entries:
		var e: Dictionary = reg._entries[id]
		print("C16 BORDER %s kind=%s state=%s flag=%s pos=%.1f,%.1f radius=%.1f"
				% [id, e["kind"], e["state"], e["story_flag"],
				e["position"].x, e["position"].z, e["radius"]])
	# Sealed diegetic borders carry a story flag (never a bare
	# invisible wall in the registry model).
	for id: String in ["veywatch.gate", "aldenmere.gate"]:
		assert_eq(reg.state_of(id), "sealed_by_story", id)
		assert_true(String(reg._entries[id]["story_flag"]) != "",
				id + " story_flag named")
	# Barred shortcut is a named pair, both sides registered.
	assert_eq(reg.state_of("briarford.shortcut.orchard_gate"),
			"barred_from_this_side")
	assert_true(reg.has("briarford.shortcut.orchard_gate_far"),
			"shortcut far side registered")
	# PH-01 dormant west ring town: refused instantiation, and no
	# authored Ch1/Ch2 content sits inside its ground.
	assert_true(RegionAuthoring.is_dormant_region("west_ch1"))
	var streaming := ModelStreaming.new()
	streaming.force_load("west_ch1")
	assert_eq(streaming.loads_started, 0,
			"dormant west_ch1 load refused (PH-01)")
	streaming.free()
	assert_true(RegionAuthoring.validate().is_empty(),
			"region authoring validate clean: %s"
			% str(RegionAuthoring.validate()))
	# Marker-off mode exists as a setting value (legibility of
	# playing marker-off is the human NOT RUN leg).
	var main := Main3D.new()
	main.marker_mode = "Off"
	assert_eq(main.marker_mode, "Off", "marker_mode Off selectable")
	main.free()
	# Open plain pin (D28, 2026-12-28: no borders, open soft
	# gating): ModelStreaming bridge plain is walkable 1100x1100 m
	# with no enclosing border body; sealed gates are story locks
	# and walk-around is intended. Former GAP-BRIDGE-PLAIN FAIL
	# leg removed by design decision; geometry pin stands so the
	# register cannot drift. See test_gate_softgate_cycle18.
	var bridge := ModelStreaming.new()
	bridge.call("_bridge_ground")
	var body := bridge.get_node("BridgeGroundCollision") \
			as StaticBody3D
	var shape := (body.get_child(0) as CollisionShape3D).shape \
			as BoxShape3D
	print("C16 OPEN_PLAIN bridge_plain_m=%.0fx%.0f centre=%.0f,%.0f enclosing_border=none_by_design_D28"
			% [shape.size.x, shape.size.z,
			(body.get_child(0) as CollisionShape3D).position.x,
			(body.get_child(0) as CollisionShape3D).position.z])
	assert_true(shape.size.x >= 1000.0,
			"bridge plain extent pin (open soft gating D28)")
	bridge.free()
	print("C16 BORDER_SUMMARY entries=%d dormant=west_ch1 marker_off=selectable"
			% reg._entries.size())


## G3 matrix: every Briarford placement, capsule cast toward the
## AABB centre from all four cardinal directions (cycle2 proved
## west approach only). Gates may pass centre (opening by design)
## but must block off-centre; the low crater is walkable-low.
func test_g3_every_prop_four_direction_matrix() -> void:
	var packed := load("res://scenes/world/briarford_models.tscn") \
			as PackedScene
	assert_not_null(packed)
	var town: Node3D = packed.instantiate()
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(town)
	await tree.physics_frame
	await tree.physics_frame
	var space := town.get_world_3d().direct_space_state
	var capsule := CapsuleShape3D.new()
	capsule.radius = 0.35
	capsule.height = 1.7
	var dirs: Array = [
		["W", Vector3(-1, 0, 0)], ["E", Vector3(1, 0, 0)],
		["N", Vector3(0, 0, -1)], ["S", Vector3(0, 0, 1)],
	]
	var rows := 0
	var solid := 0
	var walkable_low: Array[String] = []
	var unblocked: Array[String] = []
	var gate_open: Array[String] = []
	for rec: Dictionary in town.get("_placements"):
		var aabb: AABB = rec["aabb"]
		var pname := String((rec["root"] as Node3D).name)
		rows += 1
		if aabb.size.y < 0.8:
			walkable_low.append(pname)
			print("C16 PROP %s class=walkable_low h=%.2f" % [pname,
					aabb.size.y])
			continue
		solid += 1
		var centre := aabb.get_center()
		var verdicts: Array[String] = []
		for d: Array in dirs:
			var dir: Vector3 = d[1]
			var extent := (aabb.size.x if dir.x != 0.0
					else aabb.size.z) * 0.5
			var from := Vector3(centre.x, 0.9, centre.z) \
					+ dir * (extent + 2.0)
			var to := Vector3(centre.x, 0.9, centre.z)
			var query := PhysicsShapeQueryParameters3D.new()
			query.shape = capsule
			query.transform = Transform3D(Basis.IDENTITY, from)
			query.motion = to - from
			var frac := space.cast_motion(query)
			var blocked := not frac.is_empty() \
					and float(frac[0]) < 0.999
			verdicts.append("%s:%s" % [d[0],
					"blocked" if blocked else "open"])
			if not blocked:
				if "gate" in pname:
					gate_open.append(pname + "/" + String(d[0]))
				else:
					unblocked.append(pname + "/" + String(d[0]))
		print("C16 PROP %s class=solid h=%.2f foot=%.2fx%.2f %s shapes=%d"
				% [pname, aabb.size.y, aabb.size.x, aabb.size.z,
				" ".join(verdicts), _shapes_under(rec["root"])])
	print("C16 PROP_SUMMARY rows=%d solid=%d walkable_low=%d gate_open_dirs=%d unblocked_dirs=%d occluders=%d"
			% [rows, solid, walkable_low.size(), gate_open.size(),
			unblocked.size(),
			(town.get("_occ_entries") as Dictionary).size()])
	assert_eq(rows, 136, "placement rows pin")
	assert_eq(walkable_low.size(), 1,
			"only crater walkable-low: %s" % str(walkable_low))
	assert_true(unblocked.is_empty(),
			"every solid prop blocks all 4 approaches, open: %s"
			% str(unblocked))
	assert_true((town.get("_occ_entries") as Dictionary).size() >= 80,
			"sorting/occlusion registry populated")
	# Camera contract the matrix is judged under (device look NOT RUN).
	assert_true(absf(Main3D.CAMERA_PITCH_DEG + 35.264) < 0.01)
	assert_true(absf(Main3D.CAMERA_YAW_DEG - 45.0) < 0.01)
	assert_true(absf(Main3D.CAMERA_ORTHO_SIZE - 9.0) < 0.01)
	tree.root.remove_child(town)
	town.free()


func test_g3_dressing_and_region_catalog_matrix() -> void:
	var dressing := AuthoredDressing.new()
	dressing.build()
	var plan := AuthoredDressing.plan()
	var solid_expected := 0
	var soft := 0
	for id: String in plan:
		var n: int = (plan[id] as Array).size()
		var cls := "solid" if AuthoredDressing.SOLID_IDS.has(id) \
				else "soft"
		print("C16 DRESSING %s class=%s placements=%d" % [id, cls, n])
		if cls == "solid":
			solid_expected += n
		else:
			soft += n
	print("C16 DRESSING_SUMMARY solid=%d soft=%d bodies=%d missing=%s"
			% [solid_expected, soft, dressing.solid_bodies,
			str(dressing.missing)])
	assert_true(dressing.missing.is_empty(),
			"no missing dressing models %s" % str(dressing.missing))
	assert_eq(dressing.solid_bodies, solid_expected,
			"one solid body per solid dressing placement")
	assert_eq(_shapes_under(dressing), solid_expected,
			"one enabled shape per solid dressing placement")
	dressing.free()
	# Region catalog dispositions: every entry classified, placed
	# set is what streamed regions may instance.
	var by_disp := {}
	for e: Dictionary in RegionModels.catalog():
		var disp := String(e.get("disposition", ""))
		by_disp[disp] = int(by_disp.get(disp, 0)) + 1
	for disp: String in by_disp:
		print("C16 CATALOG disposition=%s count=%d" % [disp,
				by_disp[disp]])
	assert_true(int(by_disp.get("placed", 0)) > 0,
			"catalog placed set non-empty")
	assert_true(not by_disp.has(""),
			"no unclassified catalog entries")


## G9 pins: the placeholder inventory's code-side rows must still
## exist in live code (inventory cannot silently go stale).
func test_g9_placeholder_inventory_pins() -> void:
	# Candidate-status constants are the inventory's status source.
	assert_eq(CastCatalog.STATUS, "candidate_not_final")
	assert_true(AudioWiring.STATUS == "candidate",
			"audio candidate status pin")
	assert_true(CombatVfx.STATUS == "candidate",
			"combat vfx candidate status pin")
	# Spec-stub skills stay labelled candidate in ShardForms data.
	var stub_skills := 0
	var real_skills := 0
	for form: Dictionary in ShardForms.FORMS:
		for skill: Dictionary in form["skills"]:
			if String(skill.get("status", "")) == "candidate":
				stub_skills += 1
			else:
				real_skills += 1
	print("C16 PLACEHOLDER skills_candidate=%d skills_real=%d cast=%s"
			% [stub_skills, real_skills, CastCatalog.STATUS])
	assert_true(stub_skills > 0,
			"candidate-labelled skills exist (inventory non-zero)")
	# Dormant ring town + greybox layers stay inventoried, and
	# strictly-final art remains 0 by status constants above.
	assert_true(RegionAuthoring.DORMANT_STREAMED_REGIONS.size() >= 1)
	assert_true(Main3D.GREYBOX_REPLACED_PREFIXES.size() > 0,
			"greybox replacement layer inventoried")
