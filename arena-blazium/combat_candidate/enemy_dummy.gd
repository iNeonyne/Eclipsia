extends Node2D
## Enemy dummy candidate: RED telegraph (ellipse ring + wedge + centre line),
## windup/active/recovery/cooldown state machine, attack-token gated.
## A-114 ruled 2026-12-29 (one crystal blade; see elyra_blade/). Numbers
## are starting defaults to tune. advance(delta) is deterministic for
## tests and consumes delta remainder across state transitions (cycle 2
## fix); _physics_process forwards to it and polls live Area2D overlaps.

signal state_changed(state: StringName)
signal attack_started(swing_id: int)
signal hit_landed(target_id: StringName, amount: float)

enum State { IDLE, WINDUP, ACTIVE, RECOVERY, COOLDOWN }

const Telegraph := preload("res://combat_candidate/telegraph_geometry.gd")
const Areas := preload("res://combat_candidate/combat_areas.gd")
const DamageDataScript := preload("res://combat_candidate/damage_data.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")
const FrameData := preload("res://combat_candidate/frame_data.gd")
const Steering := preload("res://combat_candidate/context_steering.gd")


# Timing from single frame-data table (enemy_swipe row).
var windup_seconds: float = float(FrameData.row(&"enemy_swipe")["startup_s"])
var track_fraction: float = 0.5  # aim tracks target first half, then commits
var active_seconds: float = float(FrameData.row(&"enemy_swipe")["active_s"])
var recovery_seconds: float = float(FrameData.row(&"enemy_swipe")["recovery_s"])
var cooldown_seconds: float = float(FrameData.row(&"enemy_swipe")["cooldown_s"])
var move_speed: float = 120.0
var attack_range: float = 140.0
var aggro_range: float = 280.0
var neighbour_positions: Array = [] ## injected by encounter for separation
var velocity: Vector2 = Vector2.ZERO
static var _seed_counter: int = 0
var steering_seed: int = 0
var damage_amount: float = 12.0
var wedge_length: float = 150.0
var wedge_half_angle_deg: float = 35.0
var ring_radius_x: float = 56.0
var enemy_id: StringName = &"dummy_1"

var state: int = State.IDLE
var aim_angle: float = 0.0
var target_position: Vector2 = Vector2.RIGHT * 120.0
var token_pool = null  # attack_token_pool.gd instance, injected by encounter
var clock: float = 0.0
## Own health (enemy i-frames 0.0 or blade combo hits 2-3 are eaten).
## Integrator may inject a pre-set-up component before _ready.
var health = null

var _state_left: float = 0.0
var _swing_id: int = 0
var _hit_target_ids: Dictionary = {}
var _hitbox: Area2D = null
var _hurtbox: Area2D = null


func _init() -> void:
	_seed_counter += 1
	steering_seed = _seed_counter


func _ready() -> void:
	if health == null:
		health = HealthScript.new()
		health.name = "HealthComponent"
		health.setup(100.0, 0.0)
		add_child(health)
	if _hitbox == null:
		_hitbox = Areas.make_enemy_hitbox(
			Telegraph.wedge_points(wedge_length, wedge_half_angle_deg))
		add_child(_hitbox)
		_hitbox.area_entered.connect(_on_hitbox_area_entered)
	if _hurtbox == null:
		_hurtbox = Areas.make_enemy_hurtbox(28.0)
		_hurtbox.position = Vector2(0, -20)
		add_child(_hurtbox)
	Areas.tag_hurtbox(_hurtbox, enemy_id, health)


func state_name() -> StringName:
	return [&"idle", &"windup", &"active", &"recovery", &"cooldown"][state]


func windup_progress() -> float:
	if state != State.WINDUP:
		return 1.0 if state == State.ACTIVE else 0.0
	return clampf(1.0 - _state_left / windup_seconds, 0.0, 1.0)


func is_hitbox_live() -> bool:
	return state == State.ACTIVE


## Ask the token pool; only the holder may start a windup.
func try_start_attack() -> bool:
	if state != State.IDLE or not visible:
		return false
	if global_position.distance_to(target_position) > attack_range:
		return false  # approach first; never whiff from aggro range
	if token_pool != null and not token_pool.request(enemy_id, clock):
		return false
	_swing_id += 1
	_hit_target_ids.clear()
	_enter(State.WINDUP, windup_seconds)
	attack_started.emit(_swing_id)
	return true


func _steer_move(delta: float) -> void:
	# Hold position windup/active/recovery so RED shape == harm area.
	if state == State.WINDUP or state == State.ACTIVE or state == State.RECOVERY:
		velocity = Vector2.ZERO
		return
	var to_target := target_position - global_position
	var dist := to_target.length()
	var desired := Vector2.ZERO
	if not visible:
		velocity = Vector2.ZERO
		return
	if state == State.IDLE and dist > attack_range and dist <= aggro_range:
		desired = to_target
	elif state == State.COOLDOWN and dist < attack_range * 1.3:
		desired = -to_target  # yield slot after attacking, anti-stunlock
	if desired == Vector2.ZERO and not neighbour_positions.is_empty():
		for other in neighbour_positions:
			if global_position.distance_to(other) < Steering.SEPARATION_RADIUS:
				desired = global_position - (other as Vector2)
				if desired == Vector2.ZERO:
					desired = Vector2.RIGHT
				break
	if desired == Vector2.ZERO:
		velocity = Vector2.ZERO
		return
	var heading := Steering.steer(global_position, desired, neighbour_positions, [], Steering.SEPARATION_RADIUS, steering_seed)
	velocity = heading * move_speed
	position += velocity * delta


func advance(delta: float) -> void:
	_steer_move(maxf(delta, 0.0))
	# Consume the FULL delta across transitions (cycle 1 dropped the
	# remainder: advance(0.66) left a full 0.18 active window, and a
	# hitch could stretch every phase). Clock advances in step so the
	# token release timestamp is the real transition time.
	var left := maxf(delta, 0.0)
	var guard := 0
	while left > 0.0 and guard < 16:
		guard += 1
		if state == State.IDLE:
			clock += left
			left = 0.0
			break
		var step := minf(left, _state_left)
		if state == State.WINDUP:
			# Aim tracks only while this step still ends inside the
			# track window, so a large delta crossing the commit point
			# cannot bend the aim late (cycle-1 semantics, kept).
			if _state_left - step > windup_seconds * (1.0 - track_fraction):
				aim_angle = (target_position - global_position).angle()
				if _hitbox != null:
					_hitbox.rotation = aim_angle
		clock += step
		_state_left -= step
		left -= step
		if _state_left <= 0.000001:
			match state:
				State.WINDUP:
					_enter(State.ACTIVE, active_seconds)
				State.ACTIVE:
					_enter(State.RECOVERY, recovery_seconds)
				State.RECOVERY:
					if token_pool != null:
						token_pool.release(enemy_id, clock)
					_enter(State.COOLDOWN, cooldown_seconds)
				State.COOLDOWN:
					_enter(State.IDLE, 0.0)


func _enter(next: int, duration: float) -> void:
	state = next
	_state_left = duration
	if _hitbox != null:
		Areas.set_hitbox_active(_hitbox, next == State.ACTIVE)
		_hitbox.rotation = aim_angle
	state_changed.emit(state_name())
	queue_redraw()


## Hit resolution: only during ACTIVE, once per target per swing.
## physics_confirmed=true when a live Area2D overlap already proved the
## hurtbox circle intersects the wedge polygon (centre-point test would
## miss edge overlaps); otherwise the telegraph wedge test decides.
## Cycle 2 fix: a swing is consumed ONLY by applied damage — i-frames
## or a missing health component no longer eat the hit for the swing.
func try_hit(target_id: StringName, target_global_pos: Vector2, target_health,
		physics_confirmed: bool = false) -> bool:
	if state != State.ACTIVE or _hit_target_ids.has(target_id):
		return false
	if not physics_confirmed:
		var local := (target_global_pos - global_position).rotated(-aim_angle)
		if not Telegraph.contains_point(local, wedge_length,
				wedge_half_angle_deg):
			return false
	if target_health == null:
		return false
	var data = DamageDataScript.make(damage_amount, enemy_id, _swing_id,
		Vector2.from_angle(aim_angle) * 220.0)
	if not target_health.take_damage(data):
		return false
	_hit_target_ids[target_id] = true
	hit_landed.emit(target_id, damage_amount)
	return true


func _on_hitbox_area_entered(area: Area2D) -> void:
	try_hit(Areas.hurtbox_target_id(area), area.global_position,
		Areas.hurtbox_health(area), true)


## Poll overlaps while ACTIVE: covers targets already inside when the
## hitbox switched on and retries after i-frames expire mid-window
## (area_entered alone fires only once per entry).
func _poll_hitbox_overlaps() -> void:
	if state != State.ACTIVE or _hitbox == null or not _hitbox.monitoring:
		return
	for area in _hitbox.get_overlapping_areas():
		_on_hitbox_area_entered(area)


func _physics_process(delta: float) -> void:
	advance(delta)
	_poll_hitbox_overlaps()
	queue_redraw()


func _draw() -> void:
	# Dummy body: plain grey, no red anywhere except the telegraph itself.
	draw_circle(Vector2(0, -34), 26.0, Color(0.45, 0.45, 0.5))
	draw_circle(Vector2(0, -34), 26.0, Color(0.2, 0.2, 0.24), false, 3.0)
	if state != State.WINDUP and state != State.ACTIVE:
		return
	# Shape 1: RED ellipse ring on the ground around the attacker.
	var ring := Telegraph.ellipse_ring_points(ring_radius_x)
	ring.append(ring[0])
	draw_polyline(ring, Telegraph.RED, 4.0, true)
	# Shape 2: RED wedge = exact damage volume; fill reaches full on hit frame.
	var wedge := Telegraph.wedge_points(wedge_length, wedge_half_angle_deg)
	var fill := Telegraph.wedge_fill_points(
		wedge_length, wedge_half_angle_deg, windup_progress())
	draw_set_transform(Vector2.ZERO, aim_angle, Vector2.ONE)
	draw_colored_polygon(fill, Telegraph.RED_FILL)
	var outline := wedge.duplicate()
	outline.append(wedge[0])
	draw_polyline(outline, Telegraph.RED, 3.0, true)
	# Shape 3: thick centre line so direction reads without colour.
	draw_line(Vector2.ZERO, Vector2(wedge_length, 0), Telegraph.RED, 5.0, true)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
