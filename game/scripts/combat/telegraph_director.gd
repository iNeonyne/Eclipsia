class_name TelegraphDirector
extends Node2D
## Q3/Q9 telegraph fairness (canon §27.4, design-specs): at most 6 live
## enemies, at most 3 telegraph TOKENS (main parity: major bruiser/
## boss windup costs 2, others 1), windup never below the
## 0.45 s floor, and DRAWN SHAPE = STRIKE SHAPE by construction — one
## PackedVector2Array is stored at telegraph start, drawn verbatim, and
## the strike test is point-in-polygon on that same array. No drift, no
## separate radius check that could disagree with the picture.
## Boss phases at 66% / 33% HP; crossing a threshold cancels the boss's
## live telegraph so a phase change never steals a dodge window.
## Status: candidate (independent QC / device readability NOT RUN).

signal telegraph_started(owner: Node2D, polygon: PackedVector2Array)
signal telegraph_resolved(owner: Node2D, polygon: PackedVector2Array)
signal phase_changed(phase: int)

const MAX_ENEMIES := 6
const MAX_TELEGRAPHS := 3
const MIN_WINDUP := 0.45
const PHASE2_THRESHOLD := 0.66
const PHASE3_THRESHOLD := 0.33

var _enemies: Array[Node2D] = []
var _active: Dictionary = {} ## owner instance_id -> {owner, polygon, left}
var _boss_phase := 1


static func phase_for(hp: float, max_hp: float) -> int:
	if not (is_finite(hp) and is_finite(max_hp)) or max_hp <= 0.0:
		return 1 ## NaN slips past <=; never derive a phase from it.
	var fraction := hp / max_hp
	if fraction <= PHASE3_THRESHOLD:
		return 3
	if fraction <= PHASE2_THRESHOLD:
		return 2
	return 1


static func sector_polygon(origin: Vector2, facing: Vector2, radius: float,
		arc_degrees: float, steps: int = 24) -> PackedVector2Array:
	# Invalid geometry yields no shape (start_telegraph refuses <3 points)
	# instead of a reversed/degenerate polygon that draws != strikes.
	if radius <= 0.0 or arc_degrees <= 0.0 \
			or not (is_finite(radius) and is_finite(arc_degrees)
			and is_finite(origin.x) and is_finite(origin.y)
			and is_finite(facing.x) and is_finite(facing.y)):
		return PackedVector2Array()
	var dir := facing.normalized() if facing.length_squared() > 0.0001 \
			else Vector2.RIGHT
	var safe_steps := maxi(2, steps)
	var points := PackedVector2Array([origin])
	var half := deg_to_rad(minf(arc_degrees, 360.0)) * 0.5
	for i in safe_steps + 1:
		var angle := dir.angle() - half \
				+ 2.0 * half * float(i) / float(safe_steps)
		points.append(origin + Vector2.from_angle(angle) * radius)
	return points


static func circle_polygon(centre: Vector2, radius: float,
		steps: int = 32) -> PackedVector2Array:
	if radius <= 0.0 or not is_finite(radius) \
			or not (is_finite(centre.x) and is_finite(centre.y)):
		return PackedVector2Array()
	var safe_steps := maxi(3, steps)
	var points := PackedVector2Array()
	for i in safe_steps:
		points.append(centre + Vector2.from_angle(
				TAU * float(i) / float(safe_steps)) * radius)
	return points


## The strike test. Same polygon that is drawn — that is the whole point.
## A point within the drawn boundary stroke (3 px wide, centred on the
## polygon edge) counts as inside, matching Telegraph.BOUNDARY_EPSILON;
## nothing beyond the drawn stroke ever counts.
static func shape_contains(polygon: PackedVector2Array, point: Vector2) -> bool:
	if polygon.size() < 3 or not _polygon_finite(polygon) \
			or not (is_finite(point.x) and is_finite(point.y)):
		return false
	if Geometry2D.is_point_in_polygon(point, polygon):
		return true
	for i in polygon.size():
		var closest := Geometry2D.get_closest_point_to_segment(
				point, polygon[i], polygon[(i + 1) % polygon.size()])
		if point.distance_squared_to(closest) <= 1.0:
			return true
	return false


## Every vertex finite: one NaN/INF point makes the drawn shape and the
## strike test disagree (and NaN comparisons slip past size checks).
static func _polygon_finite(polygon: PackedVector2Array) -> bool:
	for point: Vector2 in polygon:
		if not (is_finite(point.x) and is_finite(point.y)):
			return false
	return true


# Variant param: a freed owner cannot convert to Node2D at all.
static func _owner_alive(owner: Variant) -> bool:
	if owner == null or not is_instance_valid(owner):
		return false
	var hp_value: Variant = (owner as Node).get("hp")
	return hp_value == null or (is_finite(float(hp_value))
			and float(hp_value) > 0.0)


func register_enemy(enemy: Node2D) -> bool:
	if not _owner_alive(enemy):
		return false ## Dead enemies never register (cap counts live only).
	if enemy in _enemies:
		# Revive recheck: this enemy died (freeing its slot for a
		# replacement) and came back while still registered. If
		# the live count now exceeds the cap, the revived enemy —
		# not an incumbent — loses registration.
		if live_enemy_count() > MAX_ENEMIES:
			_enemies.erase(enemy)
			cancel_telegraph(enemy)
			return false
		return true
	if live_enemy_count() >= MAX_ENEMIES:
		return false ## Cap is hard: a 7th live enemy never registers.
	_enemies.append(enemy)
	return true


func unregister_enemy(enemy: Node2D) -> void:
	_enemies.erase(enemy)
	cancel_telegraph(enemy)


func live_enemy_count() -> int:
	var kept: Array[Node2D] = []
	for e: Variant in _enemies:
		if is_instance_valid(e):
			kept.append(e)
	_enemies = kept
	var count := 0
	for enemy: Node2D in _enemies:
		if _owner_alive(enemy):
			count += 1
	return count


## Drop records whose owner died/was freed: their token frees at
## once, not only when tick() next runs (cap must never wedge).
## Pruning the last record must redraw: _process only redraws
## while _active is non-empty, so without this the dead owner's
## shape stays painted (drawn shape with no strike behind it).
func _prune_active() -> void:
	var pruned := false
	for id: int in _active.keys():
		if not _owner_alive(_active[id]["owner"]):
			_active.erase(id)
			pruned = true
	if pruned:
		queue_redraw()


func active_telegraph_count() -> int:
	_prune_active()
	return _active.size()


## Tokens spent (major=2, minor=1); the 3-token budget main checks.
func tokens_used() -> int:
	_prune_active()
	var total := 0
	for record: Dictionary in _active.values():
		total += int(record.get("token_cost", 1))
	return total


## Start a telegraph. Returns the stored record, or {} if the
## 3-token budget refuses: caller waits/retries, never draws an
## untracked shape. token_cost: major (bruiser/boss) 2, others 1.
## An unregistered owner auto-registers, so a 7th live enemy can
## never bypass the <=6 cap by telegraphing without registering.
func start_telegraph(owner: Node2D, polygon: PackedVector2Array,
		windup: float, token_cost: int = 1) -> Dictionary:
	if owner == null or polygon.size() < 3 or not is_finite(windup) \
			or not _polygon_finite(polygon) \
			or token_cost < 1 or token_cost > MAX_TELEGRAPHS:
		return {}
	if not _owner_alive(owner):
		return {} ## Dead enemies never telegraph (cap counts live only).
	_prune_active()
	if _active.has(owner.get_instance_id()):
		return {}
	if tokens_used() + token_cost > MAX_TELEGRAPHS:
		return {}
	if owner not in _enemies and not register_enemy(owner):
		return {} ## 7th live enemy: cap is hard, telegraph refused.
	var record := {"owner": owner, "polygon": polygon,
		"left": maxf(MIN_WINDUP, windup),
		"windup": maxf(MIN_WINDUP, windup),
		"token_cost": token_cost}
	_active[owner.get_instance_id()] = record
	telegraph_started.emit(owner, polygon)
	queue_redraw()
	return record


func cancel_telegraph(owner: Node2D) -> void:
	if owner != null and _active.erase(owner.get_instance_id()):
		queue_redraw()


## Advance windups; returns records that resolved this tick so the owner
## applies damage with shape_contains(record.polygon, player_pos).
func tick(delta: float) -> Array[Dictionary]:
	var resolved: Array[Dictionary] = []
	var pruned_dead := false
	if not is_finite(delta) or delta <= 0.0:
		# NaN slips past <=, poisons every "left" to NaN, and wedges the
		# telegraph in its cap slot forever (never <= 0, never resolves).
		return resolved
	for id: int in _active.keys():
		# A resolved-handler may cancel another pending telegraph (or the
		# owner may die): never index a record that is no longer live,
		# and a cancelled/dead owner's shape never resolves into damage.
		if not _active.has(id):
			continue
		if not _owner_alive(_active[id]["owner"]):
			_active.erase(id)
			pruned_dead = true
			continue
		_active[id]["left"] = float(_active[id]["left"]) - delta
		if float(_active[id]["left"]) <= 0.0:
			var record: Dictionary = _active[id]
			_active.erase(id)
			resolved.append(record)
			telegraph_resolved.emit(record["owner"], record["polygon"])
	if not resolved.is_empty() or pruned_dead:
		queue_redraw() ## dead owner's shape must not linger painted
	return resolved


## Feed boss HP every change; emits phase_changed once per crossing and
## cancels the boss telegraph on crossing. Returns current phase.
## Phases never regress (healing does not rewind a phase) and death is
## not a phase change: hp <= 0 cancels the live telegraph and keeps the
## last phase. Call reset_boss_phase() for a new boss encounter.
func update_boss_hp(boss: Node2D, hp: float, max_hp: float) -> int:
	if not (is_finite(hp) and is_finite(max_hp)):
		return _boss_phase ## NaN HP is not death and not a phase change.
	if hp <= 0.0:
		cancel_telegraph(boss)
		return _boss_phase
	var phase := phase_for(hp, max_hp)
	if phase > _boss_phase:
		_boss_phase = phase
		cancel_telegraph(boss)
		phase_changed.emit(phase)
	return _boss_phase


func reset_boss_phase() -> void:
	_boss_phase = 1


func boss_phase() -> int:
	return _boss_phase


func _process(delta: float) -> void:
	if not _active.is_empty():
		queue_redraw()


func _draw() -> void:
	## Drawn verbatim from the stored strike polygon (global -> local).
	for record: Dictionary in _active.values():
		var global_points: PackedVector2Array = record["polygon"]
		var local := PackedVector2Array()
		for point: Vector2 in global_points:
			local.append(to_local(point))
		var progress := 1.0 - float(record["left"]) / float(record["windup"])
		draw_colored_polygon(local, Color(0.85, 0.1, 0.2, 0.16 + 0.24 * progress))
		var closed := local.duplicate()
		closed.append(local[0])
		draw_polyline(closed, Color(1.0, 0.25, 0.3, 0.95), 3.0)
		## Progress fill = same polygon scaled toward its centroid.
		var centroid := Vector2.ZERO
		for point: Vector2 in local:
			centroid += point
		centroid /= float(local.size())
		var fill := PackedVector2Array()
		for point: Vector2 in local:
			fill.append(centroid + (point - centroid) * maxf(progress, 0.001))
		draw_colored_polygon(fill, Color(1.0, 0.4, 0.3, 0.35))
