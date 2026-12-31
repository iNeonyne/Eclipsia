class_name CombatGreybox
extends RefCounted
## Lane D greybox combat logic (candidate, logic only — no art, no scene).
## JRPG-with-action Ch1: 3-hit light combo, hold-heavy, dodge i-frames,
## guard, exactly two authored rewards (Shard Dash-Strike, Halo
## Parry-Counter; provisional picks in studio/JRPG-ACTION-DESIGN.md),
## no skill tree/points/grind. Canon A-114: one crystal blade, shards
## visible ONLY during attack active windows, never idle.
## Frame data is data (seconds, 60fps equivalents in comments); animation
## illustrates this table, never redefines it. RED telegraphs only.
## Deterministic: caller drives tick(dt); no wall clock, no RNG.

# startup/active/recovery seconds; damage/stagger small readable numbers.
const FRAME_DATA := {
	"light1": {"startup": 0.10, "active": 0.10, "recovery": 0.20,
			"damage": 6, "stagger": 12, "hitstop": 0.04},
	"light2": {"startup": 0.10, "active": 0.10, "recovery": 0.20,
			"damage": 6, "stagger": 12, "hitstop": 0.04},
	"light3": {"startup": 0.14, "active": 0.12, "recovery": 0.30,
			"damage": 10, "stagger": 20, "hitstop": 0.06},
	"heavy": {"startup": 0.32, "active": 0.14, "recovery": 0.38,
			"damage": 16, "stagger": 34, "hitstop": 0.08},
	"shard_dash": {"startup": 0.08, "active": 0.16, "recovery": 0.26,
			"damage": 12, "stagger": 26, "hitstop": 0.06},
	"dodge": {"startup": 0.0, "active": 0.28, "recovery": 0.12,
			"damage": 0, "stagger": 0, "hitstop": 0.0},
	"guard": {"startup": 0.02, "active": 0.35, "recovery": 0.15,
			"damage": 0, "stagger": 0, "hitstop": 0.0},
	# Enemy: telegraph is part of startup, harm only in active.
	"enemy_swipe": {"telegraph": 0.70, "startup": 0.70, "active": 0.12,
			"recovery": 0.55, "damage": 12, "stagger": 0, "hitstop": 0.05},
}
const INPUT_BUFFER_SEC := 0.15
const PERFECT_WINDOW_SEC := 0.12  # dodge/guard started this recently = perfect
const SLOW_TIME_SEC := 0.60       # perfect dodge/parry reward window
const BREAK_STAGGER := 100.0
const BREAK_SEC := 3.0
const BROKEN_DAMAGE_MULT := 1.5
const TELEGRAPH_COLOR := Color(1, 0, 0)  # RED only, owner lock

var flags: Dictionary  # shared with quest/save; reward_* bools read here
var player_hp := 60
var player_max_hp := 60
var enemy_hp := 90
var enemy_max_hp := 90
var enemy_stagger := 0.0
var enemy_broken_t := 0.0
var enemy_in_range := true
var enemy_can_hit := true  # false = player outside swipe sector/range
var slow_time_t := 0.0
var counter_window_t := 0.0

var _move := ""
var _move_t := 0.0
var _move_hit_done := false
var _combo := 0
var _buffered := ""
var _buffer_t := 0.0
var _enemy_move_t := -1.0  # <0 idle; else seconds into enemy_swipe
var _enemy_hit_done := false
var _defense_started_ago := 99.0


func _init(shared_flags: Dictionary = {}) -> void:
	flags = shared_flags


func has_reward(id: String) -> bool:
	return bool(flags.get("reward_" + id, false))


func current_move() -> String:
	return _move


func phase() -> String:
	if _move == "":
		return "idle"
	var d: Dictionary = FRAME_DATA[_move]
	if _move_t < float(d["startup"]):
		return "startup"
	if _move_t < float(d["startup"]) + float(d["active"]):
		return "active"
	return "recovery"


## A-114: shards exist only while an attack is active. Idle/startup/
## recovery/dodge/guard = no shards, no floating crystals.
func shards_visible() -> bool:
	return phase() == "active" and _move in [
			"light1", "light2", "light3", "heavy", "shard_dash"]


func telegraph_active() -> bool:
	if _enemy_move_t < 0.0:
		return false
	return _enemy_move_t < float(FRAME_DATA["enemy_swipe"]["telegraph"])


func enemy_phase() -> String:
	if _enemy_move_t < 0.0:
		return "idle"
	var d: Dictionary = FRAME_DATA["enemy_swipe"]
	if _enemy_move_t < float(d["startup"]):
		return "telegraph"
	if _enemy_move_t < float(d["startup"]) + float(d["active"]):
		return "active"
	return "recovery"


## Press a verb: atk / heavy / dodge / guard / shard_dash.
## Returns events (possibly ["buffered"] or ["rejected:<why>"]).
func press(action: String) -> Array:
	if player_hp <= 0:
		return ["rejected:player_down"]
	if action == "shard_dash" and not has_reward("shard_dash"):
		return ["rejected:reward_locked:shard_dash"]
	if action not in ["atk", "heavy", "dodge", "guard", "shard_dash"]:
		return ["rejected:unknown_action"]
	# Dodge cancels light/heavy recovery (escape is always readable).
	if action == "dodge" and phase() == "recovery" and _move != "dodge":
		return _start("dodge")
	if _move != "":
		_buffered = action
		_buffer_t = INPUT_BUFFER_SEC
		return ["buffered"]
	return _start(_resolve(action))


func _resolve(action: String) -> String:
	if action != "atk":
		return action
	_combo = _combo % 3 + 1
	return "light%d" % _combo


func _start(move: String) -> Array:
	_move = move
	_move_t = 0.0
	_move_hit_done = false
	if move in ["dodge", "guard"]:
		_defense_started_ago = 0.0
		_combo = 0
	return ["move_started:" + move]


func enemy_attack() -> Array:
	if enemy_hp <= 0 or _enemy_move_t >= 0.0 or enemy_broken_t > 0.0:
		return ["rejected:enemy_cannot_attack"]
	_enemy_move_t = 0.0
	_enemy_hit_done = false
	return ["telegraph_started"]  # RED, 0.70s before any harm


## Advance simulation. Returns event strings for HUD/audio/VFX layers:
## hit:<dmg>, enemy_broken, enemy_down, player_hurt:<dmg>,
## perfect_dodge, perfect_parry, blocked, dodged, move_started:<m>...
func tick(dt: float) -> Array:
	var events: Array = []
	if dt <= 0.0:
		return events
	_defense_started_ago += dt
	slow_time_t = maxf(0.0, slow_time_t - dt)
	counter_window_t = maxf(0.0, counter_window_t - dt)
	if enemy_broken_t > 0.0:
		enemy_broken_t = maxf(0.0, enemy_broken_t - dt)
		if enemy_broken_t == 0.0:
			enemy_stagger = 0.0
			events.append("enemy_recovered")
	if _buffer_t > 0.0:
		_buffer_t -= dt
		if _buffer_t <= 0.0:
			_buffered = ""
	_tick_player(dt, events)
	_tick_enemy(dt, events)
	return events


func _tick_player(dt: float, events: Array) -> void:
	if _move == "":
		if _buffered != "":
			var action := _buffered
			_buffered = ""
			events.append_array(press(action))
		return
	_move_t += dt
	var d: Dictionary = FRAME_DATA[_move]
	if phase() == "active" and not _move_hit_done \
			and int(d["damage"]) > 0:
		_move_hit_done = true
		if enemy_in_range and enemy_hp > 0:
			events.append_array(_apply_player_hit(d))
		else:
			events.append("whiff")
	var total := float(d["startup"]) + float(d["active"]) \
			+ float(d["recovery"])
	if _move_t >= total:
		var finished := _move
		_move = ""
		_move_t = 0.0
		if finished == "light3":
			_combo = 0
		events.append("move_finished:" + finished)
		if _buffered != "":
			var action := _buffered
			_buffered = ""
			events.append_array(press(action))


func _apply_player_hit(d: Dictionary) -> Array:
	var dmg := int(d["damage"])
	if counter_window_t > 0.0:
		dmg = int(round(dmg * 1.5))
		counter_window_t = 0.0
	if enemy_broken_t > 0.0:
		dmg = int(round(dmg * BROKEN_DAMAGE_MULT))
	enemy_hp = maxi(0, enemy_hp - dmg)
	var events: Array = ["hit:%d" % dmg, "hitstop:%.2f" % float(d["hitstop"])]
	if enemy_hp == 0:
		events.append("enemy_down")
		_enemy_move_t = -1.0
		return events
	if enemy_broken_t <= 0.0:
		enemy_stagger += float(d["stagger"])
		if enemy_stagger >= BREAK_STAGGER:
			enemy_broken_t = BREAK_SEC
			_enemy_move_t = -1.0  # break interrupts the telegraph
			events.append("enemy_broken")
	return events


func _tick_enemy(dt: float, events: Array) -> void:
	if _enemy_move_t < 0.0:
		return
	_enemy_move_t += dt
	var d: Dictionary = FRAME_DATA["enemy_swipe"]
	if enemy_phase() == "active" and not _enemy_hit_done:
		_enemy_hit_done = true
		events.append_array(_resolve_enemy_hit(int(d["damage"])))
	var total := float(d["startup"]) + float(d["active"]) \
			+ float(d["recovery"])
	if _enemy_move_t >= total:
		_enemy_move_t = -1.0
		events.append("enemy_move_finished")


func _resolve_enemy_hit(dmg: int) -> Array:
	# Out of the swipe sector: whiff first — no damage, and a dodge
	# timed against empty air earns no perfect/slow-time reward.
	if not enemy_can_hit:
		return ["enemy_whiff"]
	# Dodge i-frames cover the whole active window of the dodge.
	if _move == "dodge" and phase() == "active":
		if _defense_started_ago <= PERFECT_WINDOW_SEC:
			slow_time_t = SLOW_TIME_SEC
			return ["perfect_dodge", "slow_time"]
		return ["dodged"]
	if _move == "guard" and phase() == "active":
		if _defense_started_ago <= PERFECT_WINDOW_SEC \
				and has_reward("halo_parry"):
			slow_time_t = SLOW_TIME_SEC
			counter_window_t = SLOW_TIME_SEC
			return ["perfect_parry", "slow_time", "counter_window"]
		return ["blocked"]  # no reward yet: guard works, no counter
	player_hp = maxi(0, player_hp - dmg)
	var events: Array = ["player_hurt:%d" % dmg]
	if player_hp == 0:
		events.append("player_down")
	return events


## Full encounter reset (retry/respawn): enemy HP/stagger/broken/move,
## player move/buffer/combo, slow/counter/defense timers. Player HP is
## restored unless heal_player is false (e.g. reset on player down,
## where the caller decides the heal). Quest flags untouched.
func reset_encounter(heal_player: bool = true) -> void:
	enemy_hp = enemy_max_hp
	enemy_stagger = 0.0
	enemy_broken_t = 0.0
	_enemy_move_t = -1.0
	_enemy_hit_done = false
	enemy_can_hit = true
	_move = ""
	_move_t = 0.0
	_move_hit_done = false
	_buffered = ""
	_buffer_t = 0.0
	_combo = 0
	slow_time_t = 0.0
	counter_window_t = 0.0
	_defense_started_ago = 99.0
	if heal_player:
		player_hp = player_max_hp


## Alba's Hearth checkpoint: heal + reset encounter, keep quest flags.
func heal_at_hearth() -> void:
	player_hp = player_max_hp
	_move = ""
	_buffered = ""
	_combo = 0
	_enemy_move_t = -1.0


static func move_total(move: String) -> float:
	var d: Dictionary = FRAME_DATA[move]
	return float(d["startup"]) + float(d["active"]) + float(d["recovery"])
