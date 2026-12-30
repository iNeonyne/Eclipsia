class_name IsoOcclusion
extends RefCounted
## Occlusion guarantee (user 2026-12-30: MC must not disappear behind one):
## Elyra is NEVER fully hidden by a house/tree/prop. Three layers, in order:
##  1. Depth test  - footprint test (grid) OR screen-rect test (sprite core
##     rect in front of Elyra's rect by depth_key) decides "occluded".
##  2. Occluder fade - the blocking sprite lerps to a per-kind alpha
##     (house 0.32 / tree 0.38 / prop 0.45), hysteresis so edges don't flicker,
##     fast fade-in (never trapped hidden), slower restore (no pop).
##  3. Silhouette + outline + feet ring - while ANY occluder blocks her, a
##     gold-outlined dark silhouette of Elyra (same texture/pose) draws above
##     the world (below HUD) plus a gold diamond ring at her feet, so her
##     exact position/pose reads day AND night even mid-fade or stacked
##     behind several occluders. Off the instant nothing blocks her.
## Pure logic, unit-tested (tests/test_iso_occlusion.gd); scene applies it.
## Candidate only: Gate 1A 0/18, final art 0, device NOT RUN.

const FADED_ALPHA := 0.32 # house (back-compat default)
const SOLID_ALPHA := 1.0
const SILHOUETTE_ALPHA := 0.95 # outline strength target while occluded
const KIND_ALPHA := {"house": 0.32, "tree": 0.38, "prop": 0.45}
const HYSTERESIS_DEPTH := 0.35 # extra grid depth kept once fading
const HYSTERESIS_COL := 0.25 # extra screen-column margin kept once fading
const FADE_IN_RATE := 14.0 # occluder -> faded (fast: never trapped hidden)
const RESTORE_RATE := 6.0 # occluder -> solid (gentle: no pop)
const SILHOUETTE_RATE := 18.0 # silhouette appears near-instantly


static func faded_alpha(kind: String) -> float:
	return float(KIND_ALPHA.get(kind, FADED_ALPHA))


## footprint: Rect2 in grid units. actor: grid pos. Returns true if art
## occludes actor: actor behind footprint south edge and horizontally
## (grid x-y screen column) overlapping footprint span, within fade depth.
## was_on: hysteresis - once fading, margins grow so the boundary is sticky.
static func occludes(footprint: Rect2, actor: Vector2, fade_depth: float = 2.2,
		was_on: bool = false) -> bool:
	var depth := fade_depth + (HYSTERESIS_DEPTH if was_on else 0.0)
	var col_pad := 0.4 + (HYSTERESIS_COL if was_on else 0.0)
	var south_edge := footprint.position + footprint.size # SE-most corner sum
	var actor_sum := actor.x + actor.y
	var fp_sum_min := footprint.position.x + footprint.position.y
	var fp_sum_max := south_edge.x + south_edge.y
	# Behind = actor sum less than footprint south sum, but not far north.
	if actor_sum >= fp_sum_max - 0.15:
		return false
	if actor_sum < fp_sum_min - depth:
		return false
	# Screen column overlap: screen x proportional to (x - y).
	var actor_col := actor.x - actor.y
	var col_min := footprint.position.x - (footprint.position.y + footprint.size.y)
	var col_max := (footprint.position.x + footprint.size.x) - footprint.position.y
	return actor_col >= col_min - col_pad and actor_col <= col_max + col_pad


## Screen-space depth test: catches tall/wide sprites (stall canopy, tree
## crown, lamp) whose art extends beyond their footprint diamond.
## occluder_rect is shrunk to a core rect by the caller (transparent corners
## must not trigger). True only if the occluder is drawn IN FRONT of the
## actor (greater depth_key) and covers a meaningful part of her rect.
static func screen_cover(occluder_rect: Rect2, occluder_depth: int,
		actor_rect: Rect2, actor_depth: int) -> float:
	if occluder_depth <= actor_depth:
		return 0.0 # behind or level with Elyra: she draws over it, safe
	var inter := occluder_rect.intersection(actor_rect)
	if inter.size.x <= 0.0 or inter.size.y <= 0.0:
		return 0.0
	var actor_area := actor_rect.size.x * actor_rect.size.y
	if actor_area <= 0.0:
		return 0.0
	return (inter.size.x * inter.size.y) / actor_area


static func screen_occludes(occluder_rect: Rect2, occluder_depth: int,
		actor_rect: Rect2, actor_depth: int, min_cover: float = 0.18) -> bool:
	return screen_cover(occluder_rect, occluder_depth, actor_rect, actor_depth) >= min_cover


## Combined decision (scene): footprint alone over-fires for big houses
## beside Elyra; screen rect alone misses nothing tall but can false-fire on
## transparent corners. Blocked = footprint AND some real cover, OR strong
## cover alone (canopy/stall art extending past its footprint diamond).
static func blocked(footprint_hit: bool, cover: float) -> bool:
	return (footprint_hit and cover >= 0.20) or cover >= 0.45


## Core rect: shrink a sprite rect so transparent corners don't false-fire.
static func core_rect(rect: Rect2, shrink_x: float = 0.18, shrink_top: float = 0.10) -> Rect2:
	var dx := rect.size.x * shrink_x
	var dy := rect.size.y * shrink_top
	return Rect2(rect.position + Vector2(dx, dy),
		Vector2(rect.size.x - dx * 2.0, rect.size.y - dy))


static func target_alpha(footprint: Rect2, actor: Vector2, kind: String = "house",
		was_on: bool = false) -> float:
	return faded_alpha(kind) if occludes(footprint, actor, 2.2, was_on) else SOLID_ALPHA


## Silhouette/ring target: on while ANY occluder blocks her, off otherwise.
static func silhouette_target(any_occluded: bool) -> float:
	return SILHOUETTE_ALPHA if any_occluded else 0.0


## Frame-rate independent alpha approach (no pop). Back-compat rate 10.
static func approach(current: float, target: float, delta: float, rate: float = 10.0) -> float:
	var k := 1.0 - exp(-rate * delta)
	return lerpf(current, target, k)


## Occluder alpha step: fast toward faded, gentle toward solid.
static func approach_occluder(current: float, target: float, delta: float) -> float:
	var rate := FADE_IN_RATE if target < current else RESTORE_RATE
	return approach(current, target, delta, rate)
