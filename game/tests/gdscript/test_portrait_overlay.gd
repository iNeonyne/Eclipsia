extends AutoworkTest
## Portrait overlay nameplate modes + safe-area layout, and the
## touch-target audit's mutation sensitivity. Candidate; device
## touch/visual proof NOT RUN.
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript

const Overlay := preload("res://scripts/ui/portrait_dialogue_overlay.gd")
const Policy := preload("res://scripts/ui/touch_target_policy.gd")


# ---------------------------------------------------------- nameplate mode

func test_no_portrait_speakers_show_nameplate_not_hidden() -> void:
	for speaker: String in ["repairer", "trader"]:
		var overlay := Overlay.new()
		assert_true(overlay.show_speaker(speaker), speaker)
		assert_true(overlay.is_showing(), speaker)
		assert_eq(overlay.mode(), "nameplate", speaker)
		assert_eq(overlay.current_speaker(), speaker)
		overlay.free()


func test_portrait_speakers_show_portrait_by_default() -> void:
	## Integrator 2026-12-27: candidate portraits wired -> portrait mode.
	for speaker: String in ["elyra", "nia", "maren", "alba"]:
		var overlay := Overlay.new()
		assert_true(overlay.show_speaker(speaker), speaker)
		assert_eq(overlay.mode(), "portrait", speaker)
		overlay.free()


func test_nameplate_only_supplement_hides_portrait_speakers() -> void:
	## Integration mode: DialogueBox owns Elyra/Nia/Maren portraits;
	## the overlay must not double them, only supplement nameplates.
	var overlay := Overlay.new()
	overlay.nameplate_only = true
	for speaker: String in ["elyra", "nia", "maren", "alba"]:
		## Portrait speakers are DialogueBox-owned: overlay stays hidden.
		assert_false(overlay.show_speaker(speaker), speaker)
		assert_false(overlay.is_showing(), speaker)
		assert_eq(overlay.mode(), "hidden", speaker)
	for speaker: String in ["repairer", "trader"]:
		assert_true(overlay.show_speaker(speaker), speaker)
		assert_eq(overlay.mode(), "nameplate", speaker)
	overlay.free()


func test_stage_choice_empty_unknown_stay_hidden_both_modes() -> void:
	for supplement: bool in [false, true]:
		var overlay := Overlay.new()
		overlay.nameplate_only = supplement
		for speaker: String in ["stage", "choice", "", "nobody"]:
			assert_false(overlay.show_speaker(speaker), speaker)
			assert_eq(overlay.mode(), "hidden", speaker)
		overlay.free()


func test_toggling_nameplate_only_refreshes_current_speaker() -> void:
	var overlay := Overlay.new()
	assert_true(overlay.show_speaker("elyra"))
	assert_eq(overlay.mode(), "portrait")
	overlay.nameplate_only = true
	assert_false(overlay.is_showing()) ## DialogueBox owns the portrait.
	assert_eq(overlay.current_speaker(), "elyra")
	overlay.nameplate_only = false
	assert_true(overlay.is_showing())
	assert_eq(overlay.mode(), "portrait")
	overlay.hide_portrait()
	assert_false(overlay.is_showing())
	assert_eq(overlay.current_speaker(), "")
	overlay.free()


# ------------------------------------------------------------- safe layout

func test_layout_respects_safe_area_insets() -> void:
	var view := Vector2(1600, 720)
	## Punch-hole left inset + home-bar bottom inset, viewport units.
	var safe := Rect2(90, 0, 1420, 660)
	for has_portrait: bool in [true, false]:
		var rect := Overlay.layout_rect(view, safe, has_portrait)
		assert_true(rect.position.x >= safe.position.x)
		assert_true(rect.position.y >= safe.position.y)
		assert_true(rect.position.x + rect.size.x \
			<= safe.position.x + safe.size.x + 0.01)
		assert_true(rect.position.y + rect.size.y \
			<= safe.position.y + safe.size.y + 0.01)


func test_layout_shrinks_on_small_screens() -> void:
	var design := Overlay.layout_rect(Vector2(1280, 720),
		Rect2(0, 0, 1280, 720), true)
	assert_almost_eq(design.size.x, Overlay.PORTRAIT_PX, 0.01)
	var small := Overlay.layout_rect(Vector2(800, 360),
		Rect2(0, 0, 800, 360), true)
	assert_lt(small.size.x, design.size.x)
	assert_true(small.position.y >= 0.0)
	assert_true(small.position.y + small.size.y <= 360.0 + 0.01)
	## Nameplate is a short strip, never portrait-height.
	var plate := Overlay.layout_rect(Vector2(1280, 720),
		Rect2(0, 0, 1280, 720), false)
	assert_almost_eq(plate.size.y, Overlay.NAMEPLATE_HEIGHT, 0.01)
	assert_lt(plate.size.y, design.size.y)


func test_layout_degenerate_safe_falls_back_to_view() -> void:
	var view := Vector2(1280, 720)
	var rect := Overlay.layout_rect(view, Rect2(0, 0, 0, 0), true)
	assert_true(rect.position.x >= 0.0 and rect.position.y >= 0.0)
	assert_true(rect.position.x + rect.size.x <= view.x + 0.01)
	assert_true(rect.position.y + rect.size.y <= view.y + 0.01)
	## Panel recommendation clears the frame on a notched screen.
	var safe := Rect2(90, 0, 1420, 660)
	var frame := Overlay.layout_rect(Vector2(1600, 720), safe, false)
	assert_gt(Overlay.recommended_panel_left(Vector2(1600, 720),
		safe, false), frame.position.x + frame.size.x)


# --------------------------------------------------------- touch audit

func test_touch_audit_passes_on_real_sources() -> void:
	var result := Policy.audit()
	assert_true(result["ok"], str(result["failures"]))
	assert_eq((result["rows"] as Array).size(), Policy.PROFILES.size())
	for row: Dictionary in result["rows"]:
		assert_true(float(row["smallest_dp"]) \
			>= Policy.SPEC_MIN_TARGET_DP - 0.1, str(row))


func test_touch_audit_reads_real_constants_not_copies() -> void:
	var constants: Dictionary = Policy.audit()["constants"]
	assert_almost_eq(float(constants["min_target_dp"]),
		TouchControls.MIN_TARGET_DP, 0.001)
	assert_almost_eq(float(constants["button_diameter"]),
		TouchControls.DESIGN_BUTTON_DIAMETER, 0.001)
	assert_almost_eq(float(constants["joystick_diameter"]),
		TouchControls.DESIGN_JOYSTICK_DIAMETER, 0.001)
	## Skip + choice heights were actually found in dialogue.gd.
	assert_gt((constants["dialogue_heights_dp"] as Array).size(), 1)


func test_touch_audit_fails_when_dialogue_button_shrinks() -> void:
	## Mutation: 64dp dialogue heights -> 48dp must fail the audit.
	## (The old policy hard-coded 64 and could never catch this.)
	var touch := FileAccess.get_file_as_string(Policy.TOUCH_SOURCE)
	var dialogue := FileAccess.get_file_as_string(
		Policy.DIALOGUE_SOURCE)
	var mutated := dialogue.replace("_dp_units(64.0)", "_dp_units(48.0)")
	assert_true(mutated != dialogue)
	var result := Policy.audit_sources(touch, mutated)
	assert_false(result["ok"])
	assert_gt((result["failures"] as Array).size(), 0)


func test_touch_audit_fails_when_min_target_dp_shrinks() -> void:
	var touch := FileAccess.get_file_as_string(Policy.TOUCH_SOURCE)
	var dialogue := FileAccess.get_file_as_string(
		Policy.DIALOGUE_SOURCE)
	var mutated := touch.replace("const MIN_TARGET_DP := 64.0",
		"const MIN_TARGET_DP := 48.0")
	assert_true(mutated != touch)
	assert_false(Policy.audit_sources(mutated, dialogue)["ok"])


func test_touch_audit_fails_on_unparseable_or_drifted_source() -> void:
	var touch := FileAccess.get_file_as_string(Policy.TOUCH_SOURCE)
	var dialogue := FileAccess.get_file_as_string(
		Policy.DIALOGUE_SOURCE)
	assert_false(Policy.audit_sources("", dialogue)["ok"])
	assert_false(Policy.audit_sources(touch, "")["ok"])
	var drifted := dialogue.replace("dpi / 160.0", "dpi / 200.0")
	assert_true(drifted != dialogue)
	assert_false(Policy.audit_sources(touch, drifted)["ok"])
