extends AutoworkTest
## Cycle7: HUD overlap, authored ground/tree palette, touch cluster
## dialogue hide. Residency/dedupe/walk proof lives in
## tools/residency_audit.py + tools/playthrough_ch1_3d.gd.


func test_form_label_fits_plate() -> void:
	var geo := CompactHud.layout_for(Rect2(0, 0, 1280, 720))
	var plate: Rect2 = geo["plate"]
	var form: Rect2 = geo["form_label"]
	var hp: Rect2 = geo["hp_label"]
	assert_true(plate.encloses(form), "form inside plate")
	assert_true(plate.encloses(hp), "hp inside plate")
	assert_true(not form.intersects(hp), "form/hp no overlap")
	# Worst-case text at 13px must fit the form rect width.
	var hud := CompactHud.new()
	add_child(hud)
	if hud.get("_form_label") == null:
		hud._ready() # off-tree Autowork: build explicitly
	hud.set_form_state("dual_blades", "sword", 0.5, false)
	var label: Label = hud.get("_form_label")
	assert_true(label.clip_text, "form label clipped")
	var font := label.get_theme_default_font()
	var w := font.get_string_size(label.text,
			HORIZONTAL_ALIGNMENT_LEFT, -1, 13).x
	assert_true(w <= form.size.x + 1.0,
			"form text %.0f <= rect %.0f" % [w, form.size.x])
	hud.queue_free()


func test_touch_cluster_hidden_in_dialogue() -> void:
	var touch := MobileTouchCluster.new()
	add_child(touch)
	touch.set_context(&"town")
	assert_true(touch.visible, "visible in town")
	touch.set_context(&"dialogue")
	assert_true(not touch.visible, "hidden under dialogue")
	touch.set_context(&"combat")
	assert_true(touch.visible, "visible in combat")
	touch.queue_free()


func test_authored_ground_zones() -> void:
	# Cycle3 truth: authored 3D ground zones lived in the deleted
	# briarford_models.gd (Cainos pivot d451b2ce). Pin retirement;
	# 2D town ground is proven in arena-blazium town selftest.
	assert_false(ResourceLoader.exists(
			"res://scenes/world/briarford_models.gd"))
	assert_false(ResourceLoader.exists(
			"res://scenes/world/briarford_models.tscn"))


func test_tree_palette_darkens_once() -> void:
	# Synthetic leaf material: shared import materials may already
	# be palette-darkened by earlier main-scene tests in this run.
	var mi := MeshInstance3D.new()
	var mesh := ArrayMesh.new()
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = PackedVector3Array(
			[Vector3.ZERO, Vector3.RIGHT, Vector3.UP])
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	var mat := StandardMaterial3D.new()
	mat.resource_name = "leaf_light"
	mat.albedo_color = Color(0.12, 0.32, 0.06)
	mesh.surface_set_material(0, mat)
	mi.mesh = mesh
	add_child(mi)
	var before := mat.albedo_color
	RegionModels.author_tree_palette(mi)
	var after := mat.albedo_color
	RegionModels.author_tree_palette(mi)
	assert_true(after.get_luminance() < before.get_luminance(),
			"leaf darkened")
	assert_eq(mat.albedo_color, after, "palette applied once only")
	mi.queue_free()


func _leaf_albedo(node: Node) -> Color:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		if mi.mesh != null:
			for i in mi.mesh.get_surface_count():
				var mat := mi.mesh.surface_get_material(i)
				if mat is StandardMaterial3D and String(
						mat.resource_name).to_lower().begins_with(
						"leaf"):
					return (mat as StandardMaterial3D).albedo_color
	for child in node.get_children():
		var c := _leaf_albedo(child)
		if c != Color.TRANSPARENT:
			return c
	return Color.TRANSPARENT
