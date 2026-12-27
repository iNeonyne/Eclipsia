class_name TouchTargetPolicy
extends RefCounted
## HUD/touch audit: every interactive target >= 64 dp
## (ui-systems-specs 64-84 dp). Pure math over phone profiles so QA
## can prove the floor without a device; device touch NOT RUN.
##
## NOT tautological: design sizes are not re-declared here. They are
## parsed from the real sources (scripts/touch_controls.gd,
## scripts/dialogue.gd) and cross-checked against the compiled
## TouchControls constants, then measured against the independent
## spec floor below. Lowering e.g. a dialogue button to
## _dp_units(48.0) or TouchControls.MIN_TARGET_DP to 48 makes this
## audit fail — see the mutation tests in
## tests/gdscript/test_portrait_overlay.gd. dp conversion delegates
## to TouchControls.dp_units (single implementation); DialogueBox's
## copy is drift-checked by source tokens since it is an instance
## method on a node this audit must not instantiate.

const SPEC_MIN_TARGET_DP := 64.0 ## ui-systems-specs floor, independent
const TOUCH_SOURCE := "res://scripts/touch_controls.gd"
const DIALOGUE_SOURCE := "res://scripts/dialogue.gd"
const HUD_SOURCE := "res://scripts/hud.gd"

## {name, dpi, window_px, view_units} — POCO-class + common Android sizes.
const PROFILES: Array = [
	{"name": "poco_x6_pro_2712x1220", "dpi": 446.0,
		"window": Vector2(2712, 1220), "view": Vector2(1600, 720)},
	{"name": "fhd_2400x1080", "dpi": 400.0,
		"window": Vector2(2400, 1080), "view": Vector2(1600, 720)},
	{"name": "hd_1600x720", "dpi": 280.0,
		"window": Vector2(1600, 720), "view": Vector2(1280, 720)},
	{"name": "design_1280x720_160dpi", "dpi": 160.0,
		"window": Vector2(1280, 720), "view": Vector2(1280, 720)},
	{"name": "small_low_dpi_960x540", "dpi": 200.0,
		"window": Vector2(960, 540), "view": Vector2(1280, 720)},
]


static func dp_units(dp: float, dpi: float, window_px: Vector2,
		view_units: Vector2) -> float:
	return TouchControls.dp_units(dp, dpi, window_px, view_units)


## First float captured by `pattern` (group 1), or -1 when absent.
static func _parse_float(source: String, pattern: String) -> float:
	var regex := RegEx.create_from_string(pattern)
	if regex == null:
		return -1.0
	var found := regex.search(source)
	if found == null:
		return -1.0
	return found.get_string(1).to_float()


## Every float captured by `pattern` (group 1), in source order.
static func _parse_all_floats(source: String, pattern: String) -> Array:
	var values: Array = []
	var regex := RegEx.create_from_string(pattern)
	if regex == null:
		return values
	for found: RegExMatch in regex.search_all(source):
		values.append(found.get_string(1).to_float())
	return values


## Real design constants parsed from source text. Missing/unparseable
## values are reported in "failures" rather than silently defaulted.
static func parse_constants(touch_source: String,
		dialogue_source: String) -> Dictionary:
	var failures: Array[String] = []
	var constants := {
		"min_target_dp": _parse_float(touch_source,
			"const MIN_TARGET_DP\\s*:=\\s*([0-9.]+)"),
		"button_diameter": _parse_float(touch_source,
			"const DESIGN_BUTTON_DIAMETER\\s*:=\\s*([0-9.]+)"),
		"joystick_diameter": _parse_float(touch_source,
			"const DESIGN_JOYSTICK_DIAMETER\\s*:=\\s*([0-9.]+)"),
		## knob_radius() = maxf(<floor>, _units(MIN_TARGET_DP) * 0.5)
		"knob_radius_floor": _parse_float(touch_source,
			"func knob_radius\\(\\)[^}]*?maxf\\(([0-9.]+)"),
		## joystick_radius() grows to _units(<dp>) like the buttons.
		"joystick_dp": _parse_float(touch_source,
			"func joystick_radius\\(\\)[^}]*?_units\\(([0-9.]+)\\)"),
		## Skip/choice heights: every _dp_units(<dp>) used as a height.
		"dialogue_heights_dp": _parse_all_floats(dialogue_source,
			"custom_minimum_size(?:\\.y)?\\s*=\\s*(?:Vector2\\([^,]+,\\s*)?_dp_units\\(([0-9.]+)\\)"),
	}
	for key: String in constants:
		var value: Variant = constants[key]
		if value is Array:
			if (value as Array).is_empty():
				failures.append("unparseable in source: " + key)
		elif float(value) < 0.0:
			failures.append("unparseable in source: " + key)
	## DialogueBox._dp_units must stay the same conversion as
	## TouchControls.dp_units; token drift-check (see header).
	for token: String in ["dpi / 160.0", "window_px.y >= 200.0",
			"maxf(scale, 0.01)"]:
		if not dialogue_source.contains(token):
			failures.append("DialogueBox._dp_units drifted, missing: "
				+ token)
	constants["failures"] = failures
	return constants


static func _read_source(path: String) -> String:
	if not FileAccess.file_exists(path):
		return ""
	return FileAccess.get_file_as_string(path)


## Per-target sizes in dp for one profile, from parsed constants.
## Mirrors the real sizing formulas (design floor vs dp floor,
## whichever is larger) but with source values, not copies.
static func target_sizes_dp(profile: Dictionary,
		constants: Dictionary) -> Dictionary:
	var dpi := float(profile["dpi"])
	var window_px: Vector2 = profile["window"]
	var view: Vector2 = profile["view"]
	var per_dp := dp_units(1.0, dpi, window_px, view)
	var min_dp := float(constants["min_target_dp"])
	var floor_units := dp_units(min_dp, dpi, window_px, view)
	var dialogue_min := INF
	for height_dp: float in constants["dialogue_heights_dp"]:
		## Sized directly in dp: measured size is the parsed literal.
		dialogue_min = minf(dialogue_min,
			dp_units(height_dp, dpi, window_px, view) / per_dp)
	return {
		"button": maxf(float(constants["button_diameter"]),
			floor_units) / per_dp,
		"knob": maxf(float(constants["knob_radius_floor"]) * 2.0,
			floor_units) / per_dp,
		"joystick": maxf(float(constants["joystick_diameter"]),
			dp_units(float(constants["joystick_dp"]), dpi,
				window_px, view)) / per_dp,
		"dialogue": dialogue_min,
	}


static func smallest_target_dp(profile: Dictionary,
		constants: Dictionary) -> float:
	var sizes := target_sizes_dp(profile, constants)
	var smallest := INF
	for key: String in sizes:
		smallest = minf(smallest, float(sizes[key]))
	return smallest


## Audit against explicit source text (mutation tests feed edited
## copies). audit() below is this over the real files.
static func audit_sources(touch_source: String,
		dialogue_source: String, hud_source: String = "") -> Dictionary:
	if hud_source == "":
		hud_source = _read_source(HUD_SOURCE)
	# HUD volume sliders: full 64dp, no discount factor (QC defect).
	var hud_failures: Array[String] = []
	if not hud_source.contains("_dp_units(MIN_TARGET_DP) ## 64dp floor"):
		hud_failures.append("HUD volume slider not at full MIN_TARGET_DP")
	var constants := parse_constants(touch_source, dialogue_source)
	var failures: Array[String] = []
	failures.assign(constants["failures"])
	failures.append_array(hud_failures)
	## Parsed source must match the compiled script, or the audit is
	## measuring a file the game is not running.
	if absf(float(constants["min_target_dp"])
			- TouchControls.MIN_TARGET_DP) > 0.001 \
			and touch_source == _read_source(TOUCH_SOURCE):
		failures.append("parsed MIN_TARGET_DP != TouchControls constant")
	if absf(float(constants["button_diameter"])
			- TouchControls.DESIGN_BUTTON_DIAMETER) > 0.001 \
			and touch_source == _read_source(TOUCH_SOURCE):
		failures.append(
			"parsed DESIGN_BUTTON_DIAMETER != TouchControls constant")
	if float(constants["min_target_dp"]) < SPEC_MIN_TARGET_DP - 0.001:
		failures.append("TouchControls.MIN_TARGET_DP %.1f < spec %.0fdp"
			% [float(constants["min_target_dp"]), SPEC_MIN_TARGET_DP])
	var rows: Array = []
	if failures.is_empty() or not (constants["dialogue_heights_dp"]
			as Array).is_empty():
		for profile: Dictionary in PROFILES:
			var sizes := target_sizes_dp(profile, constants)
			var smallest := smallest_target_dp(profile, constants)
			rows.append({"profile": String(profile["name"]),
				"smallest_dp": snappedf(smallest, 0.1),
				"sizes_dp": sizes})
			for key: String in sizes:
				if float(sizes[key]) < SPEC_MIN_TARGET_DP - 0.001:
					failures.append("%s %s %.1fdp < %.0fdp" % [
						String(profile["name"]), key,
						float(sizes[key]), SPEC_MIN_TARGET_DP])
	return {"ok": failures.is_empty(), "failures": failures,
		"rows": rows, "min_target_dp": SPEC_MIN_TARGET_DP,
		"constants": constants}


static func audit() -> Dictionary:
	return audit_sources(_read_source(TOUCH_SOURCE),
		_read_source(DIALOGUE_SOURCE))
