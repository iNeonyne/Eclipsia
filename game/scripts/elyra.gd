class_name Elyra
extends CharacterBody2D
## Elyra — player hero. 60 Hz physics simulation, engine physics
## interpolation, 120 FPS render target (project.godot).
##
## Maker A scope: movement (16-dir facing + 16-dir atlas, 8-dir dash),
## camera follow (CameraRig: deadzone/lookahead/clamp), 200 ms timestamped
## input buffer, dash i-frames, and shard forms via ShardForms
## (scripts/shard_forms.gd — canon §27 kits, §32 shard identity law).
##
## Public API kept compatible with Main/Hud/TouchControls/Autotest:
## signals attack_performed/skill_performed/interact_requested/
## health_changed/died; hp, facing, facing_index, *_cooldown_left,
## iframe_left, is_dashing, bounds, touch_move, debug move override,
## buffer_action(), set_facing(), take_damage(), heal_full(), respawn(),
## cooldown_fraction().
##
## STATUS: candidate. Gate 1A real = Dual Blades + Dawnbrand Arc.
## Forms run through CombatKit (extends ShardForms): Sword/Scythe/
## ultimate behaviours are real logic, unlock-gated to their canon
## chapters (Ch.2/Ch.4/Ch.8), not reachable in Chapter 1 play. Dash art is PROCEDURAL candidate (lean/stretch +
## afterimages over the 16-dir atlas): the Q4 dash sheet candidate
## (~/workspace/studio-prep/cycle3-cast/q4-dash/) was NOT imported — it is
## candidate-only pending independent QC, its own README flags weak dash
## readability (transform-derived walk strides) and 48 MiB uncompressed
## residency for one action, which this slice should not pay before QC.

signal attack_performed(origin: Vector2, facing: Vector2, radius: float, arc_degrees: float, damage: float)
signal skill_performed(origin: Vector2, facing: Vector2, radius: float, arc_degrees: float, damage: float)
signal interact_requested
signal health_changed(current: float, maximum: float)
signal died
signal form_changed(form: int)
signal switch_denied(reason: String)
signal repair_energy_changed(energy: float, maximum: float)
signal repaired(hp_restored: float, integrity_restored: float)
signal clean_dodge

const CombatKitScene := preload("res://scripts/combat/combat_kit.gd")
const CameraRigScene := preload("res://scripts/camera_rig.gd")

const MAX_HP := 100.0
const MOVE_SPEED := 235.0
const ACCELERATION := 2600.0
const FRICTION := 3000.0
const ATTACK_RADIUS := 92.0 ## Dual Blades basic (ShardForms is source).
const ATTACK_ARC_DEGREES := 100.0
const ATTACK_DAMAGE := 12.0 ## Dual basic hit 1: 60% of 20 AP.
const ATTACK_COOLDOWN := 0.23 ## Dual basic step time (4 hits / 0.92 s).
const SKILL_RADIUS := 158.0 ## Dawnbrand Arc.
const SKILL_ARC_DEGREES := 150.0
const SKILL_DAMAGE := 44.0 ## Dawnbrand total: 2 hits x 110% of 20 AP.
const SKILL_COOLDOWN := 5.0
const DASH_SPEED := 640.0
const DASH_TIME := 0.16
const DASH_IFRAMES := 0.28
const DASH_COOLDOWN := 1.2
## 200 ms input buffer (canon §27, Neonyne 2026-12-26): timestamped on
## press, consumed on 60 Hz simulation ticks, kept alive through hitstop.
const BUFFER_SECONDS := 0.200
const BUFFER_FRAMES := 12 ## 12 physics frames at 60 Hz = 200 ms.
## Repair energy (canon §3.3): dedicated pool, separate from HP,
## crystal integrity, ultimate gauge and cooldowns. Earned from kills
## and clean dodges; converter: spend 25 -> +18% max HP and +40
## crystal integrity (canon tuning data). Hold-to-repair input/HUD
## wiring is the integrator's; try_repair_convert() is the rule.
const REPAIR_ENERGY_MAX := 100.0
const REPAIR_COST := 25.0
const REPAIR_HEAL_FRACTION := 0.18
const REPAIR_INTEGRITY_GAIN := 40.0
const CRYSTAL_INTEGRITY_MAX := 100.0
const ULT_INTEGRITY_COST := 20.0 ## Body damage left by ultimate (§3.4).
const REPAIR_GAIN_KILL := 12.0 ## Tuning data, not canon-fixed.
const REPAIR_GAIN_BOSS_KILL := 40.0
const REPAIR_GAIN_CLEAN_DODGE := 6.0
const DIRECTIONS := 16
const ATLAS_PATH := "res://assets/characters/elyra_atlas_16dir.png"
const ATLAS_CELL := Vector2(96.0, 128.0) ## 16 rows x 5 cols.
const ATLAS_FOOT := Vector2(48.0, 116.0) ## Foot pivot inside a cell.
const SPRITE_CANDIDATES: Array[String] = [
	"res://assets/characters/elyra_front_idle.png",
	"res://assets/elyra.png",
	"res://assets/characters/elyra.png",
	"res://assets/hero.png",
]
const BUFFERED_ACTIONS: Array[StringName] = [
	&"attack", &"dash", &"skill_dawnbrand", &"skill_2", &"skill_3",
	&"form_switch", &"ultimate", &"interact",
]

var hp := MAX_HP
var repair_energy := 0.0
var crystal_integrity := CRYSTAL_INTEGRITY_MAX
## Forgeheart Aegis shield lives in CombatKit (absorb + burst on
## break/expiry); this proxy keeps the old public read/write truthful.
var shield_hp: float:
	get:
		return forms.shield_hp
	set(value):
		forms.shield_hp = maxf(0.0, value)
var facing := Vector2.RIGHT ## Screen-space facing (unit vector).
var facing_index := 0 ## 0..15, clockwise from east.
var dash_cooldown_left := 0.0
var iframe_left := 0.0
var is_dashing := false
var bounds := Rect2(70.0, 190.0, 1140.0, 470.0) ## Set by Main.
var touch_move := Vector2.ZERO ## Fed by TouchControls via Main.
var debug_move_override := Vector2.ZERO ## Autotest hook.
var use_debug_move_override := false
## Soft auto-aim candidates (integrator wires enemies here; empty = off).
## On attack/skill, facing snaps to the nearest candidate inside a cone.
var aim_candidates: Array[Node2D] = []
## Camera world rect; empty = auto (current viewport, single-screen slice).
var camera_world_bounds := Rect2()
var camera_enabled := true
## Integrator: Main currently ships its own FollowCamera. Elyra's rig only
## auto-activates when no other Camera2D is current (standalone Elyra), so
## the two never fight; set force_camera_rig to prefer this rig instead
## (and remove Main's camera). Pick ONE camera at integration.
var force_camera_rig := false

var forms: CombatKit = CombatKitScene.new()
## Sibling CorruptedRemnants auto-register as combat targets (soft
## auto-aim, mark/pull/burn roster, kill/clean-dodge repair gains) so
## Main needs no extra wiring; register_combat_target() stays public
## for explicit integrator use. Set false to opt out (QA scenes).
var auto_register_sibling_enemies := true
var camera_rig: CameraRig = null

## Legacy cooldown views, proxied to ShardForms so HUD/autotest reads and
## writes stay truthful (autotest zeroes these to force readiness).
var attack_cooldown_left: float:
	get:
		return forms.basic_cooldown
	set(value):
		forms.basic_cooldown = maxf(0.0, value)
var skill_cooldown_left: float:
	get:
		return forms.skill_cooldown_left(forms.current_form, 0)
	set(value):
		forms.set_skill_cooldown(forms.current_form, 0, value)

var _dash_left := 0.0
var _dash_direction := Vector2.RIGHT
var _attack_visual_left := 0.0
var _skill_visual_left := 0.0
var _hurt_flash_left := 0.0
var _hitstop_left := 0.0
var _buffered: Dictionary = {} ## action -> {expiry_frame, pressed_msec}
var _walk_phase := 0.0
var _atlas: Texture2D = null
var _sprite: Texture2D = null
var _dash_ghosts: Array[Dictionary] = [] ## {pos, row, col, life}


func _ready() -> void:
	y_sort_enabled = true
	var shape := CollisionShape2D.new()
	var circle := CircleShape2D.new()
	circle.radius = 14.0
	shape.shape = circle
	shape.position = Vector2(0.0, -6.0)
	add_child(shape)
	if ResourceLoader.exists(ATLAS_PATH):
		_atlas = load(ATLAS_PATH) as Texture2D
	for path: String in SPRITE_CANDIDATES:
		if ResourceLoader.exists(path):
			_sprite = load(path) as Texture2D
			break
	add_child(forms)
	forms.facing = facing
	forms.owner_max_hp = MAX_HP
	forms.strike_requested.connect(_on_forms_strike)
	forms.skill_used.connect(_on_forms_skill_used)
	forms.movement_requested.connect(_on_forms_movement)
	if auto_register_sibling_enemies:
		call_deferred("_scan_for_combat_targets")
	forms.form_changed.connect(func(form: int) -> void: form_changed.emit(form))
	forms.switch_denied.connect(func(reason: String) -> void: switch_denied.emit(reason))
	if camera_enabled:
		call_deferred("_setup_camera_rig")


func _setup_camera_rig() -> void:
	if camera_rig != null or not is_inside_tree():
		return
	if not force_camera_rig and get_viewport().get_camera_2d() != null:
		return ## Another camera (Main's FollowCamera) owns the view.
	camera_rig = CameraRigScene.new()
	camera_rig.target = self
	camera_rig.world_bounds = camera_world_bounds if camera_world_bounds.size != Vector2.ZERO \
		else Rect2(Vector2.ZERO, get_viewport_rect().size)
	add_child(camera_rig)


## Queue an action (keyboard, touch button, or autotest) into the 200 ms
## input buffer. Timestamped; expiry is in physics frames, extended by
## any active hitstop so presses during hitstop are not eaten.
func buffer_action(action: StringName) -> void:
	var hitstop_frames := int(ceil(_hitstop_left * 60.0))
	_buffered[action] = {
		"expiry_frame": Engine.get_physics_frames() + BUFFER_FRAMES + hitstop_frames,
		"pressed_msec": Time.get_ticks_msec(),
	}


## Drop every buffered press (integrator: dialogue open/close, so the
## tap/key that advances or ends dialogue cannot also fire interact).
func clear_input_buffer() -> void:
	_buffered.clear()


## Freeze simulation briefly (combat juice). Buffering still works.
func apply_hitstop(seconds: float) -> void:
	_hitstop_left = maxf(_hitstop_left, seconds)


func _physics_process(delta: float) -> void:
	for action: StringName in BUFFERED_ACTIONS:
		if InputMap.has_action(action) and Input.is_action_just_pressed(action):
			buffer_action(action)
	if _hitstop_left > 0.0:
		_hitstop_left = maxf(0.0, _hitstop_left - delta)
		return ## World frozen; buffered presses survive (expiry extended).
	dash_cooldown_left = maxf(0.0, dash_cooldown_left - delta)
	iframe_left = maxf(0.0, iframe_left - delta)
	_hurt_flash_left = maxf(0.0, _hurt_flash_left - delta)
	forms.facing = facing
	forms.tick(delta)

	var move_input := _read_move_input()
	if move_input.length() > 0.05 and not is_dashing:
		set_facing(move_input.normalized())

	_consume_buffer(move_input)

	if is_dashing:
		_dash_left -= delta
		velocity = _dash_direction * DASH_SPEED
		_spawn_dash_ghost()
		if _dash_left <= 0.0:
			is_dashing = false
			velocity = move_input * MOVE_SPEED
	else:
		var target_velocity := move_input * MOVE_SPEED
		var rate := ACCELERATION if move_input.length() > 0.05 else FRICTION
		velocity = velocity.move_toward(target_velocity, rate * delta)

	move_and_slide()
	# Keep Elyra inside the battlefield slice regardless of collision setup.
	position = position.clamp(bounds.position, bounds.position + bounds.size)
	if velocity.length() > 10.0:
		_walk_phase += delta * 10.0
	# Camera world follows the viewport while the slice is single-screen;
	# a larger authored world sets camera_world_bounds explicitly.
	if camera_rig != null and camera_world_bounds.size == Vector2.ZERO:
		camera_rig.world_bounds = Rect2(Vector2.ZERO, get_viewport_rect().size)


func _process(delta: float) -> void:
	_attack_visual_left = maxf(0.0, _attack_visual_left - delta)
	_skill_visual_left = maxf(0.0, _skill_visual_left - delta)
	for ghost: Dictionary in _dash_ghosts:
		ghost["life"] = float(ghost["life"]) - delta
	_dash_ghosts = _dash_ghosts.filter(
		func(g: Dictionary) -> bool: return float(g["life"]) > 0.0)
	queue_redraw()


func _read_move_input() -> Vector2:
	if use_debug_move_override:
		return debug_move_override.limit_length(1.0)
	var keyboard := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	var raw := keyboard if keyboard.length() > 0.05 else touch_move
	if raw.length() < 0.08:
		return Vector2.ZERO
	# Dimetric transform: screen input walks along the diamond tile axes, so
	# "up" travels up-left/up-right along the ground plane, not straight up.
	var iso := Vector2(raw.x - raw.y, (raw.x + raw.y) * 0.5)
	return iso.normalized() * minf(raw.length(), 1.0)


func set_facing(direction: Vector2) -> void:
	if direction.length() < 0.01:
		return
	var step := TAU / float(DIRECTIONS)
	facing_index = int(round(direction.angle() / step)) % DIRECTIONS
	if facing_index < 0:
		facing_index += DIRECTIONS
	facing = Vector2.from_angle(float(facing_index) * step)
	forms.facing = facing


## Atlas row for the current facing. Atlas rows run counter-clockwise from
## east (0 E, 4 N, 8 W, 12 S); facing_index runs clockwise (screen space),
## so row = (-facing_index) mod 16. Snapping to every other row gives the
## 8-direction read used while dashing.
func atlas_row(eight_direction: bool = false) -> int:
	var index := facing_index
	if eight_direction:
		index = int(round(float(index) / 2.0)) * 2 % DIRECTIONS
	return (DIRECTIONS - index) % DIRECTIONS


func _consume_buffer(move_input: Vector2) -> void:
	var now := Engine.get_physics_frames()
	# Priority: dash > form > ultimate > skills > basic > interact, so a
	# buffered dodge is never eaten by a buffered attack.
	for action: StringName in [&"dash", &"form_switch", &"ultimate",
			&"skill_dawnbrand", &"skill_2", &"skill_3", &"attack", &"interact"]:
		if not _buffered.has(action):
			continue
		if now > int(_buffered[action]["expiry_frame"]):
			_buffered.erase(action)
			continue
		var consumed := false
		match action:
			&"dash":
				if dash_cooldown_left <= 0.0 and not is_dashing:
					_perform_dash(move_input)
					consumed = true
			&"form_switch":
				consumed = forms.try_switch()
				if not consumed and forms.switch_cooldown_left > 0.0:
					pass ## Keep buffered: a press just before CD end fires.
				elif not consumed:
					consumed = true ## Denied (locked/ult): do not retry.
			&"ultimate":
				consumed = _perform_ultimate()
			&"skill_dawnbrand":
				consumed = _perform_skill(0)
			&"skill_2":
				consumed = _perform_skill(1)
			&"skill_3":
				consumed = _perform_skill(2)
			&"attack":
				consumed = _perform_attack()
			&"interact":
				interact_requested.emit()
				consumed = true
		if consumed:
			_buffered.erase(action)


func _soft_aim(radius: float) -> void:
	var best: Node2D = null
	var best_distance := radius + 48.0
	for candidate: Node2D in aim_candidates:
		if not is_instance_valid(candidate):
			continue
		if candidate.get("hp") != null and float(candidate.get("hp")) <= 0.0:
			continue ## Dead enemies never attract aim.
		var to_candidate := candidate.global_position - global_position
		var distance := to_candidate.length()
		if distance < 24.0 or distance > best_distance:
			continue
		if absf(facing.angle_to(to_candidate.normalized())) > deg_to_rad(65.0):
			continue
		best = candidate
		best_distance = distance
	if best != null:
		set_facing((best.global_position - global_position).normalized())


func _perform_attack() -> bool:
	if is_dashing:
		return false
	_soft_aim(ATTACK_RADIUS)
	return forms.try_basic()


func _perform_skill(slot: int) -> bool:
	if is_dashing:
		return false
	_soft_aim(SKILL_RADIUS)
	return forms.try_skill(slot)


func _perform_ultimate() -> bool:
	if is_dashing:
		return false
	var self_damage := forms.try_ultimate(MAX_HP, hp)
	if self_damage < 0.0:
		return true ## Cannot fire (locked/gauge): consume, do not retry.
	# Self-damage floor: never below 1 HP, never lethal (§3.4/§27).
	if hp > 1.0:
		hp = maxf(1.0, hp - self_damage)
		_hurt_flash_left = 0.25
		health_changed.emit(hp, MAX_HP)
	# Visible body/crystal damage remains after the ultimate (§3.4);
	# repair energy is how it is fixed. Integrity itself never kills.
	crystal_integrity = maxf(0.0, crystal_integrity - ULT_INTEGRITY_COST)
	return true


func _on_forms_strike(is_skill: bool, radius: float, arc_degrees: float,
		damage: float, _skill_id: StringName) -> void:
	if is_skill:
		_skill_visual_left = 0.38
		skill_performed.emit(global_position, facing, radius, arc_degrees, damage)
	else:
		_attack_visual_left = 0.22
		attack_performed.emit(global_position, facing, radius, arc_degrees, damage)


func _on_forms_skill_used(_form: int, _slot: int, _skill_id: StringName) -> void:
	pass ## Shield/mark/pull/burn are CombatKit-internal now (§27.3).


## Twinfall Cross dash-through etc.: displacement with NO i-frames
## unless the kit explicitly grants them (Twinfall never does).
func _on_forms_movement(displacement: Vector2, grants_iframes: bool) -> void:
	position = (position + displacement).clamp(
		bounds.position, bounds.position + bounds.size)
	if grants_iframes:
		iframe_left = maxf(iframe_left, DASH_IFRAMES)
	reset_physics_interpolation()


## Element of the last strike emission, for enemy weakness/resistance
## (integrator: e.take_damage(damage, elyra.last_strike_element())).
func last_strike_element() -> StringName:
	return forms.last_strike_element


# --- Combat targets / repair energy -----------------------------------

func register_combat_target(target: Node2D) -> void:
	if target == null or target == self:
		return
	if target not in aim_candidates:
		aim_candidates.append(target)
	forms.register_target(target)
	if target.has_signal("died") and not target.died.is_connected(
			_on_combat_target_died):
		target.died.connect(_on_combat_target_died.bind(target))
	if target.has_signal("strike_evaded") and not target.strike_evaded.is_connected(
			_on_clean_dodge):
		target.strike_evaded.connect(_on_clean_dodge)


func unregister_combat_target(target: Node2D) -> void:
	aim_candidates.erase(target)
	forms.unregister_target(target)


func _scan_for_combat_targets() -> void:
	var parent := get_parent()
	if parent == null:
		return
	for sibling: Node in parent.get_children():
		if sibling is CorruptedRemnant:
			register_combat_target(sibling)
	if not parent.child_entered_tree.is_connected(_on_sibling_entered):
		parent.child_entered_tree.connect(_on_sibling_entered)


func _on_sibling_entered(node: Node) -> void:
	if auto_register_sibling_enemies and node is CorruptedRemnant:
		register_combat_target(node)


func _on_combat_target_died(target: Node2D) -> void:
	forms.notify_target_died(target) ## Pale Harvest mark explosion.
	gain_repair_energy(REPAIR_GAIN_BOSS_KILL
		if bool(target.get("is_boss")) else REPAIR_GAIN_KILL)
	# Node stays registered: Main revives the same remnant on respawn.


func _on_clean_dodge() -> void:
	gain_repair_energy(REPAIR_GAIN_CLEAN_DODGE)
	clean_dodge.emit()


func gain_repair_energy(amount: float) -> void:
	var before := repair_energy
	repair_energy = clampf(repair_energy + amount, 0.0, REPAIR_ENERGY_MAX)
	if repair_energy != before:
		repair_energy_changed.emit(repair_energy, REPAIR_ENERGY_MAX)


## Repair converter (canon §3.3): spend 25 repair energy to restore
## 18% max HP and 40 crystal integrity, between sanctuaries. Refuses
## (spending nothing) when energy is short or both pools are full.
func try_repair_convert() -> bool:
	if hp <= 0.0 or repair_energy < REPAIR_COST:
		return false
	if hp >= MAX_HP and crystal_integrity >= CRYSTAL_INTEGRITY_MAX:
		return false
	repair_energy -= REPAIR_COST
	repair_energy_changed.emit(repair_energy, REPAIR_ENERGY_MAX)
	var hp_before := hp
	var integrity_before := crystal_integrity
	hp = minf(MAX_HP, hp + MAX_HP * REPAIR_HEAL_FRACTION)
	crystal_integrity = minf(CRYSTAL_INTEGRITY_MAX,
		crystal_integrity + REPAIR_INTEGRITY_GAIN)
	health_changed.emit(hp, MAX_HP)
	repaired.emit(hp - hp_before, crystal_integrity - integrity_before)
	return true


func _perform_dash(move_input: Vector2) -> void:
	is_dashing = true
	_dash_left = DASH_TIME
	_dash_direction = move_input.normalized() if move_input.length() > 0.05 else facing
	set_facing(_dash_direction)
	iframe_left = maxf(iframe_left, DASH_IFRAMES)
	dash_cooldown_left = DASH_COOLDOWN
	forms.cancel_basic_recovery()


## Returns true if damage was actually taken (false during i-frames / dead).
## Morphing grants NO i-frames (§27.1) — only dash does.
func take_damage(amount: float) -> bool:
	if hp <= 0.0 or iframe_left > 0.0:
		return false
	# CombatKit shield absorbs first; breaking it fires the burst.
	var remaining := forms.absorb_damage(amount)
	if remaining > 0.0:
		hp = maxf(0.0, hp - remaining)
	_hurt_flash_left = 0.25
	health_changed.emit(hp, MAX_HP)
	if hp <= 0.0:
		died.emit()
	return true


func heal_full() -> void:
	## Sanctuary rest fully heals AND repairs (canon §3.3).
	hp = MAX_HP
	crystal_integrity = CRYSTAL_INTEGRITY_MAX
	health_changed.emit(hp, MAX_HP)


func respawn(at: Vector2) -> void:
	position = at
	velocity = Vector2.ZERO
	is_dashing = false
	iframe_left = 1.0
	forms.reset_for_respawn()
	_buffered.clear()
	heal_full()
	reset_physics_interpolation()
	if camera_rig != null:
		camera_rig.snap_to_target()


func cooldown_fraction(action: StringName) -> float:
	match action:
		&"attack":
			return 1.0 - attack_cooldown_left / ATTACK_COOLDOWN
		&"dash":
			return 1.0 - dash_cooldown_left / DASH_COOLDOWN
		&"skill_dawnbrand":
			# Locked until sanctuary resonance: never reads as ready.
			if not forms.is_dawnbrand_unlocked():
				return 0.0
			return 1.0 - skill_cooldown_left / SKILL_COOLDOWN
		&"skill_2":
			if not forms.is_skill_unlocked(forms.current_form, 1):
				return 0.0
			var skill2: Dictionary = forms.form_data()["skills"][1]
			return 1.0 - forms.skill_cooldown_left(forms.current_form, 1) / float(skill2["cooldown"])
		&"skill_3":
			if not forms.is_skill_unlocked(forms.current_form, 2):
				return 0.0
			var skill3: Dictionary = forms.form_data()["skills"][2]
			return 1.0 - forms.skill_cooldown_left(forms.current_form, 2) / float(skill3["cooldown"])
		&"form_switch":
			return 1.0 - forms.switch_cooldown_left / ShardForms.SWITCH_COOLDOWN
		&"ultimate":
			return forms.ult_gauge / ShardForms.ULT_GAUGE_MAX
	return 1.0


# ---------------------------------------------------------------------------
# Drawing. Body = 16-dir atlas (idle/walk/attack columns); dash = procedural
# candidate lean/stretch + afterimages (see header). Shards are drawn by
# ShardForms as a separate white layer (§26/§32) — never baked in, never
# purple/red.
# ---------------------------------------------------------------------------

func _draw() -> void:
	if _skill_visual_left > 0.0:
		_draw_arc_sector(SKILL_RADIUS, SKILL_ARC_DEGREES,
			Color(1.0, 0.85, 0.45, 0.35 * _skill_visual_left / 0.38))
	if _attack_visual_left > 0.0:
		_draw_arc_sector(ATTACK_RADIUS, ATTACK_ARC_DEGREES,
			Color(1.0, 0.95, 0.8, 0.4 * _attack_visual_left / 0.22))
	_draw_ellipse(Vector2(0.0, 2.0), 20.0, 8.0, Color(0.0, 0.0, 0.0, 0.35))
	for ghost: Dictionary in _dash_ghosts:
		_draw_body(ghost["pos"] - global_position, int(ghost["row"]), int(ghost["col"]),
			Color(1.0, 1.0, 1.0, 0.35 * float(ghost["life"]) / 0.22), 1.0)
	var tint := Color(1.6, 0.6, 0.6) if _hurt_flash_left > 0.0 else Color.WHITE
	if iframe_left > 0.0 and not is_dashing and int(Time.get_ticks_msec() / 90) % 2 == 0:
		tint.a = 0.55
	# Procedural dash candidate: stretch along dash direction, squash across.
	var stretch := 1.18 if is_dashing else 1.0
	_draw_body(Vector2.ZERO, atlas_row(is_dashing), _current_frame_column(), tint, stretch)
	if iframe_left > 0.0 and is_dashing:
		draw_arc(Vector2(0.0, -36.0), 34.0, 0.0, TAU, 32,
			Color(1.0, 0.9, 0.55, 0.45), 2.0)
	if shield_hp > 0.0:
		draw_arc(Vector2(0.0, -38.0), 44.0, 0.0, TAU, 40,
			Color(1.0, 0.65, 0.3, 0.55), 2.5)


func _current_frame_column() -> int:
	if _attack_visual_left > 0.0 or _skill_visual_left > 0.0:
		return 4 ## Attack pose.
	if is_dashing:
		return 2 ## Mid-stride, stretched procedurally.
	if velocity.length() > 12.0:
		return 1 + int(_walk_phase) % 3 ## Walk cycle columns 1..3.
	return 0 ## Idle.


func _draw_body(offset: Vector2, row: int, col: int, tint: Color, stretch: float) -> void:
	if _atlas != null:
		var src := Rect2(Vector2(float(col), float(row)) * ATLAS_CELL, ATLAS_CELL)
		var dest_size := Vector2(ATLAS_CELL.x * stretch, ATLAS_CELL.y / sqrt(stretch))
		var foot := Vector2(ATLAS_FOOT.x * stretch, ATLAS_FOOT.y / sqrt(stretch))
		draw_texture_rect_region(_atlas, Rect2(offset - foot, dest_size), src, tint)
	elif _sprite != null:
		var tex_size := _sprite.get_size()
		var scale_factor := 96.0 / maxf(tex_size.y, 1.0)
		var draw_size := tex_size * scale_factor
		draw_texture_rect(_sprite,
			Rect2(offset + Vector2(-draw_size.x * 0.5, -draw_size.y), draw_size),
			false, tint)


func _spawn_dash_ghost() -> void:
	_dash_ghosts.append({
		"pos": global_position, "row": atlas_row(true),
		"col": 2, "life": 0.22,
	})
	if _dash_ghosts.size() > 8:
		_dash_ghosts.pop_front()



func _draw_arc_sector(radius: float, arc_degrees: float, color: Color) -> void:
	var centre := Vector2(0.0, -28.0)
	var half := deg_to_rad(minf(arc_degrees, 360.0)) * 0.5
	var points := PackedVector2Array([centre])
	var steps := 24
	for i in steps + 1:
		var angle := facing.angle() - half + (2.0 * half) * float(i) / float(steps)
		points.append(centre + Vector2.from_angle(angle) * radius)
	draw_colored_polygon(points, color)


func _draw_ellipse(centre: Vector2, radius_x: float, radius_y: float, color: Color) -> void:
	var points := PackedVector2Array()
	for i in 28:
		var angle := TAU * float(i) / 28.0
		points.append(centre + Vector2(cos(angle) * radius_x, sin(angle) * radius_y))
	draw_colored_polygon(points, color)
