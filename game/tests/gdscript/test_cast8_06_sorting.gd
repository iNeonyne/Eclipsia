extends AutoworkTest
## CAST8-06 (maker lane): sorting/telegraph/roof wiring.
## Proves headless: both telegraph renderers (arena decal +
## main-path marker) sit in the EnvFit PRIORITY_TELEGRAPH band
## after blob / under body (121 s6) with depth test on; HP bar is
## depth-tested in the prompt band (fill over bg); Briarford
## town tick_occlusion fades a pierced tall placement and
## restores it (alpha + shadow + material override) on exit.
## Capture/device/playtest/look verdict NOT RUN.

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const BriarfordModels := preload(
		"res://scenes/world/briarford_models.gd")


func test_telegraph_decal_priority_band() -> void:
	var t := Combat3DTelegraphDecal.new()
	t.start(1.6, 0.6, "circle")
	var outer_mat := t._outer.mesh.material as StandardMaterial3D
	var fill_mat := t._fill.mesh.material as StandardMaterial3D
	assert_eq(outer_mat.render_priority, EnvFit.PRIORITY_TELEGRAPH,
			"decal outer in telegraph band")
	assert_eq(fill_mat.render_priority, EnvFit.PRIORITY_TELEGRAPH + 1,
			"decal fill one step above outer")
	assert_true(EnvFit.PRIORITY_BLOB < EnvFit.PRIORITY_TELEGRAPH
			and fill_mat.render_priority < EnvFit.PRIORITY_BODY,
			"blob < telegraph fill/rim < body (121 s6)")
	assert_true(not outer_mat.no_depth_test
			and not fill_mat.no_depth_test,
			"telegraph depth-tests vs terrain (121 s6)")
	# Lane swap reuses materials: band must survive shape change.
	t.start(2.0, 0.6, "lane", Vector3.FORWARD)
	assert_true(t._outer.mesh is BoxMesh, "lane box drawn")
	assert_eq((t._outer.mesh.material as StandardMaterial3D)
			.render_priority, EnvFit.PRIORITY_TELEGRAPH,
			"band survives disc->box swap")
	t.free()


func test_telegraph_marker_priority_band() -> void:
	var m := TelegraphMarker3D.new()
	assert_eq(m._fill_mat.render_priority, EnvFit.PRIORITY_TELEGRAPH,
			"main-path marker fill in telegraph band")
	assert_eq(m._edge_mat.render_priority,
			EnvFit.PRIORITY_TELEGRAPH + 1, "marker rim above fill")
	assert_true(EnvFit.PRIORITY_BLOB < m._fill_mat.render_priority
			and m._edge_mat.render_priority < EnvFit.PRIORITY_BODY,
			"marker after blob, under body (121 s6)")
	assert_true(m._fill_mat.albedo_color.r > m._fill_mat.albedo_color.b
			and m._edge_mat.albedo_color.r > m._edge_mat.albedo_color.b,
			"D5: marker fill/rim red, never purple")
	assert_true(not m._fill_mat.no_depth_test
			and not m._edge_mat.no_depth_test,
			"marker depth-tests vs terrain")
	m.free()


func test_enemy_hp_bar_depth_and_band() -> void:
	var e := Combat3DRemnantDummy.new()
	e._build_hp_bar()
	var bar := e.get_node("HpBar")
	assert_eq(bar.get_child_count(), 2, "hp bg + fill quads")
	var bg_mat := (bar.get_child(0) as MeshInstance3D).mesh \
			.material as StandardMaterial3D
	var fill_mat := (bar.get_child(1) as MeshInstance3D).mesh \
			.material as StandardMaterial3D
	assert_true(not bg_mat.no_depth_test
			and not fill_mat.no_depth_test,
			"hp bar never draws through roofs/walls")
	assert_eq(bg_mat.render_priority, EnvFit.PRIORITY_PROMPT,
			"hp bg in prompt band")
	assert_eq(fill_mat.render_priority, EnvFit.PRIORITY_PROMPT + 1,
			"hp fill over bg")
	assert_true(bg_mat.render_priority > EnvFit.PRIORITY_BODY,
			"hp bar above cast bodies")
	e.free()


func test_briarford_roof_fade_trigger_and_restore() -> void:
	var town: Node3D = BriarfordModels.new()
	var root := Node3D.new()
	root.name = "FakeCottage_0"
	var mi := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = Vector3(4, 4, 4)
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0.8, 0.7, 0.6)
	box.material = mat
	mi.mesh = box
	root.add_child(mi)
	town.add_child(root)
	var rec := {"mm_slots": [], "root": root, "shadow_off": []}
	var res: Dictionary = town.occlusion.register({
		"id": "FakeCottage_0",
		"aabb": AABB(Vector3(3, 3.8, 3), Vector3(4, 4, 4)),
		"faded_alpha": 0.22})
	assert_true(bool(res["ok"]), "occluder registered")
	town._occ_entries["FakeCottage_0"] = rec
	var cam := Vector3(12, 12, 12)
	# Miss: target clear of the cottage, nothing fades.
	var changed: Array = town.tick_occlusion(
			cam, Vector3(30, 0, -30), 0.25)
	assert_true(changed.is_empty()
			and town.occlusion_faded_count == 0,
			"no pierce, no fade")
	# Pierce: camera->Elyra segment crosses the cottage AABB.
	changed = town.tick_occlusion(cam, Vector3.ZERO, 0.25)
	assert_true(changed.has("FakeCottage_0"),
			"pierce reported as changed")
	assert_eq(town.occlusion_faded_count, 1, "one faded occluder")
	assert_true(absf(town.occlusion.alpha_of("FakeCottage_0")
			- 0.22) < 0.001, "alpha at faded target")
	var dup := mi.get_surface_override_material(0) \
			as StandardMaterial3D
	assert_true(dup != null and absf(dup.albedo_color.a - 0.22) < 0.001,
			"visual material alpha applied")
	assert_eq(mi.cast_shadow,
			GeometryInstance3D.SHADOW_CASTING_SETTING_OFF,
			"faded occluder casts no shadow")
	# Exit: segment clears, alpha/shadow/override all restore.
	changed = town.tick_occlusion(cam, Vector3(30, 0, -30), 0.25)
	assert_true(changed.has("FakeCottage_0"), "restore reported")
	assert_true(absf(town.occlusion.alpha_of("FakeCottage_0")
			- 1.0) < 0.001, "alpha restored")
	assert_eq(town.occlusion_faded_count, 0, "none faded after exit")
	assert_true(mi.get_surface_override_material(0) == null,
			"original material restored")
	assert_eq(mi.cast_shadow,
			GeometryInstance3D.SHADOW_CASTING_SETTING_ON,
			"shadow restored")
	town.free()
