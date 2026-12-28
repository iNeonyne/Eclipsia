extends AutoworkTest
## Gate 1A cycle18 border DESIGN PREP measurements (maker).
## Pins the live geometry the cycle18 border/vista options spec
## (studio/evidence/gate1a-cycle18/) rests on, so the spec cannot
## drift from the build. SUPERSEDED ruling (D28, 2026-12-28):
## Neonyne ruled no borders / open soft gating (option C); the
## border FAIL legs are removed, vista fallback remains G3
## collision debt. Geometry pins below stand unchanged; soft-
## gating contract in test_gate_softgate_cycle18. Headless only;
## look, device and human legs NOT RUN. Gate 1A stays 0/2.
## Run: blazium --headless --path . \
##   --aw-file=res://tests/gdscript/test_gate1a_cycle18_border_prep.gd


func _approx(a: float, b: float, tol: float = 0.05) -> bool:
	return absf(a - b) <= tol


## Bridge plain vs authored Briarford ground: extents, drop, and
## the walk-around corridors past the two sealed story gates.
func test_bridge_plain_vs_town_ground() -> void:
	var bridge := ModelStreaming.new()
	bridge.call("_bridge_ground")
	var cs := bridge.get_node("BridgeGroundCollision").get_child(0) \
			as CollisionShape3D
	var shape := cs.shape as BoxShape3D
	var plain_min := Vector2(cs.position.x - shape.size.x * 0.5,
			cs.position.z - shape.size.z * 0.5)
	var plain_max := Vector2(cs.position.x + shape.size.x * 0.5,
			cs.position.z + shape.size.z * 0.5)
	var plain_top: float = cs.position.y + shape.size.y * 0.5
	print("C18 PLAIN size=%.0fx%.0f centre=%.0f,%.0f x=[%.0f,%.0f] "
			% [shape.size.x, shape.size.z, cs.position.x,
			cs.position.z, plain_min.x, plain_max.x]
			+ "z=[%.0f,%.0f] top_y=%.2f area_m2=%.0f"
			% [plain_min.y, plain_max.y, plain_top,
			shape.size.x * shape.size.z])
	assert_true(_approx(shape.size.x, 1100.0)
			and _approx(shape.size.z, 1100.0), "plain 1100x1100 pin")
	# Authored Briarford ground (briarford_models _ground):
	# 140x110 centred origin, collision top y=0.
	var town_min := Vector2(-70, -55)
	var town_max := Vector2(70, 55)
	print("C18 TOWN_GROUND size=140x110 x=[-70,70] z=[-55,55] "
			+ "top_y=0.00 drop_to_plain_m=%.2f area_ratio=%.1f"
			% [0.0 - plain_top,
			(shape.size.x * shape.size.z) / (140.0 * 110.0)])
	assert_true(_approx(plain_top, -1.1), "plain top y=-1.1 pin")
	# Sealed gates sit INSIDE the town ground; the plain continues
	# hundreds of metres past them on every side = walk-around.
	var reg := InteractableRegistry.default_west()
	for id: String in ["aldenmere.gate", "veywatch.gate"]:
		var p: Vector3 = reg._entries[id]["position"]
		assert_eq(reg.state_of(id), "sealed_by_story", id)
		assert_true(p.x > town_min.x and p.x < town_max.x
				and p.z > town_min.y and p.z < town_max.y,
				id + " inside town ground")
		print("C18 GATE %s pos=%.0f,%.0f plain_beyond_east_m=%.0f "
				% [id, p.x, p.z, plain_max.x - p.x]
				+ "plain_north_m=%.0f plain_south_m=%.0f "
				% [p.z - plain_min.y, plain_max.y - p.z]
				+ "town_edge_east_m=%.0f" % [town_max.x - p.x])
	bridge.free()


## Streaming consequence: every compass region centre is on the
## plain, and ch2 starts loading well before the sealed gate.
func test_streaming_reach_from_plain() -> void:
	for rid: String in ModelStreaming.REGIONS:
		var c: Vector3 = ModelStreaming.REGIONS[rid]
		var inside := c.x >= -455.0 and c.x <= 645.0 \
				and c.z >= -550.0 and c.z <= 550.0
		print("C18 REGION %s centre=%.0f,%.0f on_plain=%s dormant=%s"
				% [rid, c.x, c.z, str(inside),
				str(RegionAuthoring.is_dormant_region(rid))])
		assert_true(inside, rid + " centre on bridge plain")
	# ch2 centre x=190, LOAD_RADIUS 155: load triggers at x=35
	# on z=0, i.e. 29 m WEST of the sealed Aldenmere gate (64,0)
	# and inside authored Briarford. D28: ch2 preload/residency
	# before the gate is by design (proximity streaming scope).
	var trigger_x: float = ModelStreaming.REGIONS["ch2"].x \
			- ModelStreaming.LOAD_RADIUS
	print("C18 STREAM ch2_load_trigger_x=%.0f gate_x=64 "
			% trigger_x + "trigger_west_of_gate_m=%.0f"
			% [64.0 - trigger_x])
	assert_true(_approx(trigger_x, 35.0), "ch2 trigger x=35 pin")
	assert_true(trigger_x < 64.0, "ch2 loads before sealed gate")


## Vista fallback, measured live: placement AABB vs the actual
## FallbackCollision box (0.8 shrink, height capped at 3.0).
func test_vista_fallback_measured() -> void:
	var packed := load("res://scenes/world/briarford_models.tscn") \
			as PackedScene
	assert_not_null(packed)
	var town: Node3D = packed.instantiate()
	var tree := Engine.get_main_loop() as SceneTree
	tree.root.add_child(town)
	await tree.physics_frame
	var found := 0
	for rec: Dictionary in town.get("_placements"):
		if not "west_aldenmere_vista" in String(rec["path"]):
			continue
		found += 1
		var aabb: AABB = rec["aabb"]
		var root := rec["root"] as Node3D
		var fb := root.get_node_or_null("FallbackCollision")
		print("C18 VISTA root=%s pos=%.0f,%.0f yaw=%.0f "
				% [root.name, root.position.x, root.position.z,
				root.rotation_degrees.y]
				+ "aabb_foot=%.2fx%.2f aabb_h=%.2f aabb_centre=%.1f,%.1f"
				% [aabb.size.x, aabb.size.z, aabb.size.y,
				aabb.get_center().x, aabb.get_center().z])
		assert_not_null(fb, "vista fallback body present (G3 debt pin, D28)")
		var fcs := (fb as Node3D).get_child(0) as CollisionShape3D
		var fshape := fcs.shape as BoxShape3D
		print("C18 VISTA_FALLBACK box=%.2fx%.2fx%.2f "
				% [fshape.size.x, fshape.size.y, fshape.size.z]
				+ "foot_area_m2=%.1f aabb_foot_area_m2=%.1f"
				% [fshape.size.x * fshape.size.z,
				aabb.size.x * aabb.size.z])
		# Spec correction pin: box height is capped 3.0, NOT the
		# 9.54 AABB height cycle16's register shorthand implied.
		assert_true(_approx(fshape.size.y, 3.0),
				"fallback height cap 3.0 pin")
		assert_true(_approx(fshape.size.x, aabb.size.x * 0.8, 0.1)
				and _approx(fshape.size.z, aabb.size.z * 0.8, 0.1),
				"fallback 0.8 shrink pin")
		# Vista vs sealed gate / town edge distances for options.
		var d_gate := Vector2(root.position.x - 64.0,
				root.position.z - 0.0).length()
		print("C18 VISTA_DIST to_aldenmere_gate_m=%.1f "
				% d_gate + "centre_to_town_east_edge_m=%.0f"
				% [70.0 - root.position.x])
	assert_eq(found, 1, "exactly one vista placement")
	tree.root.remove_child(town)
	town.free()


## Authored Ch1 envelope: every cycle16 POI sits inside the town
## ground; margins show how much authored slack a border option
## has before it would cut content.
func test_authored_envelope_margins() -> void:
	var pts: Array = [
		["spawn", Vector2(4, 22)],
		["western_shrine", Vector2(-15, -10.6)],
		["millow_staging", Main3D.STORY_POINTS["sq_second_bowl_millow"]],
		["ford_cart", Main3D.STORY_POINTS["sq_second_bowl_cart"]],
		["veywatch_zone", Main3D.EARLY_VISIT_ZONES["veywatch"][0]],
		["battlefield_rusher", Vector2(-30, -14)],
		["veywatch_gate", Vector2(48, -36)],
		["aldenmere_gate", Vector2(64, 0)],
	]
	var lo := Vector2(INF, INF)
	var hi := Vector2(-INF, -INF)
	for row: Array in pts:
		var v: Variant = row[1]
		var p := Vector2.ZERO
		if v is Vector3:
			var v3: Vector3 = v
			p = Vector2(v3.x, v3.z)
		else:
			p = v
		lo = Vector2(minf(lo.x, p.x), minf(lo.y, p.y))
		hi = Vector2(maxf(hi.x, p.x), maxf(hi.y, p.y))
		assert_true(p.x >= -70.0 and p.x <= 70.0
				and p.y >= -55.0 and p.y <= 55.0,
				String(row[0]) + " inside town ground")
	print("C18 ENVELOPE poi_x=[%.0f,%.0f] poi_z=[%.0f,%.0f] "
			% [lo.x, hi.x, lo.y, hi.y]
			+ "margin_w=%.0f margin_e=%.0f margin_n=%.0f margin_s=%.0f"
			% [lo.x + 70.0, 70.0 - hi.x, lo.y + 55.0, 55.0 - hi.y])
	print("C18 SUMMARY border_implemented=none_by_design_D28 "
			+ "vista_fallback=G3_debt border_fail_legs=removed")
