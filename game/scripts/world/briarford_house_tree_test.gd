extends Node2D
## Isolated proof scene for Briarford house+tree round 2 (candidate).
## Spec: assets/world/west/BRIARFORD_HOUSE_TREE_SPEC.md — display
## scale 1.0, pivots = foot origins, Y-sort, foot collision,
## separate contact shadows (no baked discs).
## Elyra placement via user arg: front | behind | door.

const HOUSE := null
const TREE := null
const SHADOW := null
const ELYRA := null
const GROUND_SHADER := preload("res://shaders/briarford_ground.gdshader")

var house_foot := Vector2(430, 470)
var tree_foot := Vector2(905, 460)

func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	var mode := args[1] if args.size() > 1 else "front"
	_build_ground()
	var world := Node2D.new()
	world.name = "YSortWorld"
	world.y_sort_enabled = true
	add_child(world)
	_prop(world, HOUSE, house_foot, Vector2(-185, -258), Vector2(1.5, 1.0))
	_prop(world, TREE, tree_foot, Vector2(-160, -428), Vector2(1.1, 0.9))
	_house_collision(world)
	_tree_collision(world)
	var elyra_pos := Vector2(640, 575)
	if mode == "behind":
		elyra_pos = tree_foot + Vector2(0, -26)  # north of trunk
	elif mode == "door":
		elyra_pos = house_foot + Vector2(73, 78)  # at the 92px door
	_elyra(world, elyra_pos)
	var cam := Camera2D.new()
	cam.position = Vector2(640, 360)
	add_child(cam)
	cam.make_current()
	# Scripted collision proof: points inside house footprint / tree
	# trunk must hit; a point on open ground must not.
	await get_tree().physics_frame
	await get_tree().physics_frame
	var space := get_world_2d().direct_space_state
	for spec in [["house", house_foot], ["tree", tree_foot],
			["open", Vector2(640, 620)]]:
		var q := PhysicsPointQueryParameters2D.new()
		q.position = spec[1]
		var hit := not space.intersect_point(q).is_empty()
		print("COLLISION ", spec[0], " hit=", hit)
	print("MODE ", mode, " elyra=", elyra_pos)

func _build_ground() -> void:
	var g := Node2D.new()
	g.z_index = -20
	add_child(g)
	var poly := Polygon2D.new()
	poly.polygon = PackedVector2Array([Vector2(-60, -60), Vector2(1340, -60),
		Vector2(1340, 780), Vector2(-60, 780)])
	var mat := ShaderMaterial.new()
	mat.shader = GROUND_SHADER
	mat.set_shader_parameter("mode", 0.0)
	poly.material = mat
	g.add_child(poly)
	# Worn path to the house door (iso-axis aligned strip).
	var path := Polygon2D.new()
	path.polygon = PackedVector2Array([Vector2(503, 548), Vector2(560, 576),
		Vector2(430, 720), Vector2(340, 720)])
	path.color = Color(0.62, 0.52, 0.38, 0.55)
	g.add_child(path)

func _prop(parent: Node, tex: Texture2D, foot: Vector2,
		offset: Vector2, shadow_scale: Vector2) -> void:
	var sh := Sprite2D.new()
	sh.texture = SHADOW
	sh.position = foot + Vector2(12, 8)
	sh.scale = shadow_scale
	sh.z_index = -1
	sh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	parent.add_child(sh)
	var node := Node2D.new()
	node.position = foot
	parent.add_child(node)
	var s := Sprite2D.new()
	s.texture = tex
	s.centered = false
	s.offset = offset
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	node.add_child(s)

func _house_collision(parent: Node) -> void:
	var body := StaticBody2D.new()
	body.position = house_foot
	var shape := CollisionPolygon2D.new()
	shape.polygon = PackedVector2Array([Vector2(20, 80), Vector2(-160, -10),
		Vector2(-20, -80), Vector2(160, 10)])
	body.add_child(shape)
	parent.add_child(body)

func _tree_collision(parent: Node) -> void:
	var body := StaticBody2D.new()
	body.position = tree_foot
	var shape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = 20.0
	shape.shape = circle
	body.add_child(shape)
	parent.add_child(body)

func _elyra(parent: Node, foot: Vector2) -> void:
	var sh := Sprite2D.new()
	sh.texture = SHADOW
	sh.position = foot + Vector2(4, 4)
	sh.scale = Vector2(0.32, 0.22)
	sh.z_index = -1
	parent.add_child(sh)
	var node := Node2D.new()
	node.position = foot
	parent.add_child(node)
	var s := Sprite2D.new()
	s.texture = ELYRA
	s.centered = false
	s.offset = Vector2(-47, -116)  # foot-centre pivot, scale 1.0
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	node.add_child(s)
