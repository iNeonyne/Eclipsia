class_name DialogueBox
extends CanvasLayer
## Chapter 1 dialogue UI: text only, no voice. Data lives in res://data/
## (dialogue_ch1_main.json + dialogue_sq_west_second_bowl.json, candidate
## Cycle 6 writer text, play_window ch1). This node only displays lines
## and reports advance/choice/skip; flags and quest state stay with the
## integrator (connect dialogue_finished / choice_made and apply them).
##
## Use: var dlg := DialogueBox.new(); add_child(dlg)
##      dlg.start_sequence("ch1_wake")   # or "sq_second_bowl_offer" etc.
##      dlg.start_line("dlg_sq_west_second_bowl_prog_01a")  # single line
## Advance: tap/click the box, Enter/Space (ui_accept) or the interact
## action. First advance completes the typewriter reveal, second moves on.
## Skip button (>=64dp) ends the sequence at once. Choice options are
## >=64dp buttons; flavour only, fixed story, no branching outcome.
##
## Portrait slot: left of the text, shown only when a portrait resolves
## (stage directions and choices hide it; no placeholder box). Lookup
## order per line (speaker + expression/portrait/emotion field, default
## "neutral"): res://data/portraits.json if present
## ({"elyra": {"neutral": "res://...", "smile": "..."}} or
## {"portraits": {...}} or {"elyra": "res://..."}), else
## res://assets/ui/<speaker>_portrait_<expression>.png, else that
## speaker's _neutral file. Elyra's neutral/smile/determined/hurt files
## exist today; other speakers resolve once their art lands. Panel sits
## inside the display safe area and re-lays-out on resize. The
## typewriter _process runs only while a line is still revealing.
## Surfaces are navy/gold UI-kit textures via UiKit (candidate kit,
## independent QC pending): parchment dialogue panel with dark ink
## text, navy nameplate, kit buttons; no plain flat plate.

signal dialogue_started(sequence_id: String)
signal line_shown(line_id: String, speaker: String)
signal choice_made(choice_id: String, option_id: String, sets: Dictionary)
signal dialogue_finished(sequence_id: String, skipped: bool)

const MAIN_PATH := "res://data/dialogue_ch1_main.json"
const SIDE_PATH := "res://data/dialogue_sq_west_second_bowl.json"
const PORTRAITS_PATH := "res://data/portraits.json"
const END := "__end__"
const CHARS_PER_SECOND := 55.0
## Speaking ledger 2/2, full: cast + Millow Repairer + ford Trader
## (unnamed, quest-scene only). Any other speaker id fails validation.
const SPEAKER_NAMES := {
	"elyra": "Elyra", "nia": "Nia", "maren": "Maren Holt",
	"alba": "Sister Alba", "repairer": "Millow Repairer",
	"trader": "Ford Trader", "stage": "",
}
## Conditional bundles (mutually exclusive lines): start_line only,
## never start_sequence — playing one whole speaks every variant.
const CONDITIONAL_SEQUENCES: Array[String] = [
	"sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept",
]

var pause_game := true ## Freeze gameplay while talking (restores prior state).
var allow_skip := true

var _sequences: Dictionary = {} ## id -> {id, trigger, lines:[...]}
var _lines_by_id: Dictionary = {} ## line id -> line dict (all sequences)
var _side: Dictionary = {} ## objectives/barks/journal/reward/state_schema
var load_errors: Array[String] = []

var _active := false
var _sequence_id := ""
var _lines: Array = []
var _index_by_id: Dictionary = {}
var _current: Dictionary = {}
var _revealed := 0.0
var _was_paused := false

var _panel: PanelContainer
var _portrait_frame: PanelContainer
var _portrait: TextureRect
var _portraits: Dictionary = {} ## portraits.json contents (may be empty)
var _portrait_cache: Dictionary = {} ## path -> Texture2D
var _speaker_label: Label
var _text_label: Label
var _hint_label: Label
var _skip_button: Button
var _choice_box: VBoxContainer


func _ready() -> void:
	layer = 30
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_process(false) # typewriter enables it only while revealing
	load_data()
	if _panel == null:
		_build_ui()
	_panel.visible = _active
	get_viewport().size_changed.connect(_layout_panel)
	_layout_panel()


# ------------------------------------------------------------------ data

func load_data() -> bool:
	_sequences.clear()
	_lines_by_id.clear()
	load_errors.clear()
	var ok := _load_file(MAIN_PATH, false)
	ok = _load_file(SIDE_PATH, true) and ok
	_load_portraits()
	return ok


## Optional portrait map; absence is normal (file fallback below), a
## malformed file is a load_error so it cannot silently hide portraits.
func _load_portraits() -> void:
	_portraits.clear()
	if not FileAccess.file_exists(PORTRAITS_PATH):
		return
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(PORTRAITS_PATH)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + PORTRAITS_PATH)
		return
	var doc: Dictionary = json.data
	_portraits = doc.get("portraits", doc)


## Resolve a portrait path for QA/integrator; "" when none exists.
func portrait_path_for(speaker: String, expression: String = "neutral") -> String:
	if speaker == "" or speaker == "stage":
		return ""
	var expr := expression.strip_edges().to_lower()
	if expr == "":
		expr = "neutral"
	var entry: Variant = _portraits.get(speaker, null)
	if typeof(entry) == TYPE_STRING and String(entry) != "":
		return _normalise_path(String(entry))
	if typeof(entry) == TYPE_DICTIONARY:
		var mapped: Dictionary = entry
		# Manifest schema (data/portraits.json): expressions{expr:path}
		# + default{path:...}; flat {expr:path} also accepted.
		var expressions: Variant = mapped.get("expressions", {})
		if typeof(expressions) == TYPE_DICTIONARY:
			for key: String in [expr, "neutral"]:
				if String((expressions as Dictionary).get(key, "")) != "":
					return _normalise_path(String(expressions[key]))
		var default_entry: Variant = mapped.get("default", "")
		if typeof(default_entry) == TYPE_DICTIONARY \
				and String((default_entry as Dictionary).get("path", "")) != "":
			return _normalise_path(String(default_entry["path"]))
		for key: String in [expr, "neutral", "default"]:
			if typeof(mapped.get(key, "")) == TYPE_STRING \
					and String(mapped.get(key, "")) != "":
				return _normalise_path(String(mapped[key]))
	for candidate: String in [
			"res://assets/ui/portraits/portrait_%s.png" % speaker,
			"res://assets/ui/ui_portrait_%s.png" % speaker,
			"res://assets/ui/portrait_%s.png" % speaker,
			"res://assets/ui/%s_portrait_%s.png" % [speaker, expr],
			"res://assets/ui/%s_portrait_neutral.png" % speaker]:
		if ResourceLoader.exists(candidate):
			return candidate
	return ""


func _normalise_path(path: String) -> String:
	return path if path.begins_with("res://") else "res://" + path.lstrip("/")


func _apply_portrait(line: Dictionary) -> void:
	if _portrait_frame == null:
		return
	var speaker := String(line.get("speaker", "stage"))
	var expression := String(line.get("expression",
		line.get("portrait", line.get("emotion", "neutral"))))
	var path := portrait_path_for(speaker, expression)
	if path == "" or not ResourceLoader.exists(path):
		_portrait_frame.visible = false
		_portrait.texture = null
		return
	if not _portrait_cache.has(path):
		_portrait_cache[path] = load(path) as Texture2D
	_portrait.texture = _portrait_cache[path]
	_portrait_frame.visible = _portrait.texture != null


func _load_file(path: String, is_side: bool) -> bool:
	if not FileAccess.file_exists(path):
		load_errors.append("missing " + path)
		return false
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + path)
		return false
	var doc: Dictionary = json.data
	if is_side:
		_side = doc
	for seq_v: Variant in doc.get("sequences", []):
		var seq: Dictionary = seq_v
		var seq_id := String(seq.get("id", ""))
		if seq_id == "" or _sequences.has(seq_id):
			load_errors.append("duplicate/empty sequence id: " + seq_id)
		_sequences[seq_id] = seq
		for line_v: Variant in seq.get("lines", []):
			var line: Dictionary = line_v
			_lines_by_id[String(line.get("id", ""))] = line
	return true


func sequence_ids() -> Array:
	var ids := _sequences.keys()
	ids.sort()
	return ids


func get_sequence(sequence_id: String) -> Dictionary:
	return _sequences.get(sequence_id, {})


func get_line(line_id: String) -> Dictionary:
	return _lines_by_id.get(line_id, {})


## Side-quest extras for the integrator/HUD: objectives, barks, journal,
## reward, opens_after_flags, state_schema (all play_window ch1).
func side_quest_data() -> Dictionary:
	return _side


## Structural validation, no UI needed. Returns {ok, failures, counts}.
func validate_data() -> Dictionary:
	var failures: Array[String] = []
	if _sequences.is_empty():
		load_data()
	for e: String in load_errors:
		failures.append(e)
	var line_count := 0
	var seen: Dictionary = {}
	for seq_id: String in _sequences:
		var seq: Dictionary = _sequences[seq_id]
		var ids: Dictionary = {}
		for line_v: Variant in seq.get("lines", []):
			ids[String((line_v as Dictionary).get("id", ""))] = true
		for line_v: Variant in seq.get("lines", []):
			var line: Dictionary = line_v
			var lid := String(line.get("id", ""))
			if lid == "" or seen.has(lid):
				failures.append("duplicate/empty line id: " + lid)
			seen[lid] = true
			if String(line.get("type", "")) == "choice":
				var opts: Array = line.get("options", [])
				if opts.is_empty():
					failures.append("choice with no options: " + lid)
				for opt_v: Variant in opts:
					var opt: Dictionary = opt_v
					line_count += 1
					if not SPEAKER_NAMES.has(String(opt.get("speaker", ""))):
						failures.append("speaker outside ledger 2/2: " + String(opt.get("id", "")))
					if not ids.has(String(opt.get("next", ""))):
						failures.append("choice target missing: " + String(opt.get("id", "")))
				continue
			line_count += 1
			if not SPEAKER_NAMES.has(String(line.get("speaker", ""))):
				failures.append("speaker outside ledger 2/2: " + lid)
			if String(line.get("text", "")).strip_edges() == "":
				failures.append("empty text: " + lid)
			var nxt := String(line.get("next", ""))
			if nxt != "" and nxt != END and not ids.has(nxt):
				failures.append("next target missing: " + lid)
	# Barks/journal are player text too: same speaking ledger 2/2
	# (Tomas/Vey silent in Ch.1), same non-empty rule.
	for key: String in ["barks", "journal"]:
		for item_v: Variant in _side.get(key, []):
			var item: Dictionary = item_v
			if not SPEAKER_NAMES.has(String(item.get("speaker", ""))):
				failures.append("speaker outside ledger 2/2: "
					+ String(item.get("id", "")))
			if String(item.get("text", "")).strip_edges() == "":
				failures.append("empty text: " + String(item.get("id", "")))
	# Second Bowl reward is codex + shared-table only: no gear/XP.
	for item_v: Variant in _side.get("reward", []):
		var kind := String((item_v as Dictionary).get("kind", "")).to_lower()
		if not (kind.begins_with("codex") or kind.contains("world")):
			failures.append("reward outside codex/shared-table: "
				+ String((item_v as Dictionary).get("id", "")))
	return {"ok": failures.is_empty(), "failures": failures,
		"counts": {"sequences": _sequences.size(), "lines": line_count},
		"portraits": {"elyra_neutral": portrait_path_for("elyra"),
			"map_loaded": not _portraits.is_empty()}}


# -------------------------------------------------------------- playback

func is_active() -> bool:
	return _active


func current_line_id() -> String:
	return String(_current.get("id", ""))


func start_sequence(sequence_id: String, start_line_id: String = "") -> bool:
	if sequence_id in CONDITIONAL_SEQUENCES:
		push_warning("DialogueBox: conditional bundle is start_line only: "
			+ sequence_id)
		return false
	var seq := get_sequence(sequence_id)
	if seq.is_empty():
		push_warning("DialogueBox: unknown sequence " + sequence_id)
		return false
	return _start(seq.get("lines", []), sequence_id, start_line_id)


## Play one addressable line (progress talks, barks, journal lines...).
func start_line(line_id: String) -> bool:
	var line := get_line(line_id)
	if line.is_empty():
		for key: String in ["barks", "journal"]:
			for item_v: Variant in _side.get(key, []):
				if String((item_v as Dictionary).get("id", "")) == line_id:
					line = item_v
	if line.is_empty():
		push_warning("DialogueBox: unknown line " + line_id)
		return false
	var single := line.duplicate()
	single["next"] = END
	return _start([single], line_id, "")


func _start(lines: Array, sequence_id: String, start_line_id: String) -> bool:
	# Never overwrite a live sequence: its dialogue_finished (meal
	# flag, delivery, reward) would never fire and the beat soft-locks.
	if _active:
		push_warning("DialogueBox: already active, refusing " + sequence_id)
		return false
	if _panel == null: # start_* called before _ready
		load_data()
		_build_ui()
	if lines.is_empty():
		return false
	if _sequences.is_empty():
		load_data()
	_lines = lines
	_sequence_id = sequence_id
	_index_by_id.clear()
	for i: int in _lines.size():
		_index_by_id[String((_lines[i] as Dictionary).get("id", ""))] = i
	var start := 0
	if start_line_id != "" and _index_by_id.has(start_line_id):
		start = int(_index_by_id[start_line_id])
	_active = true
	_panel.visible = true
	if pause_game and get_tree() != null:
		_was_paused = get_tree().paused
		get_tree().paused = true
	dialogue_started.emit(sequence_id)
	_show(_lines[start])
	return true


func advance() -> void:
	if not _active or String(_current.get("type", "")) == "choice":
		return
	var full := String(_current.get("text", ""))
	if _revealed < float(full.length()):
		_revealed = float(full.length())
		_text_label.visible_characters = -1
		set_process(false)
		return
	_go_next(String(_current.get("next", "")))


func skip() -> void:
	if _active and allow_skip:
		_finish(true)


func _go_next(next_id: String) -> void:
	if next_id == END:
		_finish(false)
		return
	if next_id != "" and _index_by_id.has(next_id):
		_show(_lines[int(_index_by_id[next_id])])
		return
	var idx := int(_index_by_id.get(current_line_id(), -1)) + 1
	if idx < 0 or idx >= _lines.size():
		_finish(false)
	else:
		_show(_lines[idx])


func _show(line: Dictionary) -> void:
	_current = line
	_clear_choices()
	if String(line.get("type", "")) == "choice":
		set_process(false)
		_portrait_frame.visible = false
		_speaker_label.text = ""
		_text_label.text = ""
		_text_label.visible_characters = -1
		_hint_label.text = ""
		for opt_v: Variant in line.get("options", []):
			var opt: Dictionary = opt_v
			var btn := Button.new()
			btn.text = String(opt.get("text", ""))
			btn.custom_minimum_size = Vector2(0.0, _dp_units(64.0))
			btn.add_theme_font_size_override("font_size", 24)
			UiKit.style_button(btn)
			btn.pressed.connect(_on_choice.bind(line, opt))
			_choice_box.add_child(btn)
			if _choice_box.get_child_count() == 1:
				var first := btn
				(func() -> void:
					if first.is_inside_tree():
						first.grab_focus()).call_deferred()
		_layout_panel() # panel grows so choices never overflow it
		line_shown.emit(current_line_id(), "choice")
		return
	var speaker := String(line.get("speaker", "stage"))
	_apply_portrait(line)
	_speaker_label.text = String(SPEAKER_NAMES.get(speaker, speaker))
	_speaker_label.visible = _speaker_label.text != ""
	_layout_panel()
	_text_label.text = String(line.get("text", ""))
	# Stage directions read as narration: dimmer ink on parchment.
	_text_label.add_theme_color_override("font_color",
		UiKit.INK_MUTED if speaker == "stage" else UiKit.INK)
	_revealed = 0.0
	_text_label.visible_characters = 0
	set_process(true)
	_hint_label.text = "Tap / Enter  ▸"
	line_shown.emit(current_line_id(), speaker)


func _on_choice(choice: Dictionary, option: Dictionary) -> void:
	if not _active or String(_current.get("id", "")) != String(choice.get("id", "")):
		return
	choice_made.emit(String(choice.get("id", "")), String(option.get("id", "")),
		option.get("sets", {}))
	_go_next(String(option.get("next", "")))


func _finish(skipped: bool) -> void:
	set_process(false)
	_active = false
	_panel.visible = false
	_current = {}
	if pause_game and get_tree() != null:
		get_tree().paused = _was_paused
	dialogue_finished.emit(_sequence_id, skipped)


func _process(delta: float) -> void:
	if not _active or String(_current.get("type", "")) == "choice":
		return
	var full := String(_current.get("text", ""))
	if _revealed < float(full.length()):
		_revealed = minf(_revealed + CHARS_PER_SECOND * delta, float(full.length()))
		_text_label.visible_characters = int(_revealed)
		if _revealed >= float(full.length()):
			set_process(false)


func _unhandled_input(event: InputEvent) -> void:
	if not _active:
		return
	if event.is_action_pressed("ui_accept") or event.is_action_pressed("interact"):
		advance()
		get_viewport().set_input_as_handled()
	elif event is InputEventScreenTouch and (event as InputEventScreenTouch).pressed:
		# Taps on Skip/choice buttons are handled by those buttons first
		# (GUI input runs before unhandled); a tap reaching here advances.
		advance()
		get_viewport().set_input_as_handled()


# -------------------------------------------------------------------- UI

func _build_ui() -> void:
	_panel = PanelContainer.new()
	_panel.set_anchors_preset(Control.PRESET_BOTTOM_WIDE)
	_panel.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"dialogue", 28.0))
	add_child(_panel)

	var hbox := HBoxContainer.new()
	hbox.add_theme_constant_override("separation", 16)
	_panel.add_child(hbox)

	_portrait_frame = PanelContainer.new()
	_portrait_frame.add_theme_stylebox_override("panel",
		UiKit.panel_style(&"portrait", 8.0))
	_portrait_frame.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_portrait_frame.visible = false
	hbox.add_child(_portrait_frame)
	_portrait = TextureRect.new()
	_portrait.custom_minimum_size = Vector2(132.0, 132.0)
	_portrait.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_portrait.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_portrait.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_portrait_frame.add_child(_portrait)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 6)
	vbox.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	hbox.add_child(vbox)

	var top := HBoxContainer.new()
	vbox.add_child(top)
	_speaker_label = _make_label(24, UiKit.GOLD)
	UiKit.style_nameplate(_speaker_label)
	_speaker_label.custom_minimum_size = Vector2(220.0, 44.0)
	_speaker_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	top.add_child(_speaker_label)
	var spacer := Control.new()
	spacer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	spacer.mouse_filter = Control.MOUSE_FILTER_IGNORE
	top.add_child(spacer)
	_skip_button = Button.new()
	_skip_button.text = "Skip ▸▸"
	_skip_button.custom_minimum_size = Vector2(_dp_units(120.0), _dp_units(64.0))
	_skip_button.add_theme_font_size_override("font_size", 22)
	UiKit.style_button(_skip_button, "secondary")
	_skip_button.pressed.connect(skip)
	top.add_child(_skip_button)

	_text_label = _make_label(27, UiKit.INK)
	_text_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_text_label.size_flags_vertical = Control.SIZE_EXPAND_FILL
	vbox.add_child(_text_label)

	_choice_box = VBoxContainer.new()
	_choice_box.add_theme_constant_override("separation", 8)
	vbox.add_child(_choice_box)

	_hint_label = _make_label(18, UiKit.INK_MUTED)
	_hint_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	vbox.add_child(_hint_label)
	if is_inside_tree():
		_layout_panel()


func _make_label(font_size: int, color: Color) -> Label:
	var label := Label.new()
	label.add_theme_font_size_override("font_size", font_size)
	label.add_theme_color_override("font_color", color)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return label


func _clear_choices() -> void:
	# Remove now, not queue_free alone: a stale button still in the tree
	# could be re-pressed by a rapid second tap and re-fire the choice.
	for child: Node in _choice_box.get_children():
		_choice_box.remove_child(child)
		child.queue_free()


## Panel inside the display safe area (notch/punch-hole/home-bar
## insets), recomputed on resize; touch-target minimums refreshed too
## so a DPI/scale change cannot shrink Skip/choices below 64dp.
func _layout_panel() -> void:
	if _panel == null or not is_inside_tree():
		return
	var view := get_viewport().get_visible_rect().size
	var safe := _safe_rect_units(view,
		Vector2(DisplayServer.window_get_size()),
		DisplayServer.get_display_safe_area())
	var margin_x := minf(48.0, safe.size.x * 0.04)
	_panel.offset_left = safe.position.x + margin_x
	_panel.offset_right = -(view.x - (safe.position.x + safe.size.x) + margin_x)
	_panel.offset_bottom = -(view.y - (safe.position.y + safe.size.y) + 36.0)
	_panel.offset_top = _panel.offset_bottom - panel_height(
		_choice_box.get_child_count() if _choice_box != null else 0,
		_dp_units(64.0), safe.size.y - 72.0)
	if _skip_button != null:
		_skip_button.custom_minimum_size = Vector2(_dp_units(120.0), _dp_units(64.0))
	if _choice_box != null:
		for child: Node in _choice_box.get_children():
			(child as Button).custom_minimum_size.y = _dp_units(64.0)


## Panel height for a choice count. Pure/static for Autowork: base
## line height, or top row + every >=64dp choice + hint + content
## margins, clamped to the safe height so choices never overflow
## the panel or the screen.
static func panel_height(choices: int, choice_h: float,
		max_h: float) -> float:
	var needed := 220.0
	if choices > 0:
		needed = 28.0 * 2.0 + maxf(choice_h, 44.0) + 6.0 \
			+ float(choices) * choice_h \
			+ float(maxi(choices - 1, 0)) * 8.0 + 6.0 + 26.0
	return clampf(needed, 160.0, maxf(max_h, 160.0))


static func _safe_rect_units(view: Vector2, window_px: Vector2,
		safe_px: Rect2i) -> Rect2:
	var full := Rect2(Vector2.ZERO, view)
	if safe_px.size.x <= 0 or safe_px.size.y <= 0 \
			or window_px.x < 200.0 or window_px.y < 200.0:
		return full
	var scale := Vector2(view.x / window_px.x, view.y / window_px.y)
	var rect := Rect2(Vector2(safe_px.position) * scale,
		Vector2(safe_px.size) * scale).intersection(full)
	return rect if rect.size.x > 100.0 and rect.size.y > 100.0 else full


## Viewport units for a dp length (>=64dp touch targets on any phone).
## Keep in sync with TouchControls.dp_units.
func _dp_units(dp: float) -> float:
	var dpi := float(DisplayServer.screen_get_dpi())
	if dpi <= 0.0:
		dpi = 160.0
	var window_px := Vector2(DisplayServer.window_get_size())
	var view := get_viewport().get_visible_rect().size if is_inside_tree() else Vector2(1280.0, 720.0)
	var scale := window_px.y / maxf(view.y, 1.0) if window_px.y >= 200.0 else 1.0
	return dp * (dpi / 160.0) / maxf(scale, 0.01)
