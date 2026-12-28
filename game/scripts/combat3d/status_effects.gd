class_name Combat3DStatus
extends RefCounted
## Status buildup/trigger/stacking (Playbook 76 §1-3,6). One job each,
## buildup before trigger, refresh stacking, decay after a quiet
## window, max 3 icons shown (priority control > vuln > DoT).
## Deterministic: tick(delta) returns DoT damage for the owner to apply.

enum Kind { BURN, SEVER, EXPOSED, SLOW } # DoT, DoT, vuln, control

const DEFS := {
	Kind.BURN: {"threshold": 100.0, "duration": 4.0, "dot_dps": 6.0,
			"priority": 1},
	Kind.SEVER: {"threshold": 100.0, "duration": 5.0, "dot_dps": 4.0,
			"priority": 1},
	Kind.EXPOSED: {"threshold": 100.0, "duration": 6.0, "dot_dps": 0.0,
			"priority": 2}, # +25% damage taken while active
	Kind.SLOW: {"threshold": 100.0, "duration": 3.0, "dot_dps": 0.0,
			"priority": 3}, # 45% move-speed cut while active
}
const DECAY_QUIET := 4.0 ## s before buildup decays (76 §2 proposal)
const DECAY_RATE := 25.0 ## buildup/s once decaying
const EXPOSED_MULT := 1.25
const SLOW_MULT := 0.55
const MAX_ICONS := 3

var threshold_mult: float = 1.0 ## elite/boss resist via higher threshold
var _buildup: Dictionary = {} # Kind -> float
var _active: Dictionary = {} # Kind -> seconds left
var _quiet: Dictionary = {} # Kind -> s since last buildup

signal triggered(kind: int)
signal expired(kind: int)

## Add buildup; returns true on the hit that triggers the status.
## Refresh law: re-triggering resets duration, never stacks intensity.
func apply(kind: int, amount: float) -> bool:
	if amount <= 0.0 or not is_finite(amount) or not DEFS.has(kind):
		return false
	_quiet[kind] = 0.0
	if _active.has(kind):
		# Sustained pressure refreshes only at full re-buildup.
		_buildup[kind] = float(_buildup.get(kind, 0.0)) + amount
		if float(_buildup[kind]) >= _threshold(kind):
			_buildup[kind] = 0.0
			_active[kind] = float(DEFS[kind]["duration"])
			triggered.emit(kind)
			return true
		return false
	_buildup[kind] = float(_buildup.get(kind, 0.0)) + amount
	if float(_buildup[kind]) >= _threshold(kind):
		_buildup[kind] = 0.0
		_active[kind] = float(DEFS[kind]["duration"])
		triggered.emit(kind)
		return true
	return false

func _threshold(kind: int) -> float:
	return float(DEFS[kind]["threshold"]) * threshold_mult

func is_active(kind: int) -> bool:
	return _active.has(kind)

func buildup_frac(kind: int) -> float:
	if _active.has(kind):
		return 1.0
	return clampf(float(_buildup.get(kind, 0.0)) / _threshold(kind),
			0.0, 1.0)

func damage_taken_mult() -> float:
	return EXPOSED_MULT if is_active(Kind.EXPOSED) else 1.0

func move_speed_mult() -> float:
	return SLOW_MULT if is_active(Kind.SLOW) else 1.0

## Icon kinds to render, priority-ordered, capped (76 §6).
func shown_icons() -> Array:
	var kinds := _active.keys()
	kinds.sort_custom(func(a: int, b: int) -> bool:
		return int(DEFS[a]["priority"]) > int(DEFS[b]["priority"]))
	return kinds.slice(0, MAX_ICONS)

func clear() -> void:
	_buildup.clear()
	_active.clear()
	_quiet.clear()

## Advance timers; returns aggregate DoT damage this step.
func tick(delta: float) -> float:
	if delta <= 0.0 or not is_finite(delta):
		return 0.0
	var dot := 0.0
	for kind in _active.keys():
		dot += float(DEFS[kind]["dot_dps"]) * delta
		_active[kind] = float(_active[kind]) - delta
		if float(_active[kind]) <= 0.0:
			_active.erase(kind)
			expired.emit(kind)
	for kind in _buildup.keys():
		if float(_buildup[kind]) <= 0.0:
			continue
		_quiet[kind] = float(_quiet.get(kind, 0.0)) + delta
		if float(_quiet[kind]) >= DECAY_QUIET:
			_buildup[kind] = maxf(float(_buildup[kind])
					- DECAY_RATE * delta, 0.0)
	return dot
