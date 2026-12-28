class_name TelegraphManager
extends Node2D
## Owns every live telegraph: canon cap, pooling, strike routing.
##
## Canon caps enforced here (design-specs):
## - At most MAX_SIMULTANEOUS_TELEGRAPHS (3) telegraph TOKENS, main
##   parity: a major (bruiser/boss) windup costs 2 tokens, others 1,
##   so major+minor fills the budget (never 3 majors = 6 tokens).
##   spawn_* returns null and emits spawn_refused(&"cap") instead of
##   queueing or shrinking a warning; the caller staggers/retries.
##   active_telegraph_count() counts shapes+holders;
##   telegraph_tokens_used() counts the budget actually spent.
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
var _token_costs: Dictionary = {} ## holder instance_id -> cost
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
		lock_fraction: float = 0.0,
		token_cost: int = 1) -> TelegraphType:
	var telegraph: TelegraphType = _obtain(token_cost)
	if telegraph == null:
		return null
	if not telegraph.configure_circle(origin, radius, windup, source,
			damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func spawn_cone(origin: Vector2, direction: Vector2, radius: float,
		half_angle: float, windup: float = TelegraphType.WINDUP_STANDARD,
		source: Node = null, damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0,
		token_cost: int = 1) -> TelegraphType:
	var telegraph: TelegraphType = _obtain(token_cost)
	if telegraph == null:
		return null
	if not telegraph.configure_cone(origin, direction, radius, half_angle,
			windup, source, damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func spawn_line(origin: Vector2, direction: Vector2, length: float,
		half_width: float, windup: float = TelegraphType.WINDUP_STANDARD,
		source: Node = null, damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0,
		token_cost: int = 1) -> TelegraphType:
	var telegraph: TelegraphType = _obtain(token_cost)
	if telegraph == null:
		return null
	if not telegraph.configure_line(origin, direction, length, half_width,
			windup, source, damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func spawn_ring(origin: Vector2, inner_radius: float, outer_radius: float,
		windup: float = TelegraphType.WINDUP_STANDARD, source: Node = null,
		damage: float = 0.0, tag: StringName = &"",
		lock_fraction: float = 0.0,
		token_cost: int = 1) -> TelegraphType:
	var telegraph: TelegraphType = _obtain(token_cost)
	if telegraph == null:
		return null
	if not telegraph.configure_ring(origin, inner_radius, outer_radius,
			windup, source, damage, tag, lock_fraction):
		return _refuse(telegraph, &"invalid_shape")
	return _activate(telegraph)


func _obtain(token_cost: int = 1) -> TelegraphType:
	if token_cost < 1 or token_cost > MAX_SIMULTANEOUS_TELEGRAPHS:
		spawn_refused.emit(&"invalid_cost")
		return null
	if not telegraph_slot_available(token_cost):
		spawn_refused.emit(&"cap")
		return null
	var telegraph: TelegraphType = _pool.pop_back() if not _pool.is_empty() \
			else _make_telegraph()
	# Counted against the cap before configure() emits `started`, so a
	# started-handler spawning recursively cannot breach the cap.
	telegraph.token_cost = token_cost
	_active.append(telegraph)
	return telegraph


func _activate(telegraph: TelegraphType) -> TelegraphType:
	return telegraph


func _refuse(telegraph: TelegraphType, reason: StringName) -> TelegraphType:
	telegraph.token_cost = 1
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

## Spawned telegraphs + legacy token holders share the 3-token cap.
func active_telegraph_count() -> int:
	_prune_active()
	return _active.size() + _token_holders.size()


## Tokens spent: spawned shapes at their token_cost (major=2) plus
## legacy holders at theirs. This is the number main's budget checks.
func telegraph_tokens_used() -> int:
	_prune_active()
	var total := 0
	for telegraph: TelegraphType in _active:
		total += clampi(telegraph.token_cost, 1,
				MAX_SIMULTANEOUS_TELEGRAPHS)
	for holder: Node in _token_holders:
		total += int(_token_costs.get(holder.get_instance_id(), 1))
	return total


func telegraph_slot_available(token_cost: int = 1) -> bool:
	return token_cost >= 1 \
			and telegraph_tokens_used() + token_cost \
			<= MAX_SIMULTANEOUS_TELEGRAPHS


func active_telegraphs() -> Array[TelegraphType]:
	_prune_active()
	return _active.duplicate()


func _prune_active() -> void:
	_prune_token_holders()
	# A telegraph freed externally must not hold a cap slot forever.
	var kept_active: Array[TelegraphType] = []
	for t: Variant in _active:
		if is_instance_valid(t):
			kept_active.append(t)
	_active = kept_active


## Every active telegraph whose drawn (= strike) shape contains the point.
func telegraphs_containing(world_point: Vector2) -> Array[TelegraphType]:
	var hits: Array[TelegraphType] = []
	_prune_active()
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
	_prune_active()
	for telegraph: TelegraphType in _active.duplicate():
		if telegraph.source == source and telegraph.cancel(immediate):
			count += 1
	return count


func cancel_all(immediate: bool = false) -> int:
	var count: int = 0
	_prune_active()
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

func try_acquire_telegraph(requester: Node,
		token_cost: int = 1) -> bool:
	_prune_token_holders()
	if requester == null or token_cost < 1 \
			or token_cost > MAX_SIMULTANEOUS_TELEGRAPHS:
		return false
	if requester in _token_holders:
		# Idempotent at same/lower cost; minor->major upgrade must
		# re-check the shared budget (main parity), never overshoot.
		var held := int(_token_costs.get(
				requester.get_instance_id(), 1))
		if token_cost <= held:
			return true
		if telegraph_tokens_used() - held + token_cost \
				> MAX_SIMULTANEOUS_TELEGRAPHS:
			spawn_refused.emit(&"cap")
			return false
		_token_costs[requester.get_instance_id()] = token_cost
		return true
	if not telegraph_slot_available(token_cost):
		spawn_refused.emit(&"cap")
		return false
	_token_holders.append(requester)
	_token_costs[requester.get_instance_id()] = token_cost
	return true


func release_telegraph(requester: Node) -> void:
	if requester == null:
		return
	_token_holders.erase(requester)
	_token_costs.erase(requester.get_instance_id())


func _prune_token_holders() -> void:
	var kept_holders: Array[Node] = []
	for holder: Variant in _token_holders:
		if is_instance_valid(holder):
			kept_holders.append(holder)
	_token_holders = kept_holders
	var live: Dictionary = {}
	for holder: Node in _token_holders:
		var id := holder.get_instance_id()
		live[id] = int(_token_costs.get(id, 1))
	_token_costs = live


# --- Live-enemy cap (<= 6 normal enemies) ------------------------------------
# The spawner registers each normal enemy on spawn and unregisters on
# death/despawn (tree exit also auto-unregisters). Boss + adds are the
# encounter's own budget (<= 1 boss + <= 4 adds) and are not registered.

# Variant param: a freed enemy cannot convert to Node at all.
static func _enemy_alive(enemy: Variant) -> bool:
	if enemy == null or not is_instance_valid(enemy):
		return false
	var hp_value: Variant = (enemy as Node).get("hp")
	# No hp property = plain registrant; NaN hp is not alive.
	return hp_value == null or (is_finite(float(hp_value))
			and float(hp_value) > 0.0)


func register_enemy(enemy: Node) -> bool:
	_prune_enemies()
	if not _enemy_alive(enemy):
		return false ## Dead enemies never register (cap is live-only).
	if enemy in _enemies:
		# Revive recheck: this enemy died (freeing its slot for a
		# replacement) and came back while still registered. If
		# the live count now exceeds the cap, the revived enemy —
		# not an incumbent — loses registration (and its token).
		if live_enemy_count() > MAX_LIVE_ENEMIES:
			_enemies.erase(enemy)
			release_telegraph(enemy)
			return false
		return true
	if live_enemy_count() >= MAX_LIVE_ENEMIES:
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
	var count := 0
	for enemy: Node in _enemies:
		if _enemy_alive(enemy):
			count += 1
	return count


func can_register_enemy() -> bool:
	return live_enemy_count() < MAX_LIVE_ENEMIES


func _on_enemy_tree_exiting(enemy: Node) -> void:
	unregister_enemy(enemy)


func _prune_enemies() -> void:
	var kept_enemies: Array[Node] = []
	for enemy: Variant in _enemies:
		if is_instance_valid(enemy):
			kept_enemies.append(enemy)
	_enemies = kept_enemies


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
