class_name CorruptedRemnant
extends CharacterBody2D
## Corrupted battlefield remnant — normal enemy and (is_boss) the first-area
## boss. Corruption is purple/black and is NOT an element; it stays visually
## distinct from Elyra's white crystals / red gems.
##
## Telegraph fairness contract (canon caps):
## - DRAWN SHAPE = STRIKE SHAPE, literally: one PackedVector2Array is built
##   per attack, handed to a Polygon2D/Line2D for drawing, and the strike
##   tests the target foot point against that same polygon
##   (Geometry2D.is_point_in_polygon). No radius fudge, no hidden reach.
## - Windup floor 0.45 s: every windup is maxf(MIN_WINDUP_TIME, ...);
##   boss phase 3 sits exactly on the floor, never below it.
## - At most 3 simultaneous telegraphs: enforced by Main's token pool
##   (telegraph_coordinator). Without a coordinator (standalone scene) a
##   remnant may always telegraph. At most 6 live enemies: Main's roster.
## - The enemy is stationary during windup and the shape direction is
##   locked at telegraph start, so what is drawn cannot drift.
##
## Boss phases at 66% / 33% HP: phase 2 adds a sector sweep, phase 3 adds
## a corruption fissure line, faster chase and windup on the 0.45 s floor.
## Crossing a threshold cancels any live telegraph (token released) and
## forces a roar recovery, so a phase change never steals a dodge window.
##
## Origin is the foot line; collision is a foot box (36x16, boss 56x22),
## sorting is by foot-Y via Main's y-sorted world container.

signal health_changed(current: float, maximum: float)
signal died
signal telegraph_started(radius: float)
signal strike_landed
signal phase_changed(phase: int)

enum State { CHASE, WINDUP, RECOVERY, DEAD }
enum AttackKind { CIRCLE, SECTOR, FISSURE }

const MAX_HP := 80.0 ## Normal remnant HP (autotest contract).
const BOSS_MAX_HP := 420.0
const CHASE_SPEED := 98.0
const AGGRO_RANGE := 460.0
const ATTACK_TRIGGER_RANGE := 104.0
const TELEGRAPH_RADIUS := 88.0 ## Circle slam radius (drawn = strike).
const SECTOR_RADIUS := 150.0
const SECTOR_HALF_ANGLE := 0.62 ## radians (~35.5 deg each side)
const FISSURE_LENGTH := 230.0
const FISSURE_HALF_WIDTH := 34.0
const MIN_WINDUP_TIME := 0.45 ## Hard floor, canon.
const WINDUP_TIME := 0.65
const RECOVERY_TIME := 0.95
const STRIKE_DAMAGE := 16.0
const PHASE2_THRESHOLD := 0.66
const PHASE3_THRESHOLD := 0.33
const SPRITE_CANDIDATES: Array[String] = [
	"res://assets/characters/enemy_remnant_front_idle.png",
	"res://assets/corrupted_remnant.png",
	"res://assets/enemies/corrupted_remnant.png",
	"res://assets/enemy.png",
]
const BOSS_SPRITE_CANDIDATES: Array[String] = [
	"res://assets/props/prop_boss_remnant_large.png",
	"res://assets/characters/enemy_remnant_front_idle.png",
]

var is_boss := false
var display_name := "Corrupted Remnant"
var max_hp := MAX_HP
var hp := MAX_HP
var phase := 1
var state: State = State.CHASE
var target: Node2D = null ## Elyra, set by Main.
var bounds := Rect2(40.0, 40.0, 3320.0, 1420.0) ## Safety clamp only; borders are diegetic.
var home_position := Vector2.ZERO
var aggro_range := AGGRO_RANGE
## Main, when set: try_acquire_telegraph(enemy) -> bool / release_telegraph(enemy).
var telegraph_coordinator: Node = null

var _state_left := 0.0
var _flash_left := 0.0
var _pulse := 0.0
var _sprite: Texture2D = null
var _attack_index := 0
var _current_kind: AttackKind = AttackKind.CIRCLE
var _current_shape := PackedVector2Array() ## Local-space, drawn AND struck.
var _windup_total := WINDUP_TIME
var _holds_telegraph_token := false
var _telegraph_fill: Polygon2D
var _telegraph_outline: Line2D
var _telegraph_progress: Line2D


func _ready() -> void:
	y_sort_enabled = true
	if is_boss:
		max_hp = BOSS_MAX_HP
		aggro_range = 560.0
	hp = max_hp
	# Foot-box collision only (never sprite bounds).
	var shape := CollisionShape2D.new()
	var rect := RectangleShape2D.new()
	rect.size = Vector2(56.0, 22.0) if is_boss else Vector2(36.0, 16.0)
	shape.shape = rect
	shape.position = Vector2(0.0, -rect.size.y * 0.5 + 4.0)
	add_child(shape)
	# Telegraph drawn under all y-sorted actors (z -1 relative) but above
	# the ground (Main draws ground first, z 0 parent canvas).
	_telegraph_fill = Polygon2D.new()
	_telegraph_fill.z_index = -1
	_telegraph_fill.color = Color(0.85, 0.1, 0.2, 0.2)
	_telegraph_fill.visible = false
	add_child(_telegraph_fill)
	_telegraph_outline = Line2D.new()
	_telegraph_outline.z_index = -1
	_telegraph_outline.width = 3.0
	_telegraph_outline.default_color = Color(1.0, 0.25, 0.3, 0.95)
	_telegraph_outline.visible = false
	add_child(_telegraph_outline)
	_telegraph_progress = Line2D.new()
	_telegraph_progress.z_index = -1
	_telegraph_progress.width = 2.0
	_telegraph_progress.default_color = Color(1.0, 0.6, 0.3, 0.85)
	_telegraph_progress.visible = false
	add_child(_telegraph_progress)
	var candidates := BOSS_SPRITE_CANDIDATES if is_boss else SPRITE_CANDIDATES
	for path: String in candidates:
		if ResourceLoader.exists(path):
			_sprite = load(path) as Texture2D
			break


func _physics_process(delta: float) -> void:
	_flash_left = maxf(0.0, _flash_left - delta)
	if state == State.DEAD or target == null:
		velocity = Vector2.ZERO
		return
	var to_target := target.global_position - global_position
	var distance := to_target.length()
	match state:
		State.CHASE:
			if distance <= _trigger_range():
				# Token pool may refuse (3 already live): keep chasing /
				# circling at trigger range instead of stacking a 4th.
				if not start_telegraph():
					velocity = to_target.normalized().rotated(PI * 0.5) * CHASE_SPEED * 0.45
				else:
					velocity = Vector2.ZERO
			elif distance <= aggro_range:
				velocity = to_target.normalized() * _chase_speed()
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
	if state == State.WINDUP and _windup_total > 0.0:
		var progress := clampf(1.0 - _state_left / _windup_total, 0.0, 1.0)
		_telegraph_fill.color = Color(0.85, 0.1, 0.2, 0.16 + 0.24 * progress)
		# Progress ring = the strike shape scaled toward the origin; it
		# reaches the outline exactly when the strike lands.
		_telegraph_progress.scale = Vector2.ONE * maxf(progress, 0.001)
	queue_redraw()


# --- Telegraph / strike -----------------------------------------------------

## Begin the telegraphed attack. Returns false if the simultaneous-
## telegraph cap refuses a token. Public so the autotest can force it.
func start_telegraph() -> bool:
	if state == State.DEAD or state == State.WINDUP:
		return state == State.WINDUP
	if telegraph_coordinator != null and not _holds_telegraph_token:
		if not bool(telegraph_coordinator.call("try_acquire_telegraph", self)):
			return false
		_holds_telegraph_token = true
	_current_kind = _next_attack_kind()
	var direction := Vector2.RIGHT
	if target != null:
		var to_target := target.global_position - global_position
		if to_target.length() > 1.0:
			direction = to_target.normalized()
	_current_shape = _make_attack_shape(_current_kind, direction)
	_windup_total = windup_time()
	_state_left = _windup_total
	state = State.WINDUP
	_show_telegraph(_current_shape)
	telegraph_started.emit(TELEGRAPH_RADIUS)
	return true


func _strike() -> void:
	_hide_telegraph()
	_release_token()
	state = State.RECOVERY
	_state_left = RECOVERY_TIME * (0.8 if is_boss and phase == 3 else 1.0)
	if target != null and _shape_contains(target.global_position):
		if target.has_method("take_damage") \
				and bool(target.call("take_damage", strike_damage())):
			strike_landed.emit()


## The one shape definition: drawn polygon == strike polygon.
func _make_attack_shape(kind: AttackKind, direction: Vector2) -> PackedVector2Array:
	var points := PackedVector2Array()
	match kind:
		AttackKind.CIRCLE:
			for i in 48:
				var angle := TAU * float(i) / 48.0
				points.append(Vector2(cos(angle), sin(angle)) * TELEGRAPH_RADIUS)
		AttackKind.SECTOR:
			points.append(Vector2.ZERO)
			var base := direction.angle()
			for i in 25:
				var angle := base - SECTOR_HALF_ANGLE \
					+ 2.0 * SECTOR_HALF_ANGLE * float(i) / 24.0
				points.append(Vector2.from_angle(angle) * SECTOR_RADIUS)
		AttackKind.FISSURE:
			var side := direction.rotated(PI * 0.5) * FISSURE_HALF_WIDTH
			var tip := direction * FISSURE_LENGTH
			points.append(-side)
			points.append(tip - side * 0.4)
			points.append(tip + direction * 26.0) ## Pointed tip, drawn too.
			points.append(tip + side * 0.4)
			points.append(side)
	return points


func _shape_contains(world_point: Vector2) -> bool:
	if _current_shape.size() < 3:
		return false
	return Geometry2D.is_point_in_polygon(world_point - global_position, _current_shape)


func _show_telegraph(shape: PackedVector2Array) -> void:
	_telegraph_fill.polygon = shape
	var closed := PackedVector2Array(shape)
	closed.append(shape[0])
	_telegraph_outline.points = closed
	_telegraph_progress.points = closed
	_telegraph_progress.scale = Vector2.ONE * 0.001
	_telegraph_fill.visible = true
	_telegraph_outline.visible = true
	_telegraph_progress.visible = true


func _hide_telegraph() -> void:
	_telegraph_fill.visible = false
	_telegraph_outline.visible = false
	_telegraph_progress.visible = false


func _release_token() -> void:
	if _holds_telegraph_token and telegraph_coordinator != null:
		telegraph_coordinator.call("release_telegraph", self)
	_holds_telegraph_token = false


func _next_attack_kind() -> AttackKind:
	if not is_boss:
		return AttackKind.CIRCLE
	var kinds: Array[AttackKind] = [AttackKind.CIRCLE]
	if phase >= 2:
		kinds.append(AttackKind.SECTOR)
	if phase >= 3:
		kinds.append(AttackKind.FISSURE)
	var kind := kinds[_attack_index % kinds.size()]
	_attack_index += 1
	return kind


func _trigger_range() -> float:
	# Boss sector/fissure reach further, so it may start them from further.
	if is_boss and phase >= 2:
		return 150.0
	return ATTACK_TRIGGER_RANGE


func _chase_speed() -> float:
	if is_boss:
		return [86.0, 104.0, 122.0][phase - 1]
	return CHASE_SPEED


## Windup for the current phase, never below the 0.45 s floor.
func windup_time() -> float:
	var raw := WINDUP_TIME
	if is_boss:
		raw = [0.65, 0.55, 0.45][phase - 1]
	return maxf(MIN_WINDUP_TIME, raw)


func strike_damage() -> float:
	if is_boss:
		return [18.0, 22.0, 26.0][phase - 1]
	return STRIKE_DAMAGE


# --- Damage / phases / lifecycle -------------------------------------------

func take_damage(amount: float) -> bool:
	if state == State.DEAD:
		return false
	hp = maxf(0.0, hp - amount)
	_flash_left = 0.18
	health_changed.emit(hp, max_hp)
	if hp <= 0.0:
		_hide_telegraph()
		_release_token()
		state = State.DEAD
		velocity = Vector2.ZERO
		died.emit()
		return true
	if is_boss:
		_check_phase()
	return true


func _check_phase() -> void:
	var fraction := hp / max_hp
	var new_phase := 1
	if fraction <= PHASE3_THRESHOLD:
		new_phase = 3
	elif fraction <= PHASE2_THRESHOLD:
		new_phase = 2
	if new_phase <= phase:
		return
	phase = new_phase
	# Phase change cancels a live telegraph and grants a roar window.
	_hide_telegraph()
	_release_token()
	state = State.RECOVERY
	_state_left = 0.9
	phase_changed.emit(phase)


## Hold in recovery for `seconds` (autotest / cutscene hook).
func hold_recovery(seconds: float) -> void:
	_hide_telegraph()
	_release_token()
	state = State.RECOVERY
	_state_left = seconds


func revive(at: Vector2) -> void:
	position = at
	home_position = at
	hp = max_hp
	phase = 1
	_attack_index = 0
	state = State.CHASE
	_state_left = 0.0
	_hide_telegraph()
	_release_token()
	visible = true
	health_changed.emit(hp, max_hp)
	reset_physics_interpolation()


func hp_fraction() -> float:
	return hp / max_hp if max_hp > 0.0 else 0.0


# --- Drawing ----------------------------------------------------------------

func _draw() -> void:
	if state == State.DEAD:
		_draw_ellipse(Vector2.ZERO, 30.0, 12.0, Color(0.3, 0.08, 0.45, 0.7))
		return
	var body_h := 152.0 if is_boss else 92.0
	_draw_ellipse(Vector2(0.0, 2.0), 34.0 if is_boss else 24.0, 11.0,
		Color(0.0, 0.0, 0.0, 0.4))
	if _sprite != null:
		var tex_size := _sprite.get_size()
		var draw_size := tex_size * (body_h / maxf(tex_size.y, 1.0))
		var tint := Color(2.0, 2.0, 2.0) if _flash_left > 0.0 else Color.WHITE
		if is_boss and phase == 3 and _flash_left <= 0.0:
			tint = Color(1.15, 0.85, 1.25) ## Corruption saturation in phase 3.
		draw_texture_rect(_sprite,
			Rect2(Vector2(-draw_size.x * 0.5, -draw_size.y), draw_size), false, tint)
	else:
		_draw_placeholder_body(body_h)
	if is_boss and phase >= 2:
		# Extra corruption crystal growths mark the phase on the body.
		var corruption := Color(0.55, 0.18, 0.9)
		for i in phase * 2:
			var x := -30.0 + float(i) * 15.0
			var h := 22.0 + 8.0 * sin(_pulse + float(i))
			draw_colored_polygon(PackedVector2Array([
				Vector2(x - 5.0, -body_h + 18.0), Vector2(x + 5.0, -body_h + 18.0),
				Vector2(x, -body_h + 18.0 - h),
			]), corruption)
	# HP bar (+ phase pips for the boss).
	if hp < max_hp or is_boss:
		var w := 110.0 if is_boss else 56.0
		var bar_y := -body_h - 16.0
		draw_rect(Rect2(-w * 0.5, bar_y, w, 8.0), Color(0.05, 0.02, 0.08, 0.85))
		draw_rect(Rect2(-w * 0.5, bar_y, w * hp_fraction(), 8.0),
			Color(0.65, 0.25, 1.0))
		if is_boss:
			for threshold: float in [PHASE2_THRESHOLD, PHASE3_THRESHOLD]:
				var tx := -w * 0.5 + w * threshold
				draw_line(Vector2(tx, bar_y - 2.0), Vector2(tx, bar_y + 10.0),
					Color(1.0, 0.85, 0.4), 2.0)
			var font := ThemeDB.fallback_font
			var label := "%s — phase %d" % [display_name, phase]
			var label_size := font.get_string_size(label, HORIZONTAL_ALIGNMENT_LEFT, -1.0, 16)
			draw_string(font, Vector2(-label_size.x * 0.5, bar_y - 8.0), label,
				HORIZONTAL_ALIGNMENT_LEFT, -1.0, 16, Color(0.9, 0.8, 1.0))


func _draw_placeholder_body(body_h: float) -> void:
	var sway := sin(_pulse) * 2.0
	var flash := _flash_left > 0.0
	var plate := Color(0.9, 0.9, 1.0) if flash else Color(0.16, 0.14, 0.22)
	var corruption := Color(0.5, 0.16, 0.85)
	var half_w := body_h * 0.26
	draw_colored_polygon(PackedVector2Array([
		Vector2(-half_w, 0.0), Vector2(half_w, 0.0),
		Vector2(half_w * 0.7 + sway, -body_h * 0.72),
		Vector2(-half_w * 0.7 + sway, -body_h * 0.72),
	]), plate)
	for i in 5:
		var x := -half_w * 0.75 + float(i) * half_w * 0.38 + sway
		var h := 16.0 + 10.0 * sin(float(i) * 2.1 + _pulse * 0.4)
		draw_colored_polygon(PackedVector2Array([
			Vector2(x - 4.0, -body_h * 0.68), Vector2(x + 4.0, -body_h * 0.68),
			Vector2(x, -body_h * 0.68 - h),
		]), corruption)
	draw_circle(Vector2(sway, -body_h * 0.82), body_h * 0.14, plate)
	var eye := Color(1.0, 0.3, 0.35) if state == State.WINDUP else Color(0.85, 0.4, 1.0)
	draw_line(Vector2(sway - 7.0, -body_h * 0.82), Vector2(sway + 7.0, -body_h * 0.82),
		eye, 3.5)
	draw_circle(Vector2(sway, -body_h * 0.45),
		5.0 + sin(_pulse * 2.0) * 1.2, corruption)


func _draw_ellipse(centre: Vector2, radius_x: float, radius_y: float, color: Color) -> void:
	var points := PackedVector2Array()
	for i in 28:
		var angle := TAU * float(i) / 28.0
		points.append(centre + Vector2(cos(angle) * radius_x, sin(angle) * radius_y))
	draw_colored_polygon(points, color)
