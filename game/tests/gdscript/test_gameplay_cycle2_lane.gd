extends AutoworkTest
## Gameplay cycle2 lane: (1) HQ 3D GLB is opt-in only — default
## player build must not hidden-load it (HD-2D is Elyra's visual,
## capsule is the safe backup); (2) portrait expression data hooks
## resolve honestly — only neutral art exists, other hooks fall
## back to neutral, never to invented/legacy art; (3) trader and
## repairer are nameplate-only speakers with real display names.
## Playbooks 67 (portraits, decision-blocked) / 82 (vendors) / 40.
## No UI scene, town art, Elyra asset or main_3d touched.

const Overlay := preload("res://scripts/ui/portrait_dialogue_overlay.gd")
const CAST_SPEAKERS: Array[String] = ["elyra", "nia", "maren", "alba"]
const NAMEPLATE_SPEAKERS := {
	"repairer": "Millow Repairer", "trader": "Ford Trader"}


func _portraits_doc() -> Dictionary:
	var json := JSON.new()
	assert_eq(json.parse(FileAccess.get_file_as_string(
			"res://data/portraits.json")), OK)
	return json.data as Dictionary


func test_hq_glb_not_hidden_loaded_by_default() -> void:
	# The HQ files still exist on disk (opt-in backup), so a green
	# has_visual=false proves "not loaded", not "file missing".
	assert_true(ResourceLoader.exists(
			Combat3DPlayerProto.DEFAULT_VISUAL_PATH))
	assert_true(ResourceLoader.exists(
			Combat3DPlayerProto.DEFAULT_VISUAL_LOD1_PATH))
	var p := Combat3DPlayerProto.new()
	assert_eq(p.visual_scene_path, "", "blank before build")
	assert_eq(p.visual_lod1_path, "", "blank before build")
	add_child(p) # _ready -> _build
	p._build()
	assert_false(p.has_visual, "no hidden HQ load")
	assert_false(p.has_lod1)
	assert_true(p._mesh.visible, "capsule backup visual visible")
	assert_eq(p.visual_socket.get_child_count(), 0)
	assert_eq(p.shards.shard_count(), 12, "shards unaffected")
	assert_false(p.try_load_visual(), "blank path is an honest no-op")
	p.queue_free()


func test_expression_hooks_data_contract() -> void:
	var doc := _portraits_doc()
	var hooks: Dictionary = doc.get("expression_hooks", {})
	assert_false(hooks.is_empty(), "expression_hooks block present")
	assert_eq(String(hooks.get("status", "")),
			"data_hook_only_no_art_invented")
	assert_eq(String(hooks.get("line_field", "")), "expression")
	assert_eq(String(hooks.get("default_expression", "")), "neutral")
	var known: Array = hooks.get("known_expressions", [])
	assert_true(known.has("neutral"))
	var available: Dictionary = hooks.get("available", {})
	var portraits: Dictionary = doc.get("portraits", {})
	# Every available hook must point at real art; every other
	# known hook must have NO path (no invented art, no legacy).
	for speaker: String in CAST_SPEAKERS:
		assert_eq(available.get(speaker, []), ["neutral"], speaker)
		var entry: Dictionary = portraits.get(speaker, {})
		var expressions: Dictionary = entry.get("expressions", {})
		assert_eq(expressions.keys(), ["neutral"], speaker)
		assert_true(ResourceLoader.exists(
				String(expressions["neutral"])), speaker)
	for speaker: String in NAMEPLATE_SPEAKERS:
		assert_eq(available.get(speaker, ["x"]), [], speaker)
		assert_eq(portraits.get(speaker, "x"), null, speaker)
	assert_eq(hooks.get("nameplate_names", {}), NAMEPLATE_SPEAKERS)


func test_expression_resolution_falls_back_to_neutral() -> void:
	var dlg := DialogueBox.new()
	assert_true(dlg.load_data(), str(dlg.load_errors))
	var hooks: Dictionary = _portraits_doc().get("expression_hooks", {})
	for speaker: String in CAST_SPEAKERS:
		var neutral := dlg.portrait_path_for(speaker, "neutral")
		assert_true(neutral != "" and ResourceLoader.exists(neutral),
				speaker + " neutral: " + neutral)
		for expr_v: Variant in hooks.get("known_expressions", []):
			assert_eq(dlg.portrait_path_for(speaker, String(expr_v)),
					neutral, speaker + "/" + String(expr_v)
					+ " falls back to neutral, never legacy art")
		assert_eq(dlg.portrait_path_for(speaker, ""), neutral, speaker)
		assert_eq(dlg.portrait_path_for(speaker, "not_a_hook"), neutral,
				speaker + " unknown hook still neutral")
	for speaker: String in NAMEPLATE_SPEAKERS:
		for expr_v: Variant in hooks.get("known_expressions", []):
			assert_eq(dlg.portrait_path_for(speaker, String(expr_v)),
					"", speaker + " nameplate-only, no substitute face")
	assert_eq(dlg.portrait_path_for("stage", "neutral"), "")
	dlg.free()


func test_dialogue_lines_use_only_known_expression_hooks() -> void:
	var known: Array = _portraits_doc().get(
			"expression_hooks", {}).get("known_expressions", [])
	for path: String in ["res://data/dialogue_ch1_main.json",
			"res://data/dialogue_sq_west_second_bowl.json"]:
		var json := JSON.new()
		assert_eq(json.parse(FileAccess.get_file_as_string(path)), OK,
				path)
		var doc: Dictionary = json.data
		for seq_v: Variant in doc.get("sequences", []):
			for line_v: Variant in (seq_v as Dictionary).get(
					"lines", []):
				var line: Dictionary = line_v
				if line.has("expression"):
					assert_true(known.has(String(line["expression"])),
							path + " " + String(line.get("id", "?")))


func test_trader_repairer_nameplates_verify() -> void:
	for supplement: bool in [false, true]:
		for speaker: String in NAMEPLATE_SPEAKERS:
			var overlay := Overlay.new()
			overlay.nameplate_only = supplement
			assert_true(overlay.show_speaker(speaker), speaker)
			assert_true(overlay.is_showing(), speaker)
			assert_eq(overlay.mode(), "nameplate", speaker)
			assert_eq(overlay.current_speaker(), speaker)
			overlay._build()
			assert_eq(overlay._name_label.text,
					NAMEPLATE_SPEAKERS[speaker],
					speaker + " nameplate text, supplement="
					+ str(supplement))
			assert_false(overlay._texture.visible,
					speaker + " no substitute face")
			overlay.free()
	# Display names agree across dialogue data + speaker ledger.
	assert_eq(DialogueBox.SPEAKER_NAMES["repairer"], "Millow Repairer")
	assert_eq(DialogueBox.SPEAKER_NAMES["trader"], "Ford Trader")
