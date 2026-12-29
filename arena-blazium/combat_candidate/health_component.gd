extends Node
## HP + i-frames. Damage only enters via take_damage(DamageData-like);
## never `health -= n` from outside. HUD listens to signals (hud-system pattern).

signal health_changed(current: float, maximum: float)
signal died
signal damage_blocked_by_iframes(source_id: StringName)

var max_health: float = 100.0
var health: float = 100.0
var iframe_seconds: float = 0.60
var _iframes_left: float = 0.0
var _dead: bool = false


func setup(p_max: float, p_iframes: float = 0.60) -> void:
	max_health = p_max
	health = p_max
	iframe_seconds = p_iframes
	_iframes_left = 0.0
	_dead = false


func is_invincible() -> bool:
	return _iframes_left > 0.0


func is_dead() -> bool:
	return _dead


## Deterministic tick so headless tests need no frame waits.
func advance(delta: float) -> void:
	_iframes_left = maxf(0.0, _iframes_left - delta)


func _process(delta: float) -> void:
	advance(delta)


## Returns true only if damage was applied.
func take_damage(data) -> bool:
	if _dead or data == null or not data.is_valid():
		return false
	if is_invincible():
		damage_blocked_by_iframes.emit(data.source_id)
		return false
	health = maxf(0.0, health - data.amount)
	_iframes_left = iframe_seconds
	health_changed.emit(health, max_health)
	if health <= 0.0:
		_dead = true
		died.emit()
	return true
