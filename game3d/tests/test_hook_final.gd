extends SceneTree
## Hook final integration tests (standalone, no gdUnit dependency).
## Run: blazium --headless --path . --script res://game3d/tests/test_hook_final.gd
var passed := 0
var failed := 0
func check(name_: String, cond: bool) -> void:
	if cond: passed += 1
	else:
		failed += 1
		print("FAIL: ", name_)
func _init() -> void:
	# all 24 name x touch x palm x bell combos complete + distinct cues
	var cues := {}
	for n in HookFlow.NAME_VALUES:
		for t in HookFlow.MAREN_VALUES:
			for p in HookFlow.PALM_VALUES:
				for b in [true, false]:
					var fl := HookFlow.new({})
					check("start", fl.start_new_game()["ok"])
					check("wake", fl.inspect_wake()["ok"])
					check("name " + n, fl.choose_name(n)["ok"])
					check("maren " + t, fl.choose_maren(t)["ok"])
					check("hound", fl.notify_hound_stopped()["ok"])
					check("palm " + p, fl.choose_palm(p)["ok"])
					check("pickup", fl.pickup_bucket()["ok"])
					check("ford", fl.complete_carry_ford(b)["ok"])
					check("complete", HookReaders.hook_complete(fl.flags))
					check("rewards none", fl.rewards().is_empty())
					var cue := HookReaders.alba_register_cue(fl.flags) + "|" \
						+ HookReaders.town_rumour_cue(fl.flags) + "|" \
						+ HookReaders.town_gate_cue(fl.flags)
					cues[cue] = true
					# save/load round-trip per combo
					var re := HookFlow.from_save(fl.save_dict())
					check("roundtrip beat", re.beat == "briarford")
					check("roundtrip flags", re.flags == fl.flags)
	check("24 distinct reader combos", cues.size() == 24)
	# decline safety: refused/silent do not unlock allowed/repeated readers
	var f2 := {"ch1_hook_name_answer": "silent",
		"ch1_hook_maren_touch": "refused", "ch1_hook_palm": "hidden",
		"ch1_hook_bell_gate": "vouched"}
	check("silent alba cue", HookReaders.alba_register_cue(f2)
		== "town_alba_register_silent")
	check("refused sway 1.0", HookReaders.bucket_sway(f2) == 1.0)
	check("vouched debt", HookReaders.first_bell_debt_id(f2) == "bell_debt_vouch")
	check("unknown value fails closed",
		HookReaders.ford_cue({"ch1_hook_name_answer": "bogus"}) == "")
	# out-of-order + idempotence
	var f3 := HookFlow.new({})
	check("name before start rejected", not f3.choose_name("repeated")["ok"])
	f3.start_new_game(); f3.inspect_wake()
	check("bad name rejected", not f3.choose_name("had_name")["ok"])
	f3.choose_name("repeated"); f3.choose_maren("allowed")
	f3.notify_hound_stopped()
	check("hound twice rejected", not f3.notify_hound_stopped()["ok"])
	check("ford without palm rejected", not f3.complete_carry_ford(true)["ok"])
	# combat: sector truth, guard, assist, telegraph one number
	check("telegraph 0.80", HookCombat.TELEGRAPH_SEC == 0.80)
	check("sector inside", HookCombat.sector_hit(1.5, 0.0))
	check("sector behind safe", not HookCombat.sector_hit(1.5, 180.0))
	check("sector beyond safe",
		not HookCombat.sector_hit(HookCombat.SECTOR_R + 0.3, 0.0))
	var c := HookCombat.new()
	c.press("guard")
	check("guard blocks 0", c.resolve_enemy_hit(1.5, 0.0) == 0)
	c.press("guard_release")
	c.assist_damage_taken = 0.5
	check("assist damage halves", c.resolve_enemy_hit(1.5, 0.0) == 6)
	c.assist_telegraph = 1.5
	check("assist telegraph scales", absf(c.telegraph_sec() - 1.2) < 0.001)
	check("shards idle hidden", not c.shards_visible())
	c.press("atk"); c.tick(0.15)
	check("shards active visible", c.shards_visible())
	check("audio bell mapped", CombatAudioMap.sfx_for("hook_bell")
		== "sfx_hook_bell")
	check("audio unknown silent", CombatAudioMap.sfx_for("nope") == "")
	print("TESTS passed=", passed, " failed=", failed)
	quit(1 if failed > 0 else 0)
