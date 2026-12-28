class_name NpcSpriteLayer
extends Node3D
## Wired: main_3d binds this layer over NpcStaging at startup
## (bind(staging, NPC_CELL_M)); dialogue drives set_talking(),
## tick() drives facing/lazy residency/route sync (CAST8-08
## header refresh; earlier staged-snippet wording retired).
##
## Detailed AnimatedSprite3D bodies for staged NPCs, replacing the
## NpcStaging kit MeshInstance3D per id ONLY when that id's
## SpriteFrames load + validate. Missing/invalid art => kit body
## stays visible, warning pushed, never an invisible NPC (same
## fallback contract as the Elyra HD2D hook).
##
## Scale (frozen, cycle3): ONE cell 256x384 for every character
## (320-wide cast_ch1 frames = tolerated exception, same height/
## baseline), ONE shared pixel_size = display_height_m / 384,
## feet baseline ground_y=368/384. Sprite is centred, so node y =
## (368-192) * pixel_size = 176 * pixel_size above the STAGED
## ground point. Height differences come from figure px inside the
## cell, never per-character pixel_size. display_height_m is passed
## in by the integrator from the Elyra controller so NPCs and Elyra
## can never drift to two scales; this layer refuses to bind on a
## non-positive height instead of guessing the open resize decision.
##
## Detailed NPCs (current): the 6 detailed ids are ENABLED
## sector8 rows (ground_y=368 re-anchored art, kit_required=false,
## residency="lazy") with DETAILED_STAGED placements and, since
## cycle6, staging routes. The cycle2 disabled-row/378 state is
## history; reanchor_shift_px() below keeps the 378->368 formula.
##
## Residency (cycle4, residency-cycle3 S5a3): detailed/background
## ids are proximity lazy-bind (spec residency="lazy"): bind()
## loads only always-resident ids (named Alba/Nia/Maren, story-
## critical, + no-set flip ids); lazy sets load on approach
## (<= LAZY_BIND_RADIUS_M) and release their SpriteFrames/page
## refs beyond LAZY_UNBIND_RADIUS_M (hysteresis band between).
## Dropping the sprite drops the pages: the resource cache is
## weak (probe-verified headless), so unbind frees the decoded
## pages, not just the node. Device VRAM: NOT RUN. A lazy bind
## failure is session-terminal (no per-tick retry/warning spam);
## unbind_all() resets it. tick(null) never changes lazy state.
##
## Walk (CAST8-04): bound sector8 sprites play walk_<dir> while
## their movement speed is above threshold (set_movement(), or
## automatically from NpcStaging ambient route pose for bound
## ROUTES ids in tick()), idle_<dir> on dwell/stop, talk still
## wins over walk. The 6 detailed sets author walk in only
## s/se/e/ne/n (4f each); sw/w/nw playback mirrors se/e/ne via
## flip_h (contract 121 s2 mirror pairs e<->w, ne<->nw, se<->sw;
## background tier allows mirrored pairs). Mirror-derived
## playback is NOT authored completeness: no asymmetry log /
## Neonyne flip acceptance was found in tree, so walk_coverage()
## reports authored vs mirrored vs missing and the 8-dir walk
## completeness verdict stays FAIL until art/audit lands.
## Named cast8dir sets carry no walk art: moving named NPCs
## keep sector idle, no walk is invented. T3 villager route ids
## have no sprite set (path ""), so their kit bodies keep the
## staging walk bob; their SPECS rows are already
## facing_mode="sector8" (CAST8-08 G3), so when a set lands
## only the row values (path, figure_px, ground_y if not 368)
## change -- validation, walk selection and tick() route sync
## need no further code. A flip-style plain idle/talk set
## would be rejected whole to kit, per contract 121 s2/s3.
## Cycle6: the 6 detailed ids now HAVE staging routes, so walk
## plays in the shipped town. Route sync also owns lazy-bind
## ground (proximity measures to the live pose, not the home
## post, so a walker binds/releases where they actually are),
## dwell facing (player inside FACE_RANGE, else home_target at
## the home POI / plaza elsewhere) and the kit sidestep yield,
## so a route sprite never blocks or walks through Elyra.
##
## Playbooks: 47 (idle/talk states, face talker, no synchronised
## idle loops), 42 (talk entry/exit owned by dialogue, interact
## point unchanged), 01 s11 via Elyra controller (FIXED_Y billboard,
## alpha-cut discard, cast_shadow on).

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
## Cycle18 residency adoption (flag default ON): named cast
## binds cast:<id>:idle split pages, talk swaps acquire/
## release cast:<id>:talk; detailed sets keep their whole
## page:detailed_npc group (no split rows yet, 12 MiB).
## Flag-off is the exact legacy load() (rollback also
## reverts the export excludes).
const ResidencyAdapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
const CELL := Vector2i(256, 384)
const CELL_W_EXCEPTION := 320 ## cast_ch1 weapon/banner clearance
const GROUND_Y := 368 ## feet baseline px, frozen rule
const DETAILED_GROUND_Y := 378 ## detailed-lane feet px (cycle2)
const FACE_RANGE := 6.0 ## m, mirrors NpcStaging.FACE_RANGE
const PLATE_LIFT_M := 0.28 ## nameplate above figure top (cycle3)
const ALPHA_THRESHOLD := 0.5 ## matches Elyra controller default
## Flip-mode art only is single front/right facing. If capture
## shows the authored facing is screen-left, flip this ONE const.
## Sector8 ids write flip_h ONLY for mirror-derived walk
## (CAST8-04); authored walk/idle/talk never flip (CAST8-02).
const ART_FACES_RIGHT := true
## Screen-right in world at locked iso yaw 45 (cam looks -X,-Z):
## flip/sector decisions are made in screen space, billboard does
## the rest. TOWARD_CAMERA is the opposite of the view direction
## flattened: a character facing it faces the viewer (authored "s").
const SCREEN_RIGHT := Vector3(0.7071, 0.0, -0.7071)
const TOWARD_CAMERA := Vector3(0.7071, 0.0, 0.7071)
const FLIP_DEADZONE_M := 0.15 ## hysteresis, no flip flicker (47)
## Sector8 (cycle2 design; detailed ids + CAST8-02 named ids):
## authored dirs are
## screen-relative, s = facing viewer, e = screen-right, n = away.
## Index = round(phi/45) mod 8, phi measured from TOWARD_CAMERA
## toward SCREEN_RIGHT. If capture shows the authored set is
## world-compass instead, rotate by adding a constant offset to
## the index in sector_for() — one place, then re-capture.
const SECTOR_DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const SECTOR_HYSTERESIS_DEG := 5.0 ## contract 121 s2: boundary +5 deg (CAST8-08; was 7.5, enemy layer already 5.0)
## Walk speed gate (m/s, flat): enter above 0.20, exit at/below
## 0.10, so dwell/leg transitions and sidestep glide never
## flicker walk<->idle. Ambient route speeds are 0.85-1.15.
const WALK_ENTER_SPEED_MPS := 0.20
const WALK_EXIT_SPEED_MPS := 0.10
## Mirror source sector for a sector with no authored walk:
## sw(7)<-se(1), w(6)<-e(2), nw(5)<-ne(3) per contract 121 s2.
## s/n have no mirror pair. Only used when the source walk anim
## exists and the target walk anim does not.
const WALK_MIRROR_SOURCE := {7: 1, 6: 2, 5: 3}
## Lazy-bind radii (m, flat distance focus->live ground (route pose, cycle6)).
## Bind radius clears the locked iso view (ortho 9, 16x9 m
## screen, SysPerfBudget): farthest ground point any part of a
## ~1.7 m sprite can show from is ~12.9 m (view corner + head
## over the near edge), so 16 m loads off-screen with margin;
## 20 m unbind gives a 4 m hysteresis band (no thrash at the
## boundary, pages held while merely stepping back). Briarford
## is compact (all 6 detailed route POIs within 15.2 m of the plaza), so
## in-town residency is unchanged by design; the saving is
## boot-before-first-approach and everywhere outside town.
const LAZY_BIND_RADIUS_M := 16.0
const LAZY_UNBIND_RADIUS_M := 20.0

## id -> spec. Parametric fields (cycle2; defaults in _bind_one):
##   path         SpriteFrames res:// path, "" = none delivered yet
##   figure_px    figure height in cell (plate height; verify at
##                import against measured bbox, target != measured)
##   enabled      false = row exists but bind() never touches it
##   ground_y     feet baseline px for THIS art (368 frozen rule;
##                378 detailed lane until re-anchored, see README)
##   facing_mode  "flip" (single front art + flip_h; fallback for
##                ids with no 8-dir set) or "sector8" (idle_<dir>
##                anims; talk_<dir> when the set carries all 8,
##                else plain talk in the front arc only)
##   residency    "always" (default; named story cast) or "lazy"
##                (detailed/background: proximity bind/unbind)
##   kit_required true = a kit NPC_<id> must exist to hide;
##                false = spawn standalone once staged (new NPCs
##                with no kit body; nameplate stays optional)
## Adding a future NPC is one row here + a STAGED entry in
## NpcStaging; nothing else moves.
const SPECS := {
	# CAST8-02: named NPCs on their existing cast8dir sets
	# (idle 8x4 + talk 8x6, 256x384, NO walk art — none invented;
	# they are stationary staged bodies). The no-dir
	# <id>_spriteframes.tres sets are no longer referenced here.
	"alba": {"path": "res://assets/characters/cast_ch1/alba_cast8dir_spriteframes.tres",
			"figure_px": 308, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "sector8", "kit_required": true},
	"nia": {"path": "res://assets/characters/cast_ch1/nia_cast8dir_spriteframes.tres",
			"figure_px": 262, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "sector8", "kit_required": true},
	"maren": {"path": "res://assets/characters/cast_ch1/maren_cast8dir_spriteframes.tres",
			"figure_px": 336, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "sector8", "kit_required": true},
	# Cycle19: millow/ford cast8dir sets landed (idle 8x4 +
	# talk 8x6, candidate art, look NOT RUN) as sector8 named
	# rows like alba/nia/maren; figure_px measured cycle18.
	# The 3 villager route ids are sector8 already (CAST8-08
	# G3) so a landed set needs row values only.
	"millow_repairer": {"path": "res://assets/characters/cast_ch1/millow_repairer_cast8dir_spriteframes.tres",
			"figure_px": 325, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "sector8", "kit_required": true},
	"ford_trader": {"path": "res://assets/characters/cast_ch1/ford_trader_cast8dir_spriteframes.tres",
			"figure_px": 313, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "sector8", "kit_required": true},
	"villager_woman": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": true},
	"villager_man": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": true},
	"villager_child": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": true},
	# Detailed lane (npc-detailed-ch1, candidate, UNNAMED ambient,
	# PLACEMENT-CYCLE3.md S4): 256x384 sector8, y368 re-anchored
	# art (route A; alpha bbox bottom = 368 verified cycle4),
	# positions in NpcStaging.DETAILED_STAGED. home_target =
	# vignette facing (plaza default otherwise). All 6 enabled;
	# disable per id if its tres is missing at apply time.
	"shrine_keeper": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_shrine_keeper_spriteframes.tres",
			"figure_px": 338, "enabled": true,
			"home_target": Vector3(-12.6, 0, -4.8),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false, "residency": "lazy"},
	"guard_captain": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_guard_captain_spriteframes.tres",
			"figure_px": 352, "enabled": true,
			"home_target": Vector3(20.5, 0, 2.2),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false, "residency": "lazy"},
	"innkeeper": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_innkeeper_spriteframes.tres",
			"figure_px": 330, "enabled": true,
			"home_target": Vector3(0, 0, 0),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false, "residency": "lazy"},
	"scout_cartographer": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_scout_cartographer_spriteframes.tres",
			"figure_px": 322, "enabled": true,
			"home_target": Vector3(9.5, 0, 8),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false, "residency": "lazy"},
	"smith": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_smith_spriteframes.tres",
			"figure_px": 326, "enabled": true,
			"home_target": Vector3(-5.2, 0, -1.2),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false, "residency": "lazy"},
	"messenger_boy": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_messenger_boy_spriteframes.tres",
			"figure_px": 258, "enabled": true,
			"home_target": Vector3(0, 0, 2),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false, "residency": "lazy"},
}

var manual_mode := false ## capture/tests drive tick() themselves
var status: Dictionary = {} ## id -> bound|kit_fallback:<reason>
var residency_status: Dictionary = {} ## id -> cycle12/18 adapter
var _residency_groups: Dictionary = {} ## id -> acquired group
var _split_states: Dictionary = {} ## named id -> idle|talk
var _sprites: Dictionary = {} ## id -> AnimatedSprite3D
var _sector: Dictionary = {} ## id -> current sector8 index
var _hidden_kits: Dictionary = {} ## id -> hidden kit Node3D
var _ps := 0.0 ## pixel_size from bind(), reused on lazy rebind
var _lazy_failed: Dictionary = {} ## id -> kit_fallback status
var _plate_orig_y: Dictionary = {}
var _staging: Node3D = null
var _talking_id := ""
var _velocity: Dictionary = {} ## id -> flat movement Vector3
var _moving: Dictionary = {} ## id -> walk-gate state (hysteresis)
var _sidestep: Dictionary = {} ## id -> smoothed yield offset
var _blobs: Dictionary = {} ## id -> contact ellipse (EF7)
var _zone_tint := Color.WHITE ## EF8 shared-light tint (neutral)
var _tint_floor: float = EnvFit.TINT_FLOOR_DEFAULT


static func pixel_size_for(display_height_m: float) -> float:
	return display_height_m / float(CELL.y)


## Node height above the ground point for art whose feet sit at
## ground_y px in the 384 cell (sprite origin = cell centre).
## 368 -> 176*ps (frozen), 378 -> 186*ps (detailed lane as-is).
static func feet_offset_m(display_height_m: float,
		ground_y: int = GROUND_Y) -> float:
	return float(ground_y - CELL.y / 2) \
			* pixel_size_for(display_height_m)


## Re-anchor shift (px, + = move art down in cell) to move feet
## from from_y to to_y. Detailed 378 -> frozen 368 = -10 (art up
## 10 px). Apply EITHER this shift to the art OR ground_y=378 in
## the spec, never both: both together misplants feet by 10*ps.
static func reanchor_shift_px(from_y: int, to_y: int = GROUND_Y) -> int:
	return to_y - from_y


## Sector8 index for a world facing vector, screen-relative:
## 0 s (toward viewer), 2 e (screen-right), 4 n (away), 6 w.
## current >= 0 applies hysteresis: the facing must pass the
## sector boundary by SECTOR_HYSTERESIS_DEG before switching.
## Inside the deadzone the current sector (or s) is kept.
static func sector_for(to_target: Vector3, current: int = -1) -> int:
	var flat := Vector3(to_target.x, 0.0, to_target.z)
	if flat.length() < FLIP_DEADZONE_M:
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


## True only for an anim that exists AND carries frames. An
## empty placeholder anim (authoring stub, partial export) must
## read as absent everywhere -- walk_anim_for, anim_flip_for,
## walk_coverage, anim_for and _validate_frames all route
## through here (CAST8-08 G1), so coverage can never claim
## authored while playback mirror-flips, or vice versa.
static func _has_frames(frames: SpriteFrames,
		anim: StringName) -> bool:
	return frames != null and frames.has_animation(anim) \
			and frames.get_frame_count(anim) > 0


## Animation for a facing mode + sector + talk/moving state,
## resolved against what the bound set actually carries:
## talk wins over walk (dialogue freeze), walk wins over idle
## only while moving AND a walk anim resolves for the sector
## (authored walk_<dir>, else mirror source per
## WALK_MIRROR_SOURCE; pair with anim_flip_for). A moving NPC
## whose set has no walk route for the sector (named cast: no
## walk art at all) keeps its sector idle -- never a fabricated
## walk, never a wrong-direction walk. sector8 talk prefers
## talk_<dir> (named: full 8), else plain talk front arc only
## (detailed). flip keeps the plain idle/talk pair (no walk:
## flip ids have no sprite set today).
static func anim_for(frames: SpriteFrames, facing_mode: String,
		sector: int, talking: bool,
		moving: bool = false) -> StringName:
	if facing_mode == "sector8" and frames != null:
		var dir_name: String = SECTOR_DIRS[clampi(sector, 0, 7)]
		if talking:
			var talk_dir := StringName("talk_" + dir_name)
			if _has_frames(frames, talk_dir):
				return talk_dir
			if sector in [0, 1, 7] \
					and _has_frames(frames, &"talk"):
				return &"talk"
		elif moving:
			var walk := walk_anim_for(frames, sector)
			if walk != &"":
				return walk
		var idle_dir := StringName("idle_" + dir_name)
		if _has_frames(frames, idle_dir):
			return idle_dir
	return &"talk" if talking else &"idle"


## Walk anim resolving a sector: authored walk_<dir> if the set
## carries it, else the mirror source's walk anim (playback
## must flip_h, see anim_flip_for), else "" (no walk route).
static func walk_anim_for(frames: SpriteFrames,
		sector: int) -> StringName:
	if frames == null:
		return &""
	var idx := clampi(sector, 0, 7)
	var authored := StringName("walk_" + SECTOR_DIRS[idx])
	if _has_frames(frames, authored):
		return authored
	if WALK_MIRROR_SOURCE.has(idx):
		var source := StringName("walk_"
				+ SECTOR_DIRS[int(WALK_MIRROR_SOURCE[idx])])
		if _has_frames(frames, source):
			return source
	return &""


## flip_h the sprite must carry for this state: true ONLY for
## mirror-derived walk playback. Authored walk, idle and talk
## never flip in sector8 (CAST8-02 invariant, walk included);
## flip mode owns its flip_h in _apply_flip, so false here.
static func anim_flip_for(frames: SpriteFrames,
		facing_mode: String, sector: int, talking: bool,
		moving: bool = false) -> bool:
	if facing_mode != "sector8" or frames == null \
			or talking or not moving:
		return false
	var idx := clampi(sector, 0, 7)
	if _has_frames(frames,
			StringName("walk_" + SECTOR_DIRS[idx])):
		return false
	return walk_anim_for(frames, idx) != &""


## Honest walk completeness for a set: {authored: [dirs],
## mirrored: [dirs playable only via flip_h], missing: [dirs
## with no walk route]}. Detailed sets: authored s/se/e/ne/n,
## mirrored sw/w/nw, missing [] for playback -- but mirrored
## does not count as authored 8-dir completeness (121 s2
## asymmetry/acceptance condition unverified in tree).
static func walk_coverage(frames: SpriteFrames) -> Dictionary:
	var authored: Array = []
	var mirrored: Array = []
	var missing: Array = []
	for idx in 8:
		var dir_name: String = SECTOR_DIRS[idx]
		if _has_frames(frames,
				StringName("walk_" + dir_name)):
			authored.append(dir_name)
		elif walk_anim_for(frames, idx) != &"":
			mirrored.append(dir_name)
		else:
			missing.append(dir_name)
	return {"authored": authored, "mirrored": mirrored,
			"missing": missing}


static func residency_of(id: String) -> String:
	if not SPECS.has(id):
		return ""
	return String(SPECS[id].get("residency", "always"))


## Named cast with per-state split pages (cycle18).
const NAMED_SPLIT_IDS := ["alba", "nia", "maren",
		"millow_repairer", "ford_trader"] ## +cycle19
const SPLIT_DIR := "res://assets/characters/split/"


static func split_path(id: String, state_name: String) -> String:
	return SPLIT_DIR + id + "_" + state_name \
			+ "_dirhalf_spriteframes.tres"


## Planner group for an id, "" when it has no sprite set.
## Named cast: per-state cast: group; detailed: whole page.
static func residency_group_for(id: String,
		state_name: String = "idle") -> String:
	if not SPECS.has(id) or String(SPECS[id].get("path", "")) == "":
		return ""
	if id in NAMED_SPLIT_IDS:
		return ResidencyAdapter.cast_state_group(id, state_name)
	return ResidencyAdapter.npc_page_group(id,
			String(SPECS[id]["path"]).contains("npc_detailed"))


static func is_lazy(id: String) -> bool:
	return residency_of(id) == "lazy"


## Bind onto a built NpcStaging node. Returns per-id status.
## Always-resident ids (named cast, flip fallback) bind now;
## lazy ids load only if focus (staging-local, e.g. spawn pos)
## is within LAZY_BIND_RADIUS_M, else stay "lazy:unbound" with
## no pages loaded until tick()/update_proximity() approaches.
## focus null falls back to the ElyraProto sibling seam _process
## uses, so main needs no change; still null = deferred.
## Idempotent: second call is a no-op returning existing status.
func bind(staging: Node3D, display_height_m: float,
		focus: Variant = null) -> Dictionary:
	if _staging != null:
		return status
	if staging == null or display_height_m <= 0.0:
		push_warning("NpcSpriteLayer: bind refused (staging=%s, "
				% str(staging) + "display_height_m=%f); kits stay."
				% display_height_m)
		return status
	_staging = staging
	_ps = pixel_size_for(display_height_m)
	for id: String in SPECS:
		if is_lazy(id):
			status[id] = "lazy:unbound"
		else:
			status[id] = _bind_one(id, _ps)
	var at: Variant = focus if focus is Vector3 else _player_focus()
	if at is Vector3:
		update_proximity(at)
	return status


## Proximity lazy-bind/unbind for residency="lazy" ids only;
## always-resident ids are never touched here. Flat distance
## from focus (staging-local) to the live ground point (route pose).
## Bound + beyond unbind radius: sprite/blob freed, kit and
## nameplate restored, SpriteFrames/page refs dropped (weak
## resource cache frees the pages). Unbound + within bind
## radius: full _bind_one (load + validate, atomic fallback).
## Between radii: state held (hysteresis). A failed lazy bind
## is recorded and not retried until unbind_all().
func update_proximity(focus: Vector3) -> Dictionary:
	if _staging == null:
		return status
	for id: String in SPECS:
		if not is_lazy(id):
			continue
		var ground: Vector3 = _live_ground(id)
		var flat := Vector2(focus.x - ground.x, focus.z - ground.z)
		var dist := flat.length()
		if _sprites.has(id):
			if dist > LAZY_UNBIND_RADIUS_M:
				_unbind_one(id)
		elif _lazy_failed.has(id):
			continue
		elif dist <= LAZY_BIND_RADIUS_M:
			status[id] = _bind_one(id, _ps)
			if String(status[id]).begins_with("kit_fallback:"):
				_lazy_failed[id] = status[id]
	return status


## Release one lazy id. Refuses always-resident ids, so the
## named cast can never be dropped by a proximity bug.
func _unbind_one(id: String) -> bool:
	if not is_lazy(id) or not _sprites.has(id):
		return false
	_release_one(id)
	status[id] = "lazy:unbound"
	return true


## Free sprite+blob, restore kit/nameplate, drop page refs.
## Immediate free (not queue_free): refs go now, and a same-
## frame rebind cannot collide with a pending-free node name.
func _release_residency(id: String) -> void:
	if _residency_groups.has(id):
		ResidencyAdapter.shared().release(
				String(_residency_groups[id]))
		_residency_groups.erase(id)
	_split_states.erase(id)


## Cycle18 talk/idle swap for named cast. Acquire target
## state, swap frames, release previous; failure keeps the
## current state displayed and records it. Returns the
## state actually displayed ("" = not a split-bound id).
func _ensure_split_state(id: String, desired: String) -> String:
	if not _split_states.has(id) or not _sprites.has(id):
		return ""
	var current := String(_split_states[id])
	if desired == current:
		return current
	var adapter = ResidencyAdapter.shared()
	var gid := residency_group_for(id, desired)
	var frames := adapter.acquire_blocking(
			gid, split_path(id, desired)) as SpriteFrames
	if frames == null or _validate_state_frames(
			frames, desired) != "":
		if frames != null:
			adapter.release(gid)
		residency_status[id] = "swap_fallback:" + current \
				+ ":wanted_" + desired
		return current
	var spr := _sprites[id] as AnimatedSprite3D
	spr.sprite_frames = frames
	var old_gid := String(_residency_groups.get(id, ""))
	_residency_groups[id] = gid
	_split_states[id] = desired
	if old_gid != "":
		adapter.release(old_gid)
	residency_status[id] = "bound:" + gid
	return desired


func _release_one(id: String) -> void:
	_release_residency(id)
	var spr := _sprites.get(id) as AnimatedSprite3D
	_sprites.erase(id)
	if spr != null:
		spr.sprite_frames = null # drop frames + page refs first
		remove_child(spr)
		spr.free()
	var blob := _blobs.get(id) as Node
	_blobs.erase(id)
	if blob != null:
		remove_child(blob)
		blob.free()
	var kit := _hidden_kits.get(id) as Node3D
	_hidden_kits.erase(id)
	if kit != null and is_instance_valid(kit):
		kit.visible = true
	if _staging != null and _plate_orig_y.has(id):
		var plate := _staging.get_node_or_null(
				"Nameplate_" + id) as Node3D
		if plate != null:
			plate.position.y = float(_plate_orig_y[id])
	# _talking_id deliberately survives release (CAST8-08 G2):
	# it is dialogue state owned by set_talking(""), not sprite
	# state, so a lazy release/rebind mid-dialogue (or a preset
	# before first bind) keeps talking. unbind_all() clears it.
	_velocity.erase(id) # stale walk never resumes on rebind
	_moving.erase(id)
	_sidestep.erase(id)


## Measured residency of the currently bound set: unique
## underlying pages (AtlasTexture counts its atlas once, not
## per region) and decoded RGBA bytes (w*h*4, the residency
## audit model; mip overhead excluded, device VRAM NOT RUN).
func residency_report() -> Dictionary:
	var seen: Dictionary = {}
	var pages := 0
	var rgba_bytes := 0
	for id: String in _sprites:
		var frames := (_sprites[id] as AnimatedSprite3D).sprite_frames
		if frames == null:
			continue
		for anim: StringName in frames.get_animation_names():
			for i in frames.get_frame_count(anim):
				var tex := frames.get_frame_texture(anim, i)
				if tex is AtlasTexture:
					tex = (tex as AtlasTexture).atlas
				if tex == null or seen.has(tex.get_instance_id()):
					continue
				seen[tex.get_instance_id()] = true
				pages += 1
				var size := tex.get_size()
				rgba_bytes += int(size.x) * int(size.y) * 4
	var lazy_unbound: Array = []
	for id: String in SPECS:
		if is_lazy(id) and not _sprites.has(id):
			lazy_unbound.append(id)
	return {"bound_ids": bound_ids(), "lazy_unbound_ids": lazy_unbound,
			"pages": pages, "rgba_bytes": rgba_bytes,
			"rgba_mib": float(rgba_bytes) / 1048576.0}


func _bind_one(id: String, ps: float) -> String:
	var spec: Dictionary = SPECS[id]
	# Disabled rows are inert by design: no warning spam,
	# nothing hidden or spawned. (No SPECS row is disabled
	# today; the seam stays for future unplaced ids.)
	if not bool(spec.get("enabled", true)):
		return "kit_fallback:disabled_no_placement"
	var path := String(spec["path"])
	if path == "":
		return "kit_fallback:no_detailed_sprite"
	var ground_y := int(spec.get("ground_y", GROUND_Y))
	if ground_y <= 0 or ground_y > CELL.y:
		return _fallback(id, "bad_ground_y_%d" % ground_y)
	if not _is_staged(id):
		return _fallback(id, "not_staged")
	var kit := _staging.get_node_or_null("NPC_" + id) as Node3D
	if kit == null and bool(spec.get("kit_required", true)):
		return _fallback(id, "no_kit_body")
	var adapter = ResidencyAdapter.shared()
	var split_bound: bool = adapter.enabled \
			and id in NAMED_SPLIT_IDS
	var load_path := split_path(id, "idle") if split_bound else path
	if not ResourceLoader.exists(load_path):
		return _fallback(id, "frames_missing")
	var frames: SpriteFrames
	if adapter.enabled:
		# Pinned (displayed): loads or visibly kit-falls-back;
		# never legacy-loads around the bound. Lazy unbind
		# releases via _release_one.
		var gid := residency_group_for(id)
		frames = adapter.acquire_blocking(gid, load_path) \
				as SpriteFrames
		residency_status[id] = "bound:" + gid \
				+ (":over_budget" if bool(adapter.last_plan.get(
						"over_budget", false)) else "")
		if frames == null:
			var reason := String(adapter.failures.get(
					gid, "acquire_failed"))
			residency_status[id] = "fallback:" + reason
			return _fallback(id, "residency_" + reason)
		_residency_groups[id] = gid
		if split_bound:
			_split_states[id] = "idle"
	else:
		residency_status[id] = "disabled"
		frames = load(path) as SpriteFrames
	var err := _validate_state_frames(frames, "idle") \
			if split_bound else _validate_frames(frames,
			String(spec.get("facing_mode", "flip")))
	if err != "":
		_release_residency(id)
		return _fallback(id, err)
	# All checks passed BEFORE anything is hidden: bind is atomic
	# per id, a bad asset can never leave a hole in the town.
	var spr := AnimatedSprite3D.new()
	spr.name = "NPCSprite_" + id
	spr.sprite_frames = frames
	spr.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	spr.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	spr.alpha_scissor_threshold = ALPHA_THRESHOLD
	spr.shaded = false
	spr.double_sided = false
	# Character filter follows the Elyra lane lock (today linear+
	# mipmaps in her viewport); env Linear change must not sweep
	# this. If the lane locks nearest, change this one line.
	spr.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	# 01 s12.4/12.5: scissor body, priority 0, feet-origin sorting.
	spr.render_priority = EnvFit.PRIORITY_BODY
	spr.sorting_use_aabb_center = false
	spr.modulate = EnvFit.clamped_tint(_zone_tint, _tint_floor)
	spr.pixel_size = ps
	spr.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	RegionModels._apply_range(spr, 0.0, NpcStaging.CULL_END)
	# Spawn where the NPC actually is: a lazy rebind mid-route
	# must not pop the sprite back to its home post for a frame.
	var ground: Vector3 = _live_ground(id)
	# Parametric feet: this spec's ground_y, not a global constant.
	# Plate height below is figure_px-based and ground_y-free, so
	# 368 art and 378 art read at the same figure height.
	spr.position = ground + Vector3(0.0,
			float(ground_y - CELL.y / 2) * ps, 0.0)
	add_child(spr)
	# Desync idle loops (47: no synchronised idle): deterministic
	# per-id frame + progress offset, same speed for everyone.
	# Initial anim via anim_for: cast8dir sets have no plain
	# "idle", sector8 starts on idle_s until _face_home runs.
	var initial := anim_for(frames,
			String(spec.get("facing_mode", "flip")), 0, false)
	spr.play(initial)
	var n := frames.get_frame_count(initial)
	if n > 0:
		spr.frame = absi(hash(id)) % n
		spr.frame_progress = float(absi(hash(id)) % 100) / 100.0
	_sprites[id] = spr
	# EF7 grounding: contact ellipse always, sized from this NPC's
	# figure height (same EnvFit radii as Elyra). NPCs previously
	# had cast shadow only, so soft/long sun left them floating.
	var blob := _make_contact_blob(
			float(spec.get("figure_px", 0)) * ps)
	blob.position = ground + Vector3(0.0, EnvFit.CONTACT_LIFT_M, 0.0)
	add_child(blob)
	_blobs[id] = blob
	if kit != null:
		kit.visible = false
		_hidden_kits[id] = kit
	# Nameplate rides the figure, not the cell (cycle3 step 1).
	var plate := _staging.get_node_or_null("Nameplate_" + id) as Node3D
	if plate != null:
		if not _plate_orig_y.has(id):
			_plate_orig_y[id] = plate.position.y
		plate.position.y = ground.y \
				+ float(spec["figure_px"]) * ps + PLATE_LIFT_M
	# Facing at bind (CAST8-08 G2): a preset set_movement()
	# velocity above the exit gate faces its sector (walk or
	# slow-drift idle, same rule as bound set_movement), else a
	# ROUTES id mid-leg faces/plays its ambient pose velocity,
	# else home. Preset talk is honoured by _refresh_anim via
	# _talking_id. All before bind returns: no rendered frame
	# ever shows the home-sector placeholder.
	var preset_vel: Vector3 = _velocity.get(id, Vector3.ZERO)
	if preset_vel.length() <= WALK_EXIT_SPEED_MPS \
			and _staging != null and NpcStaging.ROUTES.has(id):
		var pose_vel: Vector3 = \
				_staging.ambient_pose(id)["velocity"]
		if pose_vel.length() > WALK_EXIT_SPEED_MPS:
			preset_vel = pose_vel
			_velocity[id] = pose_vel
			_moving[id] = pose_vel.length() \
					> WALK_ENTER_SPEED_MPS
	if preset_vel.length() > WALK_EXIT_SPEED_MPS:
		_apply_facing(id, preset_vel.normalized() * 2.0)
	else:
		_face_home(id)
	_refresh_anim(id) # talk/walk/flip state preset before bind
	return "bound"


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
	mat.render_priority = EnvFit.PRIORITY_BLOB # s12.4 blob band
	disc.material = mat
	blob.mesh = disc
	blob.rotation.y = deg_to_rad(45.0)
	var radii := EnvFit.contact_radii(figure_h_m)
	blob.scale = Vector3(radii.x, 1.0, radii.y)
	blob.sorting_use_aabb_center = false
	blob.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	return blob


## EF8 shared light for every bound NPC (and future binds), clamped
## to the readability floor. Default neutral = no visual change
## until the integrator wires per-map presets (04 EF8).
func set_zone_tint(zone: Color,
		floor_amount: float = EnvFit.TINT_FLOOR_DEFAULT) -> void:
	_zone_tint = zone
	_tint_floor = floor_amount
	var tint := EnvFit.clamped_tint(zone, floor_amount)
	for id: String in _sprites:
		(_sprites[id] as AnimatedSprite3D).modulate = tint


## Kit ids stage in STAGED; detailed ambient in DETAILED_STAGED.
static func _is_staged(id: String) -> bool:
	return NpcStaging.STAGED.has(id) \
			or NpcStaging.DETAILED_STAGED.has(id)


static func _ground(id: String) -> Vector3:
	if NpcStaging.STAGED.has(id):
		return NpcStaging.STAGED[id]
	return NpcStaging.DETAILED_STAGED[id]


## Live ground point: route ids report their ambient pose
## (talk-freeze aware), everyone else their staged post.
## Lazy-bind radii, spawn placement and dwell facing all
## measure from here, so they follow the walker (cycle6).
func _live_ground(id: String) -> Vector3:
	if _staging != null and NpcStaging.ROUTES.has(id):
		return _staging.ambient_pose(id)["pos"]
	return _ground(id)


func _fallback(id: String, reason: String) -> String:
	push_warning("NpcSpriteLayer: %s stays kit body (%s)." % [id, reason])
	return "kit_fallback:" + reason


## Per-state validation (cycle18 split .tres): exactly one
## state's 8 dirs at the shared cell contract.
func _validate_state_frames(frames: SpriteFrames,
		state_name: String) -> String:
	if frames == null:
		return "frames_not_spriteframes"
	for dir_name: String in SECTOR_DIRS:
		var anim := StringName(state_name + "_" + dir_name)
		if not _has_frames(frames, anim):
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


## Frames must carry their mode's anims at cell height 384;
## width 256, or 320 exception (warned). flip requires plain
## idle+talk. sector8 requires every idle_<dir> (1+ frames each;
## detailed dir PNGs are single-frame idles) plus a complete
## talk route: either all 8 talk_<dir> (named cast8dir sets,
## which carry no plain idle/talk) or plain talk (detailed
## lane). A partial talk_<dir> set is rejected even if plain
## talk exists, so a partial 8-dir set falls back whole, never
## pops to a missing anim mid-turn. Anything else is rejected
## to kit, never silently scaled. Baseline (368 vs 378) is NOT
## checked here: it cannot be read from a texture, it is the
## spec's ground_y contract with the art lane.
func _validate_frames(frames: SpriteFrames,
		facing_mode: String = "flip") -> String:
	if frames == null:
		return "frames_not_spriteframes"
	var anims: Array[StringName] = []
	if facing_mode == "sector8":
		for dir_name: String in SECTOR_DIRS:
			anims.append(StringName("idle_" + dir_name))
		var has_talk_dir := false
		for dir_name: String in SECTOR_DIRS:
			if _has_frames(frames,
					StringName("talk_" + dir_name)):
				has_talk_dir = true
				break
		if has_talk_dir:
			for dir_name: String in SECTOR_DIRS:
				anims.append(StringName("talk_" + dir_name))
		else:
			anims.append(&"talk")
	else:
		anims = [&"idle", &"talk"]
	for anim in anims:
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
			push_warning("NpcSpriteLayer: 320-wide cell exception; "
					+ "pixel_size/baseline still shared, refit to "
					+ "256 when cast lane lands.")
		elif int(size.x) != CELL.x:
			return "cell_width_%d" % int(size.x)
	return ""


## Dialogue hook: speaker ids in data are alba/nia/maren plus
## repairer/trader (cycle19: aliased to millow_repairer/
## ford_trader SPECS ids so their talk_<dir> sets play;
## elyra/stage/choice idle everyone).
## Wire from main _on_dialogue_line_shown + dialogue_finished("").
## Named cast8dir sets carry talk_<dir> for all 8 sectors, so the
## speaker talks in whatever sector she faces; detailed sector8
## sets (plain S-facing talk only) talk in the front arc
## (s/se/sw) and keep the sector idle facing away, rather than
## snapping the body around to talk. See anim_for().
func set_talking(speaker_id: String) -> void:
	# Preset-safe (CAST8-08 G2): a known SPECS id is stored
	# even before bind / while lazy-unbound and honoured at
	# _bind_one; unknown ids and "" clear. Talk wins over
	# walk in anim_for, so a preset talker never walks.
	var resolved: String = {"repairer": "millow_repairer",
			"trader": "ford_trader"}.get(speaker_id, speaker_id)
	_talking_id = resolved if SPECS.has(resolved) else ""
	for id: String in _sprites:
		_refresh_anim(id)


func _refresh_anim(id: String) -> void:
	var spr := _sprites[id] as AnimatedSprite3D
	var mode := String(SPECS[id].get("facing_mode", "flip"))
	var sector := int(_sector.get(id, 0))
	var talking := id == _talking_id
	if _split_states.has(id):
		# Swap idle<->talk pages first; on failure the shown
		# state decides the anim so no missing anim plays.
		var shown := _ensure_split_state(
				id, "talk" if talking else "idle")
		talking = shown == "talk"
	var moving := bool(_moving.get(id, false))
	var want := anim_for(spr.sprite_frames, mode, sector,
			talking, moving)
	if mode == "sector8":
		# flip_h only for mirror-derived walk; cleared for
		# authored walk/idle/talk so a westward leg never
		# leaves the next idle mirrored.
		spr.flip_h = anim_flip_for(spr.sprite_frames, mode,
				sector, talking, moving)
	if spr.animation != want:
		spr.play(want)


## Movement drive for a bound (or not-yet-bound) sprite NPC:
## flat velocity m/s. Above the walk gate the sprite faces
## its velocity sector and plays walk; at/below it, sector
## idle (talk still wins). Position is the caller's/staging's
## job except for ROUTES ids, whose tick() sync moves the
## sprite+blob to the ambient pose. Unknown id: refused.
func set_movement(id: String, velocity: Vector3) -> bool:
	if not SPECS.has(id):
		return false
	var flat := Vector3(velocity.x, 0.0, velocity.z)
	_velocity[id] = flat
	var speed := flat.length()
	var was := bool(_moving.get(id, false))
	var now := speed > (WALK_EXIT_SPEED_MPS if was
			else WALK_ENTER_SPEED_MPS)
	_moving[id] = now
	# Facing follows intended direction above the exit gate
	# even before walk starts; zero/tiny velocity keeps the
	# last sector (no spin on jitter). Normalised: sector_for's
	# deadzone is a distance, velocity magnitude must not read
	# as "too close".
	if speed > WALK_EXIT_SPEED_MPS:
		if _sprites.has(id):
			_apply_facing(id, flat.normalized() * 2.0)
		elif String(SPECS[id].get("facing_mode", "flip")) \
				== "sector8":
			# Preset before bind / while lazy-unbound
			# (CAST8-08 G2): store the sector now so bind
			# plays walk/idle in the velocity sector, not
			# the home sector for a frame. Flip ids store
			# velocity only; _bind_one applies the flip.
			_sector[id] = sector_for(
					flat.normalized() * 2.0,
					int(_sector.get(id, -1)))
	if _sprites.has(id):
		_refresh_anim(id)
	return true


func movement_speed(id: String) -> float:
	return (_velocity.get(id, Vector3.ZERO) as Vector3).length()


## Walk-gate state (speed above threshold). True does not
## promise a walk anim is playing: a set with no walk route
## for the sector (named cast) idles while moving.
func is_moving(id: String) -> bool:
	return bool(_moving.get(id, false))


func bound_ids() -> Array:
	return _sprites.keys()


## Restore every kit body + nameplate; drop sprites and page
## refs; clear lazy-failure records so a rebind retries. Safe
## anytime, including before bind().
func unbind_all() -> void:
	for id: String in _sprites.keys():
		_release_one(id)
	_blobs.clear()
	_sprites.clear()
	_sector.clear()
	_hidden_kits.clear()
	_plate_orig_y.clear()
	_lazy_failed.clear()
	_velocity.clear()
	_moving.clear()
	_sidestep.clear()
	_talking_id = ""
	_ps = 0.0
	_staging = null
	status.clear()


func _face_home(id: String, ground: Variant = null) -> void:
	# Vignette home_target if specced, else plaza centre (kit
	# parity). ground = where the sprite stands now (route
	# dwell POI), defaulting to the staged post.
	var target: Vector3 = SPECS[id].get("home_target", Vector3(0, 0, 2))
	var at: Vector3 = ground if ground is Vector3 else _ground(id)
	_apply_facing(id, target - at)


func _apply_facing(id: String, to_target: Vector3) -> void:
	if String(SPECS[id].get("facing_mode", "flip")) == "sector8":
		var sector := sector_for(to_target,
				int(_sector.get(id, -1)))
		if sector != int(_sector.get(id, -1)):
			_sector[id] = sector
			_refresh_anim(id)
	else:
		_apply_flip(id, to_target)


func _apply_flip(id: String, to_target: Vector3) -> void:
	var spr := _sprites.get(id) as AnimatedSprite3D
	if spr == null:
		return
	var side := to_target.dot(SCREEN_RIGHT)
	if absf(side) < FLIP_DEADZONE_M:
		return # keep last flip, no flicker on the axis
	var faces_right := side > 0.0
	spr.flip_h = faces_right != ART_FACES_RIGHT


## Move sprite+contact blob to a ground point, feet planted
## (same ground_y offset as bind). Ambient route sync only.
func _place_sprite(id: String, ground: Vector3) -> void:
	var spr := _sprites.get(id) as AnimatedSprite3D
	if spr == null:
		return
	var ground_y := int(SPECS[id].get("ground_y", GROUND_Y))
	spr.position = ground + Vector3(0.0,
			float(ground_y - CELL.y / 2) * _ps, 0.0)
	var blob := _blobs.get(id) as Node3D
	if blob != null:
		blob.position = ground + Vector3(0.0,
				EnvFit.CONTACT_LIFT_M, 0.0)


## Face the player inside FACE_RANGE, else home (kit parity).
## Moving sprites face velocity and play walk (CAST8-04);
## bound ROUTES ids sync position/speed from staging ambient
## pose. A Vector3 focus first drives proximity lazy-bind/unbind, so
## an approaching player binds detailed sets before facing is
## applied and a departing one releases them. focus null =
## home facing (tests/capture) and leaves lazy state untouched.
func tick(focus: Variant = null) -> void:
	if focus is Vector3:
		update_proximity(focus)
	for id: String in _sprites:
		var ground: Vector3 = _ground(id)
		if NpcStaging.ROUTES.has(id) and _staging != null:
			# Ambient walker with a sprite set (cycle6: the 6
			# detailed ids; T3 villagers stay kit-only): staging
			# pose owns position, speed owns walk vs idle.
			var pose: Dictionary = _staging.ambient_pose(id)
			ground = pose["pos"]
			# Sidestep yield (kit parity, 47 never-block):
			# smoothed visual offset off the route line while
			# Elyra is close; talk-frozen bodies hold instead.
			var want := Vector3.ZERO
			if focus is Vector3 \
					and not _staging.is_talk_frozen(id):
				want = NpcStaging.sidestep_offset(ground, focus)
			var cur: Vector3 = _sidestep.get(id, Vector3.ZERO)
			cur = cur.lerp(want, 0.18)
			_sidestep[id] = cur
			_place_sprite(id, ground + cur)
			set_movement(id, pose["velocity"])
			if not bool(_moving.get(id, false)):
				# Dwell / talk-freeze: face Elyra inside
				# FACE_RANGE (kit parity), else the vignette
				# home_target at the home POI, else the plaza
				# (route_pose dwell yaw). Idle_<dir> follows.
				var faced := false
				if focus is Vector3:
					var to_focus: Vector3 = \
							(focus as Vector3) - ground
					to_focus.y = 0.0
					if to_focus.length() <= FACE_RANGE \
							and to_focus.length() > 0.05:
						_apply_facing(id, to_focus)
						faced = true
				if not faced:
					if ground.distance_to(_ground(id)) < 0.01:
						_face_home(id, ground)
					else:
						var yaw := float(pose["yaw"])
						_apply_facing(id, Vector3(
								sin(yaw), 0.0, cos(yaw)))
				_refresh_anim(id)
			continue
		if bool(_moving.get(id, false)):
			# Travelling sprite faces its velocity, not the
			# player/home; set_movement already applied it,
			# re-assert so tick() cannot snap it back.
			var vel: Vector3 = _velocity.get(id, Vector3.ZERO)
			_apply_facing(id, vel.normalized() * 2.0)
			_refresh_anim(id)
			continue
		if focus is Vector3:
			var to_focus: Vector3 = (focus as Vector3) - ground
			to_focus.y = 0.0
			if to_focus.length() <= FACE_RANGE \
					and to_focus.length() > 0.05:
				_apply_facing(id, to_focus)
				continue
		_face_home(id)


## Player position in staging-local coords via the ElyraProto
## sibling seam, or null. tick()/proximity compare against
## staging-local ground points, so the focus must be staging-
## local too; subtracting this layer's origin only matched
## when both layer and staging sat at the world origin.
func _player_focus() -> Variant:
	var parent := get_parent()
	if parent == null:
		return null
	var player := parent.get_node_or_null("ElyraProto") as Node3D
	if player == null:
		return null
	if _staging != null and _staging.is_inside_tree() \
			and player.is_inside_tree():
		return _staging.to_local(player.global_position)
	return player.global_position


func _process(_delta: float) -> void:
	# No _sprites.is_empty() guard: with every lazy id unbound
	# (and even if a named set failed) proximity must still run
	# so approaching rebinds. Before bind() tick() is a no-op
	# facing loop over an empty set.
	if manual_mode:
		return
	tick(_player_focus())
