extends AutoworkTest
## AUDIO cycle16: Q-9 Signature unique candidate cues. Before this
## cycle the Signature ring reused boss_telegraph_slam + boss_slam,
## so the sole band above heavy had no unique sound (doc06 Q-9).
## Pins: distinct cues/files, boss verbs, priority/duck tiers,
## emit_boss dispatch + cooldown, registry/wiring validate.
## Candidate only — listening/mix/phone-speaker NOT RUN.
## Run: blazium --headless --path . \
##   --aw-file=res://tests/gdscript/test_audio05_cycle16.gd


class FakeWiring:
	extends AudioWiring
	var played: Array[String] = []
	func play_cue(cue: String) -> bool:
		played.append(cue)
		return true


func _fake() -> FakeWiring:
	var w := FakeWiring.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(w)
	return w


func _free(w: FakeWiring) -> void:
	w.get_parent().remove_child(w)
	w.free()


func test_signature_cues_unique_and_wired() -> void:
	assert_eq(AudioWiring.CUES.size(), 94)
	assert_eq(AudioEventRegistry.EVENTS.size(), 82)
	# Unique vs the ordinary slam pair (the cycle16 gap).
	assert_eq(AudioEventRegistry.cue_for(&"telegraph_boss_signature"),
		"boss_telegraph_signature")
	assert_eq(AudioEventRegistry.cue_for(&"boss_signature_strike"),
		"boss_signature_strike")
	assert_ne(AudioEventRegistry.cue_for(&"telegraph_boss_signature"),
		AudioEventRegistry.cue_for(&"telegraph_boss"))
	assert_ne(AudioEventRegistry.cue_for(&"boss_signature_strike"),
		AudioEventRegistry.cue_for(&"boss_slam"))
	for cue: String in ["boss_telegraph_signature",
			"boss_signature_strike"]:
		assert_true(AudioWiring.CUES.has(cue), cue)
		assert_eq(AudioWiring.bus_for_cue(cue), "SFX", cue)
		assert_true(AudioWiring.is_priority_duck_cue(cue), cue)
		for rel_path: String in AudioWiring.CUES[cue]:
			assert_true(ResourceLoader.exists(
				AudioWiring.AUDIO_ROOT + rel_path), rel_path)
	# Telegraph tier 0 (never stolen); strike tier 1 (above heavy).
	assert_eq(AudioWiring.cue_priority("boss_telegraph_signature"), 0)
	assert_eq(AudioWiring.cue_priority("boss_signature_strike"), 1)
	var reg_result := AudioEventRegistry.validate()
	assert_true(bool(reg_result["ok"]), str(reg_result["failures"]))
	assert_eq(String(reg_result["listening"]), "NOT RUN")


func test_signature_boss_verbs_emit_and_cooldown() -> void:
	assert_eq(AudioEventRegistry.boss_event(&"telegraph_signature"),
		&"telegraph_boss_signature")
	assert_eq(AudioEventRegistry.boss_event(&"signature_strike"),
		&"boss_signature_strike")
	# Ordinary verbs unchanged (no silent remap of slam/sweep).
	assert_eq(AudioEventRegistry.boss_event(&"telegraph_slam"),
		&"telegraph_boss")
	assert_eq(AudioEventRegistry.boss_event(&"slam"), &"boss_slam")
	var w := _fake()
	var reg := AudioEventRegistry.new()
	var tele := reg.emit_boss(&"telegraph_signature", w, null, 10000)
	assert_true(bool(tele["ok"]), str(tele))
	assert_eq(String(tele["cue"]), "boss_telegraph_signature")
	assert_eq(int(tele["priority"]), 0)
	# Retrigger inside the 500 ms stack guard collapses.
	var again := reg.emit_boss(&"telegraph_signature", w, null, 10100)
	assert_false(bool(again["ok"]))
	assert_eq(String(again["reason"]), "cooldown")
	var strike := reg.emit_boss(&"signature_strike", w, null, 11000)
	assert_true(bool(strike["ok"]), str(strike))
	assert_eq(String(strike["cue"]), "boss_signature_strike")
	assert_eq(int(strike["priority"]), 1)
	assert_eq(w.played, ["boss_telegraph_signature",
		"boss_signature_strike"] as Array[String])
	_free(w)


func test_wiring_validate_counts_signature_files() -> void:
	var w := _fake()
	var result := w.validate()
	assert_true(bool(result["ok"]), str(result["failures"]))
	assert_eq(int(result["cues"]), 94)
	assert_eq(int(result["wired_files"]), 113)
	assert_eq(String(result["listening"]), "NOT RUN")
	_free(w)
