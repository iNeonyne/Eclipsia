class_name Hd2dEnvFit
extends RefCounted
## Shared HD-2D town/environment-fit contract (Playbook 04 EF1-EF9,
## 01 sections 11-12). Pure numbers/logic, no nodes, no assets:
## Elyra controller + NPC sprite layer + EF9 probe all read these so
## scale, grounding, sorting bands and zone tint cannot drift apart
## per character. Every band here is a PROPOSAL until the EF9 A/B in
## the real renderer + user look verdict (both NOT RUN); nothing in
## this file locks density, H, outline or palette.

# --- Direction lock (2026-12-28) -------------------------------------
const CELL := Vector2i(256, 384) ## detailed cast cell, px
const FEET_BASELINE_PX := 368 ## feet pivot row in cell
const ORTHO_SIZE_M := 9.0 ## iso camera ortho height, m
const TOWN_PX_PER_M := 128.0 ## EF1 target town density
const CAMERA_PITCH_DEG := 35.264 ## locked iso pitch (main_3d)

# --- EF1 density ------------------------------------------------------
## Cast:env authored-density ratio band, hard cap 2:1.
const DENSITY_RATIO_MIN := 1.25
const DENSITY_RATIO_MAX := 1.75
const DENSITY_RATIO_CAP := 2.0

# --- EF6 scale (ratios of figure height H) ----------------------------
const H_BAND := Vector2(1.7, 1.8) ## cleanest detailed-cast H, m
const DOOR_H_RATIO := Vector2(1.15, 1.35)
const DOOR_W_RATIO := Vector2(0.45, 0.60)
const FENCE_H_RATIO := Vector2(0.45, 0.65)
const TABLE_H_RATIO := Vector2(0.40, 0.45)
const LAMP_H_RATIO := Vector2(1.4, 1.8)

# --- EF7 grounding ----------------------------------------------------
## Contact ellipse ALWAYS (even with a real cast shadow): screen
## height 0.28-0.38x width. A ground circle at iso pitch already
## foreshortens to sin(pitch)=0.577, which is too round, so the
## ground ellipse is squashed along the camera depth axis.
const CONTACT_SCREEN_RATIO := 0.33 ## target, inside 0.28-0.38
const CONTACT_CORE_ALPHA := 0.38 ## core darkness (DeltaL* proxy)
const CONTACT_LIFT_M := 0.025 ## 01 s12.5: raise 0.02-0.03 m
## Blob radius as a fraction of figure height. Elyra shipped
## r=0.34 m at H=1.88 m (0.181H); keep that read, scale with H so
## EF9 scale arms never leave a stale blob behind.
const CONTACT_RADIUS_PER_H := 0.181

# --- EF8 shared light -------------------------------------------------
## Zone tint is clamped: a sprite never goes fully daylight in a
## dark zone and never below the readability floor (emission-
## equivalent 0.12-0.25 per zone, 04 EF8).
const TINT_FLOOR_MIN := 0.12
const TINT_FLOOR_MAX := 0.25
const TINT_FLOOR_DEFAULT := 0.18

# --- 01 s12.4 sorting bands (transparent only) ------------------------
## Scissor/opaque layers keep priority 0: render_priority is ignored
## there and setting it hides bugs. Blob band is -10, telegraph -5
## (fill/rim +1 = -4, still under body 0): 121 s6 telegraph must
## never be hidden by cast shadow blobs, so it draws AFTER blob.
## (01 s12.4 table numbers are a labelled proposal and now stale.)
const PRIORITY_BLOB := -10
const PRIORITY_TELEGRAPH := -5
const PRIORITY_BODY := 0 ## scissor body/shard/NPC layers
const PRIORITY_PROMPT := 40
## Same-spot tie-break only, |offset| <= 0.10 m (01 s12.4 rule 2).
## Shard layer sits this far in front of the coplanar body layer
## until per-crystal nodes (01 s12.5) replace the merged sheet.
const SHARD_SORTING_OFFSET_M := 0.03


## Figure height (m) for a cell displayed at display_height_m.
static func figure_height_m(display_height_m: float,
		figure_px: float) -> float:
	return display_height_m * figure_px / float(CELL.y)


## Authored sprite density, px per world metre of figure.
static func authored_px_per_m(figure_px: float,
		figure_h_m: float) -> float:
	if figure_h_m <= 0.0:
		return 0.0
	return figure_px / figure_h_m


## EF1 verdict for one density pairing. Returns band name; the
## visual call still belongs to EF9 + user verdict.
static func density_band(cast_px_per_m: float,
		town_px_per_m: float) -> String:
	if town_px_per_m <= 0.0 or cast_px_per_m <= 0.0:
		return "invalid"
	var ratio := cast_px_per_m / town_px_per_m
	if ratio > DENSITY_RATIO_CAP:
		return "over_cap"
	if ratio >= DENSITY_RATIO_MIN and ratio <= DENSITY_RATIO_MAX:
		return "in_band"
	return "under_band" if ratio < DENSITY_RATIO_MIN else "over_band"


## EF6 ratio check: is size_m inside ratio_band * H?
static func ratio_in_band(size_m: float, figure_h_m: float,
		ratio_band: Vector2) -> bool:
	if figure_h_m <= 0.0:
		return false
	var r := size_m / figure_h_m
	return r >= ratio_band.x and r <= ratio_band.y


## Contact ellipse ground radii (x = screen-right axis, z = camera
## depth axis) for a figure of height figure_h_m. Caller yaws the
## blob 45 deg so local axes align with the locked iso camera.
static func contact_radii(figure_h_m: float) -> Vector2:
	var rx := CONTACT_RADIUS_PER_H * maxf(figure_h_m, 0.0)
	var squash := CONTACT_SCREEN_RATIO \
			/ sin(deg_to_rad(CAMERA_PITCH_DEG))
	return Vector2(rx, rx * squash)


## Screen height/width ratio a ground ellipse with these radii
## shows at the locked pitch (EF7: must land in 0.28-0.38).
static func contact_screen_ratio(radii: Vector2) -> float:
	if radii.x <= 0.0:
		return 0.0
	return radii.y / radii.x * sin(deg_to_rad(CAMERA_PITCH_DEG))


## EF8 clamp: zone tint colour with a readability floor. The floor
## lifts each channel toward 1.0 by floor amount, so a black zone
## still leaves floor-bright sprite (never a silhouette), and a
## daylight zone (white) is unchanged. Alpha passes through.
static func clamped_tint(zone: Color,
		floor_amount: float = TINT_FLOOR_DEFAULT) -> Color:
	var f := clampf(floor_amount, TINT_FLOOR_MIN, TINT_FLOOR_MAX)
	return Color(
			lerpf(f, 1.0, clampf(zone.r, 0.0, 1.0)),
			lerpf(f, 1.0, clampf(zone.g, 0.0, 1.0)),
			lerpf(f, 1.0, clampf(zone.b, 0.0, 1.0)),
			zone.a)


## Fraction of ortho screen height a figure occupies (G31-9 arms:
## 14-17% vs 18-22%; current provisional reads ~20.9%).
static func screen_height_fraction(figure_h_m: float,
		ortho_m: float = ORTHO_SIZE_M) -> float:
	if ortho_m <= 0.0:
		return 0.0
	return figure_h_m / ortho_m
