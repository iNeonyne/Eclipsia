class_name ChunkStreaming
extends RefCounted
## Chunk streaming load/unload CONTRACT (Playbooks 20 §9-10, 21 §10).
## Manifest + residency state machine only: no ResourceLoader, no
## nodes. StreamingCoordinator is the adapter that may execute the
## plan (threaded load/instantiate/free); tests drive this core
## directly. Guarantees: hysteresis (load radius < unload radius),
## bounded loads/unloads per tick + resident bytes, pins (fast
## travel/interior/cutscene claims) never unload, failed loads back
## off, a dropped in-flight load lands in a small LRU cache instead
## of instantiating, and activation is refused until the chunk's
## save deltas are marked applied (20 §10.4 order). Deterministic:
## candidates sort by (distance to bounds, id).

const UNLOADED := &"unloaded"
const QUEUED := &"queued"
const LOADING := &"loading"
const LOADED := &"loaded" ## resident, not simulating
const ACTIVE := &"active"
const DORMANT := &"dormant" ## resident, simulation off (mid ring)
const UNLOADING := &"unloading"
const CACHED := &"cached" ## resource kept, no instance
const FAILED := &"failed"
const RESIDENT_STATES: Array[StringName] = [LOADED, ACTIVE, DORMANT]
const MAX_CHUNKS := 512

var load_radius_m := 96.0 ## ~1.5 cells of 64 m (21 §10)
var unload_radius_m := 160.0
var active_radius_m := 80.0
var max_loads_per_tick := 2
var max_unloads_per_tick := 2
var max_resident_bytes := 64 * 1024 * 1024
var failure_cooldown_ticks := 30
var cache_cap := 4

var _chunks: Dictionary = {} ## id -> entry Dictionary
var _cache_lru: Array[String] = [] ## oldest first
var _tick := 0


## Finite numeric config value, else current + a rejection note
## (ResourceStreaming pattern: NaN radii would silently disable
## every distance comparison in plan()).
func _cfg_float(config: Dictionary, key: String, current: float,
		notes: Array[String]) -> float:
	if not config.has(key):
		return current
	var value: Variant = config[key]
	if typeof(value) in [TYPE_INT, TYPE_FLOAT] \
			and is_finite(float(value)):
		return float(value)
	notes.append(key + " rejected (not a finite number); kept current")
	return current


func _cfg_int(config: Dictionary, key: String, current: int,
		lo: int, hi: int, notes: Array[String]) -> int:
	# Clamp as float before int() so 1e308 cannot overflow int().
	return int(clampf(_cfg_float(config, key, float(current), notes),
			float(lo), float(hi)))


func configure(config: Dictionary) -> Array[String]:
	var notes: Array[String] = []
	load_radius_m = clampf(_cfg_float(config, "load_radius_m",
		load_radius_m, notes), 8.0, 1024.0)
	unload_radius_m = clampf(_cfg_float(config, "unload_radius_m",
		unload_radius_m, notes), 16.0, 2048.0)
	active_radius_m = clampf(_cfg_float(config, "active_radius_m",
		active_radius_m, notes), 8.0, 1024.0)
	if unload_radius_m <= load_radius_m:
		unload_radius_m = load_radius_m + 16.0
		notes.append("unload_radius raised above load_radius (hysteresis)")
	max_loads_per_tick = _cfg_int(config, "max_loads_per_tick",
		max_loads_per_tick, 1, 16, notes)
	max_unloads_per_tick = _cfg_int(config, "max_unloads_per_tick",
		max_unloads_per_tick, 1, 16, notes)
	max_resident_bytes = _cfg_int(config, "max_resident_bytes",
		max_resident_bytes, 1024 * 1024, 512 * 1024 * 1024, notes)
	failure_cooldown_ticks = _cfg_int(config,
		"failure_cooldown_ticks", failure_cooldown_ticks, 0, 10000, notes)
	cache_cap = _cfg_int(config, "cache_cap", cache_cap, 0, 64, notes)
	_trim_cache() # a shrunken cap applies now, not next cache entry
	return notes


func _cost_bytes(def: Dictionary) -> int:
	var raw: Variant = def.get("cost_bytes", 4 * 1024 * 1024)
	if typeof(raw) not in [TYPE_INT, TYPE_FLOAT] \
			or not is_finite(float(raw)):
		return 4 * 1024 * 1024
	return int(clampf(float(raw), 0.0, float(max_resident_bytes)))


## String/StringName field value, else "" (wrong types must fail
## validation below, never coerce: String(123) would invent an id,
## String([]) errors, bool("false") is true).
static func _str_field(value: Variant) -> String:
	if typeof(value) in [TYPE_STRING, TYPE_STRING_NAME]:
		return String(value)
	return ""


## Neighbours as a clean Array[String]: Array/PackedStringArray of
## non-empty String/StringName ids, deduped, never self. Anything
## else appends an error (the old `(x as Array).duplicate()` cast
## crashed register() on a non-Array neighbours value). Unknown
## ids stay legal here (forward refs); validate_manifest() reports
## them once the whole manifest is in.
func _neighbours(def: Dictionary, id: String,
		errors: Array[String]) -> Array[String]:
	var out: Array[String] = []
	if not def.has("neighbours"):
		return out
	var raw: Variant = def["neighbours"]
	if typeof(raw) not in [TYPE_ARRAY, TYPE_PACKED_STRING_ARRAY]:
		errors.append("neighbours must be an Array[String]: " + id)
		return out
	for entry: Variant in raw:
		var neighbour := _str_field(entry).strip_edges()
		if neighbour == "" or neighbour == id:
			errors.append("invalid neighbour of " + id)
		elif neighbour not in out:
			out.append(neighbour)
	return out


## Manifest entry: {id, scene_path, bounds:Rect2 (XZ metres),
## cost_bytes, neighbours:Array[String], proxy_path, auto:bool}.
## auto=false chunks load only via pin/request (models layer,
## interiors). No runtime folder scanning (20 §9).
func register(def: Dictionary) -> Dictionary:
	var id := _str_field(def.get("id", "")).strip_edges()
	var errors: Array[String] = []
	if id == "":
		errors.append("empty id")
	elif _chunks.has(id):
		errors.append("duplicate id: " + id)
	elif _chunks.size() >= MAX_CHUNKS:
		errors.append("manifest full")
	var path := _str_field(def.get("scene_path", ""))
	if not path.begins_with("res://") or not path.ends_with(".tscn"):
		errors.append("scene_path must be a res:// .tscn: " + path)
	var bounds: Rect2 = def.get("bounds", Rect2()) \
			if typeof(def.get("bounds")) == TYPE_RECT2 else Rect2()
	if not (is_finite(bounds.position.x) and is_finite(bounds.position.y)
			and is_finite(bounds.size.x) and is_finite(bounds.size.y)) \
			or bounds.size.x <= 0.0 or bounds.size.y <= 0.0:
		errors.append("empty bounds: " + id)
	var proxy := _str_field(def.get("proxy_path", ""))
	if def.has("proxy_path") and typeof(def["proxy_path"]) \
			not in [TYPE_STRING, TYPE_STRING_NAME]:
		errors.append("proxy_path must be res://: " + id)
	elif proxy != "" and not proxy.begins_with("res://"):
		errors.append("proxy_path must be res://: " + proxy)
	var neighbours := _neighbours(def, id, errors)
	var auto_raw: Variant = def.get("auto", true)
	if typeof(auto_raw) != TYPE_BOOL:
		errors.append("auto must be bool: " + id)
	if not errors.is_empty():
		return {"ok": false, "errors": errors}
	_chunks[id] = {
		"id": id, "scene_path": path, "bounds": bounds,
		"cost_bytes": _cost_bytes(def),
		"neighbours": neighbours,
		"proxy_path": proxy, "auto": bool(auto_raw),
		"state": UNLOADED, "pins": {}, "dropped": false,
		"deltas_applied": false, "failed_until": -1,
	}
	return {"ok": true, "errors": errors}


func validate_manifest() -> Array[String]:
	var errors: Array[String] = []
	for id: String in _chunks:
		for neighbour: Variant in _chunks[id]["neighbours"]:
			if not _chunks.has(String(neighbour)):
				errors.append("unknown neighbour %s of %s"
					% [String(neighbour), id])
	return errors


func state_of(id: String) -> StringName:
	return StringName(String(_chunks.get(id, {}).get("state", "")))


func scene_path_of(id: String) -> String:
	return String(_chunks.get(id, {}).get("scene_path", ""))


func ids_in_state(state: StringName) -> Array[String]:
	var out: Array[String] = []
	for id: String in _chunks:
		if state_of(id) == state:
			out.append(id)
	out.sort()
	return out


func resident_bytes() -> int:
	var total := 0
	for id: String in _chunks:
		if RESIDENT_STATES.has(state_of(id)):
			total += int(_chunks[id]["cost_bytes"])
	return total


## QUEUED/LOADING cost: not resident yet, but already committed —
## update()'s byte projection must count it or loads queued over
## successive ticks each see an empty budget and collectively bust
## max_resident_bytes (ResourceStreaming counts pending the same).
func inflight_bytes() -> int:
	var total := 0
	for id: String in _chunks:
		if state_of(id) in [QUEUED, LOADING]:
			total += int(_chunks[id]["cost_bytes"])
	return total


## CACHED cost: resource kept with no instance. Bounded by
## cache_cap count, reported here so the footprint is never
## invisible next to resident_bytes().
func cached_bytes() -> int:
	var total := 0
	for id: String in _chunks:
		if state_of(id) == CACHED:
			total += int(_chunks[id]["cost_bytes"])
	return total


## Pin = residency claim (fast-travel target, interior parent,
## cutscene). Pinned chunks load first and never unload/deactivate.
func pin(id: String, reason: String) -> bool:
	if not _chunks.has(id) or reason == "":
		return false
	(_chunks[id]["pins"] as Dictionary)[reason] = true
	return true


func unpin(id: String, reason: String) -> bool:
	if not _chunks.has(id):
		return false
	return (_chunks[id]["pins"] as Dictionary).erase(reason)


func is_pinned(id: String) -> bool:
	return _chunks.has(id) \
		and not (_chunks[id]["pins"] as Dictionary).is_empty()


static func distance_to_bounds(focus: Vector3, bounds: Rect2) -> float:
	var p := Vector2(focus.x, focus.z)
	var clamped := Vector2(clampf(p.x, bounds.position.x, bounds.end.x),
		clampf(p.y, bounds.position.y, bounds.end.y))
	return p.distance_to(clamped)


## One decision tick. Mutates QUEUED/UNLOADING/DORMANT marks and
## returns the adapter's work list:
## {load, unload, activate, deactivate, cancel, deferred, tick}.
## Adapter must report each load via begin/complete/fail_load and
## each unload via complete_unload; activate only after
## mark_deltas_applied. Focus chunk always loads (soft-lock guard).
func update(focus: Vector3) -> Dictionary:
	var plan := {"load": [], "unload": [], "activate": [],
		"deactivate": [], "cancel": [], "deferred": [], "tick": _tick}
	if not (is_finite(focus.x) and is_finite(focus.y)
			and is_finite(focus.z)):
		# NaN focus poisons every distance comparison and the
		# sort comparator; coordinator guards too, core fails safe:
		# no state changes, no tick advance, reason named.
		plan["deferred"].append(
				{"id": "", "reason": "nonfinite_focus"})
		return plan
	_tick += 1
	plan["tick"] = _tick
	var ordered := _sorted_by_distance(focus)
	# Unloads / cancels / deactivations first (frees budget).
	var unloads := 0
	for id: String in ordered:
		var entry: Dictionary = _chunks[id]
		var dist := distance_to_bounds(focus, entry["bounds"])
		var state := state_of(id)
		if is_pinned(id):
			continue
		if state in [QUEUED, LOADING] and dist > unload_radius_m:
			entry["dropped"] = true # completes into cache, not scene
			if state == QUEUED:
				entry["state"] = UNLOADED
				plan["cancel"].append(id)
			continue
		if RESIDENT_STATES.has(state) and dist > unload_radius_m:
			if unloads >= max_unloads_per_tick:
				plan["deferred"].append({"id": id, "reason": "unload_cap"})
				continue
			entry["state"] = UNLOADING
			plan["unload"].append(id)
			unloads += 1
		elif state == ACTIVE and dist > active_radius_m:
			entry["state"] = DORMANT
			plan["deactivate"].append(id)
	# Loads: pinned first, then nearest; bounded + byte budget.
	var loads := 0
	var projected := resident_bytes() + inflight_bytes()
	for id: String in ordered:
		var entry: Dictionary = _chunks[id]
		var dist := distance_to_bounds(focus, entry["bounds"])
		var state := state_of(id)
		var wanted := is_pinned(id) or (bool(entry["auto"])
			and dist <= load_radius_m)
		if state in [LOADED, DORMANT] and dist <= active_radius_m:
			# Delta guard (20 §10.4): never propose activation
			# before save deltas are applied to this instance.
			# Deferred entry is the integrator's prompt to apply
			# deltas + mark_deltas_applied(); next tick proposes.
			if bool(entry["deltas_applied"]):
				plan["activate"].append(id)
			else:
				plan["deferred"].append(
						{"id": id, "reason": "deltas_not_applied"})
			continue
		if not wanted or state in [QUEUED, LOADING, UNLOADING] \
				or RESIDENT_STATES.has(state):
			continue
		if state == FAILED and _tick < int(entry["failed_until"]):
			plan["deferred"].append({"id": id, "reason": "failure_cooldown"})
			continue
		var is_focus := dist <= 0.0
		if loads >= max_loads_per_tick and not is_focus:
			plan["deferred"].append({"id": id, "reason": "load_cap"})
			continue
		if projected + int(entry["cost_bytes"]) > max_resident_bytes \
				and not is_focus and not is_pinned(id):
			plan["deferred"].append({"id": id, "reason": "byte_budget"})
			continue
		if state == CACHED:
			entry["state"] = LOADED # cache hit: no threaded load
			entry["deltas_applied"] = false # fresh instance
			_cache_lru.erase(id)
			# Not activate: deltas must land on the new instance
			# first (a pre-unload mark must not carry over).
			plan["deferred"].append(
					{"id": id, "reason": "deltas_not_applied"})
		else:
			entry["state"] = QUEUED
			entry["dropped"] = false
			plan["load"].append(id)
		projected += int(entry["cost_bytes"])
		loads += 1
	return plan


func _sorted_by_distance(focus: Vector3) -> Array[String]:
	var ids: Array[String] = []
	for id: String in _chunks:
		ids.append(id)
	ids.sort_custom(func(a: String, b: String) -> bool:
		var pa := 0 if is_pinned(a) else 1
		var pb := 0 if is_pinned(b) else 1
		if pa != pb:
			return pa < pb
		var da := distance_to_bounds(focus, _chunks[a]["bounds"])
		var db := distance_to_bounds(focus, _chunks[b]["bounds"])
		return da < db or (is_equal_approx(da, db) and a < b))
	return ids


## Explicit claim (fast travel / door approach): queue now,
## regardless of radius. Cache hit resolves straight to LOADED.
func request_load(id: String) -> Dictionary:
	if not _chunks.has(id):
		return {"ok": false, "reason": "unknown_id"}
	var state := state_of(id)
	if RESIDENT_STATES.has(state) or state in [QUEUED, LOADING]:
		return {"ok": true, "reason": "already_" + String(state)}
	if state == FAILED and _tick < int(_chunks[id]["failed_until"]):
		return {"ok": false, "reason": "failure_cooldown"}
	if state == CACHED:
		_chunks[id]["state"] = LOADED
		_chunks[id]["deltas_applied"] = false # fresh instance
		_cache_lru.erase(id)
		return {"ok": true, "reason": "cache_hit"}
	_chunks[id]["state"] = QUEUED
	_chunks[id]["dropped"] = false
	return {"ok": true, "reason": "queued"}


func _transition(id: String, from: Array, to: StringName) -> Dictionary:
	if not _chunks.has(id):
		return {"ok": false, "reason": "unknown_id"}
	if not from.has(state_of(id)):
		return {"ok": false, "reason": "illegal_transition:%s->%s"
			% [String(state_of(id)), String(to)]}
	_chunks[id]["state"] = to
	return {"ok": true, "reason": ""}


func begin_load(id: String) -> Dictionary:
	return _transition(id, [QUEUED], LOADING)


## Dropped loads (focus left mid-flight) cache instead of
## instantiating; the adapter must not add the scene (20 §10.3).
func complete_load(id: String) -> Dictionary:
	if not _chunks.has(id):
		return {"ok": false, "reason": "unknown_id"}
	if state_of(id) != LOADING:
		return {"ok": false, "reason": "illegal_transition:%s->loaded"
			% String(state_of(id))}
	if bool(_chunks[id]["dropped"]):
		_chunks[id]["dropped"] = false
		_enter_cache(id)
		return {"ok": true, "reason": "dropped_to_cache"}
	_chunks[id]["state"] = LOADED
	_chunks[id]["deltas_applied"] = false
	return {"ok": true, "reason": ""}


## Also legal from LOADED/DORMANT: the adapter reached residency
## but could not produce an instance (cache hit with nowhere to
## instantiate, non-Node3D scene root). Failing with cooldown
## beats soft-locking on already_loaded with no instance; the
## next claim/tick after cooldown re-queues a real load.
func fail_load(id: String) -> Dictionary:
	var result := _transition(id,
		[QUEUED, LOADING, LOADED, DORMANT], FAILED)
	if bool(result["ok"]):
		_chunks[id]["failed_until"] = _tick + failure_cooldown_ticks
		_chunks[id]["dropped"] = false
		_chunks[id]["deltas_applied"] = false
	return result


## Deltas before activation (20 §10.4): adapter applies save deltas
## to the fresh instance, then marks, then activate() may run.
func deltas_applied(id: String) -> bool:
	return _chunks.has(id) \
		and bool(_chunks[id]["deltas_applied"])


func mark_deltas_applied(id: String) -> bool:
	# Only a resident, not-yet-active instance can receive deltas.
	# Pre-marking UNLOADED/QUEUED/LOADING/CACHED would let a later
	# cache hit / load activate with deltas never applied to the
	# instance that actually spawns.
	if state_of(id) not in [LOADED, DORMANT]:
		return false
	_chunks[id]["deltas_applied"] = true
	return true


func activate(id: String) -> Dictionary:
	if not _chunks.has(id):
		return {"ok": false, "reason": "unknown_id"}
	if state_of(id) not in [LOADED, DORMANT]:
		return {"ok": false, "reason": "illegal_transition:%s->active"
			% String(state_of(id))}
	if not bool(_chunks[id]["deltas_applied"]):
		return {"ok": false, "reason": "deltas_not_applied"}
	_chunks[id]["state"] = ACTIVE
	return {"ok": true, "reason": ""}


func deactivate(id: String) -> Dictionary:
	return _transition(id, [ACTIVE], DORMANT)


func begin_unload(id: String, force: bool = false) -> Dictionary:
	if is_pinned(id) and not force:
		return {"ok": false, "reason": "pinned"}
	return _transition(id, [LOADED, DORMANT, ACTIVE], UNLOADING)


func complete_unload(id: String, keep_cache: bool = true) -> Dictionary:
	if not _chunks.has(id) or state_of(id) != UNLOADING:
		return {"ok": false, "reason": "illegal_transition:%s->unloaded"
			% String(state_of(id))}
	_chunks[id]["deltas_applied"] = false
	if keep_cache and cache_cap > 0:
		_enter_cache(id)
	else:
		_chunks[id]["state"] = UNLOADED
	return {"ok": true, "reason": ""}


func _enter_cache(id: String) -> void:
	_chunks[id]["state"] = CACHED
	_chunks[id]["deltas_applied"] = false
	_cache_lru.erase(id)
	_cache_lru.append(id)
	_trim_cache()


func _trim_cache() -> void:
	while _cache_lru.size() > cache_cap:
		var evicted: String = _cache_lru.pop_front()
		if state_of(evicted) == CACHED:
			_chunks[evicted]["state"] = UNLOADED


func stats() -> Dictionary:
	var counts := {}
	for id: String in _chunks:
		var state := String(state_of(id))
		counts[state] = int(counts.get(state, 0)) + 1
	return {"tick": _tick, "chunks": _chunks.size(), "states": counts,
		"resident_bytes": resident_bytes(),
		"inflight_bytes": inflight_bytes(),
		"cached_bytes": cached_bytes(),
		"max_resident_bytes": max_resident_bytes,
		"cached": _cache_lru.duplicate()}


## Greybox manifest seed: bounds from the greybox builders' extents.
## Models layer is auto=false (alternative to greybox, pin to load).
## Cycle3 truth: the 3D Briarford scenes were deleted in the Cainos
## pivot (d451b2ce); their chunk ids/bounds stay as design data and
## logic-test fixtures, but loading them fails cleanly with
## scene_missing (streaming_coordinator) until a 2D town scene
## lands in game/ and repoints these paths.
static func default_west() -> ChunkStreaming:
	var chunks := ChunkStreaming.new()
	chunks.register({"id": "chunk_briarford",
		"scene_path": "res://scenes/greybox_briarford.tscn",
		"bounds": Rect2(-32, -28, 72, 56),
		"neighbours": ["chunk_briarford_models"]})
	chunks.register({"id": "chunk_briarford_models",
		"scene_path": "res://scenes/world/briarford_models.tscn",
		"bounds": Rect2(-32, -28, 72, 56), "auto": false,
		"neighbours": ["chunk_briarford"]})
	chunks.register({"id": "chunk_ch2_route",
		"scene_path": "res://scenes/greybox_ch2_route.tscn",
		"bounds": Rect2(-24, -56, 48, 104), "auto": false})
	chunks.register({"id": "chunk_ch3",
		"scene_path": "res://scenes/greybox_ch3.tscn",
		"bounds": Rect2(-22, -44, 44, 76), "auto": false})
	return chunks
