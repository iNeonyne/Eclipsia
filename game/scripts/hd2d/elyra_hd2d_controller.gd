class_name ElyraHd2dController
extends Node3D
## Elyra HD-2D controller, cycle2 retarget: baked 256x384 cell art
## (assets/characters/elyra_ch1, 12 actions x 8 dirs = 96 anims) as
## two AnimatedSprite3D layers -- body + separate shard layer with
## exactly 12 white 2D crystals per frame -- FIXED_Y billboard in
## the 3D iso town. Replaces the 640x1024 Skeleton2D/SubViewport rig
## (2.9 m); crystal_field_2d.gd stays for its tests, unused here.
##
## Scale (provisional, NPC parity): cell display height 2.07 m.
## Figure fills 349/384 px (bbox y18..367, feet baseline y368), so
## Elyra reads 1.88 m = 20.9% of ortho-9 screen height. Feet pivot
## (128,368) sits on the node origin via SpriteBase3D offset.
##
## Facing: Facing16 sectors (hysteresis) -> nearest 8-dir row
## (using_fallback8; 16-dir art not landed). Frame phase is
## preserved across facing/action switches (own clock, sprites
## paused; advance() is the deterministic capture entry point).
##
## INTEGRATOR HOOK (main_3d, already wired): preload, set
## display_height_m before add_child, bind_player(player).
## Manual drive: tick(delta, vel, facing) + set_state()/set_form()/
## play_action("hurt"|"talk"|"kneel"|"death"|"attack_dual"|...).
## attack_pulse(strength): form attack, >=1.4 ultimate.

const Facing16 := preload("res://scripts/hd2d/facing16.gd")
const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const BODY_FRAMES := "res://assets/characters/elyra_ch1/elyra_body_spriteframes.tres"
const SHARD_FRAMES := "res://assets/characters/elyra_ch1/elyra_shards_spriteframes.tres"

enum State { IDLE, WALK, DASH, RUN, ACTION }

const CELL := Vector2i(256, 384)
const FEET_PIVOT := Vector2(128, 368) ## cell px, baseline y=368
const FIGURE_PX := 349.0 ## figure bbox height in cell
const SHARD_COUNT := 12 ## exactly 12 crystals per shard frame
const FORM_ATTACKS: Array[String] = [
	"attack_dual", "attack_sword", "attack_scythe"]
const ACTIONS: Array[String] = [
	"idle", "walk", "run", "dash", "hurt", "talk", "attack_dual",
	"attack_sword", "attack_scythe", "ultimate", "kneel", "death"]

## Cell height in metres (provisional 2.07, NPC parity). Main sets
## this before build(); changing it later rescales live.
@export var display_height_m: float = 2.07:
	set(value):
		display_height_m = value
		_apply_scale()
@export var alpha_threshold: float = 0.5:
	set(value):
		alpha_threshold = value
		for spr in [_body, _shards]:
			if spr != null:
				spr.alpha_scissor_threshold = value
## Contact-blob radius override, m; <= 0 = derive from figure
## height (EnvFit.CONTACT_RADIUS_PER_H) so EF9 scale arms rescale
## the blob with the body instead of leaving it stale.
@export var shadow_radius_m: float = 0.0
@export var run_speed_mps: float = 4.5 ## walk -> run anim threshold

var facing := Facing16.new()
var state: int = State.IDLE
var form: int = 0
var assembled: bool = false ## baked shard layer; form picks attack
var using_fallback8: bool = true ## 8-dir rows, 16 sectors
var manual_mode: bool = false ## capture/tests step advance() themselves
var current_action: String = "idle"

var _body: AnimatedSprite3D
var _shards: AnimatedSprite3D
var _blob: MeshInstance3D
var _anim_t: float = 0.0 ## seconds into current action
var _speed: float = 0.0
var _time: float = 0.0
var _loaded_anim: String = ""
var _player: Node3D = null
var _prev_player_pos := Vector3.ZERO
var _hidden: Array[Node3D] = []
var _zone_tint := Color.WHITE ## EF8 shared-light tint (neutral)
var _tint_floor: float = EnvFit.TINT_FLOOR_DEFAULT


func _ready() -> void:
	build()


func build() -> void:
	if _body != null:
		return
	_body = _make_layer("ElyraBillboard", BODY_FRAMES, 0)
	_shards = _make_layer("ElyraShards", SHARD_FRAMES, 1)
	# Contact blob: sells exact feet for telegraphs/dodging.
	# EF7 contact ellipse: always present, even with the real cast
	# shadow. Unit cylinder scaled to EnvFit radii in _apply_scale;
	# yawed 45 deg so local x/z align with screen-right/camera-depth
	# and the depth squash reads as the EF7 0.28-0.38 screen ratio.
	_blob = MeshInstance3D.new()
	_blob.name = "ContactShadow"
	var disc := CylinderMesh.new()
	disc.top_radius = 1.0
	disc.bottom_radius = 1.0
	disc.height = 0.01
	disc.radial_segments = 28
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0, 0, 0, EnvFit.CONTACT_CORE_ALPHA)
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	mat.render_priority = EnvFit.PRIORITY_BLOB # s12.4 blob band
	disc.material = mat
	_blob.mesh = disc
	_blob.position.y = EnvFit.CONTACT_LIFT_M
	_blob.rotation.y = deg_to_rad(45.0)
	# 01 s12.4 blob band: after telegraph fill (-10), before default
	# blend; depth test stays on so walls still occlude it.
	_blob.sorting_use_aabb_center = false
	_blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_blob)
	_apply_scale()
	_refresh_anim(true)
	_apply_frame()


func _make_layer(layer_name: String, frames_path: String,
		order: int) -> AnimatedSprite3D:
	var spr := AnimatedSprite3D.new()
	spr.name = layer_name
	spr.sprite_frames = load(frames_path) as SpriteFrames
	spr.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	spr.alpha_scissor_threshold = alpha_threshold
	spr.shaded = false
	spr.double_sided = false
	# Same filter family as NpcSpriteLayer (linear + mipmaps);
	# EF9 A/B may lock nearest, then change both in one place each.
	spr.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	# 01 s12.4 rule 1: scissor layers are opaque-queue, priority is
	# ignored there and setting it hides bugs. Body and the merged
	# shard sheet are coplanar, so the shard layer takes the s12.4
	# same-spot sorting_offset tie-break instead. Per-crystal nodes
	# (s12.5, needs per-crystal art metadata) retire this offset.
	spr.render_priority = EnvFit.PRIORITY_BODY
	spr.sorting_use_aabb_center = false
	spr.sorting_offset = EnvFit.SHARD_SORTING_OFFSET_M if order > 0 else 0.0
	spr.modulate = EnvFit.clamped_tint(_zone_tint, _tint_floor)
	# Feet pivot on origin: cell centre is (128,192), feet (128,368),
	# so shift the quad up 176 px. Offset y is up-positive in 3D.
	spr.offset = Vector2(0.0, FEET_PIVOT.y - CELL.y * 0.5)
	spr.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON \
		if order == 0 else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(spr)
	return spr


func _apply_scale() -> void:
	var px := display_height_m / float(CELL.y)
	for spr in [_body, _shards]:
		if spr != null:
			spr.pixel_size = px
	_apply_blob_scale()


func _blob_radii() -> Vector2:
	var radii := EnvFit.contact_radii(figure_height_m())
	if shadow_radius_m > 0.0:
		radii = Vector2(shadow_radius_m,
				shadow_radius_m * radii.y / maxf(radii.x, 0.001))
	return radii


func _apply_blob_scale(pulse: float = 1.0) -> void:
	if _blob != null:
		var radii := _blob_radii()
		_blob.scale = Vector3(radii.x * pulse, 1.0, radii.y * pulse)


## EF8 shared light: zone tint/ambient, clamped to the readability
## floor so shade/night never silhouettes her and daylight (white)
## is unchanged. Default neutral = no visual change until the
## integrator wires per-map presets (04 EF8). Blob hue follows
## the zone (EF7: shadow tinted to scene shadow hue).
func set_zone_tint(zone: Color,
		floor_amount: float = EnvFit.TINT_FLOOR_DEFAULT) -> void:
	_zone_tint = zone
	_tint_floor = floor_amount
	var tint := EnvFit.clamped_tint(zone, floor_amount)
	for spr in [_body, _shards]:
		if spr != null:
			spr.modulate = tint
	if _blob != null and _blob.mesh != null:
		var mat := (_blob.mesh as CylinderMesh).material as StandardMaterial3D
		if mat != null:
			var hue := Color(zone.r, zone.g, zone.b).darkened(0.85)
			mat.albedo_color = Color(hue.r, hue.g, hue.b,
					EnvFit.CONTACT_CORE_ALPHA)


## EF9 lighting arm hook: shaded=true A/B vs unshaded + zone tint
## (01 s11). Code prep only; the arm verdict is NOT RUN.
func set_shaded(on: bool) -> void:
	for spr in [_body, _shards]:
		if spr != null:
			spr.shaded = on


## Figure height in metres at current display height (1.88 @ 2.07).
func figure_height_m() -> float:
	return display_height_m * FIGURE_PX / float(CELL.y)


# --- Public API -------------------------------------------------------

## Follow a player node (duck-typed: facing, form, is_dashing(),
## form_changed). Hides its 3D visual/capsule/3D shards so only the
## HD-2D body + 2D shard layer show. unbind_player() restores.
func bind_player(player: Node3D, hide_3d_visual: bool = true) -> void:
	build()
	_player = player
	_prev_player_pos = player.global_position
	global_position = player.global_position
	if player.has_signal("form_changed") \
			and not player.is_connected("form_changed", _on_form_changed):
		player.connect("form_changed", _on_form_changed)
	set_form(int(player.get("form")))
	if hide_3d_visual:
		for child in player.get_children():
			if child is MeshInstance3D or child.name == "VisualSocket" \
					or child == player.get("shards"):
				var n3 := child as Node3D
				if n3 != null and n3.visible:
					n3.visible = false
					_hidden.append(n3)


func unbind_player() -> void:
	for n3 in _hidden:
		if is_instance_valid(n3):
			n3.visible = true
	_hidden.clear()
	_player = null


func set_state(next: int) -> void:
	next = clampi(next, 0, State.ACTION)
	# Re-entering the current state never restarts its clip: a
	# caller ticking State.DASH every frame would otherwise freeze
	# the dash on frame 0. Chained dash restarts via play_action.
	if next == state:
		return
	state = next
	match state:
		State.IDLE:
			_set_action("idle")
		State.WALK:
			_set_action("walk")
		State.RUN:
			_set_action("run")
		State.DASH:
			_set_action("dash", true)


## Play any of the 12 baked actions (hurt/talk/kneel/death/attacks/
## ultimate...). One-shots return to idle/walk when finished, except
## death/kneel which hold their last frame until set_state/play.
func play_action(action: String) -> bool:
	if action not in ACTIONS:
		return false
	state = State.ACTION
	_set_action(action, true)
	return true


func set_form(next: int, assemble: bool = true) -> void:
	form = clampi(next, 0, 2)
	assembled = assemble


func set_assembled(on: bool) -> void:
	assembled = on


## Combat beat from main: play the current form's attack anim
## (shards visibly assemble in the baked layer); hard pulse =
## ultimate ring. Exactly 12 shards in every frame either way.
func attack_pulse(strength: float = 1.0) -> void:
	play_action("ultimate" if strength >= 1.4 else FORM_ATTACKS[form])


## Manual drive: velocity sets walk/run, facing sets sector.
## state_override < 0 = derive from speed (dash/action hold until
## their one-shot ends). One-shots are never interrupted by derive.
func tick(delta: float, velocity_world: Vector3, facing_world: Vector3,
		state_override: int = -1) -> void:
	_speed = Vector3(velocity_world.x, 0, velocity_world.z).length()
	if facing_world.length_squared() > 0.0001:
		facing.update_world(facing_world)
	elif _speed > 0.15:
		facing.update_world(velocity_world)
	if state_override >= 0:
		set_state(state_override)
	elif state not in [State.DASH, State.ACTION]:
		if _speed > run_speed_mps:
			set_state(State.RUN)
		elif _speed > 0.15:
			set_state(State.WALK)
		else:
			set_state(State.IDLE)
	advance(delta)


func sector() -> int:
	return facing.sector


func sector_name() -> String:
	return facing.name16()


func dir8_name() -> String:
	return facing.name8()


## Frozen interface for main: exactly 12 crystals, or 0 if the
## shard SpriteFrames failed to load (main keeps 3D fallback).
func crystal_count() -> int:
	build()
	if _shards == null or _shards.sprite_frames == null:
		return 0
	return SHARD_COUNT if _shards.sprite_frames.has_animation(
		"idle_s") else 0


# --- Per-frame --------------------------------------------------------

func _process(delta: float) -> void:
	if manual_mode:
		return
	if _player != null and is_instance_valid(_player):
		var pos := _player.global_position
		var vel := (pos - _prev_player_pos) / maxf(delta, 0.0001)
		_prev_player_pos = pos
		global_position = pos
		var dashing: bool = _player.has_method("is_dashing") \
				and bool(_player.call("is_dashing"))
		tick(delta, vel, _player.get("facing"),
				State.DASH if dashing and state != State.DASH else -1)
	else:
		advance(delta)


## Step animation by delta (also the deterministic capture entry).
func advance(delta: float) -> void:
	build()
	_time += delta
	_anim_t += delta
	_refresh_anim(false)
	# One-shot end: dash/attacks/hurt/ultimate fall back to locomotion;
	# death/kneel hold. Talk loops in the baked set, ends via set_state.
	var frames := _body.sprite_frames
	if frames != null and frames.has_animation(_loaded_anim) and not frames.get_animation_loop(_loaded_anim):
		var dur := float(frames.get_frame_count(_loaded_anim)) \
			/ maxf(frames.get_animation_speed(_loaded_anim), 0.01)
		if _anim_t >= dur and current_action not in ["death", "kneel"]:
			state = State.IDLE
			_set_action("run" if _speed > run_speed_mps else
				"walk" if _speed > 0.15 else "idle", true)
			if current_action == "walk":
				state = State.WALK
			elif current_action == "run":
				state = State.RUN
	_apply_frame()
	# Odd sector on 8-dir art: slight squash sells in-between facing.
	var squash := 0.965 if facing.is_odd_sector() else 1.0
	_body.scale.x = squash
	_shards.scale.x = squash
	var blob_s := 0.82 if state == State.DASH else 1.0 + sin(_time * 1.4) * 0.03 if state == State.IDLE else 1.0
	# Pulse multiplies the ellipse radii, never replaces them with
	# a unit circle (that would undo the EF7 squash every frame).
	_apply_blob_scale(blob_s)


func _on_form_changed(next: int) -> void:
	set_form(next)


func _set_action(action: String, restart: bool = false) -> void:
	if action == current_action and not restart:
		return
	current_action = action
	_anim_t = 0.0
	_refresh_anim(true)


## Point both layers at <action>_<dir8>; phase preserved on switch.
func _refresh_anim(force: bool) -> void:
	var anim := current_action + "_" + facing.name8()
	if not force and anim == _loaded_anim:
		return
	_loaded_anim = anim
	for spr in [_body, _shards]:
		if spr.sprite_frames != null \
				and spr.sprite_frames.has_animation(anim):
			spr.animation = anim
			spr.pause() ## own clock drives frame in _apply_frame


func _apply_frame() -> void:
	var frames := _body.sprite_frames
	if frames == null or not frames.has_animation(_loaded_anim):
		return
	var count := frames.get_frame_count(_loaded_anim)
	var fps := frames.get_animation_speed(_loaded_anim)
	var idx := int(_anim_t * fps)
	idx = idx % count if frames.get_animation_loop(_loaded_anim) \
		else mini(idx, count - 1)
	_body.frame = idx
	# Shard sheet may carry fewer frames than the body for an
	# action; clamp instead of erroring out of range every frame.
	var shard_frames := _shards.sprite_frames
	if shard_frames != null and shard_frames.has_animation(_loaded_anim):
		_shards.frame = mini(idx, shard_frames.get_frame_count(_loaded_anim) - 1)
