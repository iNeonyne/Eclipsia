class_name StreamingCoordinator
extends Node
## Bounded streaming adoption (Q-12 / KI-13) + main.gd extraction:
## Main owns one coordinator; all cell decisions stay in the pure
## ResourceStreaming core (scripts/world/resource_streaming.gd,
## not edited here). This node only feeds it the player position on
## a throttled tick and mirrors world-state deltas to/from SaveGame.
##
## Honest bound: the West TileMapLayer world is already resident, so
## cells are tracked (resident/pending/unload decisions, hysteresis,
## caps) but no scene/resource is threaded-loaded or freed yet.
## That proves the decision loop in the live game; threaded loading,
## seam hitch and device residency remain Q-12 NOT RUN work.
## 3D chunk contract (chunk_streaming.gd) is opt-in via
## set_focus_3d()/claim_chunk(); its threaded adapter
## (auto_threaded_loads) is default-off and device proof NOT RUN.

const Streaming := preload("res://scripts/world/resource_streaming.gd")
const Chunks := preload("res://scripts/world/chunk_streaming.gd")

## Chunk contract signals (20 §10): emitted for every plan action.
## With auto_threaded_loads off (default) the integrator executes
## them; with it on, poll_threaded() below is the adapter.
signal chunk_load_requested(id: String, scene_path: String)
signal chunk_unload_requested(id: String)
signal chunk_activate_requested(id: String)
signal chunk_deactivate_requested(id: String)
signal chunk_load_cancelled(id: String)
signal chunk_load_failed(id: String, reason: String)

const TICK_SECONDS := 0.25 ## 4 Hz decision tick; dash crosses a cell in ~1 s.

var core: ResourceStreaming = Streaming.new()
## 3D chunk manifest/residency contract (scripts/world/
## chunk_streaming.gd). Separate from the legacy 2D cell core:
## driven only once set_focus_3d() is called, so existing Main
## behaviour is unchanged until the integrator opts in.
var chunks: ChunkStreaming = Chunks.default_west()
var last_chunk_plan: Dictionary = {}
var auto_threaded_loads := false ## opt-in threaded adapter
var chunk_root: Node3D = null ## instances land here when auto
var _focus_3d: Variant = null ## Vector3 once set
var _threaded: Dictionary = {} ## id -> scene_path in flight
var last_plan: Dictionary = {}
var ticks := 0

var _accum := 0.0
var _player: Node2D = null
var _save: SaveGame = null


## Wire player + save. Imports persisted deltas so cleared/cleansed
## state survives unload/reload and fast travel (stable IDs).
func bind(player: Node2D, save: SaveGame) -> void:
	_player = player
	_save = save
	if _save != null:
		core.import_deltas(_save.state.get("world_deltas", {}))
	tick_now()


## One decision tick at the player's current cell. Planned loads are
## marked resident immediately (world already resident, see header);
## planned unloads/cancels were already applied by core.update().
func tick_now() -> Dictionary:
	if _player == null or not is_instance_valid(_player):
		return {}
	var cell := Streaming.cell_for_position(_player.position, core.cell_size)
	last_plan = core.update(cell.x, cell.y)
	ticks += 1
	for id: String in last_plan.get("load", []):
		core.mark_resident(id)
	return last_plan


func _physics_process(delta: float) -> void:
	if not is_finite(delta) or delta <= 0.0:
		return ## NaN delta would wedge the decision tick forever.
	_accum += delta
	if _accum >= TICK_SECONDS:
		_accum = 0.0
		tick_now()


## Record a world-state delta and mirror it into the save state.
func set_delta(stable_id: String, delta: Dictionary) -> bool:
	if not core.set_delta(stable_id, delta):
		return false
	if _save != null and is_instance_valid(_save):
		_save.set_world_delta(stable_id, delta)
	return true


## Mirror all tracked deltas into the save (call before persisting).
func sync_to_save() -> void:
	if _save == null or not is_instance_valid(_save):
		return
	for stable_id: String in core.export_deltas():
		_save.set_world_delta(stable_id, core.get_delta(stable_id))


## --- chunk contract (3D) ---------------------------------------

func set_focus_3d(focus: Vector3) -> void:
	if not (is_finite(focus.x) and is_finite(focus.y)
			and is_finite(focus.z)):
		return ## NaN focus would poison every distance sort/plan.
	_focus_3d = focus


## One chunk decision tick at the 3D focus (no-op until set).
## Emits request signals; returns the plan for the integrator.
func tick_chunks() -> Dictionary:
	if _focus_3d == null:
		return {}
	last_chunk_plan = chunks.update(_focus_3d)
	for id: String in last_chunk_plan.get("load", []):
		chunk_load_requested.emit(id, chunks.scene_path_of(id))
		if auto_threaded_loads:
			_start_threaded(id)
	for id: String in last_chunk_plan.get("unload", []):
		chunk_unload_requested.emit(id)
		if auto_threaded_loads:
			_free_chunk_instance(id)
			chunks.complete_unload(id)
	for id: String in last_chunk_plan.get("activate", []):
		chunk_activate_requested.emit(id)
		if auto_threaded_loads:
			_set_chunk_instance_active(id, true)
	for id: String in last_chunk_plan.get("deactivate", []):
		chunk_deactivate_requested.emit(id)
		if auto_threaded_loads:
			_set_chunk_instance_active(id, false)
	for id: String in last_chunk_plan.get("cancel", []):
		# Queued load cancelled before it started: tell the
		# integrator, and drop any threaded entry so a later
		# claim re-queues instead of waiting on a dead request.
		_threaded.erase(id)
		chunk_load_cancelled.emit(id)
	if auto_threaded_loads:
		poll_threaded()
	return last_chunk_plan


## Fast-travel/interior claim: pin + queue the destination chunk
## before teleporting; unpin_chunk() releases it after arrival.
func claim_chunk(id: String, reason: String = "fast_travel") -> Dictionary:
	if reason == "":
		return {"ok": false, "reason": "empty_reason"}
	# Pins are a reason set, not a refcount: remember whether this
	# reason was already held before the claim, so a failed claim
	# only rolls back a pin it added — never steals a pre-existing
	# claim held under the same reason (e.g. an interior parent).
	var pin_preexisting: bool = chunks._chunks.has(id) \
			and (chunks._chunks[id]["pins"] as Dictionary).has(reason)
	if not chunks.pin(id, reason):
		return {"ok": false, "reason": "unknown_id"}
	var result := chunks.request_load(id)
	if not bool(result["ok"]):
		# Failed claim (e.g. failure cooldown) must not leak the
		# pin: a pinned chunk never unloads/deactivates again.
		if not pin_preexisting:
			chunks.unpin(id, reason)
		return result
	match String(result["reason"]):
		"queued":
			chunk_load_requested.emit(id, chunks.scene_path_of(id))
			if auto_threaded_loads:
				_start_threaded(id)
		"already_queued", "already_loading":
			if auto_threaded_loads and not _threaded.has(id) \
					and chunks.state_of(id) == ChunkStreaming.QUEUED:
				chunk_load_requested.emit(id,
						chunks.scene_path_of(id))
				_start_threaded(id)
		"cache_hit", "already_loaded", "already_dormant", \
				"already_active":
			# Resident already (incl. ACTIVE: request_load reports
			# "already_" + state): no load will ever fire, so the
			# fast-travel caller needs the activation request
			# now (deltas first, then chunks.activate(id); for
			# already_active that call is a harmless refusal and
			# the instance is simply shown/enabled again).
			chunk_activate_requested.emit(id)
			if auto_threaded_loads:
				_set_chunk_instance_active(id, true)
	return result


func unpin_chunk(id: String, reason: String = "fast_travel") -> bool:
	return chunks.unpin(id, reason)


func _start_threaded(id: String) -> void:
	if _threaded.has(id) or not bool(chunks.begin_load(id)["ok"]):
		return
	var path := chunks.scene_path_of(id)
	var err := ResourceLoader.load_threaded_request(path)
	if err != OK:
		chunks.fail_load(id)
		chunk_load_failed.emit(id, "request_error_%d" % err)
		return
	_threaded[id] = path


## Poll in-flight threaded loads; instantiate at most one chunk
## per call (frame-budgeted activation, 20 §10.2). A dropped load
## completes into cache and is never instantiated. Deltas must be
## applied by the integrator before chunks.activate(id).
func poll_threaded() -> int:
	var done := 0
	for id: String in _threaded.keys():
		var path: String = _threaded[id]
		var status := ResourceLoader.load_threaded_get_status(path)
		if status == ResourceLoader.THREAD_LOAD_IN_PROGRESS:
			continue
		_threaded.erase(id)
		if status != ResourceLoader.THREAD_LOAD_LOADED:
			chunks.fail_load(id)
			chunk_load_failed.emit(id, "threaded_status_%d" % status)
			continue
		var packed := ResourceLoader.load_threaded_get(path) as PackedScene
		if packed == null or (chunk_root == null
				and not bool(chunks._chunks.get(id, {}).get(
						"dropped", false))):
			# Nowhere for the instance to land (or not a scene):
			# marking LOADED would soft-lock fast travel on
			# "already_loaded" with no instance ever created.
			chunks.fail_load(id)
			chunk_load_failed.emit(id, "no_chunk_root"
					if packed != null else "not_a_packed_scene")
			continue
		var result := chunks.complete_load(id)
		if String(result.get("reason", "")) != "dropped_to_cache" \
				and chunk_root.get_node_or_null(id) == null:
			var instance := packed.instantiate() as Node3D
			instance.name = id
			chunk_root.add_child(instance)
		done += 1
		break # one instantiation per poll: hitch budget
	return done


func _set_chunk_instance_active(id: String, active: bool) -> void:
	if chunk_root == null:
		return
	var instance := chunk_root.get_node_or_null(id) as Node3D
	if instance != null:
		instance.visible = active
		instance.process_mode = Node.PROCESS_MODE_INHERIT if active \
				else Node.PROCESS_MODE_DISABLED


func _free_chunk_instance(id: String) -> void:
	if chunk_root == null:
		return
	var instance := chunk_root.get_node_or_null(id)
	if instance != null:
		chunk_root.remove_child(instance)
		instance.free()


func stats() -> Dictionary:
	var out := core.stats()
	out["ticks"] = ticks
	out["resident_ids"] = core.resident_ids()
	out["chunks"] = chunks.stats()
	return out
