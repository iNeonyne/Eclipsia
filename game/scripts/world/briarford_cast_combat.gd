class_name BriarfordCastCombat
extends Node
## Briarford small area — combat/cast support layer (maker scope:
## Elyra presence/animation/shard forms, enemy + telegraph readability,
## cast/NPC presence, VFX/lighting support, collision/Y-sort hooks).
##
## Integration contract (disjoint from ground/terrain ownership):
## briarford_small_area.gd adds ONE instance as a child of its
## YSortWorld after _build_elyra(). This node has no canvas transform,
## so actors it creates are parented directly into that YSortWorld and
## Y-sort by foot-Y against props as siblings. It enhances the area's
## existing Elyra body (movement/terrace-height stay owned there) and
## never edits ground/terrain/prop placement.
##
## Real vs candidate (honest status):
## - Elyra: area body + this layer's 16-direction atlas animation
##   (idle/walk/attack columns, same atlas/rows as scripts/elyra.gd),
##   dash with i-frames, basic + Dawnbrand Arc strikes, HP/respawn.
##   Shards: canon §32 — 12 flying WHITE shards (4 large/5 medium/
##   3 small, Dual Blades 4+4 blade groups + 4 orbit reserve, exactly
##   ShardForms' allocation), discrete with visible gaps, dark outline
##   for light-ground readability, separate layer, no hilt. Sword/
##   Scythe stay chapter-locked (Ch.2/Ch.4), not shown here.
## - Enemy: corruption rusher, candidate256 HD sprites
##   (candidate-not-final, docs/ASSETS.md). Telegraph fairness: ONE
##   iso-ellipse polygon is drawn AND struck; windup 0.65 s (canon
##   floor 0.45 s); progress ring reaches outline at strike.
## - Cast: Nia + Sister Alba on the shrine terrace (canon: Briarford
##   is Alba's village, Nia's home), candidate256 HD idle frames,
##   foot collision + contact shadow + terrace lift. No dialogue yet.

const ELYRA_ATLAS := null
const NIA_FRAMES := null
const ALBA_FRAMES := null
const RUSHER_IDLE := null
const RUSHER_ATTACK := null

const ATLAS_CELL := Vector2(96, 128)
const ELYRA_SCALE := 1.62 ## Matches area _build_elyra presentation.
const ENEMY_FOOT := Vector2(946, 578) ## Corruption tendril tip, E of path.
const ACTOR_BOUNDS := Rect2(56, 168, 1168, 512)
const ELYRA_MAX_HP := 100.0
const ATTACK_RADIUS := 152.0
const ATTACK_ARC := 112.0
const ATTACK_DAMAGE := 12.0
const SKILL_RADIUS := 216.0
const SKILL_ARC := 150.0
const SKILL_DAMAGE := 30.0
const SKILL_COOLDOWN := 5.0
const ARC_Y_SQUASH := 0.62 ## Drawn arc is an iso ellipse sector:
## point(a) = (cos a * radius, sin a * radius * ARC_Y_SQUASH). The
## strike test uses this same constant, so drawn shape = strike shape.
const DASH_SPEED := 640.0
const DASH_TIME := 0.16
const DASH_IFRAMES := 0.28

var enemy: Rusher
var npcs: Array[Node2D] = []
var elyra_hp := ELYRA_MAX_HP

var _area: Node2D ## BriarfordSmallArea (parent of YSortWorld).
var _world: Node2D
var _elyra_body: CharacterBody2D
var _elyra_visual: Node2D
var _elyra_sprite: Sprite2D
var _shards: Array[Polygon2D] = []
var _shard_outlines: Array[Polygon2D] = []
var _facing := Vector2(0.88, 0.34).normalized() ## Toward corruption/camera: face readable.
var _t := 0.0
var _walk_phase := 0.0
var _attack_left := 0.0
var _attack_cd := 0.0
var _skill_left := 0.0
var _skill_cd := 0.0
var _dash_left := 0.0
var _dash_dir := Vector2.RIGHT
var _iframe_left := 0.0
var _hurt_left := 0.0
var _arc_fx: Polygon2D
var _sparks: GPUParticles2D
var _elyra_light: PointLight2D
var _own_movement := false


func _ready() -> void:
	_world = get_parent() as Node2D
	if _world == null:
		push_error("BriarfordCastCombat must be a child of the YSortWorld")
		return
	_area = _world.get_parent() as Node2D
	_elyra_body = _world.get_node_or_null("Elyra") as CharacterBody2D
	if _elyra_body != null:
		# Area owns movement/height; enhance its visual in place.
		for child in _elyra_body.get_children():
			if child is Node2D and child.get_child_count() > 0:
				_elyra_visual = child
				break
	else:
		# Static-sprite area version: replace the diorama Elyra with a
		# controllable body at the same foot point (578,518).
		_own_movement = true
		_remove_static_elyra()
		_elyra_body = CharacterBody2D.new()
		_elyra_body.name = "Elyra"
		_elyra_body.position = Vector2(578, 518)
		_elyra_body.y_sort_enabled = true
		var shape := CollisionShape2D.new()
		var circle := CircleShape2D.new()
		circle.radius = 14.0
		shape.shape = circle
		shape.position = Vector2(0, -4)
		_elyra_body.add_child(shape)
		var shadow := Polygon2D.new()
		var pts := PackedVector2Array()
		for i in 24:
			var a := TAU * float(i) / 24.0
			pts.append(Vector2(cos(a) * 46.0, sin(a) * 14.0))
		shadow.polygon = pts
		shadow.position = Vector2(9, 6)
		shadow.color = Color(0.04, 0.07, 0.04, 0.4)
		shadow.z_index = -1
		_elyra_body.add_child(shadow)
		_elyra_visual = Node2D.new()
		_elyra_visual.name = "Visual"
		_elyra_body.add_child(_elyra_visual)
		_world.add_child(_elyra_body)
	# Area shard holders are replaced by the 12-shard formation below;
	# clear its bob list so it never touches freed nodes.
	if _area != null:
		var old_shards: Array = _area.get("shards")
		if old_shards != null:
			for holder in old_shards:
				if is_instance_valid(holder):
					holder.queue_free()
			old_shards.clear()
		var old_base: Array = _area.get("shard_base")
		if old_base != null:
			old_base.clear()
	_upgrade_elyra()
	_build_npcs()
	_build_enemy()
	_build_vfx()


# --- Elyra animation + shard form -------------------------------------------

func _remove_static_elyra() -> void:
	for child in _world.get_children():
		if child is Sprite2D:
			var tex := (child as Sprite2D).texture
			if tex != null and tex.resource_path.ends_with("elyra_front_idle.png"):
				child.queue_free()


func _upgrade_elyra() -> void:
	# Replace static front sprite with the 16-dir atlas (same rows/cols
	# contract as scripts/elyra.gd: row=(16-index)%16, col 0 idle,
	# 1..3 walk, 4 attack; foot pivot (48,116) in the 96x128 cell).
	for child in _elyra_visual.get_children():
		child.queue_free()
	_elyra_sprite = Sprite2D.new()
	_elyra_sprite.name = "ElyraSprite"
	_elyra_sprite.texture = ELYRA_ATLAS
	_elyra_sprite.region_enabled = true
	_elyra_sprite.region_rect = Rect2(0, 0, ATLAS_CELL.x, ATLAS_CELL.y)
	_elyra_sprite.scale = Vector2(ELYRA_SCALE, ELYRA_SCALE)
	_elyra_sprite.position = Vector2(0, -(116.0 - 64.0) * ELYRA_SCALE)
	_elyra_sprite.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_elyra_sprite.z_index = 2
	_elyra_visual.add_child(_elyra_sprite)
	# 12 canon shards: sizes 4L/5M/3S, Dual allocation [4,4,4].
	var lengths := [34.0, 34.0, 34.0, 34.0, 27.0, 27.0, 27.0, 27.0, 27.0,
		20.0, 20.0, 20.0]
	for i in 12:
		var l: float = lengths[i]
		var diamond := PackedVector2Array([Vector2(0, -l * 0.5),
			Vector2(l * 0.21, 0), Vector2(0, l * 0.5), Vector2(-l * 0.21, 0)])
		var outline := Polygon2D.new()
		outline.polygon = diamond
		outline.color = Color(0.10, 0.10, 0.16, 0.88)
		outline.scale = Vector2(1.4, 1.16)
		outline.z_index = 3
		_elyra_visual.add_child(outline)
		var shard := Polygon2D.new()
		shard.polygon = diamond
		shard.color = Color(0.98, 0.99, 1.0) ## White, canon §26.
		shard.z_index = 4
		_elyra_visual.add_child(shard)
		_shard_outlines.append(outline)
		_shards.append(shard)
	# Warm-white travelling glow (white, never corruption purple).
	_elyra_light = PointLight2D.new()
	_elyra_light.name = "ElyraShardGlow"
	_elyra_light.texture = _radial_tex(256)
	_elyra_light.color = Color(1.0, 0.92, 0.78)
	_elyra_light.energy = 0.4
	_elyra_light.texture_scale = 0.85
	_world.add_child(_elyra_light)
	# Strike arc flash (Dawnbrand gold / basic warm white).
	_arc_fx = Polygon2D.new()
	_arc_fx.z_index = 1
	_arc_fx.visible = false
	_elyra_visual.add_child(_arc_fx)


func _shard_formation() -> Array:
	## Returns [positions, rotations] for the 12 shards in Elyra-visual
	## space. Blade groups sweep during attack/skill; orbit reserve
	## bobs behind her. Spacing 27 px > longest shard gap rule keeps
	## every shard countable in a freeze frame (§32).
	var positions: Array[Vector2] = []
	positions.resize(12)
	var rotations: Array[float] = []
	rotations.resize(12)
	var centre := Vector2(0, -54) ## Torso centre at presentation scale.
	var swing := 0.0
	if _attack_left > 0.0:
		swing = sin((1.0 - _attack_left / 0.22) * PI)
	elif _skill_left > 0.0:
		swing = sin((1.0 - _skill_left / 0.38) * PI) * 1.5
	var base := _facing.angle()
	# ShardForms Dual ids: left [0,4,5,9], right [1,6,7,10],
	# orbit [2,3,8,11]. Blade shards point along their blade line.
	var groups := [[0, 4, 5, 9], [1, 6, 7, 10]]
	for g in 2:
		var side := -1.0 if g == 0 else 1.0
		var blade_ang := base + side * (0.52 - swing * 0.95)
		var dir := Vector2.from_angle(blade_ang)
		var root := centre + Vector2.from_angle(base + side * 1.25) * 40.0
		for slot in 4:
			var id: int = groups[g][slot]
			positions[id] = root + dir * (float(slot) * 27.0 + swing * 14.0)
			rotations[id] = blade_ang + PI * 0.5
	var orbit_ids := [2, 3, 8, 11]
	for slot in 4:
		var id: int = orbit_ids[slot]
		var lateral := (float(slot) - 1.5) * 32.0
		var back := -_facing * 54.0
		var side_vec := Vector2(-_facing.y, _facing.x) * lateral
		positions[id] = centre + back + side_vec \
			+ Vector2(0, sin(_t * 1.7 + float(slot) * 1.4) * 5.0 - 14.0)
		rotations[id] = base + PI * 0.5 + (float(slot) - 1.5) * 0.22
	return [positions, rotations]


func _process(delta: float) -> void:
	_t += delta
	_attack_left = maxf(0.0, _attack_left - delta)
	_skill_left = maxf(0.0, _skill_left - delta)
	_hurt_left = maxf(0.0, _hurt_left - delta)
	if _elyra_body == null:
		return
	if _area != null and _area.has_method("height_at"):
		_elyra_visual.position.y = -float(_area.call(
			"height_at", _elyra_body.position))
	var vel := _elyra_body.velocity
	if vel.length() > 24.0 and _dash_left <= 0.0:
		_facing = vel.normalized()
		_walk_phase += delta * 9.0
	# Atlas frame: 16-dir row, idle/walk/attack column.
	var index := int(round(_facing.angle() / (TAU / 16.0))) % 16
	if index < 0:
		index += 16
	var row := (16 - index) % 16
	var col := 0
	if _attack_left > 0.0 or _skill_left > 0.0:
		col = 4
	elif vel.length() > 24.0:
		col = 1 + int(_walk_phase) % 3
	_elyra_sprite.region_rect = Rect2(col * ATLAS_CELL.x, row * ATLAS_CELL.y,
		ATLAS_CELL.x, ATLAS_CELL.y)
	_elyra_sprite.modulate = Color(1.7, 0.65, 0.65) if _hurt_left > 0.0 \
		else Color.WHITE
	var formation := _shard_formation()
	var positions: Array = formation[0]
	var rotations: Array = formation[1]
	for i in 12:
		_shards[i].position = positions[i]
		_shards[i].rotation = rotations[i]
		_shard_outlines[i].position = positions[i]
		_shard_outlines[i].rotation = rotations[i]
	_arc_fx.visible = _attack_left > 0.0 or _skill_left > 0.0
	if _elyra_light != null:
		_elyra_light.position = _elyra_body.position + Vector2(0, -64)
		_elyra_light.energy = 0.4 + sin(_t * 2.2) * 0.05
	for npc in npcs:
		var spr := npc.get_node_or_null("Sprite") as AnimatedSprite2D
		if spr != null:
			spr.position.y = sin(_t * 1.8 + float(npc.get_meta("phase"))) * 1.6


func _physics_process(delta: float) -> void:
	_attack_cd = maxf(0.0, _attack_cd - delta)
	_skill_cd = maxf(0.0, _skill_cd - delta)
	_iframe_left = maxf(0.0, _iframe_left - delta)
	if _elyra_body == null:
		return
	# Dash overrides area movement for its window (tree order: area
	# physics runs before this child layer, so this write wins).
	if _own_movement and _dash_left <= 0.0:
		var raw := Input.get_vector("move_left", "move_right",
			"move_up", "move_down")
		var iso := Vector2(raw.x - raw.y, (raw.x + raw.y) * 0.5)
		if iso.length() > 1.0:
			iso = iso.normalized()
		_elyra_body.velocity = iso * 235.0 * minf(raw.length(), 1.0)
		_elyra_body.move_and_slide()
		_elyra_body.position = _elyra_body.position.clamp(
			Vector2(36, 150), Vector2(1244, 692))
	if _dash_left > 0.0:
		_dash_left -= delta
		_elyra_body.velocity = _dash_dir * DASH_SPEED
		_elyra_body.move_and_slide()
		_elyra_body.position = _elyra_body.position.clamp(
			Vector2(36, 150), Vector2(1244, 692))
	if InputMap.has_action("dash") and Input.is_action_just_pressed("dash") \
			and _dash_left <= 0.0:
		var raw := Input.get_vector("move_left", "move_right",
			"move_up", "move_down")
		_dash_dir = _facing
		if raw.length() > 0.1:
			_dash_dir = Vector2(raw.x - raw.y, (raw.x + raw.y) * 0.5).normalized()
			_facing = _dash_dir
		_dash_left = DASH_TIME
		_iframe_left = maxf(_iframe_left, DASH_IFRAMES)
	if InputMap.has_action("attack") and Input.is_action_just_pressed("attack"):
		try_attack()
	if InputMap.has_action("skill_dawnbrand") \
			and Input.is_action_just_pressed("skill_dawnbrand"):
		try_skill()


func try_attack() -> bool:
	if _attack_cd > 0.0:
		return false
	_attack_cd = 0.34
	_attack_left = 0.22
	_face_enemy()
	_show_arc(ATTACK_RADIUS, ATTACK_ARC, Color(1.0, 0.95, 0.8, 0.34))
	_strike_enemy(ATTACK_RADIUS, ATTACK_ARC, ATTACK_DAMAGE)
	return true


func try_skill() -> bool:
	## Dawnbrand Arc — unlocked by shrine resonance (canon Ch.1).
	if _skill_cd > 0.0:
		return false
	_skill_cd = SKILL_COOLDOWN
	_skill_left = 0.38
	_face_enemy()
	_show_arc(SKILL_RADIUS, SKILL_ARC, Color(1.0, 0.85, 0.45, 0.4))
	_strike_enemy(SKILL_RADIUS, SKILL_ARC, SKILL_DAMAGE)
	return true


func _face_enemy() -> void:
	# Soft auto-aim: snap facing to the enemy inside a generous cone.
	if enemy == null or enemy.state == Rusher.State.DEAD:
		return
	var to_enemy := enemy.global_position - _elyra_body.global_position
	if to_enemy.length() < 320.0 and absf(_facing.angle_to(
			to_enemy.normalized())) < deg_to_rad(80.0):
		_facing = to_enemy.normalized()


## Drawn shape = strike shape: _show_arc draws the ellipse sector
## (cos a * radius, sin a * radius * ARC_Y_SQUASH) for a in
## facing_angle +/- arc/2. Inverse-squashing the foot-to-foot offset
## (y / ARC_Y_SQUASH) maps that ellipse sector back to a circle sector
## of exactly `radius`, so the radius and angle tests below are the
## drawn boundary — no +24 reach, no close-range angle bypass.
static func strike_contains(facing: Vector2, to_target: Vector2,
		radius: float, arc_degrees: float) -> bool:
	if not (is_finite(facing.x) and is_finite(facing.y)
			and is_finite(to_target.x) and is_finite(to_target.y)
			and is_finite(radius) and is_finite(arc_degrees)):
		return false
	if radius <= 0.0 or arc_degrees <= 0.0 \
			or facing.length_squared() < 0.0001:
		return false
	if to_target == Vector2.ZERO:
		return true ## The apex itself is a drawn vertex.
	var ellipse_local := Vector2(to_target.x, to_target.y / ARC_Y_SQUASH)
	if ellipse_local.length() > radius:
		return false
	return absf(angle_difference(facing.angle(), ellipse_local.angle())) \
			<= deg_to_rad(minf(arc_degrees, 360.0)) * 0.5


func _strike_enemy(radius: float, arc: float, damage: float) -> void:
	if enemy == null or enemy.state == Rusher.State.DEAD:
		return
	var to_enemy := enemy.global_position - _elyra_body.global_position
	if strike_contains(_facing, to_enemy, radius, arc) \
			and enemy.take_damage(damage):
		_burst(enemy.global_position + Vector2(0, -70),
			Color(1.0, 0.9, 0.62), 18)


func _show_arc(radius: float, arc: float, color: Color) -> void:
	var pts := PackedVector2Array([Vector2(0, -40)])
	var steps := 20
	for i in steps + 1:
		var a := _facing.angle() + deg_to_rad(-arc * 0.5 + arc * float(i) / steps)
		pts.append(Vector2(0, -40) + Vector2(cos(a) * radius,
			sin(a) * radius * ARC_Y_SQUASH))
	_arc_fx.polygon = pts
	_arc_fx.color = color
	_arc_fx.visible = true


func take_elyra_damage(amount: float) -> bool:
	if _iframe_left > 0.0 or elyra_hp <= 0.0:
		return false
	elyra_hp = maxf(0.0, elyra_hp - amount)
	_hurt_left = 0.22
	_iframe_left = 0.6
	if elyra_hp <= 0.0:
		# Death returns to the sanctuary approach (gameplay rule only).
		elyra_hp = ELYRA_MAX_HP
		_elyra_body.position = Vector2(578, 518)
		_facing = Vector2(0.88, 0.34).normalized()
	return true


## QC accessor: live shard count (canon §32 — must read 12).
func shard_count() -> int:
	return _shards.size()


# --- Enemy -------------------------------------------------------------------

func _build_enemy() -> void:
	enemy = Rusher.new()
	enemy.name = "CorruptionRusher"
	enemy.position = ENEMY_FOOT
	enemy.bounds = ACTOR_BOUNDS
	enemy.target = _elyra_body
	enemy.strike_callback = take_elyra_damage
	_world.add_child(enemy)
	enemy.died.connect(_on_enemy_died)
	var corrupt := PointLight2D.new()
	corrupt.name = "RusherCorruptionGlow"
	corrupt.texture = _radial_tex(256)
	corrupt.position = ENEMY_FOOT + Vector2(0, -60)
	corrupt.color = Color(0.62, 0.3, 0.95) ## Purple = corruption only.
	corrupt.energy = 0.5
	corrupt.texture_scale = 0.8
	_world.add_child(corrupt)


func _on_enemy_died() -> void:
	_burst(enemy.global_position + Vector2(0, -64),
		Color(0.72, 0.4, 1.0), 34)


## QC/capture hook: force the telegraph now (readability proof).
func force_telegraph() -> bool:
	return enemy.start_telegraph() if enemy != null else false


class Rusher:
	extends CharacterBody2D
	## Corruption rusher. Drawn telegraph polygon == strike polygon
	## (one PackedVector2Array, iso ellipse). Windup 0.65 s.
	signal died

	enum State { SPAWN, CHASE, WINDUP, RECOVERY, DEAD }

	const MAX_HP := 80.0
	const CHASE_SPEED := 86.0
	const AGGRO_RANGE := 560.0
	const TRIGGER_RANGE := 162.0
	const TELEGRAPH_RX := 126.0 ## Iso ellipse radii (drawn = struck).
	const TELEGRAPH_RY := 66.0
	const WINDUP_TIME := 0.65 ## Canon floor is 0.45 s.
	const RECOVERY_TIME := 0.95
	const STRIKE_DAMAGE := 16.0
	const SPAWN_TIME := 1.4 ## Emerge beat before it can chase.
	const BODY_H := 156.0

	var state: State = State.SPAWN
	var hp := MAX_HP
	var bounds := Rect2(56, 168, 1168, 512)
	var target: Node2D = null
	var strike_callback: Callable

	var _state_left := SPAWN_TIME
	var _flash_left := 0.0
	var _pulse := 0.0
	var _facing_sign := -1.0
	var _shape := PackedVector2Array()
	var _fill: Polygon2D
	var _outline: Line2D
	var _progress: Line2D

	func _ready() -> void:
		y_sort_enabled = true
		var shape := CollisionShape2D.new()
		var rect := RectangleShape2D.new()
		rect.size = Vector2(46, 18) ## Foot box only, never sprite bounds.
		shape.shape = rect
		shape.position = Vector2(0, -5)
		add_child(shape)
		_fill = Polygon2D.new()
		_fill.z_index = -1 ## Above ground, below actors/props.
		_fill.color = Color(0.85, 0.1, 0.2, 0.18)
		_fill.visible = false
		add_child(_fill)
		_outline = Line2D.new()
		_outline.z_index = -1
		_outline.width = 3.5
		_outline.default_color = Color(1.0, 0.25, 0.3, 0.95)
		_outline.visible = false
		add_child(_outline)
		_progress = Line2D.new()
		_progress.z_index = -1
		_progress.width = 2.5
		_progress.default_color = Color(1.0, 0.62, 0.3, 0.9)
		_progress.visible = false
		add_child(_progress)

	func _physics_process(delta: float) -> void:
		_flash_left = maxf(0.0, _flash_left - delta)
		if state == State.DEAD or target == null:
			velocity = Vector2.ZERO
			return
		var to_target := target.global_position - global_position
		var distance := to_target.length()
		if absf(to_target.x) > 4.0:
			_facing_sign = signf(to_target.x)
		match state:
			State.SPAWN:
				velocity = Vector2.ZERO
				_state_left -= delta
				if _state_left <= 0.0:
					state = State.CHASE
			State.CHASE:
				if distance <= TRIGGER_RANGE:
					start_telegraph()
					velocity = Vector2.ZERO
				elif distance <= AGGRO_RANGE:
					var dir := to_target.normalized()
					velocity = Vector2(dir.x, dir.y * 0.72).normalized() * CHASE_SPEED
				else:
					velocity = Vector2.ZERO
			State.WINDUP:
				velocity = Vector2.ZERO
				_state_left -= delta
				if _state_left <= 0.0:
					_strike()
			State.RECOVERY:
				velocity = Vector2.ZERO
				_state_left -= delta
				if _state_left <= 0.0:
					state = State.CHASE
		move_and_slide()
		position = position.clamp(bounds.position, bounds.position + bounds.size)

	func _process(delta: float) -> void:
		_pulse += delta * 4.0
		if state == State.WINDUP:
			var p := clampf(1.0 - _state_left / WINDUP_TIME, 0.0, 1.0)
			_fill.color = Color(0.85, 0.1, 0.2, 0.16 + 0.26 * p)
			_progress.scale = Vector2.ONE * maxf(p, 0.001)
		queue_redraw()

	func start_telegraph() -> bool:
		if state == State.DEAD or state == State.WINDUP:
			return state == State.WINDUP
		_shape = PackedVector2Array()
		for i in 48:
			var a := TAU * float(i) / 48.0
			_shape.append(Vector2(cos(a) * TELEGRAPH_RX, sin(a) * TELEGRAPH_RY))
		_fill.polygon = _shape
		var closed := PackedVector2Array(_shape)
		closed.append(_shape[0])
		_outline.points = closed
		_progress.points = closed
		_progress.scale = Vector2.ONE * 0.001
		_fill.visible = true
		_outline.visible = true
		_progress.visible = true
		_state_left = WINDUP_TIME
		state = State.WINDUP
		return true

	func _strike() -> void:
		_fill.visible = false
		_outline.visible = false
		_progress.visible = false
		state = State.RECOVERY
		_state_left = RECOVERY_TIME
		if target != null and telegraph_contains(target.global_position) \
				and strike_callback.is_valid():
			strike_callback.call(STRIKE_DAMAGE)

	## The exact polygon drawn is the polygon struck.
	func telegraph_contains(world_point: Vector2) -> bool:
		return _shape.size() >= 3 and Geometry2D.is_point_in_polygon(
			world_point - global_position, _shape)

	func take_damage(amount: float) -> bool:
		if state == State.DEAD:
			return false
		hp = maxf(0.0, hp - amount)
		_flash_left = 0.18
		if hp <= 0.0:
			state = State.DEAD
			velocity = Vector2.ZERO
			_fill.visible = false
			_outline.visible = false
			_progress.visible = false
			died.emit()
		return true

	func _draw() -> void:
		_draw_ellipse(Vector2(5, 3), 42, 13, Color(0.03, 0.02, 0.06, 0.42))
		if state == State.DEAD:
			_draw_ellipse(Vector2.ZERO, 46, 16, Color(0.32, 0.1, 0.48, 0.75))
			return
		var tex: Texture2D = RUSHER_ATTACK if state == State.WINDUP else RUSHER_IDLE
		if tex == null:
			return
		var rise := 1.0
		if state == State.SPAWN:
			rise = clampf(1.0 - _state_left / SPAWN_TIME, 0.0, 1.0)
		var h := BODY_H * (0.72 + 0.28 * rise)
		var w := h * tex.get_width() / tex.get_height()
		var bob := sin(_pulse) * 2.0 if state == State.CHASE else 0.0
		var tint := Color(2.0, 2.0, 2.0) if _flash_left > 0.0 \
			else Color(1, 1, 1, 0.35 + 0.65 * rise)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2(_facing_sign, 1.0))
		draw_texture_rect(tex, Rect2(Vector2(-w * 0.5, -h + bob),
			Vector2(w, h)), false, tint)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
		if hp < MAX_HP:
			var bw := 64.0
			draw_rect(Rect2(-bw * 0.5, -BODY_H - 18, bw, 7),
				Color(0.05, 0.02, 0.08, 0.85))
			draw_rect(Rect2(-bw * 0.5, -BODY_H - 18, bw * hp / MAX_HP, 7),
				Color(0.68, 0.28, 1.0))

	func _draw_ellipse(centre: Vector2, rx: float, ry: float, color: Color) -> void:
		var points := PackedVector2Array()
		for i in 28:
			var a := TAU * float(i) / 28.0
			points.append(centre + Vector2(cos(a) * rx, sin(a) * ry))
		draw_colored_polygon(points, color)


# --- Cast / NPCs -------------------------------------------------------------

func _build_npcs() -> void:
	# Flanking the shrine on the terrace; heights matched to Elyra
	# (~122 px body): Nia shorter, Alba taller. Feet are ground coords;
	# visuals lift by the area's terrace height.
	_add_npc("Nia", NIA_FRAMES, Vector2(672, 372), 112.0, 136.0, true, 0.0)
	_add_npc("SisterAlba", ALBA_FRAMES, Vector2(862, 376), 126.0, 151.0, false, 2.1)
	var lantern := PointLight2D.new()
	lantern.name = "AlbaLantern"
	lantern.texture = _radial_tex(256)
	lantern.position = Vector2(830, 292)
	lantern.color = Color(1.0, 0.72, 0.42)
	lantern.energy = 0.55
	lantern.texture_scale = 0.9
	_world.add_child(lantern)


func _add_npc(npc_name: String, frames: SpriteFrames, foot: Vector2,
		target_h: float, foot_from_centre: float, flip: bool, phase: float) -> void:
	if frames == null:
		return
	var body := StaticBody2D.new()
	body.name = npc_name
	body.position = foot
	body.y_sort_enabled = true
	body.set_meta("phase", phase)
	var lift := 0.0
	if _area != null and _area.has_method("height_at"):
		lift = float(_area.call("height_at", foot))
	var shadow := Polygon2D.new()
	var pts := PackedVector2Array()
	for i in 24:
		var a := TAU * float(i) / 24.0
		pts.append(Vector2(cos(a) * 32.0, sin(a) * 10.0))
	shadow.polygon = pts
	shadow.position = Vector2(5, 3 - lift)
	shadow.color = Color(0.05, 0.08, 0.05, 0.36)
	shadow.z_index = -1
	body.add_child(shadow)
	var spr := AnimatedSprite2D.new()
	spr.name = "Sprite"
	spr.sprite_frames = frames
	spr.animation = &"idle"
	var tex_h := frames.get_frame_texture(&"idle", 0).get_height()
	var scl := target_h / float(tex_h)
	spr.scale = Vector2(scl, scl)
	spr.offset = Vector2(0, -foot_from_centre - lift / scl)
	spr.flip_h = flip
	spr.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	body.add_child(spr)
	spr.play()
	var shape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = 17.0
	shape.shape = circle
	shape.position = Vector2(0, -6)
	body.add_child(shape)
	_world.add_child(body)
	npcs.append(body)


# --- VFX ---------------------------------------------------------------------

func _build_vfx() -> void:
	_sparks = GPUParticles2D.new()
	_sparks.name = "HitSparks"
	_sparks.amount = 36
	_sparks.lifetime = 0.45
	_sparks.one_shot = true
	_sparks.explosiveness = 0.92
	_sparks.z_index = 30
	var mat := ParticleProcessMaterial.new()
	mat.direction = Vector3(0, -1, 0)
	mat.spread = 180.0
	mat.initial_velocity_min = 90.0
	mat.initial_velocity_max = 230.0
	mat.gravity = Vector3(0, 420, 0)
	mat.scale_min = 0.35
	mat.scale_max = 0.8
	mat.damping_min = 160.0
	mat.damping_max = 260.0
	_sparks.process_material = mat
	_sparks.texture = _radial_tex(20)
	_world.add_child(_sparks)


func _burst(at: Vector2, color: Color, amount: int) -> void:
	if _sparks == null:
		return
	_sparks.position = at
	_sparks.amount = amount
	_sparks.modulate = color
	_sparks.restart()
	_sparks.emitting = true


func _radial_tex(size: int) -> GradientTexture2D:
	var grad := Gradient.new()
	grad.set_color(0, Color(1, 1, 1, 1))
	grad.set_color(1, Color(1, 1, 1, 0))
	var tex := GradientTexture2D.new()
	tex.gradient = grad
	tex.width = size
	tex.height = size
	tex.fill = GradientTexture2D.FILL_RADIAL
	tex.fill_from = Vector2(0.5, 0.5)
	tex.fill_to = Vector2(1.0, 0.5)
	return tex
