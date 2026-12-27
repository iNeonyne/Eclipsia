extends Node2D
## Benchmark scene: architecture/environment/character modular in-game
## assets composed together (candidate, independent QC pending).
## Art bible §2.7 gate redo as actual sprites, not generated plates.
## Display scale 1.0, 2:1 dimetric, Y-sort by foot pivot, foot collision.

const HOUSE_BASE := null
const HOUSE_ROOF := null
const DOOR := null
const WINDOW := null
const BANNER := null
const BARRELS := null
const GRASS_A := null
const GRASS_B := null
const PATH := null
const STONE := null
const EDGE := null
const FENCE := null
const SHRUB := null
const ROCK := null
const FLOWERS := null
const LAMP := null
const TREE := null
const SHADOW := null
const ELYRA := null
const SHARDS := null

var house_foot := Vector2(470, 430)
var tree_foot := Vector2(950, 450)


func _ready() -> void:
	_build_ground()
	var world := Node2D.new()
	world.name = "YSortWorld"
	world.y_sort_enabled = true
	add_child(world)
	_house(world)
	_prop(world, TREE, tree_foot, Vector2(-160, -428), Vector2(1.1, 0.9))
	_prop(world, BARRELS, house_foot + Vector2(179, 84), Vector2(-66, -86), Vector2(0.55, 0.35))
	# Fence chain along SE axis, chain offset (80,40), left of path.
	for k in 3:
		_prop(world, FENCE, Vector2(150 + 80 * k, 500 + 40 * k), Vector2(-60, -84), Vector2(0.5, 0.3))
	_prop(world, LAMP, Vector2(735, 520), Vector2(-32, -132), Vector2(0.35, 0.25))
	_prop(world, SHRUB, Vector2(210, 390), Vector2(-56, -76), Vector2(0.5, 0.3))
	_prop(world, SHRUB, Vector2(1080, 560), Vector2(-56, -76), Vector2(0.5, 0.3))
	_prop(world, ROCK, Vector2(1120, 420), Vector2(-46, -56), Vector2(0.45, 0.3))
	_prop(world, FLOWERS, Vector2(820, 610), Vector2(-42, -56), Vector2(0.4, 0.25))
	_prop(world, FLOWERS, Vector2(300, 640), Vector2(-42, -56), Vector2(0.4, 0.25))
	_elyra(world, Vector2(650, 575))
	_collision(world, house_foot, [Vector2(20, 80), Vector2(-160, -10), Vector2(-20, -80), Vector2(160, 10)])
	var tbody := StaticBody2D.new()
	tbody.position = tree_foot
	var tshape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = 20.0
	tshape.shape = circle
	tbody.add_child(tshape)
	world.add_child(tbody)
	var cam := Camera2D.new()
	cam.position = Vector2(640, 360)
	add_child(cam)
	cam.make_current()
	await get_tree().physics_frame
	await get_tree().physics_frame
	var space := get_world_2d().direct_space_state
	for spec in [["house", house_foot], ["tree", tree_foot], ["open", Vector2(650, 650)]]:
		var q := PhysicsPointQueryParameters2D.new()
		q.position = spec[1]
		print("COLLISION ", spec[0], " hit=", not space.intersect_point(q).is_empty())


func _build_ground() -> void:
	var g := Node2D.new()
	g.z_index = -20
	add_child(g)
	# Iso lattice: tile diamond 160x80, centres step (80,+-40).
	for i in range(-9, 10):
		for j in range(-9, 10):
			var c := Vector2(640 + (i - j) * 80, 300 + (i + j) * 40)
			if c.x < -80 or c.x > 1360 or c.y < -40 or c.y > 760:
				continue
			var tex: Texture2D = GRASS_A if (i + j) % 2 == 0 else GRASS_B
			# Path running SE from house door to bottom centre.
			if i - j == 1 and i + j >= 4:
				tex = PATH
			elif i - j == 0 and i + j >= 5:
				tex = EDGE
			# Stone courtyard in front of house.
			if abs(i + 2) <= 2 and abs(j - 1) <= 2 and i + j >= 1:
				tex = STONE
			var s := Sprite2D.new()
			s.texture = tex
			s.position = c
			s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
			g.add_child(s)


func _sprite(parent: Node, tex: Texture2D, pos: Vector2, offset: Vector2, z: int) -> void:
	var s := Sprite2D.new()
	s.texture = tex
	s.position = pos
	s.centered = false
	s.offset = offset
	s.z_index = z
	s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	parent.add_child(s)


func _house(world: Node) -> void:
	var sh := Sprite2D.new()
	sh.texture = SHADOW
	sh.position = house_foot + Vector2(12, 8)
	sh.scale = Vector2(1.5, 1.0)
	sh.z_index = -1
	sh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	world.add_child(sh)
	var node := Node2D.new()
	node.position = house_foot
	world.add_child(node)
	_sprite(node, HOUSE_BASE, Vector2.ZERO, Vector2(-185, -258), 0)
	_sprite(node, DOOR, Vector2(72, 54), Vector2(-29, -110), 1)
	_sprite(node, WINDOW, Vector2(-119, -24), Vector2(-42, -68), 1)
	_sprite(node, WINDOW, Vector2(-39, 16), Vector2(-42, -68), 1)
	_sprite(node, HOUSE_ROOF, Vector2.ZERO, Vector2(-185, -258), 2)
	_sprite(node, BANNER, Vector2(171, -96), Vector2(-38, -12), 3)


func _prop(parent: Node, tex: Texture2D, foot: Vector2, offset: Vector2, shadow_scale: Vector2) -> void:
	var sh := Sprite2D.new()
	sh.texture = SHADOW
	sh.position = foot + Vector2(8, 5)
	sh.scale = shadow_scale
	sh.z_index = -1
	sh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	parent.add_child(sh)
	var node := Node2D.new()
	node.position = foot
	parent.add_child(node)
	_sprite(node, tex, Vector2.ZERO, offset, 0)


func _elyra(parent: Node, foot: Vector2) -> void:
	var sh := Sprite2D.new()
	sh.texture = SHADOW
	sh.position = foot + Vector2(4, 4)
	sh.scale = Vector2(0.32, 0.22)
	sh.z_index = -1
	sh.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	parent.add_child(sh)
	var node := Node2D.new()
	node.position = foot
	parent.add_child(node)
	_sprite(node, ELYRA, Vector2.ZERO, Vector2(-64, -148), 0)
	_sprite(node, SHARDS, Vector2.ZERO, Vector2(-64, -148), 1)


func _collision(parent: Node, pos: Vector2, poly: Array) -> void:
	var body := StaticBody2D.new()
	body.position = pos
	var shape := CollisionPolygon2D.new()
	shape.polygon = PackedVector2Array(poly)
	body.add_child(shape)
	parent.add_child(body)
