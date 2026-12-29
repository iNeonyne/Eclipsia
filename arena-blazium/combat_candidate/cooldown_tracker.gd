extends RefCounted
## Cooldowns as data + signals (ability-system pattern, fresh code).
## HUD binds to signals; no per-frame polling of cooldown state by UI.

signal cooldown_started(ability_id: StringName, duration: float)
signal cooldown_finished(ability_id: StringName)

var _left: Dictionary = {}  # StringName -> seconds remaining


func start(ability_id: StringName, duration: float) -> bool:
	if duration <= 0.0 or _left.has(ability_id):
		return false
	_left[ability_id] = duration
	cooldown_started.emit(ability_id, duration)
	return true


func is_ready(ability_id: StringName) -> bool:
	return not _left.has(ability_id)


func remaining(ability_id: StringName) -> float:
	return float(_left.get(ability_id, 0.0))


func advance(delta: float) -> void:
	for ability_id in _left.keys():
		_left[ability_id] = float(_left[ability_id]) - delta
		if float(_left[ability_id]) <= 0.0:
			_left.erase(ability_id)
			cooldown_finished.emit(ability_id)
