class_name Combat3DPlayerProto
extends CharacterBody3D
## Elyra capsule proto (no character model): iso movement, dash with
## i-frames (07 §2.5), 200 ms input buffer, three shard forms with
## basics + 3 skills each + ultimate (07 §7.1, 70 §9-10), soft-target
## facing + <=0.5 m magnetism (77 §3). Ultimate enhances the current
## form and damages Elyra herself, floor 1 HP, never lethal, bypasses
## i-frames, never staggers her (76 §5). Timers advance via tick() so
## headless tests drive them; _physics_process is the live wrapper.

signal attacked(target_id: int, hit: bool)
signal skill_used(form: int, slot: int, hits: int)
signal form_changed(form: int)
signal ultimate_activated(cost_paid: float, damage_mult: float)
signal dashed
signal health_changed(hp: float, max_hp: float)
signal died
signal counter_triggered(damage: float) ## Dual S3 retaliation; arena/main applies it
signal unlock_denied(verb: StringName, form: int, slot: int) ## locked verb refused
signal visual_attached(node: Node3D)

const MAX_HP := 100.0
const MOVE_SPEED := 5.2
const DASH_SPEED := 13.0
const DASH_TIME := 0.16
const DASH_IFRAMES := 0.28 ## covers dash + small tail (07 forgiveness)
const DASH_COOLDOWN := 0.9
const ATTACK_COOLDOWN := 0.32 ## Dual basic (legacy constant)
const ATTACK_DAMAGE := 12.0
const ATTACK_REACH := 2.9 ## Dual basic reach (form_kit BASICS)
const MAGNETISM_MAX := 0.5 ## 77 §3 startup slide cap
const COUNTER_WINDOW := 1.2 ## Dual S3 fan-guard window
## Elyra HQ drop-in socket (OPT-IN ONLY, cycle2 gameplay lane):
## the HD-2D controller is Elyra's visual in Main3D (lock: no 3D
## MC), so visual_scene_path/visual_lod1_path default BLANK and
## _build() must not load the HQ GLB just to hide it. The capsule
## proto is the safe backup visual if HD-2D fails to bind. To use
## the HQ model (capture/QC tools), set both paths to the DEFAULT_*
## constants below BEFORE add_child()/_build(), or set them after
## build and call try_load_visual(). Shards stay a separate rig
## either way (canon: never baked
## into the body model). Import contract for the HQ drop: glTF binary,
## +Y up, facing -Z, feet at origin, ~1.7 m tall, one skinned mesh
## preferred, textures <=1024, no embedded collision/lights/cameras
## (stripped on attach anyway), LOD1 <=40% of LOD0 triangles.
## Visibility ranges swap LOD0/LOD1 by camera distance; the capsule
## collision never changes with the visual.
const DEFAULT_VISUAL_PATH := "res://assets/models/elyra/elyra_hq.glb"
const DEFAULT_VISUAL_LOD1_PATH := \
		"res://assets/models/elyra/elyra_hq_lod1.glb"
# Camera-distance bands (SysPerfBudget truth): Elyra sits 30 m
# from the locked camera, so the old 18 m LOD0 end culled the HQ
# mesh always and only LOD1 ever showed.
const LOD0_END := SysPerfBudget.PLAYER_LOD0_END
const LOD1_END := SysPerfBudget.PLAYER_LOD1_END
## Blank by default: no hidden HQ GLB load (see socket note above).
@export var visual_scene_path: String = ""
@export var visual_lod1_path: String = ""

var hp: float = MAX_HP
var facing: Vector3 = Vector3(0, 0, -1)
var form: int = Combat3DFormKit.Form.DUAL
var iframe_left: float = 0.0
var dash_left: float = 0.0
var dash_cooldown_left: float = 0.0
var attack_cooldown_left: float = 0.0
var skill_cooldowns: Array[float] = [0.0,0.0,0.0, 0.0,0.0,0.0, 0.0,0.0,0.0] ## [form*3+slot]
var ult_cooldown_left: float = 0.0
var ult_left: float = 0.0
var ult_damage_mult: float = 1.0
var counter_left: float = 0.0
var last_attacked_id: int = -1
var buffer := Combat3DInputBuffer.new()
var shards: Combat3DShardRig
var _dash_dir: Vector3 = Vector3(0, 0, -1)
var _mesh: MeshInstance3D
## Shape placeholder visual (McVisualConfig.USE_PLACEHOLDER): bright
## capsule/head/cone scene, no Elyra art. Null when disabled or the
## scene failed to load (white capsule + shards stay as fallback).
var placeholder: Node3D
var visual_socket: Node3D ## HQ model parent (LOD0/LOD1 children)
var has_visual: bool = false
var has_lod1: bool = false
var visual_stats: Dictionary = {} ## from optimize_visual()
var _form_applied: bool = false
var _counter_damage: float = 0.0
## Story unlock gating (cycle2 combat lead; parity with ShardForms/
## CombatKit interface, combat/ read-only): Dual basic from spawn,
## Dawnbrand Arc (Dual S1) only at sanctuary resonance, Sword Ch.2,
## Scythe Ch.4, S2/S3 locked until crystal milestones, ultimates
## Ch.8. Enforced HERE so arena/direct callers cannot fire locked
## verbs; main must sync via apply_story_unlocks() (quest
## story_unlocks shape) on load + every unlock beat.
var unlocked_forms: Array[int] = [Combat3DFormKit.Form.DUAL]
var unlocked_skill_count: Array[int] = [0, 1, 1] ## S1 presets gated by form
var ultimates_unlocked := false ## Ch.8 Eclipse Requiem memory
var debug_unlock_all := false ## QA only (arena sets it); never normal play

func _ready() -> void:
	_build()

func _build() -> void:
	if _mesh != null:
		return
	var shape := CollisionShape3D.new()
	var cap := CapsuleShape3D.new()
	cap.radius = 0.35
	cap.height = 1.7
	shape.shape = cap
	shape.position.y = 0.85
	add_child(shape)
	var cap_mesh := CapsuleMesh.new()
	cap_mesh.radius = 0.35
	cap_mesh.height = 1.7
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0.92, 0.92, 0.95) # white proto body
	cap_mesh.material = mat
	_mesh = MeshInstance3D.new()
	_mesh.mesh = cap_mesh
	_mesh.position.y = 0.85
	add_child(_mesh)
	shards = Combat3DShardRig.new()
	add_child(shards)
	visual_socket = Node3D.new()
	visual_socket.name = "VisualSocket"
	add_child(visual_socket)
	if McVisualConfig.USE_PLACEHOLDER:
		_attach_placeholder()
	try_load_visual()


## Attach the shape placeholder scene (single swap point:
## McVisualConfig). Its "Body" mesh becomes _mesh so existing
## visible/hide logic keeps working; the white proto capsule and
## the shard-rig visual hide (logic unchanged). On any load
## failure the capsule/shards stay visible -- never invisible MC.
func _attach_placeholder() -> bool:
	if placeholder != null:
		return true
	if not ResourceLoader.exists(McVisualConfig.PLACEHOLDER_SCENE_PATH):
		push_warning("PlayerProto: placeholder scene missing; "
				+ "capsule fallback.")
		return false
	var packed := load(McVisualConfig.PLACEHOLDER_SCENE_PATH) \
			as PackedScene
	var node := packed.instantiate() as Node3D \
			if packed != null else null
	if node == null:
		push_warning("PlayerProto: placeholder scene bad; "
				+ "capsule fallback.")
		return false
	node.name = "McPlaceholder"
	add_child(node)
	placeholder = node
	var body := node.get_node_or_null("Body") as MeshInstance3D
	if body != null:
		_mesh.visible = false # white proto capsule replaced
		_mesh = body
	if shards != null:
		shards.visible = false # no Elyra shard art on placeholder
	return true


func is_placeholder_active() -> bool:
	return placeholder != null and placeholder.visible

## Attach HQ visual (+ optional LOD1); hides capsule, keeps shards.
## Both are optimized in place (see optimize_visual).
func attach_visual(node: Node3D, lod1: Node3D = null) -> bool:
	_build()
	if node == null:
		return false
	for child in visual_socket.get_children():
		visual_socket.remove_child(child)
		child.queue_free()
	node.name = "ElyraLOD0"
	visual_socket.add_child(node)
	visual_stats = optimize_visual(node, 0.0, LOD0_END if lod1 != null
			else LOD1_END, true)
	has_lod1 = lod1 != null
	if lod1 != null:
		lod1.name = "ElyraLOD1"
		visual_socket.add_child(lod1)
		var lod1_stats := optimize_visual(lod1, LOD0_END, LOD1_END,
				false)
		visual_stats["lod1_meshes"] = lod1_stats["meshes"]
		visual_stats["lod1_triangles"] = lod1_stats["triangles"]
	_mesh.visible = false
	if placeholder != null:
		placeholder.visible = false # whole placeholder, not just body
	has_visual = true
	visual_attached.emit(node)
	return true

## Load HQ + LOD1 paths if present (PackedScene/glb import); else
## keep the capsule. Returns true only when a visual was attached.
func try_load_visual() -> bool:
	if McVisualConfig.USE_PLACEHOLDER:
		return false # placeholder mode: no Elyra HQ art load at all
	if has_visual or visual_scene_path.is_empty() \
			or not ResourceLoader.exists(visual_scene_path):
		return false
	var res := load(visual_scene_path)
	if not res is PackedScene:
		return false
	var lod1: Node3D = null
	if not visual_lod1_path.is_empty() \
			and ResourceLoader.exists(visual_lod1_path):
		var lod1_res := load(visual_lod1_path)
		if lod1_res is PackedScene:
			lod1 = (lod1_res as PackedScene).instantiate() as Node3D
	return attach_visual((res as PackedScene).instantiate() as Node3D,
			lod1)

## Optimize an imported character visual in place: visibility-range
## LOD band on every mesh, shadows only on LOD0, GI off, embedded
## collision/lights/cameras stripped (capsule + main own those).
## Returns {meshes, triangles (surface index count/3 estimate),
## shadow_casters, stripped}.
static func optimize_visual(root: Node, range_begin: float,
		range_end: float, cast_shadow: bool) -> Dictionary:
	var stats := {"meshes": 0, "triangles": 0, "shadow_casters": 0,
		"stripped": 0}
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		if node != root and (node is CollisionObject3D
				or node is Light3D or node is Camera3D):
			node.get_parent().remove_child(node)
			node.queue_free()
			stats["stripped"] = int(stats["stripped"]) + 1
			continue
		if node is MeshInstance3D:
			var mi := node as MeshInstance3D
			RegionModels._apply_range(mi, range_begin, range_end)
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON \
					if cast_shadow else \
					GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			mi.gi_mode = GeometryInstance3D.GI_MODE_DISABLED
			stats["meshes"] = int(stats["meshes"]) + 1
			if cast_shadow:
				stats["shadow_casters"] = \
						int(stats["shadow_casters"]) + 1
			if mi.mesh != null:
				for surface in mi.mesh.get_surface_count():
					var arrays := mi.mesh.surface_get_arrays(surface)
					var idx: Variant = arrays[Mesh.ARRAY_INDEX]
					var verts: Variant = arrays[Mesh.ARRAY_VERTEX]
					var count := (idx as PackedInt32Array).size() \
							if idx is PackedInt32Array \
							else (verts as PackedVector3Array).size()
					stats["triangles"] = int(stats["triangles"]) \
							+ count / 3
		stack.append_array(node.get_children())
	return stats

# --- Story unlock gating (ShardForms parity) ---

func is_form_unlocked(p_form: int) -> bool:
	if p_form < 0 or p_form > Combat3DFormKit.Form.SCYTHE:
		return false
	return debug_unlock_all or p_form in unlocked_forms

func is_skill_unlocked(p_form: int, slot: int) -> bool:
	if slot < 0 or slot > 2:
		return false
	return debug_unlock_all or (is_form_unlocked(p_form)
			and slot < unlocked_skill_count[p_form])

func is_dawnbrand_unlocked() -> bool:
	return is_skill_unlocked(Combat3DFormKit.Form.DUAL, 0)

func is_ultimate_unlocked() -> bool:
	return debug_unlock_all or ultimates_unlocked

## Form unlock grants basic + S1, except Dual: Dawnbrand is
## resonance-only (unlock_dawnbrand), never a side effect. Idempotent.
func unlock_form(p_form: int) -> bool:
	if p_form < 0 or p_form > Combat3DFormKit.Form.SCYTHE:
		return false
	if p_form not in unlocked_forms:
		unlocked_forms.append(p_form)
	if p_form != Combat3DFormKit.Form.DUAL:
		unlocked_skill_count[p_form] = maxi(
				unlocked_skill_count[p_form], 1)
	return true

## Crystal-milestone S2/S3 unlock. Refuses Dual slot 0 (resonance-only).
func unlock_skill(p_form: int, slot: int) -> bool:
	if p_form < 0 or p_form > Combat3DFormKit.Form.SCYTHE \
			or slot < 0 or slot > 2:
		return false
	if p_form == Combat3DFormKit.Form.DUAL and slot == 0:
		return false
	unlocked_skill_count[p_form] = maxi(
			unlocked_skill_count[p_form], slot + 1)
	return true

func unlock_dawnbrand() -> void: ## sanctuary resonance beat; idempotent
	unlocked_skill_count[Combat3DFormKit.Form.DUAL] = maxi(
			unlocked_skill_count[Combat3DFormKit.Form.DUAL], 1)

func unlock_ultimate() -> void: ## Ch.8 memory beat; idempotent
	ultimates_unlocked = true

## Authoritative sync from quest story_unlocks(state) shape:
## {forms: [form_id...], skill_slots: {form_id: count},
## ultimate: bool}. Replaces (never widens beyond) current state;
## a now-locked current form falls back to Dual. Integrator: call
## on load/new-game and after every unlock beat in main.
func apply_story_unlocks(unlocks: Dictionary) -> void:
	var forms: Array = unlocks.get("forms", ["dual_blades"])
	var slots: Dictionary = unlocks.get("skill_slots", {})
	unlocked_forms = []
	for i in Combat3DFormKit.FORM_NAMES.size():
		if Combat3DFormKit.FORM_NAMES[i] in forms:
			unlocked_forms.append(i)
	if unlocked_forms.is_empty():
		unlocked_forms = [Combat3DFormKit.Form.DUAL]
	for i in Combat3DFormKit.FORM_NAMES.size():
		unlocked_skill_count[i] = clampi(int(slots.get(
				Combat3DFormKit.FORM_NAMES[i], 0)), 0, 3)
	ultimates_unlocked = bool(unlocks.get("ultimate", false))
	if not is_form_unlocked(form):
		form = Combat3DFormKit.Form.DUAL
		_form_applied = false
		set_form(form)


func is_invulnerable() -> bool:
	return iframe_left > 0.0

func is_dashing() -> bool:
	return dash_left > 0.0

func ult_active() -> bool:
	return ult_left > 0.0

func take_damage(amount: float) -> bool:
	if amount <= 0.0 or hp <= 0.0 or is_invulnerable():
		return false
	if counter_left > 0.0: # Dual S3: fan collapses, hit negated
		counter_left = 0.0
		iframe_left = maxf(iframe_left, 0.4)
		counter_triggered.emit(_counter_damage * _damage_mult())
		return false
	hp = maxf(hp - amount, 0.0)
	iframe_left = maxf(iframe_left, 0.6) # mercy i-frames (07 §2.5)
	health_changed.emit(hp, MAX_HP)
	if hp <= 0.0:
		died.emit()
	return true

func try_dash(dir: Vector3) -> bool:
	if dash_cooldown_left > 0.0 or dash_left > 0.0 or hp <= 0.0:
		return false
	var flat := Vector3(dir.x, 0, dir.z)
	_dash_dir = flat.normalized() if flat.length() > 0.01 else facing
	facing = _dash_dir
	dash_left = DASH_TIME
	dash_cooldown_left = DASH_COOLDOWN
	iframe_left = maxf(iframe_left, DASH_IFRAMES)
	dashed.emit()
	return true

## Form switch is instant intent; shard assembly never gates it.
func set_form(next: int) -> bool:
	if hp <= 0.0 or next < 0 or next > Combat3DFormKit.Form.SCYTHE:
		return false
	if not is_form_unlocked(next):
		unlock_denied.emit(&"form_switch", next, -1)
		return false
	_build()
	if _form_applied and form == next:
		return true # re-apply (attack/skill) must not restart assembly
	form = next
	_form_applied = true
	match form:
		Combat3DFormKit.Form.DUAL:
			shards.set_dual()
		Combat3DFormKit.Form.SWORD:
			shards.set_sword()
		Combat3DFormKit.Form.SCYTHE:
			shards.set_scythe()
	form_changed.emit(form)
	return true

## Next UNLOCKED form only (Ch.1 Dual-only = refused no-op;
## Ch.2 Dual<->Sword skips locked Scythe).
func cycle_form() -> bool:
	for step in range(1, 4):
		var next := (form + step) % 3
		if next != form and is_form_unlocked(next):
			return set_form(next)
	unlock_denied.emit(&"form_switch", form, -1)
	return false

func skill_cooldown_left(slot: int) -> float:
	return skill_cooldowns[form * 3 + slot] if slot in [0, 1, 2] else 0.0

func _damage_mult() -> float:
	return ult_damage_mult if ult_active() else 1.0

func _reach_bonus() -> float:
	return float(Combat3DFormKit.ULTIMATE["reach_bonus"]) \
			if ult_active() else 0.0

func _hit(node: Combat3DRemnantDummy, data: Dictionary) -> bool:
	var dealt := float(data["damage"]) * _damage_mult()
	var out := node.take_hit(dealt, float(data["poise"]),
			int(data["status"]), float(data["buildup"]))
	return bool(out["landed"])

func _candidate_node(candidates: Array, id: int) -> Dictionary:
	for c in candidates:
		if int(c["id"]) == id:
			return c
	return {}

## Basic attack for current form. Dual/Sword: soft-target single hit
## with magnetism. Scythe: wide arc AoE around facing (77 ring).
func try_attack(candidates: Array) -> bool:
	if attack_cooldown_left > 0.0 or hp <= 0.0:
		return false
	if not is_form_unlocked(form): # locked form poked in directly
		unlock_denied.emit(&"attack", form, -1)
		return false
	_build()
	var data := Combat3DFormKit.basic(form)
	attack_cooldown_left = float(data["cooldown"])
	set_form(form) # ensure shard allocation matches form
	var reach := float(data["reach"]) + _reach_bonus()
	var hit := false
	var target_id := -1
	if bool(data["aoe"]):
		for c in candidates:
			if not bool(c.get("alive", true)) or not c.has("node"):
				continue
			var to: Vector3 = c["pos"] - global_position
			to.y = 0.0
			if to.length() <= reach and _in_arc(to, float(data["arc_deg"])):
				hit = _hit(c["node"], data) or hit
				target_id = int(c["id"])
	else:
		target_id = Combat3DSoftTarget.pick(candidates, global_position,
				facing, last_attacked_id, reach * 1.2 + 1.3)
		if target_id != -1:
			var c := _candidate_node(candidates, target_id)
			var to: Vector3 = c["pos"] - global_position
			to.y = 0.0
			if to.length() > 0.01:
				facing = to.normalized()
			var gap := to.length() - reach * 0.7
			if gap > 0.0: # magnetism slide, capped, never teleport
				global_position += facing * minf(gap, MAGNETISM_MAX)
				to = c["pos"] - global_position
				to.y = 0.0
			if to.length() <= reach and c.has("node"):
				hit = _hit(c["node"], data)
				if hit:
					last_attacked_id = target_id
	_face_visual()
	attacked.emit(target_id, hit)
	return true

func _in_arc(to: Vector3, arc_deg: float) -> bool:
	if to.length() < 0.01:
		return true
	var cosang := clampf(facing.dot(to.normalized()), -1.0, 1.0)
	return rad_to_deg(acos(cosang)) <= arc_deg * 0.5

## Skill slot 0..2 of current form (70 §9). Returns hits landed, or
## -1 on refusal (cooldown/dead) — refusal is immediate (70 §9.4).
func try_skill(slot: int, candidates: Array) -> int:
	if hp <= 0.0 or slot < 0 or slot > 2 \
			or skill_cooldown_left(slot) > 0.0:
		return -1
	if not is_skill_unlocked(form, slot): # no cooldown consumed
		unlock_denied.emit(&"skill", form, slot)
		return -1
	_build()
	var data := Combat3DFormKit.skill(form, slot)
	if data.is_empty():
		return -1
	skill_cooldowns[form * 3 + slot] = float(data["cooldown"])
	set_form(form)
	var reach := float(data["reach"]) + _reach_bonus()
	var hits := 0
	match String(data["kind"]):
		"counter":
			counter_left = COUNTER_WINDOW
			_counter_damage = float(data["damage"])
		"gap_close", "thrust", "launch":
			var tid := Combat3DSoftTarget.pick(candidates,
					global_position, facing, last_attacked_id, reach)
			if tid != -1:
				var c := _candidate_node(candidates, tid)
				var to: Vector3 = c["pos"] - global_position
				to.y = 0.0
				if to.length() > 0.01:
					facing = to.normalized()
				if String(data["kind"]) == "gap_close" \
						and to.length() > 1.2:
					# Dash through the target line, end beside it.
					global_position += facing \
							* minf(to.length() - 0.9, reach)
					iframe_left = maxf(iframe_left, 0.3)
				if c.has("node") and _hit(c["node"], data):
					hits += 1
					last_attacked_id = tid
					if String(data["kind"]) == "launch":
						(c["node"] as Combat3DRemnantDummy) \
								.apply_launch()
		"lane": # Sword arc wave: everything in the forward lane
			for c in candidates:
				if not bool(c.get("alive", true)) or not c.has("node"):
					continue
				var to: Vector3 = c["pos"] - global_position
				to.y = 0.0
				var along := facing.dot(to)
				var side := absf(facing.cross(to).y)
				if along > 0.0 and along <= reach and side <= 1.1:
					if _hit(c["node"], data):
						hits += 1
		_: # cross_aoe / sweep / ring / pull: centred on Elyra
			var arc := 360.0 if String(data["kind"]) != "sweep" else 200.0
			for c in candidates:
				if not bool(c.get("alive", true)) or not c.has("node"):
					continue
				var to: Vector3 = c["pos"] - global_position
				to.y = 0.0
				if to.length() > reach or not _in_arc(to, arc):
					continue
				var node := c["node"] as Combat3DRemnantDummy
				if String(data["kind"]) == "pull" and to.length() > 1.4:
					node.apply_displacement(-to, to.length() - 1.4)
				if _hit(node, data):
					hits += 1
					if String(data["kind"]) == "sweep":
						node.apply_displacement(to, 1.2) # knockback
	_face_visual()
	skill_used.emit(form, slot, hits)
	return hits

## Ultimate: enhance current form, pay HP down to floor 1 (canon).
## Refused at 1 HP (nothing to pay) or on cooldown. Cost bypasses
## i-frames and counter; bonus scales with fraction actually paid.
func try_ultimate() -> bool:
	if hp <= 1.0 or ult_cooldown_left > 0.0 or ult_active():
		return false
	if not is_ultimate_unlocked():
		unlock_denied.emit(&"ultimate", form, -1)
		return false
	_build()
	var u := Combat3DFormKit.ULTIMATE
	var full_cost := MAX_HP * float(u["cost_frac"])
	var paid := minf(full_cost, hp - 1.0)
	hp -= paid # floor 1 HP: paid <= hp-1 by construction
	health_changed.emit(hp, MAX_HP)
	var paid_frac := paid / full_cost if full_cost > 0.0 else 0.0
	ult_damage_mult = 1.0 + (float(u["damage_mult_max"]) - 1.0) * paid_frac
	ult_left = float(u["duration"])
	ult_cooldown_left = float(u["cooldown"])
	set_form(form)
	shards.set_enhanced(true)
	ultimate_activated.emit(paid, ult_damage_mult)
	return true

func _face_visual() -> void:
	rotation.y = atan2(-facing.x, -facing.z)

func tick(delta: float) -> void:
	iframe_left = maxf(iframe_left - delta, 0.0)
	dash_left = maxf(dash_left - delta, 0.0)
	dash_cooldown_left = maxf(dash_cooldown_left - delta, 0.0)
	attack_cooldown_left = maxf(attack_cooldown_left - delta, 0.0)
	counter_left = maxf(counter_left - delta, 0.0)
	ult_cooldown_left = maxf(ult_cooldown_left - delta, 0.0)
	for i in skill_cooldowns.size():
		skill_cooldowns[i] = maxf(skill_cooldowns[i] - delta, 0.0)
	if ult_left > 0.0:
		ult_left = maxf(ult_left - delta, 0.0)
		if ult_left <= 0.0:
			ult_damage_mult = 1.0
			if shards != null:
				shards.set_enhanced(false)
	if shards != null:
		shards.tick(delta)

## Fire buffered dash/form/ultimate on the first LEGAL frame inside
## the 200 ms window (07): a press during cooldown is retained, not
## consumed-and-dropped (COMBAT-01). Attack/skill: arena consumer.
func consume_buffered(now_msec: int, move_dir: Vector3) -> void:
	if hp <= 0.0:
		return
	if dash_cooldown_left <= 0.0 and dash_left <= 0.0 \
			and buffer.consume(&"dash", now_msec):
		try_dash(move_dir if move_dir.length() > 0.01 else facing)
	if buffer.consume(&"form_switch", now_msec):
		cycle_form() # gated inside; press consumed either way
	if not is_ultimate_unlocked():
		buffer.consume(&"ultimate", now_msec) # drain: never fire late
	elif hp > 1.0 and ult_cooldown_left <= 0.0 and not ult_active() \
			and buffer.consume(&"ultimate", now_msec):
		try_ultimate()

func _physics_process(delta: float) -> void:
	tick(delta)
	if hp <= 0.0:
		return
	# Iso ground axes for camera at (+,+,+): screen-up / screen-right.
	var input_vec := Vector2.ZERO
	if InputMap.has_action("move_left"):
		input_vec = Input.get_vector("move_left", "move_right",
				"move_up", "move_down")
	var up_ground := Vector3(-1, 0, -1).normalized()
	var right_ground := Vector3(1, 0, -1).normalized()
	var move_dir := (right_ground * input_vec.x
			- up_ground * input_vec.y)
	if move_dir.length() > 1.0:
		move_dir = move_dir.normalized()
	var now := Time.get_ticks_msec()
	for action in [&"attack", &"dash", &"skill_dawnbrand", &"skill_2",
			&"skill_3", &"form_switch", &"ultimate"]:
		if InputMap.has_action(action) \
				and Input.is_action_just_pressed(action):
			buffer.push(action, now)
	consume_buffered(now, move_dir)
	# Attack/skill consumption is wired by the arena (it owns the
	# candidate list); buffered presses stay valid for 200 ms.
	if is_dashing():
		velocity = _dash_dir * DASH_SPEED
	else:
		velocity = move_dir * MOVE_SPEED
		if move_dir.length() > 0.01:
			facing = move_dir.normalized()
			_face_visual()
	velocity.y = -9.8 if not is_on_floor() else 0.0
	move_and_slide()
	global_position.x = clampf(global_position.x, -11.0, 11.0)
	global_position.z = clampf(global_position.z, -11.0, 11.0)
