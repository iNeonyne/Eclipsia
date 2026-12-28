class_name WorldSystems
extends Node3D
## World/streaming/interaction wiring node (Playbooks 20/21/42/53/
## 85/95/97). Owns the pure contracts and feeds them the focus:
## chunk plan, one-current interactable, ford wade query, occlusion
## fade, sanctuary ledger. No models/characters/combat/UI/dialogue:
## integrator sets focus/camera paths (or calls update_focus) and
## consumes signals/results. Auto chunk loading stays OFF here --
## plans are emitted, StreamingCoordinator/integrator executes.

signal chunk_plan(plan: Dictionary)
signal current_interactable_changed(avail: Dictionary)

const TICK_SECONDS := 0.25

@export var focus_path: NodePath ## Elyra Node3D (optional)
@export var camera_path: NodePath ## Camera3D (optional, occlusion)
@export var auto_tick := true

var chunks: ChunkStreaming = ChunkStreaming.default_west()
var interactables: InteractableRegistry = InteractableRegistry.default_west()
var ledger: SanctuaryLedger = SanctuaryLedger.default_west()
var water: TraversalWater = TraversalWater.default_briarford_ford()
var occlusion: OcclusionFade = OcclusionFade.new()

var _accum := 0.0
var _last_current_id := "~"


func _ready() -> void:
	# Decision-core occluders (no visual node: town scene owns the
	# visual fade, briarford_models.gd lane A). Crystal protected.
	# Orchard gate AABB corrected to placed gate (-13.5, 5.6).
	occlusion.register({"id": "briarford.shrine_roof", "group": "shrine",
		"aabb": AABB(Vector3(-18, 4.2, -16), Vector3(6, 1.4, 6))})
	occlusion.register({"id": "briarford.sanctuary_crystal",
		"protected": true,
		"aabb": AABB(Vector3(-15.3, 2.3, -13.3), Vector3(0.6, 1.6, 0.6))})
	occlusion.register({"id": "briarford.orchard_gate", "group": "gate",
		"aabb": AABB(Vector3(-14, 0, 4.3), Vector3(1, 1.4, 2.7))})


func _physics_process(delta: float) -> void:
	if not auto_tick:
		return
	_accum += delta
	if _accum < TICK_SECONDS:
		return
	_accum = 0.0
	var focus: Variant = _node_pos(focus_path)
	if focus != null:
		update_focus(focus, _node_pos(camera_path), TICK_SECONDS)


func _node_pos(path: NodePath) -> Variant:
	if path.is_empty():
		return null
	var node := get_node_or_null(path) as Node3D
	return node.global_position if node != null else null


## One combined tick. ctx extras (keys/flags/discovered/in_combat/
## side) pass through to the interactable selection.
func update_focus(focus: Vector3, camera_pos: Variant = null,
		delta: float = TICK_SECONDS, ctx: Dictionary = {}) -> Dictionary:
	var plan := chunks.update(focus)
	chunk_plan.emit(plan)
	var select_ctx := ctx.duplicate()
	select_ctx["position"] = focus
	if not select_ctx.has("discovered"):
		select_ctx["discovered"] = ledger.discovered_ids()
	var current := interactables.select_current(select_ctx)
	if String(current.get("id", "")) != _last_current_id:
		_last_current_id = String(current.get("id", ""))
		current_interactable_changed.emit(current)
	var faded: Array[String] = []
	if camera_pos != null:
		faded = occlusion.update(camera_pos, focus + Vector3(0, 1, 0), delta)
	return {"chunk_plan": plan, "current": current,
		"water_depth": water.depth_at(focus),
		"water_band": TraversalWater.band_for_depth(water.depth_at(focus)),
		"occlusion_changed": faded}


## Rest/travel through the ledger; travel pins the destination
## chunk first so arrival lands in a resident cell (21 §10).
func rest_at(sanctuary_id: String) -> Dictionary:
	return ledger.rest(sanctuary_id)


func fast_travel(from_id: String, to_id: String,
		ctx: Dictionary = {}) -> Dictionary:
	var verdict := ledger.can_travel(from_id, to_id, ctx)
	if not bool(verdict["ok"]):
		return verdict
	chunks.pin("chunk_briarford", "fast_travel")
	chunks.request_load("chunk_briarford")
	return ledger.travel(from_id, to_id, ctx)
