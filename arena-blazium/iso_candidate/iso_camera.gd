class_name IsoCamera
extends RefCounted
## Follow camera in screen space: smooth lerp, velocity lookahead, bounds clamp,
## small shake. Zoom integer steps only (pixel art): 1x/2x/3x display tiers.
var pos := Vector2.ZERO
var zoom := 2.0
var bounds := Rect2(-2000, -1200, 4000, 2400)
var shake := 0.0
var _shake_t := 0.0


func update(delta: float, target_screen: Vector2, target_vel_screen: Vector2) -> Vector2:
	var goal := target_screen + target_vel_screen * 0.35 # lookahead
	var k := 1.0 - exp(-6.0 * delta) # frame-rate independent smoothing
	pos = pos.lerp(goal, k)
	pos.x = clampf(pos.x, bounds.position.x, bounds.position.x + bounds.size.x)
	pos.y = clampf(pos.y, bounds.position.y, bounds.position.y + bounds.size.y)
	_shake_t += delta
	if shake > 0.0:
		shake = maxf(0.0, shake - delta * 30.0)
	return pos + shake_offset()


func shake_offset() -> Vector2:
	if shake <= 0.0:
		return Vector2.ZERO
	return Vector2(sin(_shake_t * 70.0), cos(_shake_t * 83.0)) * shake


func add_shake(amount: float) -> void:
	shake = minf(shake + amount, 8.0) # cap: mobile readability


func set_zoom_tier(tier: int) -> void:
	zoom = clampf(float(tier), 1.0, 3.0)
