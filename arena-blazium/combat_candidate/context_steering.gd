extends RefCounted
## Context steering + separation (context-steering-separation skill).
## Interest/danger maps, mask don't subtract. Pure/deterministic for tests.

const DIRECTIONS := 8
const DANGER_THRESHOLD := 0.45
const SEPARATION_RADIUS := 76.0 ## ~1.4x dummy diameter (54)
const SLOT_COUNT := 8
const MAX_ADJACENT_FILLED := 3

static func dir_at(i: int) -> Vector2:
	return Vector2.from_angle(TAU * float(i) / float(DIRECTIONS))

static func _add_lobe(map: Array[float], toward: Vector2, strength: float, wide: bool = false) -> void:
	if toward.length_squared() < 0.0001 or strength <= 0.0:
		return
	var n := toward.normalized()
	for i in DIRECTIONS:
		var d := maxf(0.0, dir_at(i).dot(n))
		map[i] = maxf(map[i], strength * (sqrt(d) if wide else d * d))

## Desired heading toward desired_dir, avoiding neighbours/obstacles.
## Returns ZERO when boxed in (stop, don't jitter).
static func steer(position: Vector2, desired_dir: Vector2,
		neighbours: Array, obstacles: Array = [],
		separation_radius: float = SEPARATION_RADIUS, seed: int = 0) -> Vector2:
	var interest: Array[float] = []
	var danger: Array[float] = []
	interest.resize(DIRECTIONS)
	danger.resize(DIRECTIONS)
	_add_lobe(interest, desired_dir, 1.0)
	for other in neighbours:
		var offset: Vector2 = (other as Vector2) - position
		var dist := offset.length()
		if dist <= 0.001:
			_add_lobe(danger, desired_dir, 1.2, true)
			_add_lobe(interest, Vector2.from_angle(desired_dir.angle() + PI * 0.5 * (1.0 if seed % 2 == 0 else -1.0)), 0.9)
		elif dist < separation_radius:
			var falloff := 1.0 - dist / separation_radius
			_add_lobe(danger, offset, falloff * falloff * 1.4, true)
			_add_lobe(interest, -offset, falloff * 0.5)
	for obstacle in obstacles:
		var offset2: Vector2 = (obstacle as Vector2) - position
		var dist2 := offset2.length()
		if dist2 > 0.001 and dist2 < separation_radius:
			_add_lobe(danger, offset2, (1.0 - dist2 / separation_radius) * 1.8, true)
	var best := -1
	var best_value := 0.05
	for i in DIRECTIONS:
		if danger[i] > DANGER_THRESHOLD:
			continue
		var value := interest[i] * (1.0 - danger[i] * 0.7)
		if value > best_value:
			best_value = value
			best = i
	if best < 0:
		return Vector2.ZERO
	# Exact desired only when nothing is near; otherwise sampled heading
	# (shortcut negated separation at close range, QC probe).
	if neighbours.is_empty() and obstacles.is_empty() \
			and desired_dir.length_squared() > 0.0001:
		return desired_dir.normalized()
	return dir_at(best)

## Ring slot positions around target; caller claims nearest free.
static func slot_position(target: Vector2, slot: int, radius: float) -> Vector2:
	return target + Vector2.from_angle(TAU * float(slot) / float(SLOT_COUNT)) * radius

## Escape-gap rule: reject a claim creating >3 adjacent filled or no
## contiguous gap of >=2 free slots.
static func claim_allowed(filled: Array, slot: int) -> bool:
	if slot < 0 or slot >= SLOT_COUNT or filled.has(slot):
		return false
	var next := filled.duplicate()
	next.append(slot)
	var run := 0
	var max_run := 0
	for k in SLOT_COUNT * 2:
		if next.has(k % SLOT_COUNT):
			run += 1
			max_run = maxi(max_run, run)
		else:
			run = 0
	if max_run > MAX_ADJACENT_FILLED:
		return false
	var free_run := 0
	var max_free := 0
	for k in SLOT_COUNT * 2:
		if next.has(k % SLOT_COUNT):
			free_run = 0
		else:
			free_run += 1
			max_free = maxi(max_free, free_run)
	return max_free >= 2
