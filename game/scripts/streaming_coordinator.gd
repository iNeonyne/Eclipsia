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
## In auto mode the adapter owns instances end to end: threaded
## completion instantiates hidden, unload frees, and a cache hit
## (claim or tick — core flips CACHED straight to LOADED with no
## load signal) re-instantiates hidden from the retained packed
## scene before deltas are requested, so activation never
## "succeeds" on a missing node.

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
## Resident chunk needs save deltas applied + marked before it may
## activate (20 §10.4); emitted instead of chunk_activate_requested
## whenever activation is deferred for pending deltas — fast-travel
## claim, and every tick_chunks() tick that defers (integrator
## applies + marks, next tick proposes activation).
signal chunk_deltas_requested(id: String)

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
var _packed_cache: Dictionary = {} ## id -> PackedScene retained
## while CACHED/resident so a cache hit can re-instantiate
## without a threaded load; pruned to those states (cache_cap
## in the core bounds the CACHED share).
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
		if auto_threaded_loads:
			# Resident with deltas applied but no instance
			# (cache hit the deferred path did not cover, or
			# the node was freed): re-instantiate first, or
			# activation would succeed on nothing.
			var ensured := _ensure_chunk_instance(id)
			if not bool(ensured["ok"]):
				_report_instance_failure(id,
					String(ensured["reason"]))
				continue
		chunk_activate_requested.emit(id)
		if auto_threaded_loads:
			# Guarded: instance shows only if chunks.activate()
			# passes (deltas applied); also moves state to ACTIVE
			# so the plan does not re-propose every tick.
			activate_chunk(id)
	for id: String in last_chunk_plan.get("deactivate", []):
		chunk_deactivate_requested.emit(id)
		if auto_threaded_loads:
			_set_chunk_instance_active(id, false)
	for entry: Dictionary in last_chunk_plan.get("deferred", []):
		if String(entry.get("reason", "")) == "deltas_not_applied":
			# Same prompt as the claim path: without it a
			# proximity-loaded chunk defers forever with no
			# signal for the integrator to act on. Auto mode
			# first re-instantiates a cache hit (unload freed
			# the node; the core flipped CACHED -> LOADED with
			# no load entry) so deltas land on a real node,
			# then forces it off — a resident chunk with
			# deltas pending must not simulate.
			var deferred_id := String(entry.get("id", ""))
			if auto_threaded_loads:
				var ensured := _ensure_chunk_instance(deferred_id)
				if not bool(ensured["ok"]):
					_report_instance_failure(deferred_id,
						String(ensured["reason"]))
					continue
			chunk_deltas_requested.emit(deferred_id)
			if auto_threaded_loads:
				_set_chunk_instance_active(deferred_id, false)
	for id: String in last_chunk_plan.get("cancel", []):
		# Queued load cancelled before it started: tell the
		# integrator, and drop any threaded entry so a later
		# claim re-queues instead of waiting on a dead request.
		_threaded.erase(id)
		chunk_load_cancelled.emit(id)
	if auto_threaded_loads:
		poll_threaded()
	_prune_packed_cache()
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
			if auto_threaded_loads:
				# A cache hit has no instance (unload freed
				# it; dropped loads never made one) and no
				# load will ever fire to create it. Re-
				# instantiate hidden now, before the delta
				# prompt / activation below. Failure is a
				# failed claim (pin rolled back, chunk
				# failed with cooldown), never a LOADED
				# soft-lock with nothing under chunk_root.
				var ensured := _ensure_chunk_instance(id)
				if not bool(ensured["ok"]):
					_report_instance_failure(id,
						String(ensured["reason"]))
					if not pin_preexisting:
						chunks.unpin(id, reason)
					_prune_packed_cache()
					return {"ok": false,
						"reason": String(ensured["reason"])}
			# Resident already: no load will ever fire, so the
			# fast-travel caller needs the next step now. Delta
			# guard (20 §10.4): a fresh cache hit / loaded chunk
			# whose deltas are pending must NOT be activated or
			# shown — request deltas instead; the integrator
			# applies + marks them, then claim_chunk()/activate_
			# chunk() again. Resident with deltas applied
			# activates (or simply re-shows) immediately; no
			# already_active exemption — ACTIVE normally implies
			# deltas landed, and if that invariant is ever
			# broken the guard, not the exemption, wins.
			if not chunks.deltas_applied(id):
				result["activation"] = "deltas_not_applied"
				chunk_deltas_requested.emit(id)
				if auto_threaded_loads:
					_set_chunk_instance_active(id, false)
			else:
				result["activation"] = "requested"
				chunk_activate_requested.emit(id)
				if auto_threaded_loads:
					activate_chunk(id)
	_prune_packed_cache()
	return result


## Guarded activation: chunks.activate() decides (deltas must be
## applied); the instance is shown/enabled only on success, or if
## already ACTIVE. Refusal keeps/puts the instance hidden+disabled
## so a delta-pending chunk never simulates. Returns the core
## result ({ok, reason}).
func activate_chunk(id: String) -> Dictionary:
	if chunks.state_of(id) == ChunkStreaming.ACTIVE:
		if not chunks.deltas_applied(id):
			_set_chunk_instance_active(id, false)
			return {"ok": false, "reason": "deltas_not_applied"}
		if auto_threaded_loads:
			# ACTIVE with the node freed/missing: re-create
			# it, or already_active shows nothing. Failure
			# stays retryable (state untouched) — the next
			# claim/activate retries once a root exists.
			var ensured := _ensure_chunk_instance(id)
			if not bool(ensured["ok"]):
				chunk_load_failed.emit(id,
					String(ensured["reason"]))
				return ensured
		_set_chunk_instance_active(id, true)
		return {"ok": true, "reason": "already_active"}
	if auto_threaded_loads and chunks.deltas_applied(id) \
			and chunks.state_of(id) in [ChunkStreaming.LOADED,
				ChunkStreaming.DORMANT]:
		# Ensure BEFORE the core flips to ACTIVE: a missing
		# instance (cache hit, freed node) is re-created, and
		# an instantiation failure fails the chunk with
		# cooldown instead of stranding it ACTIVE + invisible.
		var ensured := _ensure_chunk_instance(id)
		if not bool(ensured["ok"]):
			_report_instance_failure(id,
				String(ensured["reason"]))
			return ensured
	var result := chunks.activate(id)
	_set_chunk_instance_active(id, bool(result["ok"]))
	return result


func unpin_chunk(id: String, reason: String = "fast_travel") -> bool:
	return chunks.unpin(id, reason)


func _start_threaded(id: String) -> void:
	if _threaded.has(id) or not bool(chunks.begin_load(id)["ok"]):
		return
	var path := chunks.scene_path_of(id)
	if not ResourceLoader.exists(path):
		# Retired/missing scene (e.g. deleted 3D Briarford): fail
		# the load with a signal, never an engine error cascade.
		chunks.fail_load(id)
		chunk_load_failed.emit(id, "scene_missing")
		return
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
		# Retain the packed scene while resident/CACHED: unload
		# frees the instance, and a later cache hit (including
		# this load dropping into cache) re-instantiates from
		# here instead of threading a fresh load.
		_packed_cache[id] = packed
		var result := chunks.complete_load(id)
		if String(result.get("reason", "")) != "dropped_to_cache":
			# LOADED is resident-not-simulating: stay hidden +
			# disabled until deltas land and activate_chunk()
			# passes the delta guard. A pre-existing node under
			# this id (stale instance the unload path did not
			# free) is forced off too, not left simulating.
			var ensured := _ensure_chunk_instance(id)
			if not bool(ensured["ok"]):
				_report_instance_failure(id,
					String(ensured["reason"]))
			else:
				_set_chunk_instance_active(id, false)
		done += 1
		break # one instantiation per poll: hitch budget
	_prune_packed_cache()
	return done


## Auto mode only: make sure chunk_root holds this chunk's
## instance, creating it hidden + disabled if missing (cache
## hit, dropped-to-cache claim, freed node). Existing instance
## is left as-is; callers set visibility. Packed scene comes
## from the retained cache; load() is only the fallback for a
## core the integrator drove by hand (resource should already
## be in the loader cache — that is what CACHED means).
func _ensure_chunk_instance(id: String) -> Dictionary:
	if chunk_root == null:
		return {"ok": false, "reason": "no_chunk_root"}
	var existing := chunk_root.get_node_or_null(id)
	if existing != null:
		if existing is Node3D:
			return {"ok": true, "reason": "already_instantiated"}
		return {"ok": false, "reason": "not_a_node3d"}
	var path := chunks.scene_path_of(id)
	var packed := _packed_cache.get(id) as PackedScene
	if packed == null or packed.resource_path != path:
		if not ResourceLoader.exists(path):
			return {"ok": false, "reason": "scene_missing"}
		packed = load(path) as PackedScene
		if packed == null:
			return {"ok": false, "reason": "not_a_packed_scene"}
		_packed_cache[id] = packed
	var instance := packed.instantiate() as Node3D
	if instance == null:
		return {"ok": false, "reason": "not_a_node3d"}
	instance.name = id
	instance.visible = false
	instance.process_mode = Node.PROCESS_MODE_DISABLED
	chunk_root.add_child(instance)
	return {"ok": true, "reason": "instantiated"}


## Instantiation failure for a resident chunk: fail it with
## cooldown (LOADED/DORMANT) and tell the integrator, instead
## of leaving it resident with no instance. ACTIVE is left
## untouched so a later claim/activate can retry the ensure.
func _report_instance_failure(id: String, reason: String) -> void:
	if chunks.state_of(id) in [ChunkStreaming.LOADED,
			ChunkStreaming.DORMANT]:
		chunks.fail_load(id)
	chunk_load_failed.emit(id, reason)
	_prune_packed_cache()


## Retained packed scenes live only while the core keeps the
## chunk CACHED or resident; eviction/unload-without-cache/
## failure drops the reference so cache_cap bounds memory.
func _prune_packed_cache() -> void:
	for id: String in _packed_cache.keys():
		if chunks.state_of(id) not in [ChunkStreaming.CACHED,
				ChunkStreaming.LOADED, ChunkStreaming.DORMANT,
				ChunkStreaming.ACTIVE]:
			_packed_cache.erase(id)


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
