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
@export var alpha_threshold: float = 0.5
@export var shadow_radius_m: float = 0.34 ## blob, scaled to 1.88 m figure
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


func _ready() -> void:
	build()


func build() -> void:
	if _body != null:
		return
	_body = _make_layer("ElyraBillboard", BODY_FRAMES, 0)
	_shards = _make_layer("ElyraShards", SHARD_FRAMES, 1)
	# Contact blob: sells exact feet for telegraphs/dodging.
	_blob = MeshInstance3D.new()
	_blob.name = "ContactShadow"
	var disc := CylinderMesh.new()
	disc.top_radius = shadow_radius_m
	disc.bottom_radius = shadow_radius_m
	disc.height = 0.02
	disc.radial_segments = 28
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0, 0, 0, 0.38)
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	disc.material = mat
	_blob.mesh = disc
	_blob.position.y = 0.05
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
	spr.render_priority = order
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
	if next == state and next != State.DASH:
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
	if frames != null and not frames.get_animation_loop(_loaded_anim):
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
	var blob_s := 0.82 if state == State.DASH else \
		1.0 + sin(_time * 1.4) * 0.03 if state == State.IDLE else 1.0
	_blob.scale = Vector3(blob_s, 1.0, blob_s)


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
	_shards.frame = idx
