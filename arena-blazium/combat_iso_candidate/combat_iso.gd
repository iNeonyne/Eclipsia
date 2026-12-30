class_name CombatIso
extends RefCounted
## Eclipsia iso combat pack — CANDIDATE pure logic (maker lane A, 2026-12-30).
## Chapter 1 NOT READY, Gate 1A 0/18, device NOT RUN. No rendering deps:
## the scene layer feeds input, drains events, draws telegraph polygons.
##
## Locks honoured:
## - True 2:1 iso (64x32): ALL gameplay in grid space (x east, y south,
##   z elevation level); screen conversion only via IsoMath for polygons.
## - A-114: ONE crystal blade in Ch1; shards exist on attack only
##   ("shards" event at slash start), never idle. No other weapon forms.
## - Frame data is authoritative: combat_candidate/frame_data.gd rows
##   blade_slash_1..3 / dash / enemy_swipe drive every timing below.
## - Enemy telegraphs are RED (IsoTelegraph.RED) and telegraph_contains()
##   IS the damage volume: husk damage calls would_damage(), which calls
##   telegraph_contains() — what is drawn is exactly what can hurt you.
##
## Deterministic: no rand, no wall clock. tick(dt) feeds a fixed-step
## accumulator (exactly 1/120 s substeps, remainder carried), so the same
## total sim time with the same inputs applied at the same sim times gives
## the same result regardless of how dt is partitioned into frames. Input
## is sampled per tick() call, so press timing is quantized to call
## boundaries (a press between substeps takes effect at the next substep).
## Actors are points; body radius is folded into the range constants.
## Collision/elevation stepping stays with IsoWorld: set move_resolver to
## a Callable(actor_id: int, from: Vector2, to: Vector2, z: float) that
## returns the clamped Vector2, or a Vector3(x, y, z) to also move the
## actor onto a terrace/stair elevation atomically. actor_id 0 is Elyra,
## husks use their add_husk() id. Legacy 2-arg (from, to) and 3-arg
## (from, to, z) resolvers are still called with that many arguments.
## Elevation can also be set directly: set_actor_z(id, z) /
## set_elyra_z(z) / set_husk_z(id, z). A telegraph already snapshotted in
## windup keeps its snapshot z (that is the dodge contract).

const FrameData := preload("res://combat_candidate/frame_data.gd")
const AttackTokenPool := preload("res://combat_candidate/attack_token_pool.gd")
const IsoMathScript := preload("res://iso_candidate/iso_math.gd")
const IsoTelegraphScript := preload("res://iso_candidate/iso_telegraph.gd")

# --- Tuning (candidate numbers, tune on device; timings live in frame data) ---
const ELEV_TOL := 0.6 ## levels; stair-interpolated z can be hit, a full cliff level cannot
const ELYRA_HP := 100.0
const ELYRA_SPEED := 4.2 ## grid tiles / s
const BLADE_RANGE := 1.6
const BLADE_HALF_ANGLE_DEG := 65.0
const BLADE_DAMAGE := [12.0, 14.0, 22.0] ## per slash 1..3
const BLADE_POISE := [12.0, 12.0, 30.0]
const BLADE_KNOCKBACK := [2.2, 2.2, 4.5] ## tiles/s impulse along facing
const SHARDS_PER_SLASH := [3, 3, 5] ## attack-only crystal shards (A-114)
const AIM_ASSIST_RANGE := 2.1
const AIM_ASSIST_COS := 0.5 ## snap facing to a husk within 60 degrees
const DASH_DISTANCE := 2.2 ## tiles over the dash active phase
const AFTERIMAGE_EVERY_S := 0.04
const ELYRA_HURT_S := 0.30
const ELYRA_HURT_INVULN_S := 0.60 ## anti-stunlock: hurt + grace; candidate tuning, no frame-data row

const HUSK_HP := 60.0
const HUSK_POISE := 30.0
const HUSK_SPEED := 2.4
const HUSK_AGGRO_RANGE := 6.0
const HUSK_ATTACK_RANGE := 1.45
const HUSK_DAMAGE := 15.0
const HUSK_KNOCKBACK := 3.0
const HUSK_STAGGER_S := 0.60
const SWIPE_RANGE := 1.7
const SWIPE_HALF_ANGLE_DEG := 55.0
const SLAM_RADIUS := 1.3 ## diamond variant half-extent (Chebyshev)
const LANE_LENGTH := 3.2 ## lane variant
const LANE_HALF_WIDTH := 0.55
const KNOCKBACK_DECAY := 8.0 ## 1/s exponential-ish decay rate
const HUSK_ELEV_REPOSITION_S := 4.0 ## orbit-search for a stair/terrace route this long before disengaging
const HUSK_DISENGAGE_S := 2.0 ## aggro pause after elevation disengage (then it retries)
const VALID_SHAPES := [&"wedge", &"diamond", &"lane"]
const ELYRA_ACTOR_ID := 0

const MAX_SUBSTEP := 1.0 / 120.0
const COMBO := [&"blade_slash_1", &"blade_slash_2", &"blade_slash_3"]

var now := 0.0
var hitstop_remaining := 0.0
var aim_assist := true
var move_resolver: Callable ## optional (actor_id, from, to, z) -> Vector2 | Vector3(x,y,z)
var _accumulator := 0.0 ## fixed-step remainder carried between tick() calls

var _events: Array[Dictionary] = []
var _tokens = AttackTokenPool.new() ## 1 attacker, 0.30 s gap (candidate default)

# Elyra state. state: free | attack | dash | hurt | dead
var _e := {
	"id": ELYRA_ACTOR_ID,
	"pos": Vector2.ZERO, "z": 0.0, "facing": Vector2(1, 1).normalized(),
	"hp": ELYRA_HP, "state": &"free", "action": &"", "t": 0.0,
	"dash_dir": Vector2.ZERO, "dash_ready_at": 0.0, "combo_ready_at": 0.0,
	"invuln_until": 0.0,
	"kb": Vector2.ZERO, "hit_ids": {}, "afterimage_t": 0.0,
}
var _buffer := {&"attack": -1.0, &"dash": -1.0} ## action -> expires_at (sim time)

var _husks: Array[Dictionary] = []
var _next_husk_id := 1


func _init(elyra_pos: Vector2 = Vector2.ZERO, elyra_z: float = 0.0) -> void:
	_e["pos"] = elyra_pos
	_e["z"] = elyra_z


# ---------------------------------------------------------------- telegraphs
## A telegraph is a plain Dictionary so the renderer can draw it and tests
## can sample it: {shape, origin, dir, z, range, half_angle_deg, radius,
## length, half_width, color}. Enemy shapes: wedge (enemy_swipe red_wedge),
## diamond (slam variant), lane (charge variant). Elyra's blade volume is
## also a wedge telegraph (not red, never drawn as a warning).
static func is_valid_shape(shape: StringName) -> bool:
	return shape in VALID_SHAPES


## Unknown shapes are never silent: push_error + wedge fallback, so the
## telegraph stays drawable and damaging instead of an invisible volume.
static func sanitized_shape(shape: StringName) -> StringName:
	if is_valid_shape(shape):
		return shape
	push_error("CombatIso: unknown telegraph shape '%s', falling back to wedge" % shape)
	return &"wedge"


static func make_telegraph(shape: StringName, origin: Vector2, dir: Vector2,
		z: float, params: Dictionary = {}) -> Dictionary:
	shape = sanitized_shape(shape)
	var d := dir.normalized() if dir.length_squared() > 0.0001 else Vector2(1, 0)
	return {
		"shape": shape, "origin": origin, "dir": d, "z": z,
		"range": float(params.get("range", SWIPE_RANGE)),
		"half_angle_deg": float(params.get("half_angle_deg", SWIPE_HALF_ANGLE_DEG)),
		"radius": float(params.get("radius", SLAM_RADIUS)),
		"length": float(params.get("length", LANE_LENGTH)),
		"half_width": float(params.get("half_width", LANE_HALF_WIDTH)),
		"color": params.get("color", IsoTelegraphScript.RED),
	}


## THE damage-volume test. Grid space + elevation tolerance. Diamond and
## lane delegate to IsoTelegraph so drawn shape and volume cannot drift.
static func telegraph_contains(t: Dictionary, point: Vector2, point_z: float) -> bool:
	if absf(point_z - float(t["z"])) > ELEV_TOL:
		return false
	match t["shape"]:
		&"diamond":
			return IsoTelegraphScript.contains(t["origin"], float(t["radius"]), point)
		&"lane":
			return IsoTelegraphScript.lane_contains(t["origin"], t["dir"],
					float(t["length"]), float(t["half_width"]), point)
		&"wedge":
			var rel: Vector2 = point - (t["origin"] as Vector2)
			var dist := rel.length()
			if dist > float(t["range"]):
				return false
			if dist < 0.0001:
				return true
			var cos_limit := cos(deg_to_rad(float(t["half_angle_deg"])))
			return rel.normalized().dot(t["dir"]) >= cos_limit
	return false


## Damage resolution entry point — deliberately the same function the
## renderer samples, so contains == damage volume by construction.
static func would_damage(t: Dictionary, point: Vector2, point_z: float) -> bool:
	return telegraph_contains(t, point, point_z)


## Screen polygon for drawing. Diamond/lane are exact (IsoTelegraph);
## wedge arc is sampled in grid space then projected (contains() stays
## authoritative; the arc chords sit a hair inside the true volume).
static func telegraph_polygon(t: Dictionary) -> PackedVector2Array:
	match t["shape"]:
		&"diamond":
			return IsoTelegraphScript.diamond_polygon(t["origin"], float(t["radius"]), float(t["z"]))
		&"lane":
			return IsoTelegraphScript.lane_polygon(t["origin"], t["dir"],
					float(t["length"]), float(t["half_width"]), float(t["z"]))
		&"wedge":
			var pts := PackedVector2Array()
			pts.append(IsoMathScript.grid_to_screen(t["origin"], float(t["z"])))
			var base: float = (t["dir"] as Vector2).angle()
			var half := deg_to_rad(float(t["half_angle_deg"]))
			for i in 9:
				var a := base - half + (2.0 * half) * float(i) / 8.0
				var p: Vector2 = (t["origin"] as Vector2) + Vector2.from_angle(a) * float(t["range"])
				pts.append(IsoMathScript.grid_to_screen(p, float(t["z"])))
			return pts
	return PackedVector2Array()


# ------------------------------------------------------------------- actors
func add_husk(pos: Vector2, z: float = 0.0, shape: StringName = &"wedge") -> int:
	var id := _next_husk_id
	_next_husk_id += 1
	var clean_shape := sanitized_shape(shape) # errors + wedge fallback, never silent
	_husks.append({
		"id": id, "pos": pos, "z": z, "facing": Vector2(-1, 0),
		"hp": HUSK_HP, "poise": HUSK_POISE, "state": &"idle", "t": 0.0,
		"shape": clean_shape, "telegraph": {}, "cooldown_until": 0.0,
		"kb": Vector2.ZERO, "hit_done": false, "evaded_sent": false,
		"has_token": false, "elev_blocked_t": 0.0,
		"orbit_sign": 1.0 if id % 2 == 1 else -1.0, "disengage_until": 0.0,
	})
	if clean_shape != shape:
		_emit(&"husk_shape_fallback", {"id": id, "requested": shape,
				"fallback": clean_shape})
	return id


## Terrace/stair integration: update an actor's elevation after spawn.
## actor_id 0 = Elyra, otherwise a husk id. Returns false for an unknown
## id or a non-finite z (state left unchanged). Does not move pos and
## does not rewrite an already-snapshotted telegraph.
func set_actor_z(actor_id: int, z: float) -> bool:
	if not is_finite(z):
		push_error("CombatIso: set_actor_z non-finite z %s" % z)
		return false
	if actor_id == ELYRA_ACTOR_ID:
		_e["z"] = z
		return true
	var h := _husk(actor_id)
	if h.is_empty():
		return false
	h["z"] = z
	return true


func set_elyra_z(z: float) -> bool:
	return set_actor_z(ELYRA_ACTOR_ID, z)


func set_husk_z(id: int, z: float) -> bool:
	return set_actor_z(id, z)


func elyra_state() -> Dictionary:
	return {"pos": _e["pos"], "z": _e["z"], "facing": _e["facing"],
			"hp": _e["hp"], "state": _e["state"], "action": _e["action"],
			"t": _e["t"], "iframe": is_elyra_iframe(),
			"invulnerable": is_elyra_invulnerable(),
			"invuln_remaining": maxf(0.0, float(_e["invuln_until"]) - now),
			"combo_ready": now >= float(_e["combo_ready_at"]),
			"combo_ready_at": _e["combo_ready_at"],
			"dash_ready": now >= float(_e["dash_ready_at"])}


func husk_state(id: int) -> Dictionary:
	var h := _husk(id)
	if h.is_empty():
		return {}
	return {"id": id, "pos": h["pos"], "z": h["z"], "facing": h["facing"],
			"hp": h["hp"], "poise": h["poise"], "state": h["state"],
			"t": h["t"], "shape": h["shape"],
			"cooldown_until": h["cooldown_until"],
			"cooldown_remaining": maxf(0.0, float(h["cooldown_until"]) - now),
			"elev_blocked_t": h["elev_blocked_t"],
			# Copy: mutating a snapshot must not rewrite the damage volume.
			"telegraph": (h["telegraph"] as Dictionary).duplicate()}


func husk_ids() -> Array[int]:
	var out: Array[int] = []
	for h in _husks:
		out.append(int(h["id"]))
	return out


## RED telegraphs the renderer must draw right now (windup + active).
## Returns COPIES: mutating a returned dict cannot change the live
## damage volume (contains == damage stays true for the real telegraph).
func active_telegraphs() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	for h in _husks:
		if h["state"] in [&"windup", &"active"] and not (h["telegraph"] as Dictionary).is_empty():
			out.append((h["telegraph"] as Dictionary).duplicate())
	return out


func is_elyra_iframe() -> bool:
	if _e["state"] != &"dash":
		return false
	var r := FrameData.row(&"dash")
	var t := float(_e["t"])
	return t >= float(r["startup_s"]) and t < float(r["startup_s"]) + float(r["active_s"])


## Dash i-frames OR the post-hit hurt-invulnerability window. Kept
## separate from is_elyra_iframe() (dash only) so the evaded-event
## semantics stay dash-specific.
func is_elyra_invulnerable() -> bool:
	return is_elyra_iframe() or now < float(_e["invuln_until"])


func drain_events() -> Array[Dictionary]:
	var out := _events
	_events = []
	return out


# -------------------------------------------------------------------- input
## Presses are buffered for the frame-data buffer_s of the action they
## would start (attack 0.10 s, dash 0.12 s) and consumed by tick().
func press_attack() -> void:
	_buffer[&"attack"] = now + float(FrameData.row(&"blade_slash_1")["buffer_s"])


func press_dash() -> void:
	_buffer[&"dash"] = now + float(FrameData.row(&"dash")["buffer_s"])


## input: {move: Vector2 (grid space, magnitude <=1), attack: bool (pressed
## this frame), dash: bool}. Returns events emitted during this tick.
func tick(dt: float, input: Dictionary = {}) -> Array[Dictionary]:
	if dt <= 0.0:
		return drain_events()
	if bool(input.get("attack", false)):
		press_attack()
	if bool(input.get("dash", false)):
		press_dash()
	var move: Vector2 = input.get("move", Vector2.ZERO)
	if move.length() > 1.0:
		move = move.normalized()
	# Fixed-step accumulator: substep size never depends on frame rate.
	_accumulator += dt
	while _accumulator + 0.000000001 >= MAX_SUBSTEP:
		_accumulator = maxf(0.0, _accumulator - MAX_SUBSTEP)
		_substep(MAX_SUBSTEP, move)
	return drain_events()


# ------------------------------------------------------------------ internals
func _emit(type: StringName, fields: Dictionary = {}) -> void:
	var ev := {"type": type, "at": now}
	ev.merge(fields)
	_events.append(ev)


func _husk(id: int) -> Dictionary:
	for h in _husks:
		if int(h["id"]) == id:
			return h
	return {}


func _buffered(action: StringName) -> bool:
	return float(_buffer[action]) >= now


func _consume(action: StringName) -> void:
	_buffer[action] = -1.0


func _move_actor(actor: Dictionary, delta: Vector2) -> void:
	if delta.length_squared() < 0.0000001:
		return
	var from: Vector2 = actor["pos"]
	var to := from + delta
	if move_resolver.is_valid():
		var actor_id := int(actor.get("id", ELYRA_ACTOR_ID))
		var z := float(actor["z"])
		var result: Variant
		match move_resolver.get_argument_count():
			0, 1:
				push_error("CombatIso: move_resolver needs (actor_id, from, to, z)")
				result = to
			2: # legacy (from, to)
				result = move_resolver.call(from, to)
			3: # (from, to, z)
				result = move_resolver.call(from, to, z)
			_: # (actor_id, from, to, z)
				result = move_resolver.call(actor_id, from, to, z)
		if result is Vector3:
			# Terrace/stair step: position and elevation move atomically.
			var v := result as Vector3
			if is_finite(v.z):
				actor["z"] = v.z
			to = Vector2(v.x, v.y)
		elif result is Vector2:
			to = result as Vector2
		else:
			push_error("CombatIso: move_resolver must return Vector2 or Vector3, got %s" % typeof(result))
	actor["pos"] = to


func _apply_knockback(actor: Dictionary, dt: float) -> void:
	var kb: Vector2 = actor["kb"]
	if kb.length_squared() < 0.0001:
		actor["kb"] = Vector2.ZERO
		return
	_move_actor(actor, kb * dt)
	actor["kb"] = kb * maxf(0.0, 1.0 - KNOCKBACK_DECAY * dt)


func _substep(dt: float, move: Vector2) -> void:
	if hitstop_remaining > 0.0:
		# Freeze-frame: sim time and buffers hold; only hitstop drains.
		hitstop_remaining = maxf(0.0, hitstop_remaining - dt)
		return
	now += dt
	_tick_elyra(dt, move)
	for h in _husks:
		_tick_husk(h, dt)
	_separate_husks(dt)


# --------------------------------------------------------------------- Elyra
func _tick_elyra(dt: float, move: Vector2) -> void:
	if _e["state"] == &"dead":
		return
	_apply_knockback(_e, dt)
	match _e["state"]:
		&"free":
			if move.length_squared() > 0.0001:
				_e["facing"] = move.normalized()
				_move_actor(_e, move * ELYRA_SPEED * dt)
			if _buffered(&"dash") and _try_start_dash(move):
				pass
			elif _buffered(&"attack") and now >= float(_e["combo_ready_at"]):
				_consume(&"attack")
				_start_slash(0, move)
		&"attack":
			_e["t"] = float(_e["t"]) + dt
			var row := FrameData.row(_e["action"])
			var t := float(_e["t"])
			# Drift: slash 1 keeps 40% move, 2/3 rooted (frame data).
			var mult := float(row["move_speed_mult"])
			if mult > 0.0 and move.length_squared() > 0.0001:
				_move_actor(_e, move * ELYRA_SPEED * mult * dt)
			_resolve_blade_hits()
			if t >= float(row["cancel_from_s"]) and t <= float(row["cancel_to_s"]):
				var into: Array = row["cancel_into"]
				# Dash cancel wins over combo continue (escape priority).
				if _buffered(&"dash") and &"dash" in into and _try_start_dash(move):
					return
				if _buffered(&"attack"):
					var idx := COMBO.find(_e["action"])
					if idx >= 0 and idx + 1 < COMBO.size() and COMBO[idx + 1] in into:
						_consume(&"attack")
						_start_slash(idx + 1, move)
						return
			if t >= FrameData.total_s(_e["action"]):
				_apply_slash3_cooldown()
				_e["state"] = &"free"
				_e["action"] = &""
				_e["t"] = 0.0
		&"dash":
			_e["t"] = float(_e["t"]) + dt
			var row := FrameData.row(&"dash")
			var t := float(_e["t"])
			var startup := float(row["startup_s"])
			var active := float(row["active_s"])
			if t >= startup and t < startup + active:
				_move_actor(_e, (_e["dash_dir"] as Vector2) * (DASH_DISTANCE / active) * dt)
				_e["afterimage_t"] = float(_e["afterimage_t"]) + dt
				if float(_e["afterimage_t"]) >= AFTERIMAGE_EVERY_S:
					_e["afterimage_t"] = 0.0
					_emit(&"afterimage", {"pos": _e["pos"], "z": _e["z"],
							"facing": _e["facing"]})
			if t >= FrameData.total_s(&"dash"):
				_e["state"] = &"free"
				_e["action"] = &""
				_e["t"] = 0.0
		&"hurt":
			_e["t"] = float(_e["t"]) + dt
			if float(_e["t"]) >= ELYRA_HURT_S:
				_e["state"] = &"free"
				_e["t"] = 0.0


## Slash-3 cooldown (canon anchor: from_recovery_end) applies however
## slash 3 ends — natural completion, dash-cancel, or hurt interrupt.
## The ready time is anchored to the would-be recovery end, so cancelling
## early is an escape, never a way to start the next combo sooner.
func _apply_slash3_cooldown() -> void:
	if _e["state"] != &"attack" or _e["action"] != &"blade_slash_3":
		return
	var row := FrameData.row(&"blade_slash_3")
	var remaining := maxf(0.0, FrameData.total_s(&"blade_slash_3") - float(_e["t"]))
	_e["combo_ready_at"] = maxf(float(_e["combo_ready_at"]),
			now + remaining + float(row["cooldown_s"]))


func _start_slash(idx: int, move: Vector2) -> void:
	if move.length_squared() > 0.0001:
		_e["facing"] = move.normalized()
	if aim_assist:
		var best: Dictionary = {}
		var best_dist := AIM_ASSIST_RANGE
		for h in _husks:
			if h["state"] == &"dead":
				continue
			var rel: Vector2 = (h["pos"] as Vector2) - (_e["pos"] as Vector2)
			var d := rel.length()
			if d < best_dist and d > 0.0001 \
					and rel.normalized().dot(_e["facing"]) >= AIM_ASSIST_COS \
					and absf(float(h["z"]) - float(_e["z"])) <= ELEV_TOL:
				best = h
				best_dist = d
		if not best.is_empty():
			_e["facing"] = ((best["pos"] as Vector2) - (_e["pos"] as Vector2)).normalized()
	_e["state"] = &"attack"
	_e["action"] = COMBO[idx]
	_e["t"] = 0.0
	_e["hit_ids"] = {}
	_emit(&"slash_start", {"action": COMBO[idx], "index": idx,
			"pos": _e["pos"], "facing": _e["facing"]})
	# A-114: shards form for the attack only; nothing floats while idle.
	_emit(&"shards", {"action": COMBO[idx], "count": SHARDS_PER_SLASH[idx],
			"pos": _e["pos"], "facing": _e["facing"]})


func _try_start_dash(move: Vector2) -> bool:
	if now < float(_e["dash_ready_at"]):
		return false # cooldown (0.45 s from dash start, frame data anchor)
	_consume(&"dash")
	_apply_slash3_cooldown() # dash-cancelling slash 3 keeps its cooldown
	var dir := move.normalized() if move.length_squared() > 0.0001 else (_e["facing"] as Vector2)
	_e["dash_dir"] = dir
	_e["facing"] = dir
	_e["state"] = &"dash"
	_e["action"] = &"dash"
	_e["t"] = 0.0
	_e["afterimage_t"] = AFTERIMAGE_EVERY_S # first ghost immediately
	_e["dash_ready_at"] = now + float(FrameData.row(&"dash")["cooldown_s"])
	_emit(&"dash_start", {"pos": _e["pos"], "dir": dir})
	return true


func _resolve_blade_hits() -> void:
	var idx := COMBO.find(_e["action"])
	if idx < 0:
		return
	var row := FrameData.row(_e["action"])
	var t := float(_e["t"])
	if t < float(row["startup_s"]) or t >= float(row["startup_s"]) + float(row["active_s"]):
		return
	var volume := make_telegraph(&"wedge", _e["pos"], _e["facing"], float(_e["z"]),
			{"range": BLADE_RANGE, "half_angle_deg": BLADE_HALF_ANGLE_DEG,
			"color": Color(0.75, 0.9, 1.0)}) # crystal, not a warning
	for h in _husks:
		if h["state"] == &"dead" or (_e["hit_ids"] as Dictionary).has(h["id"]):
			continue
		if would_damage(volume, h["pos"], float(h["z"])):
			(_e["hit_ids"] as Dictionary)[h["id"]] = true
			apply_hit_to_husk(int(h["id"]), BLADE_DAMAGE[idx], BLADE_POISE[idx],
					(_e["facing"] as Vector2) * BLADE_KNOCKBACK[idx], _e["action"])


## Public so traps/projectiles/integration use the same damage path.
func apply_hit_to_husk(id: int, damage: float, poise_damage: float,
		knockback: Vector2, source: StringName = &"") -> void:
	var h := _husk(id)
	if h.is_empty() or h["state"] == &"dead":
		return
	h["hp"] = float(h["hp"]) - damage
	h["poise"] = float(h["poise"]) - poise_damage
	h["kb"] = knockback
	var hitstop := float(FrameData.row(source).get("hitstop_s", 0.0)) if source != &"" else 0.0
	if hitstop > 0.0:
		hitstop_remaining = maxf(hitstop_remaining, hitstop)
	_emit(&"husk_hit", {"id": id, "damage": damage, "hp": h["hp"],
			"source": source, "knockback": knockback, "hitstop_s": hitstop})
	if float(h["hp"]) <= 0.0:
		_release_token(h)
		h["state"] = &"dead"
		h["telegraph"] = {}
		_emit(&"husk_dead", {"id": id, "pos": h["pos"]})
	elif float(h["poise"]) <= 0.0 and h["state"] == &"stagger":
		# Already staggered: absorb the poise break, do NOT reset the
		# stagger timer (no chain-stunlock).
		h["poise"] = HUSK_POISE
	elif float(h["poise"]) <= 0.0:
		# Poise break interrupts windup/active/recover: telegraph dies too.
		# Stagger respects the enemy cooldown: interrupting active/recover
		# preserves the canon schedule (projected recovery end + cooldown),
		# so stagger is never a shortcut back into windup. Interrupting
		# windup is the player's reward and adds no extra cooldown; an
		# already-running cooldown_until is never shortened either way.
		var swipe := FrameData.row(&"enemy_swipe")
		if h["state"] == &"recover":
			var projected_end := now + maxf(0.0, float(swipe["recovery_s"]) - float(h["t"]))
			h["cooldown_until"] = maxf(float(h["cooldown_until"]),
					projected_end + float(swipe["cooldown_s"]))
		elif h["state"] == &"active":
			var projected_end := now + maxf(0.0, float(swipe["active_s"]) - float(h["t"])) \
					+ float(swipe["recovery_s"])
			h["cooldown_until"] = maxf(float(h["cooldown_until"]),
					projected_end + float(swipe["cooldown_s"]))
		_release_token(h)
		h["state"] = &"stagger"
		h["t"] = 0.0
		h["poise"] = HUSK_POISE
		h["telegraph"] = {}
		_emit(&"husk_stagger", {"id": id, "pos": h["pos"],
				"cooldown_until": h["cooldown_until"]})


func apply_hit_to_elyra(damage: float, knockback: Vector2, source: StringName = &"") -> bool:
	# Hurt invulnerability: a hit landing inside the window is ignored
	# entirely (no damage, no hurt-timer reset) — traps/projectiles and
	# overlapping sources cannot stunlock Elyra.
	if _e["state"] == &"dead" or is_elyra_invulnerable():
		return false
	_apply_slash3_cooldown() # hurt-interrupting slash 3 keeps its cooldown
	_e["invuln_until"] = now + ELYRA_HURT_INVULN_S
	_e["hp"] = float(_e["hp"]) - damage
	_e["kb"] = knockback
	var hitstop := float(FrameData.row(source).get("hitstop_s", 0.0)) if source != &"" else 0.0
	if hitstop > 0.0:
		hitstop_remaining = maxf(hitstop_remaining, hitstop)
	_emit(&"elyra_hit", {"damage": damage, "hp": _e["hp"], "source": source,
			"knockback": knockback, "hitstop_s": hitstop})
	if float(_e["hp"]) <= 0.0:
		_e["state"] = &"dead"
		_emit(&"elyra_dead", {"pos": _e["pos"]})
	else:
		_e["state"] = &"hurt" # interrupts slash/dash recovery
		_e["action"] = &""
		_e["t"] = 0.0
	return true


# ---------------------------------------------------------------------- husk
func _release_token(h: Dictionary) -> void:
	if bool(h["has_token"]):
		h["has_token"] = false
		_tokens.release(StringName("husk_%d" % int(h["id"])), now)


func _tick_husk(h: Dictionary, dt: float) -> void:
	if h["state"] == &"dead":
		return
	_apply_knockback(h, dt)
	var row := FrameData.row(&"enemy_swipe")
	var to_elyra: Vector2 = (_e["pos"] as Vector2) - (h["pos"] as Vector2)
	var dist := to_elyra.length()
	match h["state"]:
		&"idle":
			if dist <= HUSK_AGGRO_RANGE and _e["state"] != &"dead" \
					and now >= float(h["disengage_until"]):
				h["state"] = &"approach"
				_emit(&"husk_aggro", {"id": h["id"]})
		&"approach":
			if _e["state"] == &"dead":
				h["state"] = &"idle" # never chase a dead Elyra
				h["elev_blocked_t"] = 0.0
				return
			if dist > 0.0001:
				h["facing"] = to_elyra.normalized()
			var dz_blocked := absf(float(h["z"]) - float(_e["z"])) > ELEV_TOL
			if dist > HUSK_ATTACK_RANGE:
				h["elev_blocked_t"] = 0.0
				_move_actor(h, (h["facing"] as Vector2) * HUSK_SPEED * dt)
			elif dz_blocked:
				# Elevation stalemate fix: at range but a cliff level away,
				# do not freeze. Orbit Elyra tangentially searching for a
				# stair/terrace route (the integrator's move_resolver /
				# set_husk_z updates z as it crosses one; the moment dz is
				# within tolerance the normal windup path resumes). After a
				# full search sweep with no route, disengage briefly and
				# retry instead of standing at the cliff foot forever.
				h["elev_blocked_t"] = float(h["elev_blocked_t"]) + dt
				if float(h["elev_blocked_t"]) >= HUSK_ELEV_REPOSITION_S:
					h["elev_blocked_t"] = 0.0
					h["disengage_until"] = now + HUSK_DISENGAGE_S
					h["state"] = &"idle"
					_emit(&"husk_disengage", {"id": h["id"],
							"reason": &"elevation", "pos": h["pos"]})
				else:
					var tangent := Vector2(-(h["facing"] as Vector2).y,
							(h["facing"] as Vector2).x) * float(h["orbit_sign"])
					_move_actor(h, tangent * HUSK_SPEED * dt)
			elif now >= float(h["cooldown_until"]):
				h["elev_blocked_t"] = 0.0
				# Attack token: one husk attacks at a time (+0.30 s gap).
				if _tokens.request(StringName("husk_%d" % int(h["id"])), now):
					h["has_token"] = true
					_start_windup(h)
				# else: hold at range, facing Elyra, until token frees
		&"windup":
			h["t"] = float(h["t"]) + dt
			if float(h["t"]) >= float(row["startup_s"]): # == telegraph_s 0.65
				h["state"] = &"active"
				h["t"] = 0.0
				h["hit_done"] = false
				h["evaded_sent"] = false
				_emit(&"husk_active", {"id": h["id"], "telegraph": (h["telegraph"] as Dictionary).duplicate()})
		&"active":
			h["t"] = float(h["t"]) + dt
			if not bool(h["hit_done"]) and _e["state"] != &"dead" \
					and would_damage(h["telegraph"], _e["pos"], float(_e["z"])):
				if is_elyra_iframe():
					if not bool(h["evaded_sent"]):
						h["evaded_sent"] = true
						_emit(&"elyra_evaded", {"id": h["id"], "pos": _e["pos"]})
					# not resolved: if i-frames end inside the volume
					# while still active, the hit can still land
				elif is_elyra_invulnerable():
					# Post-hit invulnerability: this swing whiffs outright
					# (resolved, no evaded event — that is dash-only).
					h["hit_done"] = true
				else:
					h["hit_done"] = true
					var kb_dir: Vector2 = (h["telegraph"]["dir"] as Vector2)
					apply_hit_to_elyra(HUSK_DAMAGE, kb_dir * HUSK_KNOCKBACK,
							&"enemy_swipe")
			if float(h["t"]) >= float(row["active_s"]):
				h["state"] = &"recover"
				h["t"] = 0.0
		&"recover":
			h["t"] = float(h["t"]) + dt
			if float(h["t"]) >= float(row["recovery_s"]):
				h["cooldown_until"] = now + float(row["cooldown_s"])
				h["telegraph"] = {}
				_release_token(h)
				h["state"] = &"approach"
				h["t"] = 0.0
		&"stagger":
			h["t"] = float(h["t"]) + dt
			if float(h["t"]) >= HUSK_STAGGER_S:
				h["state"] = &"approach"
				h["t"] = 0.0


func _start_windup(h: Dictionary) -> void:
	# Telegraph is snapshotted NOW (origin/dir/z locked): stepping out of
	# the RED shape during the 0.65 s windup is a real dodge.
	h["state"] = &"windup"
	h["t"] = 0.0
	h["telegraph"] = make_telegraph(h["shape"], h["pos"], h["facing"],
			float(h["z"]))
	_emit(&"telegraph_start", {"id": h["id"], "telegraph": (h["telegraph"] as Dictionary).duplicate(),
			"telegraph_s": float(FrameData.row(&"enemy_swipe")["telegraph_s"])})


func _separate_husks(dt: float) -> void:
	for i in _husks.size():
		for j in range(i + 1, _husks.size()):
			var a := _husks[i]
			var b := _husks[j]
			if a["state"] == &"dead" or b["state"] == &"dead":
				continue
			var delta: Vector2 = (b["pos"] as Vector2) - (a["pos"] as Vector2)
			var d := delta.length()
			if d > 0.0001 and d < 0.7:
				var push := delta.normalized() * (0.7 - d) * 2.0 * dt
				_move_actor(a, -push)
				_move_actor(b, push)
