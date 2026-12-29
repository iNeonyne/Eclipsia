class_name CastResidencyAdapter
extends RefCounted
## Cycle12 integrator wiring: threaded load/free adapter behind
## the pure CastResidency planner (cast_residency.gd, cycle11).
## Loaders (enemy_sprite_layer, npc_sprite_layer,
## elyra_hd2d_controller) request planner groups through the
## shared adapter instead of bare load() when `enabled`.
## Cycle18 adoption (Neonyne GO): DEFAULT ON, loaders bind
## per-state split pages (assets/characters/split/), whole
## pages export-excluded. Flag-off is the legacy rollback
## path and also requires reverting the export excludes.
## ASTC Q-10 + device proof still owed (evidence
## studio/evidence/residency-adopt-cycle18/README.md).
##
## Semantics:
## - request(): planner decides load/evict/deferred; adapter
##   starts ResourceLoader threaded loads for `load` groups
##   with a registered path, drops held refs for `evict`.
##   Deferred groups are never threaded-requested and never
##   silently legacy-loaded by callers (that would bust the
##   bound invisibly); callers fall back visibly instead.
## - acquire_blocking(): displayed (pinned) group a loader
##   needs now. Collects an in-flight threaded load (blocking
##   load_threaded_get, same contract as Elyra's
##   _collect_pending) or starts one. Refcounted: N enemies
##   sharing one sprite set hold ONE planner group; release()
##   drops the planner group + held resource only at zero.
## - Refcounted (displayed) groups are pinned into every
##   request, so eviction can never free a page on screen.
## - Threaded failure releases the planner group (never fake
##   resident) and records failures[gid]; a later request may
##   retry. Whether dropping the held ref returns loader-cache
##   / VRAM memory is device NOT RUN.
## - Encounter rule: request_encounter() enforces
##   CastResidency.MAX_ENCOUNTER_ARCHETYPES distinct archetypes;
##   excess archetypes' groups defer with reason
##   "encounter_archetype_cap" unless pinned (already
##   displayed: loads, flagged in encounter_violations --
##   an invisible displayed enemy is worse than a flagged
##   over-cap encounter, mirroring the pinned rule).

const Planner := preload("res://scripts/world/cast_residency.gd")
## Flag default ON since cycle18 adoption. Rollback: const
## false (or ProjectSettings key) + revert export excludes.
const DEFAULT_ENABLED := true
const SETTING_KEY := "eclipsia/cast_residency_enabled"

# Untyped on purpose: cast_residency.gd's class_name is not in
# the global class cache until an import registers it, so a
# typed `planner: CastResidency` fails compilation tree-wide
# (cycle12 QC). Preload consts are the type contract here.
static var _shared = null

var enabled: bool = DEFAULT_ENABLED
var planner = Planner.new()
var failures: Dictionary = {} ## gid -> reason, last failure
var last_plan: Dictionary = {}
var _paths: Dictionary = {} ## gid -> res:// path
var _held: Dictionary = {} ## gid -> Resource (strong ref)
var _inflight: Dictionary = {} ## gid -> path (threaded)
var _refs: Dictionary = {} ## gid -> acquire refcount


## Default budget is the enforced S2 planner budget
## (Elyra 54 + cast 72 = 126 MiB, overhead reserved outside
## the planner), NOT the planner's 512 MiB guide default.
## configure() remains for tests / a future ASTC divisor.
func _init() -> void:
	planner.configure(Planner.PLANNER_BUDGET_RGBA_MIB, 1.0)


static func shared():
	if _shared == null:
		# Self class_name is likewise unregistered pre-import;
		# load-by-path is the only reliable constructor here.
		_shared = load("res://scripts/world/"
				+ "cast_residency_adapter.gd").new()
		if ProjectSettings.has_setting(SETTING_KEY):
			_shared.enabled = bool(
					ProjectSettings.get_setting(SETTING_KEY))
	return _shared


## Test/integrator reset: drop the shared adapter (and with it
## every held ref + planner state). Loaders must release first
## in live use; tests use fresh instances instead.
static func reset_shared() -> void:
	_shared = null


## --- group id builders (single spelling, planner contract) --

static func cast_state_group(set_id: String, state: String) -> String:
	return "cast:" + set_id + ":" + state


static func enemy_page_group(sprite_id: String, full: bool) -> String:
	return "page:" + ("full8dir" if full else "core8dir") \
			+ ":" + sprite_id


static func npc_page_group(id: String, detailed: bool) -> String:
	return "page:" + ("detailed_npc" if detailed else "cast8dir") \
			+ ":" + id


## Elyra form attacks alias one page (PAGE_ALIAS in the
## controller), so they share one planner group.
static func elyra_group(action: String) -> String:
	if action in ["attack_dual", "attack_sword", "attack_scythe"]:
		return "elyra:attack"
	return "elyra:" + action


## --- configuration -------------------------------------------

## Budget/divisor passthrough; divisor > 1 only after the
## ASTC decision lands (planner clamps, notes returned).
func configure(budget_mib: float, divisor: float) -> Array[String]:
	return planner.configure(budget_mib, divisor)


func register_group(gid: String, path: String) -> bool:
	if Planner.group_rgba_mib(gid) < 0.0 \
			or not path.begins_with("res://"):
		return false
	_paths[gid] = path
	return true


func is_held(gid: String) -> bool:
	return _held.has(gid)


func held_resource(gid: String) -> Resource:
	return _held.get(gid) as Resource


func refcount(gid: String) -> int:
	return int(_refs.get(gid, 0))


## --- planner request + threaded execution --------------------

## wanted = priority order, pinned = displayed subset.
## paths = optional gid -> path registrations for this call.
## Flag off: no planner state touched, no threaded loads;
## {enabled:false,...} tells the caller to use its legacy path.
func request(wanted: Array, pinned: Array,
		paths: Dictionary = {}) -> Dictionary:
	if not enabled:
		return {"enabled": false, "load": [], "evict": [],
				"deferred": [], "threaded": [],
				"over_budget": false,
				"resident_effective_mib":
					planner.resident_effective_mib()}
	# Untyped caller dict: only String gid -> String res:// path
	# registers; a typed `for gid: String` loop or String(value)
	# coercion would error/invent ids on hostile input.
	for key: Variant in paths:
		if typeof(key) in [TYPE_STRING, TYPE_STRING_NAME] \
				and typeof(paths[key]) in [TYPE_STRING,
						TYPE_STRING_NAME]:
			register_group(String(key), String(paths[key]))
	# Displayed (refcounted) groups ride every request pinned:
	# eviction must never free a page a loader is showing.
	var all_wanted: Array = []
	var all_pinned: Array = []
	for gid: String in _refs:
		if int(_refs[gid]) > 0:
			all_wanted.append(gid)
			all_pinned.append(gid)
	for id in wanted:
		# Invalid entries become "" so the planner defers them as
		# unknown_group (named, never silently dropped/coerced).
		var gid := String(id) if typeof(id) in [TYPE_STRING,
				TYPE_STRING_NAME] else ""
		if gid not in all_wanted:
			all_wanted.append(gid)
	for id in pinned:
		if typeof(id) in [TYPE_STRING, TYPE_STRING_NAME] \
				and String(id) not in all_pinned:
			all_pinned.append(String(id))
	var plan: Dictionary = planner.request(all_wanted, all_pinned)
	for gid: String in plan["evict"]:
		_held.erase(gid) # refcounted groups are pinned, never here
	var threaded: Array[String] = []
	for gid: String in plan["load"]:
		if _start_threaded(gid):
			threaded.append(gid)
	plan["enabled"] = true
	plan["threaded"] = threaded
	last_plan = plan
	return plan


## Encounter composition gate (<=3 distinct archetypes).
## archetype_groups: archetype -> [gid,...], insertion order =
## priority. Excess archetypes defer (reason
## encounter_archetype_cap) unless a group is pinned, in which
## case it loads and the archetype is flagged a violation.
func request_encounter(archetype_groups: Dictionary,
		pinned: Array, paths: Dictionary = {}) -> Dictionary:
	var verdict: Dictionary = Planner.validate_encounter(
			archetype_groups.keys())
	var excess: Array = verdict["excess"]
	var wanted: Array = []
	var deferred_extra: Array = []
	var violations: Array[String] = []
	for key: Variant in archetype_groups:
		if typeof(key) not in [TYPE_STRING, TYPE_STRING_NAME]:
			continue # unmapped archetype: no cast page resident
		var archetype := String(key)
		var groups: Variant = archetype_groups[key]
		if typeof(groups) not in [TYPE_ARRAY,
				TYPE_PACKED_STRING_ARRAY]:
			deferred_extra.append({"id": archetype,
					"reason": "invalid_archetype_groups"})
			continue
		for id in groups:
			var gid := String(id) if typeof(id) in [TYPE_STRING,
					TYPE_STRING_NAME] else ""
			if gid == "":
				deferred_extra.append({"id": gid,
						"reason": "unknown_group"})
			elif archetype in excess and gid not in pinned:
				deferred_extra.append({"id": gid,
						"reason": "encounter_archetype_cap"})
			else:
				if archetype in excess \
						and archetype not in violations:
					violations.append(archetype)
				if gid not in wanted:
					wanted.append(gid)
	var plan := request(wanted, pinned, paths)
	(plan["deferred"] as Array).append_array(deferred_extra)
	plan["encounter"] = verdict
	plan["encounter_violations"] = violations
	last_plan = plan
	return plan


## Displayed group needed now: pinned request + blocking
## collect. Returns the resource (refcount +1; caller must
## release(gid)) or null when disabled / unknown / load
## failed. Null while enabled means the caller must fall back
## visibly, NOT legacy-load around the bound.
func acquire_blocking(gid: String, path: String) -> Resource:
	if not enabled:
		return null
	register_group(gid, path)
	if _held.has(gid):
		# Still account it as displayed for this tick.
		request([gid], [gid])
		_refs[gid] = refcount(gid) + 1
		return _held[gid]
	var plan := request([gid], [gid])
	if gid not in plan["load"] and not planner.is_resident(gid):
		failures[gid] = "deferred_pinned" # unknown group
		return null
	var res := _collect_blocking(gid)
	if res == null:
		planner.release([gid]) # never fake resident
		return null
	_refs[gid] = refcount(gid) + 1
	return res


## Drop one acquire ref; at zero the planner group and held
## resource go. In-flight threaded loads cannot be cancelled:
## the entry is dropped and poll() discards the result (a
## re-acquire before poll reuses the same in-flight load).
func release(gid: String) -> bool:
	if refcount(gid) <= 0:
		return false
	_refs[gid] = refcount(gid) - 1
	if int(_refs[gid]) > 0:
		return true
	_refs.erase(gid)
	planner.release([gid])
	_held.erase(gid)
	return true


## Collect finished threaded loads into held refs (at most
## `limit` per call, hitch budget like StreamingCoordinator).
## Failures release the planner group + record the reason.
## Returns gids collected this call.
func poll(limit: int = 1) -> Array[String]:
	var done: Array[String] = []
	if not enabled:
		return done
	for gid: String in _inflight.keys():
		if done.size() >= limit:
			break
		var path := String(_inflight[gid])
		var status := ResourceLoader.load_threaded_get_status(path)
		if status == ResourceLoader.THREAD_LOAD_IN_PROGRESS:
			continue
		_inflight.erase(gid)
		if status != ResourceLoader.THREAD_LOAD_LOADED:
			# Drain the failed request so a retry starts clean.
			ResourceLoader.load_threaded_get(path)
			planner.release([gid])
			failures[gid] = "threaded_status_%d" % status
			continue
		var res := ResourceLoader.load_threaded_get(path)
		if res == null:
			planner.release([gid])
			failures[gid] = "threaded_null"
			continue
		if not planner.is_resident(gid):
			continue # released/evicted while in flight: discard
		_held[gid] = res
		failures.erase(gid)
		done.append(gid)
	return done


func stats() -> Dictionary:
	return {
		"enabled": enabled,
		"budget_mib": planner.budget_mib,
		"compression_divisor": planner.compression_divisor,
		"resident_ids": planner.resident_ids(),
		"resident_effective_mib": planner.resident_effective_mib(),
		"held_ids": _held.keys(),
		"inflight_ids": _inflight.keys(),
		"refcounts": _refs.duplicate(),
		"failures": failures.duplicate(),
		"over_budget": planner.resident_effective_mib()
				> planner.budget_mib,
	}


func _start_threaded(gid: String) -> bool:
	if _held.has(gid) or _inflight.has(gid):
		return false
	var path := String(_paths.get(gid, ""))
	if path == "" or not ResourceLoader.exists(path):
		# Planner group with no loadable page yet (per-state
		# split pages do not exist): accounting only, flagged
		# so nobody reads it as a real resident texture.
		failures[gid] = "no_registered_path"
		return false
	if ResourceLoader.load_threaded_request(path) != OK:
		planner.release([gid])
		failures[gid] = "threaded_request_error"
		return false
	_inflight[gid] = path
	return true


func _collect_blocking(gid: String) -> Resource:
	if _held.has(gid):
		return _held[gid]
	if not _inflight.has(gid) and not _start_threaded(gid):
		return null
	var path := String(_inflight[gid])
	var res := ResourceLoader.load_threaded_get(path) # blocks
	_inflight.erase(gid)
	if res == null:
		failures[gid] = "threaded_null"
		return null
	_held[gid] = res
	failures.erase(gid)
	return res
