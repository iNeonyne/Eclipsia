class_name TelegraphManager
extends Node2D
## Owns every live telegraph: canon cap, pooling, strike routing.
##
## Canon caps enforced here (design-specs):
## - At most MAX_SIMULTANEOUS_TELEGRAPHS (3) simultaneous telegraphs.
##   spawn_* returns null and emits spawn_refused(&"cap") instead of
##   queueing or shrinking a warning; the caller staggers/retries.
## - At most MAX_LIVE_ENEMIES (6) registered live normal enemies via
##   register_enemy(); registration is refused beyond the cap.
## - Windup floor 0.45 s and drawn-shape = strike-shape are enforced by
##   Telegraph itself; boss phases flip at 66% / 33% HP (helpers below).
##
## Pooling: telegraph nodes are prewarmed and reused; a node returns to
## the pool on its `finished` signal (after the strike/cancel handlers
## have run), so steady-state combat allocates no telegraph nodes.
##
## Placement: add in the GroundDecals band — after the floor, before the
## y-sorted actor container — so telegraphs draw above floor and below
## actors. Or parent it to the actor container and set telegraph_z_index
## to -1 (the convention CorruptedRemnant's built-in telegraph uses).
##
## Two ways to use it, never both for the same attack (they share the cap):
## 1. spawn_circle/cone/line/ring(...) -> Telegraph or null. Connect
##    `telegraph_struck` once; in the handler query
##    telegraph.contains_world_point(target.global_position).
## 2. Legacy token pool with the exact interface Main already exposes —
##    try_acquire_telegraph(enemy) / release_telegraph(enemy) /
##    active_telegraph_count() — so an enemy's telegraph_coordinator can
##    point here instead of Main while it still draws its own shape.
##    Token holders and spawned telegraphs count against the same cap.

signal telegraph_started(telegraph: TelegraphType)
signal telegraph_locked(telegraph: TelegraphType)
signal telegraph_struck(telegraph: TelegraphType)
signal telegraph_cancelled(telegraph: TelegraphType)
signal spawn_refused(reason: StringName)

const MAX_SIMULTANEOUS_TELEGRAPHS := 3
const MAX_LIVE_ENEMIES := 6
## Preload alias (not the global class name) so this script parses before
## the editor's global-class scan has registered `class_name Telegraph`.
const TelegraphType: GDScript = preload("res://scripts/telegraph.gd")

@export var pool_prewarm: int = MAX_SIMULTANEOUS_TELEGRAPHS
@export var telegraph_z_index: int = 0
@export var reduced_flash: bool = false

var _pool: Array[TelegraphType] = []
var _active: Array[TelegraphType] = []
var _token_holders: Array[Node] = []
var _enemies: Array[Node] = []


func _ready() -> void:
	for i: int in clampi(pool_prewarm, 0, MAX_SIMULTANEOUS_TELEGRAPHS):
		_pool.append(_make_telegraph())


# --- Spawning ---------------------------------------------------------------
# windup is clamped up to the 0.45 s floor by Telegraph. Defaults use the
# standard 0.60 s band. Returns null when the cap refuses or the geometry
# is invalid; the attack must then be staggered, never silently shrunk.

func spawn_circle(origin: Vector2, radius: float,
		windup: float = TelegraphType.WINDUP_STANDARD, source: Node = null,
		damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0) -> TelegraphType:
	var telegraph: TelegraphType = _obtain()
	if telegraph == null:
		return null
	if not telegraph.configure_circle(origin, radius, windup, source,
			damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func spawn_cone(origin: Vector2, direction: Vector2, radius: float,
		half_angle: float, windup: float = TelegraphType.WINDUP_STANDARD,
		source: Node = null, damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0) -> TelegraphType:
	var telegraph: TelegraphType = _obtain()
	if telegraph == null:
		return null
	if not telegraph.configure_cone(origin, direction, radius, half_angle,
			windup, source, damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func spawn_line(origin: Vector2, direction: Vector2, length: float,
		half_width: float, windup: float = TelegraphType.WINDUP_STANDARD,
		source: Node = null, damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0) -> TelegraphType:
	var telegraph: TelegraphType = _obtain()
	if telegraph == null:
		return null
	if not telegraph.configure_line(origin, direction, length, half_width,
			windup, source, damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func spawn_ring(origin: Vector2, inner_radius: float, outer_radius: float,
		windup: float = TelegraphType.WINDUP_STANDARD, source: Node = null,
		damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0) -> TelegraphType:
	var telegraph: TelegraphType = _obtain()
	if telegraph == null:
		return null
	if not telegraph.configure_ring(origin, inner_radius, outer_radius,
			windup, source, damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func _obtain() -> TelegraphType:
	if not telegraph_slot_available():
		spawn_refused.emit(&"cap")
		return null
	var telegraph: TelegraphType = _pool.pop_back() if not _pool.is_empty() \
			else _make_telegraph()
	# Counted against the cap before configure() emits `started`, so a
	# started-handler spawning recursively cannot breach the cap.
	_active.append(telegraph)
	return telegraph


func _activate(telegraph: TelegraphType) -> TelegraphType:
	return telegraph


func _refuse(telegraph: TelegraphType, reason: StringName) -> TelegraphType:
	_active.erase(telegraph)
	_pool.append(telegraph)
	spawn_refused.emit(reason)
	return null


func _make_telegraph() -> TelegraphType:
	var telegraph: TelegraphType = TelegraphType.new() as TelegraphType
	telegraph.z_index = telegraph_z_index
	telegraph.reduced_flash = reduced_flash
	telegraph.started.connect(_on_telegraph_started)
	telegraph.locked.connect(_on_telegraph_locked)
	telegraph.struck.connect(_on_telegraph_struck)
	telegraph.cancelled.connect(_on_telegraph_cancelled)
	telegraph.finished.connect(_on_telegraph_finished)
	add_child(telegraph)
	return telegraph


# --- Cap / queries ----------------------------------------------------------

## Spawned telegraphs + legacy token holders share the cap of 3.
func active_telegraph_count() -> int:
	_prune_token_holders()
	# A telegraph freed externally must not hold a cap slot forever.
	_active = _active.filter(
			func(t: TelegraphType) -> bool: return is_instance_valid(t))
	return _active.size() + _token_holders.size()


func telegraph_slot_available() -> bool:
	return active_telegraph_count() < MAX_SIMULTANEOUS_TELEGRAPHS


func active_telegraphs() -> Array[TelegraphType]:
	return _active.duplicate()


## Every active telegraph whose drawn (= strike) shape contains the point.
func telegraphs_containing(world_point: Vector2) -> Array[TelegraphType]:
	var hits: Array[TelegraphType] = []
	for telegraph: TelegraphType in _active:
		if telegraph.contains_world_point(world_point):
			hits.append(telegraph)
	return hits


# --- Cancellation / boss phases ---------------------------------------------

## Visibly cancel every active telegraph owned by `source` (death, stun,
## phase change). Returns how many were cancelled.
func cancel_all_for_source(source: Node, immediate: bool = false) -> int:
	if source == null:
		return 0 ## Null is not an owner; never cancel ownerless shapes.
	var count: int = 0
	for telegraph: TelegraphType in _active.duplicate():
		if telegraph.source == source and telegraph.cancel(immediate):
			count += 1
	return count


func cancel_all(immediate: bool = false) -> int:
	var count: int = 0
	for telegraph: TelegraphType in _active.duplicate():
		if telegraph.cancel(immediate):
			count += 1
	return count


## Boss crossed a 66% / 33% threshold: its live telegraphs are visibly
## cancelled (never silently dropped, never still damaging) so the phase
## change grants a clean dodge/roar window. Also frees any legacy token.
func on_boss_phase_changed(boss: Node) -> int:
	release_telegraph(boss)
	return cancel_all_for_source(boss)


## Boss phase for an HP fraction: 2 at <= 66%, 3 at <= 33%.
static func phase_for_hp_fraction(fraction: float) -> int:
	return TelegraphType.phase_for_hp_fraction(fraction)


## Boss windup by phase (0.65 / 0.55 / 0.45), never below the 0.45 floor.
static func windup_for_boss_phase(phase: int) -> float:
	return TelegraphType.windup_for_boss_phase(phase)


# --- Legacy token pool (Main-compatible coordinator interface) ---------------

func try_acquire_telegraph(requester: Node) -> bool:
	_prune_token_holders()
	if requester == null:
		return false
	if requester in _token_holders:
		return true
	if not telegraph_slot_available():
		spawn_refused.emit(&"cap")
		return false
	_token_holders.append(requester)
	return true


func release_telegraph(requester: Node) -> void:
	_token_holders.erase(requester)


func _prune_token_holders() -> void:
	_token_holders = _token_holders.filter(
			func(holder: Node) -> bool: return is_instance_valid(holder))


# --- Live-enemy cap (<= 6 normal enemies) ------------------------------------
# The spawner registers each normal enemy on spawn and unregisters on
# death/despawn (tree exit also auto-unregisters). Boss + adds are the
# encounter's own budget (<= 1 boss + <= 4 adds) and are not registered.

func register_enemy(enemy: Node) -> bool:
	_prune_enemies()
	if enemy == null:
		return false
	if enemy in _enemies:
		return true
	if _enemies.size() >= MAX_LIVE_ENEMIES:
		return false
	_enemies.append(enemy)
	var on_exit: Callable = _on_enemy_tree_exiting.bind(enemy)
	if not enemy.tree_exiting.is_connected(on_exit):
		enemy.tree_exiting.connect(on_exit)
	return true


func unregister_enemy(enemy: Node) -> void:
	_enemies.erase(enemy)


func live_enemy_count() -> int:
	_prune_enemies()
	return _enemies.size()


func can_register_enemy() -> bool:
	return live_enemy_count() < MAX_LIVE_ENEMIES


func _on_enemy_tree_exiting(enemy: Node) -> void:
	unregister_enemy(enemy)


func _prune_enemies() -> void:
	_enemies = _enemies.filter(
			func(enemy: Node) -> bool: return is_instance_valid(enemy))


# --- Signal forwarding / pool return -----------------------------------------

func _on_telegraph_started(telegraph: TelegraphType) -> void:
	telegraph_started.emit(telegraph)


func _on_telegraph_locked(telegraph: TelegraphType) -> void:
	telegraph_locked.emit(telegraph)


func _on_telegraph_struck(telegraph: TelegraphType) -> void:
	# Forwarded before the node finishes, so handlers can still query
	# telegraph.contains_world_point(...) for the exact strike test.
	telegraph_struck.emit(telegraph)


func _on_telegraph_cancelled(telegraph: TelegraphType) -> void:
	telegraph_cancelled.emit(telegraph)


func _on_telegraph_finished(telegraph: TelegraphType) -> void:
	_active.erase(telegraph)
	if telegraph not in _pool:
		_pool.append(telegraph)
