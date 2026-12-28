class_name CastCatalog
extends RefCounted
## Cycle 8 Q4/Q6 candidate cast catalogue (NOT final; independent QC owed).
## Single source for candidate SpriteFrames + dialogue portraits so NPC
## triggers, the portrait overlay and QA all read the same paths.
## Elyra identity: C Battlefield Wanderer, hood off (canon). New art is
## 256 PPU; the 16-dir atlas is a legacy migration input, labelled as such
## and never presented as a new production tier. White crystal shards are
## a separate layer and are not baked into any frame referenced here.
##
## validate() measures the real resources, not just their paths: every
## frame texture (AtlasTexture region included) must match the declared
## cell, the foot pivot must sit inside the cell's lower-centre, idle
## animations must loop at a calm speed with the declared frame floor,
## and portraits must be exactly PORTRAIT_SIZE. A path that exists but
## holds the wrong-sized art is a failure, not a pass.

const STATUS := "candidate_not_final"
const PPU_NEW_ART := 256
## Candidate portrait art on disk is 256x256 for every speaker who has
## one (assets/ui/portraits/, integrator repoint 2026-12-27). Mixed
## sizes would mean mixed pixel density in the same UI slot, so exact
## size is the contract.
const PORTRAIT_SIZE := Vector2(256, 256)
## Idle is a breathing loop, not an action: calm speed band only.
## (Dash runs 25 fps and attack 12 fps; neither may pose as idle.)
const IDLE_SPEED_MIN := 0.5
const IDLE_SPEED_MAX := 8.0
const ANIM_SPEED_MAX := 60.0
## Gap kept between an NPC's head (top of cell) and its prompt scrim.
const PROMPT_HEAD_GAP := 10.0
## Head height assumed for an unknown cast id, so a prompt still lands
## somewhere sane instead of on the feet. Known ids never use this.
const FALLBACK_HEAD_TOP_Y := -170.0

## speaker id -> portrait texture ("" = no candidate art on disk; the UI
## must show the nameplate only, never a substitute face).
const PORTRAITS := {
	"elyra": "res://assets/ui/portraits/portrait_elyra.png",
	"nia": "res://assets/ui/portraits/portrait_nia.png",
	"maren": "res://assets/ui/portraits/portrait_maren.png",
	"alba": "res://assets/ui/portraits/portrait_alba.png",
	"repairer": "",
	"trader": "",
	"stage": "",
}
const SPEAKER_NAMES := {
	"elyra": "Elyra", "nia": "Nia", "maren": "Maren Holt",
	"alba": "Sister Alba", "repairer": "Millow Repairer",
	"trader": "Ford Trader", "stage": "",
}
## cast id -> {frames, ppu, cell, foot, idle_anim, idle_min_frames, note}.
## Cell/foot are in texture pixels. idle_anim "" means the set honestly
## has no idle (Elyra dash is dash-only); validate() then requires that
## no animation is *named* idle either, so a mislabelled action loop
## cannot sneak in. Legacy idle is a single static frame, declared as
## such instead of pretending to the 2-frame candidate standard.
const CAST := {
	"elyra_dash": {
		"frames": "res://assets/cast/elyra_dash_frames.tres", "ppu": 256,
		"cell": Vector2(512, 768), "foot": Vector2(256, 640),
		"idle_anim": "", "idle_min_frames": 0,
		"note": "Elyra C hood-off dash, 8 dirs x 4 frames, candidate; dash-only, no idle",
	},
	"elyra_legacy16": {
		"frames": "res://assets/cast/elyra_legacy16_frames.tres", "ppu": 48,
		"cell": Vector2(96, 128), "foot": Vector2(48, 116),
		"idle_anim": "idle_s", "idle_min_frames": 1,
		"note": "legacy 16-dir migration input only, not 256 PPU production; static 1-frame idle",
	},
	## Integrator 2026-12-27: legacy assets/cast/*.tres absent after art
	## reset (NPCs drew nothing); static single-frame candidate bodies
	## from the Ch.1 cast batch, honestly 1-frame idle, not animated.
	"nia": {
		"frames": "res://assets/world/west/cast/char_nia.png", "ppu": 256,
		"cell": Vector2(256, 320), "foot": Vector2(128, 308), # cycle7 diet
		"idle_anim": "idle", "idle_min_frames": 1,
		"note": "static single-frame candidate body; animation owed",
	},
	"maren": {
		"frames": "res://assets/world/west/cast/char_maren.png", "ppu": 256,
		"cell": Vector2(256, 320), "foot": Vector2(128, 308), # cycle7 diet
		"idle_anim": "idle", "idle_min_frames": 1,
		"note": "static single-frame candidate body; Maren is a man; animation owed",
	},
	"alba": {
		"frames": "res://assets/world/west/cast/char_alba.png", "ppu": 256,
		"cell": Vector2(256, 320), "foot": Vector2(128, 308), # cycle7 diet
		"idle_anim": "idle", "idle_min_frames": 1,
		"note": "static single-frame candidate body; animation owed",
	},
}


static func portrait_path(speaker: String) -> String:
	return String(PORTRAITS.get(speaker, ""))


static func speaker_name(speaker: String) -> String:
	return String(SPEAKER_NAMES.get(speaker, speaker))


static func load_portrait(speaker: String) -> Texture2D:
	var path := portrait_path(speaker)
	if path == "" or not ResourceLoader.exists(path):
		return null
	return load(path) as Texture2D


static func load_frames(cast_id: String) -> SpriteFrames:
	if not CAST.has(cast_id):
		return null
	var path := String((CAST[cast_id] as Dictionary)["frames"])
	if not ResourceLoader.exists(path):
		return null
	if path.ends_with(".png"):
		## Static candidate body: one honest idle frame, calm loop.
		var frames := SpriteFrames.new()
		if frames.has_animation(&"default"):
			frames.remove_animation(&"default")
		frames.add_animation(&"idle")
		frames.add_frame(&"idle", load(path) as Texture2D)
		frames.set_animation_speed(&"idle", 1.0)
		frames.set_animation_loop(&"idle", true)
		return frames
	return load(path) as SpriteFrames


static func cell_size(cast_id: String) -> Vector2:
	if not CAST.has(cast_id):
		return Vector2.ZERO
	return (CAST[cast_id] as Dictionary)["cell"]


static func foot_point(cast_id: String) -> Vector2:
	if not CAST.has(cast_id):
		return Vector2.ZERO
	return (CAST[cast_id] as Dictionary)["foot"]


## Offset so an AnimatedSprite2D (centred) puts its foot pivot on the
## node origin, scaled to the caller's world scale. Y-sort by feet.
static func foot_offset(cast_id: String, world_scale: float) -> Vector2:
	if not CAST.has(cast_id):
		return Vector2.ZERO
	return (cell_size(cast_id) * 0.5 - foot_point(cast_id)) * world_scale


## Y of the top of the sprite cell relative to the foot origin, at the
## caller's world scale. With the foot pivot on the origin, the cell
## top sits foot.y pixels above it — so a taller NPC (Maren, 318) gets
## a higher prompt than a shorter one (Nia, 278) at any scale, instead
## of one hard-coded offset floating differently over every head.
static func head_top_y(cast_id: String, world_scale: float) -> float:
	if not CAST.has(cast_id):
		return FALLBACK_HEAD_TOP_Y * maxf(world_scale, 0.0) \
			if world_scale > 0.0 else FALLBACK_HEAD_TOP_Y
	return -foot_point(cast_id).y * world_scale


## Top-left position for a prompt of prompt_size centred over the head,
## its bottom edge PROMPT_HEAD_GAP above the cell top.
static func prompt_position(cast_id: String, world_scale: float,
		prompt_size: Vector2) -> Vector2:
	return Vector2(-prompt_size.x * 0.5,
		head_top_y(cast_id, world_scale) - PROMPT_HEAD_GAP - prompt_size.y)


## Pure geometry contract, split out so QA can feed it bad pivots
## without touching the catalogue. Feet belong in the lower half of
## the cell and horizontally in its middle half: a pivot at a corner
## or mid-torso breaks Y-sort, grounding and prompt placement alike.
static func check_geometry(cell: Vector2, foot: Vector2) -> Array[String]:
	var failures: Array[String] = []
	if cell.x <= 0.0 or cell.y <= 0.0:
		failures.append("cell not positive: %s" % cell)
		return failures
	if foot.x < 0.0 or foot.x > cell.x or foot.y < 0.0 or foot.y > cell.y:
		failures.append("foot %s outside cell %s" % [foot, cell])
	if foot.y < cell.y * 0.5:
		failures.append("foot %s not in lower half of cell %s" % [foot, cell])
	if foot.x < cell.x * 0.25 or foot.x > cell.x * 0.75:
		failures.append("foot %s not in middle half of cell %s" % [foot, cell])
	return failures


static func check_portrait_size(size: Vector2) -> Array[String]:
	if size == PORTRAIT_SIZE:
		return []
	return ["portrait size %s != %s" % [size, PORTRAIT_SIZE]]


## Idle contract for one animation: present, enough frames, looping,
## calm speed. Split out for synthetic bad-idle tests.
static func check_idle(frames: SpriteFrames, anim: StringName,
		min_frames: int) -> Array[String]:
	var failures: Array[String] = []
	if frames == null or not frames.has_animation(anim):
		return ["idle animation missing: %s" % anim]
	if frames.get_frame_count(anim) < min_frames:
		failures.append("idle %s has %d frames, need >= %d" % [
			anim, frames.get_frame_count(anim), min_frames])
	if not frames.get_animation_loop(anim):
		failures.append("idle %s does not loop" % anim)
	var speed := frames.get_animation_speed(anim)
	if speed < IDLE_SPEED_MIN or speed > IDLE_SPEED_MAX:
		failures.append("idle %s speed %.2f outside %.2f..%.2f" % [
			anim, speed, IDLE_SPEED_MIN, IDLE_SPEED_MAX])
	return failures


static func _is_idle_name(anim: StringName) -> bool:
	var n := String(anim)
	return n == "idle" or n.begins_with("idle_")


## Structural + measured check for QA/headless. Additive over the old
## {ok, failures, status, cast_ids} shape: "checked" counts what was
## actually measured, so an empty catalogue cannot pass vacuously.
static func validate() -> Dictionary:
	var failures: Array[String] = []
	var checked := {"portraits": 0, "cast": 0, "animations": 0, "frames": 0}
	var seen_portraits := {}
	for speaker: String in PORTRAITS:
		var path := portrait_path(speaker)
		if path == "":
			continue ## Nameplate-only is honest; a substitute face is not.
		if seen_portraits.has(path):
			failures.append("portrait shared by %s and %s: %s" % [
				seen_portraits[path], speaker, path])
		seen_portraits[path] = speaker
		var tex := load_portrait(speaker)
		if tex == null:
			failures.append("missing portrait: " + path)
			continue
		checked["portraits"] += 1
		for f: String in check_portrait_size(tex.get_size()):
			failures.append("%s: %s" % [speaker, f])
	for cast_id: String in CAST:
		var entry: Dictionary = CAST[cast_id]
		var cell: Vector2 = entry["cell"]
		var foot: Vector2 = entry["foot"]
		for f: String in check_geometry(cell, foot):
			failures.append("%s: %s" % [cast_id, f])
		var ppu := int(entry["ppu"])
		if ppu <= 0:
			failures.append("%s: ppu not positive: %d" % [cast_id, ppu])
		elif ppu != PPU_NEW_ART and not String(entry["note"]).contains("legacy"):
			failures.append("%s: ppu %d is not %d and not labelled legacy" % [
				cast_id, ppu, PPU_NEW_ART])
		var frames := load_frames(cast_id)
		if frames == null:
			failures.append("missing SpriteFrames: " + cast_id)
			continue
		checked["cast"] += 1
		if frames.get_animation_names().is_empty():
			failures.append("no animations: " + cast_id)
		var idle_anim := String(entry["idle_anim"])
		if idle_anim != "":
			for f: String in check_idle(frames, StringName(idle_anim),
					int(entry["idle_min_frames"])):
				failures.append("%s: %s" % [cast_id, f])
		for anim: StringName in frames.get_animation_names():
			checked["animations"] += 1
			var count := frames.get_frame_count(anim)
			if count == 0:
				failures.append("empty animation %s/%s" % [cast_id, anim])
			var speed := frames.get_animation_speed(anim)
			if speed <= 0.0 or speed > ANIM_SPEED_MAX:
				failures.append("%s/%s speed %.2f outside 0..%.0f" % [
					cast_id, anim, speed, ANIM_SPEED_MAX])
			if _is_idle_name(anim) and String(anim) != idle_anim:
				## Every idle-named loop (legacy has 16) owes the calm
				## contract; a set with no declared idle owes honesty.
				if idle_anim == "":
					failures.append("%s/%s named idle but none declared" % [
						cast_id, anim])
				else:
					for f: String in check_idle(frames, anim,
							int(entry["idle_min_frames"])):
						failures.append("%s: %s" % [cast_id, f])
			for i in count:
				checked["frames"] += 1
				if frames.get_frame_duration(anim, i) <= 0.0:
					failures.append("%s/%s frame %d duration <= 0" % [
						cast_id, anim, i])
				var tex := frames.get_frame_texture(anim, i)
				if tex == null:
					failures.append("%s/%s frame %d has no texture" % [
						cast_id, anim, i])
					continue
				if tex.get_size() != cell:
					failures.append("%s/%s frame %d texture %s != cell %s" % [
						cast_id, anim, i, tex.get_size(), cell])
				if tex is AtlasTexture:
					var atlas_tex := tex as AtlasTexture
					if atlas_tex.atlas == null:
						failures.append("%s/%s frame %d atlas missing" % [
							cast_id, anim, i])
					elif not Rect2(Vector2.ZERO,
							atlas_tex.atlas.get_size()).encloses(
							atlas_tex.region):
						failures.append(
							"%s/%s frame %d region %s outside atlas %s" % [
							cast_id, anim, i, atlas_tex.region,
							atlas_tex.atlas.get_size()])
	return {"ok": failures.is_empty(), "failures": failures,
		"status": STATUS, "cast_ids": CAST.keys(), "checked": checked}

## NPC-01 candidate low-poly staging bodies (NOT final, no art QC;
## Neonyne look verdict NOT RUN). No suitable existing 3D NPC model
## exists in registry/assets (only Elyra GLBs, MC lane stopped), so
## NpcStaging builds these specs from code kit parts, one merged
## vertex-colour mesh per NPC. Playbook 31: distinct dominant shape
## + palette slot per role, no black/purple/white-hair (Elyra's).
## hat: hood|hat|cap|bun|hair. extras: apron|pack|staff|scarf.
const BODY_SPECS := {
	"alba": {"height": 1.66, "cloak": Color(0.55, 0.52, 0.34),
		"torso": Color(0.85, 0.78, 0.62), "skin": Color(0.87, 0.65, 0.52),
		"hair": Color(0.35, 0.24, 0.16), "accent": Color(0.72, 0.55, 0.25),
		"hat": "hood", "extras": ["scarf"], "flare": 0.34},
	"nia": {"height": 1.45, "cloak": Color(0.16, 0.45, 0.48),
		"torso": Color(0.72, 0.38, 0.24), "skin": Color(0.80, 0.58, 0.44),
		"hair": Color(0.30, 0.18, 0.12), "accent": Color(0.90, 0.72, 0.35),
		"hat": "hair", "extras": ["scarf"], "flare": 0.30},
	"maren": {"height": 1.82, "cloak": Color(0.38, 0.48, 0.34),
		"torso": Color(0.45, 0.36, 0.26), "skin": Color(0.78, 0.57, 0.43),
		"hair": Color(0.25, 0.20, 0.16), "accent": Color(0.62, 0.72, 0.55),
		"hat": "hair", "extras": ["staff", "pack"], "flare": 0.30},
	"millow_repairer": {"height": 1.70, "cloak": Color(0.62, 0.45, 0.22),
		"torso": Color(0.52, 0.40, 0.30), "skin": Color(0.72, 0.52, 0.40),
		"hair": Color(0.20, 0.15, 0.12), "accent": Color(0.35, 0.30, 0.28),
		"hat": "cap", "extras": ["apron", "pack"], "flare": 0.28},
	"ford_trader": {"height": 1.74, "cloak": Color(0.48, 0.22, 0.24),
		"torso": Color(0.80, 0.62, 0.34), "skin": Color(0.84, 0.62, 0.48),
		"hair": Color(0.40, 0.28, 0.18), "accent": Color(0.85, 0.70, 0.30),
		"hat": "hat", "extras": ["pack", "scarf"], "flare": 0.32},
	"villager_woman": {"height": 1.62, "cloak": Color(0.66, 0.36, 0.38),
		"torso": Color(0.88, 0.80, 0.68), "skin": Color(0.88, 0.66, 0.53),
		"hair": Color(0.45, 0.30, 0.18), "accent": Color(0.95, 0.85, 0.70),
		"hat": "bun", "extras": ["apron"], "flare": 0.38},
	"villager_man": {"height": 1.76, "cloak": Color(0.34, 0.42, 0.52),
		"torso": Color(0.58, 0.52, 0.44), "skin": Color(0.76, 0.55, 0.42),
		"hair": Color(0.28, 0.22, 0.18), "accent": Color(0.45, 0.38, 0.30),
		"hat": "cap", "extras": [], "flare": 0.28},
	"villager_child": {"height": 1.08, "cloak": Color(0.82, 0.62, 0.20),
		"torso": Color(0.40, 0.55, 0.42), "skin": Color(0.90, 0.68, 0.55),
		"hair": Color(0.50, 0.34, 0.20), "accent": Color(0.75, 0.35, 0.28),
		"hat": "hair", "extras": ["scarf"], "flare": 0.30},
}


static func npc_body_spec(npc_id: String) -> Dictionary:
	return BODY_SPECS.get(npc_id, {})


## Body-spec contract: every staged id specced, sane height, known
## hat, distinct cloak palette slot (31 cast matrix, candidate).
static func validate_bodies(staged_ids: Array) -> Array[String]:
	var failures: Array[String] = []
	var cloaks := {}
	for npc_id: String in staged_ids:
		var spec := npc_body_spec(npc_id)
		if spec.is_empty():
			failures.append("no body spec: " + npc_id)
			continue
		var h := float(spec.get("height", 0.0))
		if h < 0.9 or h > 2.0:
			failures.append("%s height %.2f outside 0.9..2.0" % [npc_id, h])
		if not ["hood", "hat", "cap", "bun", "hair"].has(
				String(spec.get("hat", ""))):
			failures.append(npc_id + " unknown hat")
		var cloak: Color = spec.get("cloak", Color.BLACK)
		if cloaks.has(cloak):
			failures.append("cloak palette shared: " + npc_id)
		cloaks[cloak] = npc_id
	return failures
