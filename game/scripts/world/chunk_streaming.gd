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


func configure(config: Dictionary) -> Array[String]:
	var notes: Array[String] = []
	load_radius_m = clampf(float(config.get("load_radius_m",
		load_radius_m)), 8.0, 1024.0)
	unload_radius_m = clampf(float(config.get("unload_radius_m",
		unload_radius_m)), 16.0, 2048.0)
	active_radius_m = clampf(float(config.get("active_radius_m",
		active_radius_m)), 8.0, 1024.0)
	if unload_radius_m <= load_radius_m:
		unload_radius_m = load_radius_m + 16.0
		notes.append("unload_radius raised above load_radius (hysteresis)")
	max_loads_per_tick = clampi(int(config.get("max_loads_per_tick",
		max_loads_per_tick)), 1, 16)
	max_unloads_per_tick = clampi(int(config.get("max_unloads_per_tick",
		max_unloads_per_tick)), 1, 16)
	max_resident_bytes = clampi(int(config.get("max_resident_bytes",
		max_resident_bytes)), 1024 * 1024, 512 * 1024 * 1024)
	failure_cooldown_ticks = clampi(int(config.get(
		"failure_cooldown_ticks", failure_cooldown_ticks)), 0, 10000)
	cache_cap = clampi(int(config.get("cache_cap", cache_cap)), 0, 64)
	return notes


## Manifest entry: {id, scene_path, bounds:Rect2 (XZ metres),
## cost_bytes, neighbours:Array[String], proxy_path, auto:bool}.
## auto=false chunks load only via pin/request (models layer,
## interiors). No runtime folder scanning (20 §9).
func register(def: Dictionary) -> Dictionary:
	var id := String(def.get("id", "")).strip_edges()
	var errors: Array[String] = []
	if id == "":
		errors.append("empty id")
	elif _chunks.has(id):
		errors.append("duplicate id: " + id)
	elif _chunks.size() >= MAX_CHUNKS:
		errors.append("manifest full")
	var path := String(def.get("scene_path", ""))
	if not path.begins_with("res://") or not path.ends_with(".tscn"):
		errors.append("scene_path must be a res:// .tscn: " + path)
	var bounds: Rect2 = def.get("bounds", Rect2())
	if bounds.size.x <= 0.0 or bounds.size.y <= 0.0:
		errors.append("empty bounds: " + id)
	var proxy := String(def.get("proxy_path", ""))
	if proxy != "" and not proxy.begins_with("res://"):
		errors.append("proxy_path must be res://: " + proxy)
	if not errors.is_empty():
		return {"ok": false, "errors": errors}
	_chunks[id] = {
		"id": id, "scene_path": path, "bounds": bounds,
		"cost_bytes": clampi(int(def.get("cost_bytes", 4 * 1024 * 1024)),
			0, max_resident_bytes),
		"neighbours": (def.get("neighbours", []) as Array).duplicate(),
		"proxy_path": proxy, "auto": bool(def.get("auto", true)),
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
	_tick += 1
	var plan := {"load": [], "unload": [], "activate": [],
		"deactivate": [], "cancel": [], "deferred": [], "tick": _tick}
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
	var projected := resident_bytes()
	for id: String in ordered:
		var entry: Dictionary = _chunks[id]
		var dist := distance_to_bounds(focus, entry["bounds"])
		var state := state_of(id)
		var wanted := is_pinned(id) or (bool(entry["auto"])
			and dist <= load_radius_m)
		if state in [LOADED, DORMANT] and dist <= active_radius_m:
			plan["activate"].append(id)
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
			_cache_lru.erase(id)
			plan["activate"].append(id)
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


func fail_load(id: String) -> Dictionary:
	var result := _transition(id, [QUEUED, LOADING], FAILED)
	if bool(result["ok"]):
		_chunks[id]["failed_until"] = _tick + failure_cooldown_ticks
		_chunks[id]["dropped"] = false
	return result


## Deltas before activation (20 §10.4): adapter applies save deltas
## to the fresh instance, then marks, then activate() may run.
func mark_deltas_applied(id: String) -> bool:
	if not _chunks.has(id):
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
	_cache_lru.erase(id)
	_cache_lru.append(id)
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
		"max_resident_bytes": max_resident_bytes,
		"cached": _cache_lru.duplicate()}


## Greybox manifest seed: bounds from the greybox builders' extents.
## Models layer is auto=false (alternative to greybox, pin to load).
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
