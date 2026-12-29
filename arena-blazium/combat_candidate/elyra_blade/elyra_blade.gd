extends Node2D
## Elyra crystal blade candidate (Lane B2, resume cycle 1). A-114 RULED
## 2026-12-29: ONE crystal blade in Chapter 1; shards appear on attack
## only (idle/walk: NO blade, NO shards, no floating crystals); shards
## assemble -> swing arc hitbox live -> shards disperse on recovery.
## Dual/Sword/Scythe are disabled data stubs in blade_data.gd; there is
## no form switching and no ultimate in Chapter 1. Blade VFX is violet/
## cyan, never red (red = enemy telegraph only, Lane B).
##
## Damage goes out only as Lane B DamageData into HealthComponent
## .take_damage (read, not edited). NOTE: enemy health must be set up
## with i-frames 0.0 (setup(hp, 0.0)) or combo hits 2-3 land inside the
## default 0.60 s i-frames and are eaten. Player i-frames stay 0.60.
## advance(delta) is deterministic for headless tests; _physics_process
## forwards to it. Candidate: device/user verdict NOT RUN, QC owed.

signal state_changed(state: StringName)
signal attack_started(combo_index: int, swing_id: int)
signal hit_landed(target_id: StringName, amount: float, hitstop: float)
signal combo_dropped
signal cooldown_started(duration: float)
signal cooldown_finished

enum State { IDLE, ASSEMBLE, SWING, RECOVERY, COOLDOWN }

const BladeData := preload("res://combat_candidate/elyra_blade/blade_data.gd")
const DamageDataScript := preload("res://combat_candidate/damage_data.gd")
const CooldownScript := preload("res://combat_candidate/cooldown_tracker.gd")
const Areas := preload("res://combat_candidate/combat_areas.gd")

var state: int = State.IDLE
var chapter: int = 1
var current_form: StringName = BladeData.FORM_CRYSTAL_BLADE
var facing_angle: float = 0.0  # set by movement code; locked per swing
var aim_angle: float = 0.0
var combo_index: int = 0  # next/current combo step, 0..2
var clock: float = 0.0

var _state_left: float = 0.0
var _state_total: float = 0.0
var _swing_id: int = 0
var _hit_target_ids: Dictionary = {}
var _buffered: bool = false
var _combo_window_left: float = 0.0
var _cooldowns = CooldownScript.new()
var _hitbox: Area2D = null


func _ready() -> void:
	if _hitbox == null:
		_hitbox = make_blade_hitbox()
		add_child(_hitbox)
		_hitbox.area_entered.connect(_on_hitbox_area_entered)


func state_name() -> StringName:
	return [&"idle", &"assemble", &"swing", &"recovery", &"cooldown"][state]


## THE A-114 invariant: shards exist only while attacking.
func shards_visible() -> bool:
	return state in [State.ASSEMBLE, State.SWING, State.RECOVERY]


## The formed blade exists only during the swing itself.
func blade_visible() -> bool:
	return state == State.SWING


func is_hitbox_live() -> bool:
	return state == State.SWING


func cooldown_remaining() -> float:
	return _cooldowns.remaining(&"elyra_blade")


## Movement lock: rooted while shards assemble/swing, slow in recovery.
func move_speed_factor() -> float:
	match state:
		State.ASSEMBLE, State.SWING:
			return 0.0
		State.RECOVERY:
			return 0.4
		_:
			return 1.0


func _step() -> Dictionary:
	return BladeData.combo_step(combo_index)


## 0..1 progress through the current state (for shard/blade animation).
func state_progress() -> float:
	if _state_total <= 0.0:
		return 0.0
	return clampf(1.0 - _state_left / _state_total, 0.0, 1.0)


## Shard opacity: fade in assembling, full in swing, fade out dispersing.
func shard_alpha() -> float:
	match state:
		State.ASSEMBLE:
			return state_progress()
		State.SWING:
			return 1.0
		State.RECOVERY:
			return 1.0 - state_progress()
		_:
			return 0.0


## Pure shard layout (local space, facing +X). t: 0 = scattered ring
## around Elyra, 1 = assembled along the blade spine. Deterministic so
## tests and the diagram use exactly what _draw uses.
static func shard_positions(t: float) -> PackedVector2Array:
	var pts := PackedVector2Array()
	var eased := t * t * (3.0 - 2.0 * t)  # smoothstep
	for i in BladeData.SHARD_COUNT:
		var frac := float(i) / float(BladeData.SHARD_COUNT - 1)
		var ring_angle := TAU * frac + 0.6
		var scattered := Vector2(cos(ring_angle) * 52.0,
				sin(ring_angle) * 52.0 * BladeData.ELLIPSE_SQUASH - 30.0)
		var spine := Vector2(28.0 + frac * 82.0, -34.0 + frac * 6.0)
		pts.append(scattered.lerp(spine, eased))
	return pts


## Current shard positions for this state, or empty when shards must not
## exist (idle/walk/cooldown). Empty is the A-114 guarantee, not a fade.
func current_shard_positions() -> PackedVector2Array:
	match state:
		State.ASSEMBLE:
			return shard_positions(state_progress())
		State.SWING:
			return shard_positions(1.0)
		State.RECOVERY:
			return shard_positions(1.0 - state_progress())
		_:
			return PackedVector2Array()


## Swing arc polygon (local, facing +X), ground-squashed like Lane B.
static func arc_points(length: float, half_angle_deg: float,
		segments: int = 24) -> PackedVector2Array:
	var pts := PackedVector2Array()
	pts.append(Vector2.ZERO)
	var half := deg_to_rad(half_angle_deg)
	for i in segments + 1:
		var a := lerpf(-half, half, float(i) / float(segments))
		pts.append(Vector2(cos(a), sin(a) * BladeData.ELLIPSE_SQUASH) * length)
	return pts


static func arc_contains(local_point: Vector2, length: float,
		half_angle_deg: float) -> bool:
	var p := Vector2(local_point.x, local_point.y / BladeData.ELLIPSE_SQUASH)
	if p.length() > length or p.length() < 0.001:
		return p.length() <= length
	return absf(angle_difference(0.0, p.angle())) <= deg_to_rad(half_angle_deg)


static func make_blade_hitbox() -> Area2D:
	var area := Area2D.new()
	area.name = "ElyraBladeHitbox"
	area.collision_layer = BladeData.PLAYER_HITBOX_LAYER
	area.collision_mask = BladeData.ENEMY_HURTBOX_LAYER
	area.monitoring = false
	area.monitorable = false
	var shape := CollisionPolygon2D.new()
	shape.name = "ArcShape"
	shape.polygon = arc_points(120.0, 50.0)
	shape.disabled = true
	area.add_child(shape)
	return area


## Chapter 1: always refused. Later forms are disabled stubs (blade_data).
func try_switch_form(form: StringName) -> bool:
	if not BladeData.is_form_enabled(form, chapter):
		return false
	current_form = form
	return true


## Attack press (touch button / key / pad all funnel here). Buffers a
## press late in swing/recovery so the combo chains without frame-perfect
## tapping; refused outright during finisher cooldown.
func try_attack() -> bool:
	var accepted := false
	if state == State.IDLE and _cooldowns.is_ready(&"elyra_blade"):
		_start_step()
		accepted = true
	elif combo_index < BladeData.COMBO.size() - 1 and (
			state == State.RECOVERY
			# Buffer only near the chain point, not the whole swing.
			or (state == State.SWING
				and _state_left <= BladeData.INPUT_BUFFER_SECONDS)):
		_buffered = true
		accepted = true
	return accepted


func _start_step() -> void:
	_swing_id += 1
	_hit_target_ids.clear()
	_buffered = false
	_combo_window_left = 0.0
	aim_angle = facing_angle  # commit: no steering mid-swing
	_enter(State.ASSEMBLE, float(_step()["assemble"]))
	attack_started.emit(combo_index, _swing_id)


func advance(delta: float) -> void:
	# Consume the FULL delta across transitions (cycle 2 fix). Cycle 1
	# ticked the cooldown tracker up-front and dropped the remainder
	# when a step ended in IDLE, so one big advance() past the finisher
	# left state=idle with cooldown_remaining still 0.45 (attack refused
	# after cooldown_finished), and combo-window time after recovery
	# was never spent. Now every sub-step ticks exactly the timers that
	# are running during it.
	var left := maxf(delta, 0.0)
	var guard := 0
	while left > 0.0 and guard < 32:
		guard += 1
		if state == State.IDLE:
			clock += left
			_cooldowns.advance(left)
			if _combo_window_left > 0.0:
				_combo_window_left -= left
				if _combo_window_left <= 0.0 and combo_index != 0:
					combo_index = 0
					combo_dropped.emit()
			left = 0.0
			break
		var step := minf(left, _state_left)
		clock += step
		_state_left -= step
		left -= step
		if state == State.COOLDOWN:
			_cooldowns.advance(step)
		if _state_left <= 0.000001:
			_on_state_finished()


func _on_state_finished() -> void:
	match state:
		State.ASSEMBLE:
			_enter(State.SWING, float(_step()["swing"]))
		State.SWING:
			_enter(State.RECOVERY, float(_step()["recovery"]))
		State.RECOVERY:
			_finish_step()
		State.COOLDOWN:
			_enter(State.IDLE, 0.0)
			cooldown_finished.emit()


func _finish_step() -> void:
	var was_finisher := combo_index >= BladeData.COMBO.size() - 1
	if _buffered and not was_finisher:
		combo_index += 1
		_start_step()  # shards re-assemble for the next hit
	elif was_finisher:
		combo_index = 0
		_buffered = false
		_cooldowns.start(&"elyra_blade", BladeData.FINISHER_COOLDOWN_SECONDS)
		cooldown_started.emit(BladeData.FINISHER_COOLDOWN_SECONDS)
		_enter(State.COOLDOWN, BladeData.FINISHER_COOLDOWN_SECONDS)
	else:
		# Combo stays alive briefly; shards are gone while waiting.
		combo_index += 1
		_combo_window_left = BladeData.COMBO_WINDOW_SECONDS
		_enter(State.IDLE, 0.0)


func _enter(next: int, duration: float) -> void:
	state = next
	_state_left = duration
	_state_total = duration
	if _hitbox != null:
		var live := next == State.SWING
		_hitbox.rotation = aim_angle
		var shape := _hitbox.get_node_or_null("ArcShape") as CollisionPolygon2D
		if shape != null and live:
			var polygon := arc_points(float(_step()["arc_length"]),
					float(_step()["arc_half_angle_deg"]))
			if shape.is_inside_tree():
				shape.set_deferred("polygon", polygon)
			else:
				shape.polygon = polygon
		Areas.set_hitbox_active(_hitbox, live)
	state_changed.emit(state_name())
	queue_redraw()


## Hit resolution: only during SWING, once per target per swing.
## physics_confirmed=true when a live Area2D overlap already proved the
## hurtbox circle intersects the arc polygon (centre test would miss
## edge overlaps); otherwise the arc test decides. Cycle 2 fix: a
## swing is consumed ONLY by applied damage — i-frames / missing health
## no longer eat the hit, so the overlap poll can land it later in the
## same swing once i-frames expire.
func try_hit(target_id: StringName, target_global_pos: Vector2, health,
		physics_confirmed: bool = false) -> bool:
	if state != State.SWING or _hit_target_ids.has(target_id):
		return false
	var step := _step()
	if not physics_confirmed:
		var local := (target_global_pos - global_position).rotated(-aim_angle)
		if not arc_contains(local, float(step["arc_length"]),
				float(step["arc_half_angle_deg"])):
			return false
	if health == null:
		return false
	var data = DamageDataScript.make(float(step["damage"]), &"elyra",
		_swing_id, Vector2.from_angle(aim_angle) * float(step["knockback"]))
	if not health.take_damage(data):
		return false
	_hit_target_ids[target_id] = true
	# Integrator applies hitstop/shake from this signal (game-feel);
	# candidate never touches Engine.time_scale itself.
	hit_landed.emit(target_id, float(step["damage"]), float(step["hitstop"]))
	return true


func _on_hitbox_area_entered(area: Area2D) -> void:
	try_hit(Areas.hurtbox_target_id(area), area.global_position,
		Areas.hurtbox_health(area), true)


## Poll overlaps while SWING: covers targets already inside when the
## hitbox switched on and retries after i-frames expire mid-swing.
func _poll_hitbox_overlaps() -> void:
	if state != State.SWING or _hitbox == null or not _hitbox.monitoring:
		return
	for area in _hitbox.get_overlapping_areas():
		_on_hitbox_area_entered(area)


func _physics_process(delta: float) -> void:
	advance(delta)
	_poll_hitbox_overlaps()
	queue_redraw()


## Keyboard/pad funnel. Integrator adds the "attack" action to
## project.godot InputMap (candidate must not edit it); guarded so the
## candidate runs before that. Touch goes through touch_attack_button.
func _unhandled_input(event: InputEvent) -> void:
	if InputMap.has_action(&"attack") and event.is_action_pressed(&"attack"):
		try_attack()


func _draw() -> void:
	if not shards_visible():
		return  # idle/walk/cooldown: nothing drawn. A-114.
	var alpha := shard_alpha()
	draw_set_transform(Vector2.ZERO, aim_angle, Vector2.ONE)
	if blade_visible():
		var step := _step()
		# Violet arc trail = exactly the hit volume (never red).
		draw_colored_polygon(arc_points(float(step["arc_length"]),
				float(step["arc_half_angle_deg"])), BladeData.CRYSTAL_TRAIL)
		# One crystal blade sweeping across the arc.
		var sweep := lerpf(-float(step["arc_half_angle_deg"]),
				float(step["arc_half_angle_deg"]), state_progress())
		if float(step["arc_sign"]) < 0.0:
			sweep = -sweep
		var dir := Vector2.from_angle(deg_to_rad(sweep))
		var base := dir * 24.0 + Vector2(0, -30)
		var tip := dir * float(step["arc_length"]) + Vector2(0, -30)
		var side := dir.orthogonal() * 7.0
		var core := BladeData.CRYSTAL_CORE
		draw_colored_polygon(PackedVector2Array(
				[base + side, tip, base - side]), core)
		draw_line(base, tip, BladeData.CRYSTAL_EDGE, 2.0, true)
		draw_circle(base, 5.0, BladeData.GOLD_ACCENT)
	# Shards: small violet/cyan diamonds flying in / dispersing.
	var shards := current_shard_positions()
	for i in shards.size():
		var c := BladeData.CRYSTAL_CORE if i % 2 == 0 else BladeData.CRYSTAL_EDGE
		c.a = alpha
		var p := shards[i]
		draw_colored_polygon(PackedVector2Array([
			p + Vector2(0, -8), p + Vector2(4, 0),
			p + Vector2(0, 8), p + Vector2(-4, 0)]), c)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
