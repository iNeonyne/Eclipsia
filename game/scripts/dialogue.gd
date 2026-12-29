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
## Surfaces are ink/gold UI-kit textures via UiKit (D14; candidate
## kit, independent QC pending): parchment dialogue panel with dark
## ink text, ink nameplate, kit buttons; no plain flat plate.

signal dialogue_started(sequence_id: String)
signal line_shown(line_id: String, speaker: String)
signal choice_made(choice_id: String, option_id: String, sets: Dictionary)
signal dialogue_finished(sequence_id: String, skipped: bool)

## Loader is index-driven (Playbook 66): data/dialogue_index.json
## files[] lists the dialogue documents, so a new chapter file wires
## in by editing data, not code. MAIN/SIDE are only the legacy
## fallback when no index ships; a present-but-malformed index fails
## closed (load_errors) instead of silently loading stale paths.
const INDEX_PATH := "res://data/dialogue_index.json"
const DATA_DIR := "res://data/"
const MAIN_PATH := "res://data/dialogue_ch1_main.json"
const SIDE_PATH := "res://data/dialogue_sq_west_second_bowl.json"
const PORTRAITS_PATH := "res://data/portraits.json"
const VOICE_PATH := "res://data/dialogue/voice_knowledge_ch1.json"
const END := "__end__"
const BASE_CHARS_PER_SECOND := 55.0 ## reveal rate at text_speed 1.0
const TEXT_SPEED_MIN := 0.5
const TEXT_SPEED_MAX := 2.0
## Speaking ledger 2/2, full: cast + Millow Repairer + ford Trader
## (unnamed, quest-scene only). Any other speaker id fails validation.
const SPEAKER_NAMES := {
	"elyra": "Elyra", "nia": "Nia", "maren": "Maren Holt",
	"alba": "Sister Alba", "repairer": "Millow Repairer",
	"trader": "Ford Trader", "stage": "",
}
## Conditional bundles (mutually exclusive lines): start_line only,
## never start_sequence — playing one whole speaks every variant.
## Legacy ids; new bundles declare conditional:true and/or multiple
## start_lines in dialogue data and are refused data-driven via
## is_conditional_sequence() (cycle2 Lane C), no guard edit needed.
const CONDITIONAL_SEQUENCES: Array[String] = [
	"sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept",
]

var pause_game := true ## Freeze gameplay while talking (restores prior state).
## Player text-speed setting (pause panel 0.5..2.0, persisted in
## settings.cfg). Variable, not a const, so the setting actually
## changes the typewriter; main_3d probes set_text_speed() first,
## then this property -- both land here. Clamped, applies to the
## line currently revealing (next _process tick), never resets it.
var text_speed := 1.0:
	set(value):
		text_speed = clampf(value, TEXT_SPEED_MIN, TEXT_SPEED_MAX)
		chars_per_second = BASE_CHARS_PER_SECOND * text_speed
## Effective reveal rate; derived from text_speed, read by _process
## and tests. Setting it directly is overridden by text_speed.
var chars_per_second := BASE_CHARS_PER_SECOND


func set_text_speed(value: float) -> void:
	text_speed = value

var allow_skip := true
## Trigger-contract skip policy is allowed_after_first_viewing for
## main-chain beats. Opt-in guard: integrator enables it and feeds
## the save's seen_dialogue via set_seen_sequences(); sequences
## finished in this session are recorded automatically. Default
## off preserves capture/autotest skip behaviour.
var first_viewing_skip_guard := false
## 0 = live density (cycle20 seam, like the cycle16 screens):
## headless tests/captures simulate POCO density, which
## DisplayServer does not report under Xvfb.
var per_dp_override := 0.0
var _seen_sequences: Dictionary = {} ## sequence/line id -> true

var _sequences: Dictionary = {} ## id -> {id, trigger, lines:[...]}
var _lines_by_id: Dictionary = {} ## line id -> line dict (all sequences)
var _line_sequence: Dictionary = {} ## line id -> owning sequence id
var _side: Dictionary = {} ## objectives/barks/journal/reward/state_schema
var _index: Dictionary = {} ## dialogue_index.json contents (may be empty)
var loaded_paths: Array[String] = [] ## dialogue docs actually loaded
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
	# Idempotent: tests drive _ready() manually after add_child
	# (in-tree full suite double-connected size_changed x5).
	var vp := get_viewport()
	if vp != null and not vp.size_changed.is_connected(_layout_panel):
		vp.size_changed.connect(_layout_panel)
	_layout_panel()


# ------------------------------------------------------------------ data

func load_data() -> bool:
	_sequences.clear()
	_lines_by_id.clear()
	_line_sequence.clear()
	_side = {}
	_index = {}
	loaded_paths.clear()
	load_errors.clear()
	var paths := _index_paths()
	var ok := not paths.is_empty()
	for path: String in paths:
		ok = _load_file(path) and ok
	_load_portraits()
	return ok and load_errors.is_empty()


## Dialogue document paths from the index; legacy pair only when the
## index file itself is absent. Entries may be res:// paths or names
## relative to res://data/. Anything else is a load_error.
func _index_paths() -> Array[String]:
	if not FileAccess.file_exists(INDEX_PATH):
		return [MAIN_PATH, SIDE_PATH]
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(INDEX_PATH)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + INDEX_PATH)
		return []
	_index = json.data
	var paths: Array[String] = []
	for entry_v: Variant in _index.get("files", []):
		var entry := String(entry_v).strip_edges()
		if entry == "" or entry.contains(".."):
			load_errors.append("bad dialogue index entry: " + entry)
			continue
		var path := entry if entry.begins_with("res://") else DATA_DIR + entry
		if paths.has(path):
			load_errors.append("duplicate dialogue index entry: " + path)
			continue
		paths.append(path)
	if paths.is_empty():
		load_errors.append("dialogue index lists no files: " + INDEX_PATH)
	return paths


## Support-file path from the index (triggers/voice_knowledge/...),
## falling back to the caller's known path when unlisted.
func support_path(key: String, fallback: String) -> String:
	var support: Variant = _index.get("support_files", {})
	if typeof(support) == TYPE_DICTIONARY:
		var entry := String((support as Dictionary).get(key, "")).strip_edges()
		if entry != "" and not entry.contains(".."):
			return entry if entry.begins_with("res://") else DATA_DIR + entry
	return fallback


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
	speaker = speaker.strip_edges().to_lower()
	if speaker == "" or speaker == "stage":
		return ""
	var expr := expression.strip_edges().to_lower()
	if expr == "":
		expr = "neutral"
	# Manifest first (expression -> neutral -> default), but only
	# paths that exist: a stale manifest entry must fall through
	# to the file candidates, never hide the portrait (cycle2).
	var entry: Variant = _portraits.get(speaker, null)
	var manifest_paths: Array[String] = []
	if typeof(entry) == TYPE_STRING and String(entry) != "":
		manifest_paths.append(String(entry))
	elif typeof(entry) == TYPE_DICTIONARY:
		var mapped: Dictionary = entry
		# Manifest schema (data/portraits.json): expressions{expr:path}
		# + default{path:...}; flat {expr:path} also accepted.
		var expressions: Variant = mapped.get("expressions", {})
		if typeof(expressions) == TYPE_DICTIONARY:
			for key: String in [expr, "neutral"]:
				if String((expressions as Dictionary).get(key, "")) != "":
					manifest_paths.append(String(expressions[key]))
		var default_entry: Variant = mapped.get("default", "")
		if typeof(default_entry) == TYPE_DICTIONARY \
				and String((default_entry as Dictionary).get("path", "")) != "":
			manifest_paths.append(String(default_entry["path"]))
		for key: String in [expr, "neutral", "default"]:
			if typeof(mapped.get(key, "")) == TYPE_STRING \
					and String(mapped.get(key, "")) != "":
				manifest_paths.append(String(mapped[key]))
	for raw: String in manifest_paths:
		var path := _normalise_path(raw)
		if ResourceLoader.exists(path):
			return path
	# File fallback: expression-specific BEFORE the generic file,
	# else a future portrait_<speaker>_<expr>.png would never win
	# over portrait_<speaker>.png (cycle2 hook verification). The
	# legacy <speaker>_portrait_<expr>.png naming is deliberately
	# absent: those elyra_portrait_* icons are quarantined in
	# data/portraits.json and must not be wired in as expressions.
	for candidate: String in [
			"res://assets/ui/portraits/portrait_%s_%s.png" % [speaker, expr],
			"res://assets/ui/portraits/portrait_%s_neutral.png" % speaker,
			"res://assets/ui/portraits/portrait_%s.png" % speaker,
			"res://assets/ui/ui_portrait_%s.png" % speaker,
			"res://assets/ui/portrait_%s.png" % speaker]:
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


func _load_file(path: String) -> bool:
	if not FileAccess.file_exists(path):
		load_errors.append("missing " + path)
		return false
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		load_errors.append("unparseable " + path)
		return false
	var doc: Dictionary = json.data
	loaded_paths.append(path)
	# Side-quest extras are recognised by content, not filename, so
	# index order/renames cannot silently drop objectives/barks.
	if doc.has("quest_id") or doc.has("barks") or doc.has("objectives"):
		_side = doc
	var ok := true
	for seq_v: Variant in doc.get("sequences", []):
		if typeof(seq_v) != TYPE_DICTIONARY:
			load_errors.append("non-object sequence in " + path)
			ok = false
			continue
		var seq: Dictionary = seq_v
		var seq_id := String(seq.get("id", ""))
		if seq_id == "" or _sequences.has(seq_id):
			load_errors.append("duplicate/empty sequence id: " + seq_id)
			ok = false
			continue # never overwrite the first definition
		_sequences[seq_id] = seq
		for line_v: Variant in seq.get("lines", []):
			if typeof(line_v) != TYPE_DICTIONARY:
				load_errors.append("non-object line in " + seq_id)
				ok = false
				continue
			var line: Dictionary = line_v
			var line_id := String(line.get("id", ""))
			if line_id == "" or _lines_by_id.has(line_id):
				load_errors.append("duplicate/empty line id: " + line_id)
				ok = false
				continue
			_lines_by_id[line_id] = line
			_line_sequence[line_id] = seq_id
	return ok


func sequence_ids() -> Array:
	var ids := _sequences.keys()
	ids.sort()
	return ids


func get_sequence(sequence_id: String) -> Dictionary:
	return _sequences.get(sequence_id, {})


func get_line(line_id: String) -> Dictionary:
	return _lines_by_id.get(line_id, {})


## Conditional bundle? Legacy const, declared conditional:true, or
## multiple declared start_lines (mutually exclusive entries).
func is_conditional_sequence(sequence_id: String) -> bool:
	if sequence_id in CONDITIONAL_SEQUENCES:
		return true
	var seq := get_sequence(sequence_id)
	if seq.is_empty():
		return false
	return bool(seq.get("conditional", false)) \
		or (seq.get("start_lines", []) as Array).size() > 1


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
					if String(opt.get("text", "")).strip_edges() == "":
						failures.append("empty choice text: " + String(opt.get("id", "")))
					var opt_next := String(opt.get("next", ""))
					if opt_next != END and not ids.has(opt_next):
						failures.append("choice target missing: " + String(opt.get("id", "")))
					# Choice sets grammar: quest_state/objective_index
					# (Second Bowl) or boolean flag_* declared in the
					# trigger contract (checked cross-file by the
					# registry validator). Anything else is drift the
					# runner would refuse at play time.
					var opt_sets: Dictionary = opt.get("sets", {}) \
						if typeof(opt.get("sets", {})) == TYPE_DICTIONARY \
						else {}
					if typeof(opt.get("sets", {})) != TYPE_DICTIONARY:
						failures.append("choice sets not an object: "
							+ String(opt.get("id", "")))
					for set_key: String in opt_sets:
						if set_key in ["quest_state", "objective_index"]:
							continue
						if not set_key.begins_with("flag_") \
								or typeof(opt_sets[set_key]) != TYPE_BOOL:
							failures.append("choice set outside grammar: "
								+ set_key + " in "
								+ String(opt.get("id", "")))
				# Fake-choice lint: multi-option choices must differ
				# in target or sets, unless waived as an authored
				# perform-beat (naming). Identical options promise a
				# branch that does not exist.
				if opts.size() >= 2 \
						and String(line.get("choice_waiver", "")) == "":
					var signatures: Dictionary = {}
					for opt_v2: Variant in opts:
						var opt2: Dictionary = opt_v2
						signatures[String(opt2.get("next", "")) + "|" \
							+ JSON.stringify(opt2.get("sets", {}))] = true
					if signatures.size() < 2:
						failures.append("fake choice (identical options): "
							+ lid)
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
	# Objective contracts (Playbook 98): closed type list, declared
	# failure/retry, no hidden timers. Missing type = unverifiable.
	for item_v: Variant in _side.get("objectives", []):
		var item: Dictionary = item_v
		if String(item.get("type", "")) not in SecondBowlQuest.OBJECTIVE_TYPES:
			failures.append("objective type outside closed list: "
				+ String(item.get("id", "")))
		if String(item.get("failure", "")) == "" \
				or String(item.get("retry", "")) == "":
			failures.append("objective missing failure/retry: "
				+ String(item.get("id", "")))
	# Second Bowl reward is codex + shared-table only: no gear/XP.
	for item_v: Variant in _side.get("reward", []):
		var kind := String((item_v as Dictionary).get("kind", "")).to_lower()
		if not (kind.begins_with("codex") or kind.contains("world")):
			failures.append("reward outside codex/shared-table: "
				+ String((item_v as Dictionary).get("id", "")))
	# Reachability (Playbook 66 §12): every line must be reachable
	# from its sequence start, or from a declared conditional
	# start_lines entry (selector-played bundles). Orphans and
	# cycles are content that can never / never-stop playing.
	var reachable := 0
	for seq_id: String in _sequences:
		# Conditional bundles must declare their selector entries;
		# declared entries must exist in the sequence.
		var seq_doc: Dictionary = _sequences[seq_id]
		var seq_line_ids: Dictionary = {}
		for line_v2: Variant in seq_doc.get("lines", []):
			seq_line_ids[String((line_v2 as Dictionary).get("id", ""))] = true
		for entry_v: Variant in seq_doc.get("start_lines", []):
			if not seq_line_ids.has(String(entry_v)):
				failures.append("start_lines target missing: "
					+ String(entry_v) + " in " + seq_id)
		if is_conditional_sequence(seq_id) \
				and (seq_doc.get("start_lines", []) as Array).is_empty():
			failures.append("conditional bundle without start_lines: "
				+ seq_id)
		var reached := reachable_line_ids(seq_id)
		reachable += reached.size()
		for line_v: Variant in (_sequences[seq_id] as Dictionary).get("lines", []):
			var lid := String((line_v as Dictionary).get("id", ""))
			if not reached.has(lid):
				failures.append("unreachable line: " + lid + " in " + seq_id)
		if _sequence_has_cycle(seq_id):
			failures.append("dialogue cycle with no exit: " + seq_id)
	# Forbidden-terms lint: the voice/knowledge ledger lists what
	# Ch.1 player text must never say (reveal rationing, Playbook 66).
	for term: String in _forbidden_terms():
		for line_id: String in _lines_by_id:
			var line: Dictionary = _lines_by_id[line_id]
			if String(line.get("text", "")).to_lower().contains(term):
				failures.append("forbidden term '%s' in %s" % [term, line_id])
			for opt_v: Variant in line.get("options", []):
				if String((opt_v as Dictionary).get("text", "")).to_lower().contains(term):
					failures.append("forbidden term '%s' in %s" % [term,
						String((opt_v as Dictionary).get("id", line_id))])
		for key: String in ["barks", "journal", "objectives", "reward"]:
			for item_v: Variant in _side.get(key, []):
				var item: Dictionary = item_v
				if String(item.get("text", "")).to_lower().contains(term):
					failures.append("forbidden term '%s' in %s" % [term,
						String(item.get("id", key))])
		# Quest titles are player text too.
		for key: String in ["title_accept", "title_complete"]:
			if String(_side.get(key, "")).to_lower().contains(term):
				failures.append("forbidden term '%s' in %s" % [term, key])
	return {"ok": failures.is_empty(), "failures": failures,
		"counts": {"sequences": _sequences.size(), "lines": line_count,
			"reachable_lines": reachable},
		"loaded_paths": loaded_paths.duplicate(),
		"portraits": {"elyra_neutral": portrait_path_for("elyra"),
			"map_loaded": not _portraits.is_empty()}}


## Entry line ids for a sequence: declared start_lines for
## conditional bundles, else the first authored line.
func entry_line_ids(sequence_id: String) -> Array[String]:
	var seq := get_sequence(sequence_id)
	var out: Array[String] = []
	for entry_v: Variant in seq.get("start_lines", []):
		out.append(String(entry_v))
	if out.is_empty():
		var lines: Array = seq.get("lines", [])
		if not lines.is_empty():
			out.append(String((lines[0] as Dictionary).get("id", "")))
	return out


## Next line ids a line can flow to (choice options, explicit next,
## or authored fallthrough), mirroring playback _go_next exactly.
func _flow_targets(seq: Dictionary, line: Dictionary) -> Array[String]:
	var out: Array[String] = []
	if String(line.get("type", "")) == "choice":
		for opt_v: Variant in line.get("options", []):
			out.append(String((opt_v as Dictionary).get("next", "")))
		return out
	var nxt := String(line.get("next", ""))
	if nxt != "":
		if nxt != END:
			out.append(nxt)
		return out
	var lines: Array = seq.get("lines", [])
	for i: int in lines.size():
		if String((lines[i] as Dictionary).get("id", "")) == String(line.get("id", "")):
			if i + 1 < lines.size():
				out.append(String((lines[i + 1] as Dictionary).get("id", "")))
			break
	return out


## All line ids reachable from the sequence entries (graph walk,
## no UI). Conditional bundles walk from every start_lines entry.
func reachable_line_ids(sequence_id: String) -> Array[String]:
	var seq := get_sequence(sequence_id)
	var by_id: Dictionary = {}
	for line_v: Variant in seq.get("lines", []):
		by_id[String((line_v as Dictionary).get("id", ""))] = line_v
	var reached: Dictionary = {}
	var stack: Array[String] = entry_line_ids(sequence_id)
	while not stack.is_empty():
		var lid: String = stack.pop_back()
		if reached.has(lid) or not by_id.has(lid):
			continue
		reached[lid] = true
		for target: String in _flow_targets(seq, by_id[lid]):
			stack.append(target)
	var out: Array[String] = []
	for lid: String in reached:
		out.append(lid)
	out.sort()
	return out


func _sequence_has_cycle(sequence_id: String) -> bool:
	var seq := get_sequence(sequence_id)
	var by_id: Dictionary = {}
	for line_v: Variant in seq.get("lines", []):
		by_id[String((line_v as Dictionary).get("id", ""))] = line_v
	var state: Dictionary = {} # id -> 1 visiting, 2 done
	for entry: String in entry_line_ids(sequence_id):
		if _dfs_cycle(seq, by_id, entry, state):
			return true
	return false


func _dfs_cycle(seq: Dictionary, by_id: Dictionary, lid: String,
		state: Dictionary) -> bool:
	if not by_id.has(lid) or int(state.get(lid, 0)) == 2:
		return false
	if int(state.get(lid, 0)) == 1:
		return true
	state[lid] = 1
	for target: String in _flow_targets(seq, by_id[lid]):
		if _dfs_cycle(seq, by_id, target, state):
			return true
	state[lid] = 2
	return false


## Pure headless walk of one sequence (no UI, no signals): follows
## next/fallthrough, taking choice options in the order their ids
## are given (first option when unlisted). Returns
## {ok, reason, visited:[line ids], choices:[option ids]}.
## ok=false on unknown sequence, missing target, or a cycle.
func walk_sequence(sequence_id: String,
		choice_option_ids: Array = []) -> Dictionary:
	var seq := get_sequence(sequence_id)
	if seq.is_empty():
		return {"ok": false, "reason": "unknown_sequence",
			"visited": [], "choices": []}
	var by_id: Dictionary = {}
	for line_v: Variant in seq.get("lines", []):
		by_id[String((line_v as Dictionary).get("id", ""))] = line_v
	var entries := entry_line_ids(sequence_id)
	if entries.is_empty():
		return {"ok": false, "reason": "empty_sequence",
			"visited": [], "choices": []}
	var visited: Array[String] = []
	var taken: Array[String] = []
	var wanted: Array = choice_option_ids.duplicate()
	var current := entries[0]
	while current != "" and current != END:
		if visited.has(current):
			return {"ok": false, "reason": "cycle_at_" + current,
				"visited": visited, "choices": taken}
		if not by_id.has(current):
			return {"ok": false, "reason": "missing_target_" + current,
				"visited": visited, "choices": taken}
		visited.append(current)
		var line: Dictionary = by_id[current]
		if String(line.get("type", "")) == "choice":
			var options: Array = line.get("options", [])
			if options.is_empty():
				return {"ok": false, "reason": "choice_no_options",
					"visited": visited, "choices": taken}
			var picked: Dictionary = options[0]
			if not wanted.is_empty():
				var want := String(wanted.pop_front())
				var found := false
				for opt_v: Variant in options:
					if String((opt_v as Dictionary).get("id", "")) == want:
						picked = opt_v
						found = true
				if not found:
					return {"ok": false, "reason": "unknown_option_" + want,
						"visited": visited, "choices": taken}
			taken.append(String(picked.get("id", "")))
			current = String(picked.get("next", ""))
		else:
			var targets := _flow_targets(seq, line)
			current = targets[0] if not targets.is_empty() else END
	return {"ok": true, "reason": "", "visited": visited, "choices": taken}


func _forbidden_terms() -> Array[String]:
	var out: Array[String] = []
	var path := support_path("voice_knowledge", VOICE_PATH)
	if not FileAccess.file_exists(path):
		return out
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		return out
	for term_v: Variant in (json.data as Dictionary).get(
			"forbidden_in_ch1_player_text", []):
		var term := String(term_v).strip_edges().to_lower()
		if term != "":
			out.append(term)
	return out


# -------------------------------------------------------------- playback

func is_active() -> bool:
	return _active


func current_line_id() -> String:
	return String(_current.get("id", ""))


func start_sequence(sequence_id: String, start_line_id: String = "") -> bool:
	if _sequences.is_empty():
		load_data()
	if is_conditional_sequence(sequence_id):
		push_warning("DialogueBox: conditional bundle is start_line only: "
			+ sequence_id)
		return false
	var seq := get_sequence(sequence_id)
	if seq.is_empty():
		push_warning("DialogueBox: unknown sequence " + sequence_id)
		return false
	return _start(seq.get("lines", []), sequence_id, start_line_id)


## Play one addressable line (progress talks, barks, journal lines...).
## A sequence line follows its authored next chain inside its own
## sequence (e.g. Alba prog_01a -> Elyra reply prog_01b -> end);
## conditional-bundle lines all end at __end__ except such replies,
## so this never plays a whole bundle. Barks/journal are single.
func start_line(line_id: String) -> bool:
	if _sequences.is_empty():
		load_data()
	var line := get_line(line_id)
	if not line.is_empty():
		var seq := get_sequence(String(_line_sequence.get(line_id, "")))
		if not seq.is_empty():
			return _start(seq.get("lines", []), line_id, line_id)
		var single := line.duplicate()
		single["next"] = END
		return _start([single], line_id, "")
	for key: String in ["barks", "journal"]:
		for item_v: Variant in _side.get(key, []):
			if String((item_v as Dictionary).get("id", "")) == line_id:
				var bark := (item_v as Dictionary).duplicate()
				bark["next"] = END
				return _start([bark], line_id, "")
	push_warning("DialogueBox: unknown line " + line_id)
	return false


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
	if start_line_id != "":
		# Fail closed: an unknown start line must never silently
		# replay the whole sequence from its first line.
		if not _index_by_id.has(start_line_id):
			push_warning("DialogueBox: unknown start line "
				+ start_line_id + " in " + sequence_id)
			return false
		start = int(_index_by_id[start_line_id])
	_active = true
	_panel.visible = true
	_refresh_skip_visibility()
	if pause_game and is_inside_tree():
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


## Feed the save's seen_dialogue list (integrator, on load and
## after each finish) so the first-viewing skip guard knows what
## has already been watched in earlier sessions.
func set_seen_sequences(ids: Array) -> void:
	_seen_sequences.clear()
	for id_v: Variant in ids:
		_seen_sequences[String(id_v)] = true
	_refresh_skip_visibility()


func can_skip_current() -> bool:
	if not _active or not allow_skip:
		return false
	return not first_viewing_skip_guard \
		or bool(_seen_sequences.get(_sequence_id, false))


func _refresh_skip_visibility() -> void:
	if _skip_button != null:
		_skip_button.visible = can_skip_current()


func skip() -> void:
	if can_skip_current():
		_finish(true)


func _go_next(next_id: String) -> void:
	if next_id == END:
		_finish(false)
		return
	if next_id != "":
		if _index_by_id.has(next_id):
			_show(_lines[int(_index_by_id[next_id])])
		else:
			# Authored target missing (data typo): end rather
			# than fall through into the next authored line,
			# which may be the other choice branch.
			push_warning("DialogueBox: missing next target " + next_id)
			_finish(false)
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
			btn.add_theme_font_size_override("font_size",
				_font_units(24, 14.0))
			UiKit.style_button(btn)
			btn.pressed.connect(_on_choice.bind(line, opt))
			_choice_box.add_child(btn)
			if _choice_box.get_child_count() == 1:
				# Capture the instance id, not the button: if the
				# box is freed before the deferred call flushes,
				# a captured node makes the engine log "Lambda
				# capture at index 0 was freed" (counted as a
				# failing assert by autowork, surfacing in
				# whichever test next awaits a frame -- the
				# briarford vista fallback test in full suite).
				# An int capture can never be freed; resolve and
				# validate at call time instead.
				var first_id := btn.get_instance_id()
				(func() -> void:
					var first := instance_from_id(first_id) \
							as Button
					if is_instance_valid(first) \
							and first.is_inside_tree():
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
	# Only a watched-to-the-end sequence counts as seen for the
	# skip guard: a skipped first viewing (meal retry) must not
	# unlock skipping its own re-offer.
	if not skipped:
		_seen_sequences[_sequence_id] = true
	_active = false
	_panel.visible = false
	_current = {}
	if pause_game and is_inside_tree():
		get_tree().paused = _was_paused
	dialogue_finished.emit(_sequence_id, skipped)


func _process(delta: float) -> void:
	if not _active or String(_current.get("type", "")) == "choice":
		return
	var full := String(_current.get("text", ""))
	if _revealed < float(full.length()):
		_revealed = minf(_revealed + chars_per_second * delta, float(full.length()))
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
		# Advance zone = dialogue box + margin (PB55): taps elsewhere
		# die here, never advance (and never reach combat either).
		# Skip/choice taps are handled by those buttons first (GUI
		# input runs before unhandled).
		if tap_advances((event as InputEventScreenTouch).position,
				_panel.get_global_rect()):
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
	_portrait.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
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
	_skip_button.pressed.connect(func() -> void:
		UiKit.play_ui_cue(self, "ui_skip")
		skip())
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
	var width := panel_width(safe.size.x, margin_x)
	var left := safe.position.x + (safe.size.x - width) * 0.5
	_panel.offset_left = left
	_panel.offset_right = -(view.x - (left + width))
	_panel.offset_bottom = -(view.y - (safe.position.y + safe.size.y) + 36.0)
	_panel.offset_top = _panel.offset_bottom - panel_height(
		_choice_box.get_child_count() if _choice_box != null else 0,
		_dp_units(64.0), safe.size.y - 72.0)
	if _skip_button != null:
		_skip_button.custom_minimum_size = Vector2(_dp_units(120.0), _dp_units(64.0))
		_skip_button.add_theme_font_size_override("font_size",
				_font_units(22, 12.0))
	# Font floors in dp (cycle20): fixed design sizes shrink on
	# dense phones — hint 18u was ~10.9dp at POCO, under the
	# 12dp floor; text/speaker/choice floor at 14dp.
	if _speaker_label != null:
		_speaker_label.add_theme_font_size_override(
				"font_size", _font_units(24, 14.0))
	if _text_label != null:
		_text_label.add_theme_font_size_override(
				"font_size", _font_units(27, 14.0))
	if _hint_label != null:
		_hint_label.add_theme_font_size_override(
				"font_size", _font_units(18, 12.0))
	if _choice_box != null:
		_choice_box.add_theme_constant_override("separation",
			int(ceil(_dp_units(10.0)))) # >=8dp between choices (PB29)
		for child: Node in _choice_box.get_children():
			(child as Button).custom_minimum_size.y = _dp_units(64.0)
			(child as Button).add_theme_font_size_override(
					"font_size", _font_units(24, 14.0))


const PANEL_MAX_WIDTH := 1152.0 ## PB16 line-length cap, wide phones

## Pure: dialogue panel width inside a safe width. Full-width minus
## margins on narrow screens, capped and centred on 20:9 phones.
static func panel_width(safe_w: float, margin_x: float) -> float:
	return minf(safe_w - margin_x * 2.0, PANEL_MAX_WIDTH)


## Pure: does a tap at pos advance? Only inside panel + 24 margin.
static func tap_advances(pos: Vector2, panel_rect: Rect2) -> bool:
	return panel_rect.grow(24.0).has_point(pos)


## Panel height for a choice count. Pure/static for Autowork: base
## line height, or top row + every >=64dp choice + hint + content
## margins, clamped to the safe height so choices never overflow
## the panel or the screen.
static func panel_height(choices: int, choice_h: float,
		max_h: float) -> float:
	# Base must also fit the 64dp Skip row on dense phones
	# (choice_h ~105 units POCO-class), not just design units.
	var needed := maxf(220.0, choice_h + 150.0)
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
## Design font size floored at min_dp on the real screen.
func _font_units(design: int, min_dp: float) -> int:
	return maxi(design, int(ceil(min_dp * _dp_units(1.0))))


func _dp_units(dp: float) -> float:
	if per_dp_override > 0.0:
		return maxf(dp * per_dp_override, dp)
	var dpi := float(DisplayServer.screen_get_dpi())
	if dpi <= 0.0:
		dpi = 160.0
	var window_px := Vector2(DisplayServer.window_get_size())
	var view := get_viewport().get_visible_rect().size if is_inside_tree() else Vector2(1280.0, 720.0)
	var scale := window_px.y / maxf(view.y, 1.0) if window_px.y >= 200.0 else 1.0
	return maxf(dp * (dpi / 160.0) / maxf(scale, 0.01), dp)
