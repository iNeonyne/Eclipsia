class_name FrontEndFlow
extends CanvasLayer
## Title / save-slot / credits front-end flow (Playbook 83; HUD PB16,
## touch PB29, icons PB51 label policy). This layer owns presentation
## and the back stack only — it never reads, writes or deletes a save.
## The integrator supplies slot summaries (from SaveGame state dicts)
## via set_slot_summaries() or slot_provider, and acts on the signals:
##   continue_requested(slot)     newest occupied slot, one tap
##   load_requested(slot)         occupied slot picked in Load list
##   new_game_requested(slot)     empty slot, or occupied after the
##                                overwrite confirm (never silent)
##   delete_slot_requested(slot)  only after the delete confirm
##   settings_requested           integrator opens settings (e.g.
##                                PauseSettingsPanel.open_settings())
##   screen_changed(name)         title|slots_load|slots_new|confirm|
##                                credits|hidden
## Back (Android Back / ui_cancel) pops one level and never quits
## from title (PB83 §3). Buttons >=60 units, panel inside the safe
## area, re-laid-out on resize. show_title() does not pause the tree
## (title runs over its own scene); hide_flow() is the integrator's
## "game started" call.

signal continue_requested(slot: int)
signal load_requested(slot: int)
signal new_game_requested(slot: int)
signal delete_slot_requested(slot: int)
signal settings_requested
signal screen_changed(screen_name: StringName)

const SLOT_COUNT := 3
const BUTTON_H := 60.0

var slot_provider: Callable ## () -> Array[Dictionary] summaries
## Test/capture seam: >0 simulates a phone density (units per
## dp) headlessly. 0 = live density. Set before showing a screen.
var per_dp_override := 0.0
var ui_scale := 0.92:
	set(value):
		ui_scale = SafeAreaLayout.clamp_scale(value)
		_layout()

var _summaries: Array = [] ## index = slot, {} = empty
var _screen: StringName = &"hidden"
var _confirm_action: StringName = &"" ## overwrite | delete
var _confirm_slot := -1
var _root: Control
var _outer: VBoxContainer
var _panel: PanelContainer
var _title_label: Label
var _body: VBoxContainer
var _status: Label


func _ready() -> void:
	layer = 40
	process_mode = Node.PROCESS_MODE_ALWAYS
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.mouse_filter = Control.MOUSE_FILTER_STOP # title eats taps
	_root.visible = false
	add_child(_root)
	var dim := ColorRect.new()
	dim.color = Color(UiKit.SCRIM, 0.78)
	dim.mouse_filter = Control.MOUSE_FILTER_STOP
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.add_child(dim)
	_panel = PanelContainer.new()
	_panel.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"settings", 28.0))
	_root.add_child(_panel)
	_outer = VBoxContainer.new()
	var outer := _outer
	outer.add_theme_constant_override("separation", 12)
	_panel.add_child(outer)
	_title_label = Label.new()
	_title_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_title_label.add_theme_color_override("font_color", UiKit.GOLD)
	outer.add_child(_title_label)
	var scroll := ScrollContainer.new()
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	outer.add_child(scroll)
	_body = VBoxContainer.new()
	_body.add_theme_constant_override("separation", 10)
	_body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.add_child(_body)
	_status = Label.new()
	_status.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_status.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_status.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
	outer.add_child(_status)
	if is_inside_tree() and not get_viewport().size_changed.is_connected(_layout):
		get_viewport().size_changed.connect(_layout)
	_layout()


## Panel height fits the current screen's content (cycle2: the
## fixed 640-tall panel left ~35% empty ink under the title
## buttons). Pure-ish: button count + status lines; panel_rect
## still caps it to the safe area and the body scrolls past that.
func desired_panel_height() -> float:
	var buttons := _body.get_child_count() if _body != null else 0
	var status_lines := 0
	if _status != null and _status.text != "":
		status_lines = _status.text.count("\n") + 1
		# Wrapped lines at ~52 chars/line inside the 620 panel.
		status_lines = maxi(status_lines,
			ceili(float(_status.text.length()) / 52.0))
	var height := 56.0 # panel content margins (28 top + 28 bottom)
	height += SafeAreaLayout.font_size(34, ui_scale) * 1.6 # title
	height += 24.0 # outer separations (title/body/status)
	if buttons > 0:
		height += float(buttons) * button_height() \
			+ float(buttons - 1) * 10.0
	# Status label keeps one line of height even when empty;
	# +16 slack so the last button never clips into the scroll.
	height += float(maxi(status_lines, 1)) \
		* SafeAreaLayout.font_size(16, ui_scale) * 1.35 + 16.0
	return height


func _per_dp() -> float:
	return per_dp_override if per_dp_override > 0.0 \
		else SafeAreaLayout.current_per_dp(self)


func _layout() -> void:
	if _panel == null:
		return
	var safe := SafeAreaLayout.current_safe_rect(self)
	var rect := SafeAreaLayout.panel_rect(safe,
		Vector2(maxf(620.0 * ui_scale, 377.0 * _per_dp()),
			desired_panel_height()),
		SafeAreaLayout.target_units(16.0, _per_dp(), 12.0))
	_panel.position = rect.position
	_panel.size = rect.size
	_title_label.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(34, ui_scale, _per_dp(), 20.0))
	_status.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(16, ui_scale, _per_dp()))
	# >=8dp between menu rows (PB16/29); 10 units is ~6dp on POCO.
	var gap := int(ceil(SafeAreaLayout.gap_units(_per_dp(), 10.0)))
	if _body != null:
		_body.add_theme_constant_override("separation", gap)
	if _outer != null:
		_outer.add_theme_constant_override("separation",
			maxi(gap, 12))


# ------------------------------------------------------------------ API
func screen() -> StringName:
	return _screen


func is_showing() -> bool:
	return _screen != &"hidden"


## Summaries: Array of SLOT_COUNT dicts; {} or missing = empty slot.
## Occupied keys read (all optional): chapter, place, sanctuary_id,
## playtime_sec, saved_at_unix, form, save_kind (manual|autosave,
## S-10), status (recovered). Extra keys ignored.
func set_slot_summaries(summaries: Array) -> void:
	_summaries = summaries.duplicate()
	if is_showing():
		_show(_screen)


func slot_summaries() -> Array:
	if slot_provider.is_valid():
		var provided: Variant = slot_provider.call()
		if typeof(provided) == TYPE_ARRAY:
			_summaries = (provided as Array).duplicate()
	return _summaries


func show_title() -> void:
	if _root == null: # called before _ready (integrator/capture)
		show_title.call_deferred()
		return
	_root.visible = true
	_show(&"title")


func hide_flow() -> void:
	_screen = &"hidden"
	_root.visible = false
	screen_changed.emit(&"hidden")


## One back step. Returns true when handled; at title returns false
## and stays (quitting is the integrator's explicit decision).
func handle_back() -> bool:
	match _screen:
		&"confirm":
			_show(&"slots_new" if _confirm_action == &"overwrite"
				else &"slots_load")
			return true
		&"slots_load", &"slots_new", &"credits":
			_show(&"title")
			return true
	return false


## Gameplay verbs must not leak through the title (main's
## _unhandled_input interact / buffered attack-dash). Consume them
## in _input, before unhandled; ui_accept/mouse/touch still reach
## the title buttons. Back stays in _unhandled_input below.
const GAMEPLAY_ACTIONS: Array[StringName] = [
	&"attack", &"dash", &"skill_dawnbrand", &"skill_2", &"skill_3",
	&"ultimate", &"form_switch", &"interact",
	&"move_left", &"move_right", &"move_up", &"move_down"]


func _input(event: InputEvent) -> void:
	if not is_showing():
		return
	for action: StringName in GAMEPLAY_ACTIONS:
		if InputMap.has_action(action) and event.is_action(action):
			get_viewport().set_input_as_handled()
			return


func _unhandled_input(event: InputEvent) -> void:
	if not is_showing():
		return
	var back_key: bool = event is InputEventKey and event.pressed \
		and (event as InputEventKey).keycode == KEY_BACK
	if back_key or event.is_action_pressed("ui_cancel"):
		if handle_back():
			get_viewport().set_input_as_handled()


# --------------------------------------------------------------- screens
func _show(screen_name: StringName) -> void:
	_screen = screen_name
	for child: Node in _body.get_children():
		_body.remove_child(child)
		child.queue_free()
	_status.text = ""
	match screen_name:
		&"title":
			_build_title()
		&"slots_load":
			_build_slots(false)
		&"slots_new":
			_build_slots(true)
		&"confirm":
			_build_confirm()
		&"credits":
			_build_credits()
	_layout()
	screen_changed.emit(screen_name)


## Menu row height: design 60 units, never under 48dp (PB16/29;
## 60 units is only ~36dp on a POCO-class screen).
func button_height() -> float:
	return maxf(BUTTON_H * ui_scale, 48.0 * _per_dp())


func _button(text: String, on_pressed: Callable,
		enabled: bool = true) -> Button:
	var button := Button.new()
	button.text = text
	button.disabled = not enabled
	button.custom_minimum_size = Vector2(0.0, button_height())
	button.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(20, ui_scale, _per_dp(), 14.0))
	button.clip_text = true
	button.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	UiKit.style_button(button)
	button.pressed.connect(func() -> void:
		UiKit.play_ui_cue(self, "ui_tap")
		on_pressed.call())
	_body.add_child(button)
	return button


func _build_title() -> void:
	_title_label.text = "ECLIPSIA"
	var newest := most_recent_slot(slot_summaries())
	_button("Continue" if newest >= 0 else "Continue (no save)",
		func() -> void:
			if newest >= 0:
				continue_requested.emit(newest),
		newest >= 0)
	_button("New Game", func() -> void: _show(&"slots_new"))
	_button("Load Game", func() -> void: _show(&"slots_load"))
	_button("Settings", func() -> void: settings_requested.emit())
	_button("Credits", func() -> void: _show(&"credits"))
	var warnings: Array[String] = []
	if newest >= 0:
		warnings.append(slot_summary_text(_summary_at(newest), newest))
	for slot: int in SLOT_COUNT:
		if is_corrupt(_summary_at(slot)):
			warnings.append("⚠ Slot %d save is damaged and cannot "
				% (slot + 1) + "be loaded. It is kept until you "
				+ "delete or overwrite it.")
	_status.text = "\n".join(warnings)


func _build_slots(for_new_game: bool) -> void:
	_title_label.text = "New Game — choose a slot" if for_new_game \
		else "Load Game"
	# S-10 distinction in plain text, on both slot screens.
	_status.text = "Manual save: sanctuary rest / Save & Title. " \
		+ "Autosave: latest automatic progress. Loading uses " \
		+ "the newer of the two; autosaves never overwrite a " \
		+ "manual save."
	var summaries := slot_summaries()
	for slot: int in SLOT_COUNT:
		var summary := _summary_at(slot, summaries)
		var occupied := is_occupied(summary)
		var corrupt := is_corrupt(summary)
		var label := slot_summary_text(summary, slot)
		if for_new_game:
			# Corrupt is not empty: overwriting it needs the same
			# explicit confirm as an occupied slot, never silent.
			_button(label + ("  (overwrite…)"
					if occupied or corrupt else ""),
				func() -> void: _pick_new_slot(slot,
					occupied or corrupt))
		else:
			_button(label, func() -> void:
				if occupied:
					load_requested.emit(slot), occupied)
			if occupied or corrupt:
				_button("Delete slot %d…" % (slot + 1),
					func() -> void: _ask_confirm(&"delete", slot))
	_button("Back", func() -> void: _show(&"title"))


func _pick_new_slot(slot: int, occupied: bool) -> void:
	if occupied:
		_ask_confirm(&"overwrite", slot)
	else:
		new_game_requested.emit(slot)


func _ask_confirm(action: StringName, slot: int) -> void:
	_confirm_action = action
	_confirm_slot = slot
	_show(&"confirm")


func _build_confirm() -> void:
	var summary := _summary_at(_confirm_slot)
	_title_label.text = "Overwrite save?" \
		if _confirm_action == &"overwrite" else "Delete save?"
	_status.text = slot_summary_text(summary, _confirm_slot) \
		+ ("\nThe damaged file will be replaced."
			if is_corrupt(summary) else "") \
		+ "\nBoth the manual save and its autosave in this " \
		+ "slot will be " \
		+ ("replaced." if _confirm_action == &"overwrite"
			else "deleted.") \
		+ "\nThis cannot be undone."
	_button("Yes, %s slot %d" % [
			"overwrite" if _confirm_action == &"overwrite" else "delete",
			_confirm_slot + 1],
		func() -> void:
			if _confirm_action == &"overwrite":
				new_game_requested.emit(_confirm_slot)
			else:
				delete_slot_requested.emit(_confirm_slot)
				_show(&"slots_load"))
	_button("Cancel", func() -> void: handle_back())


func _build_credits() -> void:
	_title_label.text = "Credits"
	_status.text = "Eclipsia — a dark-fantasy action RPG.\n" \
		+ "Design & direction: Neonyne.\n" \
		+ "Built with Blazium Engine. Full licence list ships " \
		+ "with the game (PB83 §5)."
	_button("Back", func() -> void: _show(&"title"))


func _summary_at(slot: int, summaries: Array = []) -> Dictionary:
	var source := summaries if not summaries.is_empty() \
		else slot_summaries()
	if slot < 0 or slot >= source.size():
		return {}
	var entry: Variant = source[slot]
	return entry if typeof(entry) == TYPE_DICTIONARY else {}


# ---------------------------------------------------------- pure helpers
static func is_occupied(summary: Dictionary) -> bool:
	return not summary.is_empty() and not is_corrupt(summary) \
		and int(summary.get("saved_at_unix", 0)) > 0


## Files exist but none validate (SaveGame.slot_status). Distinct
## from empty in every screen; never loadable, never silently lost.
static func is_corrupt(summary: Dictionary) -> bool:
	return String(summary.get("status", "")) == "corrupt"


## Index of the newest occupied slot, or -1 when none.
static func most_recent_slot(summaries: Array) -> int:
	var best := -1
	var best_time := 0
	for slot: int in summaries.size():
		var entry: Variant = summaries[slot]
		if typeof(entry) != TYPE_DICTIONARY:
			continue
		var summary: Dictionary = entry
		if is_corrupt(summary):
			continue # Continue never targets a damaged slot
		var saved := int(summary.get("saved_at_unix", 0))
		if saved > best_time:
			best_time = saved
			best = slot
	return best


## One-line, label-first slot description (never colour alone, PB51).
static func slot_summary_text(summary: Dictionary, slot: int) -> String:
	if is_corrupt(summary):
		return "Slot %d — ⚠ Damaged save (cannot load)" % (slot + 1)
	if not is_occupied(summary):
		return "Slot %d — Empty" % (slot + 1)
	var place := String(summary.get("place",
		summary.get("sanctuary_id", "the West")))
	# S-10: say WHICH save Continue/Load would actually load,
	# right after the slot number — at POCO density the row
	# ellipsises its tail, so a trailing label would be cut off
	# (cycle16 capture). Summaries without save_kind (older
	# callers/tests) stay unlabelled, never guessed.
	var parts: Array[String] = ["Slot %d" % (slot + 1)]
	var kind := save_kind_label(summary)
	if kind != "":
		parts.append(kind)
	parts.append_array(["Chapter %d" % int(summary.get("chapter", 1)),
		place,
		format_playtime(float(summary.get("playtime_sec", 0.0)))])
	var form := String(summary.get("form", ""))
	if form != "":
		parts.append(String(CompactHud.FORM_NAMES.get(form, form)))
	var saved := format_saved_at(int(summary.get("saved_at_unix", 0)))
	if saved != "":
		parts.append(saved)
	return " · ".join(parts)


## "Autosave" / "Manual save" (+ "recovered" when the surviving
## file carried a damaged partner), or "" when unknown.
static func save_kind_label(summary: Dictionary) -> String:
	var label := ""
	match String(summary.get("save_kind", "")):
		"autosave":
			label = "Autosave"
		"manual":
			label = "Manual save"
		_:
			return ""
	if String(summary.get("status", "")) == "recovered":
		label += " (recovered)"
	return label


static func format_playtime(seconds: float) -> String:
	var total := maxi(0, int(seconds))
	if total < 3600:
		return "%dm" % (total / 60)
	return "%dh %02dm" % [total / 3600, (total % 3600) / 60]


## UTC "2026-12-27 21:28" or "" for unset/invalid stamps.
static func format_saved_at(unix: int) -> String:
	if unix <= 0:
		return ""
	var dt := Time.get_datetime_dict_from_unix_time(unix)
	return "%04d-%02d-%02d %02d:%02d" % [int(dt["year"]),
		int(dt["month"]), int(dt["day"]), int(dt["hour"]),
		int(dt["minute"])]
