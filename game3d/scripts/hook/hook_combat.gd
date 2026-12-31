class_name HookCombat
extends RefCounted
## Husk-hound fight sim — FINAL INTEGRATION fixes for Lane E gaps:
## telegraph ONE number 0.80s (segment), drawn sector == hit test
## (r 2.21m, half-angle 55deg), GUARD reachable (touch+keyboard),
## slow-time scales ENEMY clock only (player 1.0), shards visible only
## on attack-active, assist sliders wired. Pure logic, tick(dt).

const TELEGRAPH_SEC := 0.80 # segment value; frame data reads this
const SECTOR_R := 2.21
const SECTOR_HALF_DEG := 55.0
const DODGE_ACTIVE := 0.28
const DODGE_RECOVERY := 0.12
const PERFECT_WINDOW := 0.12
const ENEMY_DMG := 12
const PLAYER_HIT_DMG := 34 # 3 plain hits stop the hound (100hp)
const SLOW_ENEMY_SCALE := 0.35

var player_hp := 100
var enemy_hp := 100
var enemy_stagger := 0
var phase := "idle" # idle|telegraph|active|recover|down
var phase_t := 0.0
var dodge_t := -1.0
var guarding := false
var attack_t := -1.0 # >=0 while swinging; shards only in active window
var slow_t := 0.0
var assist_damage_taken := 1.0 # slider 0.5..1.5
var assist_telegraph := 1.0 # slider 0.75..1.5 multiplier on 0.80s
var events: Array[String] = []
var hits_landed := 0
var teach_log: Array[String] = []

func telegraph_sec() -> float:
	return TELEGRAPH_SEC * assist_telegraph

func shards_visible() -> bool:
	return attack_t >= 0.10 and attack_t < 0.26 # active window only

func start_telegraph() -> void:
	if phase == "down": return
	phase = "telegraph"; phase_t = 0.0
	events.append("telegraph_started")
	if "dodge" not in teach_log: teach_log.append("dodge")

## Hit iff inside drawn sector: dist<=r AND angle<=half. Behind = safe.
static func sector_hit(dist: float, angle_deg: float) -> bool:
	return dist <= SECTOR_R and absf(angle_deg) <= SECTOR_HALF_DEG

func press(action: String) -> bool:
	match action:
		"atk":
			if attack_t >= 0.0 or guarding: return false
			attack_t = 0.0
			if "atk" not in teach_log: teach_log.append("atk")
			return true
		"dodge":
			if dodge_t >= 0.0: return false
			dodge_t = 0.0; guarding = false
			events.append("move_started:dodge")
			return true
		"guard":
			guarding = true
			if "guard" not in teach_log: teach_log.append("guard")
			return true
		"guard_release":
			guarding = false
			return true
	return false

func dodge_iframed() -> bool:
	return dodge_t >= 0.0 and dodge_t < DODGE_ACTIVE

## Enemy active frame resolves against player position (dist, angle).
## Returns damage dealt to player.
func resolve_enemy_hit(dist: float, angle_deg: float) -> int:
	if not sector_hit(dist, angle_deg):
		events.append("enemy_whiff_outside_sector")
		return 0
	if dodge_iframed():
		if dodge_t <= PERFECT_WINDOW:
			slow_t = 0.9 # perfect dodge: enemy-only slow-time
			events.append("perfect_dodge_slowtime")
		events.append("dodged")
		return 0
	if guarding:
		events.append("blocked") # 0 dmg pre-reward, no counter window
		return 0
	var dmg := int(round(ENEMY_DMG * assist_damage_taken))
	player_hp = maxi(player_hp - dmg, 0)
	events.append("player_hurt:%d" % dmg)
	return dmg

## Player swing connects if in range during active window; call once.
func resolve_player_hit(dist: float) -> int:
	if not shards_visible() or dist > 2.4 or phase == "down": return 0
	enemy_hp = maxi(enemy_hp - PLAYER_HIT_DMG, 0)
	enemy_stagger += 34
	hits_landed += 1
	events.append("hit:%d" % PLAYER_HIT_DMG)
	if enemy_hp <= 0:
		phase = "down"
		events.append("enemy_down")
	return PLAYER_HIT_DMG

func tick(dt: float) -> void:
	var enemy_dt := dt * (SLOW_ENEMY_SCALE if slow_t > 0.0 else 1.0)
	if slow_t > 0.0: slow_t = maxf(slow_t - dt, 0.0) # player clock 1.0
	if dodge_t >= 0.0:
		dodge_t += dt
		if dodge_t >= DODGE_ACTIVE + DODGE_RECOVERY: dodge_t = -1.0
	if attack_t >= 0.0:
		attack_t += dt
		if attack_t >= 0.42: attack_t = -1.0
	if phase in ["telegraph", "active", "recover"]:
		phase_t += enemy_dt
		if phase == "telegraph" and phase_t >= telegraph_sec():
			phase = "active"; phase_t = 0.0
			events.append("enemy_active")
		elif phase == "active" and phase_t >= 0.18:
			phase = "recover"; phase_t = 0.0
		elif phase == "recover" and phase_t >= 0.9:
			phase = "idle"; phase_t = 0.0
