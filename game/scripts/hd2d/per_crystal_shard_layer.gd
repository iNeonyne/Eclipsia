class_name Hd2dPerCrystalShardLayer
extends Node3D
## CAST8-05: Elyra's 12 crystals as 12 separate Sprite3D nodes,
## posed per action/dir/frame from the landed shard metadata
## (elyra_shard_forms.json, 376 entries x 12, via
## Hd2dShardMetadata.frame_specs) with one single-crystal
## texture. Replaces the coplanar baked shard sheet in the
## controller (residency lever: the 12 baked shard pages,
## 141 MiB base / ~188 with mips, are not loaded in this mode);
## the baked sheet stays as the controller's fallback flag.
##
## Art inventory (2026-12-28, this lane): single-crystal art
## EXISTS in the current set: elyra_ch1/shards/
## crystal_shard_2d.png (44x88 palette + tRNS transparency,
## alpha bbox 38x85 -- the cast8dir audit's "no alpha channel"
## is the palette encoding, runtime alpha is real and the
## alpha check below verifies it). Fallback candidate:
## elyra_hd2d_8dir/crystal_shard_2d.png (128x128 RGBA, the
## file crystal_field_2d already uses). One variant for all 12 shards: metadata v2
## fields (variant/depth_band/alpha/emissive) are absent from
## the shipped JSON, so variant is uniform and depth is
## DERIVED (see derived_depth_m), never claimed authored.
## Metadata poses are also identical across dirs for most
## actions (measured: only walk varies by dir); poses are
## consumed as authored, dir variation is not invented here.
##
## Placement: feet pivot at the layer origin, cell px mapped
## along the locked iso camera's screen-right axis
## (Facing16.SCREEN_RIGHT) and world up, at the body's
## px-per-metre. Nodes are manually oriented (screen-right /
## up / camera-normal basis, rotated in-plane by rot_deg)
## instead of BILLBOARD_FIXED_Y, because billboarding drops
## the in-plane rotation the metadata carries. Depth sorting
## is real geometry: each crystal is offset along the camera
## normal by its depth (front > 0 toward camera), so the
## alpha-scissor depth test occludes it against the body
## plane, and sorting_offset mirrors the same value.
## Assumes the locked iso camera yaw; a camera-yaw change
## must re-pose via set_screen_axes().
##
## Look verdict NOT RUN (Neonyne); maker lane, QC owed.

const ShardMeta := preload("res://scripts/hd2d/shard_metadata.gd")
const Facing16 := preload("res://scripts/hd2d/facing16.gd")
const EnvFit := preload("res://scripts/hd2d/env_fit.gd")

const COUNT := 12
## Candidate single-crystal textures, current set first.
## Each must pass the alpha check; a future re-export that
## loses transparency is rejected, not drawn opaque.
const TEXTURE_CANDIDATES: Array[String] = [
	"res://assets/characters/elyra_ch1/shards/crystal_shard_2d.png",
	"res://assets/characters/elyra_hd2d_8dir/crystal_shard_2d.png",
]
## Crystal height in cell px at metadata scale 1.0. Measured
## from the baked idle sheet: largest shard component 17x38 px
## at scale 1.1, so ~34 px at scale 1.0 keeps per-crystal
## size parity with the baked sheet it replaces.
const BASE_HEIGHT_PX := 34.0
const DEPTH_FRONT_M := 0.05 ## authored/assembled front band
const DEPTH_BACK_M := -0.05 ## authored back band
const DEPTH_MAX_M := 0.06 ## derived-depth clamp, |offset| cap
## Assembled-form actions: the form sits in front of the body
## plane (weapon reach, unclipped), whatever the cell y says.
const FRONT_ACTIONS: Array[String] = [
	"attack_dual", "attack_sword", "attack_scythe", "ultimate"]
## Facing term of derived depth: ring behind the body when she
## faces away (n), in front when she faces the camera (s).
const DIR_DEPTH_M := {
	"s": 0.02, "se": 0.012, "sw": 0.012, "e": 0.0, "w": 0.0,
	"ne": -0.025, "nw": -0.025, "n": -0.04,
}

var display_height_m: float = 2.07 ## cell height, body parity
var alpha_threshold: float = 0.5
var status: String = "unbuilt"
var texture_path: String = "" ## candidate actually in use
var rejected: Array[String] = [] ## "path:reason" per reject
var metadata_warnings: Array[String] = []

var _data: Dictionary = {}
var _texture: Texture2D = null
var _nodes: Array[Sprite3D] = []
var _specs: Array[Dictionary] = [] ## last applied pose specs
var _depths: Array[float] = []
var _pose_key: String = ""
var _squash: float = 1.0 ## odd-sector in-between facing
var _tint := Color.WHITE
var _shaded: bool = false
var _screen_right := Facing16.SCREEN_RIGHT
var _ready_ok: bool = false


## Load shipped metadata + first usable candidate texture.
## Returns false (status says why) if either is absent/invalid;
## the caller then falls back to the baked shard sheet.
func build() -> bool:
	if _ready_ok:
		return true
	var data := ShardMeta.load_json()
	if data.is_empty():
		status = "fallback:metadata_missing_or_unparseable"
		return false
	var tex: Texture2D = null
	for path in TEXTURE_CANDIDATES:
		if not ResourceLoader.exists(path):
			rejected.append(path + ":absent")
			continue
		var cand := load(path) as Texture2D
		var reason := texture_reject_reason(cand)
		if reason != "":
			rejected.append(path + ":" + reason)
			continue
		tex = cand
		texture_path = path
		break
	if tex == null:
		status = "fallback:no_usable_single_crystal_texture"
		return false
	return build_with(data, tex)


## Injectable build (tests / future variant sets). Validates
## the metadata table and texture alpha before committing;
## on failure no nodes are created and status names the cause.
func build_with(data: Dictionary, tex: Texture2D) -> bool:
	if _ready_ok:
		return true
	var report := ShardMeta.validate(data)
	metadata_warnings.assign(report["warnings"])
	if not bool(report["ok"]):
		var errors: Array = report["errors"]
		status = "fallback:metadata_invalid:" \
			+ String(errors[0]) if not errors.is_empty() \
			else "fallback:metadata_invalid"
		return false
	var reason := texture_reject_reason(tex)
	if reason != "":
		status = "fallback:texture_" + reason
		return false
	_data = data
	_texture = tex
	if texture_path == "":
		texture_path = tex.resource_path
	for i in COUNT:
		var spr := Sprite3D.new()
		spr.name = "Crystal%02d" % i
		spr.texture = tex
		# Manual orientation (see header): no billboard, so the
		# metadata in-plane rotation survives.
		spr.billboard = BaseMaterial3D.BILLBOARD_DISABLED
		spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		spr.alpha_scissor_threshold = alpha_threshold
		spr.shaded = _shaded
		spr.double_sided = false
		spr.texture_filter = \
			BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		spr.render_priority = EnvFit.PRIORITY_BODY
		spr.sorting_use_aabb_center = false
		spr.cast_shadow = \
			GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(spr)
		_nodes.append(spr)
		_depths.append(0.0)
	_ready_ok = true
	status = "per_crystal:" + texture_path
	# Pose immediately so a built layer is never 12 crystals
	# stacked at the origin for a frame.
	set_pose("idle", "s", 0)
	return true


func is_ready() -> bool:
	return _ready_ok


func crystal_count() -> int:
	return _nodes.size() if _ready_ok else 0


func visible_crystal_count() -> int:
	var n := 0
	for spr in _nodes:
		if spr.visible:
			n += 1
	return n


func crystal_node(i: int) -> Sprite3D:
	return _nodes[i] if i >= 0 and i < _nodes.size() else null


func depth_m(i: int) -> float:
	return _depths[i] if i >= 0 and i < _depths.size() else 0.0


func pose_key() -> String:
	return _pose_key


func last_specs() -> Array[Dictionary]:
	return _specs


## Why a texture cannot serve as a scissor crystal, "" if it
## can. No-alpha art would render as an opaque rectangle
## under alpha-scissor, so it is rejected, not drawn.
static func texture_reject_reason(tex: Texture2D) -> String:
	if tex == null:
		return "null"
	var img := tex.get_image()
	if img == null or img.is_empty():
		return "no_image"
	if img.detect_alpha() == Image.ALPHA_NONE:
		return "no_alpha"
	return ""


## Depth (m along camera normal, + toward camera) for one
## crystal. Authored v2 depth_band wins when present; until
## that metadata lands the depth is derived: assembled forms
## in front, otherwise cell-y (lower in cell = nearer) plus a
## facing term (ring behind the body in n, front in s).
## Derived values are a rendering rule, not authored art.
static func derived_depth_m(action: String, dir8: String,
		cell_y: float, authored_band: String) -> float:
	match authored_band:
		"front":
			return DEPTH_FRONT_M
		"back":
			return DEPTH_BACK_M
		"body", "mid":
			return 0.0
	if action in FRONT_ACTIONS:
		return DEPTH_FRONT_M
	var y_term := clampf((cell_y - 192.0) / 160.0, -1.0, 1.0) \
		* 0.035
	var dir_term := float(DIR_DEPTH_M.get(dir8, 0.0))
	return clampf(y_term + dir_term, -DEPTH_MAX_M, DEPTH_MAX_M)


## Apply one metadata pose: exactly 12 crystals, positions /
## rotations / scales / depths from frame_specs. Returns
## false and keeps the previous pose if the entry is missing
## or does not carry exactly 12 shards.
func set_pose(action: String, dir8: String, frame: int) -> bool:
	if not _ready_ok:
		return false
	var key := ShardMeta.make_key(action, dir8, frame)
	if key == _pose_key:
		return true
	var specs := ShardMeta.frame_specs(_data, action, dir8, frame)
	if specs.size() != COUNT:
		status = "pose_missing:" + key
		return false
	_specs = specs
	_pose_key = key
	status = "per_crystal:" + texture_path
	_apply_pose(action, dir8)
	return true


func _apply_pose(action: String, dir8: String) -> void:
	if _specs.is_empty():
		return
	var px_m := display_height_m / float(ShardMeta.CELL.y)
	var normal := _screen_right.cross(Vector3.UP).normalized()
	var tex_h := maxf(float(_texture.get_height()), 1.0)
	for spec in _specs:
		var i := int(spec["i"])
		if i < 0 or i >= COUNT:
			continue
		var spr := _nodes[i]
		var rel: Vector2 = spec["feet_rel_px"]
		var depth := derived_depth_m(action, dir8,
			float((spec["cell_pos"] as Vector2).y),
			String(spec["depth_band"]))
		_depths[i] = depth
		spr.position = _screen_right * (rel.x * px_m * _squash) \
			+ Vector3.UP * (rel.y * px_m) + normal * depth
		# In-plane rotation: metadata rot_deg is clockwise in
		# cell space (y down); the crystal's long axis (local
		# +Y of the texture) must point along it on screen.
		var th := deg_to_rad(float(spec["rot_deg"]))
		var right := (_screen_right * cos(th)
			- Vector3.UP * sin(th)) * _squash
		var up := _screen_right * sin(th) + Vector3.UP * cos(th)
		spr.transform.basis = Basis(right, up, normal)
		spr.pixel_size = px_m * BASE_HEIGHT_PX \
			* float(spec["scale"]) / tex_h
		spr.sorting_offset = depth
		var tint := _tint
		tint.a *= float(spec["alpha"])
		var glow := float(spec["emissive"])
		if glow > 0.0:
			tint = Color(tint.r + glow, tint.g + glow,
				tint.b + glow, tint.a)
		spr.modulate = tint
		spr.visible = true


## Re-pose after a scale/squash/axis change without needing a
## new metadata entry.
func _reapply() -> void:
	if _pose_key == "":
		return
	var parsed := ShardMeta.parse_key(_pose_key)
	_apply_pose(String(parsed.get("action", "idle")),
		String(parsed.get("dir", "s")))


func set_display_height_m(value: float) -> void:
	display_height_m = value
	_reapply()


func set_squash(value: float) -> void:
	if is_equal_approx(value, _squash):
		return
	_squash = value
	_reapply()


func set_tint(tint: Color) -> void:
	_tint = tint
	_reapply()


func set_shaded(on: bool) -> void:
	_shaded = on
	for spr in _nodes:
		spr.shaded = on


func set_alpha_threshold(value: float) -> void:
	alpha_threshold = value
	for spr in _nodes:
		spr.alpha_scissor_threshold = value


## Locked-camera assumption made explicit: if the iso yaw ever
## changes, the integrator passes the new screen-right axis.
func set_screen_right(right: Vector3) -> void:
	var flat := Vector3(right.x, 0.0, right.z)
	if flat.length_squared() < 0.0001:
		return
	_screen_right = flat.normalized()
	_reapply()


## Decoded RGBA MiB of the one crystal texture (audit model).
func texture_mib_estimate() -> float:
	if _texture == null:
		return 0.0
	var size := _texture.get_size()
	return size.x * size.y * 4.0 / 1048576.0
