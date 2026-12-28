class_name ResourceStreamer
extends Node
## Q12 Blazium resource-streaming stub (candidate, disjoint pack).
## Threaded ResourceLoader front-end for region/chapter packs: priority
## queue, dedupe, per-frame poll budget (never hitch the 8.33 ms frame),
## bounded residency with LRU eviction of unpinned entries, cancel.
## No PCK mounting yet: load_threaded_* only; pack mount is a later ticket.
## Integrator: add as autoload or child of Main; call request() on
## sanctuary/transition approach, pin() resident region, release() on exit.

signal resource_loaded(path: String, resource: Resource)
signal resource_failed(path: String, error: int)
signal queue_drained

const POLL_BUDGET_USEC := 500 ## max main-thread poll time per frame
const MAX_RESIDENT := 64 ## hard cap; pinned entries may exceed, logged
const MAX_IN_FLIGHT := 4 ## concurrent threaded loads

var _queue: Array[Dictionary] = [] ## {path, priority, seq}
var _in_flight: Dictionary = {} ## path -> true
var _resident: Dictionary = {} ## path -> Resource
var _lru: Array[String] = [] ## oldest first
var _pinned: Dictionary = {} ## path -> true
var _seq := 0
var stats := {"requested": 0, "deduped": 0, "loaded": 0, "failed": 0,
		"evicted": 0, "cancelled": 0}


## Queue a threaded load. Higher priority starts first; FIFO within tier.
## Returns false if already resident/in-flight/queued (deduped).
func request(path: String, priority: int = 0) -> bool:
	stats["requested"] += 1
	if _resident.has(path):
		_touch(path)
		stats["deduped"] += 1
		return false
	if _in_flight.has(path) or _queued_index(path) >= 0:
		stats["deduped"] += 1
		return false
	_seq += 1
	_queue.append({"path": path, "priority": priority, "seq": _seq})
	_queue.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		if a["priority"] != b["priority"]:
			return int(a["priority"]) > int(b["priority"])
		return int(a["seq"]) < int(b["seq"]))
	return true


func cancel(path: String) -> bool:
	var i := _queued_index(path)
	if i < 0:
		return false # in-flight threaded loads cannot be cancelled safely
	_queue.remove_at(i)
	stats["cancelled"] += 1
	return true


func pin(path: String) -> void:
	_pinned[path] = true


func release(path: String) -> void:
	_pinned.erase(path)
	_enforce_cap()


func get_resident(path: String) -> Resource:
	if _resident.has(path):
		_touch(path)
		return _resident[path]
	return null


func is_resident(path: String) -> bool:
	return _resident.has(path)


func pending_count() -> int:
	return _queue.size() + _in_flight.size()


func resident_count() -> int:
	return _resident.size()


func _process(_delta: float) -> void:
	poll_once()


## One budgeted poll step; public so tests drive it without frames.
func poll_once() -> void:
	var deadline := Time.get_ticks_usec() + POLL_BUDGET_USEC
	_start_queued()
	for path: String in _in_flight.keys():
		if Time.get_ticks_usec() > deadline:
			break
		match ResourceLoader.load_threaded_get_status(path):
			ResourceLoader.THREAD_LOAD_LOADED:
				_in_flight.erase(path)
				var res: Resource = ResourceLoader.load_threaded_get(path)
				if res == null:
					_fail(path, ERR_CANT_ACQUIRE_RESOURCE)
				else:
					_resident[path] = res
					_touch(path)
					stats["loaded"] += 1
					_enforce_cap()
					resource_loaded.emit(path, res)
			ResourceLoader.THREAD_LOAD_FAILED, ResourceLoader.THREAD_LOAD_INVALID_RESOURCE:
				_in_flight.erase(path)
				_fail(path, ERR_FILE_NOT_FOUND)
			_: # IN_PROGRESS: leave for next frame
				pass
	_start_queued()
	if pending_count() == 0:
		queue_drained.emit()


func _start_queued() -> void:
	while _in_flight.size() < MAX_IN_FLIGHT and not _queue.is_empty():
		var item: Dictionary = _queue.pop_front()
		var path: String = item["path"]
		if not ResourceLoader.exists(path):
			_fail(path, ERR_FILE_NOT_FOUND)
			continue
		var err := ResourceLoader.load_threaded_request(path)
		if err != OK:
			_fail(path, err)
		else:
			_in_flight[path] = true


func _fail(path: String, error: int) -> void:
	stats["failed"] += 1
	resource_failed.emit(path, error)


func _queued_index(path: String) -> int:
	for i in _queue.size():
		if _queue[i]["path"] == path:
			return i
	return -1


func _touch(path: String) -> void:
	_lru.erase(path)
	_lru.append(path)


func _enforce_cap() -> void:
	var i := 0
	while _resident.size() > MAX_RESIDENT and i < _lru.size():
		var path := _lru[i]
		if _pinned.has(path):
			i += 1
			continue
		_lru.remove_at(i)
		_resident.erase(path)
		stats["evicted"] += 1
	if _resident.size() > MAX_RESIDENT:
		push_warning("ResourceStreamer: %d resident > cap %d (all pinned?)"
				% [_resident.size(), MAX_RESIDENT])


## Test hook: inject a resident entry without disk IO (eviction tests).
func _inject_resident_for_test(path: String, res: Resource) -> void:
	_resident[path] = res
	_touch(path)
	_enforce_cap()
