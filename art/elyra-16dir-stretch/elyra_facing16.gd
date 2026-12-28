extends RefCounted
## Elyra 16-direction facing sector map — SNIPPET, candidate only, QC-gated.
##
## Not integrated into main/gameplay. Drop-in helper for whoever wires the
## 16-dir idle set (elyra_idle16_spriteframes.tres + elyra_facing16.json in
## this folder) after QC / Neonyne verdict. No class_name on purpose, to
## avoid a global-name collision; preload it or copy the constants.
##
## Convention: screen space, y down. facing_index 0 = east, increasing
## clockwise in 22.5-degree sectors. This matches Vector2.angle() and the
## DIR_NAMES order already used by scripts/elyra.gd, so idle animation
## names ("idle_" + DIR_NAMES[facing_index]) line up with the SpriteFrames.
## Idle only: walk/run/dash/combat have no intermediate-direction frames
## yet, so locomotion must keep snapping to the 8 core directions (see
## snap_to_8) until those sets exist. WNW art is a mirror of ENE.

const DIRECTIONS := 16
const STEP_RAD := TAU / 16.0 ## 22.5 degrees per sector.
const DIR_NAMES: Array[String] = ["e", "ese", "se", "sse", "s", "ssw",
	"sw", "wsw", "w", "wnw", "nw", "nnw", "n", "nne", "ne", "ene"]
## Cell (col, row) of each direction in elyra_16dir_atlas_256x384.png
## (4x4, cell 256x384, feet baseline y=368). Atlas row-major order is
## s sse se ese / e ene ne nne / n nnw nw wnw / w wsw sw ssw — note this
## is NOT facing order; use this table, do not derive cells from the index.
const ATLAS_CELLS := {
	"e": Vector2i(0, 1), "ese": Vector2i(3, 0), "se": Vector2i(2, 0),
	"sse": Vector2i(1, 0), "s": Vector2i(0, 0), "ssw": Vector2i(3, 3),
	"sw": Vector2i(2, 3), "wsw": Vector2i(1, 3), "w": Vector2i(0, 3),
	"wnw": Vector2i(3, 2), "nw": Vector2i(2, 2), "nnw": Vector2i(1, 2),
	"n": Vector2i(0, 2), "nne": Vector2i(3, 1), "ne": Vector2i(2, 1),
	"ene": Vector2i(1, 1),
}
const CELL_SIZE := Vector2i(256, 384)
const FEET_BASELINE_Y := 368


## Nearest-sector facing index for a screen-space direction vector.
## Sector i covers [i*22.5 - 11.25, i*22.5 + 11.25) degrees clockwise
## from east; exact boundary ties round to the next index clockwise.
## Returns -1 for a (near-)zero vector so callers can keep prior facing.
static func facing_index_for_vector(direction: Vector2) -> int:
	if direction.length() < 0.01:
		return -1
	# floor(x + 0.5) with an epsilon so exact boundary ties deterministically
	# round clockwise despite float error in angle().
	return wrapi(int(floor(direction.angle() / STEP_RAD + 0.5 + 0.000001)),
		0, DIRECTIONS)


## Same, with boundary hysteresis: keep `previous` while the direction is
## within the previous sector widened by `hysteresis_deg` on each side.
## Prevents idle flicker between neighbouring intermediates (22.5-degree
## steps read subtly at phone size) when input hovers on a boundary.
static func facing_index_sticky(direction: Vector2, previous: int,
		hysteresis_deg: float = 3.0) -> int:
	var index := facing_index_for_vector(direction)
	if index < 0 or previous < 0 or index == previous:
		return index if index >= 0 else previous
	var prev_center := float(previous) * STEP_RAD
	var delta := absf(wrapf(direction.angle() - prev_center, -PI, PI))
	if delta <= STEP_RAD * 0.5 + deg_to_rad(hysteresis_deg):
		return previous
	return index


static func dir_name(facing_index: int) -> String:
	return DIR_NAMES[wrapi(facing_index, 0, DIRECTIONS)]


## SpriteFrames animation name in elyra_idle16_spriteframes.tres.
static func idle_animation(facing_index: int) -> String:
	return "idle_" + dir_name(facing_index)


## Unit vector of a sector centre (screen space, y down).
static func center_vector(facing_index: int) -> Vector2:
	return Vector2.from_angle(float(wrapi(facing_index, 0, DIRECTIONS))
		* STEP_RAD)


## Snap a 16-dir index to the nearest core-8 index (even indices:
## e se s sw w nw n ne; odd intermediates are exact ties and round
## clockwise, e.g. wnw 9 -> nw 10, ene 15 -> e 0). Use for
## walk/run/dash/combat until intermediate locomotion frames exist.
static func snap_to_8(facing_index: int) -> int:
	return wrapi(int(round(float(wrapi(facing_index, 0, DIRECTIONS)) / 2.0))
		* 2, 0, DIRECTIONS)


## AtlasTexture region (px) for a direction name in the 16-dir atlas.
static func atlas_region(name: String) -> Rect2:
	var cell: Vector2i = ATLAS_CELLS[name]
	return Rect2(Vector2(cell * CELL_SIZE), Vector2(CELL_SIZE))
