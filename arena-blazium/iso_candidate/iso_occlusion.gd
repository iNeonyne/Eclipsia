class_name IsoOcclusion
extends RefCounted
## Occlusion fade: tall iso art (houses/trees) fades when the actor stands
## BEHIND it (grid north-west of footprint, i.e. smaller x+y) and within the
## footprint's screen column, so Elyra never disappears behind a roof.
## Pure logic, unit-tested; scene lerps alpha toward target_alpha().

const FADED_ALPHA := 0.32
const SOLID_ALPHA := 1.0


## footprint: Rect2 in grid units. actor: grid pos. Returns true if art
## occludes actor: actor behind footprint south edge and horizontally
## (grid x-y screen column) overlapping footprint span, within fade depth.
static func occludes(footprint: Rect2, actor: Vector2, fade_depth: float = 2.2) -> bool:
	var south_edge := footprint.position + footprint.size # SE-most corner sum
	var actor_sum := actor.x + actor.y
	var fp_sum_min := footprint.position.x + footprint.position.y
	var fp_sum_max := south_edge.x + south_edge.y
	# Behind = actor sum less than footprint south sum, but not far north.
	if actor_sum >= fp_sum_max - 0.15:
		return false
	if actor_sum < fp_sum_min - fade_depth:
		return false
	# Screen column overlap: screen x proportional to (x - y).
	var actor_col := actor.x - actor.y
	var col_min := footprint.position.x - (footprint.position.y + footprint.size.y)
	var col_max := (footprint.position.x + footprint.size.x) - footprint.position.y
	return actor_col >= col_min - 0.4 and actor_col <= col_max + 0.4


static func target_alpha(footprint: Rect2, actor: Vector2) -> float:
	return FADED_ALPHA if occludes(footprint, actor) else SOLID_ALPHA


## Frame-rate independent alpha approach (no pop).
static func approach(current: float, target: float, delta: float) -> float:
	var k := 1.0 - exp(-10.0 * delta)
	return lerpf(current, target, k)
