class_name TraversalWater
extends RefCounted
## Analytic ford/wade traversal (Playbooks 85 + 53 §9.5-9.9).
## Depth field + authored current, never a fluid sim and never
## Area3D gravity (CharacterBody3D ignores it, 53 §9.6): the
## controller queries depth_at/current_at/apply_motion each physics
## tick. One shared query for Elyra/enemies/NPCs; no per-actor code.
## Bands (53): <=0.10 ripple, 0.10-0.45 knee wade x0.70, 0.45-0.50
## caution x0.45, >0.50 blocked by cancelling into-deeper motion
## and sliding along the contour -- visible deep edge, no wall.

const RIPPLE_MAX := 0.10
const WADE_MAX := 0.45
const BLOCK_DEPTH := 0.50
const WADE_SPEED_FACTOR := 0.70 ## 85: knee wade slows 30%.
const CAUTION_SPEED_FACTOR := 0.45
const DASH_WADE_FACTOR := 0.70 ## shortened, not removed (53).
const MAX_CURRENT := 0.6 ## m/s cap; current never beats input.
const FORD_CURRENT_FACTOR := 0.35 ## calm ford never fights stick.
const STEP_MAX := 0.45 ## 85 height tiers.
const VAULT_MAX := 0.9
const DROP_MAX := 3.0

var _bodies: Array[Dictionary] = []


## def: {id, rect:Rect2 (XZ), max_depth, flow:Vector2 (XZ dir),
## current_speed, ford_rect:Rect2, ford_depth, bank_falloff,
## rescue_points:Array[Vector3]}. Returns errors; empty = added.
func add_body(def: Dictionary) -> Array[String]:
	var errors: Array[String] = []
	var rect: Rect2 = def.get("rect", Rect2())
	if String(def.get("id", "")) == "":
		errors.append("empty id")
	if rect.size.x <= 0.0 or rect.size.y <= 0.0:
		errors.append("empty rect")
	if float(def.get("max_depth", 0.0)) <= 0.0:
		errors.append("max_depth must be > 0")
	var ford: Rect2 = def.get("ford_rect", Rect2())
	if ford.size.x > 0.0 and not rect.grow(0.01).encloses(ford):
		errors.append("ford_rect outside rect")
	if not errors.is_empty():
		return errors
	var flow: Vector2 = def.get("flow", Vector2.ZERO)
	_bodies.append({
		"id": String(def["id"]), "rect": rect,
		"max_depth": clampf(float(def["max_depth"]), 0.05, 4.0),
		"flow": flow.normalized() if flow.length() > 0.001 else Vector2.ZERO,
		"current_speed": clampf(float(def.get("current_speed", 0.0)),
			0.0, MAX_CURRENT),
		"ford_rect": ford,
		"ford_depth": clampf(float(def.get("ford_depth", WADE_MAX)),
			0.0, WADE_MAX),
		"bank_falloff": clampf(float(def.get("bank_falloff", 1.2)), 0.1, 8.0),
		"rescue_points": (def.get("rescue_points", []) as Array).duplicate(),
	})
	return errors


func _body_at(pos: Vector3) -> Dictionary:
	for body: Dictionary in _bodies:
		if (body["rect"] as Rect2).has_point(Vector2(pos.x, pos.z)):
			return body
	return {}


## Analytic depth in metres at a ground position (0 = dry).
## Bank falloff smoothsteps in from the rect edge; the ford lane
## caps depth at ford_depth with a deterministic stone undulation.
func depth_at(pos: Vector3) -> float:
	var body := _body_at(pos)
	if body.is_empty():
		return 0.0
	var rect: Rect2 = body["rect"]
	var p := Vector2(pos.x, pos.z)
	var edge := minf(minf(p.x - rect.position.x, rect.end.x - p.x),
		minf(p.y - rect.position.y, rect.end.y - p.y))
	var t := clampf(edge / float(body["bank_falloff"]), 0.0, 1.0)
	var depth := float(body["max_depth"]) * t * t * (3.0 - 2.0 * t)
	var ford: Rect2 = body["ford_rect"]
	if ford.size.x > 0.0 and ford.has_point(p):
		var stones := 0.5 + 0.5 * sin(pos.x * 2.4) * cos(pos.z * 3.1)
		depth = minf(depth, float(body["ford_depth"]) * (0.55 + 0.45 * stones))
	return depth


static func band_for_depth(depth: float) -> StringName:
	if depth <= 0.0:
		return &"dry"
	if depth <= RIPPLE_MAX:
		return &"ripple"
	if depth <= WADE_MAX:
		return &"wade"
	if depth <= BLOCK_DEPTH:
		return &"caution"
	return &"blocked"


static func speed_factor_for_depth(depth: float, dashing: bool = false) -> float:
	var factor := 1.0
	match band_for_depth(depth):
		&"wade":
			factor = WADE_SPEED_FACTOR
		&"caution":
			factor = CAUTION_SPEED_FACTOR
		&"blocked":
			factor = 0.0
	if dashing and depth > RIPPLE_MAX:
		factor *= DASH_WADE_FACTOR
	return factor


func is_blocked(pos: Vector3) -> bool:
	return depth_at(pos) > BLOCK_DEPTH


## Ground-enemy nav cost: wading is expensive, deep is impassable
## (53 §9.6 symmetry). Flying actors ignore this (their owner).
func nav_cost(pos: Vector3) -> float:
	var depth := depth_at(pos)
	if depth > WADE_MAX:
		return INF
	return 1.0 + depth * 4.0


## Authored current push (XZ, m/s): scaled by depth, calmed in the
## ford lane, hard-capped so it is always escapable (53).
func current_at(pos: Vector3) -> Vector3:
	var body := _body_at(pos)
	if body.is_empty():
		return Vector3.ZERO
	var depth := depth_at(pos)
	if depth <= RIPPLE_MAX:
		return Vector3.ZERO
	var scale := clampf(depth / WADE_MAX, 0.0, 1.0)
	var ford: Rect2 = body["ford_rect"]
	if ford.size.x > 0.0 and ford.has_point(Vector2(pos.x, pos.z)):
		scale *= FORD_CURRENT_FACTOR
	var flow: Vector2 = body["flow"]
	var speed := minf(float(body["current_speed"]) * scale, MAX_CURRENT)
	return Vector3(flow.x * speed, 0.0, flow.y * speed)


## One physics-tick motion resolve. Input velocity is the
## controller's desired XZ velocity (y preserved untouched).
## Returns {velocity, depth, band, speed_factor, current, blocked}.
## Blocked = the into-deeper component was cancelled (slide kept);
## current is added grounded-only and total speed is capped at
## max(input speed, MAX_CURRENT) so push cannot shove through.
func apply_motion(pos: Vector3, velocity: Vector3, delta: float,
		grounded: bool = true, dashing: bool = false) -> Dictionary:
	var depth := depth_at(pos)
	var factor := speed_factor_for_depth(depth, dashing)
	var out := Vector3(velocity.x * factor, velocity.y, velocity.z * factor)
	var blocked := false
	if delta > 0.0:
		var next := pos + Vector3(out.x, 0.0, out.z) * delta
		if depth_at(next) > BLOCK_DEPTH and depth <= BLOCK_DEPTH:
			# Cancel only the component toward deeper water.
			var grad := _depth_gradient(pos)
			if grad.length() > 0.001:
				var into := Vector3(out.x, 0.0, out.z).dot(grad)
				if into > 0.0:
					out -= grad * into
					blocked = true
	var current := current_at(pos) if grounded else Vector3.ZERO
	out += current
	var cap := maxf(Vector2(velocity.x, velocity.z).length(), MAX_CURRENT)
	var flat := Vector2(out.x, out.z)
	if flat.length() > cap:
		flat = flat.normalized() * cap
		out.x = flat.x
		out.z = flat.y
	return {"velocity": out, "depth": depth,
		"band": band_for_depth(depth), "speed_factor": factor,
		"current": current, "blocked": blocked}


func _depth_gradient(pos: Vector3) -> Vector3:
	var e := 0.15
	var gx := depth_at(pos + Vector3(e, 0, 0)) - depth_at(pos - Vector3(e, 0, 0))
	var gz := depth_at(pos + Vector3(0, 0, e)) - depth_at(pos - Vector3(0, 0, e))
	var grad := Vector3(gx, 0.0, gz)
	return grad.normalized() if grad.length() > 0.0001 else Vector3.ZERO


## Nearest authored rescue bank (failure = rescue, not punishment).
func rescue_point(pos: Vector3) -> Variant:
	var best: Variant = null
	var best_d := INF
	for body: Dictionary in _bodies:
		for point: Variant in body["rescue_points"]:
			var d := pos.distance_squared_to(point)
			if d < best_d:
				best_d = d
				best = point
	return best


## 85 height-verb classification (controller owns the animation).
static func classify_rise(height_m: float) -> StringName:
	if height_m <= STEP_MAX:
		return &"step"
	if height_m <= VAULT_MAX:
		return &"vault"
	return &"ladder_or_blocked"


static func classify_drop(height_m: float) -> StringName:
	return &"drop" if height_m <= DROP_MAX else &"blocked_or_sanctuary_return"


## Briarford ford seed matching greybox_briarford: water strip
## centre (24.5, 5) size 5x16, stones along z~=5, warden west bank.
static func default_briarford_ford() -> TraversalWater:
	var water := TraversalWater.new()
	water.add_body({
		"id": "briarford_ford",
		"rect": Rect2(22.0, -3.0, 5.0, 16.0),
		"max_depth": 0.85,
		"flow": Vector2(0.0, 1.0),
		"current_speed": 0.5,
		"ford_rect": Rect2(22.0, 3.9, 5.0, 2.2),
		"ford_depth": 0.32,
		"bank_falloff": 1.4,
		"rescue_points": [Vector3(21.2, 0, 5), Vector3(27.8, 0, 5)],
	})
	return water
