class_name Combat3DInputBuffer
extends RefCounted
## 200 ms timestamped input buffer (canon / Playbook 07,77).
## Time is injected (msec) so tests are deterministic; live code passes
## Time.get_ticks_msec(). A buffered action re-evaluates its target at
## execution, not at press (77 §1) — this class only stores intent.

const BUFFER_MSEC := 200

var _entries: Dictionary = {} # StringName -> int press_msec

func push(action: StringName, now_msec: int) -> void:
	_entries[action] = now_msec

func has(action: StringName, now_msec: int) -> bool:
	if not _entries.has(action):
		return false
	var age := now_msec - int(_entries[action])
	# Negative age = press stamped in the future (clock wrap / bad
	# injection): never a valid buffered press, and it must not stay
	# valid forever waiting for time to catch up.
	if age < 0 or age > BUFFER_MSEC:
		_entries.erase(action)
		return false
	return true

## Consume if still inside the window; returns true exactly once.
func consume(action: StringName, now_msec: int) -> bool:
	if not has(action, now_msec):
		return false
	_entries.erase(action)
	return true

func clear() -> void:
	_entries.clear()
