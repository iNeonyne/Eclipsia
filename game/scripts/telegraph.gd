class_name Telegraph
extends Node2D
## Reusable enemy telegraph: circle / cone / line / ring.
##
## Fairness contract (canon, design-specs + vfx-deep-merge):
## - DRAWN SHAPE = STRIKE SHAPE, literally. One set of polygons is built
##   at configure() time, drawn in _draw(), and tested by
##   contains_world_point() with Geometry2D.is_point_in_polygon on those
##   same polygons. No hidden radius, no fudge factor. The bright edge
##   stroke is centred on the polygon boundary, so the strike area is
##   always inside what is drawn (fill + edge).
## - Windup floor 0.45 s: configure() clamps every duration up to
##   MIN_WINDUP_TIME. Bands: light 0.45 / standard 0.60 / heavy 0.85 /
##   signature 1.05 s. No difficulty or boss phase goes below the floor.
## - Dark red is the danger colour game-wide (red = eyes/gems/telegraph
##   only). Fill alpha is capped so overlapping telegraphs and the floor
##   stay readable; the boundary edge is drawn above the fills.
## - Fill progress encodes time: the full danger area is always shown at
##   low alpha, and a brighter fill grows over it (disc radius, cone
##   radius, line length, ring inner->outer) reaching exactly the full
##   shape on the strike tick. Edge pulses when impact is imminent.
## - Lock beat: with lock_fraction > 0 the shape may still be moved /
##   re-aimed (dotted boundary = still tracking); once progress reaches
##   lock_fraction it locks (solid boundary, `locked` signal) and can no
##   longer move, so what the player dodges is what strikes.
## - Cancellation is visible, never silent: cancel() stops the strike,
##   shows a crossed, fading shape, then finishes. A cancelled telegraph
##   can never damage (contains_* returns false from the cancel tick).
##
## Placement: put the owning TelegraphManager in the GroundDecals band
## (above floor, below y-sorted actors) or set draw_z_index to suit the
## parent. Origin is the shape anchor (centre for circle/ring, apex for
## cone, start centre for line); test targets by their foot point.
##
## Normal use is through TelegraphManager (cap + pooling). Standalone use:
## add as a child, call configure_*(), connect `struck`, and in the
## handler query contains_world_point(target.global_position).

signal started(telegraph: Telegraph)
signal locked(telegraph: Telegraph)
signal struck(telegraph: Telegraph)
signal cancelled(telegraph: Telegraph)
signal finished(telegraph: Telegraph)

enum Shape { CIRCLE, CONE, LINE, RING }
enum State { IDLE, ACTIVE, CANCELLING, DONE }

const MIN_WINDUP_TIME := 0.45 ## Hard floor, canon (27 ticks @ 60 Hz).
const WINDUP_LIGHT := 0.45
const WINDUP_STANDARD := 0.60
const WINDUP_HEAVY := 0.85
const WINDUP_SIGNATURE := 1.05 ## Boss signature only.
const PHASE2_THRESHOLD := 0.66 ## Boss phase 2 at <= 66% HP.
const PHASE3_THRESHOLD := 0.33 ## Boss phase 3 at <= 33% HP.
const BOSS_WINDUP_BY_PHASE: Array[float] = [0.65, 0.55, 0.45]
const SEGMENTS := 48 ## Arc resolution; the polygon IS the strike shape.
const EDGE_WIDTH := 3.0 ## >= 2 px boundary, canon.
const BOUNDARY_EPSILON := 1.0 ## Within the drawn edge stroke = inside.
const CANCEL_FADE_TIME := 0.18
const IMMINENT_FRACTION := 0.8 ## Edge pulse starts here.
## Tracking may occupy at most half the windup: the locked (final,
## struck) shape must be on screen for at least half the telegraph —
## >= 0.225 s even on the 0.45 s floor — or "when do I move" has no
## fair answer. configure() clamps lock_fraction to this ceiling.
const MAX_LOCK_FRACTION := 0.5
const FILL_COLOR := Color(0.45, 0.02, 0.05, 0.26) ## Dark red, alpha-capped.
const PROGRESS_COLOR := Color(0.62, 0.04, 0.07, 0.42)
const EDGE_COLOR := Color(0.88, 0.10, 0.13, 0.95)
const CANCEL_COLOR := Color(0.35, 0.10, 0.10, 0.55)

@export var reduced_flash: bool = false ## Disables the imminent edge pulse.

var shape: Shape = Shape.CIRCLE
var state: State = State.IDLE
var duration: float = WINDUP_STANDARD ## Always >= MIN_WINDUP_TIME.
var elapsed: float = 0.0
var damage: float = 0.0 ## Payload for the strike handler; not applied here.
var source: Node = null ## Attacker that owns this telegraph.
var tag: StringName = &"" ## Caller-defined attack id.
var lock_fraction: float = 0.0 ## 0 = locked from the first tick.
var token_cost: int = 1 ## Budget cost (major=2, minor=1; manager-owned).
var is_locked: bool = true

var _direction: Vector2 = Vector2.RIGHT
var _radius: float = 0.0 ## Circle/cone radius, ring outer radius.
var _inner_radius: float = 0.0 ## Ring only; safe centre inside this.
var _half_angle: float = 0.0 ## Cone only, radians.
var _length: float = 0.0 ## Line only.
var _half_width: float = 0.0 ## Line only.
var _polygons: Array[PackedVector2Array] = [] ## Local space, drawn AND struck.
var _cancel_left: float = 0.0
var _generation: int = 0 ## Bumped per configure; stale deferred finishes
## from a previous strike/cancel must never kill a reused telegraph.


func _ready() -> void:
	# Only an idle telegraph starts hidden. One configured before entering
	# the tree (manager spawned pre-ready) is already live: _ready must
	# not hide/disable it, or the drawn shape would vanish while the
	# strike clock keeps running.
	if state == State.IDLE:
		set_physics_process(false)
		visible = false


func _physics_process(delta: float) -> void:
	advance(delta)


## Advance the telegraph clock. Called from _physics_process (60 Hz sim);
## public so tests can step it deterministically without waiting.
func advance(delta: float) -> void:
	if not is_finite(delta) or delta <= 0.0:
		return ## NaN slips past <= and would wedge elapsed at NaN forever.
	match state:
		State.ACTIVE:
			elapsed += delta
			if not is_locked and progress() >= lock_fraction:
				_lock()
			if elapsed >= duration:
				elapsed = duration
				state = State.DONE
				queue_redraw()
				# Handlers query contains_* here; the node is only reset
				# (and returned to the pool) on the deferred finish. The
				# generation guard lets a handler reconfigure this node
				# immediately without the stale finish killing the new
				# telegraph.
				struck.emit(self)
				call_deferred("_finish_generation", _generation)
			else:
				queue_redraw()
		State.CANCELLING:
			_cancel_left -= delta
			if _cancel_left <= 0.0:
				_finish()
			else:
				queue_redraw()
		_:
			pass


# --- Configuration ----------------------------------------------------------
# Each configure_* returns false (and stays idle) on invalid geometry.
# Duration is clamped UP to the 0.45 s floor, never rejected or shortened.

func configure_circle(origin: Vector2, radius: float, windup: float,
		p_source: Node = null, p_damage: float = 0.0,
		p_tag: StringName = &"", p_lock_fraction: float = 0.0) -> bool:
	return _configure(Shape.CIRCLE, origin, Vector2.RIGHT, radius, 0.0, 0.0,
			0.0, 0.0, windup, p_source, p_damage, p_tag, p_lock_fraction)


func configure_cone(origin: Vector2, direction: Vector2, radius: float,
		half_angle: float, windup: float, p_source: Node = null,
		p_damage: float = 0.0, p_tag: StringName = &"",
		p_lock_fraction: float = 0.0) -> bool:
	return _configure(Shape.CONE, origin, direction, radius, 0.0, half_angle,
			0.0, 0.0, windup, p_source, p_damage, p_tag, p_lock_fraction)


func configure_line(origin: Vector2, direction: Vector2, length: float,
		half_width: float, windup: float, p_source: Node = null,
		p_damage: float = 0.0, p_tag: StringName = &"",
		p_lock_fraction: float = 0.0) -> bool:
	return _configure(Shape.LINE, origin, direction, 0.0, 0.0, 0.0,
			length, half_width, windup, p_source, p_damage, p_tag,
			p_lock_fraction)


func configure_ring(origin: Vector2, inner_radius: float,
		outer_radius: float, windup: float, p_source: Node = null,
		p_damage: float = 0.0, p_tag: StringName = &"",
		p_lock_fraction: float = 0.0) -> bool:
	return _configure(Shape.RING, origin, Vector2.RIGHT, outer_radius,
			inner_radius, 0.0, 0.0, 0.0, windup, p_source, p_damage, p_tag,
			p_lock_fraction)


func _configure(p_shape: Shape, origin: Vector2, direction: Vector2,
		radius: float, inner_radius: float, half_angle: float,
		length: float, half_width: float, windup: float, p_source: Node,
		p_damage: float, p_tag: StringName, p_lock_fraction: float) -> bool:
	if state == State.ACTIVE or state == State.CANCELLING:
		push_warning("Telegraph: configure while busy; cancel/finish first.")
		return false
	# Non-finite geometry/windup/damage can never draw or strike fairly
	# (an INF windup would hang forever, NaN comparisons slip past <=
	# checks: a NaN direction has NaN length_squared, a NaN half-angle
	# passes both bounds, and NaN damage would poison the strike handler).
	if not (is_finite(origin.x) and is_finite(origin.y)
			and is_finite(direction.x) and is_finite(direction.y)
			and is_finite(windup) and is_finite(p_lock_fraction)
			and is_finite(p_damage)):
		return false
	match p_shape:
		Shape.CIRCLE:
			if radius <= 0.0 or not is_finite(radius):
				return false
		Shape.CONE:
			if radius <= 0.0 or not is_finite(radius) \
					or direction.length_squared() < 0.0001 \
					or not is_finite(half_angle) \
					or half_angle <= 0.0 or half_angle > PI:
				return false
		Shape.LINE:
			if length <= 0.0 or half_width <= 0.0 \
					or not (is_finite(length) and is_finite(half_width)) \
					or direction.length_squared() < 0.0001:
				return false
		Shape.RING:
			if inner_radius <= 0.0 or radius <= inner_radius \
					or not (is_finite(inner_radius) and is_finite(radius)):
				return false
	shape = p_shape
	global_position = origin
	_direction = direction.normalized() if direction.length_squared() > 0.0001 \
			else Vector2.RIGHT
	_radius = radius
	_inner_radius = inner_radius
	_half_angle = half_angle
	_length = length
	_half_width = half_width
	duration = maxf(MIN_WINDUP_TIME, windup)
	elapsed = 0.0
	damage = p_damage
	source = p_source
	tag = p_tag
	lock_fraction = clampf(p_lock_fraction, 0.0, MAX_LOCK_FRACTION)
	is_locked = lock_fraction <= 0.0
	_generation += 1
	_polygons = _build_polygons(1.0)
	state = State.ACTIVE
	visible = true
	set_physics_process(true)
	queue_redraw()
	started.emit(self)
	if is_locked:
		locked.emit(self)
	return true


# --- Tracking / lock --------------------------------------------------------

## Move the anchor while still tracking. Refused once locked.
func set_origin(origin: Vector2) -> bool:
	if state != State.ACTIVE or is_locked \
			or not (is_finite(origin.x) and is_finite(origin.y)):
		return false
	global_position = origin
	return true


## Re-aim a cone/line while still tracking. Refused once locked.
func set_direction(direction: Vector2) -> bool:
	if state != State.ACTIVE or is_locked \
			or not (is_finite(direction.x) and is_finite(direction.y)) \
			or direction.length_squared() < 0.0001:
		return false
	_direction = direction.normalized()
	_polygons = _build_polygons(1.0)
	queue_redraw()
	return true


func _lock() -> void:
	is_locked = true
	queue_redraw()
	locked.emit(self)


# --- Cancellation -----------------------------------------------------------

## Visibly cancel: no strike, crossed fading shape, then `finished`.
## Used e.g. when a boss crosses the 66% / 33% phase threshold, so a
## phase change never steals a dodge window or silently drops danger.
func cancel(immediate: bool = false) -> bool:
	if state != State.ACTIVE:
		return false
	state = State.CANCELLING
	_cancel_left = 0.0 if immediate else CANCEL_FADE_TIME
	queue_redraw()
	cancelled.emit(self)
	if immediate:
		call_deferred("_finish_generation", _generation)
	return true


func _finish_generation(generation: int) -> void:
	if generation == _generation:
		_finish()


func _finish() -> void:
	if state == State.IDLE:
		return
	state = State.IDLE
	visible = false
	set_physics_process(false)
	source = null
	tag = &""
	damage = 0.0
	token_cost = 1
	elapsed = 0.0
	finished.emit(self)


# --- Queries ----------------------------------------------------------------

func is_active() -> bool:
	return state == State.ACTIVE


func progress() -> float:
	if duration <= 0.0:
		return 1.0
	return clampf(elapsed / duration, 0.0, 1.0)


func time_left() -> float:
	return maxf(0.0, duration - elapsed)


## Exact strike query: is this world-space foot point inside the drawn
## shape? Valid while ACTIVE and inside the `struck` handler. A point on
## the drawn edge stroke (within BOUNDARY_EPSILON of the boundary) counts
## as inside; nothing beyond the drawn shape ever counts.
func contains_world_point(world_point: Vector2) -> bool:
	if state != State.ACTIVE and state != State.DONE:
		return false
	return contains_local_point(to_local(world_point))


func contains_local_point(local_point: Vector2) -> bool:
	if state != State.ACTIVE and state != State.DONE:
		return false
	if not (is_finite(local_point.x) and is_finite(local_point.y)):
		return false
	for polygon: PackedVector2Array in _polygons:
		if Geometry2D.is_point_in_polygon(local_point, polygon):
			return true
		if _point_near_boundary(local_point, polygon):
			return true
	return false


## Convenience for the strike handler: test a target's foot point.
func would_hit(target: Node2D) -> bool:
	return target != null and contains_world_point(target.global_position)


## The exact polygons that are drawn and struck (local space). For tests
## and debug overlays; treat as read-only.
func strike_polygons() -> Array[PackedVector2Array]:
	return _polygons


func _point_near_boundary(point: Vector2, polygon: PackedVector2Array) -> bool:
	var count: int = polygon.size()
	for i: int in count:
		var a: Vector2 = polygon[i]
		var b: Vector2 = polygon[(i + 1) % count]
		var closest: Vector2 = Geometry2D.get_closest_point_to_segment(point, a, b)
		if point.distance_squared_to(closest) <= BOUNDARY_EPSILON * BOUNDARY_EPSILON:
			return true
	return false


# --- Canon helpers ----------------------------------------------------------

## Boss phase for an HP fraction: 2 at <= 66%, 3 at <= 33%.
static func phase_for_hp_fraction(fraction: float) -> int:
	if not is_finite(fraction):
		return 1 ## NaN/+-INF is not a phase (director parity).
	if fraction <= PHASE3_THRESHOLD:
		return 3
	if fraction <= PHASE2_THRESHOLD:
		return 2
	return 1


## Boss windup by phase (0.65 / 0.55 / 0.45), never below the floor.
static func windup_for_boss_phase(phase: int) -> float:
	var index: int = clampi(phase, 1, 3) - 1
	return maxf(MIN_WINDUP_TIME, BOSS_WINDUP_BY_PHASE[index])


# --- Geometry ---------------------------------------------------------------
# One builder for the full shape (fill_fraction 1.0, drawn + struck) and
# for the progress fill (< 1.0, drawn only), so progress can never imply
# a different danger area than the strike.

func _build_polygons(fill_fraction: float) -> Array[PackedVector2Array]:
	var polygons: Array[PackedVector2Array] = []
	var f: float = clampf(fill_fraction, 0.0, 1.0)
	match shape:
		Shape.CIRCLE:
			polygons.append(_arc_polygon(Vector2.ZERO, _radius * f, 0.0, TAU, true))
		Shape.CONE:
			var base: float = _direction.angle()
			var arc: PackedVector2Array = _arc_polygon(Vector2.ZERO,
					_radius * f, base - _half_angle, base + _half_angle, false)
			var cone := PackedVector2Array()
			cone.append(Vector2.ZERO)
			cone.append_array(arc)
			polygons.append(cone)
		Shape.LINE:
			var side: Vector2 = _direction.rotated(PI * 0.5) * _half_width
			var tip: Vector2 = _direction * (_length * f)
			polygons.append(PackedVector2Array([-side, tip - side, tip + side, side]))
		Shape.RING:
			# Annulus tiled by trapezoid quads: their union is exactly the
			# drawn ring, with a genuinely safe centre (the hole).
			var outer: float = lerpf(_inner_radius, _radius, f)
			for i: int in SEGMENTS:
				var a0: float = TAU * float(i) / float(SEGMENTS)
				var a1: float = TAU * float(i + 1) / float(SEGMENTS)
				polygons.append(PackedVector2Array([
					Vector2.from_angle(a0) * _inner_radius,
					Vector2.from_angle(a0) * outer,
					Vector2.from_angle(a1) * outer,
					Vector2.from_angle(a1) * _inner_radius,
				]))
	return polygons


func _arc_polygon(centre: Vector2, radius: float, from_angle: float,
		to_angle: float, full_circle: bool) -> PackedVector2Array:
	var points := PackedVector2Array()
	var steps: int = SEGMENTS if full_circle else maxi(2,
			int(ceil(SEGMENTS * (to_angle - from_angle) / TAU)))
	var last: int = steps if not full_circle else steps - 1
	for i: int in last + 1:
		var angle: float = lerpf(from_angle, to_angle, float(i) / float(steps))
		points.append(centre + Vector2.from_angle(angle) * radius)
	return points


# --- Drawing ----------------------------------------------------------------

func _draw() -> void:
	if state == State.IDLE or _polygons.is_empty():
		return
	if state == State.CANCELLING:
		var fade: float = clampf(_cancel_left / CANCEL_FADE_TIME, 0.0, 1.0) \
				if CANCEL_FADE_TIME > 0.0 else 0.0
		var color: Color = CANCEL_COLOR
		color.a *= fade
		for polygon: PackedVector2Array in _polygons:
			draw_colored_polygon(polygon, color)
			_draw_boundary(polygon, color, true)
		_draw_cancel_cross(color)
		return
	# Full danger area first (alpha-capped), progress fill over it, then
	# the boundary edge above both so overlaps stay readable.
	for polygon: PackedVector2Array in _polygons:
		draw_colored_polygon(polygon, FILL_COLOR)
	var p: float = progress()
	if p > 0.0:
		for polygon: PackedVector2Array in _build_polygons(p):
			draw_colored_polygon(polygon, PROGRESS_COLOR)
	var edge: Color = EDGE_COLOR
	var width: float = EDGE_WIDTH
	if not reduced_flash and p >= IMMINENT_FRACTION:
		var pulse: float = 0.5 + 0.5 * sin(elapsed * 40.0)
		width = EDGE_WIDTH + 1.5 * pulse
		edge.a = lerpf(0.75, 1.0, pulse)
	for polygon: PackedVector2Array in _polygons:
		_draw_boundary(polygon, edge, is_locked, width)


func _draw_boundary(polygon: PackedVector2Array, color: Color, solid: bool,
		width: float = EDGE_WIDTH) -> void:
	var count: int = polygon.size()
	if count < 2:
		return
	if solid:
		var closed := PackedVector2Array(polygon)
		closed.append(polygon[0])
		draw_polyline(closed, color, width, true)
	else:
		# Dotted boundary = still tracking, not yet locked.
		for i: int in count:
			var a: Vector2 = polygon[i]
			var b: Vector2 = polygon[(i + 1) % count]
			var dash_end: Vector2 = a.lerp(b, 0.55)
			draw_line(a, dash_end, color, width, true)


func _draw_cancel_cross(color: Color) -> void:
	var extent: float = maxf(_radius, maxf(_length, _half_width))
	if extent <= 0.0:
		return
	var d: float = extent * 0.35
	draw_line(Vector2(-d, -d), Vector2(d, d), color, EDGE_WIDTH, true)
	draw_line(Vector2(-d, d), Vector2(d, -d), color, EDGE_WIDTH, true)
