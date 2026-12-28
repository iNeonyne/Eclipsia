class_name Ef9Probe
extends RefCounted
## EF9 A/B harness, headless-metrics leg ONLY (Playbook 04 EF9).
## Defines the arm matrix and computes every metric that does not
## need pixels: EF1 density ratio, EF6 H-ratios vs measured town
## props, EF7 contact-ellipse geometry, screen-height fraction.
## The visual leg (real-renderer captures at pale plaza / dark wall
## / busy market / shaded street, time-to-locate, greyscale +
## silhouette ID, "pasted on vs belongs" 1-5, perimeter DeltaL*,
## blind preference, POCO FPS/thermal, user look verdict) is NOT
## RUN and this probe never reports it as run: every arm carries
## visual_verdict = "NOT RUN" until captures + verdict exist.
##
## Arms mirror 04 EF9: density 64/96/128/160-hero (repainted
## clusters, never upscaled 64), outline none/1px black/2-3px
## selout/3px black, grounding none/blob/blob+cast/+shared light,
## palette current vs EF3/EF4 compressed, scale H with town
## rescaled (+ one wrong control). One factor moves per arm off
## the baseline so ranking attributes cause.

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")

const BASELINE := {
	"town_px_per_m": 128.0, "outline": "selout_2_3px",
	"grounding": "blob_cast_shared_light",
	"palette": "ef3_ef4_compressed", "display_height_m": 2.07,
	"figure_px": 349.0,
}
## Measured greybox Briarford prop sizes, m (greybox_briarford.gd
## EF6 constants, cycle2/cycle20: door 0.9x2.35, fence post 0.9,
## stall counter 0.8, awning clearance 2.45, well wall 0.9).
## Greybox only: model-town GLB doors/awnings/counters are baked
## in assets and still need rescale approval (town-cycle2), so
## door_h_in_ef6 here never claims the model town passes EF6.
## Town-rescaled arms scale these by H_arm/H_baseline; the wrong
## control deliberately does not.
const TOWN_PROPS_M := {
	"door_h": 2.35, "door_w": 0.9, "fence_h": 0.9,
	"counter_h": 0.8, "awning_h": 2.45, "well_h": 0.9,
}
const CAPTURE_BACKGROUNDS: Array[String] = [
	"pale_plaza", "dark_wall_roof", "busy_market",
	"shaded_street_interior",
]


## The full one-factor arm matrix. Each arm: name, factor, config
## overrides off BASELINE, town_rescaled flag.
static func arms() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	out.append(_arm("baseline", "baseline", {}, true))
	for density in [64.0, 96.0, 160.0]:
		out.append(_arm("density_%d" % int(density), "density",
				{"town_px_per_m": density}, true))
	for outline in ["none", "black_1px", "black_3px"]:
		out.append(_arm("outline_" + outline, "outline",
				{"outline": outline}, true))
	for grounding in ["none", "blob", "blob_cast"]:
		out.append(_arm("grounding_" + grounding, "grounding",
				{"grounding": grounding}, true))
	out.append(_arm("palette_current", "palette",
			{"palette": "current"}, true))
	# Scale arms: cell heights already in the A/B pack (1.8/2.07/2.9
	# provisional, NOT a lock) + H-band arm (figure 1.75 m).
	for cell_m in [1.8, 1.75 * 384.0 / 349.0, 2.9]:
		out.append(_arm("scale_cell_%.2f" % cell_m, "scale",
				{"display_height_m": cell_m}, true))
	# Wrong control: bigger Elyra, town NOT rescaled (04 EF6 trap).
	out.append(_arm("scale_wrong_control", "scale",
			{"display_height_m": 2.9}, false))
	return out


static func _arm(arm_name: String, factor: String,
		overrides: Dictionary, town_rescaled: bool) -> Dictionary:
	var cfg := BASELINE.duplicate()
	for key in overrides:
		cfg[key] = overrides[key]
	return {"name": arm_name, "factor": factor, "config": cfg,
			"town_rescaled": town_rescaled}


## Headless metrics for one arm. All values derived, none sampled
## from pixels; pixel metrics stay NOT RUN by construction.
static func metrics(arm: Dictionary) -> Dictionary:
	var cfg: Dictionary = arm["config"]
	var figure_h := EnvFit.figure_height_m(
			float(cfg["display_height_m"]), float(cfg["figure_px"]))
	var base_h := EnvFit.figure_height_m(
			float(BASELINE["display_height_m"]),
			float(BASELINE["figure_px"]))
	var town_scale := figure_h / base_h \
			if bool(arm["town_rescaled"]) else 1.0
	var cast_density := EnvFit.authored_px_per_m(
			float(cfg["figure_px"]), figure_h)
	var ratios := {}
	for prop in TOWN_PROPS_M:
		ratios[prop] = float(TOWN_PROPS_M[prop]) * town_scale \
				/ figure_h
	var radii := EnvFit.contact_radii(figure_h)
	return {
		"arm": String(arm["name"]),
		"factor": String(arm["factor"]),
		"figure_h_m": figure_h,
		"screen_height_fraction":
				EnvFit.screen_height_fraction(figure_h),
		"cast_px_per_m": cast_density,
		"town_px_per_m": float(cfg["town_px_per_m"]),
		"density_ratio": cast_density / float(cfg["town_px_per_m"]),
		"density_band": EnvFit.density_band(
				cast_density, float(cfg["town_px_per_m"])),
		"prop_h_ratios": ratios,
		"door_h_in_ef6": EnvFit.ratio_in_band(
				float(TOWN_PROPS_M["door_h"]) * town_scale,
				figure_h, EnvFit.DOOR_H_RATIO),
		"contact_radii_m": radii,
		"contact_screen_ratio": EnvFit.contact_screen_ratio(radii),
		"grounding": String(cfg["grounding"]),
		"outline": String(cfg["outline"]),
		"palette": String(cfg["palette"]),
		"capture_backgrounds": CAPTURE_BACKGROUNDS,
		# Visual leg: never claimed by headless code.
		"visual_verdict": "NOT RUN",
		"device_verdict": "NOT RUN",
		"user_look_verdict": "NOT RUN",
	}


## Whole-matrix report, JSON-ready (Vector2 flattened).
static func report() -> Dictionary:
	var rows: Array = []
	for arm in arms():
		var m := metrics(arm)
		var radii: Vector2 = m["contact_radii_m"]
		m["contact_radii_m"] = [radii.x, radii.y]
		rows.append(m)
	return {
		"gate": "EF9",
		"headless_metrics": "computed",
		"visual_verdict": "NOT RUN",
		"arms": rows,
	}
