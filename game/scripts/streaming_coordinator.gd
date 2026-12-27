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

const Streaming := preload("res://scripts/world/resource_streaming.gd")

const TICK_SECONDS := 0.25 ## 4 Hz decision tick; dash crosses a cell in ~1 s.

var core: ResourceStreaming = Streaming.new()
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
	if _player == null:
		return {}
	var cell := Streaming.cell_for_position(_player.position, core.cell_size)
	last_plan = core.update(cell.x, cell.y)
	ticks += 1
	for id: String in last_plan.get("load", []):
		core.mark_resident(id)
	return last_plan


func _physics_process(delta: float) -> void:
	_accum += delta
	if _accum >= TICK_SECONDS:
		_accum = 0.0
		tick_now()


## Record a world-state delta and mirror it into the save state.
func set_delta(stable_id: String, delta: Dictionary) -> bool:
	if not core.set_delta(stable_id, delta):
		return false
	if _save != null:
		_save.set_world_delta(stable_id, delta)
	return true


## Mirror all tracked deltas into the save (call before persisting).
func sync_to_save() -> void:
	if _save == null:
		return
	for stable_id: String in core.export_deltas():
		_save.set_world_delta(stable_id, core.get_delta(stable_id))


func stats() -> Dictionary:
	var out := core.stats()
	out["ticks"] = ticks
	out["resident_ids"] = core.resident_ids()
	return out
