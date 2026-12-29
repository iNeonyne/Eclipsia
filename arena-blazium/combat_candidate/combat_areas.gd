extends RefCounted
## Hitbox/hurtbox Area2D factories + live-physics wiring helpers.
## Layers filter physics (not groups): enemy hitbox layer 4 masks player
## hurtbox layer 8; player (blade) hitbox layer 16 masks enemy hurtbox
## layer 32. Hitboxes monitor ONLY during their active window.
## Cycle 2: hurtboxes are tagged with target_id + health_component
## metadata so a live area_entered / overlap poll can resolve damage
## with no scene-path guessing, and activation is deferred while inside
## the tree (changing physics state mid-step is unsafe; the deferred
## enable still fires area_entered for already-overlapping hurtboxes).

const ENEMY_HITBOX_LAYER := 4
const PLAYER_HURTBOX_LAYER := 8
const PLAYER_HITBOX_LAYER := 16
const ENEMY_HURTBOX_LAYER := 32
const META_TARGET_ID := &"combat_target_id"
const META_HEALTH := &"health_component"


static func make_enemy_hitbox(wedge: PackedVector2Array) -> Area2D:
	var area := Area2D.new()
	area.name = "EnemyHitbox"
	area.collision_layer = ENEMY_HITBOX_LAYER
	area.collision_mask = PLAYER_HURTBOX_LAYER
	area.monitoring = false
	area.monitorable = false
	var shape := CollisionPolygon2D.new()
	shape.name = "WedgeShape"
	shape.polygon = wedge
	shape.disabled = true
	area.add_child(shape)
	return area


static func make_player_hurtbox(radius: float) -> Area2D:
	return _make_hurtbox("PlayerHurtbox", PLAYER_HURTBOX_LAYER,
			ENEMY_HITBOX_LAYER, radius)


static func make_enemy_hurtbox(radius: float) -> Area2D:
	return _make_hurtbox("EnemyHurtbox", ENEMY_HURTBOX_LAYER,
			PLAYER_HITBOX_LAYER, radius)


static func _make_hurtbox(area_name: String, layer: int, mask: int,
		radius: float) -> Area2D:
	var area := Area2D.new()
	area.name = area_name
	area.collision_layer = layer
	area.collision_mask = mask
	area.monitoring = false  # hitbox side detects; hurtbox only monitorable
	area.monitorable = true
	var shape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = radius
	shape.shape = circle
	area.add_child(shape)
	return area


## Tag a hurtbox so live overlap resolution knows who was hit and where
## damage goes. Health is the owner's HealthComponent node/object.
static func tag_hurtbox(area: Area2D, target_id: StringName, health) -> void:
	area.set_meta(META_TARGET_ID, target_id)
	if health != null:
		area.set_meta(META_HEALTH, health)


static func hurtbox_target_id(area: Area2D) -> StringName:
	return StringName(area.get_meta(META_TARGET_ID, &""))


static func hurtbox_health(area: Area2D):
	return area.get_meta(META_HEALTH, null)


static func _shape_child(area: Area2D) -> Node:
	for child in area.get_children():
		if child is CollisionPolygon2D or child is CollisionShape2D:
			return child
	return null


## Activate/deactivate a hitbox. Inside the tree this is deferred to the
## end of the physics step (safe); outside the tree (unit tests) it
## applies immediately so flags are assertable.
static func set_hitbox_active(area: Area2D, active: bool) -> void:
	var shape := _shape_child(area)
	if area.is_inside_tree():
		area.set_deferred("monitoring", active)
		if shape != null:
			shape.set_deferred("disabled", not active)
	else:
		area.monitoring = active
		if shape != null:
			shape.disabled = not active
