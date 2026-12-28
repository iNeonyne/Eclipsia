class_name AudioDuckController
extends Node
## Bus-level ducking for controller-owned profiles only (ultimate/pause/
## death; dialogue/telegraph are AudioWiring player-level — refusing them
## here prevents double-duck pumping, Playbook 14 §5.3). Captures each
## bus's base dB on first acquire, applies stacked offset (capped in the
## registry), restores exactly on release. Attack/release smoothed in
## update(delta) so headless tests are deterministic; _process drives it
## in game. Day/night/dynamic-light audio states: roadmap only, not here.

signal duck_changed(active_profiles: Array)

var _active: Dictionary = {} ## profile -> seconds left (-1 = held)
var _base_db: Dictionary = {} ## bus -> captured base dB
var _current_db: Dictionary = {} ## bus -> current applied offset
var _last_release_s := 0.0 ## slowest release of profiles let go this fade


func _init() -> void:
	# Pause duck must run while the tree is paused (14 §5.3).
	process_mode = Node.PROCESS_MODE_ALWAYS


func _process(delta: float) -> void:
	update(delta)


## Hold (seconds < 0) or timed-duck a profile. False for unknown or
## wiring-owned profiles.
func acquire(profile: StringName, seconds: float = -1.0) -> bool:
	var p: Dictionary = AudioEventRegistry.DUCK_PROFILES.get(profile, {})
	if p.is_empty() or bool(p.get("wiring_owned", false)):
		return false
	if is_nan(seconds):
		return false ## NaN countdown never expires: duck held forever
	_active[profile] = -1.0 if is_inf(seconds) else seconds
	_capture_bases(p)
	duck_changed.emit(_active.keys())
	return true


func release(profile: StringName) -> void:
	if _active.erase(profile):
		_note_release(profile)
		duck_changed.emit(_active.keys())


func release_all() -> void:
	if not _active.is_empty():
		for profile: StringName in _active:
			_note_release(profile)
		_active.clear()
		duck_changed.emit([])


func _note_release(profile: StringName) -> void:
	# Slowest released profile governs the fade back. Taking the last
	# one let release_all(death 1.5 s + pause 0.4 s) release at 0.4 s.
	_last_release_s = maxf(_last_release_s,
		float((AudioEventRegistry.DUCK_PROFILES.get(
			profile, {}) as Dictionary).get("release_s", 0.8)))


func is_active(profile: StringName) -> bool:
	return _active.has(profile)


func active_profiles() -> Array:
	return _active.keys()


## Current applied offset (dB, <= 0) for a bus; 0 when unducked.
func offset_db(bus: String) -> float:
	return float(_current_db.get(bus, 0.0))


func target_offset_db(bus: String) -> float:
	return AudioEventRegistry.stacked_offset_db(_active.keys(), bus)


func update(delta: float) -> void:
	if is_nan(delta) or delta <= 0.0:
		return ## NaN delta would poison every bus offset
	delta = minf(delta, 10.0)
	# Lazy capture: a profile acquired before its bus existed (pause
	# panel before AudioWiring) must apply once the bus appears,
	# not silently no-op for its whole hold.
	for profile: StringName in _active:
		_capture_bases(AudioEventRegistry.DUCK_PROFILES[profile])
	for profile: StringName in _active.keys():
		var left := float(_active[profile])
		if left >= 0.0:
			left -= delta
			if left <= 0.0:
				_active.erase(profile)
				_note_release(profile)
				duck_changed.emit(_active.keys())
			else:
				_active[profile] = left
	for bus: String in _base_db.keys():
		_absorb_external_change(bus)
		var target := target_offset_db(bus)
		var cur := offset_db(bus)
		if is_equal_approx(cur, target):
			if is_equal_approx(target, 0.0):
				# Released before any update: drop the captured base
				# or the next acquire would restore a stale volume.
				_base_db.erase(bus)
				_current_db.erase(bus)
			continue
		# Attack uses the fastest active profile, release the slowest, so
		# stacked ducks bite quickly and let go gently.
		var rate_s := _rate_seconds(target < cur)
		# Exponential approach (rate_s = time constant); no dB/s floor:
		# the old delta*30 floor released a -10 dB death duck in ~0.3 s
		# regardless of its 1.5 s release profile.
		var step := absf(target - cur) * clampf(delta / maxf(rate_s, 0.01), 0.0, 1.0) \
			if delta < rate_s else absf(target - cur)
		var next := move_toward(cur, target, step)
		if absf(next - target) < 0.05:
			next = target
		_current_db[bus] = next
		_apply(bus, next)
		if is_equal_approx(next, 0.0) and target == 0.0:
			_base_db.erase(bus) ## next acquire re-captures (HUD may have moved it)
			_current_db.erase(bus)
	if _active.is_empty() and _base_db.is_empty():
		_last_release_s = 0.0 ## fade settled; next release starts fresh


func _rate_seconds(attacking: bool) -> float:
	var key := "attack_s" if attacking else "release_s"
	var best := 0.4 if attacking else _last_release_s
	var first := true
	for profile: StringName in _active:
		var v := float((AudioEventRegistry.DUCK_PROFILES[profile] as Dictionary).get(key, best))
		if first:
			best = v
			first = false
		else:
			best = minf(best, v) if attacking else maxf(best, v)
	if not attacking and not _active.is_empty():
		best = maxf(best, _last_release_s) if _last_release_s > 0.0 else best
	return best


## If HUD/settings moved a bus while ducked, shift the captured base
## by the same amount instead of stomping the user's change on apply.
func _absorb_external_change(bus: String) -> void:
	var idx := AudioServer.get_bus_index(bus)
	if idx < 0 or not _base_db.has(bus):
		return
	var expected := float(_base_db[bus]) + offset_db(bus)
	var actual := AudioServer.get_bus_volume_db(idx)
	if absf(actual - expected) > 0.01:
		_base_db[bus] = float(_base_db[bus]) + (actual - expected)


func _capture_bases(profile: Dictionary) -> void:
	for bus: String in profile:
		if bus in ["attack_s", "release_s", "wiring_owned"] or _base_db.has(bus):
			continue
		var idx := AudioServer.get_bus_index(bus)
		if idx >= 0:
			_base_db[bus] = AudioServer.get_bus_volume_db(idx)
			if not _current_db.has(bus):
				_current_db[bus] = 0.0


func _apply(bus: String, offset: float) -> void:
	var idx := AudioServer.get_bus_index(bus)
	if idx >= 0 and _base_db.has(bus):
		AudioServer.set_bus_volume_db(idx, float(_base_db[bus]) + offset)
