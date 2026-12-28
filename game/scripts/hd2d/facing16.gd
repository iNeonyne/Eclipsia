class_name Hd2dFacing16
extends RefCounted
## 16-sector facing for HD-2D sprite characters in the iso 3D world.
## Playbooks: 01 §11 (sector hysteresis 5-8 deg, feet pivot constant),
## 05 §16D.5 (16-dir hero, 22.5 deg sectors, turn lean), 05 §16E.6
## (preserve clip phase on sector switch).
##
## Sector 0 = "s" (toward camera / down-screen). Sectors increase toward
## screen-east: s, sse, se, ese, e, ene, ne, nne, n, nnw, nw, wnw, w,
## wsw, sw, ssw. Angles are measured in SCREEN space for the locked iso
## camera (yaw 45): a world direction is projected onto the camera's
## ground-plane screen axes, so sprite facing matches what the player
## sees, not world compass points.
##
## Pure logic, no nodes: unit-testable headless (capture_hd2d_ch1.gd
## asserts hysteresis behaviour before capturing).

const SECTORS := 16
const STEP := TAU / 16.0 ## 22.5 deg
const NAMES16: Array[String] = [
	"s", "sse", "se", "ese", "e", "ene", "ne", "nne",
	"n", "nnw", "nw", "wnw", "w", "wsw", "sw", "ssw",
]
const NAMES8: Array[String] = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
## Locked iso camera ground axes (mirror main_3d SCREEN_RIGHT/SCREEN_UP).
const SCREEN_RIGHT := Vector3(0.707107, 0.0, -0.707107)
const SCREEN_UP := Vector3(-0.707107, 0.0, -0.707107)

var hysteresis_deg: float = 6.0 ## 01 §11: 5-8 deg
var sector: int = 0
## Signed angle (rad) from current sector centre to true facing.
## Drives procedural lean so in-between facings still read continuous,
## which matters most when only 8-dir art has landed (odd sectors).
var residual: float = 0.0
var _angle: float = 0.0 ## last true facing angle, screen space
var _has_angle: bool = false


## Screen-space angle of a world direction: 0 = south (down-screen),
## +PI/2 = east (screen right), PI = north, -PI/2 = west.
static func world_to_screen_angle(dir_world: Vector3) -> float:
	var flat := Vector3(dir_world.x, 0.0, dir_world.z)
	if flat.length_squared() < 0.0001:
		return 0.0
	flat = flat.normalized()
	var sx := flat.dot(SCREEN_RIGHT)
	var sy_down := -flat.dot(SCREEN_UP)
	return atan2(sx, sy_down)


## Inverse of world_to_screen_angle (capture/tests: drive a sector).
static func screen_angle_to_world(angle: float) -> Vector3:
	var sx := sin(angle)
	var sy_down := cos(angle)
	return (SCREEN_RIGHT * sx - SCREEN_UP * sy_down).normalized()


static func nearest_sector(angle: float) -> int:
	return int(floor(angle / STEP + 0.5)) % SECTORS if angle >= 0.0 \
		else (SECTORS - int(floor(-angle / STEP + 0.5)) % SECTORS) % SECTORS


static func sector_center(s: int) -> float:
	var a := float(s % SECTORS) * STEP
	return a - TAU if a > PI else a


static func angle_diff(a: float, b: float) -> float:
	return wrapf(a - b, -PI, PI)


## Feed a world facing/movement direction. Returns true if sector changed.
## Switches only once the true angle passes the sector boundary plus
## hysteresis, so boundary-hugging input never flickers the sprite row.
func update_world(dir_world: Vector3) -> bool:
	if Vector3(dir_world.x, 0.0, dir_world.z).length_squared() < 0.0001:
		return false
	return update_angle(world_to_screen_angle(dir_world))


func update_angle(angle: float) -> bool:
	_angle = angle
	var changed := false
	if not _has_angle:
		sector = nearest_sector(angle)
		_has_angle = true
		changed = true
	elif absf(angle_diff(angle, sector_center(sector))) \
			> STEP * 0.5 + deg_to_rad(hysteresis_deg):
		var next := nearest_sector(angle)
		changed = next != sector
		sector = next
	residual = angle_diff(angle, sector_center(sector))
	return changed


## Snap without hysteresis (spawn, cutscene, capture).
func snap_world(dir_world: Vector3) -> void:
	_has_angle = false
	update_world(dir_world)


func name16() -> String:
	return NAMES16[sector]


## Nearest landed 8-dir row for this sector (fallback art mapping).
func name8() -> String:
	return NAMES8[int(round(float(sector) / 2.0)) % 8]


func is_odd_sector() -> bool:
	return sector % 2 == 1


## Procedural body lean (rad) toward the true facing. Odd sectors on
## 8-dir fallback sit 22.5 deg off their art row, so they lean harder;
## that plus a slight squash is what makes 16 steps visible pre-16dir-art.
func lean_rad(using_fallback8: bool) -> float:
	# Odd sectors on 8-dir art lean harder (plus controller squash);
	# controller lerps lean, so sector switches never snap the body.
	var gain := 0.55 if using_fallback8 and is_odd_sector() else 0.38
	return clampf(residual, -STEP, STEP) * gain


## Screen-space facing unit vector (x right, y down) for crystal/VFX aim.
func screen_dir() -> Vector2:
	return Vector2(sin(_angle), cos(_angle))
