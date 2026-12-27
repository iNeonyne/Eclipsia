extends RefCounted
## Q-12 threaded ResourceLoader adapter over ResourceStreaming.
##
## NOT wired into Main yet (integrator ticket; art paused): all
## load/unload/budget decisions live in the pure, unit-tested core
## (scripts/world/resource_streaming.gd); this adapter only starts
## threaded loads, polls them and holds Resource references. Release
## = drop the reference (refcounted Resources); callers queue_free()
## instantiated nodes at sanctuary/loading boundaries only, never
## mid-combat. No art/scene loading behaviour changes until Main
## adopts update() per the documented integration patch.

const Streaming := preload("res://scripts/world/resource_streaming.gd")

var core: ResourceStreaming = Streaming.new()
var _resources: Dictionary = {} ## cell_id -> Resource (resident refs)
var _pending_paths: Dictionary = {} ## cell_id -> res:// path


## Back-compat accessors (core owns the values).
var load_radius: int:
	get: return core.load_radius
	set(value): core.configure({"load_radius": value})
var unload_radius: int:
	get: return core.unload_radius
	set(value): core.configure({"unload_radius": value})


static func desired_cells(cx: int, cy: int, radius: int) -> Array[String]:
	return Streaming.desired_cells(cx, cy, radius)


static func cell_id(x: int, y: int) -> String:
	return Streaming.cell_id(x, y)


## Non-mutating plan (capped/budgeted; see core.plan).
func plan(cx: int, cy: int, costs: Dictionary = {}) -> Dictionary:
	return core.plan(cx, cy, costs)


## One streaming tick: plan + start threaded loads + drop unloaded
## refs. paths: cell_id -> res:// path; costs: cell_id -> bytes.
## Returns the core plan plus {requested, missing}.
func update(cx: int, cy: int, paths: Dictionary,
		costs: Dictionary = {}) -> Dictionary:
	var result := core.update(cx, cy, costs)
	release(result["unload"])
	for id: String in result["cancel_pending"]:
		_pending_paths.erase(id)
	var started := request_loads(result["load"], paths, true)
	result["requested"] = started["requested"]
	result["missing"] = started["missing"]
	return result


## Start threaded loads for ids. With already_planned=true the ids
## came from core.update() (already marked pending); otherwise ids
## are filtered through the core caps first. Missing/unloadable
## paths are reported and put on failure cooldown, never retried
## every tick. Returns {requested, missing, deferred}.
func request_loads(ids: Array, paths: Dictionary,
		already_planned: bool = false) -> Dictionary:
	var requested: Array[String] = []
	var missing: Array[String] = []
	var deferred: Array[String] = []
	for id: String in ids:
		if not already_planned:
			if core.is_resident(id) or core.pending_ids().has(id):
				deferred.append(id)
				continue
			if core.pending_ids().size() >= core.max_pending:
				deferred.append(id)
				continue
			core.mark_pending(id)
		var path: String = String(paths.get(id, ""))
		if path == "" or not ResourceLoader.exists(path) \
				or ResourceLoader.load_threaded_request(path) != OK:
			core.mark_failed(id)
			missing.append(id)
			continue
		_pending_paths[id] = path
		requested.append(id)
	return {"requested": requested, "missing": missing, "deferred": deferred}


## Poll pending loads once (per frame / sim tick).
## Returns {loaded: [...], failed: [...]}.
func poll_ex() -> Dictionary:
	var loaded: Array[String] = []
	var failed: Array[String] = []
	for id: String in _pending_paths.keys():
		var path: String = _pending_paths[id]
		match ResourceLoader.load_threaded_get_status(path):
			ResourceLoader.THREAD_LOAD_LOADED:
				_resources[id] = ResourceLoader.load_threaded_get(path)
				_pending_paths.erase(id)
				core.mark_resident(id)
				loaded.append(id)
			ResourceLoader.THREAD_LOAD_FAILED, \
			ResourceLoader.THREAD_LOAD_INVALID_RESOURCE:
				_pending_paths.erase(id)
				core.mark_failed(id)
				failed.append(id)
	return {"loaded": loaded, "failed": failed}


## Back-compat: ids finished this poll.
func poll() -> Array[String]:
	return poll_ex()["loaded"]


## Drop resident references (and any pending mark). Returns count.
func release(ids: Array) -> int:
	var n := 0
	for id: String in ids:
		if _resources.erase(id):
			n += 1
		_pending_paths.erase(id)
	core.release(ids)
	return n


func resident_ids() -> Array:
	return _resources.keys()


func is_resident(id: String) -> bool:
	return _resources.has(id)


# ------------------------------------------------- delta persistence
## Delegates to the core; export into SaveGame.world_deltas.

func set_delta(stable_id: String, delta: Dictionary) -> bool:
	return core.set_delta(stable_id, delta)


func get_delta(stable_id: String) -> Dictionary:
	return core.get_delta(stable_id)


func export_deltas() -> Dictionary:
	return core.export_deltas()


func import_deltas(data: Dictionary) -> void:
	core.import_deltas(data)
