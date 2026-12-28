class_name UiKit
extends RefCounted
## Shared ink/gold UI-kit styling for Main HUD, journal and dialogue.
##
## Kit assets are CANDIDATE (independent QC pending, see
## assets/ui/README_UI_KIT.md): 9-slice margins come from
## assets/ui/manifest.json (panels 28px, bars 28/8, buttons 24/18).
## Palette law: navy is a colour-law violation. D14 replacement
## (2026-12-28): warm ink-black field + red cross/accents + gold
## trim; panel_navy.png filename kept (legacy name, ink pixels).
## Rest of kit still carries navy until its asset pass (owed);
## red = danger/low-HP only; parchment panels (journal/dialogue)
## take dark ink text. No plain StyleBoxFlat plates here:
## every surface is a kit texture so HUD/journal/dialogue match.

const UI := "res://assets/ui/"
const GOLD := Color(0.949, 0.851, 0.541) ## #F2D98A label gold
const GOLD_DEEP := Color(0.788, 0.635, 0.153)
const INK := Color(0.15, 0.125, 0.094) ## parchment text
const INK_MUTED := Color(0.42, 0.35, 0.22)
## Dark-neutral scrim/outline/button-disc token: INK scaled 0.4
## (0.15,0.125,0.094 -> 0.06,0.05,0.038). Replaces the dark-navy
## scrim/dim/outline/button literals (hue 228-230, navy-cycle3);
## internal UI token, not heraldry/D14. Use Color(SCRIM, alpha).
const SCRIM := Color(0.06, 0.05, 0.038)
const PAPER_TEXT := Color(0.968, 0.98, 1.0)

const PANEL_PATHS := {
	&"hud": "panels/panel_navy.png",
	&"journal": "panels/journal_panel.png",
	&"dialogue": "panels/dialogue_box.png",
	&"settings": "panels/settings_panel.png",
	&"portrait": "panels/panel_dark.png",
	&"nameplate": "panels/nameplate.png",
	&"quest": "panels/quest_tracker.png",
}
const BAR_PATHS := {
	&"hp": ["bars/bar_hp_frame.png", "bars/bar_hp_fill.png"],
	&"hp_low": ["bars/bar_hp_frame.png", "bars/bar_boss_fill.png"],
	&"ghost": ["bars/bar_hp_frame.png", "bars/bar_hp_ghost.png"],
	&"energy": ["bars/bar_energy_frame.png", "bars/bar_energy_fill.png"],
	&"ult": ["bars/bar_ult_frame.png", "bars/bar_ult_fill.png"],
}


## 9-slice StyleBoxTexture. Margins are [left, right, top, bottom]
## manifest order; content is a uniform inset for PanelContainers.
static func texture_style(path: String, margins: Array,
		content: float = -1.0, tint: Color = Color.WHITE) -> StyleBoxTexture:
	var box := StyleBoxTexture.new()
	box.texture = load(UI + path) as Texture2D
	box.texture_margin_left = float(margins[0])
	box.texture_margin_right = float(margins[1])
	box.texture_margin_top = float(margins[2])
	box.texture_margin_bottom = float(margins[3])
	box.modulate_color = tint
	if content >= 0.0:
		box.set_content_margin_all(content)
	return box


## Kit panel surface. Unknown kinds fall back to the ink HUD panel
## rather than an unstyled (plain) plate.
static func panel_style(kind: StringName, content: float = 24.0) -> StyleBoxTexture:
	var path: String = PANEL_PATHS.get(kind, PANEL_PATHS[&"hud"])
	return texture_style(path, [28.0, 28.0, 28.0, 28.0], content)


## Ink/gold button states (kit textures pending navy purge) (primary/secondary/small share geometry).
static func style_button(button: Button, kind: String = "primary") -> void:
	for state: String in ["normal", "hover", "pressed", "disabled"]:
		button.add_theme_stylebox_override(state, _button_box(
			"buttons/button_%s_%s.png" % [kind, state]))
	button.add_theme_stylebox_override("focus", _button_box(
		"buttons/button_%s_hover.png" % kind))
	button.add_theme_color_override("font_color", PAPER_TEXT)
	button.add_theme_color_override("font_hover_color", GOLD)
	button.add_theme_color_override("font_pressed_color", GOLD)
	button.add_theme_color_override("font_focus_color", GOLD)
	button.add_theme_color_override("font_disabled_color",
		Color(0.55, 0.58, 0.66))
	button.add_theme_color_override("font_outline_color",
		Color(SCRIM, 0.9))
	button.add_theme_constant_override("outline_size", 4)


static func _button_box(path: String) -> StyleBoxTexture:
	# Wide side content margins keep text clear of the crystal
	# ornaments baked into the button ends.
	var box := texture_style(path, [24.0, 24.0, 18.0, 18.0], 8.0)
	box.content_margin_left = 24.0
	box.content_margin_right = 24.0
	return box


## Kit bar: frame as background, fill texture tinted per row.
## Returns the fill style so callers can pulse/swap it (low HP).
static func style_bar(bar: ProgressBar, kind: StringName,
		tint: Color = Color.WHITE) -> StyleBoxTexture:
	var paths: Array = BAR_PATHS.get(kind, BAR_PATHS[&"energy"])
	bar.add_theme_stylebox_override("background",
		texture_style(paths[0], [28.0, 28.0, 8.0, 8.0], 0.0))
	var fill := texture_style(paths[1], [28.0, 28.0, 8.0, 8.0], 0.0, tint)
	bar.add_theme_stylebox_override("fill", fill)
	return fill


## Settings slider: ink track, gold fill, kit knob. Track/fill are
## StyleBoxFlat, not the kit textures: capture-proven that HSlider
## draws nothing for the kit StyleBoxTexture track/fill in this
## build (min size correct, no pixels), leaving knob-only sliders.
static func style_slider(slider: HSlider) -> void:
	var track := StyleBoxFlat.new()
	track.bg_color = INK
	track.set_corner_radius_all(6)
	track.set_border_width_all(1)
	track.border_color = GOLD_DEEP
	track.content_margin_top = 8.0
	track.content_margin_bottom = 8.0
	slider.add_theme_stylebox_override("slider", track)
	for state: String in ["grabber_area", "grabber_area_highlight"]:
		var fill := StyleBoxFlat.new()
		fill.bg_color = Color(0.85, 0.65, 0.15)
		fill.set_corner_radius_all(6)
		fill.content_margin_top = 8.0
		fill.content_margin_bottom = 8.0
		slider.add_theme_stylebox_override(state, fill)
	for state: String in ["grabber", "grabber_highlight", "grabber_disabled"]:
		var knob := "normal" if state == "grabber" else \
			"hover" if state == "grabber_highlight" else "disabled"
		slider.add_theme_icon_override(state,
			load(UI + "settings/slider_knob_%s.png" % knob) as Texture2D)


## Speaker nameplate label: ink kit plate, gold text, centred.
## UI sound (PB14 UI bus): guarded lookup of the AudioWiring node
## main registers in the "audio_manager" group. No manager (tests,
## title before audio boots) = silent no-op, never an error. Routes
## through AudioWiring.emit_ui_event -> main's registry when wired
## (cycle20; direct play_cue bypassed registry cooldowns). Cues:
## ui_tap / ui_confirm / ui_cancel / ui_denied / ui_skip / ui_choice.
static func play_ui_cue(from: Node, cue: String) -> bool:
	if from == null or not from.is_inside_tree():
		return false
	var manager := from.get_tree().get_first_node_in_group(
		"audio_manager")
	if manager == null:
		return false
	# Registry route first (cooldown/priority owned there); direct
	# play_cue only for managers without the event route.
	if manager.has_method("emit_ui_event"):
		var result: Dictionary = manager.call(
			"emit_ui_event", StringName(cue))
		return bool(result.get("ok", false))
	if not manager.has_method("play_cue"):
		return false
	return bool(manager.call("play_cue", cue))


static func style_nameplate(label: Label) -> void:
	label.add_theme_stylebox_override("normal",
		texture_style(PANEL_PATHS[&"nameplate"],
			[28.0, 28.0, 28.0, 28.0], 8.0))
	label.add_theme_color_override("font_color", GOLD)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
