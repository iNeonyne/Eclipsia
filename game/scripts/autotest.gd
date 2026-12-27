extends Node
## Deterministic headless checks for the battlefield slice.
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
