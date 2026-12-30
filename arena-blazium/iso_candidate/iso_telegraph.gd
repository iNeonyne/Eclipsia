class_name IsoTelegraph
extends RefCounted
## Diamond telegraphs: a square in grid space renders as a diamond on screen.
## RED only, shape + colour (colourblind-safe), fill alpha pulses, edge bright.
const IsoMathScript := preload("res://iso_candidate/iso_math.gd")
const RED := Color(0.92, 0.08, 0.10)
const RED_FILL := Color(0.92, 0.08, 0.10, 0.28)


## Screen polygon for a diamond telegraph centred at grid `centre`, grid
## half-extent `r` (Chebyshev). Corners are grid offsets (+-r,+-r).
static func diamond_polygon(centre: Vector2, r: float, z: float = 0.0) -> PackedVector2Array:
	return PackedVector2Array([
		IsoMathScript.grid_to_screen(centre + Vector2(r, r), z),
		IsoMathScript.grid_to_screen(centre + Vector2(r, -r), z),
		IsoMathScript.grid_to_screen(centre + Vector2(-r, -r), z),
		IsoMathScript.grid_to_screen(centre + Vector2(-r, r), z),
	])


static func contains(centre: Vector2, r: float, point_grid: Vector2) -> bool:
	var d := point_grid - centre
	return maxf(absf(d.x), absf(d.y)) <= r


## Lane telegraph along a grid direction: rectangle in grid, slanted band screen.
static func lane_polygon(origin: Vector2, grid_dir: Vector2, length: float, half_width: float, z: float = 0.0) -> PackedVector2Array:
	var f := grid_dir.normalized()
	var side := Vector2(-f.y, f.x) * half_width
	var end := origin + f * length
	return PackedVector2Array([
		IsoMathScript.grid_to_screen(origin + side, z),
		IsoMathScript.grid_to_screen(end + side, z),
		IsoMathScript.grid_to_screen(end - side, z),
		IsoMathScript.grid_to_screen(origin - side, z),
	])


static func lane_contains(origin: Vector2, grid_dir: Vector2, length: float, half_width: float, point_grid: Vector2) -> bool:
	if grid_dir.length_squared() < 0.0001:
		return false
	var f := grid_dir.normalized()
	var rel := point_grid - origin
	var along := rel.dot(f)
	var across := absf(rel.dot(Vector2(-f.y, f.x)))
	return along >= 0.0 and along <= length and across <= half_width


## Pulse alpha 0..1 over windup; final 15% flashes solid (dodge-now cue).
static func pulse(progress: float) -> float:
	if progress >= 0.85:
		return 1.0
	return minf(0.8, 0.6 + 0.2 * sin(progress * PI * 4.0)) # never solid before final cue
