class_name Hd2dShardMetadata
extends RefCounted
## Per-crystal shard metadata: schema, validator and frame-spec
## derivation for Elyra's 12 separate 2D crystal shards.
##
## Why: the runtime controller (elyra_hd2d_controller.gd) still
## draws ONE baked shard sheet coplanar with the body and uses a
## sorting_offset tie-break. Playbook 01 s12.5 per-crystal nodes
## (front/back depth per shard, unclipped attack reach, individual
## alpha/emissive) need per-crystal art metadata first -- this
## module is that code prep. It changes NO runtime rendering and
## creates/edits NO art: it validates the metadata that already
## ships (assets/characters/elyra_ch1/elyra_shard_forms.json,
## 376 frame entries x 12 transforms) and names the v2 fields a
## future approved art/metadata pass must supply before the baked
## sheet can retire.
##
## Canon locks enforced here: exactly 12 shards per frame (70),
## 256x384 cell, feet pivot (128,368), 8 dirs guaranteed
## (16 stretch), white crystal separate from the body layer.
## Black-cloth-glove (gold trim, kept 2026-12-28 replacing the
## skin-hands lock) / variant-C outfit / navy / look verdicts are
## art gates (Neonyne), never decided by this validator. Crystals
## are white, never purple.

const COUNT := 12
const CELL := Vector2i(256, 384)
const FEET_PIVOT := Vector2(128, 368)
const DIRS8: Array[String] = [
	"s", "se", "e", "ne", "n", "nw", "w", "sw"]
const ACTIONS: Array[String] = [
	"idle", "walk", "run", "dash", "hurt", "talk", "attack_dual",
	"attack_sword", "attack_scythe", "ultimate", "kneel", "death"]
## Frames per action in the landed elyra_ch1 manifest. A future
## set may pass its own table to validate(); this is the default.
const FRAMES_PER_ACTION := {
	"idle": 4, "walk": 4, "run": 4, "dash": 3, "hurt": 3,
	"talk": 4, "attack_dual": 4, "attack_sword": 4,
	"attack_scythe": 4, "ultimate": 6, "kneel": 3, "death": 4,
}
const DEFAULT_PATH := \
	"res://assets/characters/elyra_ch1/elyra_shard_forms.json"
## Fields every v1 entry must carry (landed JSON shape).
const V1_FIELDS: Array[String] = ["i", "x", "y", "rot_deg", "scale"]
## Fields per-crystal nodes need that v1 does NOT carry. Missing
## v2 fields are warnings, not errors: the baked sheet stays the
## runtime path until an approved metadata pass supplies them.
## depth_band: "front"/"back" vs body (s12.5 sorting);
## variant: crystal sprite id per shard (size/shape class);
## alpha: per-shard opacity (hurt scatter / death fade);
## emissive: per-shard glow strength (ultimate / form tells);
## mirror_of: authored-vs-mirrored provenance for odd dirs (120).
const V2_FIELDS: Array[String] = [
	"depth_band", "variant", "alpha", "emissive", "mirror_of"]
## Two shard centres closer than this read as one blob at phone
## size; countability (70) wants a warning, not silent overlap.
const MIN_PAIR_WARN_PX := 8.0


## "attack_dual_sw_3" -> {action, dir, frame}; {} if malformed.
## Action names contain underscores, so split from the right.
static func parse_key(key: String) -> Dictionary:
	var parts := key.rsplit("_", false, 2)
	if parts.size() != 3 or not parts[2].is_valid_int():
		return {}
	if parts[1] not in DIRS8:
		return {}
	return {"action": parts[0], "dir": parts[1],
		"frame": int(parts[2])}


static func make_key(action: String, dir: String, frame: int) -> String:
	return "%s_%s_%d" % [action, dir, frame]


## Load + parse a shard-forms JSON file. {} on any failure;
## callers distinguish "missing" via ResourceLoader/FileAccess.
static func load_json(path: String = DEFAULT_PATH) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {}
	var parsed: Variant = JSON.parse_string(
		FileAccess.get_file_as_string(path))
	return parsed if parsed is Dictionary else {}


## Validate a whole shard-forms table. Returns
## {ok, errors: Array[String], warnings: Array[String], stats}.
## Errors block per-crystal adoption; warnings (out-of-cell
## reach, near-overlap, missing v2 fields) are art/metadata
## decisions for the approval list, not silent fixes.
static func validate(data: Dictionary,
		frames_per_action: Dictionary = FRAMES_PER_ACTION) -> Dictionary:
	var errors: Array[String] = []
	var warnings: Array[String] = []
	var stats := {"entries": data.size(), "shards": 0,
		"out_of_cell": 0, "min_pair_px": -1.0,
		"missing_v2": {}}
	for field in V2_FIELDS:
		stats["missing_v2"][field] = 0
	if data.is_empty():
		errors.append("empty shard metadata table")
	# Coverage: every action x dir x frame exactly once.
	for action in frames_per_action:
		for dir in DIRS8:
			for frame in int(frames_per_action[action]):
				var key := make_key(action, dir, frame)
				if key not in data:
					errors.append("missing entry " + key)
	for key in data:
		var parsed := parse_key(key)
		if parsed.is_empty():
			errors.append("malformed key " + key)
			continue
		if parsed["action"] not in frames_per_action:
			errors.append("unknown action in key " + key)
		var entry: Variant = data[key]
		if not entry is Array:
			errors.append("entry not an array: " + key)
			continue
		if entry.size() != COUNT:
			errors.append("%s has %d shards, canon is %d"
				% [key, entry.size(), COUNT])
		var seen_i := {}
		var centres: Array[Vector2] = []
		for shard in entry:
			stats["shards"] += 1
			if not shard is Dictionary:
				errors.append("shard not a dict in " + key)
				continue
			for field in V1_FIELDS:
				if field not in shard:
					errors.append("%s shard missing %s"
						% [key, field])
			for field in V2_FIELDS:
				if field not in shard:
					stats["missing_v2"][field] += 1
			var idx := int(shard.get("i", -1))
			if idx < 0 or idx >= COUNT or seen_i.has(idx):
				errors.append("%s bad/duplicate shard i=%d"
					% [key, idx])
			seen_i[idx] = true
			var pos := Vector2(float(shard.get("x", 0.0)),
				float(shard.get("y", 0.0)))
			centres.append(pos)
			if pos.x < 0.0 or pos.x >= CELL.x \
					or pos.y < 0.0 or pos.y >= CELL.y:
				# Baked sheet clips these; per-crystal nodes
				# would unclip attack reach = visual change.
				stats["out_of_cell"] += 1
			var sc := float(shard.get("scale", 0.0))
			if sc <= 0.0 or sc > 3.0:
				errors.append("%s shard %d scale %f out of range"
					% [key, idx, sc])
		for a in centres.size():
			for b in range(a + 1, centres.size()):
				var d := centres[a].distance_to(centres[b])
				if stats["min_pair_px"] < 0.0 \
						or d < stats["min_pair_px"]:
					stats["min_pair_px"] = d
	if stats["out_of_cell"] > 0:
		warnings.append("%d shard centres outside the %dx%d cell "
			% [stats["out_of_cell"], CELL.x, CELL.y]
			+ "(baked sheet clips them; per-crystal nodes unclip)")
	if stats["min_pair_px"] >= 0.0 \
			and stats["min_pair_px"] < MIN_PAIR_WARN_PX:
		warnings.append("closest shard pair %.2f px apart "
			% stats["min_pair_px"]
			+ "(countability risk at phone size)")
	for field in V2_FIELDS:
		if int(stats["missing_v2"][field]) > 0:
			warnings.append("v2 field '%s' missing on %d shards"
				% [field, stats["missing_v2"][field]])
	return {"ok": errors.is_empty(), "errors": errors,
		"warnings": warnings, "stats": stats}


## Enriched per-crystal specs for one frame, sorted by shard i.
## feet_rel_px is cell px from the feet pivot, y up-positive, so
## a future node layer can place shards in body space without
## re-deriving pivot maths. depth_band defaults "unknown" --
## code must not invent front/back art decisions.
static func frame_specs(data: Dictionary, action: String,
		dir: String, frame: int) -> Array[Dictionary]:
	var specs: Array[Dictionary] = []
	var entry: Variant = data.get(make_key(action, dir, frame), [])
	if not entry is Array:
		return specs
	for shard in entry:
		if not shard is Dictionary:
			continue
		var pos := Vector2(float(shard.get("x", 0.0)),
			float(shard.get("y", 0.0)))
		specs.append({
			"i": int(shard.get("i", -1)),
			"cell_pos": pos,
			"feet_rel_px": Vector2(pos.x - FEET_PIVOT.x,
				FEET_PIVOT.y - pos.y),
			"rot_deg": float(shard.get("rot_deg", 0.0)),
			"scale": float(shard.get("scale", 1.0)),
			"in_cell": pos.x >= 0.0 and pos.x < CELL.x
				and pos.y >= 0.0 and pos.y < CELL.y,
			"depth_band": String(shard.get("depth_band", "unknown")),
			"variant": String(shard.get("variant",
				"crystal_shard_2d")),
			"alpha": float(shard.get("alpha", 1.0)),
			"emissive": float(shard.get("emissive", 0.0)),
		})
	specs.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		return int(a["i"]) < int(b["i"]))
	return specs
