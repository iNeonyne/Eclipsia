class_name Combat3DRemnantDummy
extends Node3D
## Corrupted Remnant enemy: CAST8-01 EnemySpriteLayer 8-dir
## sprite body when the archetype's core8dir set validates,
## capsule + crystal dressing as the fallback body.
## AI states IDLE->CHASE->WINDUP(telegraph)->ACTIVE->RECOVERY, plus
## STAGGERED (poise break, 76 §5) and DEAD. Arena owns the attack
## token/telegraph budget (07 §2.4) and calls begin_windup(); this
## node owns movement, poise, status, boss phases (66/33, 07 Step 6).
## Archetype jobs from 61 §4.1; numbers are tuning proposals.

signal hurt(amount: float, hp_left: float)
signal died
signal state_changed(state: int)
signal poise_broken
signal phase_changed(phase: int) ## boss only: 2 at <=66%, 3 at <=33%

enum State { IDLE, CHASE, WINDUP, ACTIVE, RECOVERY, STAGGERED, DEAD,
		RETURN } ## RETURN appended: existing state ints unchanged

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const MAX_HP := 60.0 ## front-line default (legacy constant)
const BREAK_VULN_MULT := 1.3
const POST_BREAK_IMMUNITY := 4.0 ## no stun-lock loops (76 §5)
const PHASE_THRESHOLDS := [0.66, 0.33] ## locked (07 Step 1/6)
## Q-9 Signature (doc06): boss-only, sole band above heavy.
## Placeholder-readable form: once per phase-3 entry (retries if
## interrupted before recovery), ring with a genuinely safe centre,
## largest extent/area of any telegraph, 1.05 s windup, token cost
## 3 (alone under the <=3 cap), authored 1.2 s recovery. Unique
## shape/colour/timing; unique sound cue NOT claimed (no asset).
const SIGNATURE_TELEGRAPH := 1.05
const SIGNATURE_RADIUS := 3.8
const SIGNATURE_INNER_RATIO := 0.55
const SIGNATURE_RECOVERY := 1.2
const LOSE_MULT := 1.5 ## lose/home-leash range = aggro x this (17 §4
## hysteresis, tuning proposal): aggro < lose, no boundary flicker
const POISE_QUIET := 3.0 ## s without poise damage before gauge decays
const POISE_REGEN_FRAC := 0.25 ## of poise max per second (76 §5)

const ARCHETYPES := {
	"frontline": {"hp": 60.0, "speed": 2.6, "scale": 1.0,
			"aggro": 9.0, "preferred": 2.2, "range": 3.2,
			"telegraph": 0.65, "radius": 1.7, "damage": 14.0,
			"cooldown": 1.6, "poise": 40.0, "break_time": 2.5,
			"hyperarmor": false, "token_cost": 1,
			"color": Color(0.32, 0.18, 0.45)},
	"rusher": {"hp": 45.0, "speed": 4.2, "scale": 0.9,
			"aggro": 10.0, "preferred": 1.8, "range": 3.6,
			"telegraph": 0.5, "radius": 1.4, "damage": 12.0,
			"cooldown": 1.3, "poise": 30.0, "break_time": 2.0,
			"hyperarmor": false, "token_cost": 1,
			"color": Color(0.45, 0.2, 0.4)},
	"caster": {"hp": 50.0, "speed": 2.0, "scale": 0.95,
			"aggro": 11.0, "preferred": 5.5, "range": 7.0,
			"telegraph": 0.9, "radius": 2.0, "damage": 16.0,
			"cooldown": 2.2, "poise": 30.0, "break_time": 2.5,
			"hyperarmor": false, "token_cost": 1,
			"color": Color(0.25, 0.15, 0.55)},
	"bruiser": {"hp": 160.0, "speed": 1.7, "scale": 1.5,
			"aggro": 9.0, "preferred": 2.6, "range": 3.4,
			"telegraph": 0.85, "radius": 2.4, "damage": 24.0,
			"cooldown": 2.4, "poise": 120.0, "break_time": 3.5,
			"hyperarmor": true, "token_cost": 2,
			"color": Color(0.38, 0.12, 0.35)},
	"boss": {"hp": 600.0, "speed": 2.2, "scale": 1.9,
			"aggro": 14.0, "preferred": 3.0, "range": 4.2,
			"telegraph": 0.8, "radius": 2.2, "damage": 22.0,
			"cooldown": 2.0, "poise": 200.0, "break_time": 2.0,
			"hyperarmor": true, "token_cost": 2,
			"color": Color(0.3, 0.08, 0.42)},
}

var archetype: String = "frontline"
var max_hp: float = MAX_HP
var hp: float = MAX_HP
var alive: bool = true
var state: int = State.IDLE
var hurt_left: float = 0.0
var telegraphing: bool = false ## mirror of state == WINDUP
var poise_left: float = 40.0
var status := Combat3DStatus.new()
var is_boss: bool = false
var phase: int = 1
var signature_pending: bool = false ## Q-9: armed on phase-3 entry
var signature_active: bool = false ## Q-9: winding/striking now
var launched_left: float = 0.0
var arena_clamp := true ## main clears for authored region spawns
var sprite_id: String = "" ## per-spawn override ("" = archetype map)
var sprite_display_height_m: float = \
		EnemySpriteLayer.DEFAULT_DISPLAY_HEIGHT_M ## main passes its cell const
var sprite_status: String = "capsule_fallback:not_bound"
var use_sprite_visual := false ## seam: force the sprite bind
## path (sprite-contract tests / sprite restore); production
## spawns never set it, so CastVisualConfig decides.
## CAST8-03 damage tier mirror (layer is source of truth):
## generic 0 base, 1 <=50% HP, 2 <=25% HP; boss 1 <=66%,
## 2 <=33% (121 s4 phase enters, cycle7); status records
## art fallback honestly (no overlay art exists today).
var damage_tier: int = 0
var damage_status: String = "d0:base:idle"
var _sprite_layer: EnemySpriteLayer = null
var home_position := Vector3.ZERO ## spawn post; leash return/reset
var _state_left: float = 0.0 ## recovery/stagger/transition timer
var _break_immunity_left: float = 0.0
var _poise_quiet: float = 0.0
var _mesh: MeshInstance3D
var _mat: StandardMaterial3D
var _base_color := Color(0.32, 0.18, 0.45)
var _dressing: Node3D ## cycle8 crystal presentation (see _build)
var _hp_fill: MeshInstance3D
var _hp_bar: Node3D
# Camera-distance cull (30 m offset, SysPerfBudget truth).
const CULL_END := SysPerfBudget.ACTOR_END

func _ready() -> void:
	_build()

func _params() -> Dictionary:
	return ARCHETYPES[archetype]

## Set job before or after entering tree; resets to full HP.
func configure(p_archetype: String) -> void:
	if not ARCHETYPES.has(p_archetype):
		return
	archetype = p_archetype
	is_boss = archetype == "boss"
	home_position = position # configure is called at the spawn post
	_build()
	# Presentation is archetype-shaped; main builds before
	# configuring, so rebuild it for the real job.
	if _dressing != null:
		# free() not queue_free()+remove_child(): the removed subtree
		# is detached immediately either way, but a queued deletion
		# never flushes for off-tree/headless roots and leaks as
		# orphans (leak triage 2026-12-29: ~12 nodes per configure).
		_dressing.free()
		_dressing = null
		if _hp_bar != null:
			_hp_bar.free()
			_hp_bar = null
			_hp_fill = null
		_build_presentation()
	revive()

func _build() -> void:
	if _mesh != null:
		return
	var cap := CapsuleMesh.new()
	cap.radius = 0.38
	cap.height = 1.8
	_mat = StandardMaterial3D.new()
	_mat.albedo_color = _base_color
	cap.material = _mat
	_mesh = MeshInstance3D.new()
	_mesh.mesh = cap
	_mesh.position.y = 0.9
	RegionModels._apply_range(_mesh, 0.0, CULL_END)
	add_child(_mesh)
	_build_presentation()


## Cycle8 presentation on the existing capsule proto (no character
## model exists yet): corrupted-crystal back spikes, emissive chest
## core + eyes, ground corruption ring and an HP bar shown once
## damaged. Archetype silhouette differs (caster tall spikes + orb,
## rusher swept spikes, bruiser/boss shoulder spikes) so jobs read
## at iso distance (61). All culled at CULL_END; ~9 draws/enemy.
func _build_presentation() -> void:
	_dressing = Node3D.new()
	_dressing.name = "Presentation"
	add_child(_dressing)
	var crystal := StandardMaterial3D.new()
	crystal.albedo_color = Color(0.55, 0.30, 0.85)
	crystal.emission_enabled = true
	crystal.emission = Color(0.45, 0.18, 0.80)
	crystal.emission_energy_multiplier = 0.9
	crystal.roughness = 0.35
	var glow := StandardMaterial3D.new()
	glow.albedo_color = Color(0.85, 0.55, 1.0)
	glow.emission_enabled = true
	glow.emission = Color(0.70, 0.35, 1.0)
	glow.emission_energy_multiplier = 2.2
	glow.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	var tall := archetype in ["caster", "boss"]
	var spike_h := 0.95 if tall else 0.62
	var lean := 38.0 if archetype == "rusher" else 24.0
	for i in 3: # back spikes, centre tallest
		var cone := CylinderMesh.new()
		cone.top_radius = 0.0
		cone.bottom_radius = 0.11
		cone.height = spike_h * (1.0 - 0.22 * absf(i - 1))
		cone.radial_segments = 6
		cone.material = crystal
		var spike := MeshInstance3D.new()
		spike.name = "Spike_%d" % i
		spike.mesh = cone
		spike.position = Vector3((i - 1) * 0.24,
				1.45 - 0.14 * absf(i - 1), 0.30)
		spike.rotation_degrees = Vector3(lean, 0, (i - 1) * -18.0)
		spike.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		RegionModels._apply_range(spike, 0.0, CULL_END)
		_dressing.add_child(spike)
	if archetype in ["bruiser", "boss"]: # shoulder spikes
		for sx in [-1.0, 1.0]:
			var cone := CylinderMesh.new()
			cone.top_radius = 0.0
			cone.bottom_radius = 0.14
			cone.height = 0.7
			cone.radial_segments = 6
			cone.material = crystal
			var spike := MeshInstance3D.new()
			spike.name = "ShoulderSpike"
			spike.mesh = cone
			spike.position = Vector3(sx * 0.42, 1.42, 0.05)
			spike.rotation_degrees = Vector3(10.0, 0, sx * -42.0)
			spike.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			RegionModels._apply_range(spike, 0.0, CULL_END)
			_dressing.add_child(spike)
	var core := MeshInstance3D.new() # chest core (front = -Z)
	var core_mesh := SphereMesh.new()
	core_mesh.radius = 0.13
	core_mesh.height = 0.26
	core_mesh.radial_segments = 10
	core_mesh.rings = 6
	core_mesh.material = glow
	core.name = "Core"
	core.mesh = core_mesh
	core.position = Vector3(0, 1.12, -0.34)
	core.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	RegionModels._apply_range(core, 0.0, CULL_END)
	_dressing.add_child(core)
	for sx in [-1.0, 1.0]: # eyes
		var eye := MeshInstance3D.new()
		var eye_mesh := SphereMesh.new()
		eye_mesh.radius = 0.045
		eye_mesh.height = 0.09
		eye_mesh.radial_segments = 8
		eye_mesh.rings = 4
		eye_mesh.material = glow
		eye.name = "Eye"
		eye.mesh = eye_mesh
		eye.position = Vector3(sx * 0.13, 1.58, -0.34)
		eye.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		RegionModels._apply_range(eye, 0.0, CULL_END)
		_dressing.add_child(eye)
	if archetype == "caster": # floating orb reads "ranged" (61)
		var orb := MeshInstance3D.new()
		var orb_mesh := SphereMesh.new()
		orb_mesh.radius = 0.16
		orb_mesh.height = 0.32
		orb_mesh.radial_segments = 10
		orb_mesh.rings = 6
		orb_mesh.material = crystal
		orb.name = "CasterOrb"
		orb.mesh = orb_mesh
		orb.position = Vector3(0.55, 1.65, -0.2)
		orb.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		RegionModels._apply_range(orb, 0.0, CULL_END)
		_dressing.add_child(orb)
	var ring := MeshInstance3D.new() # ground corruption ring
	var ring_mesh := TorusMesh.new()
	ring_mesh.inner_radius = 0.52
	ring_mesh.outer_radius = 0.62
	ring_mesh.rings = 24
	ring_mesh.ring_segments = 6
	var ring_mat := StandardMaterial3D.new()
	ring_mat.albedo_color = Color(0.42, 0.20, 0.68, 0.75)
	ring_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	ring_mat.emission_enabled = true
	ring_mat.emission = Color(0.38, 0.14, 0.66)
	ring_mat.emission_energy_multiplier = 0.7
	ring_mesh.material = ring_mat
	ring.name = "CorruptionRing"
	ring.mesh = ring_mesh
	ring.position.y = 0.04
	ring.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	RegionModels._apply_range(ring, 0.0, CULL_END)
	_dressing.add_child(ring)
	_build_hp_bar()
	_bind_sprite()


## CAST8-01: bind the archetype's 8-dir sprite set; on success
## hide capsule + dressing (HP bar stays), on failure show
## them (fallback contract). Re-run on every presentation
## rebuild, so configure("boss") swaps the sprite too.
func _bind_sprite() -> void:
	# Only-3D placeholders (CastVisualConfig): capsule + crystal
	# dressing is the body; no sprite layer is created or loaded.
	if CastVisualConfig.USE_3D_PLACEHOLDERS \
			and not use_sprite_visual:
		sprite_status = "placeholder_3d"
		if _mesh != null:
			_mesh.visible = true
		if _dressing != null:
			_dressing.visible = true
		if _hp_bar != null:
			_hp_bar.position.y = 2.05
		return
	if _sprite_layer == null:
		_sprite_layer = EnemySpriteLayer.new()
		_sprite_layer.name = "EnemySpriteLayer"
		add_child(_sprite_layer)
	sprite_status = _sprite_layer.bind(archetype, sprite_id,
			sprite_display_height_m,
			float(_params()["scale"]), CULL_END)
	_sync_damage_tier() # rebind keeps current HP tier
	var bound := _sprite_layer.is_bound()
	if _mesh != null:
		_mesh.visible = not bound
	if _dressing != null:
		_dressing.visible = not bound
	if _hp_bar != null: # bar rides the sprite cell, not the capsule
		_hp_bar.position.y = (sprite_display_height_m + 0.2) \
				/ float(_params()["scale"]) if bound else 2.05
	_refresh_sprite()


func sprite_bound() -> bool:
	return _sprite_layer != null and _sprite_layer.is_bound()


## CAST8-03: push current HP fraction into the sprite layer's
## damage-tier selection (hysteresis inside the layer). Boss
## syncs through the 66/33 phase enters (121 s4); every other
## archetype stays generic 50/25.
func _sync_damage_tier() -> void:
	var visual := EnemySpriteLayer.visual_state(state,
			hurt_left > 0.0 and alive, false)
	if _sprite_layer == null:
		# Only-3D placeholders: no sprite layer, but tier/status are
		# gameplay state (boss phases, honest fallback) and must not
		# go stale at tier 0 (cycle3 baseline: 9 cast8 asserts).
		damage_tier = Hd2dDamageVariant.tier_for_boss(
				hp_frac(), damage_tier) if is_boss \
			else Hd2dDamageVariant.tier_for(hp_frac(), damage_tier)
		damage_status = Hd2dDamageVariant.status_for(
				visual, damage_tier, 0)
		return
	damage_tier = _sprite_layer.set_hp_fraction(
			hp_frac(), visual, is_boss)
	damage_status = _sprite_layer.damage_status


## Face a world-space ground direction and refresh the sprite
## sector/blob in the same tick (F2, qc-cast8-01): main owns
## authored-enemy facing and rotates AFTER tick(), so a bare
## rotation.y write would leave the sector a frame stale --
## and a stationary in-range enemy never rotated at all.
## Callers gate on can_windup(): windup/active/recovery sector
## stays frozen on the telegraph snapshot facing. A near-zero
## direction keeps the current facing (no atan2(0,0) snap).
func face_toward(to: Vector3) -> void:
	var flat := Vector3(to.x, 0.0, to.z)
	if flat.length() <= 0.01:
		return
	rotation.y = atan2(-flat.x, -flat.z)
	_refresh_sprite()


## Facing vector (front = -Z under rotation.y) + state drive
## for the sprite layer; delta > 0 samples ground movement.
func _refresh_sprite(delta: float = 0.0) -> void:
	if _sprite_layer == null:
		return
	var facing := Vector3(-sin(rotation.y), 0.0, -cos(rotation.y))
	_sprite_layer.update_visual(delta, state, facing,
			hurt_left > 0.0 and alive)


func _build_hp_bar() -> void:
	_hp_bar = Node3D.new()
	_hp_bar.name = "HpBar"
	_hp_bar.position.y = 2.05
	_hp_bar.visible = false # shown once damaged, hidden at full/dead
	add_child(_hp_bar)
	for spec: Array in [[0.92, Color(0.08, 0.06, 0.12, 0.8), 0.0],
			[0.86, Color(0.85, 0.25, 0.35), 0.01]]:
		var quad := MeshInstance3D.new()
		var q := QuadMesh.new()
		q.size = Vector2(float(spec[0]), 0.11)
		var m := StandardMaterial3D.new()
		m.albedo_color = spec[1]
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		m.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
		# CAST8-06: depth-tested (never through roofs/walls);
		# prompt band orders it above cast, fill one step over bg.
		m.no_depth_test = false
		m.render_priority = EnvFit.PRIORITY_PROMPT \
				+ (1 if float(spec[2]) > 0.0 else 0)
		q.material = m
		quad.mesh = q
		quad.position.z = float(spec[2])
		quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		RegionModels._apply_range(quad, 0.0, CULL_END)
		_hp_bar.add_child(quad)
		if float(spec[2]) > 0.0:
			_hp_fill = quad
	_refresh_hp_bar()


func _refresh_hp_bar() -> void:
	if _hp_bar == null:
		return
	var frac := hp_frac()
	_hp_bar.visible = alive and frac < 0.999
	if _hp_fill != null:
		_hp_fill.scale.x = maxf(frac, 0.001)
		_hp_fill.position.x = -0.43 * (1.0 - frac)

func hp_frac() -> float:
	return clampf(hp / max_hp, 0.0, 1.0)

func _set_state(next: int) -> void:
	if state == next:
		return
	state = next
	telegraphing = state == State.WINDUP
	_refresh_sprite()
	state_changed.emit(state)

## Attack data for arena telegraph; boss phases intensify inside the
## locked floors/caps (telegraph never below 0.45 s).
func attack_params() -> Dictionary:
	if is_boss and (signature_pending or signature_active):
		return {"telegraph": SIGNATURE_TELEGRAPH, "shape": "ring",
				"radius": SIGNATURE_RADIUS, "damage": 30.0,
				"cooldown": 2.6, "range": 5.0, "token_cost": 3,
				"recovery": SIGNATURE_RECOVERY, "signature": true,
				"inner_ratio": SIGNATURE_INNER_RATIO}
	var p := _params()
	var radius := float(p["radius"])
	var cooldown := float(p["cooldown"])
	var damage := float(p["damage"])
	var telegraph := float(p["telegraph"])
	# Shape variety (07 \u00a72.2): rusher dashes a lane; boss P1 slam
	# circle -> P2 sweep lane -> P3 bigger, faster slam circle.
	var shape := "lane" if archetype == "rusher" else "circle"
	if is_boss and phase == 2:
		shape = "lane"
		radius = 2.8
		telegraph = 0.7
		cooldown *= 0.8
	elif is_boss and phase == 3:
		radius = 3.0
		telegraph = 0.6
		cooldown *= 0.65
		damage *= 1.3
	return {"telegraph": maxf(telegraph, 0.45), "shape": shape,
			"radius": radius, "damage": damage, "cooldown": cooldown,
			"range": float(p["range"]),
			"token_cost": int(p["token_cost"]),
			"recovery": 0.8, "signature": false, "inner_ratio": 0.0}

func hyperarmor_active() -> bool:
	return bool(_params()["hyperarmor"]) \
			and state in [State.WINDUP, State.ACTIVE]

## RECOVERY is the punish window: it must not move-to-attack or
## re-windup (ENEMY-01; arena/main gate movement on this too).
func can_windup() -> bool:
	return alive and state in [State.IDLE, State.CHASE]

func begin_windup() -> void:
	if can_windup():
		if signature_pending:
			signature_pending = false
			signature_active = true
		# Failsafe: owner (arena/main) resolves at telegraph expiry;
		# if it never does, self-recover instead of sticking in
		# WINDUP/ACTIVE forever (can_windup would stay false).
		_state_left = float(attack_params()["telegraph"]) + 0.5
		_set_state(State.WINDUP)

func begin_active() -> void:
	if state == State.WINDUP:
		_set_state(State.ACTIVE)

func begin_recovery(p_recovery: float = -1.0) -> void:
	if state != State.ACTIVE:
		return
	# Punish window (07 §2.5); Signature authors 1.2 s (Q-9 sheet).
	_state_left = p_recovery if p_recovery > 0.0 \
			else float(attack_params().get("recovery", 0.8))
	signature_active = false
	_set_state(State.RECOVERY)

## Legacy plain damage. Returns true if the hit landed.
func take_damage(amount: float) -> bool:
	return bool(take_hit(amount)["landed"])

## Full hit: damage x exposed x break-vuln, poise, status buildup.
func take_hit(amount: float, poise_damage: float = 0.0,
		status_kind: int = -1, buildup: float = 0.0) -> Dictionary:
	var out := {"landed": false, "staggered": false, "died": false,
			"status_triggered": false, "dealt": 0.0}
	if not alive or amount <= 0.0 or not is_finite(amount):
		return out
	if not is_finite(poise_damage):
		poise_damage = 0.0
	if not is_finite(buildup):
		buildup = 0.0
	# Hyperarmor is judged at hit time: a phase-crossing hit cancels
	# the windup, but must not then also break poise (ENEMY-01).
	var armored := hyperarmor_active()
	_build()
	var dealt := amount * status.damage_taken_mult()
	if state == State.STAGGERED:
		dealt *= BREAK_VULN_MULT
	out["dealt"] = dealt
	out["landed"] = true
	if status_kind >= 0:
		out["status_triggered"] = status.apply(status_kind, buildup)
	_apply_hp_loss(dealt)
	out["died"] = not alive
	if alive and state in [State.IDLE, State.RETURN]:
		_set_state(State.CHASE) # damage aggros / re-aggros (17 §4)
	if alive and poise_damage > 0.0 and _break_immunity_left <= 0.0 \
			and state != State.STAGGERED and not armored:
		_poise_quiet = 0.0
		poise_left -= poise_damage
		if poise_left <= 0.0:
			_break_poise()
			out["staggered"] = true
	return out

func _apply_hp_loss(dealt: float) -> void:
	hp = maxf(hp - dealt, 0.0)
	hurt_left = 0.18
	if _mat != null:
		_mat.albedo_color = Color(1, 0.85, 0.85) # hurt flash
	hurt.emit(dealt, hp)
	_sync_damage_tier() # CAST8-03 tier before anim refresh
	_refresh_sprite()
	damage_status = _sprite_layer.damage_status \
			if _sprite_layer != null else damage_status
	_refresh_hp_bar()
	_check_boss_phase()
	if hp <= 0.0 and alive:
		alive = false
		_set_state(State.DEAD)
		if not sprite_bound(): # sprite death anim owns the corpse
			rotation_degrees.x = -82.0 # death fall (proto)
			position.y = 0.35
		if _mat != null:
			_mat.albedo_color = Color(0.16, 0.12, 0.2)
		_refresh_hp_bar() # hides bar on the corpse
		died.emit()

func _break_poise() -> void:
	poise_left = float(_params()["poise"])
	_state_left = float(_params()["break_time"])
	_break_immunity_left = _state_left + POST_BREAK_IMMUNITY
	_set_state(State.STAGGERED) # interrupts windup; arena frees token
	poise_broken.emit()

func _check_boss_phase() -> void:
	if not is_boss or hp <= 0.0:
		return
	while phase < 3 and hp_frac() <= float(PHASE_THRESHOLDS[phase - 1]):
		phase += 1
		if phase == 3:
			signature_pending = true # Q-9: next windup is Signature
		# Transition beat: respite, current telegraph cancelled by arena
		# via state leaving WINDUP. Hook = phase_changed signal.
		if state != State.STAGGERED: # poise break keeps its window
			_state_left = 0.8
			_set_state(State.RECOVERY)
		if _sprite_layer != null:
			# Recorded only: p2/p3 phase art is single-direction,
			# no swap faked (CAST8-01/03).
			_sprite_layer.set_phase(phase)
		phase_changed.emit(phase)

func apply_launch() -> void:
	if alive:
		launched_left = 0.7

## Pull/knockback. Hyperarmor (bruiser/boss windup/active) refuses
## displacement exactly as it refuses poise break, so a committed
## telegraph cannot be dragged off its marker. Returns moved.
func apply_displacement(dir: Vector3, dist: float) -> bool:
	if not alive or hyperarmor_active():
		return false
	var flat := Vector3(dir.x, 0, dir.z)
	if flat.length() < 0.01:
		return false
	position += flat.normalized() * dist
	if arena_clamp:
		position.x = clampf(position.x, -11.0, 11.0)
		position.z = clampf(position.z, -11.0, 11.0)
	return true

func revive() -> void:
	_build()
	var p := _params()
	max_hp = float(p["hp"])
	hp = max_hp
	alive = true
	phase = 1
	signature_pending = false
	signature_active = false
	poise_left = float(p["poise"])
	status.clear()
	status.threshold_mult = 2.0 if is_boss else (1.5
			if archetype == "bruiser" else 1.0)
	hurt_left = 0.0
	launched_left = 0.0
	_state_left = 0.0
	_break_immunity_left = 0.0
	_poise_quiet = 0.0
	rotation = Vector3.ZERO
	position.y = 0.0
	_base_color = p["color"]
	var s := float(p["scale"])
	scale = Vector3(s, s, s)
	if _mat != null:
		_mat.albedo_color = _base_color
	_set_state(State.IDLE)
	telegraphing = false
	if _sprite_layer != null:
		_sprite_layer.set_phase(1)
	_sync_damage_tier() # full HP: back to tier 0
	_refresh_sprite()
	_refresh_hp_bar()

## Advance AI/status/timers. player_pos only used when has_target.
func tick(delta: float, player_pos: Vector3 = Vector3.ZERO,
		has_target: bool = false) -> void:
	if delta <= 0.0 or not is_finite(delta):
		return
	_build()
	if hurt_left > 0.0:
		hurt_left -= delta
		if hurt_left <= 0.0 and alive and _mat != null:
			_mat.albedo_color = _base_color
	_break_immunity_left = maxf(_break_immunity_left - delta, 0.0)
	if alive and state != State.STAGGERED:
		_poise_quiet += delta
		if _poise_quiet > POISE_QUIET and _break_immunity_left <= 0.0:
			poise_left = minf(float(_params()["poise"]), poise_left
					+ float(_params()["poise"]) * POISE_REGEN_FRAC
					* delta)
	if launched_left > 0.0:
		launched_left = maxf(launched_left - delta, 0.0)
		if _mesh != null:
			_mesh.position.y = 0.9 + sin((0.7 - launched_left)
					/ 0.7 * PI) * 1.1
	elif _mesh != null:
		_mesh.position.y = 0.9
	if not alive:
		_refresh_sprite(delta)
		return
	var dot := status.tick(delta)
	if dot > 0.0:
		_apply_hp_loss(dot) # DoT: no poise, can kill, phase-checks
		if not alive:
			return
	match state:
		State.IDLE:
			if has_target and _flat_dist(player_pos) \
					<= float(_params()["aggro"]):
				_set_state(State.CHASE)
		State.CHASE:
			if not has_target:
				# Player dead, or main-driven (it owns authored
				# leash movement): deaggro, do not self-return.
				_set_state(State.IDLE)
			elif _leash_broken(player_pos):
				_set_state(State.RETURN)
				_move_home(delta)
			else:
				_move_toward(player_pos, delta)
		State.RETURN:
			_move_home(delta) # ignores target until home (17 §4)
		State.WINDUP, State.ACTIVE:
			_state_left -= delta # failsafe only; owner resolves first
			if _state_left <= 0.0:
				_state_left = 0.8
				_set_state(State.RECOVERY)
		State.RECOVERY, State.STAGGERED:
			_state_left -= delta
			if _state_left <= 0.0:
				if not has_target:
					_set_state(State.IDLE)
				elif _leash_broken(player_pos):
					_set_state(State.RETURN)
				else:
					_set_state(State.CHASE)
		_:
			pass # WINDUP/ACTIVE timed by arena telegraph
	_refresh_sprite(delta)

func _flat_dist(to: Vector3) -> float:
	return Vector2(global_position.x - to.x,
			global_position.z - to.z).length()

func _leash_broken(player_pos: Vector3) -> bool:
	var lose := float(_params()["aggro"]) * LOSE_MULT
	return _flat_dist(player_pos) > lose \
			or _flat_dist(home_position) > lose

## Walk home and reset (HP/poise/phase/status) on arrival, the
## encounter-reset contract (17 §8.4); damage re-aggros en route.
func _move_home(delta: float) -> void:
	var to := home_position - global_position
	to.y = 0.0
	var step := float(_params()["speed"]) * 1.4 * delta
	if to.length() <= maxf(0.4, step):
		position = Vector3(home_position.x, 0.0, home_position.z)
		revive()
		return
	rotation.y = atan2(-to.x, -to.z)
	position += to.normalized() * step
	if arena_clamp:
		position.x = clampf(position.x, -11.0, 11.0)
		position.z = clampf(position.z, -11.0, 11.0)

func _move_toward(player_pos: Vector3, delta: float) -> void:
	var to := player_pos - global_position
	to.y = 0.0
	var dist := to.length()
	if dist < 0.01:
		return
	rotation.y = atan2(-to.x, -to.z)
	var preferred := float(_params()["preferred"])
	var speed := float(_params()["speed"]) * status.move_speed_mult()
	if dist > preferred + 0.1:
		position += to / dist * speed * delta
	elif archetype == "caster" and dist < preferred - 0.8:
		position -= to / dist * speed * delta # kiter keeps its ground
	if arena_clamp:
		position.x = clampf(position.x, -11.0, 11.0)
		position.z = clampf(position.z, -11.0, 11.0)
