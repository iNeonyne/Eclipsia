extends RefCounted
## RED telegraph geometry: shape + colour, never colour alone.
## The wedge drawn is exactly the wedge tested by contains_point() and used
## for the hitbox polygon, so warning geometry == real damage volume.
## Ground ellipse is squashed (ry = 0.45*rx) for the high top-down camera.

const RED := Color(1.0, 0.08, 0.08)
const RED_FILL := Color(1.0, 0.08, 0.08, 0.28)
const ELLIPSE_SQUASH := 0.45


static func ellipse_ring_points(radius_x: float, segments: int = 48) -> PackedVector2Array:
	var pts := PackedVector2Array()
	for i in segments:
		var a := TAU * float(i) / float(segments)
		pts.append(Vector2(cos(a) * radius_x, sin(a) * radius_x * ELLIPSE_SQUASH))
	return pts


## Wedge in local space, facing +X, origin at the attacker.
static func wedge_points(length: float, half_angle_deg: float,
		segments: int = 24) -> PackedVector2Array:
	var pts := PackedVector2Array()
	pts.append(Vector2.ZERO)
	var half := deg_to_rad(half_angle_deg)
	for i in segments + 1:
		var a := lerpf(-half, half, float(i) / float(segments))
		pts.append(Vector2(cos(a), sin(a) * ELLIPSE_SQUASH) * length)
	return pts


## Fill that grows with windup progress and reaches full shape exactly on
## the hit frame (progress == 1.0 at end of windup).
static func wedge_fill_points(length: float, half_angle_deg: float,
		progress: float) -> PackedVector2Array:
	return wedge_points(length * clampf(progress, 0.0, 1.0), half_angle_deg)


static func contains_point(local_point: Vector2, length: float,
		half_angle_deg: float) -> bool:
	# Undo the ground squash, then test radius + angle in round space.
	var p := Vector2(local_point.x, local_point.y / ELLIPSE_SQUASH)
	if p.length() > length or p.length() < 0.001:
		return p.length() <= length
	return absf(angle_difference(0.0, p.angle())) <= deg_to_rad(half_angle_deg)
