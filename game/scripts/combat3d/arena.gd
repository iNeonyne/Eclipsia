class_name Combat3DArena
extends Node3D
## Isolated 3D combat arena (capsule proto + shard instances, no
## character models). Playbooks 07 (telegraph>=0.45s, <=6 enemies,
## <=3 telegraph tokens, dash i-frames, boss phases 66/33), 61
## (archetype jobs), 70 (12 shards, 3 forms), 76 (poise/status),
## 77 (soft target). Does not touch main/greybox/dialogue/UI.
## Controls: WASD/arrows move, J/Z attack, K/X/Space dash, Q/Tab form,
## L/C + I/V + O/B skills, R/G ultimate (project input actions).

signal boss_phase_changed(phase: int)

const ENEMY_COUNT := 3
const MAX_ENEMIES := 6 ## locked alive cap (07 §2.4)
const MAX_TELEGRAPHS := 3 ## locked token budget (07 §2.4)
const TELEGRAPH_TIME := 0.65
const TELEGRAPH_RADIUS := 1.7
const ENEMY_DAMAGE := 14.0
const ENEMY_RANGE := 3.2
const ENEMY_COOLDOWN := 1.6 ## recovery/punish window (07 §2.5)
const RESPAWN_TIME := 3.0
const GRANT_SPACING := 0.3 ## s between windup grants (17 §8.1):
## impacts answer sequentially, never stack on one frame
const SPAWN_COOLDOWN := 0.8 ## spawn-in grace before first windup

var player: Combat3DPlayerProto
var dummies: Array[Combat3DRemnantDummy] = []
var boss: Combat3DRemnantDummy = null
var _telegraphs: Array[Combat3DTelegraphDecal] = []
var _cooldowns: Array[float] = []
var _respawn_left: Array[float] = []
var _built := false
var _grant_left := 0.0

func _ready() -> void:
	build()

func build() -> void:
	if _built:
		return
	_built = true
	# Ground + collision
	var ground := StaticBody3D.new()
	var gshape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(24, 0.5, 24)
	gshape.shape = box
	gshape.position.y = -0.25
	ground.add_child(gshape)
	var gmesh := BoxMesh.new()
	gmesh.size = Vector3(24, 0.5, 24)
	var gmat := StandardMaterial3D.new()
	gmat.albedo_color = Color(0.23, 0.25, 0.32)
	gmesh.material = gmat
	var gmi := MeshInstance3D.new()
	gmi.mesh = gmesh
	gmi.position.y = -0.25
	ground.add_child(gmi)
	add_child(ground)
	# Iso camera (ortho, 45 yaw / ~35.264 pitch candidate, 50/70)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 16.0
	add_child(cam)
	cam.look_at_from_position(Vector3(14, 14, 14), Vector3.ZERO, Vector3.UP)
	cam.current = true
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.shadow_enabled = true
	add_child(sun)
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.05, 0.05, 0.1)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.7, 0.75, 0.85)
	e.ambient_light_energy = 0.7
	env.environment = e
	add_child(env)
	# Actors: front-line trio by default; spawn_enemy adds jobs/boss.
	player = Combat3DPlayerProto.new()
	# QA arena: exercise the full 3-form/9-skill/ult kit. Normal
	# play (main) never sets this; story gating lives in the proto.
	player.debug_unlock_all = true
	player.position = Vector3(0, 0.1, 3.5)
	add_child(player)
	player._build() # shards exist even before _ready (headless tests)
	player.counter_triggered.connect(_on_counter_triggered)
	var spawns := [Vector3(0, 0, -2.5), Vector3(-4, 0, -4), Vector3(4, 0, -4)]
	for i in ENEMY_COUNT:
		_add_enemy("frontline", spawns[i], 0.8 + float(i) * 0.5)

func _add_enemy(archetype: String, pos: Vector3,
		cooldown: float) -> Combat3DRemnantDummy:
	var d := Combat3DRemnantDummy.new()
	d.position = pos
	add_child(d)
	d.configure(archetype)
	var idx := dummies.size()
	dummies.append(d)
	var t := Combat3DTelegraphDecal.new()
	t.position = Vector3(pos.x, 0.03, pos.z)
	add_child(t)
	_telegraphs.append(t)
	_cooldowns.append(cooldown)
	_respawn_left.append(0.0)
	d.died.connect(_on_dummy_died.bind(idx))
	if d.is_boss:
		boss = d
		d.phase_changed.connect(
				func(phase: int) -> void: boss_phase_changed.emit(phase))
	return d

func alive_enemies() -> int:
	var n := 0
	for d in dummies:
		if d.alive:
			n += 1
	return n

## Spawn within the locked <=6 alive cap; returns null when full
## (further spawns queue behind ingress in real encounters, 07 Step 5).
func spawn_enemy(archetype: String,
		pos: Vector3) -> Combat3DRemnantDummy:
	build()
	if not Combat3DRemnantDummy.ARCHETYPES.has(archetype):
		return null
	# Cap counts pending respawns too: a dead add returns in
	# RESPAWN_TIME, so its slot is not free (ENEMY-01: alive hit 7).
	var roster := 0
	for d in dummies:
		if d.alive or not d.is_boss:
			roster += 1
	if roster >= MAX_ENEMIES:
		return null
	return _add_enemy(archetype, pos, SPAWN_COOLDOWN)

func spawn_boss(pos: Vector3) -> Combat3DRemnantDummy:
	return spawn_enemy("boss", pos)

func candidates() -> Array:
	var out: Array = []
	for i in dummies.size():
		var d := dummies[i]
		out.append({"id": i, "pos": d.global_position,
				"hp_frac": d.hp_frac(), "alive": d.alive,
				"telegraphing": d.telegraphing, "node": d,
				"state": d.state, "boss": d.is_boss})
	return out

func active_telegraphs() -> int:
	var n := 0
	for t in _telegraphs:
		if t.active:
			n += 1
	return n

## Tokens in use; bruiser/boss windups cost 2 (07 Step 5).
func tokens_used() -> int:
	var n := 0
	for i in dummies.size():
		if _telegraphs[i].active:
			n += int(dummies[i].attack_params()["token_cost"])
	return n

## Deterministic step: enemy AI/status, telegraph cycle, tokens.
## (Player ticks in its own _physics_process live; tests tick it.)
func tick(delta: float) -> void:
	if delta <= 0.0 or not is_finite(delta):
		return
	build()
	_grant_left = maxf(_grant_left - delta, 0.0)
	for i in dummies.size():
		var d := dummies[i]
		d.tick(delta, player.global_position, player.hp > 0.0)
		if not d.alive:
			if _telegraphs[i].active:
				_telegraphs[i].cancel()
			_respawn_left[i] -= delta
			if _respawn_left[i] <= 0.0 and not d.is_boss:
				if alive_enemies() >= MAX_ENEMIES:
					_respawn_left[i] = 0.5 # cap is law; retry
				else:
					# Respawn at the home post with spawn grace,
					# never on the corpse beside the player.
					d.position = d.home_position
					d.revive() # boss stays dead; adds respawn
					_cooldowns[i] = SPAWN_COOLDOWN
			continue
		if _telegraphs[i].active:
			if d.state != Combat3DRemnantDummy.State.WINDUP:
				# Poise break / boss phase transition interrupted the
				# windup: cancel marker, free the token, punish window.
				_telegraphs[i].cancel()
				_cooldowns[i] = float(d.attack_params()["cooldown"])
				continue
			if _telegraphs[i].tick(delta):
				d.begin_active()
				var params := d.attack_params()
				if _telegraphs[i].contains(player.global_position):
					player.take_damage(float(params["damage"]))
				d.begin_recovery()
				_cooldowns[i] = float(params["cooldown"])
			continue
		_cooldowns[i] -= delta
		if _cooldowns[i] <= 0.0 and _grant_left <= 0.0 \
				and d.can_windup() and player.hp > 0.0:
			var params := d.attack_params()
			var dist := d.global_position.distance_to(
					player.global_position)
			if dist <= float(params["range"]) \
					and tokens_used() + int(params["token_cost"]) \
							<= MAX_TELEGRAPHS:
				# Circle marks where the player stands; lane strikes
				# from the enemy toward the player. Dash out either way.
				var dir := player.global_position - d.global_position
				dir.y = 0.0
				dir = dir.normalized() if dir.length() > 0.01 \
						else Vector3(0, 0, -1)
				var centre := player.global_position
				if String(params["shape"]) == "lane":
					centre = d.global_position \
							+ dir * float(params["radius"]) * 0.8
				_telegraphs[i].global_position = Vector3(
						centre.x, 0.03, centre.z)
				_telegraphs[i].start(float(params["radius"]),
						float(params["telegraph"]),
						String(params["shape"]), dir)
				d.begin_windup()
				_grant_left = GRANT_SPACING
	_separate()

## Enemies never stack into one capsule (61 readability): pairwise
## push-apart, n<=6 so O(n^2) is free.
func _separate() -> void:
	for i in dummies.size():
		if not dummies[i].alive:
			continue
		for j in range(i + 1, dummies.size()):
			if not dummies[j].alive:
				continue
			var apart := dummies[j].position - dummies[i].position
			apart.y = 0.0
			var min_dist := 1.4 if (dummies[i].is_boss \
					or dummies[j].is_boss) else 0.9
			if apart.length() >= min_dist:
				continue
			var push := apart.normalized() if apart.length() > 0.01 \
					else Vector3.RIGHT
			var gap := min_dist - apart.length()
			# A winding-up/active enemy is committed to its marker:
			# move only the other body (both committed: no push).
			var i_fixed := dummies[i].state in [
					Combat3DRemnantDummy.State.WINDUP,
					Combat3DRemnantDummy.State.ACTIVE]
			var j_fixed := dummies[j].state in [
					Combat3DRemnantDummy.State.WINDUP,
					Combat3DRemnantDummy.State.ACTIVE]
			if i_fixed and j_fixed:
				continue
			if i_fixed:
				dummies[j].position += push * gap
			elif j_fixed:
				dummies[i].position -= push * gap
			else:
				dummies[i].position -= push * gap * 0.5
				dummies[j].position += push * gap * 0.5
			for d in [dummies[i], dummies[j]]:
				if d.arena_clamp:
					d.position.x = clampf(d.position.x, -11.0, 11.0)
					d.position.z = clampf(d.position.z, -11.0, 11.0)

## Dual counter retaliation: nearest alive enemy in fan reach.
func _on_counter_triggered(damage: float) -> void:
	var best: Combat3DRemnantDummy = null
	var best_dist := 3.2
	for d in dummies:
		if not d.alive:
			continue
		var dist := d.global_position.distance_to(player.global_position)
		if dist <= best_dist:
			best_dist = dist
			best = d
	if best != null:
		best.take_hit(damage, 24.0)

func _on_dummy_died(i: int) -> void:
	_respawn_left[i] = RESPAWN_TIME

## Buffered attack/skill execute when legal (alive + off cooldown),
## target re-picked at execution (77 §1); presses during cooldown
## stay buffered for the 200 ms window, never eaten (COMBAT-01).
func consume_buffered(now_msec: int) -> void:
	if player == null or player.hp <= 0.0:
		return
	if player.attack_cooldown_left <= 0.0 \
			and player.buffer.consume(&"attack", now_msec):
		player.try_attack(candidates())
	var skill_actions := [&"skill_dawnbrand", &"skill_2", &"skill_3"]
	for slot in skill_actions.size():
		if not player.is_skill_unlocked(player.form, slot):
			player.buffer.consume(skill_actions[slot], now_msec)
		elif player.skill_cooldown_left(slot) <= 0.0 \
				and player.buffer.consume(skill_actions[slot], now_msec):
			player.try_skill(slot, candidates())

func _physics_process(delta: float) -> void:
	tick(delta)
	if player == null:
		return
	# Buffered actions execute when legal, target re-picked at
	# execution (77 §1); 200 ms window enforced by the buffer.
	consume_buffered(Time.get_ticks_msec())
