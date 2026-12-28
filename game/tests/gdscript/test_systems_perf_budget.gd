extends AutoworkTest
## Headless perf budget validator (draw calls/tris/lights/particles).
## Synthetic scene only; device FPS remains NOT RUN (playtest gate).


func _box() -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := BoxMesh.new()
	mesh.size = Vector3.ONE
	mi.mesh = mesh
	return mi


func test_audit_counts_scene() -> void:
	var root := Node3D.new()
	root.add_child(_box())
	root.add_child(_box())
	var sun := DirectionalLight3D.new()
	sun.shadow_enabled = true
	root.add_child(sun)
	var lamp := OmniLight3D.new()
	root.add_child(lamp)
	var particles := GPUParticles3D.new()
	particles.amount = 128
	root.add_child(particles)
	var r := SysPerfBudget.audit(root)
	assert_true(r["ok"], SysPerfBudget.format_report(r))
	assert_eq(int(r["counts"]["mesh_instances"]), 2)
	assert_eq(int(r["counts"]["lights"]), 2)
	assert_eq(int(r["counts"]["shadow_lights"]), 1)
	assert_eq(int(r["counts"]["particles"]), 128)
	assert_true(int(r["counts"]["triangles"]) > 0)
	assert_true(int(r["counts"]["draw_calls"]) >= 3)
	root.free()


func test_evaluate_flags_over_budget() -> void:
	var r := SysPerfBudget.evaluate(
		{"draw_calls": 9999, "triangles": 10, "lights": 99})
	assert_false(r["ok"])
	assert_eq((r["over"] as Array).size(), 2)
	assert_true("FAIL" in SysPerfBudget.format_report(r))
	# Custom tighter budget overrides defaults.
	assert_false(SysPerfBudget.evaluate({"draw_calls": 50},
		{"draw_calls": 10})["ok"])
	assert_true(SysPerfBudget.evaluate({})["ok"])


func test_draw_budget_tiers_boundaries() -> void:
	# BOUNDARIES single budget: <=120 design / >150 review /
	# >300 ship-block. Pins code to the table; 180/150-as-design
	# are superseded and must not creep back.
	assert_eq(SysPerfBudget.DRAW_DESIGN, 120)
	assert_eq(SysPerfBudget.DRAW_REVIEW, 150)
	assert_eq(SysPerfBudget.DRAW_SHIP_BLOCK, 300)
	assert_eq(int(SysBalance.PERF_BUDGETS["draw_calls"]),
			SysPerfBudget.DRAW_DESIGN)
	assert_eq(SysPerfBudget.draw_tier(120), "design")
	assert_eq(SysPerfBudget.draw_tier(121), "over-design")
	assert_eq(SysPerfBudget.draw_tier(150), "over-design")
	assert_eq(SysPerfBudget.draw_tier(151), "review")
	assert_eq(SysPerfBudget.draw_tier(300), "review")
	assert_eq(SysPerfBudget.draw_tier(301), "ship-block")
	assert_true(SysPerfBudget.evaluate({"draw_calls": 120})["ok"])
	var over := SysPerfBudget.evaluate({"draw_calls": 183})
	assert_false(over["ok"])
	assert_eq(over["draw_tier"], "review")
	assert_true("draw_tier review" in SysPerfBudget.format_report(over))
