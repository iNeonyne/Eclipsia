class_name ResourceStreaming
extends RefCounted
## Bounded open-world cell streaming logic (KI-08 / Q-12).
##
## Pure decision logic only: no ResourceLoader, no nodes, no art. The
## threaded adapter is tools/resource_streamer.gd; Main integration is
## documented in the Scope C report (not wired here, art paused).
##
## Guarantees:
## - Hysteresis: cells load inside load_radius, unload only outside
##   the larger unload_radius, so pacing a seam thrashes nothing.
## - Bounded: resident cells, pending loads, loads started per tick
##   and resident bytes are all capped. Excess candidates are
##   deferred nearest-first with a named reason, never dropped.
## - The player's own cell always loads, even over byte budget
##   (flagged over_budget) — an invisible player cell is a soft-lock.
## - Deterministic: candidates sort by (Chebyshev distance, cell id).
## - Failed loads back off for a cooldown instead of retrying every
##   tick; teleport/fast-travel is just plan() from the new cell
##   (far cells unload, pending far loads cancel).
## - World-state deltas keyed by stable ID survive unload/reload and
##   serialise into SaveGame.world_deltas.

const DEFAULT_CELL_SIZE := 640.0 ## West world is 3400x1500: ~6x3 cells.
const DEFAULT_LOAD_RADIUS := 1 ## 3x3 = 9 cells must be resident.
const DEFAULT_UNLOAD_RADIUS := 2 ## 5x5 = 25 kept (hysteresis ring).
const DEFAULT_MAX_RESIDENT := 25
const DEFAULT_MAX_PENDING := 4
const DEFAULT_MAX_LOADS_PER_TICK := 2
const DEFAULT_BYTE_BUDGET := 64 * 1024 * 1024 ## residency target (Q-11).
const DEFAULT_CELL_COST_BYTES := 4 * 1024 * 1024 ## estimate if unknown.
const DEFAULT_FAILURE_COOLDOWN_TICKS := 30
const MAX_DELTAS := 512
## Hard caps: configure() clamps into these no matter what a caller
## (or a corrupt config) asks for, so radii/caps can never be
## configured away. Keep ring at max unload radius is 9x9 = 81.
const MIN_CELL_SIZE := 16.0
const MAX_CELL_SIZE := 16384.0
const MAX_LOAD_RADIUS := 3
const MAX_UNLOAD_RADIUS := 4
const MAX_RESIDENT_CAP := 81
const MAX_PENDING_CAP := 81
const MAX_LOADS_PER_TICK_CAP := 81
const MAX_BYTE_BUDGET := 256 * 1024 * 1024
const MAX_FAILURE_COOLDOWN_TICKS := 10000
const MAX_CELL_COORD := 1000000

var cell_size: float = DEFAULT_CELL_SIZE
var load_radius: int = DEFAULT_LOAD_RADIUS
var unload_radius: int = DEFAULT_UNLOAD_RADIUS
var max_resident: int = DEFAULT_MAX_RESIDENT
var max_pending: int = DEFAULT_MAX_PENDING
var max_loads_per_tick: int = DEFAULT_MAX_LOADS_PER_TICK
var byte_budget: int = DEFAULT_BYTE_BUDGET
var failure_cooldown_ticks: int = DEFAULT_FAILURE_COOLDOWN_TICKS

var _resident: Dictionary = {} ## cell_id -> cost bytes (int)
var _pending: Dictionary = {} ## cell_id -> cost bytes (int)
var _failed_until: Dictionary = {} ## cell_id -> tick when retry allowed
var _deltas: Dictionary = {} ## stable_id -> Dictionary
var _tick: int = 0


## Apply config with clamps; returns human-readable adjustments.
## unload_radius is forced > load_radius (hysteresis is not optional).
## Every value is hard-capped (MAX_* above); non-numeric/non-finite
## values are rejected and the current value kept, never coerced.
func configure(config: Dictionary) -> Array[String]:
	var notes: Array[String] = []
	var raw_cell_size := _config_float(config, "cell_size", cell_size, notes)
	cell_size = clampf(raw_cell_size, MIN_CELL_SIZE, MAX_CELL_SIZE)
	if cell_size != raw_cell_size:
		notes.append("cell_size clamped to hard bounds")
	load_radius = _clamped_int(config, "load_radius", load_radius,
		0, MAX_LOAD_RADIUS, notes)
	unload_radius = _clamped_int(config, "unload_radius", unload_radius,
		0, MAX_UNLOAD_RADIUS, notes)
	if unload_radius <= load_radius:
		unload_radius = load_radius + 1
		notes.append("unload_radius raised to load_radius+1 for hysteresis")
	max_resident = _clamped_int(config, "max_resident", max_resident,
		1, MAX_RESIDENT_CAP, notes)
	max_pending = _clamped_int(config, "max_pending", max_pending,
		1, MAX_PENDING_CAP, notes)
	max_loads_per_tick = _clamped_int(config, "max_loads_per_tick",
		max_loads_per_tick, 1, MAX_LOADS_PER_TICK_CAP, notes)
	byte_budget = _clamped_int(config, "byte_budget", byte_budget,
		1, MAX_BYTE_BUDGET, notes)
	failure_cooldown_ticks = _clamped_int(config,
		"failure_cooldown_ticks", failure_cooldown_ticks,
		0, MAX_FAILURE_COOLDOWN_TICKS, notes)
	return notes


## Finite int/float config value, else current + a rejection note.
## Huge finite floats clamp in the caller, never overflow int().
func _config_float(config: Dictionary, key: String, current: float,
		notes: Array[String]) -> float:
	if not config.has(key):
		return current
	var value: Variant = config[key]
	if (typeof(value) == TYPE_INT or typeof(value) == TYPE_FLOAT) \
			and is_finite(float(value)):
		return float(value)
	notes.append(key + " rejected (not a finite number); kept current")
	return current


func _clamped_int(config: Dictionary, key: String, current: int,
		lo: int, hi: int, notes: Array[String]) -> int:
	var value := _config_float(config, key, float(current), notes)
	# Clamp as float before int() so 1e308 cannot overflow int().
	var clamped := clampf(value, float(lo), float(hi))
	if clamped != value:
		notes.append(key + " clamped to hard bounds")
	return int(clamped)


# ---------------------------------------------------------------- cells

static func cell_id(x: int, y: int) -> String:
	return "cell_%d_%d" % [x, y]


## Parse "cell_<x>_<y>" -> Vector2i, or null when malformed.
static func parse_cell_id(id: String) -> Variant:
	var parts := id.split("_")
	if parts.size() != 3 or parts[0] != "cell" \
			or not parts[1].is_valid_int() or not parts[2].is_valid_int() \
			or parts[1].length() > 8 or parts[2].length() > 8:
		return null
	var cell := Vector2i(int(parts[1]), int(parts[2]))
	if absi(cell.x) > MAX_CELL_COORD or absi(cell.y) > MAX_CELL_COORD:
		return null
	return cell


## Floor division, correct for negative world coordinates.
static func cell_for_position(pos: Vector2, size: float) -> Vector2i:
	return Vector2i(floori(pos.x / size), floori(pos.y / size))


static func cell_center(cell: Vector2i, size: float) -> Vector2:
	return Vector2((float(cell.x) + 0.5) * size, (float(cell.y) + 0.5) * size)


static func chebyshev(a: Vector2i, b: Vector2i) -> int:
	return maxi(absi(a.x - b.x), absi(a.y - b.y))


## Cells within radius of (cx, cy), nearest first, id tie-break.
static func desired_cells(cx: int, cy: int, radius: int) -> Array[String]:
	# Bounded even for direct callers: a huge radius must not
	# materialise an unbounded cell list.
	radius = clampi(radius, 0, MAX_UNLOAD_RADIUS)
	var cells: Array[Vector2i] = []
	for y: int in range(cy - radius, cy + radius + 1):
		for x: int in range(cx - radius, cx + radius + 1):
			cells.append(Vector2i(x, y))
	cells.sort_custom(func(a: Vector2i, b: Vector2i) -> bool:
		var da := chebyshev(a, Vector2i(cx, cy))
		var db := chebyshev(b, Vector2i(cx, cy))
		return da < db or (da == db and cell_id(a.x, a.y) < cell_id(b.x, b.y)))
	var out: Array[String] = []
	for cell: Vector2i in cells:
		out.append(cell_id(cell.x, cell.y))
	return out


# ------------------------------------------------------------------ plan

## Decide loads/unloads for a player at cell (cx, cy). Non-mutating.
## costs: cell_id -> estimated resident bytes (default estimate).
## Returns {load, deferred:[{id,reason}], unload, cancel_pending,
## over_budget, resident_bytes, projected_bytes}.
func plan(cx: int, cy: int, costs: Dictionary = {}) -> Dictionary:
	var centre := Vector2i(cx, cy)
	var want := desired_cells(cx, cy, load_radius)
	var keep := desired_cells(cx, cy, unload_radius)

	var unload: Array[String] = []
	for id: String in _resident:
		if not keep.has(id):
			unload.append(id)
	# Resident cap: evict farthest-first (never the player cell) until
	# within cap, even inside the keep ring. Deferred loads below
	# stop the evicted cells immediately reloading: stable, no thrash.
	var remaining := _resident.size() - unload.size()
	if remaining > max_resident:
		var evictable: Array[String] = []
		for id: String in _resident:
			if not unload.has(id) and id != cell_id(cx, cy):
				evictable.append(id)
		evictable.sort_custom(func(a: String, b: String) -> bool:
			var da := _distance(a, centre)
			var db := _distance(b, centre)
			return da > db or (da == db and a > b))
		for id: String in evictable:
			if remaining <= max_resident:
				break
			unload.append(id)
			remaining -= 1

	var cancel_pending: Array[String] = []
	for id: String in _pending:
		if not keep.has(id):
			cancel_pending.append(id)

	var resident_bytes := 0
	for id: String in _resident:
		if not unload.has(id):
			resident_bytes += int(_resident[id])
	var pending_bytes := 0
	var pending_count := 0
	for id: String in _pending:
		if not cancel_pending.has(id):
			pending_bytes += int(_pending[id])
			pending_count += 1

	var slots := mini(max_loads_per_tick, max_pending - pending_count)
	slots = mini(slots, max_resident - remaining - pending_count)
	var projected := resident_bytes + pending_bytes
	var load: Array[String] = []
	var deferred: Array[Dictionary] = []
	var over_budget := projected > byte_budget
	for id: String in want:
		if _resident.has(id) and not unload.has(id):
			continue
		if _pending.has(id) and not cancel_pending.has(id):
			continue
		if _tick < int(_failed_until.get(id, -1)):
			deferred.append({"id": id, "reason": "failure_cooldown"})
			continue
		var cost := _cost_of(costs, id)
		var is_player_cell := id == cell_id(cx, cy)
		if not is_player_cell and slots <= 0:
			deferred.append({"id": id, "reason": "load_cap"})
			continue
		if not is_player_cell and projected + cost > byte_budget:
			deferred.append({"id": id, "reason": "byte_budget"})
			continue
		load.append(id)
		projected += cost
		slots -= 1
		if projected > byte_budget:
			over_budget = true
	return {"load": load, "deferred": deferred, "unload": unload,
		"cancel_pending": cancel_pending, "over_budget": over_budget,
		"resident_bytes": resident_bytes, "projected_bytes": projected}


## One tick: advance clock, plan, apply unload/cancel/pending marks.
## Caller starts the actual loads for plan.load, then reports each
## via mark_resident()/mark_failed().
func update(cx: int, cy: int, costs: Dictionary = {}) -> Dictionary:
	_tick += 1
	var result := plan(cx, cy, costs)
	for id: String in result["unload"]:
		_resident.erase(id)
	for id: String in result["cancel_pending"]:
		_pending.erase(id)
	for id: String in result["load"]:
		_pending[id] = _cost_of(costs, id)
	return result


func advance_tick(ticks: int = 1) -> void:
	_tick += maxi(ticks, 0)


## Estimated cell cost from a caller dict: finite numbers clamped
## to [0, MAX_BYTE_BUDGET], anything else the default estimate.
static func _cost_of(costs: Dictionary, id: String) -> int:
	var value: Variant = costs.get(id, DEFAULT_CELL_COST_BYTES)
	if (typeof(value) == TYPE_INT or typeof(value) == TYPE_FLOAT) \
			and is_finite(float(value)):
		return int(clampf(float(value), 0.0, float(MAX_BYTE_BUDGET)))
	return DEFAULT_CELL_COST_BYTES


## Mark a load in flight. Cap-enforced: a NEW pending id is refused
## (returns false) once max_pending is reached, so direct callers
## cannot bypass plan()'s caps. Updating an existing id always works.
func mark_pending(id: String, cost_bytes: int = DEFAULT_CELL_COST_BYTES) -> bool:
	if _resident.has(id):
		return false
	if not _pending.has(id) and _pending.size() >= max_pending:
		return false
	_pending[id] = clampi(cost_bytes, 0, MAX_BYTE_BUDGET)
	return true


## Mark a cell resident. Cap-enforced: a NEW resident id is refused
## (returns false, pending mark kept for retry after an unload)
## once max_resident is reached or the byte budget would be
## exceeded — direct callers cannot bypass plan()'s caps. The sole
## resident cell is exempt from the byte check (player-cell
## soft-lock guard, mirroring plan()); its cost is clamped to the
## budget. Updating an already-resident id always works.
func mark_resident(id: String, cost_bytes: int = -1) -> bool:
	var cost := int(_pending.get(id, DEFAULT_CELL_COST_BYTES))
	if cost_bytes >= 0:
		cost = cost_bytes
	cost = clampi(cost, 0, MAX_BYTE_BUDGET)
	if not _resident.has(id):
		if _resident.size() >= max_resident:
			return false
		if not _resident.is_empty() \
				and resident_bytes() + cost > byte_budget:
			return false
		if _resident.is_empty():
			cost = mini(cost, byte_budget)
	else:
		# Cost update keeps total resident bytes within budget.
		cost = mini(cost, maxi(byte_budget
			- (resident_bytes() - int(_resident[id])), 0))
	_pending.erase(id)
	_failed_until.erase(id)
	_resident[id] = cost
	return true


func mark_failed(id: String) -> void:
	_pending.erase(id)
	_failed_until[id] = _tick + failure_cooldown_ticks


func release(ids: Array) -> int:
	var n := 0
	for id: String in ids:
		if _resident.erase(id):
			n += 1
		_pending.erase(id)
	return n


func resident_ids() -> Array:
	return _resident.keys()


func pending_ids() -> Array:
	return _pending.keys()


func is_resident(id: String) -> bool:
	return _resident.has(id)


func resident_bytes() -> int:
	var total := 0
	for id: String in _resident:
		total += int(_resident[id])
	return total


func stats() -> Dictionary:
	return {"tick": _tick, "resident": _resident.size(),
		"pending": _pending.size(), "resident_bytes": resident_bytes(),
		"max_resident": max_resident, "byte_budget": byte_budget}


func _distance(id: String, centre: Vector2i) -> int:
	var cell: Variant = parse_cell_id(id)
	return chebyshev(cell, centre) if cell != null else 1 << 30


# ------------------------------------------------- delta persistence
## Stable-ID world deltas survive unload/reload and fast travel;
## export into SaveGame.world_deltas, import on load. Bounded.

func set_delta(stable_id: String, delta: Dictionary) -> bool:
	if stable_id == "":
		return false
	if not _deltas.has(stable_id) and _deltas.size() >= MAX_DELTAS:
		return false
	_deltas[stable_id] = delta.duplicate(true)
	return true


func get_delta(stable_id: String) -> Dictionary:
	return (_deltas.get(stable_id, {}) as Dictionary).duplicate(true)


func export_deltas() -> Dictionary:
	return _deltas.duplicate(true)


func import_deltas(data: Dictionary) -> void:
	_deltas.clear()
	for key: Variant in data:
		if _deltas.size() >= MAX_DELTAS:
			break
		if typeof(data[key]) == TYPE_DICTIONARY \
				and typeof(key) == TYPE_STRING and String(key) != "":
			_deltas[String(key)] = (data[key] as Dictionary).duplicate(true)
