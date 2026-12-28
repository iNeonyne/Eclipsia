extends AutoworkTest
## D12 S2/S3 milestone beats (maker tests, independent QC owed).
## Proposal B literal: placeholder beat ids (code/tests only, never
## player-facing), idempotent once-only grant into skill_milestones,
## mirror flag for dialogue gating, fail-closed unknown/corrupt,
## no backfill. No Ch.1 sequence declares a grant, so the Ch.1
## route stays Dual + Dawnbrand only.


func test_grant_beat_idempotent_and_ordered() -> void:
	var s := SaveGame.default_state()
	# S3 before S2 refuses and records nothing (one verb at a time).
	var early := SecondBowlQuest.grant_milestone_beat(
		s, "milestone_dual_blades_s3")
	assert_false(bool(early["ok"]))
	assert_eq(String(early["reason"]), "requires_s2_milestone_first")
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 0)
	# Unknown beat id fails closed.
	var unknown := SecondBowlQuest.grant_milestone_beat(
		s, "milestone_laser_s2")
	assert_false(bool(unknown["ok"]))
	assert_eq(String(unknown["reason"]), "unknown_milestone_beat")
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 0)
	# S2 grants once; replay is a no-op success.
	var g1 := SecondBowlQuest.grant_milestone_beat(
		s, "milestone_dual_blades_s2")
	assert_true(bool(g1["ok"]))
	assert_true(bool(g1["granted"]))
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 1)
	assert_true(bool((s["quest_flags"] as Dictionary).get(
		"flag_milestone_dual_blades_s2_done", false)))
	var g2 := SecondBowlQuest.grant_milestone_beat(
		s, "milestone_dual_blades_s2")
	assert_true(bool(g2["ok"]))
	assert_false(bool(g2["granted"]))
	assert_eq(String(g2["reason"]), "already_granted")
	# S3 now grants; S2 replay after S3 never re-locks.
	var g3 := SecondBowlQuest.grant_milestone_beat(
		s, "milestone_dual_blades_s3")
	assert_true(bool(g3["granted"]))
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 2)
	assert_false(bool(SecondBowlQuest.grant_milestone_beat(
		s, "milestone_dual_blades_s2")["granted"]))
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 2)
	# Per-form independence: Sword/Scythe untouched.
	assert_eq(SaveGame.skill_milestone(s, "sword"), 0)
	assert_eq(SaveGame.skill_milestone(s, "scythe"), 0)


func test_grant_derives_can_use_skill_but_never_leaks_s1() -> void:
	var s := SaveGame.default_state()
	SecondBowlQuest.grant_milestone_beat(s, "milestone_dual_blades_s2")
	SecondBowlQuest.grant_milestone_beat(s, "milestone_dual_blades_s3")
	# Recorded before resonance: Dawnbrand (S1) must not leak.
	assert_false(SecondBowlQuest.can_use_skill(s, "dual_blades", 0))
	assert_false(SecondBowlQuest.can_use_skill(s, "dual_blades", 1))
	(s["quest_flags"] as Dictionary)["flag_dawnbrand_resonance_done"] = true
	assert_true(SecondBowlQuest.can_use_skill(s, "dual_blades", 1))
	assert_true(SecondBowlQuest.can_use_skill(s, "dual_blades", 2))
	# Sword milestone recorded in Ch.1 opens only at Ch.2 form unlock.
	SecondBowlQuest.grant_milestone_beat(s, "milestone_sword_s2")
	assert_false(SecondBowlQuest.can_use_skill(s, "sword", 1))
	s["chapter"] = 2
	assert_true(SecondBowlQuest.can_use_skill(s, "sword", 1))
	assert_false(SecondBowlQuest.can_use_skill(s, "sword", 2))


func test_grant_save_round_trip_legacy_and_corrupt() -> void:
	var s := SaveGame.default_state()
	SecondBowlQuest.grant_milestone_beat(s, "milestone_sword_s2")
	var round := SaveGame.validate(s)
	assert_true(bool(round["ok"]))
	assert_eq(SaveGame.skill_milestone(round["state"], "sword"), 1)
	assert_true(bool((round["state"]["quest_flags"] as Dictionary).get(
		"flag_milestone_sword_s2_done", false)))
	# Legacy save without the field: locked, no backfill invented.
	var legacy := SaveGame.default_state()
	legacy.erase("skill_milestones")
	legacy["chapter"] = 4
	var loaded := SaveGame.validate(legacy)
	assert_eq(loaded["state"]["skill_milestones"],
		{"dual_blades": 0, "sword": 0, "scythe": 0})
	# Corrupt tier locks, and a later grant rewrites it clean.
	var dirty := SaveGame.default_state()
	dirty["skill_milestones"] = {"dual_blades": "2", "sword": 1.5,
		"scythe": true}
	assert_eq(SaveGame.skill_milestone(dirty, "dual_blades"), 0)
	SecondBowlQuest.grant_milestone_beat(dirty, "milestone_dual_blades_s2")
	assert_eq(dirty["skill_milestones"],
		{"dual_blades": 1, "sword": 0, "scythe": 0})


func test_dialogue_trigger_grant_and_fail_closed() -> void:
	# No authored Ch.1 sequence grants a milestone (route unchanged).
	for seq_id: String in SecondBowlQuest.MAIN_SEQUENCES:
		assert_true(SecondBowlQuest.grants_on_finish(seq_id).is_empty(),
			seq_id)
	# Inject a grant into a copy of the wake rule, restore after.
	var rules := SecondBowlQuest.trigger_rules()
	var wake: Dictionary = (rules["ch1_wake"] as Dictionary).duplicate(true)
	var original: Dictionary = wake.duplicate(true)
	wake["grants_milestone_beats"] = ["milestone_dual_blades_s2"]
	rules["ch1_wake"] = wake
	var s := SaveGame.default_state()
	var r := SecondBowlQuest.on_dialogue_finished(s, "ch1_wake", false)
	assert_true(bool(r["ok"]), str(r))
	assert_true((r["applied"] as Array).has("milestone_dual_blades_s2"))
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 1)
	# Replay: already_done, tier unchanged.
	var replay := SecondBowlQuest.on_dialogue_finished(s, "ch1_wake", false)
	assert_true(bool(replay["ok"]))
	assert_eq(SaveGame.skill_milestone(s, "dual_blades"), 1)
	# Unknown beat in data refuses the whole finish atomically.
	wake["grants_milestone_beats"] = ["milestone_nope_s2"]
	rules["ch1_wake"] = wake
	var s2 := SaveGame.default_state()
	var refused := SecondBowlQuest.on_dialogue_finished(s2, "ch1_wake", false)
	assert_false(bool(refused["ok"]))
	assert_eq(String(refused["reason"]), "unknown_milestone_beat")
	assert_false(bool((s2["quest_flags"] as Dictionary).get(
		"flag_ch1_wake_done", false)))
	assert_false((s2["seen_dialogue"] as Array).has("ch1_wake"))
	rules["ch1_wake"] = original


func test_shard_forms_apply_story_unlocks_reads_milestones() -> void:
	var sf := ShardForms.new()
	var s := SaveGame.default_state()
	(s["quest_flags"] as Dictionary)["flag_dawnbrand_resonance_done"] = true
	SecondBowlQuest.grant_milestone_beat(s, "milestone_dual_blades_s2")
	sf.apply_story_unlocks(SecondBowlQuest.story_unlocks(s))
	assert_true(sf.is_skill_unlocked(ShardForms.Form.DUAL, 0))
	assert_true(sf.is_skill_unlocked(ShardForms.Form.DUAL, 1))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.DUAL, 2))
	assert_false(sf.is_form_unlocked(ShardForms.Form.SWORD))
	# Sync replaces, never widens: fresh state re-locks S2/S3 + forms.
	sf.current_form = ShardForms.Form.SWORD
	sf.apply_story_unlocks(SecondBowlQuest.story_unlocks(
		SaveGame.default_state()))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.DUAL, 0))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.DUAL, 1))
	assert_eq(sf.current_form, ShardForms.Form.DUAL)
	# Corrupt slot values lock instead of coercing into an unlock.
	sf.apply_story_unlocks({"forms": ["dual_blades", "sword"],
		"skill_slots": {"dual_blades": "3", "sword": true},
		"ultimate": false})
	assert_false(sf.is_skill_unlocked(ShardForms.Form.DUAL, 0))
	assert_false(sf.is_skill_unlocked(ShardForms.Form.SWORD, 0))
	sf.free()
