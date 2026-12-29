class_name CastResidency
extends RefCounted
## Cycle11 residency streaming prototype (Q-10/Q-11/Q-12): pure
## per-state cast loading planner. No ResourceLoader, no nodes, no
## art preloads -- same seam pattern as resource_streaming.gd.
## Cycle12: the threaded adapter (cast_residency_adapter.gd)
## wires this planner into the enemy/NPC/Elyra loaders behind a
## default-off flag; loaders still pull whole .tres pages (page:
## groups) until per-state split pages exist.
##
## Why per-state: one wired cast page is 30 MiB (idle+walk or
## idle+talk, 2048x3840) or 72 MiB (full 5-state, 4096x4608) of
## decoded RGBA, and loading a .tres pulls the whole page even
## when only idle is on screen. Split by state (cell 256x384 =
## 0.375 MiB), the same sets cost idle 12 / walk 18 / attack 21 /
## hurt 6 / death 15 / talk 18 MiB and only displayed + prefetched
## states need to be resident. Verified against the real pages by
## tools/cast_residency_model.py; evidence:
## studio/evidence/residency-cycle11/README.md.
##
## Guarantees:
## - Hard byte cap: resident effective MiB never exceeds the
##   configured budget except for pinned (currently displayed)
##   groups, which always load and are flagged over_budget --
##   an invisible displayed state is a soft-lock, mirroring the
##   player-cell rule in resource_streaming.gd.
## - Pinned groups are never evicted. Unpinned groups evict
##   least-recently-requested first (deterministic tie-break by
##   group id), so pacing a state boundary thrashes nothing that
##   was requested recently.
## - Excess non-pinned requests defer with a named reason, in
##   caller priority order; they are never silently dropped.
## - Compression is a divisor on RGBA MiB (1 = lossless,
##   4 = ASTC 4x4 / ETC2 RGBA8 at 1 B/px, 9 = ASTC 6x6).
##   The planner does not decide Q-10; it makes the consequence
##   of each decision a number the caller must fit under cap.

## D27 (Neonyne 2026-12-28 cycle16): NO hard RAM cap.
## Resident sprites ~512 MiB GUIDE, full game ~1.5-2 GB
## guide; target the user's 12 GB RAM phone class first,
## do not use it all, leave headroom. Guide supersedes
## D23 256 MiB max-safe (cycle13; 80 hard/64 target before).
## Over-guide is optimization/streaming debt, never a FAIL
## gate solely on budget. Streaming still required: static
## worst 914.23 MiB is over guide. This planner's clamp at
## the guide is working-set enforcement for streaming (pinned
## displayed groups still load over guide, flagged), not a
## device RAM hard cap. Design caps below (54/72/37.47)
## unchanged -- raising caps to fill 512 was not decided.
## Masters authored 512x768 in a 256x384 runtime cell (D23,
## unchanged): planner costs below are 256-cell costs;
## resident 512 masters would cost 4x (S2 541.47, over
## guide) and must not ship resident.
const GUIDE_MIB := 512.0 ## D27 sprite guide, not a hard cap.
const MAX_SAFE_MIB := GUIDE_MIB ## Compat alias; name retired.
const TARGET_MIB := GUIDE_MIB ## Compat alias, not a target gate.
const HARD_MIB := GUIDE_MIB ## Compat alias, NOT a hard cap.
const CELL_MIB := 0.375 ## 256x384 cell, RGBA8: 256*384*4/2^20.
## Design caps (RGBA-equivalent MiB, before compression divisor).
## Elyra: loco idle+walk+run 36 + ultimate 18 worst case.
## Cast cache: e.g. two full enemy types idle+walk (60) + one
## hurt/death transient, or named idle x3 (36) + detailed NPCs.
## Overhead reserve is the audit's non-cast always set (UI,
## models/other, world, Briarford registry, worst region);
## it is reserved, not managed, by this planner.
const ELYRA_CAP_RGBA_MIB := 54.0
const CAST_CACHE_CAP_RGBA_MIB := 72.0
const OVERHEAD_RESERVE_RGBA_MIB := 37.47
## Enforced planner budget (2026-12-29): Elyra + cast caps.
## Overhead is reserved outside the planner (UI/models/world),
## so S2 = 126 + 37.47 = 163.47 MiB. Before this, the shared
## adapter never configured a budget and the planner defaulted
## to the 512 MiB guide -- the S2 bound was arithmetic only,
## not enforced. Pinned displayed groups still load over
## budget, flagged; non-pinned prefetch evicts/defers at 126.
## This is a streaming working-set budget, not a hard RAM cap
## (D27: 12 GB class, leave headroom, ~512 MiB sprite guide).
const PLANNER_BUDGET_RGBA_MIB := 126.0 ## 54 + 72, see above.
## Encounter rule (cycle12): at most 3 distinct sprite
## archetypes co-resident per encounter. Rationale: 4-archetype
## pinned worst (attack+walk x2 = 78 RGBA MiB) busts the 72 cast
## allocation (cycle11 known hole); 3 archetypes bound at
## attack 21 + walk 18 + idle 12 = 51, inside allocation with
## hurt/death transient headroom. Authored spawns are audited
## against this in tools/residency_audit.py.
const MAX_ENCOUNTER_ARCHETYPES := 3
const MIN_DIVISOR := 1.0
const MAX_DIVISOR := 16.0

## Per-state RGBA MiB by set kind. Frames per state are the
## manifest/tres counts (8 dirs): idle 4, walk 6, attack 7,
## hurt 2, death 5, talk 6 frames per dir.
const STATE_RGBA_MIB := {
	"idle": 12.0, ## 32 cells
	"walk": 18.0, ## 48 cells
	"attack": 21.0, ## 56 cells
	"hurt": 6.0, ## 16 cells
	"death": 15.0, ## 40 cells
	"talk": 18.0, ## 48 cells
}
## Elyra body actions (already per-action pages; shards are
## per-crystal by default and not counted here). attack_sword /
## attack_scythe alias the attack_dual page (byte-identical,
## pinned by test_elyra_residency_cycle3), so one form attack
## is 12 MiB whichever form is equipped.
const ELYRA_ACTION_RGBA_MIB := {
	"idle": 12.0, "walk": 12.0, "run": 12.0, "dash": 9.0,
	"hurt": 9.0, "talk": 12.0, "kneel": 9.0,
	"attack": 12.0, "ultimate": 18.0, "death": 12.0,
}
## Whole-page costs today (what a .tres load actually pulls),
## for before/after accounting in tests and the model tool.
const WHOLE_PAGE_RGBA_MIB := {
	"cast8dir": 30.0, ## named idle+talk 2048x3840
	"core8dir": 30.0, ## enemy idle+walk 2048x3840
	"full8dir": 72.0, ## enemy 5-state 4096x4608
	"boss_phases": 18.0, ## 2048x2304, not bound today
	"detailed_npc": 12.0, ## 32 loose 256x384 frames
	"detailed_portrait_pair": 1.125, ## 2x 384x384
}

var budget_mib: float = HARD_MIB
var compression_divisor: float = 1.0
var _resident := {} ## group_id -> RGBA MiB (float)
var _last_used := {} ## group_id -> tick (int)
var _tick: int = 0


## Apply budget/divisor with clamps; returns adjustment notes.
## Non-finite values are rejected, never coerced.
func configure(p_budget_mib: float, p_divisor: float) -> Array[String]:
	var notes: Array[String] = []
	if is_finite(p_budget_mib) and p_budget_mib > 0.0:
		budget_mib = minf(p_budget_mib, HARD_MIB)
		if budget_mib != p_budget_mib:
			notes.append("budget clamped to D27 guide")
	else:
		notes.append("budget rejected (not finite positive); kept")
	if is_finite(p_divisor):
		compression_divisor = clampf(p_divisor, MIN_DIVISOR,
				MAX_DIVISOR)
		if compression_divisor != p_divisor:
			notes.append("divisor clamped to hard bounds")
	else:
		notes.append("divisor rejected (not finite); kept")
	return notes


## RGBA MiB of a group id, or -1.0 when unknown. Group ids:
## "elyra:<action>", "cast:<set_id>:<state>",
## "page:<whole_page_kind>:<set_id>" (today's whole-page load).
static func group_rgba_mib(group_id: String) -> float:
	var parts := group_id.split(":")
	if parts.size() == 2 and parts[0] == "elyra":
		return float(ELYRA_ACTION_RGBA_MIB.get(parts[1], -1.0))
	if parts.size() == 3 and parts[0] == "cast" and parts[1] != "":
		return float(STATE_RGBA_MIB.get(parts[2], -1.0))
	if parts.size() == 3 and parts[0] == "page" and parts[2] != "":
		return float(WHOLE_PAGE_RGBA_MIB.get(parts[1], -1.0))
	return -1.0


## Group id from an untyped caller entry: String/StringName only,
## else "" (unknown group). String([])/String({}) error and
## String(123) would invent an id, so never coerce.
static func _gid(value: Variant) -> String:
	if typeof(value) in [TYPE_STRING, TYPE_STRING_NAME]:
		return String(value)
	return ""


func effective_mib(rgba_mib: float) -> float:
	return rgba_mib / compression_divisor


func resident_rgba_mib() -> float:
	var total := 0.0
	for v in _resident.values():
		total += float(v)
	return total


func resident_effective_mib() -> float:
	return effective_mib(resident_rgba_mib())


func is_resident(group_id: String) -> bool:
	return _resident.has(group_id)


func resident_ids() -> Array:
	var ids := _resident.keys()
	ids.sort()
	return ids


## Plan one frame/encounter request. `wanted` is priority order
## (displayed first, then prefetch). `pinned` subset of wanted
## is currently displayed: always resident after the call, never
## evicted. Returns {load, evict, deferred:[{id,reason}],
## resident_effective_mib, over_budget}. The caller performs
## the actual threaded load/free; this only decides.
func request(wanted: Array, pinned: Array) -> Dictionary:
	_tick += 1
	var pinned_set := {}
	for id in pinned:
		if _gid(id) != "":
			pinned_set[_gid(id)] = true
	# Dedupe wanted (priority order kept): a repeated id is one
	# group, so it must not defer twice or double-count touches.
	# Invalid entries collapse to one "" unknown_group deferral.
	var unique_wanted: Array = []
	var seen := {}
	for id in wanted:
		var gid := _gid(id)
		if not seen.has(gid):
			seen[gid] = true
			unique_wanted.append(gid)
	wanted = unique_wanted
	var load: Array[String] = []
	var evict: Array[String] = []
	var deferred: Array = []
	# Touch everything wanted so LRU reflects this request.
	# Entries for groups that end up deferred/evicted are
	# pruned before return (below): LRU bookkeeping stays
	# bounded by the resident set, never by request history.
	for id in wanted:
		if _gid(id) != "":
			_last_used[_gid(id)] = _tick
	# Pinned first: load unconditionally (flagged if over cap).
	for id in wanted:
		var gid := _gid(id)
		if not pinned_set.has(gid):
			continue
		if group_rgba_mib(gid) < 0.0:
			deferred.append({"id": gid, "reason": "unknown_group"})
		elif not _resident.has(gid):
			_resident[gid] = group_rgba_mib(gid)
			load.append(gid)
	# Pinned loads may have pushed us over cap: evict LRU
	# unpinned, unwanted residents before deferring anything.
	# (Pinned alone over cap stays, flagged over_budget.)
	var wanted_set := {}
	for id in wanted:
		if _gid(id) != "":
			wanted_set[_gid(id)] = true
	while resident_effective_mib() > budget_mib:
		var victim := _lru_victim(wanted_set, pinned_set)
		if victim == "":
			break
		_resident.erase(victim)
		evict.append(victim)
	# Non-pinned in priority order: fit, evicting LRU unpinned
	# residents that are not wanted this tick, else defer.
	for id in wanted:
		var gid := _gid(id)
		if pinned_set.has(gid) or _resident.has(gid):
			continue
		var cost := group_rgba_mib(gid)
		if cost < 0.0:
			deferred.append({"id": gid, "reason": "unknown_group"})
			continue
		while effective_mib(resident_rgba_mib() + cost) \
				> budget_mib:
			var victim := _lru_victim(wanted_set, pinned_set)
			if victim == "":
				break
			_resident.erase(victim)
			evict.append(victim)
		if effective_mib(resident_rgba_mib() + cost) <= budget_mib:
			_resident[gid] = cost
			load.append(gid)
		else:
			deferred.append({"id": gid,
					"reason": "over_budget_no_evictable"})
	# Bound LRU bookkeeping to residents: deferred, unknown and
	# evicted groups keep no _last_used entry (a later request
	# that loads one re-touches it then). Without this, varied
	# deferred/unknown ids grew the dict for the whole session.
	for gid in _last_used.keys():
		if not _resident.has(gid):
			_last_used.erase(gid)
	return {
		"load": load,
		"evict": evict,
		"deferred": deferred,
		"resident_effective_mib": resident_effective_mib(),
		"resident_rgba_mib": resident_rgba_mib(),
		"over_budget": resident_effective_mib() > budget_mib,
	}


## Explicit release (encounter exit, region unload). Pinned-ness
## is per-request, so release is unconditional; returns the ids
## that were actually resident.
func release(ids: Array) -> Array[String]:
	var freed: Array[String] = []
	for id in ids:
		var gid := _gid(id)
		if gid != "" and _resident.erase(gid):
			_last_used.erase(gid) # no unbounded LRU bookkeeping
			freed.append(gid)
	return freed


func release_all() -> Array[String]:
	var freed: Array[String] = []
	for id in resident_ids():
		freed.append(String(id))
	_resident.clear()
	_last_used.clear()
	return freed


## LRU unpinned, unwanted resident; "" when none evictable.
## Deterministic: lowest tick, then lowest group id.
func _lru_victim(wanted_set: Dictionary,
		pinned_set: Dictionary) -> String:
	var best := ""
	var best_tick := 0
	for id in _resident.keys():
		var gid := String(id)
		if pinned_set.has(gid) or wanted_set.has(gid):
			continue
		var t := int(_last_used.get(gid, 0))
		if best == "" or t < best_tick \
				or (t == best_tick and gid < best):
			best = gid
			best_tick = t
	return best


## Encounter rule check, pure: distinct archetype ids in caller
## (priority) order. Returns {ok, distinct, excess, cap} where
## excess = distinct ids beyond MAX_ENCOUNTER_ARCHETYPES, in
## order. Duplicates of one archetype are one resident set and
## never excess. Empty ids are ignored (unmapped = capsule, no
## cast page resident).
static func validate_encounter(archetype_ids: Array) -> Dictionary:
	var distinct: Array[String] = []
	for id in archetype_ids:
		var aid := _gid(id)
		if aid != "" and aid not in distinct:
			distinct.append(aid)
	var excess: Array[String] = []
	for i in range(MAX_ENCOUNTER_ARCHETYPES, distinct.size()):
		excess.append(distinct[i])
	return {"ok": excess.is_empty(), "distinct": distinct,
			"excess": excess, "cap": MAX_ENCOUNTER_ARCHETYPES}
