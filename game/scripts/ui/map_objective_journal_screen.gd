class_name MapObjectiveJournalScreen
extends CanvasLayer
## Map / objective / journal screen (Playbooks 46 map & tracking,
## 16 §7 journal/menus, 29 touch, 51 labels). Data-bound stub with
## real state hooks: the integrator feeds one Dictionary (set_data
## or data_provider) and acts on signals — this screen grants no
## travel, tracking or unlocks itself.
##
## Data shape (all keys optional):
##   places: [{id, name, pos: Vector2 0..1 map space, discovered,
##             sanctuary, current}]  undiscovered places are never
##             drawn or listed by name (PB46 fog/knowledge states)
##   player_pos: Vector2 0..1, objective_pos: Vector2 0..1
##   (alias objective_position accepted; Vector2/Vector2i/
##   [x, y]/{x, y} coerced, invalid or negative = hidden)
##   marker_mode: "Full" | "Direction" | "Off" (canon toggle, PB46
##             §7.2 — Off hides the objective pin and direction)
##   objectives: [{id, title, place, person, reason, tracked, done,
##             quest_id?, abandonable?}] -- an active Second Bowl
##             objective (quest_id sq_west_second_bowl, or the
##             obj_sq_west_second_bowl_* ids main feeds today) gets
##             a two-tap Abandon button; abandonable=false opts out
##   journal: JournalCodex.entries(state, side) output Dictionary
## Signals: closed, tab_changed(tab), fast_travel_requested(place_id)
## (discovered sanctuaries only, never the current one),
## objective_track_requested(id), place_selected(id),
## quest_abandon_requested(quest_id) -- initiation only: the
## integrator runs SecondBowlQuest.abandon(state) + persist.
## Opening pauses the tree (restores prior state); Back closes one
## level to wherever it was opened from (pause menu stays beneath).

signal closed
signal tab_changed(tab: StringName)
signal fast_travel_requested(place_id: String)
signal objective_track_requested(objective_id: String)
signal place_selected(place_id: String)
signal quest_abandon_requested(quest_id: String)

const TABS: Array[StringName] = [&"map", &"objectives", &"journal"]
const BUTTON_H := 56.0 ## design units; button_height() floors at 48dp
const ZOOM_MIN := 1.0
const ZOOM_MAX := 3.0
const SECOND_BOWL_QUEST_ID := "sq_west_second_bowl"
const SECOND_BOWL_OBJECTIVE_PREFIX := "obj_sq_west_second_bowl_"

var data_provider: Callable ## () -> Dictionary, refreshed on open
## 0 = live density. Set before opening (cycle20 seam, like the
## cycle16 screens) so headless tests/captures can simulate POCO
## density; DisplayServer reports no real dpi under Xvfb.
var per_dp_override := 0.0
var ui_scale := 0.92:
	set(value):
		ui_scale = SafeAreaLayout.clamp_scale(value)
		_layout()

var _data: Dictionary = {}
var _tab: StringName = &"map"
var _open := false
var _was_paused := false
var _root: Control
var _panel: PanelContainer
var _tab_row: HBoxContainer
var _body: VBoxContainer
var _outer: VBoxContainer
var _map: MapCanvas
var _abandon_armed := "" ## quest id awaiting confirm tap


## Map drawing surface: discovered places, player, objective pin.
## Drag pans, +/- buttons zoom; tap selects the nearest place.
class MapCanvas:
	extends Control
	signal place_tapped(place_id: String)
	var places: Array = []
	var player_pos := Vector2(0.5, 0.5)
	var objective_pos := Vector2(-1.0, -1.0) ## negative = hidden
	var zoom := 1.0
	var per_dp := 0.0 ## units per dp; 0 = design geometry
	var pan := Vector2.ZERO
	var _drag_from := Vector2.ZERO
	var _panning := false

	func _ready() -> void:
		mouse_filter = Control.MOUSE_FILTER_STOP
		custom_minimum_size = Vector2(0.0, 300.0)

	func _gui_input(event: InputEvent) -> void:
		if event is InputEventMouseButton:
			var mb := event as InputEventMouseButton
			if mb.button_index == MOUSE_BUTTON_LEFT:
				if mb.pressed:
					_drag_from = mb.position
					_panning = true
				else:
					if _panning and mb.position.distance_to(
							_drag_from) < 12.0:
						_tap(mb.position)
					_panning = false
		elif event is InputEventMouseMotion and _panning:
			var mm := event as InputEventMouseMotion
			pan = MapObjectiveJournalScreen.clamp_pan(
				pan + mm.relative, size, zoom)
			queue_redraw()
		elif event is InputEventScreenTouch:
			var touch := event as InputEventScreenTouch
			if touch.pressed:
				_drag_from = touch.position
				_panning = true
			else:
				if _panning and touch.position.distance_to(
						_drag_from) < 12.0:
					_tap(touch.position)
				_panning = false
		elif event is InputEventScreenDrag and _panning:
			var drag := event as InputEventScreenDrag
			pan = MapObjectiveJournalScreen.clamp_pan(
				pan + drag.relative, size, zoom)
			queue_redraw()

	func _tap(at: Vector2) -> void:
		var best_id := ""
		# >=48dp tap catchment (PB29): 56 design units is only
		# ~34dp at POCO density (cycle20 fix).
		var best_dist := tap_catchment_units()
		for place_v: Variant in places:
			var place: Dictionary = place_v
			var point := MapObjectiveJournalScreen.project(
				place.get("pos", Vector2.ZERO), size, zoom, pan)
			var dist := at.distance_to(point)
			if dist < best_dist:
				best_dist = dist
				best_id = String(place.get("id", ""))
		if best_id != "":
			place_tapped.emit(best_id)

	## Map labels floored at 12dp (PB16): fixed 16 units was
	## ~9.7dp at POCO density (cycle20).
	func label_font_size() -> int:
		return SafeAreaLayout.font_size(16, 1.0, per_dp)

	func tap_catchment_units() -> float:
		return maxf(56.0, 48.0 * per_dp)

	func _draw() -> void:
		draw_rect(Rect2(Vector2.ZERO, size),
			Color(UiKit.INK, 0.95))
		var font := get_theme_default_font()
		for place_v: Variant in places:
			var place: Dictionary = place_v
			var point := MapObjectiveJournalScreen.project(
				place.get("pos", Vector2.ZERO), size, zoom, pan)
			var sanctuary := bool(place.get("sanctuary", false))
			var colour := UiKit.GOLD if sanctuary \
				else Color(0.75, 0.82, 1.0)
			# Shape + label, never colour alone (PB51): diamond =
			# sanctuary (fast travel), circle = place, ring = here.
			if sanctuary:
				draw_colored_polygon(PackedVector2Array([
					point + Vector2(0, -11), point + Vector2(11, 0),
					point + Vector2(0, 11), point + Vector2(-11, 0)]),
					colour)
			else:
				draw_circle(point, 8.0, colour)
			if bool(place.get("current", false)):
				draw_arc(point, 16.0, 0.0, TAU, 32, Color.WHITE, 2.5)
			draw_string(font, point + Vector2(14, 5),
				String(place.get("name", "")), HORIZONTAL_ALIGNMENT_LEFT,
				-1.0, label_font_size(), UiKit.PAPER_TEXT)
		var player := MapObjectiveJournalScreen.project(
			player_pos, size, zoom, pan)
		draw_circle(player, 6.0, Color.WHITE)
		draw_arc(player, 11.0, 0.0, TAU, 32, UiKit.GOLD, 2.0)
		if objective_pos.x >= 0.0:
			var pin := MapObjectiveJournalScreen.project(
				objective_pos, size, zoom, pan)
			draw_colored_polygon(PackedVector2Array([
				pin + Vector2(0, -16), pin + Vector2(10, 6),
				pin + Vector2(-10, 6)]), Color(1.0, 0.55, 0.4))
			draw_string(font, pin + Vector2(13, 5), "Objective",
				HORIZONTAL_ALIGNMENT_LEFT, -1.0, label_font_size(),
				Color(1.0, 0.8, 0.7))


func _ready() -> void:
	layer = 35
	process_mode = Node.PROCESS_MODE_ALWAYS
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.visible = false
	add_child(_root)
	var dim := ColorRect.new()
	dim.color = Color(UiKit.SCRIM, 0.72)
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.add_child(dim)
	_panel = PanelContainer.new()
	_panel.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"settings", 24.0))
	_root.add_child(_panel)
	_outer = VBoxContainer.new()
	var outer := _outer
	outer.add_theme_constant_override("separation", 10)
	_panel.add_child(outer)
	_tab_row = HBoxContainer.new()
	_tab_row.add_theme_constant_override("separation", 8)
	outer.add_child(_tab_row)
	for tab: StringName in TABS:
		var button := Button.new()
		button.name = "Tab_" + String(tab)
		button.text = String(tab).capitalize()
		button.toggle_mode = true
		button.custom_minimum_size = Vector2(0.0, button_height())
		button.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		button.add_theme_font_size_override("font_size",
			SafeAreaLayout.font_size(19, ui_scale, _per_dp()))
		UiKit.style_button(button)
		button.pressed.connect(func() -> void: show_tab(tab))
		_tab_row.add_child(button)
	var close_button := Button.new()
	close_button.text = "Close"
	close_button.custom_minimum_size = Vector2(
		maxf(120.0, 72.0 * _per_dp()), button_height())
	close_button.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(19, ui_scale, _per_dp()))
	UiKit.style_button(close_button)
	close_button.pressed.connect(close)
	_tab_row.add_child(close_button)
	_body = VBoxContainer.new()
	_body.add_theme_constant_override("separation", 8)
	_body.size_flags_vertical = Control.SIZE_EXPAND_FILL
	outer.add_child(_body)
	var vp := get_viewport() # idempotent _ready (see dialogue.gd)
	if vp != null and not vp.size_changed.is_connected(_layout):
		vp.size_changed.connect(_layout)
	_layout()


func _per_dp() -> float:
	return per_dp_override if per_dp_override > 0.0 \
			else SafeAreaLayout.current_per_dp(self)


## Row height: design 56 units is only ~34dp on a POCO-class
## screen, so floor at 48dp (PB16/29) like FrontEndFlow.
func button_height() -> float:
	return SafeAreaLayout.target_units(BUTTON_H * ui_scale, _per_dp())


func _layout() -> void:
	if _panel == null:
		return
	var safe := SafeAreaLayout.current_safe_rect(self)
	var rect := SafeAreaLayout.panel_rect(safe,
		Vector2(980.0, 660.0) * ui_scale,
		SafeAreaLayout.target_units(16.0, _per_dp(), 12.0))
	_panel.position = rect.position
	_panel.size = rect.size
	# >=8dp between targets (PB16/29); 8 units is ~4.9dp on POCO.
	var gap := int(ceil(SafeAreaLayout.gap_units(_per_dp())))
	if _tab_row != null:
		_tab_row.add_theme_constant_override("separation", gap)
	if _body != null:
		_body.add_theme_constant_override("separation", gap)
	if _outer != null:
		_outer.add_theme_constant_override("separation",
			maxi(gap, 10))
	# Tab/close rows were built once (possibly before a density
	# override/resize); re-floor height, close width and fonts.
	if _tab_row != null:
		for child: Node in _tab_row.get_children():
			if child is Button:
				var b := child as Button
				b.custom_minimum_size.y = button_height()
				if b.text == "Close":
					b.custom_minimum_size.x = maxf(120.0,
							72.0 * _per_dp())
				b.add_theme_font_size_override("font_size",
						SafeAreaLayout.font_size(19, ui_scale, _per_dp()))
	if _map != null:
		_map.per_dp = _per_dp()
		_map.queue_redraw()


# ------------------------------------------------------------------ API
func set_data(data: Dictionary) -> void:
	_abandon_armed = ""
	_data = data.duplicate(true)
	if _open:
		_rebuild()


func data() -> Dictionary:
	return _data


func is_open() -> bool:
	return _open


func tab() -> StringName:
	return _tab


func open(tab_name: StringName = &"map") -> void:
	if data_provider.is_valid():
		var provided: Variant = data_provider.call()
		if typeof(provided) == TYPE_DICTIONARY:
			_data = (provided as Dictionary).duplicate(true)
	if not _open:
		_was_paused = is_inside_tree() and get_tree().paused
		if is_inside_tree():
			get_tree().paused = true
		_open = true
		_root.visible = true
	show_tab(tab_name if TABS.has(tab_name) else &"map")
	_layout()


func close() -> void:
	if not _open:
		return
	_open = false
	_abandon_armed = ""
	_root.visible = false
	if is_inside_tree():
		get_tree().paused = _was_paused
	closed.emit()


func handle_back() -> bool:
	if not _open:
		return false
	close()
	return true


func show_tab(tab_name: StringName) -> void:
	if tab_name != _tab:
		_abandon_armed = "" # confirm never survives a tab switch
	_tab = tab_name
	for tab_id: StringName in TABS:
		var button := _tab_row.get_node_or_null(
			"Tab_" + String(tab_id)) as Button
		if button != null:
			button.set_pressed_no_signal(tab_id == tab_name)
	_rebuild()
	tab_changed.emit(tab_name)


func _unhandled_input(event: InputEvent) -> void:
	if not _open:
		return
	var back_key: bool = event is InputEventKey and event.pressed \
		and (event as InputEventKey).keycode == KEY_BACK
	if back_key or event.is_action_pressed("ui_cancel"):
		if handle_back():
			get_viewport().set_input_as_handled()


# ----------------------------------------------------------------- body
func _rebuild() -> void:
	for child: Node in _body.get_children():
		_body.remove_child(child)
		child.queue_free()
	_map = null
	match _tab:
		&"map":
			_build_map()
		&"objectives":
			_build_objectives()
		&"journal":
			_build_journal()


func _label(text: String, size_px: int = 18) -> Label:
	var label := Label.new()
	label.text = text
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(size_px, ui_scale, _per_dp()))
	label.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
	_body.add_child(label)
	return label


func _row_button(text: String, on_pressed: Callable,
		enabled: bool = true) -> Button:
	var button := Button.new()
	button.text = text
	button.disabled = not enabled
	button.custom_minimum_size = Vector2(0.0, button_height())
	button.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(18, ui_scale, _per_dp()))
	button.clip_text = true
	button.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	UiKit.style_button(button)
	button.pressed.connect(on_pressed)
	_body.add_child(button)
	return button


func _build_map() -> void:
	var places := visible_places(_data.get("places", []))
	var mode := String(_data.get("marker_mode", "Full"))
	_map = MapCanvas.new()
	_map.per_dp = _per_dp()
	_map.places = places
	_map.player_pos = _data.get("player_pos", Vector2(0.5, 0.5))
	var objective := objective_pos_from(_data)
	_map.objective_pos = objective \
		if mode == "Full" else Vector2(-1, -1)
	_map.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_map.place_tapped.connect(func(id: String) -> void:
		place_selected.emit(id))
	_body.add_child(_map)
	if mode == "Direction" and objective.x >= 0.0:
		_label(objective_direction_text(_map.player_pos,
			objective, mode))
	elif mode == "Off":
		_label("Quest markers off — the journal has the words.")
	var zoom_row := HBoxContainer.new()
	zoom_row.add_theme_constant_override("separation",
		int(ceil(SafeAreaLayout.gap_units(_per_dp()))))
	_body.add_child(zoom_row)
	for step: float in [-0.5, 0.5]:
		var button := Button.new()
		button.text = "Zoom −" if step < 0.0 else "Zoom +"
		button.custom_minimum_size = Vector2(
			maxf(140.0, 84.0 * _per_dp()), button_height())
		button.add_theme_font_size_override("font_size",
			SafeAreaLayout.font_size(18, ui_scale, _per_dp()))
		UiKit.style_button(button)
		button.pressed.connect(func() -> void:
			_map.zoom = clampf(_map.zoom + step, ZOOM_MIN, ZOOM_MAX)
			_map.pan = clamp_pan(_map.pan, _map.size, _map.zoom)
			_map.queue_redraw())
		zoom_row.add_child(button)
	# List view: the non-map path (PB46 §5.7), same travel rules.
	var scroll := ScrollContainer.new()
	scroll.custom_minimum_size = Vector2(0.0, 150.0)
	_body.add_child(scroll)
	var list := VBoxContainer.new()
	list.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	list.add_theme_constant_override("separation",
		int(ceil(SafeAreaLayout.gap_units(_per_dp()))))
	scroll.add_child(list)
	if places.is_empty():
		var empty := Label.new()
		empty.text = "Nothing discovered yet. Walk, and the map learns."
		empty.add_theme_font_size_override("font_size",
				SafeAreaLayout.font_size(18, ui_scale, _per_dp()))
		empty.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
		list.add_child(empty)
	for place: Dictionary in places:
		var id := String(place.get("id", ""))
		var travel := can_fast_travel(place)
		var suffix := " — you are here" if bool(place.get("current", false)) \
			else (" — sanctuary, tap to travel" if travel else "")
		var button := Button.new()
		button.text = String(place.get("name", id)) + suffix
		button.disabled = not travel
		button.custom_minimum_size = Vector2(0.0, button_height())
		button.add_theme_font_size_override("font_size",
			SafeAreaLayout.font_size(18, ui_scale, _per_dp()))
		UiKit.style_button(button)
		button.pressed.connect(func() -> void:
			place_selected.emit(id)
			fast_travel_requested.emit(id))
		list.add_child(button)


func _build_objectives() -> void:
	var objectives: Array = _data.get("objectives", [])
	if objectives.is_empty():
		var mq: Dictionary = (_data.get("journal", {}) as Dictionary) \
			.get("main_quest", {})
		if not mq.is_empty():
			objectives = [{"id": "main", "title": "Main quest",
				"place": mq.get("place", ""), "person": mq.get("person", ""),
				"reason": mq.get("reason", ""), "tracked": true}]
	if objectives.is_empty():
		_label("No objectives yet.")
		return
	for objective_v: Variant in objectives:
		if typeof(objective_v) != TYPE_DICTIONARY:
			continue
		var objective: Dictionary = objective_v
		var id := String(objective.get("id", ""))
		var done := bool(objective.get("done", false))
		var tracked := bool(objective.get("tracked", false))
		_label("%s%s — %s · %s\n%s" % [
			"✓ " if done else ("◆ " if tracked else "• "),
			String(objective.get("title", id)),
			String(objective.get("place", "")),
			String(objective.get("person", "")),
			String(objective.get("reason", ""))])
		if not done and id != "":
			_row_button("Tracked" if tracked else "Track: " + id,
				func() -> void: objective_track_requested.emit(id),
				not tracked)
	# Abandon initiation (Second Bowl only, once per quest however
	# many of its objectives are listed). Two taps: arm, then
	# confirm -- a stray tap in a pocket must not drop the quest.
	# Main-quest objectives never get this button.
	var abandon_seen: Dictionary = {}
	for objective_v: Variant in objectives:
		if typeof(objective_v) != TYPE_DICTIONARY:
			continue
		var quest_id := abandonable_quest_id(objective_v)
		if quest_id == "" or abandon_seen.has(quest_id):
			continue
		abandon_seen[quest_id] = true
		var armed := _abandon_armed == quest_id
		_row_button("Tap again to abandon The Second Bowl" if armed
				else "Abandon quest: The Second Bowl",
			func() -> void: _on_abandon_tapped(quest_id))
		if armed:
			_label("Alba will keep the pot. You can ask her again "
				+ "later -- deliveries already made stay made.")
			_row_button("Keep the quest", func() -> void:
				_abandon_armed = ""
				_rebuild())


func _build_journal() -> void:
	var journal: Dictionary = _data.get("journal", {})
	var scroll := ScrollContainer.new()
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_body.add_child(scroll)
	var label := Label.new()
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	label.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(18, ui_scale, _per_dp()))
	label.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
	label.text = JournalCodex.render_text(journal) \
		if not journal.is_empty() else "Nothing written yet."
	scroll.add_child(label)


func _on_abandon_tapped(quest_id: String) -> void:
	if _abandon_armed != quest_id:
		_abandon_armed = quest_id # first tap arms, second confirms
		_rebuild()
		return
	_abandon_armed = ""
	quest_abandon_requested.emit(quest_id)
	_rebuild()


# ---------------------------------------------------------- pure helpers
## Quest id this objective may abandon, or "" -- Second Bowl only:
## explicit quest_id, or main's obj_sq_west_second_bowl_* objective
## ids. Done objectives and abandonable=false never qualify.
static func abandonable_quest_id(objective: Dictionary) -> String:
	if bool(objective.get("done", false)) \
			or not bool(objective.get("abandonable", true)):
		return ""
	var quest_id := String(objective.get("quest_id", ""))
	if quest_id == SECOND_BOWL_QUEST_ID:
		return quest_id
	if quest_id == "" and String(objective.get("id", "")) \
			.begins_with(SECOND_BOWL_OBJECTIVE_PREFIX):
		return SECOND_BOWL_QUEST_ID
	return ""

## Discovered places only, authored order kept. Undiscovered entries
## (and their names) never reach the screen (PB46 knowledge states).
static func visible_places(places: Array) -> Array:
	var out: Array = []
	for place_v: Variant in places:
		if typeof(place_v) != TYPE_DICTIONARY:
			continue
		var place: Dictionary = place_v
		if bool(place.get("discovered", false)) \
				and String(place.get("id", "")) != "":
			out.append(place)
	return out


static func can_fast_travel(place: Dictionary) -> bool:
	# G5: never in combat/boss room. Main sets travel_blocked from
	# live aggro; main's _on_fast_travel guard is authoritative.
	return bool(place.get("discovered", false)) \
		and bool(place.get("sanctuary", false)) \
		and not bool(place.get("current", false)) \
		and not bool(place.get("travel_blocked", false))


## Map-space 0..1 -> canvas point under zoom/pan.
static func project(pos: Vector2, canvas: Vector2, zoom: float,
		pan: Vector2) -> Vector2:
	var clamped := Vector2(clampf(pos.x, 0.0, 1.0),
		clampf(pos.y, 0.0, 1.0))
	return canvas * 0.5 + (clamped - Vector2(0.5, 0.5)) \
		* canvas * clampf(zoom, ZOOM_MIN, ZOOM_MAX) + pan


static func clamp_pan(pan: Vector2, canvas: Vector2,
		zoom: float) -> Vector2:
	var slack := canvas * (clampf(zoom, ZOOM_MIN, ZOOM_MAX) - 1.0) * 0.5
	return Vector2(clampf(pan.x, -slack.x, slack.x),
		clampf(pan.y, -slack.y, slack.y))


## Objective pin from provider data: canonical objective_pos,
## alias objective_position. Accepts Vector2/Vector2i/[x, y]/
## {x, y} (JSON-shaped providers); missing, malformed, non-finite
## or negative -> Vector2(-1, -1) hidden sentinel, never a crash
## assigning a Variant into the typed pin. Canonical key wins
## when both are present, even if it hides the pin.
static func objective_pos_from(data: Dictionary) -> Vector2:
	var raw: Variant = data.get("objective_pos",
		data.get("objective_position", null))
	var pos := Vector2(-1.0, -1.0)
	if raw is Vector2:
		pos = raw
	elif raw is Vector2i:
		pos = Vector2(raw)
	elif raw is Array and (raw as Array).size() >= 2 \
			and _is_number(raw[0]) and _is_number(raw[1]):
		pos = Vector2(float(raw[0]), float(raw[1]))
	elif raw is Dictionary and _is_number(raw.get("x")) \
			and _is_number(raw.get("y")):
		pos = Vector2(float(raw["x"]), float(raw["y"]))
	if not (is_finite(pos.x) and is_finite(pos.y)) \
			or pos.x < 0.0 or pos.y < 0.0:
		return Vector2(-1.0, -1.0)
	return Vector2(clampf(pos.x, 0.0, 1.0), clampf(pos.y, 0.0, 1.0))


static func _is_number(value: Variant) -> bool:
	return typeof(value) == TYPE_INT or typeof(value) == TYPE_FLOAT


## Compass words for Direction marker mode; empty when Off/arrived.
static func objective_direction_text(from_pos: Vector2,
		to_pos: Vector2, marker_mode: String) -> String:
	if marker_mode == "Off":
		return ""
	var delta := to_pos - from_pos
	if delta.length() < 0.02:
		return "Objective: here."
	var words := ["east", "south-east", "south", "south-west",
		"west", "north-west", "north", "north-east"]
	var index := int(round(atan2(delta.y, delta.x) / (PI / 4.0)))
	return "Objective: " + words[((index % 8) + 8) % 8] + "."
