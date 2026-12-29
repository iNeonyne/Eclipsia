class_name EnemySpriteLayer
extends Node3D
## CAST8-01 (P0): 8-direction HD-2D sprite body for combat
## enemies, replacing the 3D capsule + crystal dressing ONLY
## when the mapped cast_ch1 core8dir set loads and validates.
## Missing/invalid art => capsule stays visible, status says
## why, never an invisible enemy (same fallback contract as
## NpcSpriteLayer / the Elyra HD2D hook).
##
## Bind rule (decision, CAST8-01): idle+walk must be complete
## 8-dir at cell 256x384 or the whole set falls back to the
## capsule. attack/hurt/death are used only when complete
## 8-dir; a partial/absent optional state falls back to the
## locomotion anim for that state (recorded in status), never
## a capsule pop mid-fight and never invented art. Sets today
## (cycle19): all 8 carry the full idle4 walk6 attack7 hurt2
## death5 8-dir (battlefield_brute/pool_acolyte/standard_
## remnant/corrupted_remnant_boss attack/hurt/death landed
## from the cycle18 cast-fix candidate; look NOT RUN).
##
## CAST8-03 damage tiers: generic <=50% HP tier 1, <=25%
## tier 2; boss <=66% / <=33% (121 s4 phases, cycle7 D1 fix),
## heal hysteresis +5% both. Resolved per played visual state
## against <state>_<dir>_d1/_d2 anims IF the bound set (or a
## merged <id>_damage_spriteframes.tres overlay set) carries
## the full 8 dirs. No overlay art exists today, so tiers
## fall back to base and damage_status says so
## ("d1:fallback_base:idle"); nothing is faked or tinted
## into a fake crack overlay. Tier changes preserve the
## animation frame (no restart). Visual verdict NOT RUN.
##
## Boss phases: corrupted_remnant_boss_phases_spriteframes
## carries p2/p3 idle/walk/attack/hurt/death SINGLE-direction
## only (audit cast8dir-cycle3). Swapping to it would break
## 8-dir facing, so phase changes are recorded, not faked:
## the core8dir set stays bound for every phase until an
## 8-dir phase set lands (CAST8-03 art ticket).
##
## Scale: ONE shared pixel_size = display_height_m / 384,
## feet baseline ground_y=368, sprite node y = 176*pixel_size
## above the enemy ground point (NpcSpriteLayer/Elyra rule).
## The dummy node carries archetype scale (0.9-1.9); this
## layer counter-scales by 1/scale so the world pixel_size is
## shared and figure size comes from the cell art, never a
## per-archetype pixel_size. display_height_m defaults to
## the provisional 2.07 cell (main_3d ELYRA_DISPLAY_CELL_M);
## the spawn path passes main's const so the A/B lock flips
## one place. Feet baseline of cast_ch1 enemy atlases is
## unverified (audit) — 368 assumed, capture NOT RUN.
##
## Facing: sector8 screen-relative like NpcSpriteLayer
## (s = toward viewer, e = screen-right at iso yaw 45),
## hysteresis 5 deg past the 22.5 boundary (contract 121 s2).
## Sector is frozen through WINDUP/ACTIVE/RECOVERY/DEAD so the attack
## pose holds through the telegraph instead of restarting
## per sector step. The EF7 contact blob counter-rotates
## against the dummy's yaw (_align_blob) so its ellipse stays
## iso-aligned in world space, never facing-rotated.

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const DamageVariant := preload("res://scripts/hd2d/damage_variant.gd")
## Cycle18 residency adoption (flag default ON): bind()
## acquires cast:<set>:idle split pages through the shared
## adapter; visual-state changes swap acquire/release per
## state (only the displayed state is pinned per enemy).
## Flag-off is the exact legacy whole-page load() below
## (rollback also reverts the export excludes).
const ResidencyAdapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
const CELL := Vector2i(256, 384)
const CELL_W_EXCEPTION := 320 ## cast_ch1 weapon/banner clearance
const GROUND_Y := 368 ## feet baseline px, frozen rule
const ALPHA_THRESHOLD := 0.5 ## matches Elyra/NPC layers
const DEFAULT_DISPLAY_HEIGHT_M := 2.07 ## main ELYRA_DISPLAY_CELL_M
const SCREEN_RIGHT := Vector3(0.7071, 0.0, -0.7071)
const TOWARD_CAMERA := Vector3(0.7071, 0.0, 0.7071)
const SECTOR_DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const SECTOR_HYSTERESIS_DEG := 5.0 ## contract 121 s2 (8-dir)
const FACE_DEADZONE_M := 0.15
const BLOB_YAW_RAD := PI / 4.0 ## EF7 iso yaw, WORLD space (below)
const MOVE_EPS_MPS := 0.15 ## walk anim above this ground speed
const HURT_TINT := Color(1.7, 0.65, 0.65)

## Combat3DRemnantDummy.State ints, mirrored (append-only enum;
## test_cast8_01 asserts parity so drift fails loudly). Mirrored
## instead of referenced: the dummy preloads this layer.
const ST_IDLE := 0
const ST_CHASE := 1
const ST_WINDUP := 2
const ST_ACTIVE := 3
const ST_RECOVERY := 4
const ST_STAGGERED := 5
const ST_DEAD := 6
const ST_RETURN := 7

## Every enemy core8dir set in the tree, id -> SpriteFrames.
## Adding a set is one row here; archetype mapping below (or a
## per-spawn sprite_id override) decides who wears it.
const SPRITE_SETS := {
	"banner_warden":
		"res://assets/characters/cast_ch1/banner_warden_core8dir_spriteframes.tres",
	"grave_mite":
		"res://assets/characters/cast_ch1/grave_mite_core8dir_spriteframes.tres",
	"husk_runner":
		"res://assets/characters/cast_ch1/husk_runner_core8dir_spriteframes.tres",
	"remnant_soldier":
		"res://assets/characters/cast_ch1/remnant_soldier_core8dir_spriteframes.tres",
	"battlefield_brute":
		"res://assets/characters/cast_ch1/battlefield_brute_core8dir_spriteframes.tres",
	"pool_acolyte":
		"res://assets/characters/cast_ch1/pool_acolyte_core8dir_spriteframes.tres",
	"standard_remnant":
		"res://assets/characters/cast_ch1/standard_remnant_core8dir_spriteframes.tres",
	"corrupted_remnant_boss":
		"res://assets/characters/cast_ch1/corrupted_remnant_boss_core8dir_spriteframes.tres",
}

## Archetype -> sprite id (decision, CAST8-01; audit left this
## open). Full-set ids go to the two archetypes fought first /
## most (frontline, rusher) so attack/hurt/death read in the
## first fight; caster/bruiser/boss wear their namesake sets
## (full 5-state since cycle19). banner_warden/grave_mite/
## standard_remnant are
## unassigned by archetype and reachable via sprite_id
## override on a spawn (elite/small/standard variants).
const ARCHETYPE_SPRITE := {
	"frontline": "remnant_soldier",
	"rusher": "husk_runner",
	"caster": "pool_acolyte",
	"bruiser": "battlefield_brute",
	"boss": "corrupted_remnant_boss",
}

## Boss phase set, recorded for the CAST8-03 art ticket; NOT
## bound (single-direction p2/p3, see header).
const BOSS_PHASES_PATH := "res://assets/characters/cast_ch1/" \
		+ "corrupted_remnant_boss_phases_spriteframes.tres"

## Sets carrying the full 5-state 72 MiB page; the rest are
## idle+walk 30 MiB (header). Planner page-group cost source.
const FULL_SPRITE_SETS := ["banner_warden", "grave_mite",
		"husk_runner", "remnant_soldier", "battlefield_brute",
		"pool_acolyte", "standard_remnant",
		"corrupted_remnant_boss"] ## all 8 full since cycle19
const CORE_STATES := ["idle", "walk"]
const OPTIONAL_STATES := ["attack", "hurt", "death"]
## Cycle18 split pages: per-state dirhalf SpriteFrames.
const SPLIT_DIR := "res://assets/characters/split/"

var status: String = "capsule_fallback:not_bound"
var residency_status: String = "disabled" ## cycle12/18 adapter
var _residency_group: String = "" ## acquired planner group
var _split_state: String = "" ## displayed split state, ""=legacy
var _damage_overlay: SpriteFrames = null ## re-merged on swap
var sprite_id: String = ""
var phase: int = 1 ## boss phase, recorded; no visual swap (above)
## CAST8-03: requested damage tier, tier actually playing
## after art fallback, honest status (see header).
var damage_tier: int = 0
var damage_tier_used: int = 0
var damage_status: String = "d0:base:idle"
var _spr: AnimatedSprite3D = null
var _blob: MeshInstance3D = null
var _sector: int = 0
var _visual: String = "idle"
var _last_pos := Vector3.ZERO
var _has_last_pos := false
var _moving := false


static func pixel_size_for(display_height_m: float) -> float:
	return display_height_m / float(CELL.y)


static func feet_offset_m(display_height_m: float) -> float:
	return float(GROUND_Y - CELL.y / 2) \
			* pixel_size_for(display_height_m)


## Sprite id for an archetype, honouring a per-spawn override.
## "" = no mapping (capsule fallback).
static func sprite_id_for(archetype: String,
		override_id: String = "") -> String:
	if override_id != "":
		return override_id if SPRITE_SETS.has(override_id) else ""
	return String(ARCHETYPE_SPRITE.get(archetype, ""))


## Sector8 index for a world facing vector, screen-relative:
## 0 s (toward viewer), 2 e (screen-right), 4 n (away), 6 w.
## current >= 0 applies the 5 deg hysteresis past the boundary.
static func sector_for(to_target: Vector3, current: int = -1) -> int:
	var flat := Vector3(to_target.x, 0.0, to_target.z)
	if flat.length() < FACE_DEADZONE_M:
		return current if current >= 0 else 0
	var phi := rad_to_deg(atan2(flat.dot(SCREEN_RIGHT),
			flat.dot(TOWARD_CAMERA))) # 0 front, +90 screen-right
	var idx := ((int(round(phi / 45.0)) % 8) + 8) % 8
	if current >= 0 and idx != current:
		var centre := float(current) * 45.0 if current <= 4 \
				else float(current - 8) * 45.0
		if absf(wrapf(phi - centre, -180.0, 180.0)) \
				< 22.5 + SECTOR_HYSTERESIS_DEG:
			return current
	return idx


## Complete 8-dir state present? (every <state>_<dir> anim,
## 1+ frames each). A partial optional state counts absent.
static func has_state(frames: SpriteFrames, state_name: String) -> bool:
	if frames == null:
		return false
	for dir_name: String in SECTOR_DIRS:
		var anim := StringName(state_name + "_" + dir_name)
		if not frames.has_animation(anim) \
				or frames.get_frame_count(anim) == 0:
			return false
	return true


## Optional states this set lacks (attack/hurt/death), in
## OPTIONAL_STATES order. Empty for the four full sets.
static func missing_states(frames: SpriteFrames) -> Array:
	var out: Array = []
	for state_name: String in OPTIONAL_STATES:
		if not has_state(frames, state_name):
			out.append(state_name)
	return out


## Validation error or "". Core idle+walk complete 8-dir at
## cell height 384 (width 256, 320 warned exception); anything
## else rejects whole to the capsule, never silently scaled.
static func validate_frames(frames: SpriteFrames) -> String:
	if frames == null:
		return "frames_not_spriteframes"
	for state_name: String in CORE_STATES:
		for dir_name: String in SECTOR_DIRS:
			var anim := StringName(state_name + "_" + dir_name)
			if not frames.has_animation(anim) \
					or frames.get_frame_count(anim) == 0:
				return "missing_anim:" + String(anim)
			var tex := frames.get_frame_texture(anim, 0)
			if tex == null:
				return "null_frame:" + String(anim)
			var size := tex.get_size() # AtlasTexture: region size
			if int(size.y) != CELL.y:
				return "cell_height_%d" % int(size.y)
			if int(size.x) == CELL_W_EXCEPTION:
				push_warning("EnemySpriteLayer: 320-wide cell "
						+ "exception; pixel_size/baseline still "
						+ "shared, refit to 256 when cast lane lands.")
			elif int(size.x) != CELL.x:
				return "cell_width_%d" % int(size.x)
	return ""


## Per-state validation (cycle18): one split .tres carries
## exactly one state's 8 dirs; same cell contract as
## validate_frames but for that state only.
static func validate_state_frames(frames: SpriteFrames,
		state_name: String) -> String:
	if frames == null:
		return "frames_not_spriteframes"
	for dir_name: String in SECTOR_DIRS:
		var anim := StringName(state_name + "_" + dir_name)
		if not frames.has_animation(anim) \
				or frames.get_frame_count(anim) == 0:
			return "missing_anim:" + String(anim)
		var tex := frames.get_frame_texture(anim, 0)
		if tex == null:
			return "null_frame:" + String(anim)
		var size := tex.get_size()
		if int(size.y) != CELL.y:
			return "cell_height_%d" % int(size.y)
		if int(size.x) != CELL.x \
				and int(size.x) != CELL_W_EXCEPTION:
			return "cell_width_%d" % int(size.x)
	return ""


## Split states that exist for a set (full sets carry all 5).
static func split_states_for(set_id: String) -> Array:
	if set_id in FULL_SPRITE_SETS:
		return ["idle", "walk", "attack", "hurt", "death"]
	return ["idle", "walk"] if SPRITE_SETS.has(set_id) else []


static func split_path(set_id: String, state_name: String) -> String:
	return SPLIT_DIR + set_id + "_" + state_name \
			+ "_dirhalf_spriteframes.tres"


## Visual state for an AI state + hurt flash + ground movement.
## Death > attack (windup/active/recovery) > hurt/stagger >
## walk (moving locomotion) > idle.
static func visual_state(state: int, hurt_active: bool,
		moving: bool) -> String:
	match state:
		ST_DEAD:
			return "death"
		ST_WINDUP, ST_ACTIVE, ST_RECOVERY:
			return "attack"
		ST_STAGGERED:
			return "hurt"
		_:
			if hurt_active:
				return "hurt"
			return "walk" if moving else "idle"


## Anim for a visual state + sector against what the set
## actually carries: complete optional state plays itself,
## absent attack/hurt/death falls back to idle_<dir> (walk
## keeps walking through a hurt flash with no hurt art).
static func anim_for(frames: SpriteFrames, visual: String,
		sector: int, moving: bool = false) -> StringName:
	var dir_name: String = SECTOR_DIRS[clampi(sector, 0, 7)]
	if visual in CORE_STATES or has_state(frames, visual):
		return StringName(visual + "_" + dir_name)
	if visual == "hurt" and moving:
		return StringName("walk_" + dir_name)
	return StringName("idle_" + dir_name)


## Overlay-set path for a sprite id (art-ticket contract):
## <id>_damage_spriteframes.tres beside the core8dir set,
## carrying <state>_<dir>_d1/_d2 anims. Absent today.
static func damage_overlay_path(id: String) -> String:
	return "res://assets/characters/cast_ch1/" + id \
			+ "_damage_spriteframes.tres"


## Visual state actually played after the missing-optional
## fallback (attack with no attack art plays idle, etc.).
static func played_state(frames: SpriteFrames, visual: String,
		moving: bool = false) -> String:
	if visual in CORE_STATES or has_state(frames, visual):
		return visual
	if visual == "hurt" and moving:
		return "walk"
	return "idle"


## CAST8-03: anim for visual+sector+damage tier. Variant
## resolution runs on the PLAYED state, so a damaged caster
## with no attack art can still show idle_d1 in windup if
## that art lands. Returns {anim, tier_used, status}.
static func anim_for_damage(frames: SpriteFrames,
		visual: String, sector: int, moving: bool,
		tier: int) -> Dictionary:
	var played := played_state(frames, visual, moving)
	var dir_name: String = SECTOR_DIRS[clampi(sector, 0, 7)]
	var resolved := DamageVariant.resolve_state_anim(frames,
			played, dir_name, tier, SECTOR_DIRS)
	return {
		"anim": resolved["anim"],
		"tier_used": int(resolved["tier_used"]),
		"status": DamageVariant.status_for(played, tier,
				int(resolved["tier_used"])),
	}


func is_bound() -> bool:
	return _spr != null


func current_anim() -> StringName:
	return _spr.animation if _spr != null else &""


func current_sector() -> int:
	return _sector


## Planner group for a sprite set's split state (cycle18;
## was whole-page page:full8dir/core8dir before adoption).
static func residency_group_for(set_id: String,
		state_name: String = "idle") -> String:
	return ResidencyAdapter.cast_state_group(set_id, state_name)


## Threaded prefetch request (spawn/aggro anticipation seam
## for the integrator; main does not call it yet). Non-pinned:
## defers under budget pressure instead of busting the bound.
## Flag off: {enabled:false}, nothing requested.
static func prefetch_residency(archetype: String,
		override_id: String = "") -> Dictionary:
	var set_id := sprite_id_for(archetype, override_id)
	if set_id == "":
		return {"enabled": false, "deferred":
				[{"id": archetype, "reason": "unmapped"}]}
	# Prefetch locomotion + attack (aggro/windup anticipation);
	# non-pinned, planner defers/evicts under the cast cap.
	var wanted: Array = []
	var paths := {}
	for state_name: String in split_states_for(set_id):
		if state_name in ["hurt", "death"]:
			continue
		var gid := residency_group_for(set_id, state_name)
		wanted.append(gid)
		paths[gid] = split_path(set_id, state_name)
	return ResidencyAdapter.shared().request(wanted, [], paths)


## Bind the archetype's set (or override id). parent_scale is
## the dummy's archetype scale, countered here. Rebinds clean
## on archetype swap (frontline dummy -> boss). Returns status:
## "bound:<id>" (+":missing=attack,hurt,death" when partial)
## or "capsule_fallback:<reason>". Atomic: on any failure the
## previous sprite is dropped and the caller shows the capsule.
func bind(archetype: String, override_id: String = "",
		display_height_m: float = DEFAULT_DISPLAY_HEIGHT_M,
		parent_scale: float = 1.0,
		cull_end: float = 30.0) -> String:
	unbind()
	phase = 1
	damage_tier = 0
	damage_tier_used = 0
	damage_status = "d0:base:idle"
	_sector = 0
	_visual = "idle"
	_moving = false
	_has_last_pos = false
	if display_height_m <= 0.0 or parent_scale <= 0.0:
		return _fallback("bad_scale")
	sprite_id = sprite_id_for(archetype, override_id)
	if sprite_id == "":
		return _fallback("unmapped:" + archetype
				+ ("/" + override_id if override_id != "" else ""))
	var adapter = ResidencyAdapter.shared()
	var path := split_path(sprite_id, "idle") if adapter.enabled \
			else String(SPRITE_SETS[sprite_id])
	if not ResourceLoader.exists(path):
		return _fallback("frames_missing:" + sprite_id)
	var frames: SpriteFrames
	if adapter.enabled:
		# Pinned (displayed): idle split state only; other
		# states swap in on visual-state change. Never
		# legacy-loads around the bound.
		_residency_group = residency_group_for(sprite_id, "idle")
		frames = adapter.acquire_blocking(
				_residency_group, path) as SpriteFrames
		residency_status = "bound:" + _residency_group \
				+ (":over_budget" if bool(adapter.last_plan.get(
						"over_budget", false)) else "")
		if frames == null:
			var reason := String(adapter.failures.get(
					_residency_group, "acquire_failed"))
			_residency_group = ""
			residency_status = "fallback:" + reason
			return _fallback("residency_" + reason
					+ ":" + sprite_id)
		_split_state = "idle"
	else:
		residency_status = "disabled"
		frames = load(path) as SpriteFrames
	var err := validate_state_frames(frames, "idle") \
			if adapter.enabled else validate_frames(frames)
	if err != "":
		_release_residency()
		return _fallback(err + ":" + sprite_id)
	# CAST8-03 overlay route: merge *_d1/*_d2 anims from
	# <id>_damage_spriteframes.tres IF present. The bound
	# set is duplicated before merging so the shared loaded
	# resource is never mutated; absent overlay (today)
	# leaves frames and status exactly as CAST8-01 left them.
	var damage_anims := 0
	var overlay_path := damage_overlay_path(sprite_id)
	if adapter.enabled and ResourceLoader.exists(overlay_path):
		# Overlay page has no planner group/cost yet: skipping
		# it flag-on keeps the bound honest (base anims play,
		# damage_status already reports fallback_base).
		residency_status += ":damage_overlay_skipped_unaccounted"
	elif ResourceLoader.exists(overlay_path):
		var overlay := load(overlay_path) as SpriteFrames
		if overlay != null:
			var merged := frames.duplicate() as SpriteFrames
			damage_anims = DamageVariant.merge_variant_anims(
					merged, overlay, SECTOR_DIRS)
			if damage_anims > 0:
				frames = merged
	# All checks passed BEFORE anything is shown/hidden.
	scale = Vector3.ONE / parent_scale
	var ps := pixel_size_for(display_height_m)
	_spr = AnimatedSprite3D.new()
	_spr.name = "EnemySprite_" + sprite_id
	_spr.sprite_frames = frames
	_spr.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	_spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	_spr.alpha_scissor_threshold = ALPHA_THRESHOLD
	_spr.shaded = false
	_spr.double_sided = false
	_spr.texture_filter = \
			BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	_spr.render_priority = EnvFit.PRIORITY_BODY
	_spr.sorting_use_aabb_center = false
	_spr.pixel_size = ps
	_spr.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	RegionModels._apply_range(_spr, 0.0, cull_end)
	_spr.position = Vector3(0.0, feet_offset_m(display_height_m), 0.0)
	add_child(_spr)
	_spr.play(anim_for(frames, "idle", _sector))
	# Contact ellipse always (EF7), sized to the figure and
	# grown by archetype scale so bruiser/boss ground reads
	# bigger even though pixel_size is shared.
	_blob = _make_contact_blob(display_height_m * 0.85)
	_blob.scale *= parent_scale
	_blob.position = Vector3(0.0, EnvFit.CONTACT_LIFT_M, 0.0)
	RegionModels._apply_range(_blob, 0.0, cull_end)
	add_child(_blob)
	_align_blob()
	var missing: Array = []
	if _split_state != "":
		for state_name: String in OPTIONAL_STATES:
			if state_name not in split_states_for(sprite_id):
				missing.append(state_name)
	else:
		missing = missing_states(frames)
	status = "bound:" + sprite_id
	if not missing.is_empty():
		status += ":missing=" + ",".join(missing)
	if damage_anims > 0:
		status += ":damage_anims=" + str(damage_anims)
	return status


func _release_residency() -> void:
	if _residency_group != "":
		ResidencyAdapter.shared().release(_residency_group)
		_residency_group = ""
	_split_state = ""


## Cycle18 state swap: acquire the target state's split
## pages, swap sprite_frames, release the previous state.
## Unavailable optional state maps to idle (walk for hurt
## while moving), mirroring anim_for. Acquire/validate
## failure keeps the current state on screen (never
## invisible, never legacy load) and records the reason.
## Returns the state actually displayed.
func _ensure_split_state(visual: String, moving: bool) -> String:
	if _split_state == "" or _spr == null:
		return visual
	var target := visual
	if target not in split_states_for(sprite_id):
		target = "walk" if visual == "hurt" and moving \
				else "idle"
	if target == _split_state:
		return target
	var adapter = ResidencyAdapter.shared()
	var gid := residency_group_for(sprite_id, target)
	var frames := adapter.acquire_blocking(
			gid, split_path(sprite_id, target)) as SpriteFrames
	if frames == null or validate_state_frames(
			frames, target) != "":
		if frames != null:
			adapter.release(gid)
		residency_status = "swap_fallback:" + _split_state \
				+ ":wanted_" + target
		return _split_state
	if _damage_overlay != null:
		var merged := frames.duplicate() as SpriteFrames
		if DamageVariant.merge_variant_anims(
				merged, _damage_overlay, SECTOR_DIRS) > 0:
			frames = merged
	var old_group := _residency_group
	_spr.sprite_frames = frames
	_residency_group = gid
	_split_state = target
	if old_group != "":
		adapter.release(old_group)
	residency_status = "bound:" + gid
	return target


func unbind() -> void:
	_release_residency()
	# free() not queue_free()+remove_child(): detached immediately
	# either way; queued deletion never flushes off-tree/headless
	# and leaks as orphans (leak triage 2026-12-29).
	if _spr != null:
		_spr.free()
		_spr = null
	if _blob != null:
		_blob.free()
		_blob = null
	sprite_id = ""
	damage_tier = 0
	damage_tier_used = 0
	damage_status = "d0:base:idle"
	status = "capsule_fallback:not_bound"


func _fallback(reason: String) -> String:
	push_warning("EnemySpriteLayer: capsule stays (%s)." % reason)
	status = "capsule_fallback:" + reason
	return status


## Boss phase hook: recorded only. The p2/p3 phase set is
## single-direction, so no swap is faked (see header).
func set_phase(next_phase: int) -> void:
	phase = next_phase


## CAST8-03: request damage tier 0|1|2. Applies immediately
## to the current visual/sector, preserving animation frame
## (no restart on tier change). Unbound (capsule) still
## records the tier; status reports the fallback honestly.
func set_damage_tier(tier: int, visual: String = "") -> String:
	damage_tier = clampi(tier, 0, 2)
	if visual != "":
		_visual = visual # capsule path: no update_visual drive
	_refresh_damage_anim()
	return damage_status


## CAST8-03: HP-fraction drive with heal hysteresis.
## Generic enemies <=50% tier 1, <=25% tier 2; is_boss
## special-cases the 121 s4 phase enters <=66% / <=33%.
## Returns requested tier.
func set_hp_fraction(frac: float, visual: String = "",
		is_boss: bool = false) -> int:
	var tier := DamageVariant.tier_for_boss(frac, damage_tier) \
			if is_boss else DamageVariant.tier_for(frac,
			damage_tier)
	set_damage_tier(tier, visual)
	return damage_tier


## CAST8-03 art seam: merge *_d1/*_d2 anims from an overlay
## SpriteFrames into the bound set (duplicated first, shared
## resource untouched). Returns anims copied, 0 unbound/none.
func merge_damage_variant_frames(overlay: SpriteFrames) -> int:
	if _spr == null or overlay == null:
		return 0
	_damage_overlay = overlay # re-merged after state swaps
	var merged := _spr.sprite_frames.duplicate() as SpriteFrames
	var copied := DamageVariant.merge_variant_anims(merged,
			overlay, SECTOR_DIRS)
	if copied > 0:
		_spr.sprite_frames = merged
		_refresh_damage_anim()
	return copied


func _refresh_damage_anim() -> void:
	if _spr == null:
		damage_tier_used = 0
		damage_status = DamageVariant.status_for(_visual,
				damage_tier, 0)
		return
	var shown := _ensure_split_state(_visual, _moving)
	var resolved := anim_for_damage(_spr.sprite_frames,
			shown, _sector, _moving, damage_tier)
	damage_tier_used = int(resolved["tier_used"])
	damage_status = String(resolved["status"])
	_play_preserving(resolved["anim"])


## Switch anim without restarting the clip: frame and
## sub-frame progress carry over (clamped to the new anim),
## so a tier/sector switch mid-swing never rewinds it.
func _play_preserving(want: StringName) -> void:
	if _spr == null or _spr.animation == want:
		return
	var frame := _spr.frame
	var progress := _spr.frame_progress
	_spr.play(want)
	var count := _spr.sprite_frames.get_frame_count(want)
	if count > 0:
		_spr.frame = mini(frame, count - 1)
		_spr.frame_progress = progress


## Drive facing + anim. facing = world vector the enemy faces
## (dummy front, -Z rotated); delta > 0 samples ground speed
## from the parent dummy's global position for walk selection
## (main/arena move the dummy outside its own tick, so the
## sample is position-delta, not a velocity the dummy owns).
## delta == 0 (state-change/hurt/death hooks) keeps the last
## movement verdict. No-op unbound (capsule path).
func update_visual(delta: float, state: int, facing: Vector3,
		hurt_active: bool) -> void:
	if _spr == null:
		return
	_align_blob()
	if delta > 0.0 and get_parent() is Node3D:
		var pos := (get_parent() as Node3D).global_position
		if _has_last_pos:
			var flat := Vector2(pos.x - _last_pos.x,
					pos.z - _last_pos.z)
			_moving = flat.length() / delta > MOVE_EPS_MPS
		_last_pos = pos
		_has_last_pos = true
	# Hold the sector (and attack pose) through the telegraph
	# and on the corpse; face freely otherwise.
	if state not in [ST_WINDUP, ST_ACTIVE, ST_RECOVERY, ST_DEAD]:
		_sector = sector_for(facing, _sector)
	_visual = visual_state(state, hurt_active, _moving)
	var shown := _ensure_split_state(_visual, _moving)
	var resolved := anim_for_damage(_spr.sprite_frames,
			shown, _sector, _moving, damage_tier)
	damage_tier_used = int(resolved["tier_used"])
	damage_status = String(resolved["status"])
	_play_preserving(resolved["anim"])
	_spr.modulate = HURT_TINT if hurt_active \
			and state != ST_DEAD else Color.WHITE


## F1 (qc-cast8-01): the blob rides under the ROTATING dummy,
## unlike Elyra/NPC blobs whose parents never yaw. Counter-
## rotate it so its world yaw stays the EF7 iso 45 deg (ellipse
## axes on screen-right/camera-depth) whatever the enemy
## facing; otherwise the screen-ratio ellipse swings with
## facing. Ancestor scale is uniform (dummy archetype x layer
## counter-scale), so counter-yaw alone restores the exact
## world ellipse; radii still grow by archetype scale.
func _align_blob() -> void:
	if _blob == null:
		return
	var parent_yaw := 0.0
	if is_inside_tree():
		parent_yaw = global_rotation.y
	elif get_parent() is Node3D:
		parent_yaw = (get_parent() as Node3D).rotation.y
	_blob.rotation.y = BLOB_YAW_RAD - parent_yaw


static func _make_contact_blob(figure_h_m: float) -> MeshInstance3D:
	var blob := MeshInstance3D.new()
	blob.name = "ContactShadow"
	var disc := CylinderMesh.new()
	disc.top_radius = 1.0
	disc.bottom_radius = 1.0
	disc.height = 0.01
	disc.radial_segments = 24
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0, 0, 0, EnvFit.CONTACT_CORE_ALPHA)
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.depth_draw_mode = BaseMaterial3D.DEPTH_DRAW_DISABLED
	mat.render_priority = EnvFit.PRIORITY_BLOB
	disc.material = mat
	blob.mesh = disc
	blob.rotation.y = BLOB_YAW_RAD # local; _align_blob counters parent
	var radii := EnvFit.contact_radii(figure_h_m)
	blob.scale = Vector3(radii.x, 1.0, radii.y)
	blob.sorting_use_aabb_center = false
	blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	return blob
