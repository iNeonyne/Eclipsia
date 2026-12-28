extends AutoworkTest
## Ink/gold UI-kit integration (D14; panel filename legacy): HUD/journal/dialogue surfaces are
## kit textures (no plain flat plate), parchment takes ink text,
## and top-right controls never overlap the HUD plate.
## Kit is CANDIDATE (independent QC pending); device proof NOT RUN.
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript


func test_kit_panel_styles_are_textures_with_manifest_margins() -> void:
	for kind: StringName in [&"hud", &"journal", &"dialogue",
			&"settings", &"portrait", &"nameplate"]:
		var box := UiKit.panel_style(kind)
		assert_true(box is StyleBoxTexture, String(kind))
		assert_true(box.texture != null, String(kind))
		assert_true(ResourceLoader.exists(box.texture.resource_path),
			box.texture.resource_path)
		assert_eq(box.texture_margin_left, 28.0, String(kind))
	# Unknown kinds fall back to ink panel (legacy filename), never unstyled.
	assert_eq(UiKit.panel_style(&"bogus").texture.resource_path,
		"res://assets/ui/panels/panel_navy.png")
	assert_eq(UiKit.panel_style(&"journal").texture.resource_path,
		"res://assets/ui/panels/journal_panel.png")
	assert_eq(UiKit.panel_style(&"dialogue").texture.resource_path,
		"res://assets/ui/panels/dialogue_box.png")


func test_kit_button_and_bar_styles() -> void:
	var button := Button.new()
	UiKit.style_button(button)
	for state: String in ["normal", "hover", "pressed", "disabled", "focus"]:
		var box := button.get_theme_stylebox(state)
		assert_true(box is StyleBoxTexture, state)
		assert_true((box as StyleBoxTexture).texture.resource_path
			.begins_with("res://assets/ui/buttons/button_primary_"), state)
	button.free()
	var bar := ProgressBar.new()
	var fill := UiKit.style_bar(bar, &"hp")
	assert_eq(fill.texture.resource_path,
		"res://assets/ui/bars/bar_hp_fill.png")
	assert_eq((bar.get_theme_stylebox("background") as StyleBoxTexture)
		.texture.resource_path, "res://assets/ui/bars/bar_hp_frame.png")
	bar.free()
	# Low HP swaps to the red danger fill; normal HP is not red.
	assert_eq(String(UiKit.BAR_PATHS[&"hp_low"][1]),
		"bars/bar_boss_fill.png")


func test_top_controls_never_overlap_plate() -> void:
	var profiles: Array[Rect2] = [
		Rect2(0, 0, 1280, 720), Rect2(0, 0, 1600, 720),
		Rect2(0, 0, 960, 540), Rect2(90, 0, 1510, 720),
		Rect2(0, 0, 720, 1280), Rect2(0, 0, 800, 600),
	]
	for safe: Rect2 in profiles:
		var plate: Rect2 = Hud.plate_layout(safe)["plate"]
		var geo := Hud.top_controls_layout(safe, 72.0)
		for key: String in ["journal_button", "volume_button",
				"journal_panel"]:
			var rect: Rect2 = geo[key]
			assert_true(safe.encloses(rect), "%s %s" % [key, safe])
			assert_false(plate.intersects(rect),
				"%s overlaps plate %s" % [key, safe])
		assert_false((geo["journal_button"] as Rect2)
			.intersects(geo["volume_button"]))
		# Journal hangs below its button row.
		assert_true((geo["journal_panel"] as Rect2).position.y
			>= (geo["journal_button"] as Rect2).end.y)


func test_dialogue_panel_height_fits_choices() -> void:
	assert_eq(DialogueBox.panel_height(0, 64.0, 648.0), 220.0)
	var two := DialogueBox.panel_height(2, 64.0, 648.0)
	assert_gt(two, 220.0)
	assert_true(two <= 648.0)
	# Even many choices clamp inside the safe height.
	assert_eq(DialogueBox.panel_height(6, 64.0, 400.0), 400.0)
