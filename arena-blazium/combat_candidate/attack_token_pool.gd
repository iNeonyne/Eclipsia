extends RefCounted
## Attack token: ONE attacker at a time (Chapter 1 candidate default, stricter
## than the 2-3 melee starting point in gamedev-craft-encounters), with a
## 0.30 s gap after a token is released before the next attack may start.

var max_attackers: int = 1
var gap_seconds: float = 0.30
var _holders: Dictionary = {}  # StringName -> true
var _next_start_at: float = 0.0


func request(attacker_id: StringName, now: float) -> bool:
	if _holders.has(attacker_id):
		return true
	if _holders.size() >= max_attackers:
		return false
	if now < _next_start_at:
		return false
	_holders[attacker_id] = true
	return true


func release(attacker_id: StringName, now: float) -> void:
	if _holders.erase(attacker_id):
		_next_start_at = now + gap_seconds


func holder_count() -> int:
	return _holders.size()


func next_start_at() -> float:
	return _next_start_at
