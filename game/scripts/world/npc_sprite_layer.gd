class_name NpcSpriteLayer
extends Node3D
## STAGED SNIPPET — not wired. Integrator drops this into
## scripts/world/npc_sprite_layer.gd at merge (checklist cycle3 NPC
## steps 1-4, 6). Prep lane wrote it disjoint; main/town/cast untouched.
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
## Cycle2 (prep only): the 6 detailed-NPC ids are in SPECS as
## parametric DISABLED rows (enabled=false, ground_y=378,
## facing_mode="sector8", kit_required=false). They have no STAGED
## placement or canon name yet, so bind() reports
## kit_fallback:disabled_no_placement for each and touches nothing.
## Enabling one later = placement + canon + SpriteFrames + flip
## enabled to true; no code change. See README cycle2 section for
## the 378->368 re-anchor formula and the sector-selection design.
##
## Playbooks: 47 (idle/talk states, face talker, no synchronised
## idle loops), 42 (talk entry/exit owned by dialogue, interact
## point unchanged), 01 s11 via Elyra controller (FIXED_Y billboard,
## alpha-cut discard, cast_shadow on).

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const CELL := Vector2i(256, 384)
const CELL_W_EXCEPTION := 320 ## cast_ch1 weapon/banner clearance
const GROUND_Y := 368 ## feet baseline px, frozen rule
const DETAILED_GROUND_Y := 378 ## detailed-lane feet px (cycle2)
const FACE_RANGE := 6.0 ## m, mirrors NpcStaging.FACE_RANGE
const PLATE_LIFT_M := 0.28 ## nameplate above figure top (cycle3)
const ALPHA_THRESHOLD := 0.5 ## matches Elyra controller default
## Art is single front/right facing (no 8-dir cast set). If capture
## shows the authored facing is screen-left, flip this ONE const.
const ART_FACES_RIGHT := true
## Screen-right in world at locked iso yaw 45 (cam looks -X,-Z):
## flip/sector decisions are made in screen space, billboard does
## the rest. TOWARD_CAMERA is the opposite of the view direction
## flattened: a character facing it faces the viewer (authored "s").
const SCREEN_RIGHT := Vector3(0.7071, 0.0, -0.7071)
const TOWARD_CAMERA := Vector3(0.7071, 0.0, 0.7071)
const FLIP_DEADZONE_M := 0.15 ## hysteresis, no flip flicker (47)
## Sector8 (cycle2 design, detailed ids only): authored dirs are
## screen-relative, s = facing viewer, e = screen-right, n = away.
## Index = round(phi/45) mod 8, phi measured from TOWARD_CAMERA
## toward SCREEN_RIGHT. If capture shows the authored set is
## world-compass instead, rotate by adding a constant offset to
## the index in sector_for() — one place, then re-capture.
const SECTOR_DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const SECTOR_HYSTERESIS_DEG := 7.5 ## past the 22.5 boundary

## id -> spec. Parametric fields (cycle2; defaults in _bind_one):
##   path         SpriteFrames res:// path, "" = none delivered yet
##   figure_px    figure height in cell (plate height; verify at
##                import against measured bbox, target != measured)
##   enabled      false = row exists but bind() never touches it
##   ground_y     feet baseline px for THIS art (368 frozen rule;
##                378 detailed lane until re-anchored, see README)
##   facing_mode  "flip" (single front art + flip_h) or "sector8"
##                (idle_<dir> anims, talk front-arc only)
##   kit_required true = a kit NPC_<id> must exist to hide;
##                false = spawn standalone once staged (new NPCs
##                with no kit body; nameplate stays optional)
## Adding a future NPC is one row here + a STAGED entry in
## NpcStaging; nothing else moves.
const SPECS := {
	"alba": {"path": "res://assets/characters/cast_ch1/alba_spriteframes.tres",
			"figure_px": 308, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "flip", "kit_required": true},
	"nia": {"path": "res://assets/characters/cast_ch1/nia_spriteframes.tres",
			"figure_px": 262, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "flip", "kit_required": true},
	"maren": {"path": "res://assets/characters/cast_ch1/maren_spriteframes.tres",
			"figure_px": 336, "enabled": true, "ground_y": GROUND_Y,
			"facing_mode": "flip", "kit_required": true},
	"millow_repairer": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "flip",
			"kit_required": true},
	"ford_trader": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "flip",
			"kit_required": true},
	"villager_woman": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "flip",
			"kit_required": true},
	"villager_man": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "flip",
			"kit_required": true},
	"villager_child": {"path": "", "figure_px": 0, "enabled": true,
			"ground_y": GROUND_Y, "facing_mode": "flip",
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
			"kit_required": false},
	"guard_captain": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_guard_captain_spriteframes.tres",
			"figure_px": 352, "enabled": true,
			"home_target": Vector3(20.5, 0, 2.2),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false},
	"innkeeper": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_innkeeper_spriteframes.tres",
			"figure_px": 330, "enabled": true,
			"home_target": Vector3(0, 0, 0),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false},
	"scout_cartographer": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_scout_cartographer_spriteframes.tres",
			"figure_px": 322, "enabled": true,
			"home_target": Vector3(9.5, 0, 8),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false},
	"smith": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_smith_spriteframes.tres",
			"figure_px": 326, "enabled": true,
			"home_target": Vector3(-5.2, 0, -1.2),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false},
	"messenger_boy": {
			"path": "res://assets/npc_detailed_ch1/spriteframes_y368/npc_messenger_boy_spriteframes.tres",
			"figure_px": 258, "enabled": true,
			"home_target": Vector3(0, 0, 2),
			"ground_y": GROUND_Y, "facing_mode": "sector8",
			"kit_required": false},
}

var manual_mode := false ## capture/tests drive tick() themselves
var status: Dictionary = {} ## id -> bound|kit_fallback:<reason>
var _sprites: Dictionary = {} ## id -> AnimatedSprite3D
var _sector: Dictionary = {} ## id -> current sector8 index
var _hidden_kits: Array[Node3D] = []
var _plate_orig_y: Dictionary = {}
var _staging: Node3D = null
var _talking_id := ""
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


## Bind onto a built NpcStaging node. Returns per-id status.
## Idempotent: second call is a no-op returning existing status.
func bind(staging: Node3D, display_height_m: float) -> Dictionary:
	if _staging != null:
		return status
	if staging == null or display_height_m <= 0.0:
		push_warning("NpcSpriteLayer: bind refused (staging=%s, "
				% str(staging) + "display_height_m=%f); kits stay."
				% display_height_m)
		return status
	_staging = staging
	var ps := pixel_size_for(display_height_m)
	for id: String in SPECS:
		status[id] = _bind_one(id, ps)
	return status


func _bind_one(id: String, ps: float) -> String:
	var spec: Dictionary = SPECS[id]
	# Disabled rows (detailed lane, no placement/canon yet) are
	# inert by design: no warning spam, nothing hidden or spawned.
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
	if not ResourceLoader.exists(path):
		return _fallback(id, "frames_missing")
	var frames := load(path) as SpriteFrames
	var err := _validate_frames(frames,
			String(spec.get("facing_mode", "flip")))
	if err != "":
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
	var ground: Vector3 = _ground(id)
	# Parametric feet: this spec's ground_y, not a global constant.
	# Plate height below is figure_px-based and ground_y-free, so
	# 368 art and 378 art read at the same figure height.
	spr.position = ground + Vector3(0.0,
			float(ground_y - CELL.y / 2) * ps, 0.0)
	add_child(spr)
	# Desync idle loops (47: no synchronised idle): deterministic
	# per-id frame + progress offset, same speed for everyone.
	spr.play(&"idle")
	var n := frames.get_frame_count(&"idle")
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
		_hidden_kits.append(kit)
	# Nameplate rides the figure, not the cell (cycle3 step 1).
	var plate := _staging.get_node_or_null("Nameplate_" + id) as Node3D
	if plate != null:
		_plate_orig_y[id] = plate.position.y
		plate.position.y = ground.y \
				+ float(spec["figure_px"]) * ps + PLATE_LIFT_M
	_face_home(id)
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


func _fallback(id: String, reason: String) -> String:
	push_warning("NpcSpriteLayer: %s stays kit body (%s)." % [id, reason])
	return "kit_fallback:" + reason


## Frames must carry idle+talk at cell height 384; width 256, or
## 320 exception (warned). sector8 additionally requires every
## idle_<dir> (1+ frames each; detailed dir PNGs are single-frame
## idles) so a partial 8-dir set falls back whole, never pops to
## a missing anim mid-turn. Anything else is rejected to kit,
## never silently scaled. Baseline (368 vs 378) is NOT checked
## here: it cannot be read from a texture, it is the spec's
## ground_y contract with the art lane.
func _validate_frames(frames: SpriteFrames,
		facing_mode: String = "flip") -> String:
	if frames == null:
		return "frames_not_spriteframes"
	var anims: Array[StringName] = [&"idle", &"talk"]
	if facing_mode == "sector8":
		for dir_name: String in SECTOR_DIRS:
			anims.append(StringName("idle_" + dir_name))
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


## Dialogue hook: speaker ids in data are exactly alba/nia/maren
## (plus elyra/stage/choice/repairer/trader, which idle everyone).
## Wire from main _on_dialogue_line_shown + dialogue_finished("").
## sector8 talk art is S-facing only, so talk plays only in the
## front arc (s/se/sw); facing away, the sector idle continues
## rather than snapping the body around to talk.
func set_talking(speaker_id: String) -> void:
	_talking_id = speaker_id if _sprites.has(speaker_id) else ""
	for id: String in _sprites:
		_refresh_anim(id)


func _refresh_anim(id: String) -> void:
	var spr := _sprites[id] as AnimatedSprite3D
	var want := &"idle"
	if String(SPECS[id].get("facing_mode", "flip")) == "sector8":
		var sector := int(_sector.get(id, 0))
		want = StringName("idle_" + SECTOR_DIRS[sector])
		if id == _talking_id and sector in [0, 1, 7]:
			want = &"talk"
	elif id == _talking_id:
		want = &"talk"
	if spr.animation != want:
		spr.play(want)


func bound_ids() -> Array:
	return _sprites.keys()


## Restore every kit body + nameplate; drop sprites. Safe anytime.
func unbind_all() -> void:
	for id: String in _sprites:
		(_sprites[id] as Node).queue_free()
		var plate: Node3D = null
		if _staging != null:
			plate = _staging.get_node_or_null(
					"Nameplate_" + id) as Node3D
		if plate != null and _plate_orig_y.has(id):
			plate.position.y = float(_plate_orig_y[id])
	for kit in _hidden_kits:
		if is_instance_valid(kit):
			kit.visible = true
	for id: String in _blobs:
		(_blobs[id] as Node).queue_free()
	_blobs.clear()
	_sprites.clear()
	_sector.clear()
	_hidden_kits.clear()
	_plate_orig_y.clear()
	_talking_id = ""
	_staging = null
	status.clear()


func _face_home(id: String) -> void:
	# Vignette home_target if specced, else plaza centre (kit parity).
	var target: Vector3 = SPECS[id].get("home_target", Vector3(0, 0, 2))
	_apply_facing(id, target - _ground(id))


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


## Face the player inside FACE_RANGE, else home (kit parity).
## focus null = home facing (tests/capture).
func tick(focus: Variant = null) -> void:
	for id: String in _sprites:
		var ground: Vector3 = _ground(id)
		if focus is Vector3:
			var to_focus: Vector3 = (focus as Vector3) - ground
			to_focus.y = 0.0
			if to_focus.length() <= FACE_RANGE \
					and to_focus.length() > 0.05:
				_apply_facing(id, to_focus)
				continue
		_face_home(id)


func _process(_delta: float) -> void:
	if manual_mode or _sprites.is_empty():
		return
	var focus: Variant = null
	var parent := get_parent()
	if parent != null:
		var player := parent.get_node_or_null("ElyraProto") as Node3D
		if player != null:
			# tick() compares against staging-local ground points,
			# so the focus must be staging-local too. Subtracting
			# this layer's origin only matched when both layer and
			# staging sat at the world origin.
			focus = _staging.to_local(player.global_position) \
					if _staging != null and _staging.is_inside_tree() \
					else player.global_position
	tick(focus)
