class_name ModelStreaming
extends Node3D
## Streams the all-chapters region scenes around Briarford (origin).
## Compass layout, 190 m spacing; load/unload hysteresis, threaded
## scene load, per-frame build budget so instancing never hitches a
## whole region in one frame. Focus defaults to the ElyraProto
## sibling; set_focus()/force_load() are the fast-travel/test seams.
## ChunkStreaming/StreamingCoordinator remain the decision contract
## for save deltas; this node is the model-scene executor.
##
## OPEN SOFT GATING (Neonyne, 2026-12-28, LEDGER D28): no borders.
## Traversal is open; gating is soft only -- story locks on gate
## interactables, quest machines refusing early/out-of-order beats,
## and regional danger/band scaling. Streaming scope follows: load
## eligibility is proximity + hysteresis for every non-dormant
## region, regardless of chapter/story flags (state_flags only swap
## authored variants, never gate a load). The sole exclusion is the
## PH-01 dormant duplicate ring town, which is not a border or a
## story gate. Resident cost of early region preload is accepted
## under the D27 guide (WARN/optimization debt, device NOT RUN).

const REGIONS := {
	"west_ch1": Vector3(-190, 0, 0), "ch2": Vector3(190, 0, 0),
	"east": Vector3(380, 0, 0), "north": Vector3(0, 0, -380),
	"center": Vector3(190, 0, -190), "south": Vector3(0, 0, 380),
	"ch3": Vector3(-190, 0, 190), "ch9": Vector3(190, 0, 190),
	"crossgame": Vector3(-190, 0, -190),
}
const SOFT_GATING_OPEN_WORLD := true ## D28: no border/wall ring
const LOAD_RADIUS := 155.0
const UNLOAD_RADIUS := 225.0
const BUILD_PER_FRAME := 6
const TICK := 0.25
## A-116 failure backoff/blacklist: a failed region load must not
## retry on every 0.25 s tick (retry + warning storm for a missing/
## corrupt scene). Automatic retries back off exponentially
## (1/2/4/8 s, capped); after FAILURE_BLACKLIST_AFTER consecutive
## failures the region is blacklisted and automatic retries stop.
## Recovery is explicit only: force_load()/pin() (caller intent,
## e.g. fast travel) or leaving past UNLOAD_RADIUS (force_unload)
## clears the failure state; a successful load clears it too.
const FAILURE_BACKOFF_BASE_SECONDS := 1.0
const FAILURE_BACKOFF_MAX_SECONDS := 30.0
const FAILURE_BLACKLIST_AFTER := 5

var _focus: Node3D = null
var _focus_pos := Vector3.ZERO
var _has_focus_pos := false
var _resident: Dictionary = {} ## id -> RegionModels
var _loading: Dictionary = {} ## id -> scene_path (threaded)
var _pinned: Dictionary = {}
var _failures: Dictionary = {} ## rid -> {count, retry_at, blacklisted}
var _clock := 0.0 ## seconds; advanced in _process (pauses with tree)
var _accum := 0.0
var loads_started := 0
var unloads_done := 0
var state_flags: Dictionary = {} ## quest flags -> state swaps


static func scene_path(rid: String) -> String:
	return "res://scenes/world/regions/%s.tscn" % rid


## D28 streaming scope: every known non-dormant region is load-
## eligible on proximity alone. Story/chapter flags are
## deliberately not consulted -- gating a load on them would be a
## border by another name. Early arrival is exploration; quest
## machines refuse early beats (soft gating, not geography).
static func streaming_eligible(rid: String) -> bool:
	return REGIONS.has(rid) \
			and not RegionAuthoring.is_dormant_region(rid)


func _ready() -> void:
	_bridge_ground()
	_focus = get_parent().get_node_or_null("ElyraProto") as Node3D


## Walkable plain under the whole compass so regions are reachable on
## foot between streamed chunks (region grounds sit on top). Open by
## design (D28): no enclosing border/wall body is added here, and
## sealed gates can be walked around -- they are story locks, not
## geography. The plain's finite extent and unauthored emptiness are
## content-completion debt, not a border FAIL leg and not a pass.
func _bridge_ground() -> void:
	var body := StaticBody3D.new()
	body.name = "BridgeGroundCollision"
	var cs := CollisionShape3D.new()
	var shape := BoxShape3D.new()
	shape.size = Vector3(1100, 1, 1100)
	cs.shape = shape
	cs.position = Vector3(95, -1.6, 0)
	body.add_child(cs)
	add_child(body)
	var mi := MeshInstance3D.new()
	mi.name = "BridgeGround"
	var bm := BoxMesh.new()
	bm.size = Vector3(1100, 1, 1100)
	mi.mesh = bm
	mi.position = Vector3(95, -1.61, 0)
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0.38, 0.44, 0.34)
	mat.roughness = 1.0
	mi.material_override = mat
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)


func set_focus(pos: Vector3) -> void:
	_focus_pos = pos
	_has_focus_pos = true
	tick_now()


func pin(rid: String, on: bool) -> void:
	if on:
		_pinned[rid] = true
		force_load(rid)
	else:
		_pinned.erase(rid)


## Explicit caller intent (pin/fast-travel/test): bypasses backoff
## and blacklist, clearing the failure state for one fresh attempt.
## Automatic proximity retries go through _auto_load() instead.
func force_load(rid: String) -> void:
	_failures.erase(rid)
	_start_load(rid)


func _auto_load(rid: String) -> void:
	if _auto_retry_blocked(rid):
		return
	_start_load(rid)


func _start_load(rid: String) -> void:
	if not streaming_eligible(rid):
		return # unknown, or PH-01 dormant duplicate (not a border)
	if _resident.has(rid) or _loading.has(rid):
		return
	var path := scene_path(rid)
	var err := ResourceLoader.load_threaded_request(path)
	if err == OK:
		_loading[rid] = path
		loads_started += 1
	else:
		_note_failure(rid, "request_error_%d" % err)


## Record one consecutive failure; returns the backoff delay in
## seconds, or -1.0 once blacklisted (no automatic retry).
func _note_failure(rid: String, reason: String) -> float:
	var count := int(_failures.get(rid, {}).get("count", 0)) + 1
	var blacklisted := count >= FAILURE_BLACKLIST_AFTER
	var delay := minf(FAILURE_BACKOFF_BASE_SECONDS \
			* pow(2.0, float(count - 1)),
			FAILURE_BACKOFF_MAX_SECONDS)
	_failures[rid] = {"count": count,
		"retry_at": -1.0 if blacklisted else _clock + delay,
		"blacklisted": blacklisted, "reason": reason}
	push_warning("ModelStreaming: load failed %s (%s, failure %d%s)"
			% [scene_path(rid), reason, count,
			", blacklisted" if blacklisted
			else ", retry in %.0fs" % delay])
	return -1.0 if blacklisted else delay


func _auto_retry_blocked(rid: String) -> bool:
	var entry: Dictionary = _failures.get(rid, {})
	if entry.is_empty():
		return false
	return bool(entry["blacklisted"]) \
			or _clock < float(entry["retry_at"])


## Failure state for one region ({} when healthy); diagnostics/tests.
func failure_state(rid: String) -> Dictionary:
	return (_failures.get(rid, {}) as Dictionary).duplicate()


func force_unload(rid: String) -> void:
	if _resident.has(rid):
		(_resident[rid] as Node).queue_free()
		_resident.erase(rid)
		unloads_done += 1
	_loading.erase(rid)
	# Leaving the area ends the failure episode: re-approaching a
	# blacklisted region retries fresh instead of staying dead.
	_failures.erase(rid)


## Propagate quest flags to resident regions and every future
## load (state-alternate swaps, RegionAuthoring.STATE_SWAPS).
func set_state_flags(flags: Dictionary) -> void:
	state_flags = flags.duplicate()
	for rid in _resident:
		(_resident[rid] as RegionModels).set_state_flags(state_flags)


func resident_ids() -> Array:
	return _resident.keys()


func stats() -> Dictionary:
	var placed := 0
	for rid in _resident:
		placed += (_resident[rid] as RegionModels).placed_count
	return {"resident": resident_ids(), "loading": _loading.keys(),
		"placed": placed, "loads": loads_started, "unloads": unloads_done,
		"failures": _failures.duplicate(true)}


func tick_now() -> void:
	var pos := _focus_pos if _has_focus_pos else \
		(_focus.global_position if _focus != null else Vector3.ZERO)
	for rid in REGIONS:
		var d := Vector2(pos.x, pos.z).distance_to(
			Vector2(REGIONS[rid].x, REGIONS[rid].z))
		if d <= LOAD_RADIUS:
			_auto_load(rid)
		elif d > UNLOAD_RADIUS and not _pinned.has(rid):
			force_unload(rid)


func _process(delta: float) -> void:
	if not is_finite(delta) or delta <= 0.0:
		return ## NaN delta would wedge tick + backoff clock forever.
	_clock += delta
	_accum += delta
	if _accum >= TICK:
		_accum = 0.0
		tick_now()
	_poll_loading()
	for rid in _resident:
		var region := _resident[rid] as RegionModels
		if region != null and not region.is_built():
			region.build_step(BUILD_PER_FRAME)


func _poll_loading() -> void:
	for rid in _loading.keys():
		var path: String = _loading[rid]
		var status := ResourceLoader.load_threaded_get_status(path)
		match status:
			ResourceLoader.THREAD_LOAD_LOADED:
				_loading.erase(rid)
				var packed := ResourceLoader.load_threaded_get(path) \
					as PackedScene
				if packed == null:
					_note_failure(rid, "not_a_packed_scene")
					continue
				var instance := packed.instantiate()
				var region := instance as RegionModels
				if region == null:
					instance.free()
					_note_failure(rid, "not_a_region_scene")
					continue
				_failures.erase(rid) # success clears backoff
				region.budgeted = true
				region.state_flags = state_flags.duplicate()
				region.position = REGIONS[rid]
				add_child(region)
				for dup_name in ["Sun", "Camera3D"]:
					var dup := region.get_node_or_null(dup_name)
					if dup != null:
						region.remove_child(dup)
						dup.queue_free()
				_resident[rid] = region
			ResourceLoader.THREAD_LOAD_FAILED, \
			ResourceLoader.THREAD_LOAD_INVALID_RESOURCE:
				_loading.erase(rid)
				_note_failure(rid, "threaded_status_%d" % status)
