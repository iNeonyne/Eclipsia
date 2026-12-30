extends Node2D
## Cycle 3 story-world wiring + combat integration for the Briarford
## town candidate (briarford_cainos_proof.tscn). Candidate only:
## Chapter 1 NOT READY, Gate 1A unchanged, strictly-final art 0,
## device/FPS/touch/playtest/user verdict NOT RUN.
##
## What this wires (owed since cycle 2 Lane C): interact triggers +
## staging for banner shrine / roadside graves / corruption pocket /
## resonance gate / boss arena entry / Alba meal+Second Bowl / rest,
## early-Briarford zone entry, objective + prompt HUD, world state
## swaps, branch-reader playback list at the meal, boss alerted/quiet
## staging, corruption retry, and the Lane B combat surface (one
## crystal blade A-114, RED telegraph dummy, drawn touch controls)
## inside the town instead of only in the standalone arena scene.
##
## Honesty bounds: sequence ids, guards, choice flags and objectives
## mirror game/data/dialogue/triggers_ch1.json; canon dialogue TEXT
## is not duplicated or invented here — the game/ runner owns text
## playback, this candidate shows sequence/objective/choice labels
## and records the same flags. Actor staging markers are labelled
## placeholders (no cast art claimed). Default flag seed is a
## candidate start state (named, found, Dawnbrand done, gate shut),
## not a save system. The east soft gate stands in for the resonance
## gate in this town candidate; geography is not canon-final.

const Areas := preload("res://combat_candidate/combat_areas.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")
const TokenScript := preload("res://combat_candidate/attack_token_pool.gd")
const DummyScript := preload("res://combat_candidate/enemy_dummy.gd")
const BladeScript := preload("res://combat_candidate/elyra_blade/elyra_blade.gd")
const TouchScript := preload("res://combat_candidate/touch_controls.gd")
const TouchAttackScript := preload(
		"res://combat_candidate/elyra_blade/touch_attack_button.gd")

const INTERACT_RADIUS := 175.0
const DUMMY_AGGRO_RANGE := 280.0
const DASH_SPEED := 760.0
const DASH_SECONDS := 0.22

# Trigger table: mirrors triggers_ch1.json guards/choices/objectives
# for the beats staged in this town candidate. Positions are town
# candidate coordinates (west branches, hearth, east gate/arena).
const TRIGGERS: Array = [
	{"id": "banner_shrine_examine", "sequence": "ch1_banner_shrine",
		"pos": Vector2(420, 800), "radius": 175.0,
		"prompt": "Examine the fallen banner",
		"requires": ["flag_ch1_found_done"],
		"forbids": ["flag_banner_raised", "flag_banner_left_resting"],
		"actors": ["nia", "maren"],
		"objective": "Look at the fallen banner.",
		"choices": [
			{"label": "Raise the banner", "sets": ["flag_banner_raised"],
				"clears": ["flag_banner_left_resting"]},
			{"label": "Leave it resting",
				"sets": ["flag_banner_left_resting"],
				"clears": ["flag_banner_raised"]}]},
	{"id": "graves_examine", "sequence": "ch1_graves",
		"pos": Vector2(420, 1408), "radius": 185.0,
		"prompt": "Stop at the old markers",
		"requires": ["flag_ch1_found_done"],
		"forbids": ["flag_graves_tended", "flag_graves_witnessed"],
		"actors": ["nia", "maren"],
		"objective": "Stop at the old markers.",
		"choices": [
			{"label": "Tend the markers", "sets": ["flag_graves_tended"],
				"clears": ["flag_graves_witnessed"]},
			{"label": "Witness and move on",
				"sets": ["flag_graves_witnessed"],
				"clears": ["flag_graves_tended"]}]},
	{"id": "corruption_pocket_interact",
		"sequence": "ch1_corruption_pocket",
		"pos": Vector2(420, 1650), "radius": 175.0,
		"prompt": "Face the corruption pocket",
		"requires": ["flag_dawnbrand_resonance_done"],
		"forbids": ["flag_corruption_pocket_cleansed"],
		"actors": ["nia"],
		"objective": "Cleanse the corruption pocket.",
		"choices": [
			{"label": "Engage the pocket",
				"sets": ["flag_corruption_pocket_engaged"],
				"clears": ["flag_corruption_pocket_marked"]},
			{"label": "Mark it and return later",
				"sets": ["flag_corruption_pocket_marked"],
				"clears": ["flag_corruption_pocket_engaged"]}]},
	{"id": "resonance_gate_interact", "sequence": "ch1_resonance_gate",
		"pos": Vector2(3420, 1088), "radius": 190.0,
		"prompt": "Open the resonance gate",
		"requires": ["flag_elyra_named"],
		"forbids": ["flag_resonance_gate_open"],
		"actors": ["nia", "maren"],
		"objective": "Open the resonance gate.",
		"choices": [
			{"label": "Open by resonance (alerts what waits)",
				"sets": ["flag_resonance_gate_open",
					"flag_gate_opened_by_resonance"],
				"clears": ["flag_gate_opened_by_crank"]},
			{"label": "Open by crank (quiet)",
				"sets": ["flag_resonance_gate_open",
					"flag_gate_opened_by_crank"],
				"clears": ["flag_gate_opened_by_resonance"]}]},
	{"id": "remnant_boss_arena_enter", "sequence": "ch1_boss_intro",
		"pos": Vector2(3680, 1088), "radius": 200.0, "auto": true,
		"prompt": "Face the Remnant",
		# Hard-require is safe HERE: the gate trigger above exists in
		# this scene before the arena. game/ main still must not
		# hard-require until its own gate trigger lands (soft-lock).
		"requires": ["flag_elyra_named", "flag_resonance_gate_open"],
		"forbids": ["flag_remnant_boss_defeated"],
		"actors": ["nia", "maren"],
		"objective": "Face the Remnant."},
	{"id": "alba_kitchen_interact", "sequence": "ch1_briarford",
		"pos": Vector2(1280, 1580), "radius": 185.0,
		"prompt": "Alba's door",
		"requires": [], "forbids": [],
		"actors": ["nia", "maren", "alba"],
		"objective": "Go to Alba's table."},
	{"id": "alba_house_rest_interact", "sequence": "ch1_close",
		"pos": Vector2(1060, 1700), "radius": 140.0,
		"prompt": "Rest at Alba's house",
		"requires": ["flag_first_meal_done"],
		"forbids": ["flag_ch1_close_done"],
		"actors": ["nia", "maren"],
		"objective": "Rest.",
		"sets_on_finish": ["flag_ch1_close_done"]},
	{"id": "enter_briarford_zone", "sequence": "ch1_early_briarford",
		"pos": Vector2(820, 1088), "radius": 170.0, "auto": true,
		"prompt": "Briarford",
		"requires": ["flag_ch1_wake_done"], "forbids": [],
		"actors": [], "objective": "Enter Briarford."},
]

var flags: Dictionary = {}
var seen: Dictionary = {}
var last_event: Dictionary = {}
var readers_played: Array = []
var boss_variant := "" # "", "alerted", "quiet", "gate_not_opened"
var pending_trigger_id := ""
var status_text := ""
var player_health = null
var blade: Node2D = null
var boss_dummy: Node2D = null
var pocket_dummy: Node2D = null
var touch: CanvasLayer = null
var attack_button: CanvasLayer = null
var dash_left := 0.0
var dash_cooldown_left := 0.0
var dash_dir := Vector2.RIGHT

var _town: Node2D = null
var _player: CharacterBody2D = null
var _ysort: Node2D = null
var _token_pool = TokenScript.new()
var _actor_markers: Dictionary = {}
var _pocket_crystals: Array = []
var _grave_flowers: Node2D = null
var _table: Node2D = null
var _objective_label: Label = null
var _prompt_label: Label = null
var _status_label: Label = null
var _hp_label: Label = null
var _boss_active := false
var _pocket_active := false
# Cycle 4 juice: tween feedback + visible consequences. juice_events
# is the testable log (headless asserts cannot see a tween mid-flight).
var juice_events: Array[String] = []
var consequence_text := ""
var damage_numbers_spawned := 0
var _toast_label: Label = null
var _toast_tween: Tween = null
var _markers: Dictionary = {} # consequence name -> world Label
var _marker_state: Dictionary = {}
var _pennant: Node2D = null
var _last_objective := ""
var _last_prompt := ""
var _hitstop_active := false


func _init() -> void:
	# Candidate seed: post-naming, pre-gate (see header honesty note).
	for flag in ["flag_ch1_wake_done", "flag_ch1_first_fight_done",
			"flag_ch1_found_done", "flag_dawnbrand_resonance_done",
			"flag_elyra_named"]:
		flags[flag] = true


func setup(town: Node2D, player: CharacterBody2D, ysort: Node2D) -> void:
	_town = town
	_player = player
	_ysort = ysort
	_build_combat()
	_build_staging()
	_build_hud()
	_refresh_swaps()
	_set_status("Cycle3 candidate: west branches, gate, arena, "
			+ "Alba table wired. E/USE interact, J/ATK blade, "
			+ "Space/DODGE dash. Canon text playback owed (game/).")


# --- flags / guards (mirror triggers_ch1.json semantics) ---

func has_flag(flag: String) -> bool:
	return bool(flags.get(flag, false))


func set_flag(flag: String, value: bool = true) -> void:
	if value:
		flags[flag] = true
	else:
		flags.erase(flag)


func trigger_by_id(trigger_id: String) -> Dictionary:
	for trigger in TRIGGERS:
		if String(trigger["id"]) == trigger_id:
			return trigger
	return {}


func can_fire(trigger: Dictionary) -> Dictionary:
	var result := {"ok": true, "reason": ""}
	if trigger.is_empty():
		result = {"ok": false, "reason": "unknown_trigger"}
	for flag in trigger.get("requires", []):
		if result["ok"] and not has_flag(String(flag)):
			result = {"ok": false, "reason": "missing_" + String(flag)}
	for flag in trigger.get("forbids", []):
		if result["ok"] and has_flag(String(flag)):
			result = {"ok": false,
				"reason": "forbidden_" + String(flag)}
	if result["ok"] and bool(trigger.get("auto", false)) \
			and seen.has(String(trigger["sequence"])):
		# Auto zones are once beats: without this the boss arena
		# re-fires every tick and resets the dummy (found cycle3).
		result = {"ok": false, "reason": "already_seen"}
	if result["ok"] \
			and String(trigger["id"]) == "enter_briarford_zone":
		var early_seen := seen.has("ch1_early_briarford_escort") \
			if has_flag("flag_ch1_found_done") \
			else seen.has("ch1_early_briarford_solo")
		if has_flag("flag_first_meal_done") or early_seen:
			result = {"ok": false,
				"reason": "early_briarford_retired"}
	if result["ok"] \
			and String(trigger["id"]) == "alba_kitchen_interact":
		result = _can_fire_alba()
	return result


func _can_fire_alba() -> Dictionary:
	if not has_flag("flag_remnant_boss_outro_done") \
			and not has_flag("flag_first_meal_done"):
		return {"ok": false, "reason": "meal_requires_boss_outro"}
	if has_flag("flag_first_meal_done") \
			and not has_flag("flag_region_west_open"):
		return {"ok": false, "reason": "second_bowl_requires_west_open"}
	return {"ok": true, "reason": ""}


## Fire a trigger. Choice triggers with choice_index < 0 only open
## the choice (pending); no flags land until a choice is picked, so
## skipping never strands or half-lands a beat (cycle 2 contract).
func fire(trigger_id: String, choice_index: int = -1) -> Dictionary:
	var trigger := trigger_by_id(trigger_id)
	var gate := can_fire(trigger)
	if not bool(gate["ok"]):
		last_event = {"trigger": trigger_id, "ok": false,
			"reason": String(gate["reason"])}
		_set_status("Refused (%s): %s" % [trigger_id, gate["reason"]])
		return last_event
	var choices: Array = trigger.get("choices", [])
	if not choices.is_empty() and choice_index < 0:
		pending_trigger_id = trigger_id
		_refresh_hud()
		last_event = {"trigger": trigger_id, "ok": true,
			"reason": "choice_pending",
			"sequence": String(trigger["sequence"])}
		return last_event
	if not choices.is_empty() \
			and (choice_index < 0 or choice_index >= choices.size()):
		return {"ok": false, "reason": "bad_choice"}
	pending_trigger_id = ""
	var sequence := String(trigger["sequence"])
	match trigger_id:
		"enter_briarford_zone":
			sequence = "ch1_early_briarford_escort" \
				if has_flag("flag_ch1_found_done") \
				else "ch1_early_briarford_solo"
			seen[sequence] = true
		"remnant_boss_arena_enter":
			boss_variant = "alerted" \
				if has_flag("flag_gate_opened_by_resonance") \
				else "quiet"
			seen[sequence] = true
			_activate_boss()
		"alba_kitchen_interact":
			sequence = _fire_alba()
			if sequence == "":
				last_event = {"trigger": trigger_id, "ok": false,
					"reason": "nothing_to_do_at_alba"}
				_refresh_hud()
				return last_event
		_:
			if not choices.is_empty():
				var choice: Dictionary = choices[choice_index]
				for flag in choice.get("clears", []):
					set_flag(String(flag), false)
				for flag in choice.get("sets", []):
					set_flag(String(flag))
			for flag in trigger.get("sets_on_finish", []):
				set_flag(String(flag))
			seen[sequence] = true
			if trigger_id == "resonance_gate_interact":
				_open_gate()
			if trigger_id == "corruption_pocket_interact":
				if has_flag("flag_corruption_pocket_engaged"):
					_activate_pocket()
				else:
					_deactivate_pocket()
	_refresh_swaps()
	_refresh_hud()
	last_event = {"trigger": trigger_id, "ok": true, "reason": "",
		"sequence": sequence}
	_set_status("%s — %s" % [sequence, objective_text()])
	show_consequence(_consequence_for(trigger_id, sequence))
	return last_event


func _fire_alba() -> String:
	if not has_flag("flag_first_meal_done"):
		# Meal: branch readers play in authored order at the table
		# (graves/Alba, banner/Maren, gate/Nia), exclusive pairs
		# read one deterministic side.
		readers_played = branch_reader_lines("meal")
		set_flag("flag_first_meal_done")
		set_flag("flag_region_west_open")
		seen["ch1_briarford"] = true
		return "ch1_briarford"
	if not seen.has("sq_second_bowl_offer"):
		seen["sq_second_bowl_offer"] = true
		set_flag("flag_second_bowl_offered")
		return "sq_second_bowl_offer"
	if has_flag("flag_second_bowl_cart_home") \
			and has_flag("flag_second_bowl_staged") \
			and not has_flag("flag_shared_table_set"):
		# Complete scene staging guard: speakers physically staged
		# (flag), no teleporting speakers (trigger contract).
		set_flag("flag_shared_table_set")
		set_flag("state_sq_west_second_bowl_complete")
		seen["sq_second_bowl_complete"] = true
		return "sq_second_bowl_complete"
	return ""


## Ordered reader lines for a context; mirrors Lane C
## branch_reader_lines ordering/exclusive-pair rule.
func branch_reader_lines(context: String) -> Array:
	var pairs := [
		[["flag_graves_tended", "flag_graves_witnessed"],
			["ch1_reader_graves_tended", "ch1_reader_graves_witnessed"],
			"alba", ["meal"]],
		[["flag_banner_raised", "flag_banner_left_resting"],
			["ch1_reader_banner_raised", "ch1_reader_banner_left"],
			"maren", ["meal", "road"]],
		[["flag_gate_opened_by_resonance", "flag_gate_opened_by_crank"],
			["ch1_reader_gate_resonance", "ch1_reader_gate_crank"],
			"nia", ["meal", "road"]],
	]
	var out: Array = []
	for pair in pairs:
		if context not in pair[3]:
			continue
		for i in 2:
			if has_flag(String(pair[0][i])):
				out.append({"flag": String(pair[0][i]),
					"line_id": String(pair[1][i]),
					"speaker": String(pair[2]), "context": context})
				break # exclusive: first set side only
	return out


func objective_text() -> String:
	var text := "Enter Briarford."
	if has_flag("flag_elyra_named"):
		text = "Open the resonance gate."
	if has_flag("flag_resonance_gate_open"):
		text = "Face the Remnant."
	if has_flag("flag_remnant_boss_defeated"):
		text = "Go to Alba's table."
	if has_flag("flag_first_meal_done"):
		text = "Second Bowl: help Alba's table." \
			if seen.has("sq_second_bowl_offer") else "Talk to Alba."
	if has_flag("flag_shared_table_set"):
		text = "Rest at Alba's house."
	if has_flag("flag_ch1_close_done"):
		text = "Chapter 1 close (candidate)."
	return text


func nearest_trigger(pos: Vector2) -> Dictionary:
	var best: Dictionary = {}
	var best_dist := 1e9
	for trigger in TRIGGERS:
		if bool(trigger.get("auto", false)):
			continue
		var dist := pos.distance_to(trigger["pos"])
		if dist <= float(trigger.get("radius", INTERACT_RADIUS)) \
				and dist < best_dist and bool(can_fire(trigger)["ok"]):
			best = trigger
			best_dist = dist
	return best


func prompt_text() -> String:
	if pending_trigger_id != "":
		var trigger := trigger_by_id(pending_trigger_id)
		var parts: Array[String] = []
		var choices: Array = trigger.get("choices", [])
		for i in choices.size():
			parts.append("[%d] %s" % [i + 1, choices[i]["label"]])
		return "%s: %s  (Esc: not yet)" % [
			String(trigger["sequence"]), "   ".join(parts)]
	if _player == null:
		return ""
	var trigger := nearest_trigger(_player.position)
	if trigger.is_empty():
		return ""
	return "[E] %s" % String(trigger["prompt"])


## Actors that may be staged now: only near a fireable trigger that
## lists them, and Nia/Maren never before found (no teleporting
## companions Elyra has not met — cycle 2 staging fix).
func staged_actors() -> Array:
	if _player == null:
		return []
	var out: Array = []
	for trigger in TRIGGERS:
		if _player.position.distance_to(trigger["pos"]) \
				> float(trigger.get("radius", INTERACT_RADIUS)) + 60.0:
			continue
		if not bool(can_fire(trigger)["ok"]) \
				and String(trigger["id"]) != "alba_kitchen_interact":
			continue
		for actor in trigger.get("actors", []):
			var name := String(actor)
			if name in ["nia", "maren"] \
					and not has_flag("flag_ch1_found_done"):
				continue
			if name not in out:
				out.append(name)
	return out


# --- combat integration (Lane B surface inside town) ---

func _build_combat() -> void:
	player_health = HealthScript.new()
	player_health.name = "HealthComponent"
	player_health.setup(100.0, 0.60)
	_player.add_child(player_health)
	var hurtbox := Areas.make_player_hurtbox(24.0)
	hurtbox.name = "PlayerHurtbox"
	hurtbox.position = Vector2(0, -20)
	_player.add_child(hurtbox)
	Areas.tag_hurtbox(hurtbox, &"player", player_health)
	player_health.died.connect(_on_player_died)
	player_health.health_changed.connect(_on_player_health_changed)
	blade = BladeScript.new()
	blade.name = "ElyraBlade"
	_player.add_child(blade)
	# Integrator juice hook the blade candidate asks for: hitstop +
	# shake + damage number are applied here, never in the blade.
	blade.hit_landed.connect(_on_blade_hit_landed)
	boss_dummy = _make_dummy("RemnantDummy", Vector2(3680, 1088),
		&"remnant_boss")
	pocket_dummy = _make_dummy("PocketDummy", Vector2(420, 1650),
		&"corruption_pocket")
	touch = TouchScript.new()
	touch.name = "TouchControls"
	_town.add_child(touch)
	touch.dodge_pressed.connect(start_dash)
	touch.interact_pressed.connect(interact)
	attack_button = TouchAttackScript.new()
	attack_button.name = "TouchAttackButton"
	_town.add_child(attack_button)
	attack_button.attack_pressed.connect(
		func() -> void: blade.try_attack())


func _make_dummy(dummy_name: String, pos: Vector2,
		enemy_id: StringName) -> Node2D:
	var dummy = DummyScript.new()
	dummy.name = dummy_name
	dummy.position = pos
	dummy.enemy_id = enemy_id
	dummy.token_pool = _token_pool
	dummy.visible = false
	_ysort.add_child(dummy)
	dummy.health.died.connect(_on_dummy_died.bind(dummy))
	return dummy


func _activate_boss() -> void:
	_boss_active = true
	boss_dummy.visible = true
	boss_dummy.health.setup(100.0, 0.0)
	_set_status("Remnant arena (%s staging). Leave the RED wedge "
			% boss_variant + "before it fills.")


func _activate_pocket() -> void:
	_pocket_active = true
	pocket_dummy.visible = true
	pocket_dummy.health.setup(60.0, 0.0)
	_set_status("Corruption pocket engaged. Cleanse it or fall "
			+ "and retry — no timer, no penalty.")


func _deactivate_pocket() -> void:
	_pocket_active = false
	pocket_dummy.visible = false


func _on_dummy_died(dummy: Node2D) -> void:
	if dummy == pocket_dummy and _pocket_active:
		resolve_corruption_pocket(true)
	elif dummy == boss_dummy and _boss_active:
		_boss_active = false
		set_flag("flag_remnant_boss_defeated")
		set_flag("flag_remnant_boss_outro_done")
		seen["ch1_boss_outro"] = true
		_set_status("Remnant down (ch1_boss_outro). "
				+ "Go to Alba's table.")
		show_consequence("Remnant defeated — Alba's table waits")
		_pop_node(dummy)
	_refresh_swaps()
	_refresh_hud()


## Corruption resolution contract: win cleanses (engaged/marked
## clear), loss clears engaged only and the pocket stays retryable.
func resolve_corruption_pocket(cleansed: bool) -> Dictionary:
	if cleansed:
		set_flag("flag_corruption_pocket_cleansed")
		set_flag("flag_corruption_pocket_engaged", false)
		set_flag("flag_corruption_pocket_marked", false)
		_deactivate_pocket()
		_set_status("Pocket cleansed.")
		show_consequence("Corruption pocket cleansed")
	else:
		set_flag("flag_corruption_pocket_engaged", false)
		_deactivate_pocket()
		_set_status("Pocket remains. Retry in place or mark it.")
		show_consequence("Pocket remains — retry when ready")
	_refresh_swaps()
	_refresh_hud()
	return {"ok": true, "cleansed": cleansed,
		"state": corruption_pocket_state()}


func corruption_pocket_state() -> String:
	if has_flag("flag_corruption_pocket_cleansed"):
		return "cleansed"
	if has_flag("flag_corruption_pocket_engaged"):
		return "engaged"
	if has_flag("flag_corruption_pocket_marked"):
		return "marked"
	return "dormant"


func _on_player_died() -> void:
	# Candidate retry-in-place: no penalty, fight resets.
	player_health.setup(100.0, 0.60)
	if _pocket_active:
		resolve_corruption_pocket(false)
	if _boss_active:
		boss_dummy.health.setup(100.0, 0.0)
		_set_status("Down. Retry the Remnant (%s) — no penalty."
				% boss_variant)
	_refresh_hud()


func start_dash() -> void:
	if dash_left > 0.0 or dash_cooldown_left > 0.000001 or _player == null:
		return
	var v: Vector2 = _town._input_vec() if _town != null else Vector2.ZERO
	dash_dir = v.normalized() if v != Vector2.ZERO \
		else Vector2.from_angle(blade.facing_angle)
	dash_left = DASH_SECONDS
	dash_cooldown_left = 0.45
	juice_events.append("dash_squash")
	if _player != null and is_inside_tree():
		var tw := create_tween()
		tw.tween_property(_player, "scale", Vector2(1.12, 0.88), 0.07)
		tw.tween_property(_player, "scale", Vector2.ONE, 0.16) \
			.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func interact() -> Dictionary:
	if pending_trigger_id != "":
		return {"ok": false, "reason": "choice_pending"}
	if _player == null:
		return {"ok": false, "reason": "no_player"}
	var trigger := nearest_trigger(_player.position)
	if trigger.is_empty():
		_set_status("Nothing to interact with here.")
		return {"ok": false, "reason": "no_trigger_in_range"}
	return fire(String(trigger["id"]))


func touch_vector() -> Vector2:
	return touch.move_vector if touch != null else Vector2.ZERO


func move_factor() -> float:
	return blade.move_speed_factor() if blade != null else 1.0


func tick(delta: float) -> void:
	if _player == null:
		return
	dash_cooldown_left = maxf(dash_cooldown_left - delta, 0.0)
	if dash_left > 0.0:
		dash_left = maxf(dash_left - delta, 0.0)
	# Blade aim follows town facing (DIRS: 0=south, step -45deg).
	blade.facing_angle = PI * 0.5 - float(_town.facing) * PI * 0.25
	for dummy in [boss_dummy, pocket_dummy]:
		var active := _boss_active if dummy == boss_dummy \
			else _pocket_active
		dummy.target_position = _player.position
		dummy.neighbour_positions = [(pocket_dummy if dummy == boss_dummy else boss_dummy).position]
		if active and not dummy.health.is_dead() \
				and _player.position.distance_to(dummy.position) \
					< DUMMY_AGGRO_RANGE:
			dummy.try_start_attack()
	if attack_button != null:
		attack_button.cooldown_fraction = \
			blade.cooldown_remaining() / 0.45
	# Auto zone triggers (early Briarford, boss arena entry).
	for trigger in TRIGGERS:
		if not bool(trigger.get("auto", false)):
			continue
		if _player.position.distance_to(trigger["pos"]) \
				<= float(trigger["radius"]) \
				and bool(can_fire(trigger)["ok"]):
			fire(String(trigger["id"]))
	_update_actor_markers()
	_refresh_hud()


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		match event.keycode:
			KEY_E:
				interact()
			KEY_J:
				blade.try_attack()
			KEY_SPACE, KEY_K:
				start_dash()
			KEY_1, KEY_2:
				if pending_trigger_id != "":
					fire(pending_trigger_id,
						0 if event.keycode == KEY_1 else 1)
			KEY_ESCAPE:
				if pending_trigger_id != "":
					pending_trigger_id = "" # skip: nothing lands
					_set_status("Not yet. The beat waits.")
					_refresh_hud()


# --- staging markers + world swaps + HUD ---

func _build_staging() -> void:
	var colours := {"nia": Color(0.35, 0.55, 0.85),
		"maren": Color(0.45, 0.65, 0.45),
		"alba": Color(0.85, 0.65, 0.35)}
	for actor in colours:
		var marker := Node2D.new()
		marker.name = "Staging_" + actor
		marker.visible = false
		_ysort.add_child(marker)
		var body := Polygon2D.new()
		body.color = colours[actor]
		body.polygon = PackedVector2Array([Vector2(-22, 0),
			Vector2(-14, -92), Vector2(14, -92), Vector2(22, 0)])
		marker.add_child(body)
		var label := Label.new()
		label.text = actor.capitalize() + " (staging)"
		label.position = Vector2(-44, -128)
		label.add_theme_font_size_override("font_size", 17)
		label.add_theme_color_override("font_color", Color.WHITE)
		label.add_theme_color_override("font_shadow_color",
			Color(0, 0, 0, 0.85))
		marker.add_child(label)
		_actor_markers[actor] = marker
	# Corruption pocket crystals (candidate visual, no red).
	var pocket := Node2D.new()
	pocket.name = "CorruptionPocket"
	pocket.position = Vector2(420, 1650)
	_ysort.add_child(pocket)
	for i in 5:
		var crystal := Polygon2D.new()
		crystal.color = Color(0.42, 0.30, 0.62, 0.92)
		var x := -56.0 + float(i) * 28.0
		var h := 54.0 + float(i % 3) * 26.0
		crystal.polygon = PackedVector2Array([Vector2(x - 13, 0),
			Vector2(x, -h), Vector2(x + 13, 0)])
		pocket.add_child(crystal)
		_pocket_crystals.append(crystal)
	# Grave flowers (tended swap) + shared table (complete swap).
	_grave_flowers = Node2D.new()
	_grave_flowers.name = "GravesTendedFlowers"
	_grave_flowers.visible = false
	_ysort.add_child(_grave_flowers)
	for i in 5:
		var flower := Polygon2D.new()
		flower.color = Color(0.92, 0.78, 0.42)
		var c := Vector2(330 + i * 62, 1492 + (i % 2) * 26)
		flower.polygon = PackedVector2Array([c + Vector2(-7, 0),
			c + Vector2(0, -12), c + Vector2(7, 0),
			c + Vector2(0, 6)])
		_grave_flowers.add_child(flower)
	_table = Node2D.new()
	_table.name = "SharedTable"
	_table.position = Vector2(1280, 1664)
	_table.visible = false
	_ysort.add_child(_table)
	var top := Polygon2D.new()
	top.color = Color(0.48, 0.34, 0.20)
	top.polygon = PackedVector2Array([Vector2(-90, -34),
		Vector2(90, -34), Vector2(90, -18), Vector2(-90, -18)])
	_table.add_child(top)


	# Raised-banner pennant (gold) — only when the choice landed.
	_pennant = Node2D.new()
	_pennant.name = "BannerRaisedPennant"
	_pennant.position = Vector2(420, 740)
	_pennant.visible = false
	_ysort.add_child(_pennant)
	var pennant_poly := Polygon2D.new()
	pennant_poly.color = Color(0.92, 0.76, 0.30, 0.96)
	pennant_poly.polygon = PackedVector2Array([Vector2(5, -176),
		Vector2(64, -162), Vector2(5, -148)])
	_pennant.add_child(pennant_poly)
	# Persistent world consequence markers: the choice stays readable
	# in the town after the toast fades (candidate labels, not art).
	_make_marker("banner", Vector2(420, 548))
	_make_marker("graves", Vector2(420, 1332))
	_make_marker("pocket", Vector2(420, 1538))
	_make_marker("gate", Vector2(3420, 952))
	_make_marker("table", Vector2(1280, 1576))


func _make_marker(marker_name: String, pos: Vector2) -> void:
	var label := Label.new()
	label.name = "Consequence_" + marker_name
	label.position = pos + Vector2(-110, 0)
	label.size = Vector2(220, 30)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.visible = false
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	label.add_theme_font_size_override("font_size", 20)
	label.add_theme_color_override("font_color",
		Color(1.0, 0.94, 0.72))
	label.add_theme_color_override("font_shadow_color",
		Color(0, 0, 0, 0.9))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	_ysort.add_child(label)
	_markers[marker_name] = label


func _set_marker(marker_name: String, text: String) -> void:
	if String(_marker_state.get(marker_name, "")) == text:
		return
	_marker_state[marker_name] = text
	var label: Label = _markers.get(marker_name)
	if label == null:
		return
	label.text = text
	label.visible = text != ""
	if label.visible:
		juice_events.append("swap_pop:" + marker_name)
		_pop_node(label)


func _update_actor_markers() -> void:
	var staged := staged_actors()
	var offsets := {"nia": Vector2(-95, 26), "maren": Vector2(95, 30),
		"alba": Vector2(0, -58)}
	for actor in _actor_markers:
		var marker: Node2D = _actor_markers[actor]
		marker.visible = actor in staged
		if marker.visible:
			var anchor := _player.position
			if actor == "alba":
				anchor = Vector2(1280, 1580)
			marker.position = anchor + offsets[actor]


func _open_gate() -> void:
	var gate := _ysort.get_node_or_null("EastSoftGate") as Node2D
	if gate == null:
		return
	gate.visible = false # barrier swap: opened gate, vista beyond
	if _town != null:
		# Town BFS reads blocked_rects; the opened gate must leave it
		# or pathing still treats the arena as sealed.
		var gate_rect := Rect2(3560 - 18, 1088 - 105, 36, 210)
		_town.blocked_rects.erase(gate_rect)
	for child in gate.get_children():
		if child is StaticBody2D:
			(child as StaticBody2D).collision_layer = 0
			(child as StaticBody2D).collision_mask = 0
			for shape in child.get_children():
				if shape is CollisionShape2D:
					(shape as CollisionShape2D).set_deferred(
						"disabled", true)


func gate_is_open() -> bool:
	var gate := _ysort.get_node_or_null("EastSoftGate") as Node2D \
		if _ysort != null else null
	return has_flag("flag_resonance_gate_open") \
		and (gate == null or not gate.visible)


func _refresh_swaps() -> void:
	if _ysort == null:
		return
	var banner := _ysort.get_node_or_null("BannerShrineWest") as Node2D
	if banner != null:
		if has_flag("flag_banner_raised"):
			banner.rotation_degrees = 0.0
			banner.modulate = Color(1.12, 1.05, 0.92)
		elif has_flag("flag_banner_left_resting"):
			banner.rotation_degrees = 7.0
			banner.modulate = Color(0.82, 0.82, 0.86)
	if _grave_flowers != null:
		_grave_flowers.visible = has_flag("flag_graves_tended")
	if _table != null:
		_table.visible = has_flag("flag_shared_table_set")
	var pocket_colour := Color(0.42, 0.30, 0.62, 0.92)
	match corruption_pocket_state():
		"cleansed":
			pocket_colour = Color(0.62, 0.66, 0.60, 0.55)
		"marked":
			pocket_colour = Color(0.85, 0.70, 0.35, 0.92)
		"engaged":
			pocket_colour = Color(0.55, 0.36, 0.85, 0.98)
	for crystal in _pocket_crystals:
		(crystal as Polygon2D).color = pocket_colour
	if _pennant != null:
		var raised := has_flag("flag_banner_raised")
		if raised and not _pennant.visible:
			_pennant.visible = true
			_pop_node(_pennant)
		elif not raised:
			_pennant.visible = false
	_set_marker("banner", "Banner raised" if has_flag(
			"flag_banner_raised") else "Left resting" if has_flag(
			"flag_banner_left_resting") else "")
	_set_marker("graves", "Markers tended" if has_flag(
			"flag_graves_tended") else "Witnessed" if has_flag(
			"flag_graves_witnessed") else "")
	_set_marker("pocket", {"cleansed": "Pocket cleansed",
			"marked": "Pocket marked", "engaged": "Pocket engaged",
			"dormant": ""}[corruption_pocket_state()])
	_set_marker("gate", "Gate open — alerted" if has_flag(
			"flag_gate_opened_by_resonance") else
			"Gate open — quiet" if has_flag(
			"flag_gate_opened_by_crank") else "")
	_set_marker("table", "Shared table set" if has_flag(
			"flag_shared_table_set") else "")


func _build_hud() -> void:
	var hud := CanvasLayer.new()
	hud.layer = 30
	hud.name = "StoryHud"
	_town.add_child(hud)
	_objective_label = _hud_label(hud, Vector2(24, 86), 22,
		Color(0.98, 0.93, 0.75))
	_hp_label = _hud_label(hud, Vector2(24, 116), 19,
		Color(0.92, 0.95, 0.90))
	_status_label = _hud_label(hud, Vector2(24, 144), 18,
		Color(0.88, 0.90, 0.96))
	_prompt_label = _hud_label(hud, Vector2(330, 648), 24,
		Color(1.0, 0.97, 0.85))
	_toast_label = _hud_label(hud, Vector2(290, 176), 30,
		Color(1.0, 0.94, 0.72))
	_toast_label.size = Vector2(700, 44)
	_toast_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_toast_label.modulate.a = 0.0
	_refresh_hud()


func _hud_label(parent: Node, pos: Vector2, size: int,
		color: Color) -> Label:
	var label := Label.new()
	label.position = pos
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	label.add_theme_font_size_override("font_size", size)
	label.add_theme_color_override("font_color", color)
	label.add_theme_color_override("font_shadow_color",
		Color(0, 0, 0, 0.85))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	parent.add_child(label)
	return label


func _set_status(text: String) -> void:
	status_text = text
	_refresh_hud()


func _refresh_hud() -> void:
	if _objective_label == null:
		return
	var objective := objective_text()
	if objective != _last_objective:
		if _last_objective != "":
			juice_events.append("objective_pulse")
			_pulse(_objective_label)
		_last_objective = objective
	_objective_label.text = "Objective: " + objective
	_status_label.text = status_text
	var prompt := prompt_text()
	if prompt != _last_prompt:
		if prompt != "":
			juice_events.append("prompt_pop")
			_pulse(_prompt_label)
		_last_prompt = prompt
	_prompt_label.text = prompt
	var boss_hp := int(boss_dummy.health.health) \
		if boss_dummy != null and boss_dummy.visible else -1
	_hp_label.text = "Elyra HP %d/100%s" % [
		int(player_health.health) if player_health != null else 100,
		"   Remnant HP %d/100 (%s)" % [boss_hp, boss_variant]
			if boss_hp >= 0 else ""]


# --- cycle 4 tween juice (integrator-owned game feel) ---

func _consequence_for(trigger_id: String, sequence: String) -> String:
	match trigger_id:
		"banner_shrine_examine":
			return "Banner raised" if has_flag("flag_banner_raised") \
				else "Banner left resting"
		"graves_examine":
			return "Markers tended" if has_flag("flag_graves_tended") \
				else "Witnessed — and remembered"
		"corruption_pocket_interact":
			return "Pocket engaged" if has_flag(
					"flag_corruption_pocket_engaged") \
				else "Pocket marked for later"
		"resonance_gate_interact":
			return "Gate opened by resonance — it heard you" \
				if has_flag("flag_gate_opened_by_resonance") \
				else "Gate opened by crank — quiet"
		"remnant_boss_arena_enter":
			return "The Remnant is alerted" if boss_variant == "alerted" \
				else "The Remnant has not noticed you"
		"alba_kitchen_interact":
			match sequence:
				"ch1_briarford":
					return "First meal shared — west road open"
				"sq_second_bowl_offer":
					return "Second Bowl: Alba needs a hand"
				"sq_second_bowl_complete":
					return "Shared table set"
		"alba_house_rest_interact":
			return "Rest — Chapter 1 close (candidate)"
		"enter_briarford_zone":
			return "Briarford"
	return ""


## Consequence toast: slide+fade in, hold, fade out (tween). The
## world marker (see _set_marker) keeps the consequence visible
## after this fades; the toast is the moment-of-choice read.
func show_consequence(text: String) -> void:
	if text == "":
		return
	consequence_text = text
	juice_events.append("toast:" + text)
	if _toast_label == null or not is_inside_tree():
		return
	if _toast_tween != null and _toast_tween.is_valid():
		_toast_tween.kill()
	_toast_label.text = text
	_toast_label.position = Vector2(290, 156)
	_toast_label.modulate.a = 0.0
	_toast_tween = create_tween()
	_toast_tween.set_parallel(true)
	_toast_tween.tween_property(_toast_label, "position:y", 176.0, 0.28) \
		.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	_toast_tween.tween_property(_toast_label, "modulate:a", 1.0, 0.18)
	_toast_tween.set_parallel(false)
	_toast_tween.tween_interval(2.2)
	_toast_tween.tween_property(_toast_label, "modulate:a", 0.0, 0.45)


func _pulse(label: Label) -> void:
	if label == null or not is_inside_tree():
		return
	label.pivot_offset = Vector2(0, 14)
	label.scale = Vector2.ONE
	var tw := create_tween()
	tw.tween_property(label, "scale", Vector2(1.14, 1.14), 0.09)
	tw.tween_property(label, "scale", Vector2.ONE, 0.20) \
		.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func _pop_node(node: CanvasItem) -> void:
	if node == null or not is_inside_tree():
		return
	node.set("scale", Vector2(0.6, 0.6))
	var tw := create_tween()
	tw.tween_property(node, "scale", Vector2(1.08, 1.08), 0.14) \
		.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(node, "scale", Vector2.ONE, 0.10)


func _shake_camera(amount: float) -> void:
	juice_events.append("shake")
	if _town == null or not is_inside_tree():
		return
	var camera: Camera2D = _town.camera
	if camera == null:
		return
	var tw := create_tween()
	for offset in [Vector2(amount, -amount * 0.6),
			Vector2(-amount * 0.7, amount * 0.5), Vector2.ZERO]:
		tw.tween_property(camera, "offset", offset, 0.045)


func _on_blade_hit_landed(_target_id: StringName, amount: float,
		hitstop: float) -> void:
	juice_events.append("hitstop")
	_shake_camera(5.0)
	var target: Node2D = boss_dummy if _boss_active else pocket_dummy
	if target != null and target.visible:
		_pop_node(target)
		_spawn_damage_number(target.position + Vector2(0, -120), amount)
	if _hitstop_active or not is_inside_tree():
		return
	_hitstop_active = true
	Engine.time_scale = 0.10
	var tw := create_tween()
	tw.set_ignore_time_scale(true)
	tw.tween_interval(clampf(hitstop, 0.02, 0.06))
	tw.tween_callback(func() -> void:
		Engine.time_scale = 1.0
		_hitstop_active = false)


func _on_player_health_changed(current: float, maximum: float) -> void:
	if current >= maximum:
		return
	juice_events.append("player_hurt")
	_shake_camera(7.0)
	if _hp_label != null:
		_pulse(_hp_label)
	if _player != null and is_inside_tree():
		_player.modulate = Color(1.5, 0.55, 0.55)
		var tw := create_tween()
		tw.tween_property(_player, "modulate", Color.WHITE, 0.28)


func _spawn_damage_number(pos: Vector2, amount: float) -> void:
	damage_numbers_spawned += 1
	juice_events.append("damage_number")
	if _ysort == null or not is_inside_tree():
		return
	var label := Label.new()
	label.text = str(int(amount))
	label.position = pos + Vector2(-20, 0)
	label.z_index = 60
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	label.add_theme_font_size_override("font_size", 30)
	label.add_theme_color_override("font_color",
		Color(1.0, 0.88, 0.45))
	label.add_theme_color_override("font_shadow_color",
		Color(0, 0, 0, 0.9))
	_ysort.add_child(label)
	var tw := create_tween()
	tw.set_parallel(true)
	tw.tween_property(label, "position:y", pos.y - 64.0, 0.55) \
		.set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_property(label, "modulate:a", 0.0, 0.55)
	tw.set_parallel(false)
	tw.tween_callback(label.queue_free)
