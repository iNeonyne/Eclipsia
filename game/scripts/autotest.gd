extends Node
## Deterministic headless checks — ADAPT/rewrite reference: 2D Main
## integrator deleted 2026-12-27; re-author against the 3D integrator
## (checks below pin the wiring contract it must restore).
##
## Run (agents / CI only — no manual editor steps):
##   godot --headless --path . -- --autotest
## Prints one line per check, then "AUTOTEST PASS" (exit 0) or
## "AUTOTEST FAIL" (exit 1). Checks: spawn, move, attack hits enemy, dash
## (+ i-frames), Dawnbrand Arc skill, sanctuary heal, enemy telegraph
## strike, plus integrator wiring (project name, dialogue data, save
## self-test, choice sets, touch buttons/disable, HUD form). Test mode
## never reads/writes the real user save (see main.gd).

var _failures: Array[String] = []


func run(main: Node) -> void:
	# Let _ready() wiring and the first physics frames settle.
	await _frames(3)
	var elyra: Elyra = main.get("elyra")
	var enemy: CorruptedRemnant = main.get("enemy")
	var sanctuary: Sanctuary = main.get("sanctuary")

	_check("spawn", elyra != null and enemy != null and sanctuary != null
		and elyra.hp == Elyra.MAX_HP and enemy.hp == CorruptedRemnant.MAX_HP)

	# --- Move: override input east for 30 physics frames (0.5 s). ---
	elyra.position = Vector2(420.0, 450.0)
	enemy.position = Vector2(1000.0, 300.0)
	var start_x := elyra.position.x
	elyra.debug_move_override = Vector2.RIGHT
	elyra.use_debug_move_override = true
	await _frames(30)
	elyra.use_debug_move_override = false
	_check("move", elyra.position.x > start_x + 60.0)
	_check("facing16", elyra.facing_index >= 0 and elyra.facing_index < 16)

	# --- Attack: enemy placed inside the facing arc. ---
	_place_duel(elyra, enemy, 70.0)
	var enemy_hp_before := enemy.hp
	elyra.buffer_action(&"attack")
	await _frames(4)
	_check("attack_hits_enemy", enemy.hp < enemy_hp_before)

	# --- Dash: bursts forward, grants i-frames, starts cooldown. ---
	elyra.position = Vector2(420.0, 450.0)
	enemy.position = Vector2(1000.0, 300.0)
	elyra.dash_cooldown_left = 0.0
	var dash_start := elyra.position
	elyra.buffer_action(&"dash")
	await _frames(12)
	_check("dash", elyra.position.distance_to(dash_start) > 60.0
		and elyra.dash_cooldown_left > 0.0)
	elyra.iframe_left = 0.5
	var hp_before_iframe_hit := elyra.hp
	_check("dash_iframes_block_damage",
		not elyra.take_damage(10.0) and elyra.hp == hp_before_iframe_hit)
	elyra.iframe_left = 0.0

	# --- Dawnbrand locked from spawn until sanctuary resonance. ---
	_check("dawnbrand_locked_before_resonance",
		not main.dawnbrand_unlocked()
		and not elyra.forms.is_skill_unlocked(0, 0))
	# Simulate the resonance sequence finishing (handler directly, so
	# the tree never pauses; naming chain is a test-mode no-op).
	main._on_dialogue_finished("ch1_sanctuary", false)
	_check("dawnbrand_unlocked_after_resonance",
		main.dawnbrand_unlocked()
		and bool(main.get("save_game").get_flag(
			"flag_dawnbrand_resonance_done")))

	# --- Dawnbrand Arc skill: heavier hit, long cooldown. ---
	enemy.revive(Vector2(1000.0, 300.0))
	_place_duel(elyra, enemy, 110.0)
	elyra.skill_cooldown_left = 0.0
	enemy_hp_before = enemy.hp
	elyra.buffer_action(&"skill_dawnbrand")
	await _frames(4)
	_check("skill_dawnbrand", enemy.hp <= enemy_hp_before - Elyra.SKILL_DAMAGE + 0.01
		and elyra.skill_cooldown_left > 4.0)

	# --- Sanctuary heal via the real interact path. ---
	elyra.hp = 25.0
	elyra.position = sanctuary.position + Vector2(50.0, 30.0)
	elyra.buffer_action(&"interact")
	await _frames(4)
	_check("sanctuary_heal", elyra.hp == Elyra.MAX_HP)

	# --- Enemy telegraph: windup state, then a strike that damages Elyra. ---
	enemy.revive(Vector2(700.0, 420.0))
	elyra.position = Vector2(700.0 + CorruptedRemnant.TELEGRAPH_RADIUS - 24.0, 420.0)
	elyra.iframe_left = 0.0
	enemy.start_telegraph()
	_check("enemy_telegraph_windup", enemy.state == CorruptedRemnant.State.WINDUP)
	var hp_before_strike := elyra.hp
	# 0.6 s windup = 36 frames; wait past it into recovery.
	await _frames(45)
	_check("enemy_telegraph_strike", elyra.hp < hp_before_strike
		and enemy.state == CorruptedRemnant.State.RECOVERY)

	# --- Integrator wiring: name, dialogue, save, touch, HUD form. ---
	_check("project_name_eclipsia",
		String(ProjectSettings.get_setting("application/config/name")) == "Eclipsia")
	var dialogue: DialogueBox = main.get("dialogue")
	var save_game: SaveGame = main.get("save_game")
	var hud: Hud = main.get("hud")
	var touch: TouchControls = main.get("touch")
	var validation := dialogue.validate_data()
	_check("dialogue_data_valid", bool(validation["ok"])
		and int((validation["counts"] as Dictionary)["sequences"]) == 22)
	_check("save_self_test", bool(SaveGame.self_test()["ok"]))
	main.apply_choice_sets({"quest_state": "active", "objective_index": 0})
	_check("choice_sets_applied",
		String(save_game.quest_state().get("state", "")) == "active")
	main.apply_choice_sets({"quest_state": "not_offered"})
	var actions := touch.button_actions()
	_check("touch_buttons_skill2_skill3_form_ult", actions.size() == 8
		and &"skill_2" in actions and &"skill_3" in actions
		and &"form_switch" in actions and &"ultimate" in actions)
	# Dialogue open disables touch; finish re-enables it (handlers called
	# directly so the tree never pauses mid-autotest).
	main._on_dialogue_started("ch1_wake")
	var touch_disabled := not bool(touch.get("_enabled")) \
		and touch.joystick_vector == Vector2.ZERO
	main._on_dialogue_finished("ch1_wake", true)
	_check("touch_disabled_during_dialogue", touch_disabled
		and bool(touch.get("_enabled")))
	elyra.form_changed.emit(1) # Sword index; signal only, form stays Dual.
	var form_label: Label = hud.get("_form_label")
	_check("hud_form_follows_signal", "Sword" in form_label.text
		and String(save_game.state.get("form", "")) == "sword")
	elyra.form_changed.emit(0)

	# --- Main-dialogue coverage + flag order (meal before west_open). ---
	var registry: DialogueTriggerRegistry = main.get("dialogue_registry")
	var main_source := FileAccess.get_file_as_string(
		"res://scripts/main.gd")
	var missing: Array[String] = []
	for seq_id_v: Variant in registry.main_sequence_ids():
		var seq_id := String(seq_id_v)
		if not (main_source.contains(
				"_play_main_sequence(\"%s\")" % seq_id)
				or main_source.contains(
					"_play_main_sequence.call_deferred(\"%s\")" % seq_id)):
			missing.append(seq_id)
	_check("main_dialogue_call_sites_15",
		registry.main_sequence_ids().size() == 15 and missing.is_empty())
	if not missing.is_empty():
		print("AUTOTEST missing call sites: ", ", ".join(missing))
	# Boss death must not open the west; the first meal must.
	var boss: CorruptedRemnant = main.get("boss")
	main._on_enemy_died(boss)
	_check("west_open_not_on_boss",
		not save_game.get_flag("flag_region_west_open")
		and save_game.get_flag("flag_remnant_boss_defeated"))
	# Meal skipped before first viewing: retry — not seen, no meal
	# flag, west stays shut; the kitchen interact re-offers it.
	main._on_dialogue_finished("ch1_briarford", true)
	_check("meal_skip_retry_not_seen",
		not (save_game.state.get("seen_dialogue", []) as Array) \
			.has("ch1_briarford")
		and not save_game.get_flag("flag_first_meal_done")
		and not save_game.get_flag("flag_region_west_open"))
	main._on_dialogue_finished("ch1_briarford", false)
	_check("west_open_after_meal",
		save_game.get_flag("flag_first_meal_done")
		and save_game.get_flag("flag_region_west_open"))

	# --- Second Bowl side quest wiring (call sites + live flow). ---
	# Every playable side sequence has a literal gated call site in
	# main.gd; conditional bundles never start as sequences and go
	# through select_*_line + start_line instead.
	var side_missing: Array[String] = []
	for seq_id: String in ["sq_second_bowl_offer", "sq_second_bowl_millow",
			"sq_second_bowl_ford", "sq_second_bowl_cart",
			"sq_second_bowl_complete"]:
		if not main_source.contains("_play_side_sequence(\"%s\")" % seq_id):
			side_missing.append(seq_id)
	_check("second_bowl_call_sites",
		side_missing.is_empty()
		and not main_source.contains(
			"_play_side_sequence(\"sq_second_bowl_progress\")")
		and not main_source.contains(
			"_play_side_sequence(\"sq_second_bowl_abandon_reaccept\")")
		and main_source.contains("SecondBowlQuest.can_start_sequence(")
		and main_source.contains("SecondBowlQuest.on_dialogue_finished(")
		and main_source.contains("SecondBowlQuest.select_progress_line(")
		and main_source.contains("SecondBowlQuest.select_abandon_line(")
		and main_source.contains("SecondBowlQuest.select_reaccept_line(")
		and main_source.contains("dialogue.start_line(line_id)"))
	if not side_missing.is_empty():
		print("AUTOTEST missing side call sites: ", ", ".join(side_missing))
	# Gates before accept: offer open, deliveries/cart/complete shut,
	# conditional bundles refused as sequences.
	_check("second_bowl_gates_before_accept",
		SecondBowlQuest.can_offer(save_game.state)
		and bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_offer")["ok"])
		and not bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_millow")["ok"])
		and not bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_cart")["ok"])
		and not bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_complete")["ok"])
		and not bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_progress")["ok"]))
	# Offer skip = defer (never strands), reoffer line, then accept
	# choice unlocks the accept journal through the quest logic.
	main._on_dialogue_finished("sq_second_bowl_offer", true)
	_check("second_bowl_offer_skip_defers",
		String(save_game.quest_state().get("state", "")) == "offered"
		and SecondBowlQuest.select_progress_line(save_game.state)
			== "dlg_sq_west_second_bowl_reoffer_01")
	main._on_dialogue_choice("sq_second_bowl_offer_choice",
		"dlg_sq_west_second_bowl_choice_accept",
		{"quest_state": "active", "objective_index": 0})
	_check("second_bowl_accept_journal",
		String(save_game.quest_state().get("state", "")) == "active"
		and save_game.has_journal("jrnl_sq_west_second_bowl_accept"))
	# Pot take through the real interact dispatch at its point.
	var points: Dictionary = main.second_bowl_points()
	elyra.position = points["pot"]
	main._on_interact()
	_check("second_bowl_pot_taken",
		String(save_game.quest_state().get("pot", "")) == "carried"
		and SecondBowlQuest.displayed_objectives(save_game.state).size() == 2)
	# Either-order deliveries; ford finish skipped still applies.
	main._on_dialogue_finished("sq_second_bowl_millow", false)
	main._on_dialogue_finished("sq_second_bowl_ford", true)
	_check("second_bowl_deliveries_done",
		bool(save_game.quest_state().get("delivered_millow", false))
		and bool(save_game.quest_state().get("delivered_ford", false))
		and bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_cart")["ok"])
		and not bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_complete")["ok"]))
	main._on_dialogue_finished("sq_second_bowl_cart", false)
	_check("second_bowl_cart_home",
		bool(save_game.quest_state().get("cart_home", false))
		and bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_complete")["ok"]))
	# Sit/complete finish (skipped) grants reward/journal/codex once.
	main._on_dialogue_finished("sq_second_bowl_complete", true)
	var journal_size := (save_game.state.get("journal_unlocked", []) \
		as Array).size()
	_check("second_bowl_complete_reward_once",
		String(save_game.quest_state().get("state", "")) == "complete"
		and bool(save_game.quest_state().get("reward_granted", false))
		and save_game.has_codex(SaveGame.CODEX_SECOND_BOWL)
		and save_game.has_journal(SaveGame.JOURNAL_SECOND_BOWL_COMPLETE)
		and save_game.get_flag("flag_shared_table_set")
		and save_game.get_flag(SaveGame.COMPLETION_FLAG_SECOND_BOWL))
	main._on_dialogue_finished("sq_second_bowl_complete", false)
	_check("second_bowl_repeat_finish_noop",
		(save_game.state.get("journal_unlocked", []) as Array).size()
			== journal_size
		and (save_game.state.get("codex_unlocked", []) as Array).size() == 1)

	if _failures.is_empty():
		print("AUTOTEST PASS")
		get_tree().quit(0)
	else:
		print("AUTOTEST FAIL: ", ", ".join(PackedStringArray(_failures)))
		get_tree().quit(1)


func _place_duel(elyra: Elyra, enemy: CorruptedRemnant, gap: float) -> void:
	elyra.position = Vector2(500.0, 440.0)
	elyra.velocity = Vector2.ZERO
	elyra.attack_cooldown_left = 0.0
	elyra.set_facing(Vector2.RIGHT)
	enemy.position = elyra.position + Vector2(gap, 0.0)
	enemy.velocity = Vector2.ZERO
	# Keep the enemy from starting its own telegraph mid-check.
	enemy.hold_recovery(5.0)


func _frames(count: int) -> void:
	for i in count:
		await get_tree().physics_frame


func _check(name: String, ok: bool) -> void:
	print("AUTOTEST CHECK ", name, ": ", "ok" if ok else "FAILED")
	if not ok:
		_failures.append(name)
