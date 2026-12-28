class_name ElyraHd2dController
extends Node3D
## Elyra HD-2D controller, cycle2 retarget: baked 256x384 cell art
## (assets/characters/elyra_ch1, 12 actions x 8 dirs = 96 anims),
## body as a FIXED_Y billboard AnimatedSprite3D in the 3D iso
## town, shards as a separate layer of exactly 12 white 2D
## crystals (CAST8-05 per-crystal nodes; baked sheet fallback).
## Replaces the 640x1024 Skeleton2D/SubViewport rig (2.9 m);
## crystal_field_2d.gd stays for its tests, unused here.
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
##
## CAST8-05 per-crystal shards: 12 separate Sprite3D crystals
## posed from elyra_shard_forms.json (376x12) by
## Hd2dPerCrystalShardLayer, depth-sorted per crystal against
## the body plane. Default ON; the coplanar baked shard sheet
## is the fallback flag (per_crystal_shards=false) and the
## automatic fallback if metadata/single-crystal art is absent
## or unusable (shard_status records which). In per-crystal
## mode the 12 baked shard pages are not loaded (-141 MiB
## base / ~-188 with mips, residency-cycle3 lever). Look
## verdict NOT RUN; QC owed (maker lane).
##
## CAST8-03 damage state (D1/D2 left chassis reveal, LEDGER
## D16 android cues options 1+2: tier 0/full health subtle
## seams, gold ear units, ring irises, sternum port; D1
## (<=50% HP) left chassis reveal begins; D2 (<=25% HP)
## reveal progressed/further exposed; ceramic doll option 3
## NOT chosen; with D15 variant C, black cloth gloves gold
## trim, white crystals never purple): NO D1/D2 art
## exists today, so selection falls back to the base body anim
## and damage_status says so ("d1:fallback_base:idle"). When
## art lands as atlas/elyra_<action>_body_d1.png / _d2.png
## pages (same cell grid) or merged *_d1/*_d2 anims, the body
## layer switches with phase preserved; the shard layer is
## never variant-swapped (exactly 12 crystals invariant).
## Halo arc (LEDGER D17): FULL halo at start, cracks as she
## becomes more human, breaks completely at the end
## (H0-H4, story-permanent, never heal/rest-repaired,
## distinct from the D16 HP chassis reveal above). Halo
## will be a separate layer like the shards, driven by a
## save stage flag via a CAST8-03-style resolver seam --
## NOT implemented here, no halo-stage art exists yet;
## current baked halo reads as H0 (Ch.1). D18: armoured
## legs/thigh boots kept, soft cloth-leg NOT chosen.
## Drive via set_damage_state(0|1|2), set_hp_fraction(frac)
## (<=50% D1, <=25% D2, heal hysteresis), or bind_player's
## health_changed hook. Visual verdict NOT RUN / no art.

const Facing16 := preload("res://scripts/hd2d/facing16.gd")
const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const DamageVariant := preload("res://scripts/hd2d/damage_variant.gd")
const PerCrystalLayer := preload(
	"res://scripts/hd2d/per_crystal_shard_layer.gd")
## Cycle18 residency adoption (flag default ON): body anims
## merge from per-action split SpriteFrames
## (assets/characters/split/elyra_<action>_body_dirhalf_*,
## two half pages) acquired as elyra:<action> groups (form
## attacks share elyra:attack + canonical dual halves; the
## alias .tres speeds are kept via ACTION_SPEC on merge).
## Whole body pages are export-excluded. Flag-off is the
## exact legacy whole-page path (rollback also reverts the
## excludes). Baked shard pages have no planner group and
## are export-excluded: per-crystal is the shipped mode;
## baked fallback remains a dev-tree path only until the
## retire/keep decision lands (cycle16 README).
const ResidencyAdapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
## Residency cycle3 (studio/evidence/residency-cycle3/README.md
## s5a): SpriteFrames are code-built from the existing per-action
## pages instead of loading the two .tres (a .tres load pulls all
## 24 pages / 282 MiB base). Resident group loads at build();
## streamed group (attacks/ultimate/death) loads on demand via
## play_action()/attack_pulse() (sync) or preload_streamed_group()
## (threaded, combat-entry hook for the integrator), and is freed
## by release_streamed_group() on combat exit. The .tres files are
## untouched and remain the spec source mirrored by ACTION_SPEC.
const PAGE_DIR := "res://assets/characters/elyra_ch1/"
const SPLIT_DIR := "res://assets/characters/split/"
const DIRS8: Array[String] = [
	"s", "se", "e", "ne", "n", "nw", "w", "sw"] ## page row order
## action -> [frames per dir, fps, loop]; mirrors both .tres.
const ACTION_SPEC := {
	"idle": [4, 6.0, true], "walk": [4, 8.0, true],
	"run": [4, 12.0, true], "dash": [3, 14.0, false],
	"hurt": [3, 10.0, false], "talk": [4, 6.0, true],
	"attack_dual": [4, 14.0, false],
	"attack_sword": [4, 11.0, false],
	"attack_scythe": [4, 9.0, false],
	"ultimate": [6, 10.0, false], "kneel": [3, 6.0, false],
	"death": [4, 6.0, false],
}
## Locomotion + talk/hurt/kneel: can trigger anywhere, stay resident.
const RESIDENT_ACTIONS: Array[String] = [
	"idle", "walk", "run", "dash", "hurt", "talk", "kneel"]
const STREAMED_ACTIONS: Array[String] = [
	"attack_dual", "attack_sword", "attack_scythe",
	"ultimate", "death"]
## Byte-identical pages share one loaded texture (md5-verified
## 2026-12-28; test_elyra_residency_cycle3 re-hashes the files so
## an art replacement that breaks identity fails loudly instead
## of silently aliasing different art). "layer:action" -> action
## whose page is reused. Saves 36 MiB base when all resident.
const PAGE_ALIAS := {
	"shards:talk": "idle",
	"body:attack_sword": "attack_dual",
	"body:attack_scythe": "attack_dual",
}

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
		if _crystals != null:
			_crystals.set_alpha_threshold(value)
## Contact-blob radius override, m; <= 0 = derive from figure
## height (EnvFit.CONTACT_RADIUS_PER_H) so EF9 scale arms rescale
## the blob with the body instead of leaving it stale.
@export var shadow_radius_m: float = 0.0
@export var run_speed_mps: float = 4.5 ## walk -> run anim threshold
## CAST8-05: true = 12 per-crystal Sprite3D nodes (default);
## false = baked shard sheet fallback. Toggling live swaps
## layers and loads/releases the baked shard pages.
@export var per_crystal_shards: bool = true:
	set(value):
		per_crystal_shards = value
		if _body != null:
			_apply_shard_mode()
			_refresh_anim(true)
			_apply_frame()

var facing := Facing16.new()
var state: int = State.IDLE
var form: int = 0
var assembled: bool = false ## baked shard layer; form picks attack
var using_fallback8: bool = true ## 8-dir rows, 16 sectors
var manual_mode: bool = false ## capture/tests step advance() themselves
var current_action: String = "idle"
## CAST8-03: requested damage tier (0 base, 1 D1, 2 D2), the
## tier actually playing after art fallback, and its honest
## status string (Hd2dDamageVariant.status_for).
var damage_state: int = 0
var damage_tier_used: int = 0
var damage_status: String = "d0:base:idle"
## CAST8-05: "per_crystal" | "baked" (flag off) |
## "baked_fallback" (art/metadata unusable); shard_status is
## the layer's own status string / fallback reason.
var shard_mode: String = "unbuilt"
var shard_status: String = "unbuilt"

var _body: AnimatedSprite3D
var _shards: AnimatedSprite3D ## baked sheet (fallback layer)
var _crystals: PerCrystalLayer ## CAST8-05
var _dir8: String = "s" ## last resolved 8-dir row
var _body_frames: SpriteFrames ## code-built, resident anims first
var _shard_frames: SpriteFrames
var _pages := {} ## "body:idle" -> Texture2D actually held resident
var _pending := {} ## threaded preload: page key -> path
var residency_status: String = "disabled" ## cycle12 adapter
var _residency_acquired := {} ## planner group -> acquire count
var _streamed_loaded: bool = false
var _blob: MeshInstance3D
var _anim_t: float = 0.0 ## seconds into current action
var _speed: float = 0.0
var _time: float = 0.0
var _loaded_anim: String = "" ## base <action>_<dir8> (shards/clock)
var _loaded_body_anim: String = "" ## body anim incl. _d1/_d2 suffix
var _damage_page_absent := {} ## "action:tier" -> true (no page in tree)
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
	_body_frames = _new_frames()
	_shard_frames = _new_frames()
	# CAST8-05: decide the shard mode BEFORE loading resident
	# pages, so per-crystal mode never loads a baked shard page.
	_crystals = PerCrystalLayer.new()
	_crystals.name = "ElyraCrystals"
	_crystals.display_height_m = display_height_m
	_crystals.alpha_threshold = alpha_threshold
	_crystals.set_tint(EnvFit.clamped_tint(_zone_tint,
		_tint_floor))
	add_child(_crystals)
	if per_crystal_shards and _crystals.build():
		shard_mode = "per_crystal"
	elif per_crystal_shards:
		shard_mode = "baked_fallback"
	else:
		shard_mode = "baked"
	shard_status = _crystals.status if shard_mode != "baked" \
		else "baked:flag_off"
	_crystals.visible = shard_mode == "per_crystal"
	for action in RESIDENT_ACTIONS:
		_add_action_anims(action)
	_body = _make_layer("ElyraBillboard", _body_frames, 0)
	_shards = _make_layer("ElyraShards", _shard_frames, 1)
	_shards.visible = shard_mode != "per_crystal"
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
	# Blob band (-10): before telegraph (-5/-4, 121 s6), before default
	# blend; depth test stays on so walls still occlude it.
	_blob.sorting_use_aabb_center = false
	_blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_blob)
	_apply_scale()
	_refresh_anim(true)
	_apply_frame()


func _make_layer(layer_name: String, frames: SpriteFrames,
		order: int) -> AnimatedSprite3D:
	var spr := AnimatedSprite3D.new()
	spr.name = layer_name
	spr.sprite_frames = frames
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


# --- Residency: per-action-group page loading ---------------------

static func split_body_path(action: String) -> String:
	return SPLIT_DIR + "elyra_" + action \
			+ "_body_dirhalf_spriteframes.tres"


static func page_path(layer: String, action: String) -> String:
	var src: String = PAGE_ALIAS.get(layer + ":" + action, action)
	if layer == "body":
		return PAGE_DIR + "atlas/elyra_" + src + "_body.png"
	return PAGE_DIR + "shards/elyra_" + src + "_shards.png"


func _new_frames() -> SpriteFrames:
	var frames := SpriteFrames.new()
	if frames.has_animation("default"):
		frames.remove_animation("default")
	return frames


## Load (or reuse the aliased) page for one layer/action and hold
## the only strong ref in _pages; AtlasTextures point at it.
func _page(layer: String, action: String) -> Texture2D:
	var key := layer + ":" + action
	if _pages.get(key) is Texture2D:
		return _pages[key]
	var adapter = ResidencyAdapter.shared()
	var tex: Texture2D
	if adapter.enabled and layer == "body":
		# Cycle18: body routes through _add_body_split_anims
		# (SpriteFrames over two halves), never a whole page.
		residency_status = "fallback:body_split_route_only"
		return null
	else:
		if adapter.enabled:
			residency_status = "unaccounted_baked_shards"
		tex = load(page_path(layer, action)) as Texture2D
	if tex != null:
		_pages[key] = tex
	return tex


## Add <action>_<dir8> anims (8 dirs x spec frames). CAST8-05:
## in per-crystal mode the baked shard layer gets no anims and
## its pages are never loaded (the -141 MiB lever); the baked
## fallback loads them exactly as before.
func _add_action_anims(action: String) -> void:
	if ResidencyAdapter.shared().enabled:
		_add_body_split_anims(action)
	else:
		_add_layer_anims(_body_frames, "body", action)
	if shard_mode != "per_crystal":
		_add_layer_anims(_shard_frames, "shards", action)


## Cycle18: acquire the action's split SpriteFrames as its
## elyra:<action> group and merge its 8-dir anims into the
## code-built body frames. Form attacks share one group +
## canonical halves, so the held .tres may be named for a
## sibling form: source anims are located by form prefix
## and re-homed under this action at ACTION_SPEC speed/loop
## (alias .tres speeds 14/11/9 preserved). The held
## SpriteFrames stays in _pages so its half pages stay
## resident and counted; release drops it.
func _add_body_split_anims(action: String) -> void:
	if _body_frames.has_animation(action + "_s"):
		return
	var adapter = ResidencyAdapter.shared()
	var gid := ResidencyAdapter.elyra_group(action)
	var held := _pages.get("body:" + action) as SpriteFrames
	if held == null:
		held = adapter.acquire_blocking(
				gid, split_body_path(action)) as SpriteFrames
		if held == null:
			residency_status = "fallback:" + String(
					adapter.failures.get(gid, "acquire_failed"))
			return
		_residency_acquired[gid] = \
				int(_residency_acquired.get(gid, 0)) + 1
		_pages["body:" + action] = held
		residency_status = "bound:" + gid \
				+ (":over_budget" if bool(adapter.last_plan.get(
						"over_budget", false)) else "")
	var src_action := ""
	for candidate in [action] + FORM_ATTACKS:
		if held.has_animation(candidate + "_s"):
			src_action = candidate
			break
	if src_action == "":
		residency_status = "fallback:split_anims_missing:" + action
		return
	var spec: Array = ACTION_SPEC[action]
	for dir8 in DIRS8:
		var anim := action + "_" + dir8
		var src := src_action + "_" + dir8
		if _body_frames.has_animation(anim):
			continue
		_body_frames.add_animation(anim)
		_body_frames.set_animation_speed(anim, float(spec[1]))
		_body_frames.set_animation_loop(anim, bool(spec[2]))
		for i in held.get_frame_count(src):
			_body_frames.add_frame(
					anim, held.get_frame_texture(src, i))


func _add_layer_anims(frames: SpriteFrames, layer: String,
		action: String) -> void:
	var spec: Array = ACTION_SPEC[action]
	var tex := _page(layer, action)
	if tex == null:
		return
	for row in DIRS8.size():
		var anim := action + "_" + DIRS8[row]
		if frames.has_animation(anim):
			continue
		frames.add_animation(anim)
		frames.set_animation_speed(anim, float(spec[1]))
		frames.set_animation_loop(anim, bool(spec[2]))
		for col in int(spec[0]):
			var at := AtlasTexture.new()
			at.atlas = tex
			at.region = Rect2(col * CELL.x, row * CELL.y,
					CELL.x, CELL.y)
			frames.add_frame(anim, at)


## CAST8-05 live mode swap (per_crystal_shards setter). Going
## per-crystal releases every baked shard page/anim; going
## baked loads shard anims for resident + already-loaded
## streamed actions. If the per-crystal layer cannot build
## (art/metadata absent) the baked sheet stays, recorded as
## baked_fallback -- never a shard-less Elyra.
func _apply_shard_mode() -> void:
	if per_crystal_shards:
		if _crystals.build():
			shard_mode = "per_crystal"
			for action in ACTIONS:
				for dir8 in DIRS8:
					var anim := action + "_" + dir8
					if _shard_frames.has_animation(anim):
						_shard_frames.remove_animation(anim)
				_pages.erase("shards:" + action)
		else:
			shard_mode = "baked_fallback"
	else:
		shard_mode = "baked"
	if shard_mode != "per_crystal":
		for action in ACTIONS:
			if action in RESIDENT_ACTIONS or _body_frames \
					.has_animation(action + "_s"):
				_add_layer_anims(_shard_frames, "shards", action)
	shard_status = _crystals.status if shard_mode != "baked" \
		else "baked:flag_off"
	_crystals.visible = shard_mode == "per_crystal"
	_shards.visible = shard_mode != "per_crystal"


func is_action_loaded(action: String) -> bool:
	if _body_frames == null or not _body_frames.has_animation(
			action + "_s"):
		return false
	# CAST8-05: per-crystal poses come from metadata, so the
	# body anim alone means the action resolves.
	return shard_mode == "per_crystal" or _shard_frames \
		.has_animation(action + "_s")


## Sync-load a streamed action (combat/death beat must not wait).
## No-op for resident actions. Returns anim resolvability.
func ensure_action_loaded(action: String) -> bool:
	build()
	if action not in ACTIONS:
		return false
	if not is_action_loaded(action):
		# A threaded preload may hold the pages; collect it first
		# so we never double-load (load_threaded_get blocks).
		_collect_pending(true, action)
		if not is_action_loaded(action):
			_add_action_anims(action)
		if action in STREAMED_ACTIONS:
			_streamed_loaded = _all_streamed_loaded()
	return is_action_loaded(action)


func _all_streamed_loaded() -> bool:
	for action in STREAMED_ACTIONS:
		if not is_action_loaded(action):
			return false
	return true


## Threaded preload of the whole streamed group; call on combat
## entry. Poll happens in advance(); play_action still sync-loads
## if a beat lands before the preload finishes.
func preload_streamed_group() -> void:
	build()
	if _streamed_loaded:
		return
	var adapter = ResidencyAdapter.shared()
	if adapter.enabled and shard_mode == "per_crystal":
		# Non-pinned planner request: groups that fit start
		# threaded loads via the adapter; deferred groups are
		# recorded, not requested (ensure_action_loaded still
		# pinned-acquires on a combat beat, flagged if over).
		var wanted: Array = []
		var paths := {}
		for action in STREAMED_ACTIONS:
			var gid := ResidencyAdapter.elyra_group(action)
			if gid not in wanted and not _pages.has(
					"body:" + action):
				wanted.append(gid)
				paths[gid] = split_body_path(action)
		var plan: Dictionary = adapter.request(wanted, [], paths)
		residency_status = "preload:threaded=%s deferred=%s" % [
				str(plan["threaded"]), str(plan["deferred"])]
		return
	for action in STREAMED_ACTIONS:
		# CAST8-05: no baked shard pages to preload per-crystal.
		var layers := ["body"] if shard_mode == "per_crystal" \
			else ["body", "shards"]
		for layer in layers:
			var key: String = layer + ":" + action
			if _pages.has(key) or _pending.has(key):
				continue
			var path := page_path(layer, action)
			if ResourceLoader.load_threaded_request(path) == OK:
				_pending[key] = path


func _collect_pending(blocking: bool, only_action: String = "") -> void:
	var adapter = ResidencyAdapter.shared()
	if adapter.enabled and shard_mode == "per_crystal":
		adapter.poll(4)
		for action in STREAMED_ACTIONS:
			var gid := ResidencyAdapter.elyra_group(action)
			if adapter.is_held(gid) \
					and not is_action_loaded(action):
				# Merge via _add_body_split_anims so each
				# action takes its own acquire ref (form
				# attacks share the held .tres + halves;
				# release counts stay exact).
				_add_action_anims(action)
		_streamed_loaded = _all_streamed_loaded()
	if _pending.is_empty():
		return
	for key in _pending.keys():
		if blocking and only_action != "" \
				and not key.ends_with(":" + only_action):
			continue ## a beat waits only for its own pages
		var path: String = _pending[key]
		var status := ResourceLoader.load_threaded_get_status(path)
		if status == ResourceLoader.THREAD_LOAD_LOADED or blocking:
			var tex := ResourceLoader.load_threaded_get(path) \
					as Texture2D
			if tex != null:
				_pages[key] = tex
			_pending.erase(key)
		elif status == ResourceLoader.THREAD_LOAD_FAILED \
				or status == ResourceLoader.THREAD_LOAD_INVALID_RESOURCE:
			_pending.erase(key) ## sync path in ensure_* retries
	if _pending.is_empty():
		for action in STREAMED_ACTIONS:
			if not is_action_loaded(action) \
					and _pages.has("body:" + action) \
					and (shard_mode == "per_crystal" \
					or _pages.has("shards:" + action)):
				_add_action_anims(action)
		_streamed_loaded = _all_streamed_loaded()
		_refresh_anim(true)


## Free the streamed group (combat exit). Refused while a streamed
## action is on screen or a preload is in flight, so the visible
## anim can never lose its pages. Dropping _pages + anim refs is
## the release; whether the loader cache/VRAM actually returns
## the memory is device NOT RUN (residency-cycle3 s5a).
func release_streamed_group() -> bool:
	if current_action in STREAMED_ACTIONS or not _pending.is_empty():
		return false
	for action in STREAMED_ACTIONS:
		for frames in [_body_frames, _shard_frames]:
			if frames == null:
				continue
			for dir8 in DIRS8:
				var anim := action + "_" + dir8
				if frames.has_animation(anim):
					frames.remove_animation(anim)
				# CAST8-03 variant anims ride the streamed
				# group too; re-ensured on next play.
				for tier in [1, 2]:
					var vanim := anim + DamageVariant.suffix(tier)
					if frames.has_animation(vanim):
						frames.remove_animation(vanim)
		_pages.erase("body:" + action)
		_pages.erase("shards:" + action)
		_pages.erase("body_d1:" + action)
		_pages.erase("body_d2:" + action)
	_streamed_loaded = false
	# Cycle12: drop planner refs acquired for streamed groups
	# (attack aliases share one group; counts are exact).
	var adapter = ResidencyAdapter.shared()
	if adapter.enabled:
		for action in STREAMED_ACTIONS:
			var gid := ResidencyAdapter.elyra_group(action)
			var n := int(_residency_acquired.get(gid, 0))
			for i in n:
				adapter.release(gid)
			_residency_acquired.erase(gid)
		residency_status = "streamed_released"
	return true


## Distinct page textures held (aliased actions share one).
## CAST8-05: the one single-crystal texture counts in
## per-crystal mode, in place of the 12 baked shard pages.
func resident_page_count() -> int:
	var seen := {}
	for key in _pages:
		for tex in _held_textures(_pages[key]):
			seen[tex.resource_path] = true
	if shard_mode == "per_crystal":
		seen[_crystals.texture_path] = true
	return seen.size()


## Distinct page textures behind a _pages entry: a legacy
## Texture2D, or the half pages under a split SpriteFrames.
func _held_textures(entry: Variant) -> Array:
	var out: Array = []
	if entry is Texture2D:
		out.append(entry)
	elif entry is SpriteFrames:
		var seen := {}
		var frames := entry as SpriteFrames
		for anim in frames.get_animation_names():
			for i in frames.get_frame_count(anim):
				var tex := frames.get_frame_texture(anim, i)
				if tex is AtlasTexture:
					tex = (tex as AtlasTexture).atlas
				if tex != null and not seen.has(
						tex.resource_path):
					seen[tex.resource_path] = true
					out.append(tex)
	return out


## Decoded RGBA MiB of held pages (w*h*4, audit model; mip
## overhead ~+33% on these pages is NOT included -- estimate).
func resident_mib_estimate() -> float:
	var seen := {}
	var bytes := 0.0
	for key in _pages:
		for tex in _held_textures(_pages[key]):
			if seen.has(tex.resource_path):
				continue
			seen[tex.resource_path] = true
			var size: Vector2 = tex.get_size()
			bytes += size.x * size.y * 4.0
	var mib := bytes / 1048576.0
	if shard_mode == "per_crystal":
		mib += _crystals.texture_mib_estimate()
	return mib


func _apply_scale() -> void:
	var px := display_height_m / float(CELL.y)
	for spr in [_body, _shards]:
		if spr != null:
			spr.pixel_size = px
	if _crystals != null:
		_crystals.set_display_height_m(display_height_m)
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
	if _crystals != null:
		_crystals.set_tint(tint)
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
	if _crystals != null:
		_crystals.set_shaded(on)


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
	# CAST8-03: HP drives D1/D2 selection (health_changed
	# carries hp+max, no polling). Initial sync if the player
	# exposes hp and a max (max_hp var or MAX_HP const).
	if player.has_signal("health_changed") \
			and not player.is_connected("health_changed",
					_on_health_changed):
		player.connect("health_changed", _on_health_changed)
	var hp_now: Variant = player.get("hp")
	var hp_max: Variant = player.get("max_hp")
	if hp_max == null:
		hp_max = player.get("MAX_HP")
	if hp_now != null and hp_max != null:
		set_health(float(hp_now), float(hp_max))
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
	if _player != null and is_instance_valid(_player):
		if _player.is_connected("form_changed", _on_form_changed):
			_player.disconnect("form_changed", _on_form_changed)
		if _player.has_signal("health_changed") \
				and _player.is_connected("health_changed",
						_on_health_changed):
			_player.disconnect("health_changed",
					_on_health_changed)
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


## CAST8-03: request damage tier 0|1|2 (D1/D2 left chassis
## reveal per LEDGER D16; see header mapping).
## Switches the body anim only if variant art for the current
## action is present; otherwise base keeps playing and the
## returned damage_status records the fallback. Phase (_anim_t)
## is preserved: a tier change never restarts the clip, and
## the shard layer / crystal count are untouched.
func set_damage_state(tier: int) -> String:
	build()
	damage_state = clampi(tier, 0, 2)
	_refresh_anim(true)
	_apply_frame()
	return damage_status


## CAST8-03: HP-fraction drive with hysteresis (<=50% D1,
## <=25% D2; heal must clear threshold+5% to step back down).
## Returns the resulting requested tier.
func set_hp_fraction(frac: float) -> int:
	set_damage_state(DamageVariant.tier_for(frac, damage_state))
	return damage_state


func set_health(hp: float, max_hp: float) -> int:
	return set_hp_fraction(DamageVariant.frac_of(hp, max_hp))


func _on_health_changed(hp: float, max_hp: float) -> void:
	set_health(hp, max_hp)


## CAST8-03 art seam: merge *_d1/*_d2 anims from an overlay
## SpriteFrames (the .tres route, if D1/D2 art lands that way
## instead of body pages) into the body frames. Returns anims
## copied; base/shard anims in the overlay are ignored.
func merge_damage_variant_frames(overlay: SpriteFrames) -> int:
	build()
	var copied := DamageVariant.merge_variant_anims(
			_body_frames, overlay, DIRS8)
	if copied > 0:
		_refresh_anim(true)
		_apply_frame()
	return copied


## Body page path for a damage tier (art-ticket contract).
static func damage_page_path(action: String, tier: int) -> String:
	return PAGE_DIR + "atlas/elyra_" + action + "_body" \
			+ DamageVariant.suffix(tier) + ".png"


## Load the D1/D2 body page for one action IF it exists in the
## tree and build its 8-dir anims (base spec fps/loop/frames).
## Absent page is cached and reported via fallback status;
## never loads/invents a substitute texture.
func _ensure_damage_page(action: String, tier: int) -> bool:
	if DamageVariant.has_variant_state(_body_frames, action,
			tier, DIRS8):
		return true
	var key := action + ":" + str(tier)
	if _damage_page_absent.has(key):
		return false
	var path := damage_page_path(action, tier)
	if not ResourceLoader.exists(path):
		_damage_page_absent[key] = true
		return false
	var tex := load(path) as Texture2D
	if tex == null:
		_damage_page_absent[key] = true
		return false
	_pages["body" + DamageVariant.suffix(tier) + ":" + action] = tex
	var spec: Array = ACTION_SPEC[action]
	for row in DIRS8.size():
		var anim := action + "_" + DIRS8[row] \
				+ DamageVariant.suffix(tier)
		if _body_frames.has_animation(anim):
			continue
		_body_frames.add_animation(anim)
		_body_frames.set_animation_speed(anim, float(spec[1]))
		_body_frames.set_animation_loop(anim, bool(spec[2]))
		for col in int(spec[0]):
			var at := AtlasTexture.new()
			at.atlas = tex
			at.region = Rect2(col * CELL.x, row * CELL.y,
					CELL.x, CELL.y)
			_body_frames.add_frame(anim, at)
	return DamageVariant.has_variant_state(_body_frames, action,
			tier, DIRS8)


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
## shard layer failed to load (main keeps 3D fallback).
## CAST8-05: per-crystal mode counts the 12 crystal nodes;
## baked/fallback counts the baked sheet as before.
func crystal_count() -> int:
	build()
	if shard_mode == "per_crystal":
		return _crystals.crystal_count()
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
	_collect_pending(false) ## threaded streamed-group preload
	_time += delta
	_anim_t += delta
	_refresh_anim(false)
	# One-shot end: dash/attacks/hurt/ultimate fall back to locomotion;
	# death/kneel hold. Talk loops in the baked set, ends via set_state.
	var frames := _body.sprite_frames
	var body_anim := _loaded_body_anim if _loaded_body_anim != "" \
			else _loaded_anim
	if frames != null and frames.has_animation(body_anim) and not frames.get_animation_loop(body_anim):
		var dur := float(frames.get_frame_count(body_anim)) \
			/ maxf(frames.get_animation_speed(body_anim), 0.01)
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
	if _crystals != null:
		_crystals.set_squash(squash)
	var blob_s := 0.82 if state == State.DASH else 1.0 + sin(_time * 1.4) * 0.03 if state == State.IDLE else 1.0
	# Pulse multiplies the ellipse radii, never replaces them with
	# a unit circle (that would undo the EF7 squash every frame).
	_apply_blob_scale(blob_s)


func _on_form_changed(next: int) -> void:
	set_form(next)


func _set_action(action: String, restart: bool = false) -> void:
	if action == current_action and not restart:
		return
	ensure_action_loaded(action) ## streamed beats load on demand
	current_action = action
	_anim_t = 0.0
	_refresh_anim(true)


## Point body at <action>_<dir8>[_d1|_d2] (CAST8-03 resolver:
## variant only if its art is present, else tier-by-tier base
## fallback recorded in damage_status) and shards at the base
## anim always. Phase preserved on every switch.
func _refresh_anim(force: bool) -> void:
	var dir8 := facing.name8()
	_dir8 = dir8
	var anim := current_action + "_" + dir8
	if damage_state > 0 and _body_frames != null:
		# Page route: load D2 page if present, else D1 page,
		# so fallback can land on D1 instead of straight base.
		for tier in range(damage_state, 0, -1):
			if _ensure_damage_page(current_action, tier):
				break
	var resolved := DamageVariant.resolve_state_anim(
			_body_frames, current_action, dir8, damage_state,
			DIRS8)
	var body_anim := String(resolved["anim"])
	damage_tier_used = int(resolved["tier_used"])
	damage_status = DamageVariant.status_for(current_action,
			damage_state, damage_tier_used)
	if not force and anim == _loaded_anim \
			and body_anim == _loaded_body_anim:
		return
	_loaded_anim = anim
	_loaded_body_anim = body_anim
	if _body.sprite_frames != null \
			and _body.sprite_frames.has_animation(body_anim):
		_body.animation = body_anim
		_body.pause() ## own clock drives frame in _apply_frame
	if _shards.sprite_frames != null \
			and _shards.sprite_frames.has_animation(anim):
		_shards.animation = anim
		_shards.pause()


func _apply_frame() -> void:
	var frames := _body.sprite_frames
	var body_anim := _loaded_body_anim if _loaded_body_anim != "" \
			else _loaded_anim
	if frames == null or not frames.has_animation(body_anim):
		return
	var count := frames.get_frame_count(body_anim)
	var fps := frames.get_animation_speed(body_anim)
	var idx := int(_anim_t * fps)
	idx = idx % count if frames.get_animation_loop(body_anim) \
		else mini(idx, count - 1)
	_body.frame = idx
	if shard_mode == "per_crystal":
		# CAST8-05: pose the 12 crystals from metadata for this
		# action/dir/frame (form assembly poses included);
		# frame clamped to the action's spec count.
		var spec_frames := int(ACTION_SPEC[current_action][0])
		_crystals.set_pose(current_action, _dir8,
			mini(idx, spec_frames - 1))
		shard_status = _crystals.status
		return
	# Shard sheet may carry fewer frames than the body for an
	# action; clamp instead of erroring out of range every frame.
	var shard_frames := _shards.sprite_frames
	if shard_frames != null and shard_frames.has_animation(_loaded_anim):
		_shards.frame = mini(idx, shard_frames.get_frame_count(_loaded_anim) - 1)
