class_name ElyraCycle17Loader
extends RefCounted
## Cycle17 integration PREP prototype. Lives in studio/evidence only:
## NOT wired into game/, loads no shipped assets, adopts nothing.
## Adoption (copying frames into game/assets + wiring the controller)
## needs the user's explicit go after the look/identity verdict.
##
## Contract (mirrors spriteframes-manifest.json, schema v1):
## - Proposed atlas pages under res://assets/characters/elyra_cycle17/
##   (grid: col = frame, row = dir8 in controller order
##   s,se,e,ne,n,nw,w,sw; cell 256x384). Pages do not exist yet.
## - build() returns {} + errors if the manifest or any required page
##   is absent, so the controller keeps its current elyra_ch1 art as
##   the fallback. Never a half-built / shard-less / invisible Elyra.
## - Idle pose (A/B/C) is an explicit parameter: no silent canon pick.
## - attack_dual exists only as front34; other dirs are reported
##   unresolved, never silently mirrored.
## - Trail blanks (non-hit frames) become a generated 1x1 transparent
##   texture so weapon/trail/body stay phase-locked at 11 frames.

const MANIFEST_PATH := \
	"res://assets/characters/elyra_cycle17/spriteframes-manifest.json"
const CELL := Vector2i(256, 384)
const DIRS8: Array[String] = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]

var errors: Array[String] = []
var warnings: Array[String] = []


static func load_manifest(path: String = MANIFEST_PATH) -> Dictionary:
	if not ResourceLoader.exists(path):
		return {}
	var text := FileAccess.get_file_as_string(path)
	var parsed: Variant = JSON.parse_string(text)
	return parsed if parsed is Dictionary else {}


## Build one SpriteFrames per layer group from manifest + page textures.
## page_textures: proposed res:// page path -> Texture2D (already loaded
## by the residency system; this loader never load()s art itself, so
## residency accounting stays with the controller/adapter).
## Returns {"body": SpriteFrames, "weapon": ..., "trail": ...,
##          "halo": ..., "errors": [...], "warnings": [...]}.
func build(manifest: Dictionary, page_textures: Dictionary,
		idle_pose: String) -> Dictionary:
	errors.clear()
	warnings.clear()
	if manifest.get("schema", "") != "elyra-spriteframes-manifest/v1":
		errors.append("bad_manifest_schema")
		return _result({})
	if idle_pose not in ["A", "B", "C"]:
		errors.append("idle_pose_unresolved:" + idle_pose)
		return _result({})
	var groups := {}
	for group in ["body", "weapon", "trail", "halo"]:
		groups[group] = _new_frames()
	var blank := _blank_texture()
	for anim_v in manifest.get("animations", []):
		var anim: Dictionary = anim_v
		var group := _group_for(String(anim.get("name", "")))
		var frames: SpriteFrames = groups[group]
		# Only the chosen idle pose enters the resident body set; the
		# other poses stay unloaded (VRAM: see dry-run report).
		if String(anim.get("action", "")) == "idle" \
				and String(anim.get("pose", "")) != idle_pose:
			continue
		var anim_name := String(anim["name"])
		if anim_name.begins_with("idle_"):
			anim_name = "idle_" + String(anim["dir"])  # controller alias
		if frames.has_animation(anim_name):
			errors.append("duplicate_anim:" + anim_name)
			continue
		frames.add_animation(anim_name)
		frames.set_animation_speed(anim_name, float(anim["fps"]))
		frames.set_animation_loop(anim_name, bool(anim["loop"]))
		for frame_v in anim.get("frames", []):
			var frame: Dictionary = frame_v
			if bool(frame.get("blank_if_absent", false)) \
					and frame.get("master") == null:
				frames.add_frame(anim_name, blank)
				continue
			var atlas: Dictionary = frame["atlas"]
			var page := String(atlas["page"])
			var tex: Texture2D = page_textures.get(page)
			if tex == null:
				errors.append("missing_page:" + page)
				frames.add_frame(anim_name, blank)
				continue
			var region := Rect2(
				int(atlas["col"]) * CELL.x, int(atlas["row"]) * CELL.y,
				CELL.x, CELL.y)
			if region.position.x + region.size.x > tex.get_width() \
					or region.position.y + region.size.y > tex.get_height():
				errors.append("region_outside_page:" + anim_name)
				frames.add_frame(anim_name, blank)
				continue
			var at := AtlasTexture.new()
			at.atlas = tex
			at.region = region
			frames.add_frame(anim_name, at)
	_validate(groups)
	return _result(groups)


func _validate(groups: Dictionary) -> void:
	var body: SpriteFrames = groups["body"]
	for dir8 in DIRS8:
		for action in ["idle", "walk"]:
			var anim: String = action + "_" + dir8
			if not body.has_animation(anim) \
					or body.get_frame_count(anim) == 0:
				errors.append("missing_anim:" + anim)
	# Honest unresolved coverage, surfaced to the integrator/HUD status
	# string instead of being papered over with a mirror or stale art.
	warnings.append("attack_dual:front34_only")
	warnings.append("halo_damage:static_views_only_baked_in_composites")
	warnings.append("run/dash/hurt/talk/kneel/death/ultimate:not_in_candidate_sets")


func _group_for(anim_name: String) -> String:
	if anim_name == "attack_dual_weapon":
		return "weapon"
	if anim_name == "attack_dual_trail":
		return "trail"
	if anim_name.begins_with("halo_damage_"):
		return "halo"
	return "body"


func _new_frames() -> SpriteFrames:
	var frames := SpriteFrames.new()
	if frames.has_animation("default"):
		frames.remove_animation("default")
	return frames


func _blank_texture() -> Texture2D:
	var img := Image.create(1, 1, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	return ImageTexture.create_from_image(img)


func _result(groups: Dictionary) -> Dictionary:
	var out := {"errors": errors.duplicate(),
			"warnings": warnings.duplicate(),
			"ok": errors.is_empty()}
	for key in groups:
		out[key] = groups[key]
	return out
