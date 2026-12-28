class_name ElyraFacing
extends RefCounted
## Data-driven facing sectors for Elyra HD-2D (Lane 3, candidate).
## Playbooks: 01 iso/HD-2D, 05 rig-animation (16-dir hero, hysteresis,
## phase preserved on switch), 50 isometric, 60 controller.
##
## sector_count is the LOGIC resolution (16 wanted); art_direction_count
## is what art has landed (8 today, 256x384 detailed cell). When lane 1
## lands 16-dir rows (sse/ese/ene/...), set art_direction_count = 16 and
## drop elyra_<name16>_<part>.png beside the 8-dir rows: no code change.
## Until then odd sectors map to the nearest 8-dir row and the residual
## angle drives procedural lean/squash so 16 steps still read.
##
## Sector 0 = "s" (down-screen, toward camera). Angles are SCREEN space
## for the locked iso camera (yaw 45): world dirs are projected onto the
## camera ground axes so the sprite matches what the player sees.

const NAMES16: Array[String] = [
	"s", "sse", "se", "ese", "e", "ene", "ne", "nne",
	"n", "nnw", "nw", "wnw", "w", "wsw", "sw", "ssw",
]
const NAMES8: Array[String] = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const SCREEN_RIGHT := Vector3(0.707107, 0.0, -0.707107)
const SCREEN_UP := Vector3(-0.707107, 0.0, -0.707107)

var sector_count: int = 16 ## logic sectors: 8 or 16
var art_direction_count: int = 8 ## landed art rows: 8 now, 16 later
var hysteresis_deg: float = 6.0
var sector: int = 2 ## start SE (action-pose direction)
var residual: float = 0.0 ## signed rad from sector centre to true facing
var _angle: float = PI * 0.25
var _has_angle: bool = false


func step() -> float:
	return TAU / float(sector_count)


static func world_to_screen_angle(dir_world: Vector3) -> float:
	var flat := Vector3(dir_world.x, 0.0, dir_world.z)
	if flat.length_squared() < 0.0001:
		return 0.0
	flat = flat.normalized()
	return atan2(flat.dot(SCREEN_RIGHT), -flat.dot(SCREEN_UP))


static func screen_angle_to_world(angle: float) -> Vector3:
	return (SCREEN_RIGHT * sin(angle) - SCREEN_UP * cos(angle)).normalized()


static func angle_diff(a: float, b: float) -> float:
	return wrapf(a - b, -PI, PI)


func nearest_sector(angle: float) -> int:
	var n := int(floor(angle / step() + 0.5))
	return ((n % sector_count) + sector_count) % sector_count


func sector_center(s: int) -> float:
	var a := float(((s % sector_count) + sector_count) % sector_count) * step()
	return a - TAU if a > PI else a


## Returns true if the sector changed. Hysteresis stops boundary flicker.
func update_angle(angle: float) -> bool:
	_angle = angle
	var changed := false
	if not _has_angle:
		sector = nearest_sector(angle)
		_has_angle = true
		changed = true
	elif absf(angle_diff(angle, sector_center(sector))) \
			> step() * 0.5 + deg_to_rad(hysteresis_deg):
		var next := nearest_sector(angle)
		changed = next != sector
		sector = next
	residual = angle_diff(angle, sector_center(sector))
	return changed


func update_world(dir_world: Vector3) -> bool:
	if Vector3(dir_world.x, 0.0, dir_world.z).length_squared() < 0.0001:
		return false
	return update_angle(world_to_screen_angle(dir_world))


func snap_world(dir_world: Vector3) -> void:
	_has_angle = false
	update_world(dir_world)


func snap_angle(angle: float) -> void:
	_has_angle = false
	update_angle(angle)


## Logic-sector name (16-dir name when sector_count == 16).
func sector_name() -> String:
	if sector_count == 16:
		return NAMES16[sector]
	return NAMES8[sector % 8]


## Art row to load today: exact row if art covers it, else nearest 8.
func art_name() -> String:
	if art_direction_count >= sector_count:
		return sector_name()
	if sector_count == 16:
		return NAMES8[int(round(float(sector) / 2.0)) % 8]
	return NAMES8[sector % 8]


func using_fallback_art() -> bool:
	return art_direction_count < sector_count and sector % 2 == 1


## Procedural lean (rad) toward true facing; odd sectors on 8-dir art
## lean harder because their row sits 22.5 deg off.
func lean_rad() -> float:
	# Residual from the logic sector centre, gain raised on
	# fallback art (odd sector sits 22.5 deg off its row; squash
	# sells the centre, lean sells travel through it). Identical
	# maths to Hd2dFacing16.lean_rad(true) so cores cannot drift.
	var gain := 0.55 if using_fallback_art() else 0.38
	return clampf(residual, -step(), step()) * gain


func screen_dir() -> Vector2:
	return Vector2(sin(_angle), cos(_angle))
