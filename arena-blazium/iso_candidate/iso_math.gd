class_name IsoMath
extends RefCounted
## Eclipsia ISO LOCK (user 2026-12-30): true 2:1 isometric, Cainos art style adapted.
## Grid space: x east, y south (floats, tile units). z = elevation level (float).
## Screen: diamond tile 64x32 (2 Cainos 32px tiles wide). One elevation level = 32px up.
## All gameplay (movement, collision, telegraphs) lives in GRID space; only
## rendering converts to screen. That keeps combat readable and touch honest.

const TILE_W := 64.0
const TILE_H := 32.0
const LEVEL_H := 32.0
const HALF_W := TILE_W * 0.5
const HALF_H := TILE_H * 0.5

# 8 facing directions in grid space, index 0 = east, counter-clockwise in grid.
const DIRS8: Array[Vector2] = [
	Vector2(1, 0), Vector2(1, -1), Vector2(0, -1), Vector2(-1, -1),
	Vector2(-1, 0), Vector2(-1, 1), Vector2(0, 1), Vector2(1, 1),
]
const DIR_NAMES: Array[String] = ["E", "NE", "N", "NW", "W", "SW", "S", "SE"]


static func grid_to_screen(g: Vector2, z: float = 0.0) -> Vector2:
	return Vector2((g.x - g.y) * HALF_W, (g.x + g.y) * HALF_H - z * LEVEL_H)


static func screen_to_grid(s: Vector2, z: float = 0.0) -> Vector2:
	var sy := s.y + z * LEVEL_H
	return Vector2((s.x / HALF_W + sy / HALF_H) * 0.5, (sy / HALF_H - s.x / HALF_W) * 0.5)


## Screen-space stick/keyboard vector -> grid-space move direction (normalized).
## Pushing "up" on screen walks north-west in grid terms but visually up: correct.
static func screen_dir_to_grid_dir(d: Vector2) -> Vector2:
	if d.length_squared() < 0.0001:
		return Vector2.ZERO
	var g := Vector2(d.x / HALF_W + d.y / HALF_H, d.y / HALF_H - d.x / HALF_W)
	return g.normalized() * minf(d.length(), 1.0) # keep analog magnitude


static func grid_dir_to_screen_dir(g: Vector2) -> Vector2:
	if g.length_squared() < 0.0001:
		return Vector2.ZERO
	return Vector2((g.x - g.y) * HALF_W, (g.x + g.y) * HALF_H).normalized()


## Facing index 0..7 from a grid direction (for 8-dir sprites, author 5 + mirror).
static func facing8(grid_dir: Vector2) -> int:
	if grid_dir.length_squared() < 0.0001:
		return 6 # S, idle facing camera-ish
	var best := 0
	var best_dot := -2.0
	var n := grid_dir.normalized()
	for i in DIRS8.size():
		var d := n.dot(DIRS8[i].normalized())
		if d > best_dot:
			best_dot = d
			best = i
	return best


## Y-sort depth: painter order by (x+y), elevation breaks ties upward-drawn later.
## Multiply into z_index with headroom; actors use depth_key + small bias.
static func depth_key(g: Vector2, z: float = 0.0) -> int:
	return int(round((g.x + g.y) * 100.0 - z * 200.0)) # screen-base-y order: higher z = behind


## Diamond (tile footprint) polygon in screen space for a grid cell centre.
static func diamond_points(g: Vector2, z: float = 0.0, grow: float = 0.0) -> PackedVector2Array:
	var c := grid_to_screen(g, z)
	var hw := HALF_W + grow
	var hh := HALF_H + grow * 0.5
	return PackedVector2Array([
		c + Vector2(0, -hh), c + Vector2(hw, 0), c + Vector2(0, hh), c + Vector2(-hw, 0),
	])


## Cliff face quad under the south-east or south-west edge of a raised cell.
## side: 0 = SE edge (right-down), 1 = SW edge (left-down). drop in levels.
static func cliff_face_points(g: Vector2, z: float, side: int, drop: float = 1.0) -> PackedVector2Array:
	var c := grid_to_screen(g, z)
	var down := Vector2(0, drop * LEVEL_H)
	if side == 0: # SE: east corner -> south corner
		var a := c + Vector2(HALF_W, 0)
		var b := c + Vector2(0, HALF_H)
		return PackedVector2Array([a, b, b + down, a + down])
	var a2 := c + Vector2(0, HALF_H) # SW: south corner -> west corner
	var b2 := c + Vector2(-HALF_W, 0)
	return PackedVector2Array([a2, b2, b2 + down, a2 + down])
