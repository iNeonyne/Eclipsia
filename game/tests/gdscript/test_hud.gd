extends AutoworkTest
## Blazium Autowork unit tests — HUD portrait state + plate layout.
## Candidate portrait only (res://assets/ui/portrait_elyra.png); legacy
## elyra_portrait_* expressions must not be mixed in (data/portraits.json).
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript


func test_portrait_state_thresholds() -> void:
	assert_eq(Hud.portrait_state_for(1.0), &"neutral")
	assert_eq(Hud.portrait_state_for(0.31), &"neutral")
	assert_eq(Hud.portrait_state_for(0.30), &"low")
	assert_eq(Hud.portrait_state_for(0.16), &"low")
	assert_eq(Hud.portrait_state_for(0.15), &"critical")
	assert_eq(Hud.portrait_state_for(0.0), &"critical")
	# Out-of-range fractions clamp instead of falling through.
	assert_eq(Hud.portrait_state_for(2.0), &"neutral")
	assert_eq(Hud.portrait_state_for(-1.0), &"critical")


func test_portrait_single_candidate_asset() -> void:
	## Candidate portrait wired 2026-12-27 (integrator): non-null, one
	## asset only, never legacy expression swaps.
	assert_true(Hud.PORTRAIT_TEXTURE != null)
	assert_eq(Hud.PORTRAIT_PATH, "res://assets/ui/portraits/portrait_elyra.png")
	assert_true(ResourceLoader.exists(Hud.PORTRAIT_PATH))
	# Every state has a frame tint and a text label (never colour alone).
	for state: StringName in [&"neutral", &"low", &"critical"]:
		assert_true(Hud.PORTRAIT_FRAME_COLORS.has(state))
		assert_true(String(Hud.PORTRAIT_STATE_LABELS[state]).length() > 0)


func test_portrait_state_instance_default() -> void:
	var hud := Hud.new()
	assert_eq(hud.portrait_state(), &"neutral")
	hud.free()


func test_plate_layout_no_overlap_phone_profiles() -> void:
	# Viewport-unit safe rects: desktop, wide phone (expand), small,
	# and a notched safe area inset from the left.
	var profiles: Array[Rect2] = [
		Rect2(0, 0, 1280, 720),
		Rect2(0, 0, 1600, 720),
		Rect2(0, 0, 960, 540),
		Rect2(90, 0, 1510, 720),
		Rect2(0, 0, 720, 1280),
	]
	for safe: Rect2 in profiles:
		var geo := Hud.plate_layout(safe)
		var plate: Rect2 = geo["plate"]
		var portrait: Rect2 = geo["portrait"]
		var objective: Rect2 = geo["objective"]
		# Plate stays inside the safe area.
		assert_true(safe.encloses(plate))
		assert_true(plate.encloses(portrait))
		assert_true(plate.encloses(objective))
		# Portrait column is left of, and clear of, the HP/cooldown
		# content column; objective sits below the portrait.
		assert_true(portrait.size.x > 0.0)
		assert_true(portrait.end.x < float(geo["content_x"]))
		assert_false(portrait.intersects(objective))
		# Content column keeps room for cooldown label (200+gap) + bar.
		assert_gt(float(geo["content_w"]), 208.0 + 120.0)
		# Portrait state label (below portrait) clears the objective.
		assert_true(portrait.end.y + 4.0 + 24.0 <= objective.position.y)


func test_plate_layout_narrow_safe_shrinks_then_hides_portrait() -> void:
	var small := Hud.plate_layout(Rect2(0, 0, 500, 720))
	assert_eq((small["portrait"] as Rect2).size.x, 64.0)
	assert_true(Rect2(0, 0, 500, 720).encloses(small["plate"]))
	var tiny := Hud.plate_layout(Rect2(0, 0, 380, 720))
	assert_eq((tiny["portrait"] as Rect2).size.x, 0.0)
	assert_true(Rect2(0, 0, 380, 720).encloses(tiny["plate"]))
	assert_true((tiny["plate"] as Rect2).encloses(tiny["objective"]))


func test_volume_buses_include_ambience_and_panel_fits() -> void:
	assert_eq(Hud.VOLUME_BUSES,
		[&"Master", &"Music", &"SFX", &"UI", &"Ambience"])
	for safe: Rect2 in [Rect2(0, 0, 1280, 720), Rect2(0, 0, 1600, 720),
			Rect2(90, 0, 1510, 720)]:
		var panel := Hud.volume_panel_rect(safe, 72.0)
		assert_true(safe.encloses(panel))
	# Panel is right-anchored inside the safe area, clear of the plate
	# on the reference 1280-wide profile.
	var safe := Rect2(0, 0, 1280, 720)
	var plate: Rect2 = Hud.plate_layout(safe)["plate"]
	assert_false(plate.intersects(Hud.volume_panel_rect(safe, 72.0)))
