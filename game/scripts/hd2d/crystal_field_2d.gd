class_name Hd2dCrystalField2D
extends Node2D
## Elyra's 12 crystal shards as SEPARATE 2D sprites (Neonyne 2026-12-28:
## crystals 2D, not 3D; canon §32: small shards assemble into forms,
## never a solid weapon). Playbooks 05 §16D.1 (shards = code-driven
## separate layer, never baked into body rig), 01 §11, 70 shard motion.
##
## Lives inside the controller's SubViewport, centred on the body.
## Modes: ORBIT (idle ring, front/back z by phase) <-> ASSEMBLED
## (Dual Blades / Sword / Scythe silhouettes), blended per-shard so a
## form switch visibly flies the same 12 sprites into the new shape.
## Form ids match Combat3DFormKit.Form / player.form: 0 Dual, 1 Sword,
## 2 Scythe. Assembly flips/tilts with screen facing; attack_pulse()
## flares scale+spread for skill/ultimate beats (timing owned by combat).

enum Form { DUAL = 0, SWORD = 1, SCYTHE = 2 }

const COUNT := 12
const TEX_PATH := "res://assets/characters/elyra_hd2d_8dir/crystal_shard_2d.png"

var form: int = Form.DUAL
var assembled: bool = false ## false = orbit ring
var orbit_speed: float = 0.9 ## rad/s
var orbit_radius := Vector2(268.0, 92.0) ## viewport px, ellipse
var base_scale: float = 0.62

var _shards: Array[Sprite2D] = []
var _pos: Array[Vector2] = []
var _phase: float = 0.0
var _blend: float = 0.0 ## 0 orbit, 1 assembled
var _pulse: float = 0.0
var _facing_screen := Vector2(0.0, 1.0) ## x right, y down
var _flip: float = 1.0


func _ready() -> void:
	build()


func build() -> void:
	if not _shards.is_empty():
		return
	var tex: Texture2D = load(TEX_PATH) if ResourceLoader.exists(TEX_PATH) else null
	for i in COUNT:
		var s := Sprite2D.new()
		s.name = "Shard%02d" % i
		s.texture = tex
		s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		add_child(s)
		_shards.append(s)
		_pos.append(_orbit_target(i))
		s.position = _pos[i]


func set_form(next: int, assemble: bool = true) -> void:
	form = clampi(next, 0, 2)
	assembled = assemble


func set_assembled(on: bool) -> void:
	assembled = on


func set_facing_screen(dir: Vector2) -> void:
	if dir.length_squared() > 0.001:
		_facing_screen = dir.normalized()


func attack_pulse(strength: float = 1.0) -> void:
	_pulse = clampf(strength, 0.0, 1.5)


func shard_count() -> int:
	return _shards.size()


func blend_amount() -> float:
	return _blend


## Per-crystal metadata snapshot (01 s12.5 prep): one dict per
## shard with live position/rotation/scale/depth band, in the
## same shape Hd2dShardMetadata.frame_specs() derives from the
## baked-set JSON, so a future per-crystal node layer can consume
## either source. Read-only; changes no rendering.
func shard_metadata_snapshot() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	for i in _shards.size():
		var s := _shards[i]
		out.append({
			"i": i,
			"pos": s.position,
			"rot_deg": rad_to_deg(s.rotation),
			"scale": s.scale.x,
			"depth_band": "front" if s.z_index >= 0 else "back",
			"alpha": s.modulate.a,
			"variant": "crystal_shard_2d",
		})
	return out


func advance(delta: float) -> void:
	if _shards.is_empty():
		build()
	_phase += delta * orbit_speed * (1.0 + _pulse * 1.6)
	_blend = move_toward(_blend, 1.0 if assembled else 0.0, delta * 3.2)
	_pulse = move_toward(_pulse, 0.0, delta * 2.6)
	var target_flip := -1.0 if _facing_screen.x < -0.18 else 1.0
	_flip = move_toward(_flip, target_flip, delta * 7.0)
	var ease := _blend * _blend * (3.0 - 2.0 * _blend) ## smoothstep
	for i in COUNT:
		var orbit := _orbit_target(i)
		var form_pos := _form_target(i)
		var target := orbit.lerp(form_pos, ease)
		target *= 1.0 + _pulse * 0.16
		_pos[i] = _pos[i].lerp(target, 1.0 - exp(-14.0 * delta))
		var s := _shards[i]
		s.position = _pos[i]
		var depth := sin(_phase + TAU * float(i) / COUNT)
		var front := depth > 0.0 or ease > 0.45
		s.z_index = 6 if front else -1
		var sc := base_scale * lerpf(0.78 + 0.34 * (depth * 0.5 + 0.5), 1.02, ease)
		s.scale = Vector2.ONE * sc * (1.0 + _pulse * 0.35)
		s.rotation = lerpf(_phase * 0.35 + float(i), _form_rotation(i), ease)
		s.modulate = Color(1, 1, 1, lerpf(0.72 + 0.28 * (depth * 0.5 + 0.5), 1.0, ease))


func _orbit_target(i: int) -> Vector2:
	var a := _phase + TAU * float(i) / COUNT
	return Vector2(cos(a) * orbit_radius.x,
			sin(a) * orbit_radius.y - 18.0 + sin(_phase * 1.7 + float(i) * 1.3) * 9.0)


## Assembly silhouettes in viewport px around the body centre.
## Each is 12 separate shards with gaps: assembled, never solid.
## Allocations match Combat3DFormKit / Playbook 70 §4.3 exactly:
## Dual 6+6, Sword 10 blade + 2 counterweight, Scythe 9 crescent
## + 3 inner counter-arc (cycle4 visual-assembly test locks this).
func _form_target(i: int) -> Vector2:
	var p := Vector2.ZERO
	match form:
		Form.DUAL:
			# Two 6-shard blades angled out from each hand.
			var side := -1.0 if i < 6 else 1.0
			var k := float(i % 6)
			var dir := Vector2(side * 0.62, -0.78).normalized()
			var perp := Vector2(-dir.y, dir.x)
			p = Vector2(side * 150.0, 30.0) + dir * (k * 42.0) \
					+ perp * sin(k * 1.1) * 9.0
		Form.SWORD:
			if i < 10:
				# Canon allocation 10+2 (70 §4.3): one long diagonal
				# blade line, slight width taper.
				var dir := Vector2(0.52, -0.85).normalized()
				var perp := Vector2(-dir.y, dir.x)
				var k := float(i)
				p = Vector2(46.0, 128.0) + dir * (k * 44.0) \
						+ perp * (sin(k * 2.4) * 7.0 * (1.0 - k / 14.0))
			else:
				# 2 counterweight shards at the off-shoulder, visibly
				# off the blade line so the blade reads as one weapon.
				var k := float(i - 10)
				p = Vector2(-190.0, -40.0) + Vector2(k * 58.0, -k * 34.0)
		Form.SCYTHE:
			if i < 9:
				# Canon allocation 9+3 (70 §4.3): crescent arc over
				# the shoulder, empty centre is the read.
				var a := lerpf(-2.75, -0.25, float(i) / 8.0)
				p = Vector2(30.0, -70.0) + Vector2(cos(a), sin(a)) * 252.0
			else:
				# 3 inner counter-arc shards near the guiding hand;
				# they imply the grip point, no shaft/hilt line.
				var a := lerpf(-2.4, -0.7, float(i - 9) / 2.0)
				p = Vector2(-10.0, -10.0) \
						+ Vector2(cos(a), sin(a)) * 105.0
	# Face the assembly with the body: flip west, tilt by screen facing.
	p.x *= _flip
	var tilt := clampf(_facing_screen.x, -1.0, 1.0) * 0.16 * _flip
	return p.rotated(tilt)


func _form_rotation(i: int) -> float:
	match form:
		Form.DUAL:
			return (-0.9 if i < 6 else 0.9) * _flip
		Form.SWORD:
			return (0.55 if i < 10 else -0.6) * _flip
		Form.SCYTHE:
			if i < 9:
				return lerpf(-2.2, 0.4, float(i) / 8.0) * _flip
			return lerpf(-1.6, -0.2, float(i - 9) / 2.0) * _flip
	return 0.0
