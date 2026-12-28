extends AutoworkTest
## NPC cycle10 lane (Playbooks 47+42): prompt-alignment prep.
## Every named body names its authored prompt (PROMPT_LINKS),
## alignment grades the real registry/story-point positions
## (read live, never copied), the marker anchor sits above the
## nameplate, and the one-target talk pick has enter/drop
## hysteresis. Disjoint: npc_staging.gd only; main/registry
## wiring is docs/cycle10_npc_lane_main.patch for the integrator.


func _npcs() -> NpcStaging:
	var n := NpcStaging.new()
	add_child(n)
	n.build()
	return n


## Real authored prompt positions from their owning sources:
## registry entries + main story points (no position copies).
func _real_prompt_positions() -> Dictionary:
	var positions := {}
	var registry := InteractableRegistry.default_west()
	for id: String in registry._entries:
		positions[id] = registry._entries[id]["position"]
	for id: String in Main3D.STORY_POINTS:
		positions[id] = Main3D.STORY_POINTS[id]
	return positions


func test_prompt_links_cover_named_only() -> void:
	assert_eq(NpcStaging.PROMPT_LINKS.size(),
			NpcStaging.NAMES.size(), "one link row per named NPC")
	var seen_prompts: Array[String] = []
	for id: String in NpcStaging.NAMES:
		assert_true(NpcStaging.PROMPT_LINKS.has(id),
				id + " has a prompt link row")
		var link: Array = NpcStaging.PROMPT_LINKS[id]
		assert_true(String(link[1]) in ["registry", "story_point",
				"none"], id + " source is a known owner")
		if String(link[0]) != "":
			assert_true(not seen_prompts.has(String(link[0])),
					id + " prompt not shared with another body")
			seen_prompts.append(String(link[0]))
	# Ambient T3 villagers: 42 band 0, never a prompt candidate.
	for id: String in NpcStaging.ROUTES:
		assert_true(not NpcStaging.PROMPT_LINKS.has(id),
				id + " ambient, no prompt link")
		assert_true(not NpcStaging.NAMES.has(id),
				id + " ambient, unnamed")


func test_alignment_against_real_positions() -> void:
	var n := _npcs()
	var rows := n.prompt_alignment(_real_prompt_positions())
	assert_eq(rows.size(), NpcStaging.NAMES.size(),
			"one alignment row per named NPC")
	var misaligned: Array[String] = []
	for row: Dictionary in rows:
		var id := String(row["npc_id"])
		assert_true(String(row["status"]) != "missing_position",
				id + " prompt link resolves in its source")
		assert_eq(row["recommended_pos"], NpcStaging.STAGED[id],
				id + " prompt moves to body, body never moves")
		if String(row["status"]) == "aligned":
			assert_true(float(row["gap_m"])
					<= NpcStaging.PROMPT_ALIGNED_M,
					id + " aligned gap %.2f" % row["gap_m"])
		if String(row["status"]) == "misaligned":
			misaligned.append(id)
	# Known cycle10 finding: Maren's vendor prompt sits ~6.0 m
	# from her body (docs/cycle10 draft). It is the ONLY allowed
	# misalignment; the integrator patch fixing it keeps this
	# green, any new floating prompt turns it red.
	assert_true(misaligned.is_empty()
			or misaligned == ["maren"],
			"only known misalignment is maren: %s" % [misaligned])
	n.queue_free()


func test_alignment_status_tiers() -> void:
	var n := _npcs()
	var body: Vector3 = NpcStaging.STAGED["maren"]
	var rows := n.prompt_alignment({
		"briarford.vendor.maren": body + Vector3(6.0, 0, 0),
		"briarford.door.well_house":
			NpcStaging.STAGED["alba"] + Vector3(0, 5.0, 0),
		"sq_second_bowl_millow":
			NpcStaging.STAGED["millow_repairer"]
			+ Vector3(1.5, 0, 0),
	}) # ford_trader position deliberately withheld
	var by_id := {}
	for row: Dictionary in rows:
		by_id[row["npc_id"]] = row
	assert_eq(by_id["maren"]["status"], "misaligned")
	assert_almost_eq(float(by_id["maren"]["gap_m"]), 6.0, 0.001)
	# Height never counts: prompt radii are ground-plane.
	assert_eq(by_id["alba"]["status"], "aligned",
			"y offset ignored in flat gap")
	assert_eq(by_id["millow_repairer"]["status"], "reachable")
	assert_eq(by_id["ford_trader"]["status"], "missing_position")
	assert_eq(by_id["nia"]["status"], "no_prompt",
			"Nia meet trigger is a zone, not a talk prompt")
	assert_eq(float(by_id["nia"]["gap_m"]), -1.0)
	n.queue_free()


func test_prompt_candidate_one_target_hysteresis() -> void:
	var positions := {"nia": Vector3(0, 0, 0),
			"maren": Vector3(3, 0, 0),
			"villager_woman": Vector3(0.5, 0, 0)}
	# Nearest named wins; ambient villager at 0.5 m never does.
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(0.4, 0, 0), positions), "nia")
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(20, 0, 0), positions), "", "far: no prompt")
	# Hysteresis: incumbent held in the drop band, a fresh
	# approach at the same spot gets no prompt (42 s4.2).
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(-2.7, 0, 0), positions, "nia"), "nia",
			"incumbent held to drop radius")
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(-2.7, 0, 0), positions), "",
			"drop band does not create a prompt")
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(-3.2, 0, 0), positions, "nia"), "",
			"beyond drop radius releases")
	# Persistence: near-equal challenger cannot steal/flicker,
	# a clearly nearer one switches the single target.
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(1.4, 0, 0), positions, "maren"), "maren",
			"persistence beats 0.2 m challenger")
	assert_eq(NpcStaging.prompt_candidate(
			Vector3(2.2, 0, 0), positions, "nia"), "maren",
			"clearly nearer challenger switches")


func test_anchor_and_live_candidate() -> void:
	var n := _npcs()
	var anchor := n.prompt_anchor_pos("nia")
	var spec := CastCatalog.npc_body_spec("nia")
	assert_true(anchor.y > float(spec["height"]) + 0.28,
			"anchor above nameplate (%.2f m)" % anchor.y)
	assert_true(NpcStaging.flat_gap(anchor,
			NpcStaging.STAGED["nia"]) < 0.1,
			"anchor over the body, not the prompt point")
	assert_eq(n.prompt_anchor_pos("nobody"), Vector3.ZERO,
			"unknown id: no marker at a guessed place")
	assert_eq(n.prompt_candidate_at(NpcStaging.STAGED["nia"]),
			"nia", "standing at Nia offers Nia")
	assert_eq(n.prompt_candidate_at(Vector3(0, 0, 2)), "",
			"plaza centre offers nobody")
	n.queue_free()
