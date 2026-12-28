class_name ShardForms
extends Node2D
## Elyra's crystal-shard weapon forms — canon gdd §27 (forms/kits/numbers)
## + §32 (shard-assembled identity law) + §26 (white shards, separate layer).
##
## IDENTITY LAW (§32, binding): the weapon IS Elyra's flying white
## shards holding a weapon-shaped arrangement. Every form below is drawn as
## discrete, countable white shard segments with visible gaps — never a
## solid blade, never a forged hilt/grip/crossguard/shaft, never a scabbard.
## Hands guide the arrangement telekinetically; they grip nothing. On switch /
## skill / ultimate the shards visibly travel, align and lock (the 0.35 s
## morph is that travel, with a per-shard stagger through an orbit detour),
## then scatter back. A still frame must show separated shards or it fails.
##
## D24 FLAG (Neonyne, 2026-12-28, cycle 14): crystal companion/
## shards ditched/paused for idle design (0 floating idle
## crystals; 6 faceted white variant-B ditched/paused). Weapon-
## form implications (Dual/Sword/Scythe shard assembly) are an
## OPEN user decision — this combat code is NOT redesigned and
## stands as-is pending that decision, not endorsed final design.
##
## SHARD POOL (implementation counts, KI-06): this code uses exactly 12
## shards with stable identities. The count/allocations below are an
## implementation choice, NOT a Neonyne canon decision: §32's binding law
## is flying white shards visibly assembling, countable, no hilt — it does
## not by itself mandate 12. Do not cite §32 for the number 12; a canon
## decision on pool size is still owed (docs/KNOWN_ISSUES.md KI-06).
## Pool detail: 12 shards with stable identities —
## 4 large (ids 0-3), 5 medium (4-8), 3 small (9-11). A shard keeps its id
## and size in every form; shard_positions() is indexed by shard id, so the
## same physical shard is seen travelling between arrangements.
## Allocations (weapon groups + orbit reserve, always summing to 12):
##   Dual Blades 4 + 4 + 4 orbit    Sword 7 + 2 guard + 3 orbit
##   Scythe      6 shaft + 4 crescent + 2 orbit
## Ultimate commits the SAME 12 shards and empties the orbit (orbit = 0):
##   Dual 6 + 6 + 0    Sword 10 + 2 + 0    Scythe 6 + 6 + 0
## No shard is created, destroyed, duplicated or resized by any form,
## skill or ultimate. pool_is_valid() proves these invariants headlessly.
##
## STATUS (honest, reconciled 2026-12-28): Gate 1A combat scope is
## 3 forms / 9 skills / ultimate integrated and testable (direction
## lock; supersedes the old CF-1 Dual-Blades-only slice wording).
## Story unlock order is separate: Ch.1 play reaches Dual Blades +
## Dawnbrand Arc; Dual S2/S3, Sword Ch.2, Scythe Ch.4, ultimates
## Ch.8 stay unlock-gated here. Per-skill status below is still
## labelled CANDIDATE where behaviour is a SPEC-STUB: data, cooldowns,
## shard layouts and generic strike emission exist so the kit can be
## exercised, but unlocks stay gated to their canon chapters and per-skill
## behaviour beyond damage/cooldown (shield, mark, pull-in, dash-through,
## burning ground, phantom blades…) is stubbed, not final.
## Drawing code here is existing candidate logic only; art is paused
## (Neonyne 2026-12-27, no placeholders) — not production, not Final Assets.
##
## Simulation is ticked by Elyra at 60 Hz (tick()); _process only advances
## the visual orbit/swing so shards stay smooth at 120 FPS render. Input
## buffering (200 ms = 12 ticks) lives in Elyra; the constants below mirror
## it so tests can pin both sides to the same numbers.

signal form_changed(form: int)
signal morph_started(from_form: int, to_form: int)
signal morph_finished(form: int)
signal switch_denied(reason: String)
## One emission per hit (multi-hit skills emit per hit). Elyra forwards
## these to its attack_performed / skill_performed signals for Main.
signal strike_requested(is_skill: bool, radius: float, arc_degrees: float, damage: float, skill_id: StringName)
signal skill_used(form: int, slot: int, skill_id: StringName)
signal ultimate_started(form: int, self_damage: float)
signal ultimate_ended(form: int)
signal gauge_changed(gauge: float, maximum: float)

enum Form { DUAL, SWORD, SCYTHE }
enum ShardSize { LARGE, MEDIUM, SMALL }

const SHARD_COUNT := 12
const MORPH_TIME := 0.35 ## §27.1: 0.35 s shard travel.
const MORPH_TICKS := 21 ## 0.35 s at the 60 Hz combat simulation.
const SWITCH_COOLDOWN := 1.0 ## §27.1: commitment, not a dodge. No i-frames.
const ULT_DURATION := 12.0 ## §27.1/§27.3: form locked for the duration.
const ULT_GAUGE_MAX := 100.0
const ULT_DAMAGE_MULT := 1.35 ## +35% while ultimate is active (§27.3).
const ULT_BURST_MULT := 4.0 ## 400% AP burst on activation (§27.3).
const ULT_COOLDOWN_RATE := 2.0 ## 2x cooldown speed while ultimate (§27.3).
## Ultimate self-damage: capped modest share of max HP, never below 1 HP,
## never lethal (§3.4/§27). hp_after_ultimate() is the floor rule; Elyra
## also floors, so the guarantee holds even if a caller passes raw cost.
const ULT_SELF_DAMAGE_FRACTION := 0.08
const ATTACK_POWER := 20.0 ## 100% AP in HP. Tuning data (§27.3).
const BASIC_RESET_TIME := 0.9 ## Idle time before the basic chain restarts.
const PX_PER_UNIT := 64.0 ## Canon ranges are in units; slice is in px.
const SIM_TICKS_PER_SECOND := 60
const SIM_TICK_SECONDS := 1.0 / 60.0
const INPUT_BUFFER_SECONDS := 0.200 ## 200 ms buffer (§27), owned by Elyra.
const INPUT_BUFFER_TICKS := 12 ## 200 ms at 60 Hz.

## Pool composition: 4 large + 5 medium + 3 small = 12. Ids are stable:
## 0-3 large, 4-8 medium, 9-11 small, in every form and ultimate.
const SHARD_SIZE_COUNTS: Array[int] = [4, 5, 3] ## [large, medium, small]
## Drawn length/width per size class. Longest shard (11.0) stays shorter
## than the tightest in-group spacing (12.0, ultimate Sword) so a visible
## gap survives in every still frame (§32.6 countable-shards test).
const SHARD_DIMENSIONS: Array[Vector2] = [
	Vector2(11.0, 5.2), ## Large
	Vector2(9.0, 4.4), ## Medium
	Vector2(6.5, 3.6), ## Small
]
## Group names per form; the last group is always the orbit reserve.
const FORM_GROUPS: Array = [
	[&"left_blade", &"right_blade", &"orbit"],
	[&"blade", &"guard_cluster", &"orbit"],
	[&"shaft", &"crescent", &"orbit"],
]
## Which shard ids fill each group, in slot order (base -> tip). Every
## row is a permutation of 0..11; sizes taper along each weapon group.
const FORM_ASSIGNMENTS: Array = [
	[[0, 4, 5, 9], [1, 6, 7, 10], [2, 3, 8, 11]], ## Dual 4+4+4
	[[0, 1, 2, 4, 5, 6, 9], [7, 10], [3, 8, 11]], ## Sword 7+2+3
	[[4, 5, 6, 7, 9, 10], [0, 1, 2, 3], [8, 11]], ## Scythe 6+4+2
]
## Ultimate: same 12 shards, orbit emptied into the weapon (orbit = 0).
const ULTIMATE_ASSIGNMENTS: Array = [
	[[2, 0, 4, 5, 8, 9], [3, 1, 6, 7, 11, 10], []], ## Dual 6+6+0
	[[3, 0, 1, 2, 4, 5, 6, 8, 9, 11], [7, 10], []], ## Sword 10+2+0
	[[4, 5, 6, 7, 9, 10], [0, 1, 2, 3, 8, 11], []], ## Scythe 6+6+0
]
const ORBIT_CENTER := Vector2(0.0, -34.0) ## Torso centre, foot pivot origin.
## Orbit reserve arc, in facing space (depth behind Elyra / lateral
## spread). Facing-space, not a screen ellipse: an ellipse parametrised
## by facing angle collapses toward the weapon base on diagonal facings
## and reserve shards landed on weapon shards (min separation ~0.1 px,
## freeze-frame countable test failed). Depth/spread below keep every
## pair > the longest shard (11.0) in idle and at swing extremes.
const ORBIT_DEPTH := 36.0
const ORBIT_SPREAD := 18.0 ## Lateral spacing between reserve shards.
const MORPH_RING_RADII := Vector2(52.0, 18.0) ## Wider detour ring: all 12
## shards on it at once during a morph must stay countable, not overlap.

## Kit data (§27.3). mult = %AP per hit as a fraction; hits emitted singly.
## status: "real" = Gate 1A implemented; "candidate" = spec-stub.
const FORMS: Array = [
	{
		"id": &"dual", "name": "Dual Blades", "element": "Radiance",
		"unlock_chapter": 1, "status": "real",
		"edge": Color(1.0, 0.85, 0.45), ## Warm white-gold edge light.
		"basic": {"mults": [0.60, 0.60, 0.70, 1.20], "step_time": 0.23,
			"radius": 92.0, "arc": 100.0}, ## 4 hits / 0.92 s.
		"skills": [
			{"id": &"dawnbrand_arc", "name": "Dawnbrand Arc", "hits": 2,
				"mult": 1.10, "cooldown": 5.0, "radius": 158.0, "arc": 150.0,
				"status": "real"},
			{"id": &"twinfall_cross", "name": "Twinfall Cross", "hits": 3,
				"mult": 0.80, "cooldown": 7.0, "radius": 120.0, "arc": 90.0,
				"status": "candidate"}, ## Dash-through 3.2u: stubbed.
			{"id": &"radiant_waltz", "name": "Radiant Waltz", "hits": 5,
				"mult": 0.55, "cooldown": 10.0, "radius": 1.6 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Pull-in: stubbed.
		],
		"ultimate": {"id": &"twin_seraphim", "name": "Eclipse Requiem: Twin Seraphim",
			"status": "candidate"},
	},
	{
		"id": &"sword", "name": "Sword", "element": "Ember",
		"unlock_chapter": 2, "status": "candidate",
		"edge": Color(1.0, 0.55, 0.2), ## Ember-orange, skills/ult only; idle white.
		"basic": {"mults": [0.90, 1.00, 1.40], "step_time": 0.39,
			"radius": 108.0, "arc": 130.0}, ## 3 hits / 1.16 s.
		"skills": [
			{"id": &"cinder_halo", "name": "Cinder Halo", "hits": 1,
				"mult": 1.60, "cooldown": 8.0, "radius": 140.0, "arc": 360.0,
				"status": "candidate"}, ## Shards leave + rejoin: visual stub.
			{"id": &"emberfall_cleave", "name": "Emberfall Cleave", "hits": 1,
				"mult": 2.20, "cooldown": 9.0, "radius": 2.4 * PX_PER_UNIT,
				"arc": 80.0, "status": "candidate"}, ## Burning line: stubbed.
			{"id": &"forgeheart_aegis", "name": "Forgeheart Aegis", "hits": 1,
				"mult": 1.20, "cooldown": 12.0, "radius": 2.2 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Shield: Elyra stub.
		],
		"ultimate": {"id": &"cinder_sovereign", "name": "Eclipse Requiem: Cinder Sovereign",
			"status": "candidate"},
	},
	{
		"id": &"scythe", "name": "Scythe", "element": "Void",
		"unlock_chapter": 4, "status": "candidate",
		"edge": Color(0.25, 0.2, 0.55), ## Void indigo-black edge, white rim.
		"basic": {"mults": [1.10, 1.20, 1.70], "step_time": 0.48,
			"radius": 124.0, "arc": 200.0}, ## 3 hits / 1.45 s, 200° arcs.
		"skills": [
			{"id": &"umbral_lance", "name": "Umbral Lance", "hits": 1,
				"mult": 3.00, "cooldown": 12.0, "radius": 220.0, "arc": 24.0,
				"status": "candidate"}, ## Pierce + mark: mark stubbed.
			{"id": &"reapers_toll", "name": "Reaper's Toll", "hits": 1,
				"mult": 1.80, "cooldown": 9.0, "radius": 2.6 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Marked +50%: stubbed.
			{"id": &"grave_orbit", "name": "Grave Orbit", "hits": 4,
				"mult": 0.45, "cooldown": 11.0, "radius": 2.4 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Orbit-while-walking: stubbed.
		],
		"ultimate": {"id": &"pale_harvest", "name": "Eclipse Requiem: Pale Harvest",
			"status": "candidate"},
	},
]

var current_form: int = Form.DUAL
## Canon story unlocks: Ch.1 play starts Dual only (scope is still
## 3 forms/9 skills, see header); Sword unlocks Ch.2, Scythe Ch.4.
var unlocked_forms: Array[int] = [Form.DUAL]
## Skills unlocked per form. Dual starts at ZERO: Dawnbrand Arc (Dual
## S1) is locked from spawn and unlocks only at the Chapter 1 sanctuary
## resonance beat (canon unlock order; KI-05) — Main calls
## unlock_dawnbrand() when that beat finishes / a save carries its flag.
## Sword/Scythe S1 arrives with their form unlock (Ch.2 / Ch.4); S2/S3
## by crystal milestones.
var unlocked_skill_count: Array[int] = [0, 1, 1]
var ultimates_unlocked := false ## Ch.8 Eclipse Requiem memory.
## Debug/QA only: exercise candidate kits before their chapters. Never set
## by normal play; integrator/autotest may set it explicitly.
var debug_unlock_all := false

## Element of the most recent strike emission (canon §4.3): basics are
## element-neutral, skills carry their form's fixed element, ultimates
## are eclipse (Radiance+Void). Integrator passes this to enemy
## take_damage(amount, element) for weakness x1.35 / resist x0.65.
var last_strike_element: StringName = &"neutral"
var _pending_skill_slot := -1 ## Skill queued behind a form morph
## (master §7: form change is part of skill execution). -1 = none.

var facing := Vector2.RIGHT ## Kept in sync by Elyra each tick.
var morph_left := 0.0
var switch_cooldown_left := 0.0
var ult_gauge := 0.0
var ult_left := 0.0
var basic_step := 0
var basic_cooldown := 0.0
var mark_left := 0.0 ## Scythe mark stub timer.

var _morph_from: int = Form.DUAL
## Visual shard travel (switch morph and ultimate assemble/scatter).
## Positions are indexed by shard id; gameplay gating uses morph_left,
## so ultimate travel never locks attacks the way a form morph does.
var _travel_from_positions: Array[Vector2] = []
var _travel_left := 0.0
var _cooldowns: Dictionary = {} ## "form:slot" -> seconds left. Persists
## across forms and keeps ticking while another form is active (§27.1).
var _basic_idle_left := 0.0
var _orbit_angle := 0.0
var _swing_left := 0.0
var _swing_time := 0.22
var _swing_arc := 100.0
var _swing_is_skill := false
var _time := 0.0


func _init() -> void:
	z_index = 1 ## Shards are a separate layer above the body (§26), laid out
	## to avoid covering face/core.


# ---------------------------------------------------------------------------
# Pure shard-pool logic (static, no instance state — directly unit-testable)
# ---------------------------------------------------------------------------

static func shard_size_class(shard_id: int) -> int:
	if shard_id < SHARD_SIZE_COUNTS[ShardSize.LARGE]:
		return ShardSize.LARGE
	if shard_id < SHARD_SIZE_COUNTS[ShardSize.LARGE] + SHARD_SIZE_COUNTS[ShardSize.MEDIUM]:
		return ShardSize.MEDIUM
	return ShardSize.SMALL


static func shard_dimensions(shard_id: int) -> Vector2:
	return SHARD_DIMENSIONS[shard_size_class(shard_id)]


static func assignments_for(form: int, ultimate: bool) -> Array:
	return (ULTIMATE_ASSIGNMENTS if ultimate else FORM_ASSIGNMENTS)[form]


## Group sizes for a form, e.g. Dual [4, 4, 4], ultimate Dual [6, 6, 0].
static func allocation_for(form: int, ultimate: bool) -> Array[int]:
	var out: Array[int] = []
	for group: Array in assignments_for(form, ultimate):
		out.append(group.size())
	return out


static func orbit_count(form: int, ultimate: bool) -> int:
	return allocation_for(form, ultimate)[2]


## Group index (0, 1 or 2=orbit) a shard belongs to, or -1 if invalid.
static func group_index_for_shard(form: int, ultimate: bool, shard_id: int) -> int:
	var groups := assignments_for(form, ultimate)
	for g in groups.size():
		if shard_id in groups[g]:
			return g
	return -1


## Slot within its group (base -> tip), or -1 if invalid.
static func slot_for_shard(form: int, ultimate: bool, shard_id: int) -> int:
	var g := group_index_for_shard(form, ultimate, shard_id)
	if g < 0:
		return -1
	return (assignments_for(form, ultimate)[g] as Array).find(shard_id)


## Invariant proof: 4L/5M/3S pool, every allocation sums to 12, every
## assignment is a permutation of the same 12 ids, ultimates orbit 0.
static func pool_is_valid() -> bool:
	if SHARD_SIZE_COUNTS[0] + SHARD_SIZE_COUNTS[1] + SHARD_SIZE_COUNTS[2] != SHARD_COUNT:
		return false
	var seen_sizes := [0, 0, 0]
	for id in SHARD_COUNT:
		seen_sizes[shard_size_class(id)] += 1
	if seen_sizes != [SHARD_SIZE_COUNTS[0], SHARD_SIZE_COUNTS[1], SHARD_SIZE_COUNTS[2]]:
		return false
	for form in FORM_ASSIGNMENTS.size():
		for ultimate in [false, true]:
			var allocation := allocation_for(form, ultimate)
			if allocation[0] + allocation[1] + allocation[2] != SHARD_COUNT:
				return false
			if ultimate and allocation[2] != 0:
				return false
			var seen: Array[int] = []
			for group: Array in assignments_for(form, ultimate):
				for id: int in group:
					if id < 0 or id >= SHARD_COUNT or id in seen:
						return false
					seen.append(id)
			if seen.size() != SHARD_COUNT:
				return false
	return true


## Cooldown after one simulation step. Ultimate doubles skill cooldown
## speed (§27.3); never negative, never paused by form switching.
static func cooldown_after(seconds_left: float, delta: float, ultimate_active: bool) -> float:
	if not is_finite(seconds_left):
		return 0.0
	if not is_finite(delta) or delta <= 0.0:
		return maxf(0.0, seconds_left) ## NaN delta must not poison timers.
	var rate := ULT_COOLDOWN_RATE if ultimate_active else 1.0
	return maxf(0.0, seconds_left - delta * rate)


## Raw ultimate self-damage, capped so it can never take Elyra below
## 1 HP when current HP is known (pass current_hp < 0 if unknown).
static func ultimate_self_damage(max_hp: float, current_hp: float = -1.0) -> float:
	if not is_finite(max_hp) or max_hp <= 0.0 or is_nan(current_hp):
		return 0.0 ## NaN slips past maxf/<= and would poison HP maths.
	var raw := max_hp * ULT_SELF_DAMAGE_FRACTION
	if current_hp >= 0.0:
		raw = minf(raw, maxf(0.0, current_hp - 1.0))
	return raw


## HP after paying the ultimate cost: floored at 1, never lethal, and
## never raises HP — at/below 1 HP (including dead) it is unchanged.
static func hp_after_ultimate(current_hp: float, max_hp: float) -> float:
	if is_nan(current_hp):
		return 1.0 ## Safe finite floor, never NaN (NaN slips past <= 1).
	if current_hp <= 1.0:
		return current_hp
	if not is_finite(current_hp):
		return max_hp if is_finite(max_hp) and max_hp > 1.0 else 1.0
	if not is_finite(max_hp) or max_hp <= 0.0:
		return current_hp ## No computable cost; HP unchanged, not NaN.
	return maxf(1.0, current_hp - ultimate_self_damage(max_hp, current_hp))


## Per-shard morph easing: staggered by id so shards visibly break apart,
## travel and lock one after another instead of swapping as one prop.
static func morph_local_t(progress: float, shard_id: int) -> float:
	var staggered := clampf((clampf(progress, 0.0, 1.0) - float(shard_id) * 0.025) / 0.7, 0.0, 1.0)
	return staggered * staggered * (3.0 - 2.0 * staggered) ## Smoothstep.


## One shard's morph path: quadratic bezier old slot -> new slot with
## the orbit-ring point pushed outward as control, so shards bow around
## Elyra instead of cutting straight through each other's paths (straight
## two-segment travel crossed shards to <1 px separation mid-morph,
## failing the §32 freeze-frame countable test). Exact at progress 0
## (old arrangement) and 1 (new arrangement).
static func morph_position(from_pos: Vector2, target_pos: Vector2, orbit_pos: Vector2, progress: float, shard_id: int) -> Vector2:
	var t := morph_local_t(progress, shard_id)
	if t <= 0.0:
		return from_pos
	if t >= 1.0:
		return target_pos
	var control := ORBIT_CENTER + (orbit_pos - ORBIT_CENTER) * 1.7
	var a := from_pos.lerp(control, t)
	var b := control.lerp(target_pos, t)
	return a.lerp(b, t)


## Orbit-ring position for one shard id (morph detour / full orbit).
static func orbit_ring_position(shard_id: int, orbit_angle: float) -> Vector2:
	var angle := orbit_angle + float(shard_id) * TAU / float(SHARD_COUNT)
	return ORBIT_CENTER + Vector2(cos(angle) * MORPH_RING_RADII.x, sin(angle) * MORPH_RING_RADII.y)


## Deterministic separation pass for shard travel (morph / ultimate
## assemble-scatter): assignment permutations make raw travel paths
## cross, so pairs closer than min_sep are pushed apart evenly over a
## few iterations (flocking-style). Guarantees every travel frame keeps
## 12 countable shards with gaps (§32.6); endpoints are untouched
## because travel ends exactly on the already-separated layout.
static func relax_separation(positions: Array[Vector2], min_sep: float = 12.0, iterations: int = 12) -> Array[Vector2]:
	var out: Array[Vector2] = positions.duplicate()
	for _iteration in iterations:
		var moved := false
		for i in out.size():
			for j in range(i + 1, out.size()):
				var delta: Vector2 = out[j] - out[i]
				var dist: float = delta.length()
				if dist >= min_sep:
					continue
				var dir: Vector2 = delta / dist if dist > 0.001 else \
						Vector2.from_angle(float(i * 12 + j) * 2.399963)
				var push: float = (min_sep - dist) * 0.5
				out[i] -= dir * push
				out[j] += dir * push
				moved = true
		if not moved:
			break
	return out


## Smallest centre-to-centre distance between any two shards in a layout.
## QC helper: must stay above the longest shard so gaps remain visible.
static func layout_min_separation(positions: Array[Vector2]) -> float:
	var best := INF
	for i in positions.size():
		for j in range(i + 1, positions.size()):
			best = minf(best, positions[i].distance_to(positions[j]))
	return best


# ---------------------------------------------------------------------------
# Queries
# ---------------------------------------------------------------------------

func form_data(form: int = -1) -> Dictionary:
	return FORMS[current_form if form < 0 else form]


## Fixed element per form (canon §27): Dual Radiance, Sword Ember,
## Scythe Void. Basics never use this — they are element-neutral (§4.3).
static func element_for_form(form: int) -> StringName:
	match form:
		Form.DUAL:
			return &"radiance"
		Form.SWORD:
			return &"ember"
		Form.SCYTHE:
			return &"void"
	return &"neutral"


func _note_strike_element(element: StringName) -> void:
	last_strike_element = element


func is_form_unlocked(form: int) -> bool:
	if form < 0 or form >= FORMS.size():
		return false
	return debug_unlock_all or form in unlocked_forms


func is_skill_unlocked(form: int, slot: int) -> bool:
	if form < 0 or form >= FORMS.size() or slot < 0 or slot > 2:
		return false
	# A skill is never usable before its form unlocks (§27.2: Sword S1
	# arrives with Sword in Ch.2, Scythe S1 with Scythe in Ch.4), even
	# though unlocked_skill_count presets S1 for those forms.
	return debug_unlock_all or (is_form_unlocked(form)
			and slot < unlocked_skill_count[form])


## Unlock a form at its canon beat (Sword Ch.2, Scythe Ch.4). Grants
## basic chain + Skill 1 immediately (§27.2) — except Dual, whose S1
## Dawnbrand Arc unlocks only via unlock_dawnbrand() (sanctuary
## resonance), never as a side effect of form unlock. Idempotent.
func unlock_form(form: int) -> bool:
	if form < 0 or form >= FORMS.size():
		return false
	if form not in unlocked_forms:
		unlocked_forms.append(form)
	if form != Form.DUAL:
		unlocked_skill_count[form] = maxi(unlocked_skill_count[form], 1)
	return true


## Unlock Skill 2/3 by crystal milestone (§27.2). Refuses Dual slot 0:
## Dawnbrand Arc is resonance-only (unlock_dawnbrand).
func unlock_skill(form: int, slot: int) -> bool:
	if form < 0 or form >= FORMS.size() or slot < 0 or slot > 2:
		return false
	if form == Form.DUAL and slot == 0:
		return false
	unlocked_skill_count[form] = maxi(unlocked_skill_count[form], slot + 1)
	return true


## Dawnbrand Arc gate (Dual S1): locked until sanctuary resonance.
func is_dawnbrand_unlocked() -> bool:
	return is_skill_unlocked(Form.DUAL, 0)


## Called by Main on the resonance beat (and on load when the save
## already carries flag_dawnbrand_resonance_done). Idempotent; never
## re-locks S2/S3 progress if milestones somehow landed first.
func unlock_dawnbrand() -> void:
	unlocked_skill_count[Form.DUAL] = maxi(unlocked_skill_count[Form.DUAL], 1)


## Save form ids by Form index (SecondBowlQuest.FORM_IDS order).
const FORM_IDS: Array[String] = ["dual_blades", "sword", "scythe"]


## Authoritative sync from SecondBowlQuest.story_unlocks(state):
## {forms: [form_id...], skill_slots: {form_id: count},
## ultimate: bool}. This is the ShardForms read of the save's
## skill_milestones tiers (D12): S2/S3 arrive here as slot counts,
## never from in-memory unlock_skill calls alone. Replaces (never
## widens beyond) current state — a fresh/corrupt save re-locks;
## corrupt slot values lock that form instead of coercing into an
## unlock; a now-locked current form falls back to Dual.
## Integrator: call on load/new-game and after every unlock beat,
## mirroring the 3D proto's apply_story_unlocks.
func apply_story_unlocks(unlocks: Dictionary) -> void:
	var forms: Variant = unlocks.get("forms", ["dual_blades"])
	var slots: Variant = unlocks.get("skill_slots", {})
	unlocked_forms = []
	if typeof(forms) == TYPE_ARRAY:
		for i in FORM_IDS.size():
			if FORM_IDS[i] in (forms as Array):
				unlocked_forms.append(i)
	if unlocked_forms.is_empty():
		unlocked_forms = [Form.DUAL]
	for i in FORM_IDS.size():
		var count: Variant = (slots as Dictionary).get(FORM_IDS[i], 0) \
			if typeof(slots) == TYPE_DICTIONARY else 0
		var integral := (typeof(count) == TYPE_INT \
				or typeof(count) == TYPE_FLOAT) \
			and is_finite(float(count)) \
			and float(count) == floorf(float(count))
		unlocked_skill_count[i] = clampi(int(count), 0, 3) \
			if integral else 0
	ultimates_unlocked = bool(unlocks.get("ultimate", false)) \
		if typeof(unlocks.get("ultimate", false)) == TYPE_BOOL else false
	if not is_form_unlocked(current_form):
		current_form = Form.DUAL


func is_morphing() -> bool:
	return morph_left > 0.0


func is_ultimate_active() -> bool:
	return ult_left > 0.0


func damage_multiplier() -> float:
	return ULT_DAMAGE_MULT if is_ultimate_active() else 1.0


func skill_cooldown_left(form: int, slot: int) -> float:
	return float(_cooldowns.get("%d:%d" % [form, slot], 0.0))


func set_skill_cooldown(form: int, slot: int, seconds: float) -> void:
	_cooldowns["%d:%d" % [form, slot]] = maxf(0.0, seconds) \
			if is_finite(seconds) else 0.0


func add_ult_gauge(amount: float) -> void:
	if not is_finite(amount):
		return ## NaN would poison the gauge through clampf.
	var before := ult_gauge
	ult_gauge = clampf(ult_gauge + amount, 0.0, ULT_GAUGE_MAX)
	if ult_gauge != before:
		gauge_changed.emit(ult_gauge, ULT_GAUGE_MAX)


# ---------------------------------------------------------------------------
# Simulation tick (60 Hz, driven by Elyra)
# ---------------------------------------------------------------------------

func tick(delta: float) -> void:
	if not is_finite(delta) or delta <= 0.0:
		return ## NaN slips past <= and poisons every timer below.
	_time += delta
	# Cooldowns persist across forms and never pause on switch (§27.1).
	for key: String in _cooldowns.keys():
		_cooldowns[key] = cooldown_after(float(_cooldowns[key]), delta, is_ultimate_active())
	# Ultimate 2x is skill-cooldown speed (§27.3); basic chain step
	# timing is not a cooldown and must not double in ultimate.
	basic_cooldown = maxf(0.0, basic_cooldown - delta)
	switch_cooldown_left = maxf(0.0, switch_cooldown_left - delta)
	mark_left = maxf(0.0, mark_left - delta)
	_travel_left = maxf(0.0, _travel_left - delta)
	if _travel_left < 0.0001:
		_travel_left = 0.0
	if morph_left > 0.0:
		morph_left = maxf(0.0, morph_left - delta)
		if morph_left < 0.0001: ## 21 ticks of 1/60 must end the 0.35 s morph.
			morph_left = 0.0
		if morph_left <= 0.0:
			morph_finished.emit(current_form)
			if _pending_skill_slot >= 0:
				# Form change was part of this skill's execution: the
				# shards have locked into the new form, now it fires.
				# Re-checked by try_skill (unlock/cooldown may have
				# changed during the morph); a failed fire drops it.
				var slot := _pending_skill_slot
				_pending_skill_slot = -1
				try_skill(slot)
	if ult_left > 0.0:
		ult_left = maxf(0.0, ult_left - delta)
		if ult_left < 0.0001:
			ult_left = 0.0
		if ult_left <= 0.0:
			# Orbit shards scatter back out of the weapon arrangement.
			_begin_travel()
			ultimate_ended.emit(current_form)
	if basic_step > 0:
		_basic_idle_left -= delta
		if _basic_idle_left <= 0.0:
			basic_step = 0


func _process(delta: float) -> void:
	_orbit_angle += delta * 2.2
	_swing_left = maxf(0.0, _swing_left - delta)
	queue_redraw()


# ---------------------------------------------------------------------------
# Actions. Each returns true only if it actually fired, so Elyra's input
# buffer can keep a press alive (200 ms) until it can be consumed.
# ---------------------------------------------------------------------------

## Cycle to the next unlocked form. Morph 0.35 s, switch cooldown 1.0 s,
## no i-frames, cancels basic recovery only (§27.1). Denied while the
## ultimate locks the form, while morphing, or on switch cooldown.
func try_switch() -> bool:
	var next := current_form
	for i in FORMS.size():
		next = (next + 1) % FORMS.size()
		if is_form_unlocked(next):
			break
	if next == current_form and not is_ultimate_active() \
			and not is_morphing() and switch_cooldown_left <= 0.0:
		switch_denied.emit("only one form unlocked")
		return false
	return switch_to(next)


## Morph directly to a specific unlocked form. Same rules as the Form
## button cycle: 0.35 s morph, 1.0 s switch cooldown, no i-frames,
## denied while ultimate locks the form or a morph/cooldown runs.
func switch_to(form: int) -> bool:
	if is_ultimate_active():
		switch_denied.emit("ultimate locks form")
		return false
	if is_morphing() or switch_cooldown_left > 0.0:
		return false
	if form == current_form or not is_form_unlocked(form):
		return false
	_morph_from = current_form
	_begin_travel()
	current_form = form
	basic_step = 0
	basic_cooldown = 0.0 ## Switching cancels basic recovery only.
	morph_left = MORPH_TIME
	switch_cooldown_left = SWITCH_COOLDOWN
	morph_started.emit(_morph_from, current_form)
	form_changed.emit(current_form)
	return true


func try_basic() -> bool:
	if basic_cooldown > 0.0 or is_morphing() \
			or not is_form_unlocked(current_form):
		return false
	var basic: Dictionary = form_data()["basic"]
	var mults: Array = basic["mults"]
	var mult := float(mults[basic_step % mults.size()])
	basic_step = (basic_step + 1) % mults.size()
	_basic_idle_left = BASIC_RESET_TIME
	basic_cooldown = float(basic["step_time"])
	_start_swing(0.22, float(basic["arc"]), false)
	_note_strike_element(&"neutral") ## Basics are element-neutral (§4.3).
	strike_requested.emit(false, float(basic["radius"]), float(basic["arc"]),
		ATTACK_POWER * mult * damage_multiplier(), &"basic")
	add_ult_gauge(4.0)
	return true


func try_skill(slot: int) -> bool:
	if is_morphing() or slot < 0 or slot > 2:
		return false
	if not is_skill_unlocked(current_form, slot):
		return false
	if skill_cooldown_left(current_form, slot) > 0.0:
		return false
	var skill: Dictionary = form_data()["skills"][slot]
	set_skill_cooldown(current_form, slot, float(skill["cooldown"]))
	var mult := float(skill["mult"])
	# Scythe mark stub (candidate): Umbral Lance marks, Reaper's Toll
	# consumes the mark for +50% (Pale Harvest stops consuming — stubbed
	# as: no consume while ultimate is active).
	if skill["id"] == &"umbral_lance":
		mark_left = 6.0
	elif skill["id"] == &"reapers_toll" and mark_left > 0.0:
		mult *= 1.5
		if not is_ultimate_active():
			mark_left = 0.0
	_start_swing(0.38, float(skill["arc"]), true)
	_note_strike_element(element_for_form(current_form))
	for hit in int(skill["hits"]):
		strike_requested.emit(true, float(skill["radius"]), float(skill["arc"]),
			ATTACK_POWER * mult * damage_multiplier(), skill["id"])
	skill_used.emit(current_form, slot, skill["id"])
	add_ult_gauge(6.0)
	return true


## Fire a skill of a specific form, morphing first if needed — form
## change as part of skill execution (master §7 within canon §27 form
## structure; the Form button cycle remains as well). Returns true if
## the skill fired now OR was queued behind the 0.35 s morph (it fires
## from tick() the moment the shards lock). Denied up front — never
## queued — when the form/skill is locked, the skill is on cooldown,
## the ultimate locks the form, or a morph/switch cooldown is running,
## so a queued skill can never surprise-fire after a long delay.
func try_skill_in_form(form: int, slot: int) -> bool:
	if form == current_form:
		return try_skill(slot)
	if is_ultimate_active() or is_morphing() or switch_cooldown_left > 0.0:
		return false
	if not is_form_unlocked(form) or not is_skill_unlocked(form, slot):
		return false
	if skill_cooldown_left(form, slot) > 0.0:
		return false
	if not switch_to(form):
		return false
	_pending_skill_slot = slot
	return true


## Activate the current form's ultimate. Returns the self-damage Elyra must
## apply with a 1 HP floor, or -1.0 if it cannot fire. Locks the form for
## ULT_DURATION; burst strike is emitted here. Pass current_hp when known
## so the returned cost itself already respects the never-below-1 rule.
func try_ultimate(max_hp: float, current_hp: float = -1.0) -> float:
	if not (ultimates_unlocked or debug_unlock_all):
		return -1.0
	if not is_form_unlocked(current_form):
		return -1.0
	if is_ultimate_active() or is_morphing() or ult_gauge < ULT_GAUGE_MAX:
		return -1.0
	_begin_travel() ## Orbit shards visibly fly in; orbit empties to 0.
	ult_gauge = 0.0
	gauge_changed.emit(ult_gauge, ULT_GAUGE_MAX)
	ult_left = ULT_DURATION
	var basic: Dictionary = form_data()["basic"]
	_start_swing(0.5, 360.0, true)
	_note_strike_element(&"eclipse") ## Radiance + Void (§4.3).
	strike_requested.emit(true, float(basic["radius"]) * 1.6, 360.0,
		ATTACK_POWER * ULT_BURST_MULT, form_data()["ultimate"]["id"])
	var self_damage := ultimate_self_damage(max_hp, current_hp)
	ultimate_started.emit(current_form, self_damage)
	return self_damage


## Dash cancels basic recovery (never skill startup — skills here are
## instant-emit, so there is no startup state to protect yet).
func cancel_basic_recovery() -> void:
	basic_cooldown = 0.0


func reset_for_respawn() -> void:
	morph_left = 0.0
	switch_cooldown_left = 0.0
	ult_left = 0.0
	basic_step = 0
	basic_cooldown = 0.0
	mark_left = 0.0
	_pending_skill_slot = -1
	_travel_left = 0.0
	_travel_from_positions.clear()
	# Skill cooldowns and ult gauge persist through death (separate pools).


func _start_swing(duration: float, arc_degrees: float, is_skill: bool) -> void:
	_swing_time = duration
	_swing_left = duration
	_swing_arc = arc_degrees
	_swing_is_skill = is_skill


func _begin_travel() -> void:
	_travel_from_positions = shard_positions()
	_travel_left = MORPH_TIME


# ---------------------------------------------------------------------------
# Shard layout — 12 discrete shards, visible gaps, never solid (§32).
# Positions are local to Elyra (foot pivot origin, body centre ≈ (0,-38))
# and indexed by stable shard id. layout_positions() is pure: same inputs,
# same arrangement, so QC/tests can freeze and count any frame headlessly.
# ---------------------------------------------------------------------------

func shard_positions() -> Array[Vector2]:
	var target := layout_positions(current_form, facing, _orbit_angle,
		_swing_progress(), _swing_arc, is_ultimate_active())
	if _travel_left > 0.0 and _travel_from_positions.size() == SHARD_COUNT:
		var progress := 1.0 - _travel_left / MORPH_TIME
		var out: Array[Vector2] = []
		out.resize(SHARD_COUNT)
		for id in SHARD_COUNT:
			out[id] = morph_position(_travel_from_positions[id], target[id],
				orbit_ring_position(id, _orbit_angle), progress, id)
		return relax_separation(out)
	return target


func _swing_progress() -> float:
	if _swing_left <= 0.0 or _swing_time <= 0.0:
		return -1.0 ## No swing: layout rests in its idle arrangement.
	return 1.0 - _swing_left / _swing_time


## Lateral offset of one orbit-reserve shard on the back arc: spread by
## slot in facing space, gently swaying so reserves read as flying, not
## parked. Sway (<=1.5 px) can never close the 18 px spacing to the
## 11 px longest-shard floor.
static func orbit_reserve_offset(slot: int, count: int, orbit_angle: float) -> float:
	var offset := (float(slot) - float(count - 1) * 0.5) * ORBIT_SPREAD
	return offset + sin(orbit_angle + float(slot) * 1.3) * 1.5


## Pure arrangement for one form. swing_t < 0 means idle (no sweep);
## 0..1 sweeps the weapon groups through swing_arc_degrees with per-slot
## lag/fan so segments never read as one rigid prop (§32.3). Orbit shards
## are never swept — they keep orbiting Elyra.
static func layout_positions(form: int, facing_dir: Vector2, orbit_angle: float, swing_t: float, swing_arc_degrees: float, ultimate: bool) -> Array[Vector2]:
	var fwd := facing_dir.normalized() if facing_dir.length() > 0.01 else Vector2.RIGHT
	var side := Vector2(-fwd.y, fwd.x)
	var anchor := Vector2(0.0, -36.0)
	var swinging := swing_t >= 0.0
	var sweep := deg_to_rad(minf(swing_arc_degrees, 200.0)) * (clampf(swing_t, 0.0, 1.0) - 0.5) if swinging else 0.0
	var reach := 1.0 + (0.35 * sin(clampf(swing_t, 0.0, 1.0) * PI) if swinging else 0.0)
	var groups := assignments_for(form, ultimate)
	var out: Array[Vector2] = []
	out.resize(SHARD_COUNT)
	for g in groups.size():
		var ids: Array = groups[g]
		for slot in ids.size():
			var pos := _slot_position(form, g, slot, ids.size(), anchor, fwd, side, orbit_angle, reach, swing_t)
			if g < 2 and swinging:
				# Lag grows toward the tip: the arrangement fans in motion.
				# Scythe crescent continues the shaft's lag (slots 6+) —
				# restarting it swung the crescent into the shaft.
				var lag_slot := slot + (6 if form == Form.SCYTHE and g == 1 else 0)
				pos = anchor + (pos - anchor).rotated(sweep * (0.82 + 0.03 * float(lag_slot)))
			out[int(ids[slot])] = pos
	return out


static func _slot_position(form: int, group: int, slot: int, count: int, anchor: Vector2, fwd: Vector2, side: Vector2, orbit_angle: float, reach: float, swing_t: float = -1.0) -> Vector2:
	if group == 2:
		# Orbit reserve: back arc in facing space, opposite the weapon
		# arrangement, so reserves never cross or cover the weapon groups
		# on any facing (screen-ellipse orbit collided on diagonals).
		# During a swing the arc ducks further back and spreads wider as
		# the weapon sweeps toward its extremes, so a freeze frame at
		# either end of even a 200-degree arc stays countable.
		var duck := 0.0
		var spread_scale := 1.0
		if swing_t >= 0.0:
			var extreme := absf(clampf(swing_t, 0.0, 1.0) * 2.0 - 1.0)
			duck = 18.0 * extreme
			spread_scale = 1.0 + 0.35 * extreme
		var lateral := orbit_reserve_offset(slot, count, orbit_angle) * spread_scale
		if swing_t >= 0.0:
			# Shift the whole reserve arc away from the sweep side.
			lateral -= 24.0 * (clampf(swing_t, 0.0, 1.0) * 2.0 - 1.0)
		# Slight arc curve (edges nearer) + constant lift off the feet.
		var depth := ORBIT_DEPTH + duck - lateral * lateral * 0.006
		return ORBIT_CENTER - fwd * depth + side * lateral + Vector2(0.0, -6.0)
	match form:
		Form.DUAL:
			# Two short arrangements at her hands (4 each; 6 in ultimate
			# when the orbit joins). Spacing 14 / 12.5 > longest shard.
			var hand := -1.0 if group == 0 else 1.0
			var spacing := 14.0 if count <= 4 else 13.0
			return anchor + side * hand * 20.0 \
				+ fwd * (8.0 + float(slot) * spacing) * reach \
				+ side * hand * float(slot) * 2.2
		Form.SWORD:
			if group == 0:
				# One long segmented arrangement (7; 10-shard greatblade
				# arrangement in ultimate). No hilt: it floats at her hand.
				var spacing := 13.5 if count <= 7 else 12.0
				var start := 10.0 if count <= 7 else 6.0
				return anchor + side * 14.0 + fwd * (start + float(slot) * spacing) * reach
			# Guard cluster: two shards flanking the base, gapped from the
			# blade and each other — a cluster, never a crossguard bar.
			var guard_side := 1.0 if slot == 0 else -1.0
			return anchor + side * 14.0 + side * guard_side * 15.0 + fwd * 4.0
		Form.SCYTHE:
			var shaft_dir := (fwd * 0.8 + side * 0.6).normalized()
			var shaft_side := Vector2(-shaft_dir.y, shaft_dir.x)
			if group == 0:
				# Segmented shard shaft: 6 gapped shards, never a pole.
				return anchor + shaft_dir * (-14.0 + float(slot) * 15.0) * reach
			# Crescent of 4 large shards (6 in ultimate), tapering outward.
			var tip := anchor + shaft_dir * (-14.0 + 5.0 * 15.0) * reach
			var step := 0.5 if count <= 4 else 0.42
			var a := -0.35 + float(slot) * step
			var radius := (18.0 + float(slot) * 13.0) if count <= 4 else (16.0 + float(slot) * 11.0)
			return tip + (shaft_side * cos(a) + shaft_dir * sin(a)) * radius * reach
	return anchor


## Draw direction for one shard: along its own group (slot neighbours),
## tangent for orbit shards. Pure, so orientation is testable too.
static func shard_direction(positions: Array[Vector2], form: int, ultimate: bool, shard_id: int, facing_dir: Vector2, orbit_angle: float) -> Vector2:
	var group := group_index_for_shard(form, ultimate, shard_id)
	var slot := slot_for_shard(form, ultimate, shard_id)
	if group == 2:
		# Reserve shards lie along the back arc: tangent = facing side.
		var fwd := facing_dir.normalized() if facing_dir.length() > 0.01 else Vector2.RIGHT
		return Vector2(-fwd.y, fwd.x)
	var ids: Array = assignments_for(form, ultimate)[group]
	if slot + 1 < ids.size():
		var to_next := positions[int(ids[slot + 1])] - positions[shard_id]
		if to_next.length() > 0.01:
			return to_next.normalized()
	if slot > 0:
		var from_prev := positions[shard_id] - positions[int(ids[slot - 1])]
		if from_prev.length() > 0.01:
			return from_prev.normalized()
	return facing_dir.normalized() if facing_dir.length() > 0.01 else Vector2.RIGHT


func _draw() -> void:
	var positions := shard_positions()
	var data := form_data()
	# White shards always (§26); element colour is edge-light only, and
	# Sword idle is white — Ember glow appears on skills/ult only (§27.3).
	var edge: Color = data["edge"]
	if current_form == Form.SWORD and not (_swing_is_skill and _swing_left > 0.0) and not is_ultimate_active():
		edge = Color(0.82, 0.84, 0.9)
	var ultimate := is_ultimate_active()
	for id in positions.size():
		var p := positions[id]
		var dir := shard_direction(positions, current_form, ultimate, id, facing, _orbit_angle)
		# Only orbit shards bob; weapon shards hold their locked formation.
		if group_index_for_shard(current_form, ultimate, id) == 2:
			p.y += sin(_time * 3.0 + float(id) * 1.7) * 1.2
		var dims := shard_dimensions(id) ## 4L / 5M / 3S, visibly distinct.
		var perp := Vector2(-dir.y, dir.x)
		# Discrete elongated diamond — gaps between neighbours stay visible
		# because every shard is shorter than its in-group spacing.
		var points := PackedVector2Array([
			p + dir * dims.x * 0.5,
			p + perp * dims.y * 0.5,
			p - dir * dims.x * 0.5,
			p - perp * dims.y * 0.5,
		])
		draw_colored_polygon(points, Color(0.97, 0.98, 1.0))
		# Dark under-outline first: white shards must stay countable on
		# light marble/tan floors, not only on dark ground.
		var outline := PackedVector2Array([points[0], points[1], points[2], points[3], points[0]])
		draw_polyline(outline, Color(0.13, 0.11, 0.2, 0.9), 2.8)
		draw_polyline(outline, edge, 1.4)
		# Bright core facet so shards read white, never corruption purple.
		draw_line(p - dir * dims.x * 0.28, p + dir * dims.x * 0.28,
			Color(1.0, 1.0, 1.0), 1.6)
