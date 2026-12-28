class_name SysStatus
extends RefCounted
## Status buildup/trigger/stack/cleanse (76). Buildup before trigger
## (fairness), one declared stack rule per status, hard caps, cleanse
## is separate from HP healing (96). Combat applies tick effects;
## this owns state only. Boss rule hook: caller scales buildup.

var _buildup: Dictionary = {} # id -> float
var _active: Dictionary = {} # id -> {stacks, remaining}


## Add buildup; returns true on the frame it triggers.
func apply_buildup(id: String, amount: float, immune_tags: Array = []) -> bool:
	var d: Dictionary = SysBalance.STATUSES.get(id, {})
	if d.is_empty() or not is_finite(amount) or amount <= 0.0:
		return false ## NaN slips past <= and would trigger instantly.
	for t: Variant in d.get("immune_tags", []):
		if t in immune_tags:
			return false
	var total := float(_buildup.get(id, 0.0)) + amount
	if total < float(d["threshold"]):
		_buildup[id] = total
		return false
	_buildup[id] = 0.0
	_trigger(id, d)
	return true


func _trigger(id: String, d: Dictionary) -> void:
	var cap := int(d["stack_cap"])
	var cur: Dictionary = _active.get(id, {"stacks": 0, "remaining": 0.0})
	match String(d["stack_rule"]):
		"stack_intensity", "independent":
			cur["stacks"] = mini(int(cur["stacks"]) + 1, cap)
			cur["remaining"] = float(d["duration"])
		"stack_duration":
			cur["stacks"] = maxi(int(cur["stacks"]), 1)
			cur["remaining"] = minf(float(cur["remaining"])
				+ float(d["duration"]), float(d["duration"]) * cap)
		_: # refresh / replace_stronger (single strength tier in data)
			cur["stacks"] = maxi(int(cur["stacks"]), 1)
			cur["remaining"] = float(d["duration"])
	_active[id] = cur


func is_active(id: String) -> bool:
	return _active.has(id)


func stacks(id: String) -> int:
	return int((_active.get(id, {}) as Dictionary).get("stacks", 0))


func buildup_fraction(id: String) -> float:
	var d: Dictionary = SysBalance.STATUSES.get(id, {})
	if d.is_empty():
		return 0.0
	return clampf(float(_buildup.get(id, 0.0)) / float(d["threshold"]), 0.0, 1.0)


## Advance timers; returns ids that expired this tick.
func tick(delta: float) -> Array[String]:
	var expired: Array[String] = []
	if not is_finite(delta) or delta <= 0.0:
		return expired ## NaN/negative delta must not wedge/extend.
	for id: String in _active.keys():
		_active[id]["remaining"] = float(_active[id]["remaining"]) - delta
		if float(_active[id]["remaining"]) <= 0.0:
			_active.erase(id)
			expired.append(id)
	return expired


## Cleanse by rule tag (e.g. "sanctuary_or_tonic" matches "tonic" via
## substring contract in data); max_count caps rest-clears-one (78).
## Returns ids cleansed. Never touches HP (96 split).
func cleanse(rule_token: String, max_count: int = 99) -> Array[String]:
	var done: Array[String] = []
	for id: String in _active.keys():
		if done.size() >= max_count:
			break
		var rule := String(SysBalance.STATUSES[id].get("cleanse", ""))
		if rule_token != "" and rule_token in rule:
			_active.erase(id)
			_buildup[id] = 0.0
			done.append(id)
	return done


func clear_all() -> void:
	_active.clear()
	_buildup.clear()
