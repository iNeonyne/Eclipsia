extends AutoworkTest
## Gate 1A cycle11 maker lane: G5 §8 enumeration gaps + G11 Q-9
## drawn=strike measurement / Signature + Q-14 corpus seeding.
## Headless only. Device/playtest/listening/Neonyne: NOT RUN.
## Blue allowed (D21) — no colour FAIL is asserted for blue/navy.

var PATH := "user://eclipsia_g5_cycle11_%d.json" % OS.get_process_id()
const CORPUS := "res://tests/gdscript/corpus_cycle11/"


func _cleanup() -> void:
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(PATH + suffix):
			DirAccess.remove_absolute(
					ProjectSettings.globalize_path(PATH + suffix))


func _write_raw(path: String, content: String) -> void:
	var f := FileAccess.open(path, FileAccess.WRITE)
	f.store_string(content)
	f.close()


# --- G5 §8: interrupted mid-save / mid-load -------------------------

func test_g5_interrupted_write_stale_tmp_never_applied() -> void:
	_cleanup()
	var s: Dictionary = SaveGame.default_state()
	s["hp"] = 42.0
	assert_true(SaveGame.save_state(s, PATH)["ok"])
	# Crash mid-save: truncated .tmp beside a whole primary.
	_write_raw(PATH + ".tmp", "{\"schema_version\": 1, \"hp\": 9")
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_true(loaded["ok"])
	assert_eq(loaded["source"], "primary")
	assert_eq(float(loaded["state"]["hp"]), 42.0,
			"old save intact, tmp never half-applied")
	# Next save overwrites the stale tmp and lands whole.
	s["hp"] = 77.0
	assert_true(SaveGame.save_state(s, PATH)["ok"])
	loaded = SaveGame.load_state(PATH)
	assert_eq(float(loaded["state"]["hp"]), 77.0)
	assert_false(FileAccess.file_exists(PATH + ".tmp"),
			"tmp renamed into place, none left behind")
	_cleanup()


func test_g5_interrupted_first_save_tmp_only_is_no_save() -> void:
	_cleanup()
	# Crash before rename on the very first save: only .tmp exists.
	_write_raw(PATH + ".tmp", JSON.stringify(SaveGame.default_state()))
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_false(loaded["ok"], "tmp-only is 'no save', never applied")
	assert_eq(loaded["source"], "default")
	_cleanup()


func test_g5_missing_primary_backup_restores_and_tells() -> void:
	_cleanup()
	var s: Dictionary = SaveGame.default_state()
	s["hp"] = 42.0
	SaveGame.save_state(s, PATH)
	s["hp"] = 77.0
	SaveGame.save_state(s, PATH) # .bak now holds hp=42
	DirAccess.remove_absolute(ProjectSettings.globalize_path(PATH))
	var loaded: Dictionary = SaveGame.load_state(PATH)
	assert_true(loaded["ok"])
	assert_eq(loaded["source"], "backup")
	assert_true(loaded["recovered"])
	assert_eq(float(loaded["state"]["hp"]), 42.0)
	assert_true((loaded["errors"] as Array).size() > 0,
			"recovery is surfaced in errors, not silent")
	_cleanup()


# --- G5: overwrite asks first ---------------------------------------

func test_g5_overwrite_asks_first_occupied_and_corrupt() -> void:
	# Off-tree with stub screen nodes: _ready/_layout need a live
	# viewport (device leg NOT RUN); the confirm state machine is
	# what G5 asserts here.
	var flow := FrontEndFlow.new()
	flow._body = VBoxContainer.new()
	flow._status = Label.new()
	flow._title_label = Label.new()
	var emitted: Array = []
	flow.new_game_requested.connect(
			func(slot: int) -> void: emitted.append(slot))
	flow._pick_new_slot(1, true) # occupied
	assert_eq(emitted.size(), 0, "no silent overwrite of occupied")
	assert_eq(flow._screen, &"confirm")
	assert_eq(flow._confirm_action, &"overwrite")
	flow._pick_new_slot(2, true) # corrupt counts as occupied here
	assert_eq(emitted.size(), 0, "no silent overwrite of corrupt")
	flow._pick_new_slot(0, false) # empty: immediate, nothing to lose
	assert_eq(emitted, [0])
	# Stubs are not children of flow (no _ready), so flow.free()
	# alone leaked them + their buttons/theme resources at exit
	# (46 ObjectDB / 5 CanvasItem, leak triage 2026-12-29).
	flow._body.free()
	flow._status.free()
	flow._title_label.free()
	flow.free()


# --- G5: sanctuary / fast travel ------------------------------------

func test_g5_fast_travel_never_in_combat_or_boss_room() -> void:
	var ledger := SanctuaryLedger.default_west()
	ledger.discover("western_shrine")
	ledger.discover("briarford")
	assert_true(ledger.can_travel("western_shrine", "briarford")["ok"],
			"sanctuary-to-sanctuary, discovered, free: allowed")
	var combat: Dictionary = ledger.travel("western_shrine", "briarford",
			{"in_combat": true})
	assert_false(combat["ok"])
	assert_eq(combat["reason"], "in_combat")
	assert_eq(ledger.respawn_id(), "western_shrine",
			"refused travel does not move the anchor")
	var boss: Dictionary = ledger.travel("western_shrine", "briarford",
			{"boss_room": true})
	assert_false(boss["ok"])
	assert_eq(boss["reason"], "boss_room")
	# Shrine (Banner Road, D4) is never a travel node either way.
	assert_false(ledger.can_travel("western_shrine", "banner_road")["ok"])
	assert_false(ledger.can_travel("banner_road", "briarford")["ok"])
	assert_false(ledger.discover("banner_road"))
	assert_false(ledger.rest("banner_road")["ok"])
	# Map UI mirrors the guard; main remains authoritative.
	var place := {"discovered": true, "sanctuary": true,
			"current": false, "travel_blocked": true}
	assert_false(MapObjectiveJournalScreen.can_fast_travel(place))
	place["travel_blocked"] = false
	assert_true(MapObjectiveJournalScreen.can_fast_travel(place))


func test_g5_d4_banner_road_shrine_live_registry() -> void:
	# D4 evidence: live code implements doc06 #13 demotion.
	assert_false(Main3D.SANCTUARY_POS.has("banner_road"))
	assert_false(Main3D.SANCTUARY_POS.has("sanctuary_banner_road"))
	assert_true(Main3D.SANCTUARY_POS.has("western_shrine"))
	assert_true(Main3D.SANCTUARY_POS.has("briarford"))
	var ledger := SanctuaryLedger.default_west()
	assert_true(ledger.has("banner_road"))
	assert_false(ledger.is_sanctuary("banner_road"))


# --- G11 Q-14: seeded corpus runs in Autowork ------------------------

func test_g11_q14_seeded_corpus_manifest() -> void:
	var manifest: Variant = JSON.parse_string(
			FileAccess.get_file_as_string(CORPUS + "manifest.json"))
	assert_true(typeof(manifest) == TYPE_DICTIONARY)
	assert_eq(int(manifest["corpusVersion"]), 3)
	var cases: Array = manifest["cases"]
	assert_eq(cases.size(), 12)
	# Copy each case to a pid-unique user:// path so load_state's
	# primary/.bak logic runs exactly as in production.
	for c: Dictionary in cases:
		_cleanup()
		_write_raw(PATH, FileAccess.get_file_as_string(CORPUS + c["file"]))
		if c.has("backup_file"):
			_write_raw(PATH + ".bak",
					FileAccess.get_file_as_string(CORPUS + c["backup_file"]))
		var before := FileAccess.get_file_as_string(PATH)
		var loaded: Dictionary = SaveGame.load_state(PATH)
		var expect: Dictionary = c["expect"]
		assert_eq(bool(loaded["ok"]), bool(expect["ok"]), c["id"])
		assert_eq(String(loaded["source"]), String(expect["source"]),
				c["id"])
		if expect.has("chapter"):
			assert_eq(int(loaded["state"]["chapter"]),
					int(expect["chapter"]), c["id"])
		if expect.has("sanctuary_id"):
			assert_eq(String(loaded["state"]["sanctuary_id"]),
					String(expect["sanctuary_id"]), c["id"])
		if expect.has("hp"):
			assert_eq(float(loaded["state"]["hp"]),
					float(expect["hp"]), c["id"])
		if bool(expect.get("respawn_fallback", false)):
			var state: Dictionary = loaded["state"]
			var r: Dictionary = SaveGame.respawn_at_sanctuary(state,
					"corrupted_remnant",
					["western_shrine", "briarford"])
			assert_true(r["ok"], c["id"])
			assert_true(bool(r["sanctuary_fallback"]), c["id"])
			assert_true(String(r["sanctuary_id"]) in
					["western_shrine", "briarford"], c["id"])
		if String(expect.get("refused", "")) == "newer_schema":
			assert_eq(FileAccess.get_file_as_string(PATH), before,
					"newer-schema file byte-identical after load")
			var refused: Dictionary = SaveGame.save_state(
					SaveGame.default_state(), PATH)
			assert_false(refused["ok"],
					"older build never clobbers a future save")
			assert_eq(FileAccess.get_file_as_string(PATH), before)
		print("Q14_CASE ", c["id"], " ok=", loaded["ok"],
				" source=", loaded["source"])
	_cleanup()
	assert_eq(SaveGame.PINNED_IDS["skill_dawnbrand_arc"],
			"dawnbrand_arc")


# --- G11 Q-9: drawn = strike, every archetype/phase + Signature -----

func _grid_mismatch_decal(t: Combat3DTelegraphDecal) -> Array:
	var mismatches := 0
	var samples := 0
	var ext := t.radius * 1.15
	var n := 41
	for i in n:
		for j in n:
			var x := -ext + 2.0 * ext * float(i) / float(n - 1)
			var z := -ext + 2.0 * ext * float(j) / float(n - 1)
			# Skip boundary bands (mesh tessellation is not a lie).
			var d := Vector2(x, z).length()
			if t.shape == "lane":
				if absf(absf(x) - t.radius * 0.45) < 0.03 \
						or absf(absf(z) - t.radius) < 0.03:
					continue
			elif t.shape == "ring":
				if absf(d - t.radius) < 0.03 or absf(
						d - t.radius * t.inner_ratio) < 0.03:
					continue
			elif absf(d - t.radius) < 0.03:
				continue
			samples += 1
			var p := t.global_transform * Vector3(x, 0.0, z)
			if t.drawn_contains(p) != t.contains(p):
				mismatches += 1
	return [mismatches, samples]


func test_g11_q9_drawn_equals_strike_all_attacks() -> void:
	var t := Combat3DTelegraphDecal.new()
	add_child(t)
	var rows: Array = []
	for arch in ["frontline", "rusher", "caster", "bruiser", "boss"]:
		var d := Combat3DRemnantDummy.new()
		add_child(d)
		d.configure(arch)
		var phases := [1, 2, 3] if arch == "boss" else [1]
		for ph in phases:
			d.phase = ph
			d.signature_pending = false
			d.signature_active = false
			rows.append([arch, ph, d.attack_params()])
			if arch == "boss" and ph == 3:
				d.signature_pending = true
				rows.append([arch, "signature", d.attack_params()])
				d.signature_pending = false
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		d.free()
	var largest_area := 0.0
	var largest_id := ""
	for row: Array in rows:
		var params: Dictionary = row[2]
		t.position = Vector3.ZERO
		t.start(float(params["radius"]), float(params["telegraph"]),
				String(params["shape"]), Vector3(0, 0, -1),
				float(params.get("inner_ratio", 0.55)))
		var g := _grid_mismatch_decal(t)
		assert_eq(g[0], 0, "%s %s drawn/strike mismatches"
				% [row[0], str(row[1])])
		assert_almost_eq(t.drawn_area(), t.strike_area(), 0.001)
		assert_true(float(params["telegraph"]) >= 0.45,
				"0.45 s floor")
		if t.strike_area() > largest_area:
			largest_area = t.strike_area()
			largest_id = "%s/%s" % [row[0], str(row[1])]
		print("Q9_MEASURE ", row[0], " phase=", row[1],
				" shape=", params["shape"],
				" radius=", params["radius"],
				" telegraph_s=", params["telegraph"],
				" area_m2=", snappedf(t.strike_area(), 0.01),
				" token=", params["token_cost"],
				" recovery_s=", params.get("recovery", 0.8),
				" grid_samples=", g[1], " mismatches=", g[0])
	assert_eq(largest_id, "boss/signature",
			"Signature is the largest telegraph presentation")
	t.free()


func test_g11_q9_signature_sheet_contract() -> void:
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	d.configure("boss")
	# Not armed before phase 3; sole band above heavy (0.85).
	assert_false(bool(d.attack_params()["signature"]))
	d.hp = d.max_hp * 0.30
	d._check_boss_phase()
	assert_eq(d.phase, 3)
	assert_true(d.signature_pending)
	var p: Dictionary = d.attack_params()
	assert_true(bool(p["signature"]))
	assert_eq(String(p["shape"]), "ring")
	assert_almost_eq(float(p["telegraph"]), 1.05, 0.0001)
	assert_true(float(p["telegraph"]) > 0.85,
			"sole band above heavy")
	assert_eq(int(p["token_cost"]), 3, "alone under <=3 cap")
	assert_almost_eq(float(p["recovery"]), 1.2, 0.0001)
	# Main-path strike test: annulus struck, safe centre safe.
	var strike := {"shape": "ring", "radius": float(p["radius"]),
			"inner_ratio": float(p["inner_ratio"]),
			"origin": Vector3.ZERO}
	assert_false(Main3D._strike_contains(strike, Vector3.ZERO),
			"safe centre")
	assert_true(Main3D._strike_contains(strike,
			Vector3(float(p["radius"]) * 0.8, 0, 0)), "annulus struck")
	assert_false(Main3D._strike_contains(strike,
			Vector3(float(p["radius"]) * 1.05, 0, 0)), "outside safe")
	# Marker presentation: unique white rim, grayscale-distinct.
	var marker := TelegraphMarker3D.new()
	add_child(marker)
	marker.configure(TelegraphMarker3D.Shape.RING, float(p["radius"]),
			1.0, 70.0, float(p["inner_ratio"]), false, true)
	assert_true(marker.signature)
	var rim := TelegraphMarker3D.COL_SIGNATURE_EDGE
	var normal_rim := TelegraphMarker3D.COL_EDGE
	var lum := func(c: Color) -> float:
		return 0.2126 * c.r + 0.7152 * c.g + 0.0722 * c.b
	assert_true(lum.call(rim) - lum.call(normal_rim) > 0.5,
			"grayscale rim separation %.3f"
			% (lum.call(rim) - lum.call(normal_rim)))
	print("Q9_SIGNATURE rim_lum=", snappedf(lum.call(rim), 0.001),
			" normal_rim_lum=", snappedf(lum.call(normal_rim), 0.001),
			" rim_m=", TelegraphMarker3D.rim_thickness(
					float(p["radius"])),
			" diameter_m=", float(p["radius"]) * 2.0)
	marker.free()
	# Windup consumes pending; recovery authors the punish window
	# and clears signature so it fires once per phase-3 entry.
	d._set_state(Combat3DRemnantDummy.State.IDLE)
	d.begin_windup()
	assert_true(d.signature_active)
	assert_false(d.signature_pending)
	d.begin_active()
	d.begin_recovery()
	assert_false(d.signature_active)
	assert_almost_eq(d._state_left, 1.2, 0.0001)
	assert_false(bool(d.attack_params()["signature"]),
			"once per phase-3 entry, then normal P3 slam")
	d.free()


func test_g11_q9_signature_arena_integration() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	for d in arena.dummies:
		d.take_damage(999.0) # clear adds
	var boss := arena.spawn_boss(Vector3(0, 0, -2))
	assert_not_null(boss)
	arena.player.global_position = Vector3(0, 0.1, 0.5)
	boss.hp = boss.max_hp * 0.30
	boss._check_boss_phase()
	assert_true(boss.signature_pending)
	boss._set_state(Combat3DRemnantDummy.State.IDLE)
	var idx := arena.dummies.find(boss)
	arena._cooldowns[idx] = 0.0
	arena._grant_left = 0.0
	var hp_before: float = arena.player.hp
	var fired := false
	for k in 200: # 1.05 s windup + margin at 60 Hz
		arena.player.hp = hp_before # isolate the signature strike
		arena.tick(1.0 / 60.0)
		assert_true(arena.tokens_used() <= 3, "<=3 telegraph tokens")
		if arena._telegraphs[idx].active:
			assert_eq(arena._telegraphs[idx].shape, "ring")
			assert_almost_eq(arena._telegraphs[idx].duration,
					1.05, 0.0001)
		if boss.state == Combat3DRemnantDummy.State.RECOVERY:
			fired = true
			break
	assert_true(fired, "signature fired and entered recovery")
	assert_false(boss.signature_active)
	arena.free()
