extends SceneTree
## House asset sorting capture (real renderer): arg <out.png>
## Full sprite left, modular ground+tree right; red marker behind tree, blue in front.
func _sprite(path: String, pivot: Vector2, pos: Vector2, s: float) -> Sprite2D:
	var sp := Sprite2D.new()
	sp.texture = load(path)
	sp.centered = false
	sp.offset = -pivot
	sp.position = pos
	sp.scale = Vector2(s, s)
	sp.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	return sp

func _marker(pos: Vector2, col: Color) -> Polygon2D:
	var p := Polygon2D.new()
	p.polygon = PackedVector2Array([Vector2(-16, 0), Vector2(16, 0), Vector2(16, -96), Vector2(-16, -96)])
	p.color = col
	p.position = pos
	return p

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0] if args.size() > 0 else "user://house_asset.png"
	var root2d := Node2D.new()
	root2d.y_sort_enabled = true
	root.add_child(root2d)
	var bg := Polygon2D.new()
	bg.polygon = PackedVector2Array([Vector2(0, 0), Vector2(1280, 0), Vector2(1280, 720), Vector2(0, 720)])
	bg.color = Color(0.13, 0.17, 0.14)
	bg.z_index = -10
	root2d.add_child(bg)
	# ground diamonds (2:1) under each tree
	for cx in [330.0, 920.0]:
		var d := Polygon2D.new()
		d.polygon = PackedVector2Array([Vector2(cx, 560), Vector2(cx + 260, 690), Vector2(cx, 820), Vector2(cx - 260, 690)])
		d.color = Color(0.16, 0.26, 0.17)
		d.z_index = -5
		root2d.add_child(d)
	var s := 0.85
	# left: full sprite, pivot (269,639); red behind (y smaller), blue front (y larger)
	root2d.add_child(_marker(Vector2(330, 620), Color(0.9, 0.2, 0.2)))
	root2d.add_child(_sprite("res://assets/world/west/buildings/west_house_full.png", Vector2(296, 639), Vector2(330, 685), s))
	root2d.add_child(_marker(Vector2(440, 705), Color(0.2, 0.4, 0.95)))
	# right: modular ground patch (pivot 216,171, offset 53,467 in tree space) + tree only
	root2d.add_child(_marker(Vector2(920, 620), Color(0.9, 0.2, 0.2)))
	var gpos := Vector2(920, 685) + (Vector2(6, 361) + Vector2(290, 274) - Vector2(296, 639)) * s
	root2d.add_child(_sprite("res://assets/world/west/buildings/west_house_ground_patch.png", Vector2(290, 274), gpos, s))
	root2d.add_child(_sprite("res://assets/world/west/buildings/west_house_only.png", Vector2(296, 639), Vector2(920, 685), s))
	root2d.add_child(_marker(Vector2(1030, 705), Color(0.2, 0.4, 0.95)))
	for i in 90:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(out)
	print("CAPTURE ", "PASS" if err == OK else "FAIL", " ", out, " ", img.get_size())
	quit(0 if err == OK else 1)
