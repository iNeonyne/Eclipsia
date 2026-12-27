extends Node2D
## Eclipsia — West greybox (Godot port, Gate 1A shape): Western Awakening
## Battlefield -> banner road -> corrupted remnant boss arena -> Briarford.
##
## Level grammar (level_design skill, greybox first):
## - Metrics from the real controller: Elyra speed 235, dash ~102 px,
##   foot radius 14, attack radius 96. Road width 110, gate openings >= 180,
##   arena diameter ~620, corridors sized in multiples of those numbers.
## - Critical path is one legible eastward road with route markers and
##   navy banners; the golden shrine (landmark, light beam) orients the
##   battlefield, the Briarford gate orients the east end.
## - Intensity sawtooth: quiet spawn/crater -> shrine breather -> first
##   remnant -> road pair -> boss climax -> Briarford breather/sanctuary.
## - Foot-box collision on every blocking prop (base rectangle only) and
##   foot-Y sorting: all actors/props/sanctuaries are children of the
##   y-sorted _world container with origin at the foot line.
## - Diegetic borders, no invisible walls where feasible: north cliff band,
##   south corruption/rubble band, west ruined wall, east Briarford gate
##   wall, and a corruption barrier sealing Briarford until the boss falls.
##   Every collision rectangle matches a drawn band/prop. The Rect2 bounds
##   clamp on actors is a safety net only, outside the diegetic borders.
## - Canon caps: <= 6 live enemies (roster below), <= 3 simultaneous
##   telegraphs (token pool here), telegraph windup floor 0.45 s and
##   drawn shape = strike shape (corrupted_remnant.gd).
## - Death -> last rested/discovered sanctuary; resting heals, sets the
##   respawn sanctuary and discovers it; resting again at full HP with
##   another sanctuary discovered fast-travels there (stub, no menu yet).
## - Integrator wiring: SaveGame loads at start (sanctuary/HP/form/flags;
##   boss-cleansed flag reopens the Briarford barrier) and saves on
##   sanctuary rest, boss cleanse, dialogue choice and dialogue finish.
##   DialogueBox plays the Chapter 1 main chain from world events
##   (see _play_main_sequence call sites + DialogueTriggerRegistry
##   gating from data/dialogue/triggers_ch1.json), disables touch
##   while open, and its choice `sets` are
##   applied to the save state here. The Second Bowl side quest is
##   wired the same way through SecondBowlQuest: every dialogue
##   finish goes through its on_dialogue_finished (meal-skip retry
##   marks nothing seen and sets no flags), side sequences start
##   only through _play_side_sequence (can_start_sequence gate),
##   conditional progress/abandon/reaccept bundles play as single
##   select_*_line() lines via start_line, and greybox interact
##   points cover Alba talk, the pot, Millow/ford deliveries, the
##   cart and the shared table. HUD form label follows
##   Elyra.form_changed. Autotest/greybox runs never read or write the
##   real user save and never auto-start dialogue (it pauses the tree),
##   so headless checks stay deterministic and cannot eat progress.

const ElyraScene := preload("res://scripts/elyra.gd")
const RemnantScene := preload("res://scripts/corrupted_remnant.gd")
const SanctuaryScene := preload("res://scripts/sanctuary.gd")
const HudScene := preload("res://scripts/hud.gd")
const TouchScene := preload("res://scripts/touch_controls.gd")
const DialogueScene := preload("res://scripts/dialogue.gd")
const SaveScene := preload("res://scripts/save_game.gd")
const AutotestScene := preload("res://scripts/autotest.gd")
const WestWorldScene := preload("res://scenes/world/west_battlefield_briarford.tscn")
const DialogueRegistryScene := preload(
	"res://scripts/ui/dialogue_trigger_registry.gd")
const AudioScene := preload("res://scripts/audio/audio_wiring.gd")
const PortraitOverlayScene := preload(
	"res://scripts/ui/portrait_dialogue_overlay.gd")
const NpcScene := preload("res://scripts/ui/npc_dialogue_trigger.gd")

## ShardForms.Form index -> save/HUD form id (save_game FORMS / hud names).
const FORM_IDS: Array[String] = ["dual_blades", "sword", "scythe"]
## SaveGame's default sanctuary id predates the greybox ids; both mean
## the western shrine. New saves always write the greybox id.
const LEGACY_SANCTUARY_IDS := {"western_awakening": "western_shrine"}

const TILE_W := 96.0
const TILE_H := 48.0
const WORLD_RECT := Rect2(0.0, 0.0, 3400.0, 1500.0)
const ACTOR_BOUNDS := Rect2(40.0, 40.0, 3320.0, 1420.0)
const MAX_ENEMIES := 6
const MAX_SIMULTANEOUS_TELEGRAPHS := 3
const SPAWN_POS := Vector2(380.0, 860.0)
const SHRINE_POS := Vector2(620.0, 560.0)
const BRIARFORD_SANCTUARY_POS := Vector2(2920.0, 620.0)
const BOSS_POS := Vector2(2100.0, 700.0)
## Chapter 1 main-dialogue greybox trigger points. Nia/Maren/Alba
## cast NPCs stand at the meet/meal points (prompt + visual only;
## interact dispatch stays here); close is a labelled house point.
## Millow/Veywatch are not built settlements —
## their early-arrival sequences hang off labelled road turnoffs
## (candidate wiring, settlements themselves are later world work).
const FOUND_POS := Vector2(1150.0, 700.0) ## Nia & Maren, banner road.
const ALBA_KITCHEN_POS := Vector2(2960.0, 840.0) ## Briarford plaza.
const ALBA_HOUSE_POS := Vector2(3100.0, 960.0) ## Briarford house.
const MILLOW_TURNOFF_POS := Vector2(1550.0, 1120.0)
const VEYWATCH_TURNOFF_POS := Vector2(1700.0, 380.0)
const DIALOGUE_INTERACT_RADIUS := 150.0
## Second Bowl greybox interact points. Alba talk reuses her kitchen
## (meal point first, side talk after the meal is seen); the pot and
## shared table are separate Briarford points so progress talk, pot
## take and sit never fight over one radius. Millow delivery hangs
## off the Millow turnoff and the ford camp/cart are labelled road
## proxies south of the banner road — Millow/ford settlements are
## later world work, exactly like the early-arrival turnoffs above.
const ALBA_POT_POS := Vector2(2850.0, 920.0) ## Pot by Alba's fire.
const SHARED_TABLE_POS := Vector2(3130.0, 800.0) ## Sit / complete.
const FORD_CAMP_POS := Vector2(1850.0, 1120.0) ## Trader delivery.
const CART_POS := Vector2(2020.0, 1120.0) ## Stuck cart, push home.
const SIDE_INTERACT_RADIUS := 120.0
## Displayed-objective text per SecondBowlQuest OBJ_* id (data text).
const SECOND_BOWL_OBJECTIVES := {
	SecondBowlQuest.OBJ_POT: "take Alba's pot",
	SecondBowlQuest.OBJ_MILLOW: "carry a bowl to the repairers at Millow",
	SecondBowlQuest.OBJ_FORD: "carry a bowl to the trader at the ford",
	SecondBowlQuest.OBJ_CART: "push the cart back to Briarford",
	SecondBowlQuest.OBJ_SIT: "sit and eat at the shared table",
}
const FIRST_FIGHT_RADIUS := 340.0 ## Enter first remnant's ground.
const BOSS_INTRO_RADIUS := 380.0 ## Enter remnant arena ring.
const EARLY_ZONE_RADIUS := 170.0 ## Turnoff / settlement approach.
const ROAD_POINTS: Array[Vector2] = [
	Vector2(300.0, 860.0), Vector2(700.0, 780.0), Vector2(1150.0, 700.0),
	Vector2(1550.0, 760.0), Vector2(1850.0, 720.0), Vector2(2100.0, 760.0),
	Vector2(2450.0, 700.0), Vector2(2750.0, 720.0), Vector2(3050.0, 760.0),
]

var elyra: Elyra
var enemy: CorruptedRemnant ## First battlefield remnant (autotest contract).
var boss: CorruptedRemnant
var sanctuary: Sanctuary ## Western shrine (autotest contract).
var hud: Hud
var touch: TouchControls
var dialogue: DialogueBox
var save_game: SaveGame
var dialogue_registry: DialogueTriggerRegistry
var audio: AudioWiring
var portrait_overlay: PortraitDialogueOverlay
var npcs: Array[NpcDialogueTrigger] = []
var enemies: Array[CorruptedRemnant] = []
var sanctuaries: Array[Sanctuary] = []
var last_sanctuary: Sanctuary = null

var _world: Node2D ## Y-sorted container: actors, props, sanctuaries.
var _respawn_timer := 0.0
var _interact_hint_cooldown := 0.0
var _telegraph_holders: Array[Node] = []
var _enemy_respawn_timers: Dictionary = {} ## enemy -> seconds left
var _boss_barrier: Node2D = null
var _west_world: WestWorld = null ## TileMapLayer ground/props (B-03/B-08).
var _zone_name := ""
var _test_mode := false ## Autotest/greybox: no real save IO, no auto-dialogue.
var _session_start_msec := 0 ## For save playtime_sec accumulation.
## Alba two-talk flows: a deferred offer first replays the reoffer
## progress line, the next talk re-presents the offer choice; an
## abandoned quest first plays its abandon line, the next talk
## re-accepts. Session-only, so neither state can ever strand.
var _alba_reoffer_shown := false
var _alba_abandon_shown := false


func _ready() -> void:
	y_sort_enabled = true
	randomize()
	_test_mode = _is_autotest_requested() or _is_greybox_check_requested()
	_session_start_msec = Time.get_ticks_msec()
	_world = Node2D.new()
	_world.name = "WorldYSorted"
	_world.y_sort_enabled = true
	add_child(_world)

	_build_west_world()
	_build_actors()

	hud = HudScene.new()
	add_child(hud)
	hud.bind(elyra)
	var touch_layer := CanvasLayer.new()
	touch_layer.layer = 20
	add_child(touch_layer)
	touch = TouchScene.new()
	touch_layer.add_child(touch)
	touch.action_pressed.connect(elyra.buffer_action)

	# Save + dialogue nodes exist in every mode (autotest exercises their
	# data/self-tests); only real play reads/writes the user save.
	save_game = SaveScene.new()
	add_child(save_game)
	dialogue_registry = DialogueRegistryScene.new()
	# Dawnbrand is locked from spawn: sanctuary resonance (ch1_sanctuary)
	# is its only unlock (canon Ch.1). _load_save_at_start re-unlocks it
	# for saves that already carry the resonance flag.
	_apply_dawnbrand_unlock()
	dialogue = DialogueScene.new()
	add_child(dialogue) ## CanvasLayer 30, above touch (20) and HUD (10).
	dialogue.dialogue_started.connect(_on_dialogue_started)
	dialogue.choice_made.connect(_on_dialogue_choice)
	dialogue.dialogue_finished.connect(_on_dialogue_finished)
	# Cast/Audio/UI integration (candidate): audio buses/cues + dialogue
	# ducking, nameplate-only overlay for speakers without portrait art
	# (DialogueBox owns the internal portrait slot), NPC cast at the
	# authored dialogue points. Listening/device verdicts NOT RUN.
	audio = AudioScene.new()
	add_child(audio)
	audio.bind_dialogue(dialogue)
	# HUD finds AudioWiring via audio_manager group (single volume path).
	portrait_overlay = PortraitOverlayScene.new()
	portrait_overlay.nameplate_only = true
	add_child(portrait_overlay)
	portrait_overlay.bind(dialogue)
	_build_cast_npcs()
	_build_second_bowl_points()
	if not _test_mode:
		audio.play_ambience("amb_battlefield")
		audio.play_music("music_explore")

	elyra.attack_performed.connect(_on_elyra_strike)
	elyra.skill_performed.connect(_on_elyra_strike)
	elyra.interact_requested.connect(_on_interact)
	elyra.died.connect(_on_elyra_died)
	elyra.form_changed.connect(_on_form_changed)
	elyra.switch_denied.connect(_on_switch_denied)
	hud.set_form(FORM_IDS[elyra.forms.current_form])
	hud.set_objective("Objective: reach the golden shrine sanctuary")
	hud.show_message("Western Awakening Battlefield — follow the shrine light", 4.0)
	queue_redraw()

	if _is_greybox_check_requested():
		call_deferred("_run_greybox_check")
	elif _is_autotest_requested():
		var autotest: Node = AutotestScene.new()
		add_child(autotest)
		autotest.call_deferred("run", self)
	else:
		_load_save_at_start()


func _is_autotest_requested() -> bool:
	return "--autotest" in OS.get_cmdline_user_args() \
		or "--autotest" in OS.get_cmdline_args()


func _is_greybox_check_requested() -> bool:
	return "--greybox-check" in OS.get_cmdline_user_args() \
		or "--greybox-check" in OS.get_cmdline_args()


# --- Save / dialogue / HUD-form wiring --------------------------------------

## Load at start (real play only): apply sanctuary, HP, form and flags,
## then play the wake sequence unless it was already seen. A missing or
## corrupt save yields SaveGame's fresh default (source "default").
func _load_save_at_start() -> void:
	var result := save_game.load_now()
	var state: Dictionary = save_game.state
	var loaded_sanctuary := _sanctuary_by_id(String(state.get("sanctuary_id", "")))
	if loaded_sanctuary != null:
		last_sanctuary = loaded_sanctuary
	# Normalise the id we will write back (legacy default -> greybox id).
	state["sanctuary_id"] = String(last_sanctuary.sanctuary_id)
	if String(result["source"]) != "default":
		last_sanctuary.mark_discovered()
		# Restore every saved fast-travel destination, not just the
		# respawn sanctuary (restore emits no `discovered` signal:
		# loading is not discovering).
		for s in sanctuaries:
			s.restore_discovered(save_game.discovered_sanctuaries())
		elyra.position = last_sanctuary.respawn_point()
		elyra.velocity = Vector2.ZERO
		elyra.reset_physics_interpolation()
		_snap_camera()
		var saved_hp := clampf(float(state.get("hp", Elyra.MAX_HP)), 0.0, Elyra.MAX_HP)
		elyra.hp = saved_hp if saved_hp > 0.0 else Elyra.MAX_HP
		elyra.health_changed.emit(elyra.hp, Elyra.MAX_HP)
		hud.show_message("Loaded — %s" % last_sanctuary.display_name, 3.0)
	# Form: only restore a form that is actually unlocked (canon gating;
	# a hand-edited save must not grant Sword/Scythe early).
	var form_index := FORM_IDS.find(String(state.get("form", "dual_blades")))
	if form_index >= 0 and elyra.forms.is_form_unlocked(form_index):
		elyra.forms.current_form = form_index
	hud.set_form(FORM_IDS[elyra.forms.current_form])
	# Legacy saves set flag_region_west_open on boss death, before the
	# first meal. Correct the order on load: west opens only after the
	# meal (ch1_briarford finish); the barrier itself keys off the
	# boss-defeated flag / seen outro, so clearing it reseals nothing.
	if save_game.get_flag("flag_region_west_open") \
			and not save_game.get_flag("flag_first_meal_done"):
		save_game.set_flag("flag_region_west_open", false)
	# Inverse legacy hole: a save whose first meal finished before
	# west-open was wired (or was interrupted between the two) has
	# meal done but west shut, and the meal can never re-fire to
	# open it — a soft-lock. The meal is west-open's only gate, so
	# a completed meal opens the west on load.
	if save_game.get_flag("flag_first_meal_done") \
			and not save_game.get_flag("flag_region_west_open"):
		save_game.set_flag("flag_region_west_open", true)
	if save_game.get_flag("flag_remnant_boss_defeated") \
			or save_game.get_flag("flag_region_west_open") \
			or _seen_dialogue().has("ch1_boss_outro"):
		_apply_boss_cleansed()
	_apply_dawnbrand_unlock()
	# Pre-staging saves: cart_home already implies the trader rode
	# with the cart and the repairer walked in (quest data staging),
	# so backfill both presence flags instead of stranding the sit.
	var bowl := SecondBowlQuest.quest(save_game.state)
	if bool(bowl.get("cart_home", false)) \
			and String(bowl.get("state", "")) == "active":
		save_game.set_flag("npc_trader_at_briarford", true)
		save_game.set_flag("npc_repairer_at_briarford", true)
	# A save loaded mid-quest shows the quest objective, not the
	# fresh-start shrine objective (no-op when not offered/complete).
	_refresh_second_bowl_objective()
	# Boss cleansed before naming (basic chain can kill it early):
	# the outro was gated at death and would otherwise never fire,
	# soft-locking meal/close. Replay it on load when it can fire.
	# Deferred so the first frame/HUD settle before the tree pauses.
	if bool(dialogue_registry.can_fire_main_sequence(
			"ch1_boss_outro", _seen_dialogue(), _quest_flags())["ok"]):
		_play_main_sequence.call_deferred("ch1_boss_outro")
	else:
		_play_main_sequence.call_deferred("ch1_wake")


func _sanctuary_by_id(id: String) -> Sanctuary:
	var wanted := String(LEGACY_SANCTUARY_IDS.get(id, id))
	for s in sanctuaries:
		if String(s.sanctuary_id) == wanted:
			return s
	return null


func _seen_dialogue() -> Array:
	return save_game.state.get("seen_dialogue", [])


func _quest_flags() -> Dictionary:
	return save_game.state.get("quest_flags", {})


## Dawnbrand Arc (Dual skill slot 0) unlocks only at sanctuary
## resonance. Locked = zero unlocked Dual skills; basic chain stays.
func _apply_dawnbrand_unlock() -> void:
	var unlocked := save_game != null and (
		save_game.get_flag("flag_dawnbrand_resonance_done")
		or _seen_dialogue().has("ch1_sanctuary"))
	elyra.forms.unlocked_skill_count[0] = 1 if unlocked else 0


func dawnbrand_unlocked() -> bool:
	return elyra.forms.is_skill_unlocked(0, 0)


## Single entry point for every Chapter 1 main sequence. Each sequence
## has a literal call site at its world event (coverage-tested in
## tests/gdscript/test_dialogue_trigger_coverage.gd + autotest);
## gating (once-only, requires/forbids flags) comes from the writer
## trigger contract via DialogueTriggerRegistry. Returns true only if
## dialogue actually started. Test mode never starts dialogue (it
## pauses the tree), so headless checks stay deterministic.
func _play_main_sequence(sequence_id: String) -> bool:
	if _test_mode or dialogue == null or dialogue.is_active():
		return false
	var verdict := dialogue_registry.can_fire_main_sequence(
		sequence_id, _seen_dialogue(), _quest_flags())
	if not bool(verdict["ok"]):
		return false
	return dialogue.start_sequence(sequence_id)


## Single entry point for Second Bowl sequences. Gating is the quest
## logic's can_start_sequence (play window, pot/delivery/cart state);
## the conditional progress/abandon_reaccept bundles are refused
## there and must go through _play_side_line instead. Literal call
## sites at each interact point are coverage-tested like the main
## chain. Test mode never starts dialogue (it pauses the tree).
func _play_side_sequence(sequence_id: String) -> bool:
	if _test_mode or dialogue == null or dialogue.is_active():
		return false
	var verdict := SecondBowlQuest.can_start_sequence(
		save_game.state, sequence_id)
	if not bool(verdict["ok"]):
		return false
	return dialogue.start_sequence(sequence_id)


## One conditional Second Bowl line (progress/abandon/reaccept/bark)
## selected by SecondBowlQuest.select_*_line, never a whole bundle.
func _play_side_line(line_id: String) -> bool:
	if _test_mode or dialogue == null or dialogue.is_active() \
			or line_id == "":
		return false
	return dialogue.start_line(line_id)


## Greybox interact points by role (autotest drives _on_interact
## from these instead of duplicating coordinates).
func second_bowl_points() -> Dictionary:
	return {
		"alba": ALBA_KITCHEN_POS, "pot": ALBA_POT_POS,
		"millow": MILLOW_TURNOFF_POS, "ford": FORD_CAMP_POS,
		"cart": CART_POS, "table": SHARED_TABLE_POS,
	}


## HUD objective from live quest state. Returns false when the quest
## has no claim on the objective (not offered / complete), so main
## chain objectives (meal, close) are never overwritten by it.
func _refresh_second_bowl_objective() -> bool:
	var qstate := String(SecondBowlQuest.quest(save_game.state) \
		.get("state", "not_offered"))
	match qstate:
		"offered":
			hud.set_objective(
				"Objective: Alba's pot — talk to Sister Alba in Briarford")
		"abandoned":
			hud.set_objective(
				"Objective: talk to Sister Alba to take up her pot again")
		"active":
			var texts: Array[String] = []
			for obj_id: String in SecondBowlQuest.displayed_objectives(
					save_game.state):
				texts.append(String(SECOND_BOWL_OBJECTIVES.get(obj_id, obj_id)))
			if texts.is_empty():
				return false
			hud.set_objective("Objective: " + " / ".join(texts))
		_:
			return false
	return true


## Write the current progress. `at` is the sanctuary the save respawns
## at; HP/form/flags are read live. No-op success in test mode so
## autotest/greybox can never overwrite a real save.
func _persist_save(at: Sanctuary = null) -> bool:
	var s := at if at != null else last_sanctuary
	var state: Dictionary = save_game.state
	# Respawn sanctuary + discovered set go through SaveGame's API
	# (keeps sanctuary_id/sanctuary_pos keys and the invariant that
	# the respawn sanctuary is in discovered_sanctuaries).
	save_game.set_respawn_sanctuary(String(s.sanctuary_id),
		s.respawn_point())
	for sanctuary in sanctuaries:
		if sanctuary.is_discovered:
			save_game.discover_sanctuary(String(sanctuary.sanctuary_id))
	state["hp"] = elyra.hp
	state["max_hp"] = Elyra.MAX_HP
	state["form"] = FORM_IDS[elyra.forms.current_form]
	var now := Time.get_ticks_msec()
	state["playtime_sec"] = float(state.get("playtime_sec", 0.0)) \
		+ float(now - _session_start_msec) / 1000.0
	_session_start_msec = now
	if _test_mode:
		return true
	var result := save_game.save_now()
	if not bool(result["ok"]):
		push_warning("Save failed: " + String(result["error"]))
		hud.show_message("Save failed — progress kept in memory only", 3.5)
	return bool(result["ok"])


func _on_dialogue_started(_sequence_id: String) -> void:
	touch.set_enabled(false) ## Dialogue taps advance text, never the stick.
	elyra.touch_move = Vector2.ZERO
	elyra.clear_input_buffer()


func _on_dialogue_finished(sequence_id: String, skipped: bool) -> void:
	touch.set_enabled(true)
	elyra.clear_input_buffer() ## The closing tap/key must not fire interact.
	# Every finish goes through the Second Bowl hook first: it marks
	# seen itself, sets flag_first_meal_done on the meal, applies
	# delivery/cart/complete state, journal+codex unlocks and the
	# once-only reward. A meal skipped before first viewing returns
	# retry: nothing is marked seen, no sets_on_finish flag is
	# applied and the west does not open — the meal interact at
	# Alba's kitchen simply re-offers until it is actually watched.
	var quest_result := {"ok": true, "retry": false}
	if sequence_id != "":
		quest_result = SecondBowlQuest.on_dialogue_finished(
			save_game.state, sequence_id, skipped)
	if bool(quest_result.get("retry", false)):
		hud.show_message(
			"The meal waits — sit with Alba and hear her out", 3.5)
		hud.set_objective("Objective: enter Briarford — find Alba's kitchen")
		_persist_save() ## Seen/flags untouched; other progress kept.
		return
	if not bool(quest_result.get("ok", false)):
		# Refused finish (retired play window, conditional bundle, or
		# a beat whose gate never opened): no seen marking and no
		# sets_on_finish, so a refused scene can never fake flags,
		# journal/codex unlocks or the reward.
		_refresh_second_bowl_objective()
		_persist_save()
		return
	# Authored chain flags (triggers_ch1.json sets_on_finish). Applied
	# on skip too: skipping a scene must never soft-lock progression.
	for flag_v: Variant in dialogue_registry.sets_on_finish(sequence_id):
		save_game.set_flag(String(flag_v), true)
	match sequence_id:
		"ch1_wake":
			hud.set_objective(
				"Objective: east along the banner road")
		"ch1_first_fight":
			hud.set_objective(
				"Objective: east along the banner road — someone is out there")
		"ch1_found":
			# Resonance trigger is resting at the western shrine;
			# guidance must send Elyra back west, not on to the boss.
			hud.set_objective(
				"Objective: walk with Nia and Maren — rest at the western shrine sanctuary")
		"ch1_boss_intro":
			hud.set_objective(
				"Objective: cleanse the corrupted remnant")
		"ch1_sanctuary":
			# Resonance is the Dawnbrand unlock; naming follows at once.
			_apply_dawnbrand_unlock()
			hud.show_message("Dawnbrand Arc awakened", 3.0)
			hud.set_objective("Objective: follow the banner road east")
			_play_main_sequence.call_deferred("ch1_naming")
		"ch1_naming":
			if save_game.get_flag("flag_remnant_boss_defeated") \
					and not _seen_dialogue().has("ch1_boss_outro"):
				# Boss fell before naming: its outro was gated at
				# death. Chain it now or meal/close soft-lock.
				_play_main_sequence.call_deferred("ch1_boss_outro")
			else:
				hud.set_objective(
					"Objective: cleanse the corrupted remnant east")
		"ch1_boss_outro":
			# Boss flags only. flag_region_west_open is NOT set here:
			# the west opens after the first meal, not the boss kill.
			hud.set_objective(
				"Objective: enter Briarford — find Alba's kitchen")
		"ch1_briarford":
			# First meal done (flag set above) — only now does the
			# west open (Second Bowl / region gate reads this flag).
			save_game.set_flag("flag_region_west_open", true)
			hud.set_objective("Objective: rest at Alba's house")
		"ch1_close":
			hud.set_objective("Objective: the west is open — explore")
			# An in-progress Second Bowl keeps its objective past the
			# chapter close beat (play window is still chapter 1).
			_refresh_second_bowl_objective()
		"sq_second_bowl_offer":
			# Skip-as-defer and defer choice land in offered; accept
			# lands in active. Either way the objective follows state.
			_alba_reoffer_shown = false
			_refresh_second_bowl_objective()
		"sq_second_bowl_millow", "sq_second_bowl_ford":
			hud.show_message("A door fed — the pot is lighter", 3.0)
			_refresh_second_bowl_objective()
		"sq_second_bowl_cart":
			# Staging truth for the complete scene (quest data):
			# trader travels with the cart, repairer walks in during
			# the push. Flags now; visible NPC actors are later
			# world/art work, speakers never teleport in dialogue.
			save_game.set_flag("npc_trader_at_briarford", true)
			save_game.set_flag("npc_repairer_at_briarford", true)
			hud.show_message("The cart is home in Briarford", 3.0)
			_refresh_second_bowl_objective()
		"sq_second_bowl_complete":
			hud.show_message(
				"The shared table stays set outside Alba's kitchen", 4.0)
			hud.set_objective("Objective: the west is open — explore")
	_persist_save()


## Apply a choice option's `sets` (dialogue UI never writes state).
## Known shapes: quest_state/objective_index/pot/delivered_*/cart_home
## go to the Second Bowl quest dict (validated by SaveGame), bool keys
## become quest flags, chapter/form/sanctuary_id set top-level fields.
## Public so the autotest can exercise it without pausing the tree.
func apply_choice_sets(sets: Dictionary) -> void:
	var quest: Dictionary = save_game.quest_state().duplicate()
	var quest_dirty := false
	for key: String in sets:
		var value: Variant = sets[key]
		match key:
			"quest_state":
				quest["state"] = String(value)
				quest_dirty = true
			"objective_index":
				quest["objective_index"] = int(value)
				quest_dirty = true
			"pot":
				quest["pot"] = String(value)
				quest_dirty = true
			"delivered_millow", "delivered_ford", "cart_home":
				quest[key] = bool(value)
				quest_dirty = true
			"chapter":
				save_game.state["chapter"] = int(value)
			"form", "sanctuary_id":
				save_game.state[key] = String(value)
			_:
				if typeof(value) == TYPE_BOOL:
					save_game.set_flag(key, bool(value))
				else:
					push_warning("Dialogue choice set ignored (unknown key): " + key)
	if quest_dirty:
		save_game.set_quest_state(quest)


func _on_dialogue_choice(_choice_id: String, option_id: String,
		sets: Dictionary) -> void:
	# Second Bowl accept/defer go through the quest logic, not raw
	# sets: accept also unlocks the accept journal lines, and a
	# refused transition (retired window) must not be faked by sets.
	match option_id:
		"dlg_sq_west_second_bowl_choice_accept":
			SecondBowlQuest.accept(save_game.state)
			_alba_reoffer_shown = false
			_refresh_second_bowl_objective()
		"dlg_sq_west_second_bowl_choice_defer":
			SecondBowlQuest.defer(save_game.state)
			_alba_reoffer_shown = false
			_refresh_second_bowl_objective()
		_:
			apply_choice_sets(sets)
	_persist_save()


func _on_form_changed(form: int) -> void:
	if form >= 0 and form < FORM_IDS.size():
		hud.set_form(FORM_IDS[form])
		save_game.state["form"] = FORM_IDS[form] ## Persisted at next save.


func _on_switch_denied(reason: String) -> void:
	if not _test_mode and audio != null:
		audio.play_cue("ui_denied")
	hud.show_message("Form switch unavailable: %s" % reason, 2.0)


## Boss already cleansed in a previous session: stay dead, barrier open.
func _apply_boss_cleansed() -> void:
	boss.hp = 0.0
	boss.state = CorruptedRemnant.State.DEAD
	boss.velocity = Vector2.ZERO
	if _boss_barrier != null:
		_boss_barrier.queue_free()
		_boss_barrier = null
	# Objective follows the authored chain, not just the barrier:
	# a boss cleansed before naming still owes found/resonance.
	if save_game.get_flag("flag_ch1_close_done"):
		hud.set_objective("Objective: the west is open — explore")
	elif save_game.get_flag("flag_first_meal_done"):
		hud.set_objective("Objective: rest at Alba's house")
	elif _seen_dialogue().has("ch1_boss_outro"):
		hud.set_objective(
			"Objective: enter Briarford — find Alba's kitchen")
	elif save_game.get_flag("flag_ch1_found_done") \
			and not save_game.get_flag("flag_elyra_named"):
		hud.set_objective(
			"Objective: walk with Nia and Maren — rest at the western shrine sanctuary")
	elif not save_game.get_flag("flag_elyra_named"):
		hud.set_objective("Objective: east along the banner road")
	else:
		hud.set_objective(
			"Objective: enter Briarford and rest at its sanctuary")


# --- World construction -----------------------------------------------------

## TileMapLayer West/Briarford (scripts/world/) replaces the old polygon
## _draw ground + _build_borders_and_props/_build_sanctuaries (now dead,
## integrator cleanup). Props/sanctuaries/barrier foot-Y sort in _world
## against actors; anchors unchanged (spawn/shrine/boss/Briarford).
func _build_west_world() -> void:
	_west_world = WestWorldScene.instantiate() as WestWorld
	_west_world.actor_container = _world
	add_child(_west_world) ## _ready builds tiles/props/blockers/sanctuaries.
	for s in _west_world.sanctuaries:
		sanctuaries.append(s as Sanctuary)
	sanctuary = sanctuaries[0]
	last_sanctuary = sanctuary
	_boss_barrier = _west_world.barrier


func _build_sanctuaries() -> void:
	sanctuary = _make_sanctuary(&"western_shrine",
		"Western Shrine Sanctuary", SHRINE_POS)
	_make_sanctuary(&"briarford", "Briarford Sanctuary", BRIARFORD_SANCTUARY_POS)
	last_sanctuary = sanctuary


func _make_sanctuary(id: StringName, label: String, pos: Vector2) -> Sanctuary:
	var s: Sanctuary = SanctuaryScene.new()
	s.sanctuary_id = id
	s.display_name = label
	s.position = pos
	_world.add_child(s)
	sanctuaries.append(s)
	return s


## Candidate cast at authored dialogue points (writer positions):
## Nia+Maren at FOUND_POS, Alba at her kitchen. Interact still routes
## through _on_interact/_play_main_sequence gating; NPCs are visual +
## prompt only here, never state writers.
func _build_cast_npcs() -> void:
	for spec: Array in [
			["nia", "meet_nia_maren", FOUND_POS + Vector2(-70.0, 20.0), FOUND_POS],
			["maren", "meet_nia_maren", FOUND_POS + Vector2(70.0, 20.0), FOUND_POS],
			["alba", "first_meal", ALBA_KITCHEN_POS, ALBA_KITCHEN_POS]]:
		var npc: NpcDialogueTrigger = NpcScene.new()
		npc.setup(String(spec[0]), String(spec[1]), dialogue_registry)
		npc.position = spec[2]
		# Prompt truth = interact truth: same centre + radius as
		# _on_interact, story-gated in _update_cast_prompts.
		npc.prompt_anchor = spec[3]
		npc.interact_radius = DIALOGUE_INTERACT_RADIUS
		_world.add_child(npc)
		npcs.append(npc)


## Second Bowl greybox interact markers (labels, like the main
## points; Alba herself is the cast NPC at her kitchen). The old
## _build_borders_and_props labels are dead since WestWorld landed,
## so these live here. Dispatch is in _try_second_bowl_interact.
func _build_second_bowl_points() -> void:
	_add_label("Alba's pot — USE / E", ALBA_POT_POS + Vector2(0.0, -60.0))
	_add_label("Shared table — sit USE / E",
		SHARED_TABLE_POS + Vector2(0.0, -60.0))
	_add_label("Millow repairer door — USE / E",
		MILLOW_TURNOFF_POS + Vector2(0.0, -60.0))
	_add_label("Ford trader camp — USE / E", FORD_CAMP_POS + Vector2(0.0, -60.0))
	_add_label("Stuck cart — USE / E", CART_POS + Vector2(0.0, -60.0))


## Prompt only when the sequence can actually fire now; one prompt
## for the Nia+Maren pair (nearest), Alba only at meal reachability.
func _update_cast_prompts() -> void:
	if dialogue_registry == null or save_game == null:
		return
	var found_ok := bool(dialogue_registry.can_fire_main_sequence(
		"ch1_found", _seen_dialogue(), _quest_flags())["ok"])
	var meal_ok := bool(dialogue_registry.can_fire_main_sequence(
		"ch1_briarford", _seen_dialogue(), _quest_flags())["ok"])
	for npc in npcs:
		match npc.npc_id:
			"nia":
				npc.prompt_enabled = found_ok and \
					elyra.position.x <= FOUND_POS.x
			"maren":
				npc.prompt_enabled = found_ok and \
					elyra.position.x > FOUND_POS.x
			"alba":
				# Meal first, then Second Bowl talk/barks share the
				# kitchen point — prompt must stay truthful after
				# the meal, not vanish while Alba is talkable.
				npc.prompt_enabled = meal_ok or (
					save_game.get_flag("flag_first_meal_done")
					and not SecondBowlQuest.is_retired(save_game.state))


func _build_actors() -> void:
	elyra = ElyraScene.new()
	elyra.position = SPAWN_POS
	elyra.bounds = ACTOR_BOUNDS
	# Maker A's CameraRig (child of Elyra) follows with deadzone/lookahead;
	# Main only tells it the authored world size before Elyra enters tree.
	elyra.set("camera_world_bounds", WORLD_RECT)
	_world.add_child(elyra)

	# Roster: 5 normal remnants + 1 boss = 6, the canon cap. Homes are
	# spaced so aggro pockets read as teach -> develop -> combine, and no
	# pocket overlaps the autotest arena (x 350-1100, y 280-520).
	enemy = _make_enemy(Vector2(980.0, 620.0), false, "Corrupted Remnant")
	_make_enemy(Vector2(900.0, 1020.0), false, "Corrupted Remnant")
	_make_enemy(Vector2(1450.0, 880.0), false, "Corrupted Remnant")
	_make_enemy(Vector2(1700.0, 520.0), false, "Corrupted Remnant")
	boss = _make_enemy(BOSS_POS, true, "Corrupted Battlefield Remnant")
	_make_enemy(Vector2(2620.0, 540.0), false, "Corrupted Remnant")
	assert(enemies.size() <= MAX_ENEMIES)


func _make_enemy(pos: Vector2, as_boss: bool, label: String) -> CorruptedRemnant:
	var e: CorruptedRemnant = RemnantScene.new()
	e.is_boss = as_boss
	e.display_name = label
	e.position = pos
	e.home_position = pos
	e.bounds = ACTOR_BOUNDS
	e.target = elyra
	e.telegraph_coordinator = self
	_world.add_child(e)
	enemies.append(e)
	e.died.connect(_on_enemy_died.bind(e))
	if as_boss:
		e.phase_changed.connect(_on_boss_phase_changed)
	return e


func _build_borders_and_props() -> void:
	# Diegetic perimeter: drawn bands in _draw() match these foot boxes.
	_add_blocker(Rect2(0.0, 0.0, 3400.0, 150.0), "NorthCliff") ## Cliff band.
	_add_blocker(Rect2(0.0, 1350.0, 3400.0, 150.0), "SouthCorruption") ## Rubble/corruption.
	_add_blocker(Rect2(0.0, 150.0, 70.0, 1200.0), "WestWall")
	_add_blocker(Rect2(3330.0, 150.0, 70.0, 1200.0), "EastGateWall")

	# Boss-arena east wall (x=2450) with a gate gap y 620-780 sealed by a
	# corruption barrier until the boss falls: diegetic gating to Briarford.
	_add_blocker(Rect2(2420.0, 150.0, 60.0, 470.0), "ArenaWallNorth")
	_add_blocker(Rect2(2420.0, 780.0, 60.0, 570.0), "ArenaWallSouth")
	for y in [260.0, 420.0, 580.0, 860.0, 1040.0, 1220.0]:
		_add_prop("res://assets/props/prop_wall_broken.png",
			Vector2(2450.0, y), 110.0, Vector2(110.0, 26.0))
	_boss_barrier = Node2D.new()
	_boss_barrier.name = "CorruptionBarrier"
	_boss_barrier.position = Vector2(2450.0, 780.0) ## Foot line at gap south edge.
	_world.add_child(_boss_barrier)
	var barrier_poly := Polygon2D.new()
	barrier_poly.polygon = PackedVector2Array([
		Vector2(-34.0, 0.0), Vector2(34.0, 0.0), Vector2(24.0, -160.0),
		Vector2(6.0, -118.0), Vector2(-8.0, -176.0), Vector2(-26.0, -128.0),
	])
	barrier_poly.color = Color(0.42, 0.12, 0.68, 0.88)
	_boss_barrier.add_child(barrier_poly)
	var barrier_body := StaticBody2D.new()
	var barrier_shape := CollisionShape2D.new()
	var barrier_rect := RectangleShape2D.new()
	barrier_rect.size = Vector2(60.0, 160.0)
	barrier_shape.shape = barrier_rect
	barrier_shape.position = Vector2(0.0, -80.0)
	barrier_body.add_child(barrier_shape)
	_boss_barrier.add_child(barrier_body)
	_add_label("Corruption seals the Briarford road", Vector2(2450.0, 560.0))

	# Road chokepoint gate at x=1250: funnel with a 220 px opening, no door.
	_add_prop("res://assets/props/prop_gate.png", Vector2(1250.0, 560.0),
		190.0, Vector2(150.0, 30.0))
	_add_prop("res://assets/props/prop_wall_broken.png", Vector2(1250.0, 940.0),
		110.0, Vector2(120.0, 26.0))
	_add_blocker(Rect2(1220.0, 150.0, 60.0, 300.0), "ChokepointNorth")
	_add_blocker(Rect2(1220.0, 980.0, 60.0, 370.0), "ChokepointSouth")

	# Battlefield dressing: crater at spawn, columns, banners, war remains.
	# Kept clear of the road centre and of the autotest arena.
	_add_prop("res://assets/props/prop_awakening_crater.png",
		Vector2(300.0, 920.0), 96.0, Vector2.ZERO, false)
	_add_prop("res://assets/props/prop_marble_column_tall.png",
		Vector2(470.0, 700.0), 190.0, Vector2(40.0, 20.0))
	_add_prop("res://assets/props/prop_marble_column_ruined.png",
		Vector2(820.0, 860.0), 120.0, Vector2(42.0, 20.0))
	_add_prop("res://assets/props/prop_marble_column_fallen.png",
		Vector2(760.0, 1060.0), 56.0, Vector2(110.0, 24.0))
	_add_prop("res://assets/props/prop_banner.png",
		Vector2(700.0, 700.0), 150.0, Vector2(26.0, 16.0))
	_add_prop("res://assets/props/prop_banner_broken.png",
		Vector2(1080.0, 820.0), 104.0, Vector2(26.0, 16.0))
	_add_prop("res://assets/props/prop_war_remains.png",
		Vector2(560.0, 1080.0), 64.0, Vector2(70.0, 20.0))
	_add_prop("res://assets/props/prop_spear_cluster.png",
		Vector2(1020.0, 1000.0), 96.0, Vector2(36.0, 18.0))
	_add_prop("res://assets/props/prop_tree_dead.png",
		Vector2(240.0, 620.0), 180.0, Vector2(36.0, 18.0))
	_add_prop("res://assets/props/prop_corruption_spike.png",
		Vector2(1120.0, 560.0), 118.0, Vector2(44.0, 20.0))

	# Banner road: route markers + banners are the breadcrumb grammar.
	for pos: Vector2 in [Vector2(1150.0, 620.0), Vector2(1550.0, 840.0),
			Vector2(1850.0, 640.0), Vector2(2620.0, 800.0)]:
		_add_prop("res://assets/props/prop_route_marker.png", pos,
			120.0, Vector2(34.0, 18.0))
	for pos: Vector2 in [Vector2(1400.0, 640.0), Vector2(1720.0, 860.0),
			Vector2(1980.0, 560.0), Vector2(2280.0, 880.0)]:
		_add_prop("res://assets/props/prop_banner.png", pos,
			150.0, Vector2(26.0, 16.0))
	_add_prop("res://assets/props/prop_tree_sage.png",
		Vector2(1580.0, 560.0), 170.0, Vector2(40.0, 20.0))
	_add_prop("res://assets/props/prop_rock.png",
		Vector2(1360.0, 1020.0), 52.0, Vector2(48.0, 20.0))
	_add_prop("res://assets/props/prop_rubble_large.png",
		Vector2(1900.0, 980.0), 56.0, Vector2(72.0, 22.0))

	# Boss arena rim: broken columns mark the circle, centre stays quiet
	# combat ground so telegraphs read at phone size.
	for angle_deg in [35.0, 95.0, 155.0, 215.0, 275.0, 335.0]:
		var a := deg_to_rad(angle_deg)
		var pos := BOSS_POS + Vector2(cos(a) * 360.0, sin(a) * 230.0)
		_add_prop("res://assets/props/prop_marble_column_ruined.png", pos,
			120.0, Vector2(42.0, 20.0))

	# Briarford greybox: clustered houses around a plaza, sage trees,
	# closed east gate. Houses are drawn polygons with foot boxes.
	_add_house(Vector2(2780.0, 460.0), 210.0, 150.0)
	_add_house(Vector2(3050.0, 430.0), 240.0, 165.0)
	_add_house(Vector2(2820.0, 1040.0), 220.0, 155.0)
	_add_house(Vector2(3100.0, 1020.0), 200.0, 145.0)
	_add_prop("res://assets/props/prop_gate.png", Vector2(3260.0, 760.0),
		210.0, Vector2(170.0, 34.0))
	_add_prop("res://assets/props/prop_tree_sage.png",
		Vector2(2680.0, 920.0), 170.0, Vector2(40.0, 20.0))
	_add_prop("res://assets/props/prop_tree_sage.png",
		Vector2(3180.0, 600.0), 170.0, Vector2(40.0, 20.0))
	_add_label("BRIARFORD", Vector2(2960.0, 300.0))
	# Main-dialogue interact/turnoff markers (greybox, no NPC actors yet).
	# Nia/Maren/Alba prompts come from their NPC nodes (story-gated).
	_add_label("Alba's house — USE / E",
		ALBA_HOUSE_POS + Vector2(0.0, -70.0))
	_add_label("Millow turnoff", MILLOW_TURNOFF_POS + Vector2(0.0, -50.0))
	_add_label("Veywatch turnoff",
		VEYWATCH_TURNOFF_POS + Vector2(0.0, -50.0))
	_add_label("Western Awakening Battlefield", Vector2(560.0, 250.0))


## Sprite prop with origin at the foot line + optional foot-box blocker.
func _add_prop(path: String, pos: Vector2, target_h: float,
		foot_size: Vector2, blocking := true) -> Node2D:
	var holder := Node2D.new()
	holder.position = pos
	holder.y_sort_enabled = true
	_world.add_child(holder)
	# Contact shadow under the foot line (depth cue, never gameplay).
	var shadow := Polygon2D.new()
	shadow.z_index = -1
	shadow.color = Color(0.0, 0.0, 0.0, 0.32)
	var shadow_pts := PackedVector2Array()
	var shadow_rx := maxf(foot_size.x * 0.62, 22.0)
	for i in 24:
		var angle := TAU * float(i) / 24.0
		shadow_pts.append(Vector2(cos(angle) * shadow_rx,
			3.0 + sin(angle) * shadow_rx * 0.36))
	shadow.polygon = shadow_pts
	holder.add_child(shadow)
	if ResourceLoader.exists(path):
		var sprite := Sprite2D.new()
		sprite.texture = load(path) as Texture2D
		var tex_h := sprite.texture.get_size().y
		var s := target_h / maxf(tex_h, 1.0)
		sprite.scale = Vector2.ONE * s
		sprite.offset = Vector2(0.0, -tex_h * 0.5) ## Bottom edge on foot line.
		holder.add_child(sprite)
	if blocking and foot_size != Vector2.ZERO:
		var body := StaticBody2D.new()
		var shape := CollisionShape2D.new()
		var rect := RectangleShape2D.new()
		rect.size = foot_size
		shape.shape = rect
		shape.position = Vector2(0.0, -foot_size.y * 0.5 + 4.0)
		body.add_child(shape)
		holder.add_child(body)
	return holder


func _add_house(pos: Vector2, width: float, height: float) -> void:
	var holder := Node2D.new()
	holder.position = pos
	holder.y_sort_enabled = true
	_world.add_child(holder)
	var walls := Polygon2D.new()
	walls.polygon = PackedVector2Array([
		Vector2(-width * 0.5, 0.0), Vector2(width * 0.5, 0.0),
		Vector2(width * 0.5, -height * 0.62), Vector2(-width * 0.5, -height * 0.62),
	])
	walls.color = Color(0.78, 0.68, 0.55)
	holder.add_child(walls)
	var roof := Polygon2D.new()
	roof.polygon = PackedVector2Array([
		Vector2(-width * 0.58, -height * 0.62), Vector2(width * 0.58, -height * 0.62),
		Vector2(width * 0.3, -height), Vector2(-width * 0.3, -height),
	])
	roof.color = Color(0.32, 0.2, 0.16)
	holder.add_child(roof)
	var door := Polygon2D.new()
	door.polygon = PackedVector2Array([
		Vector2(-16.0, 0.0), Vector2(16.0, 0.0),
		Vector2(16.0, -52.0), Vector2(-16.0, -52.0),
	])
	door.color = Color(0.2, 0.13, 0.1)
	holder.add_child(door)
	# Foot box = house base only; Elyra can walk behind the roofline.
	var body := StaticBody2D.new()
	var shape := CollisionShape2D.new()
	var rect := RectangleShape2D.new()
	rect.size = Vector2(width, 30.0)
	shape.shape = rect
	shape.position = Vector2(0.0, -11.0)
	body.add_child(shape)
	holder.add_child(body)


func _add_blocker(rect: Rect2, label: String) -> void:
	var body := StaticBody2D.new()
	body.name = label
	body.position = rect.get_center()
	var shape := CollisionShape2D.new()
	var shape_rect := RectangleShape2D.new()
	shape_rect.size = rect.size
	shape.shape = shape_rect
	body.add_child(shape)
	add_child(body) ## Not y-sorted: border bands are ground, drawn in _draw.


func _add_label(text: String, pos: Vector2) -> void:
	var label := Label.new()
	label.text = text
	label.position = pos - Vector2(160.0, 14.0)
	label.size = Vector2(320.0, 28.0)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.add_theme_font_size_override("font_size", 22)
	label.add_theme_color_override("font_color", Color(1.0, 0.9, 0.6, 0.9))
	label.add_theme_color_override("font_shadow_color", Color(0.0, 0.0, 0.0, 0.9))
	label.add_theme_constant_override("shadow_offset_x", 2)
	label.add_theme_constant_override("shadow_offset_y", 2)
	label.z_index = 30
	add_child(label)


# --- Runtime ----------------------------------------------------------------

func _physics_process(delta: float) -> void:
	elyra.touch_move = touch.joystick_vector
	_update_cast_prompts()
	for npc in npcs:
		npc.set_player_position(elyra.position)
	for s in sanctuaries:
		s.player_near = s.is_in_range(elyra.position)
	_interact_hint_cooldown = maxf(0.0, _interact_hint_cooldown - delta)
	_update_zone()
	_check_main_dialogue_proximity()

	if _respawn_timer > 0.0:
		_respawn_timer -= delta
		if _respawn_timer <= 0.0:
			_respawn_at_sanctuary()
	# Normal remnants return after a while (boss never respawns).
	for e in _enemy_respawn_timers.keys():
		_enemy_respawn_timers[e] = float(_enemy_respawn_timers[e]) - delta
		if float(_enemy_respawn_timers[e]) <= 0.0:
			_enemy_respawn_timers.erase(e)
			if e.state == CorruptedRemnant.State.DEAD:
				e.revive(e.home_position)


## Proximity-fired main sequences (zone/arena entry events from the
## trigger contract). Gating inside _play_main_sequence decides which
## variant, if any, may fire; already-seen sequences are cheap no-ops.
func _check_main_dialogue_proximity() -> void:
	if _test_mode or dialogue == null or dialogue.is_active():
		return
	var pos := elyra.position
	# First combat: entering the first remnant's ground.
	if enemy.state != CorruptedRemnant.State.DEAD \
			and pos.distance_to(enemy.home_position) <= FIRST_FIGHT_RADIUS:
		_play_main_sequence("ch1_first_fight")
		return
	# Boss intro: entering the remnant arena ring (named Elyra only;
	# gating holds it until ch1_naming is done).
	if boss.state != CorruptedRemnant.State.DEAD \
			and pos.distance_to(BOSS_POS) <= BOSS_INTRO_RADIUS:
		if _play_main_sequence("ch1_boss_intro"):
			return
	# Early-arrival variants: solo (before being found) vs escort
	# (found, before first meal) — flag gating picks at most one.
	if pos.x >= 2450.0: ## Briarford zone (east of the arena gate).
		if _play_main_sequence("ch1_early_briarford_solo"):
			return
		if _play_main_sequence("ch1_early_briarford_escort"):
			return
	if pos.distance_to(MILLOW_TURNOFF_POS) <= EARLY_ZONE_RADIUS:
		if _play_main_sequence("ch1_early_millow_solo"):
			return
		if _play_main_sequence("ch1_early_millow_escort"):
			return
	if pos.distance_to(VEYWATCH_TURNOFF_POS) <= EARLY_ZONE_RADIUS:
		if _play_main_sequence("ch1_early_veywatch_solo"):
			return
		if _play_main_sequence("ch1_early_veywatch_escort"):
			return


func _snap_camera() -> void:
	# Hard cut on respawn/fast-travel via Maker A's rig, if present.
	var rig: Node = elyra.get("camera_rig")
	if rig != null and rig.has_method("snap_to_target"):
		rig.call("snap_to_target")


func _update_zone() -> void:
	var zone := "Western Awakening Battlefield"
	if elyra.position.x >= 2450.0:
		zone = "Briarford"
	elif elyra.position.x >= 1800.0:
		zone = "Remnant Arena"
	elif elyra.position.x >= 1100.0:
		zone = "Banner Road"
	if zone != _zone_name:
		var first := _zone_name == ""
		_zone_name = zone
		if not first:
			hud.show_message(zone, 2.5)
			if not _test_mode and audio != null:
				audio.play_ambience("amb_briarford" if zone == "Briarford"
					else "amb_battlefield")


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("debug_toggle"):
		hud.toggle_debug()


# --- Telegraph token pool (<= 3 simultaneous) --------------------------------

func try_acquire_telegraph(requester: Node) -> bool:
	_telegraph_holders = _telegraph_holders.filter(
		func(h: Node) -> bool: return is_instance_valid(h))
	if requester in _telegraph_holders:
		return true
	if _telegraph_holders.size() >= MAX_SIMULTANEOUS_TELEGRAPHS:
		return false
	_telegraph_holders.append(requester)
	return true


func release_telegraph(requester: Node) -> void:
	_telegraph_holders.erase(requester)


func active_telegraph_count() -> int:
	return _telegraph_holders.size()


# --- Combat -------------------------------------------------------------------

func _on_elyra_strike(origin: Vector2, facing: Vector2, radius: float,
		arc_degrees: float, damage: float) -> void:
	if not _test_mode and audio != null:
		audio.play_cue("dawnbrand_arc" if radius > 120.0 else "blade_swing")
	for e in enemies:
		if e.state == CorruptedRemnant.State.DEAD:
			continue
		var to_enemy := e.global_position - origin
		var distance := to_enemy.length()
		# Drawn shape = strike shape: the sector Elyra draws has
		# exactly this radius/arc (elyra.gd _draw_arc_sector), so
		# resolution adds no hidden reach and no close-range angle
		# bypass (an enemy behind Elyra is not hit). The <= 1.0
		# guard only covers the degenerate zero-length direction,
		# matching CombatKit._targets_in_shape.
		if distance > radius:
			continue
		var angle_ok := distance <= 1.0 or arc_degrees >= 360.0 \
			or absf(facing.angle_to(to_enemy.normalized())) \
				<= deg_to_rad(arc_degrees) * 0.5
		if angle_ok:
			e.take_damage(damage)


func _on_enemy_died(e: CorruptedRemnant) -> void:
	if not _test_mode and audio != null:
		audio.play_cue("blade_hit")
		if e.is_boss:
			audio.play_music("music_explore")
	if e.is_boss:
		# Pre-naming kill: outro is gated, meal cannot fire yet —
		# guide back to the authored chain instead of Briarford.
		if save_game.get_flag("flag_elyra_named"):
			hud.set_objective(
				"Objective: enter Briarford — find Alba's kitchen")
		elif save_game.get_flag("flag_ch1_found_done"):
			hud.set_objective(
				"Objective: walk with Nia and Maren — rest at the western shrine sanctuary")
		else:
			hud.set_objective("Objective: east along the banner road")
		hud.show_message("Corrupted remnant cleansed — the Briarford road opens", 4.0)
		if _boss_barrier != null:
			_boss_barrier.queue_free()
			_boss_barrier = null
		# Persist boss-defeated at once so a reload cannot reseal
		# Briarford. flag_region_west_open waits for the first meal
		# (ch1_briarford finish) — meal before west_open, always.
		save_game.set_flag("flag_remnant_boss_defeated", true)
		_persist_save()
		_play_main_sequence("ch1_boss_outro")
	else:
		hud.show_message("Remnant cleansed", 2.0)
		_enemy_respawn_timers[e] = 14.0


func _on_boss_phase_changed(new_phase: int) -> void:
	if not _test_mode and audio != null:
		audio.play_music("music_boss")
	hud.show_message("The remnant surges — phase %d" % new_phase, 2.5)


# --- Sanctuary: rest / respawn / fast-travel stub -----------------------------

func _nearest_sanctuary_in_range() -> Sanctuary:
	for s in sanctuaries:
		if s.is_in_range(elyra.position):
			return s
	return null


func _on_interact() -> void:
	# Main-dialogue interact points first (meet / meal / close events);
	# flag gating inside _play_main_sequence rejects out-of-order use,
	# and a rejected point falls through to the Second Bowl points
	# (Alba talk shares the kitchen point once the meal is seen),
	# then sanctuary rest / hint.
	var pos := elyra.position
	if pos.distance_to(FOUND_POS) <= DIALOGUE_INTERACT_RADIUS \
			and _play_main_sequence("ch1_found"):
		return
	if pos.distance_to(ALBA_KITCHEN_POS) <= DIALOGUE_INTERACT_RADIUS \
			and _play_main_sequence("ch1_briarford"):
		return
	if pos.distance_to(ALBA_HOUSE_POS) <= DIALOGUE_INTERACT_RADIUS \
			and _play_main_sequence("ch1_close"):
		return
	if _try_second_bowl_interact(pos):
		return
	var s := _nearest_sanctuary_in_range()
	if s != null:
		rest_at_sanctuary(s)
	elif _interact_hint_cooldown <= 0.0:
		_interact_hint_cooldown = 2.0
		hud.show_message("Nothing to use here — follow the road east", 2.0)


## Second Bowl interact dispatch: nearest point in radius wins, and
## a point always consumes the interact (sequence, single line, pot
## take, or a state hint) so a gated beat never falls through to a
## sanctuary rest by accident. Returns true when consumed.
func _try_second_bowl_interact(pos: Vector2) -> bool:
	var candidates: Array = [] ## [distance, role]
	for role: String in second_bowl_points():
		var point: Vector2 = second_bowl_points()[role]
		var dist := pos.distance_to(point)
		if dist <= SIDE_INTERACT_RADIUS:
			candidates.append([dist, role])
	if candidates.is_empty():
		return false
	candidates.sort_custom(
		func(a: Array, b: Array) -> bool: return float(a[0]) < float(b[0]))
	match String(candidates[0][1]):
		"alba":
			_talk_to_alba()
		"pot":
			_take_alba_pot()
		"millow":
			_deliver_second_bowl("millow")
		"ford":
			_deliver_second_bowl("ford")
		"cart":
			_push_cart_home()
		"table":
			_sit_at_shared_table()
	return true


## Alba talk by quest state: offer, reoffer-then-offer after a
## defer, one progress line while active, abandon line then
## re-accept, post-quest bark. Conditional bundles are single
## select_*_line() lines only, never start_sequence.
func _talk_to_alba() -> void:
	var qstate := String(SecondBowlQuest.quest(save_game.state) \
		.get("state", "not_offered"))
	if SecondBowlQuest.is_retired(save_game.state):
		hud.show_message("Alba's kitchen is quiet now", 2.5)
		return
	match qstate:
		"not_offered":
			if SecondBowlQuest.can_offer(save_game.state):
				_play_side_sequence("sq_second_bowl_offer")
			else:
				hud.show_message(
					"Alba's kitchen — the first meal comes first", 2.5)
		"offered":
			if not _alba_reoffer_shown:
				_alba_reoffer_shown = true
				_play_side_line(
					SecondBowlQuest.select_progress_line(save_game.state))
			else:
				_alba_reoffer_shown = false
				_play_side_sequence("sq_second_bowl_offer")
		"active":
			_play_side_line(
				SecondBowlQuest.select_progress_line(save_game.state))
		"abandoned":
			if not _alba_abandon_shown:
				_alba_abandon_shown = true
				_play_side_line(
					SecondBowlQuest.select_abandon_line(save_game.state))
			else:
				_alba_abandon_shown = false
				var line_id := SecondBowlQuest.select_reaccept_line(
					save_game.state)
				if bool(SecondBowlQuest.reaccept(save_game.state)["ok"]):
					_refresh_second_bowl_objective()
					_persist_save()
					_play_side_line(line_id)
		"complete":
			var bark := "bark_sq_west_second_bowl_alba_post_01" \
				if not _seen_dialogue().has(
					"bark_sq_west_second_bowl_alba_post_01") \
				else "bark_sq_west_second_bowl_alba_post_02"
			_play_side_line(bark)


## Take the pot (objective 0): active quest, pot in kitchen, and a
## delivery still pending. The pot never deletes; deliveries and
## the cart read pot=carried through can_start_sequence. Using the
## pot point while carrying puts the pot back by Alba's fire: that
## is the abandon trigger (quest data abandon -> pot=kitchen,
## deliveries/cart persist, journal line unlocks), so the authored
## abandon/reaccept Alba lines are reachable in play, never dead
## content. Reaccept is Alba talk, exactly as _talk_to_alba wires.
func _take_alba_pot() -> void:
	var q := SecondBowlQuest.quest(save_game.state)
	var both_delivered := bool(q.get("delivered_millow", false)) \
		and bool(q.get("delivered_ford", false))
	if String(q.get("state", "")) != "active":
		hud.show_message("Alba's pot by the fire — ask Alba first", 2.5)
	elif String(q.get("pot", "")) == "carried":
		if bool(SecondBowlQuest.abandon(save_game.state)["ok"]):
			_alba_abandon_shown = false
			hud.show_message(
				"Pot set back by Alba's fire — talk to Alba to take it up again",
				3.5)
			_refresh_second_bowl_objective()
			_persist_save()
		else:
			hud.show_message("You are already carrying Alba's pot", 2.5)
	elif both_delivered or bool(q.get("cart_home", false)):
		hud.show_message("Both doors are fed — the cart is next", 2.5)
	else:
		var quest: Dictionary = save_game.quest_state().duplicate()
		quest["pot"] = "carried"
		save_game.set_quest_state(quest)
		hud.show_message("Alba's pot taken — keep it level", 3.0)
		_refresh_second_bowl_objective()
		_persist_save()
		# First carry only: Elyra's authored pot bark (idle/carried
		# gate) as a one-line beat; seen-marking stops repeats.
		if not _seen_dialogue().has("bark_sq_west_second_bowl_elyra_pot"):
			_play_side_line("bark_sq_west_second_bowl_elyra_pot")


## Millow/ford delivery: either order, pot carried, once each.
func _deliver_second_bowl(door: String) -> void:
	var q := SecondBowlQuest.quest(save_game.state)
	if bool(q.get("delivered_" + door, false)):
		hud.show_message("This door is already fed", 2.5)
	elif String(q.get("state", "")) != "active":
		hud.show_message("No soup to deliver — ask Sister Alba", 2.5)
	elif String(q.get("pot", "")) != "carried":
		hud.show_message("You need Alba's pot from her kitchen", 2.5)
	elif door == "millow":
		_play_side_sequence("sq_second_bowl_millow")
	else:
		_play_side_sequence("sq_second_bowl_ford")


## Cart push: both deliveries done. The greybox beat is the cart
## dialogue; cart_home lands on its finish (incl. skip).
func _push_cart_home() -> void:
	var q := SecondBowlQuest.quest(save_game.state)
	if bool(q.get("cart_home", false)):
		hud.show_message("The cart is already home in Briarford", 2.5)
	elif bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_cart")["ok"]):
		_play_side_sequence("sq_second_bowl_cart")
	else:
		hud.show_message(
			"The cart is stuck fast — feed both doors first", 2.5)


## Sit at the shared table: cart home, quest active. Completion,
## reward, journal and codex land on the sequence finish.
func _sit_at_shared_table() -> void:
	var q := SecondBowlQuest.quest(save_game.state)
	if String(q.get("state", "")) == "complete":
		_talk_to_alba() ## Post-quest bark, same as Alba talk.
	elif bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_complete")["ok"]) \
			and save_game.get_flag("npc_trader_at_briarford") \
			and save_game.get_flag("npc_repairer_at_briarford"):
		_play_side_sequence("sq_second_bowl_complete")
	elif bool(SecondBowlQuest.can_start_sequence(
			save_game.state, "sq_second_bowl_complete")["ok"]):
		# Complete-scene speakers must be physically at Briarford
		# (staging flags set on cart finish / backfilled on load).
		hud.show_message(
			"The table waits — the repairer and trader are not in Briarford yet",
			3.0)
	else:
		hud.show_message(
			"The table is not set yet — the cart comes first", 2.5)


## Rest: heal/repair, discover, set respawn sanctuary and save there.
## Resting again at full HP fast-travels to the other discovered
## sanctuary (stub: no menu, cycles discovered sanctuaries in order)
## and saves at the destination. Public for the autotest.
func rest_at_sanctuary(at: Sanctuary = null) -> void:
	var s := at if at != null else sanctuary
	# Sanctuary resonance: resting at the western shrine after being
	# found plays ch1_sanctuary (Dawnbrand unlock on finish, then
	# ch1_naming chains). Gated no-op before ch1_found / after seen.
	var resonance_started := s == sanctuary \
		and _play_main_sequence("ch1_sanctuary")
	var was_discovered := s.is_discovered
	s.mark_discovered()
	last_sanctuary = s
	# Never fast-travel out from under the resonance scene.
	if not resonance_started and was_discovered \
			and elyra.hp >= Elyra.MAX_HP:
		var destination := _next_discovered_sanctuary(s)
		if destination != null:
			fast_travel_to(destination)
			return
	elyra.heal_full()
	var saved := _persist_save(s)
	hud.show_message("%s: healed & repaired. Respawn set here.%s" % [
		s.display_name, " Saved." if saved and not _test_mode else ""], 3.5)
	if s == sanctuary and boss.state != CorruptedRemnant.State.DEAD:
		# Guidance follows the chain: cleanse only once named;
		# before that the shrine rest is resonance (after found)
		# or a breather on the way east (before found).
		if save_game.get_flag("flag_elyra_named"):
			hud.set_objective(
				"Objective: follow the banner road east, cleanse the remnant")
		elif save_game.get_flag("flag_ch1_found_done"):
			hud.set_objective(
				"Objective: rest at the western shrine sanctuary")
		else:
			hud.set_objective("Objective: east along the banner road")


func _next_discovered_sanctuary(from: Sanctuary) -> Sanctuary:
	var start := sanctuaries.find(from)
	for i in range(1, sanctuaries.size() + 1):
		var candidate := sanctuaries[(start + i) % sanctuaries.size()]
		if candidate != from and candidate.is_discovered:
			return candidate
	return null


## Fast-travel stub: instant move between discovered sanctuaries.
func fast_travel_to(destination: Sanctuary) -> void:
	if not destination.is_discovered:
		hud.show_message("%s is not discovered yet" % destination.display_name, 2.5)
		return
	last_sanctuary = destination
	elyra.position = destination.respawn_point()
	elyra.velocity = Vector2.ZERO
	elyra.reset_physics_interpolation()
	_snap_camera()
	_persist_save(destination)
	hud.show_message("Travelled to %s" % destination.display_name, 3.0)


func _on_elyra_died() -> void:
	if not _test_mode and audio != null:
		audio.play_cue("player_hit")
	hud.show_message("Elyra has fallen… returning to %s" % last_sanctuary.display_name, 3.0)
	_respawn_timer = 1.4


func _respawn_at_sanctuary() -> void:
	# Death -> last sanctuary (gameplay rule only, no story explanation).
	# Normal remnants and an undefeated boss reset; a cleansed boss and an
	# opened Briarford barrier stay cleansed/open.
	elyra.respawn(last_sanctuary.respawn_point())
	_snap_camera()
	_enemy_respawn_timers.clear()
	for e in enemies:
		if e.is_boss and e.state == CorruptedRemnant.State.DEAD:
			continue
		e.revive(e.home_position)
	hud.show_message("Elyra reawakens at %s" % last_sanctuary.display_name, 3.0)


# --- Ground / borders drawing (world space; Main draws before _world) -------

func _draw() -> void:
	return ## Ground is WestWorld TileMapLayers now; polygon ground retired.
	# Base + dimetric diamonds (96x48, 2:1), tinted by zone: warm cracked
	# battlefield west, greener road, corruption-touched arena, Briarford
	# grass/plaza east. Deterministic seed: same greybox every run.
	draw_rect(WORLD_RECT, Color(0.36, 0.3, 0.24))
	var rng := RandomNumberGenerator.new()
	rng.seed = 90210
	var rows := int(WORLD_RECT.size.y / (TILE_H * 0.5)) + 2
	var cols := int(WORLD_RECT.size.x / TILE_W) + 2
	for row in rows:
		for col in cols:
			var centre := Vector2(
				float(col) * TILE_W + (TILE_W * 0.5 if row % 2 == 1 else 0.0),
				float(row) * TILE_H * 0.5)
			if centre.y < 140.0 or centre.y > 1360.0:
				continue
			var roll := rng.randf()
			var base: Color
			if centre.x >= 2450.0: ## Briarford: reclaiming grass + plaza stone.
				base = Color(0.4, 0.56, 0.32) if roll < 0.55 \
					else Color(0.66, 0.58, 0.44)
			elif centre.x >= 1800.0: ## Arena: ash stone, corruption stain.
				base = Color(0.42, 0.34, 0.4) if roll < 0.3 \
					else Color(0.56, 0.46, 0.38)
			elif centre.x >= 1100.0: ## Banner road fields.
				base = Color(0.38, 0.54, 0.3) if roll < 0.45 \
					else Color(0.6, 0.5, 0.38)
			else: ## Battlefield: warm cracked stone, marble, grass.
				if roll < 0.1:
					base = Color(0.88, 0.86, 0.8)
				elif roll < 0.3:
					base = Color(0.34, 0.52, 0.3)
				else:
					var warmth := rng.randf_range(-0.045, 0.045)
					base = Color(0.62 + warmth, 0.5 + warmth * 0.7, 0.38)
			var diamond := PackedVector2Array([
				centre + Vector2(0.0, -TILE_H * 0.5),
				centre + Vector2(TILE_W * 0.5, 0.0),
				centre + Vector2(0.0, TILE_H * 0.5),
				centre + Vector2(-TILE_W * 0.5, 0.0),
			])
			draw_colored_polygon(diamond, base)
			draw_polyline(PackedVector2Array([diamond[0], diamond[1],
				diamond[2], diamond[3], diamond[0]]),
				Color(0.24, 0.18, 0.14, 0.4), 1.5)
	_draw_road()
	_draw_arena_ring()
	_draw_corruption_pools()
	_draw_border_bands()


func _draw_road() -> void:
	# The critical path: one readable stone road, battlefield -> Briarford.
	var points := PackedVector2Array(ROAD_POINTS)
	draw_polyline(points, Color(0.45, 0.36, 0.26), 118.0)
	draw_polyline(points, Color(0.68, 0.58, 0.44), 92.0)
	draw_polyline(points, Color(0.76, 0.66, 0.5), 58.0)
	for i in ROAD_POINTS.size() - 1:
		var a := ROAD_POINTS[i]
		var b := ROAD_POINTS[i + 1]
		var steps := int(a.distance_to(b) / 64.0)
		for step in steps:
			var p := a.lerp(b, float(step) / maxf(float(steps), 1.0))
			draw_circle(p, 5.0, Color(0.5, 0.42, 0.32, 0.8))


func _draw_arena_ring() -> void:
	var ring := PackedVector2Array()
	for i in 65:
		var angle := TAU * float(i) / 64.0
		ring.append(BOSS_POS + Vector2(cos(angle) * 330.0, sin(angle) * 210.0))
	draw_polyline(ring, Color(0.85, 0.7, 0.35, 0.55), 4.0)


func _draw_corruption_pools() -> void:
	# Flat purple pools (visual only, walkable ground stain; spikes/walls
	# are the blockers). Never red: red is telegraph/gems only.
	var pools: Array[Vector2] = [
		Vector2(1050.0, 980.0), Vector2(1650.0, 1040.0),
		Vector2(1950.0, 460.0), Vector2(2300.0, 1020.0),
		Vector2(520.0, 1180.0),
	]
	for i in pools.size():
		var rx := 80.0 + float(i % 3) * 24.0
		_draw_ellipse(pools[i], rx, rx * 0.42, Color(0.34, 0.1, 0.52, 0.8))
		_draw_ellipse(pools[i], rx * 0.6, rx * 0.25, Color(0.5, 0.18, 0.78, 0.75))


func _draw_border_bands() -> void:
	# North cliff band (matches NorthCliff blocker y 0-150).
	draw_rect(Rect2(0.0, 0.0, 3400.0, 150.0), Color(0.2, 0.16, 0.24))
	var rng := RandomNumberGenerator.new()
	rng.seed = 1407
	var x := 0.0
	while x < 3400.0:
		var w := rng.randf_range(60.0, 130.0)
		var h := rng.randf_range(50.0, 110.0)
		draw_colored_polygon(PackedVector2Array([
			Vector2(x, 150.0), Vector2(x + w * 0.5, 150.0 - h),
			Vector2(x + w, 150.0),
		]), Color(0.28, 0.22, 0.34))
		x += w * 0.72
	draw_line(Vector2(0.0, 150.0), Vector2(3400.0, 150.0),
		Color(0.55, 0.45, 0.36), 5.0)
	# South corruption/rubble band (matches blocker y 1350-1500).
	draw_rect(Rect2(0.0, 1350.0, 3400.0, 150.0), Color(0.24, 0.12, 0.34))
	for i in 90:
		var pos := Vector2(rng.randf_range(0.0, 3400.0),
			rng.randf_range(1360.0, 1490.0))
		var s := rng.randf_range(6.0, 20.0)
		draw_colored_polygon(PackedVector2Array([
			pos + Vector2(-s, 0.0), pos + Vector2(s, 0.0),
			pos + Vector2(s * 0.3, -s * 1.4),
		]), Color(0.45, 0.2, 0.7, 0.9))
	draw_line(Vector2(0.0, 1350.0), Vector2(3400.0, 1350.0),
		Color(0.55, 0.3, 0.8), 5.0)
	# West/east ruined walls (match blockers x 0-70 / 3330-3400).
	draw_rect(Rect2(0.0, 150.0, 70.0, 1200.0), Color(0.42, 0.36, 0.3))
	draw_rect(Rect2(3330.0, 150.0, 70.0, 1200.0), Color(0.42, 0.36, 0.3))
	for wy in range(190, 1350, 90):
		draw_line(Vector2(0.0, float(wy)), Vector2(70.0, float(wy)),
			Color(0.28, 0.23, 0.19), 3.0)
		draw_line(Vector2(3330.0, float(wy)), Vector2(3400.0, float(wy)),
			Color(0.28, 0.23, 0.19), 3.0)


func _draw_ellipse(centre: Vector2, radius_x: float, radius_y: float,
		color: Color) -> void:
	var points := PackedVector2Array()
	for i in 36:
		var angle := TAU * float(i) / 36.0
		points.append(centre + Vector2(cos(angle) * radius_x,
			sin(angle) * radius_y))
	draw_colored_polygon(points, color)


# --- Headless greybox self-check (--greybox-check) ---------------------------
# Deterministic structural checks for this ticket only; the gameplay
# autotest (--autotest, autotest.gd) remains the movement/combat proof.

func _run_greybox_check() -> void:
	await get_tree().physics_frame
	await get_tree().physics_frame
	var failures: Array[String] = []
	var check := func(label: String, ok: bool) -> void:
		print("GREYBOX CHECK ", label, ": ", "ok" if ok else "FAILED")
		if not ok:
			failures.append(label)
	check.call("enemy_cap_6", enemies.size() == 6 and enemies.size() <= MAX_ENEMIES)
	check.call("y_sort_world", _world.y_sort_enabled and elyra.y_sort_enabled
		and boss.y_sort_enabled and sanctuary.y_sort_enabled)
	check.call("sanctuaries_2", sanctuaries.size() == 2
		and last_sanctuary == sanctuary)
	check.call("sanctuary_foot_box",
		sanctuary.get_node_or_null("FootBox") is StaticBody2D)
	check.call("boss_barrier_present", _boss_barrier != null)
	check.call("tilemap_ground_integrated", _west_world != null
		and _west_world.ground_layer.get_used_cells().size() > 800
		and _west_world.overlay_layer.get_used_cells().size() > 200)
	# Telegraph token cap: 3 granted, 4th refused, release frees a slot.
	var granted := 0
	for i in 4:
		if try_acquire_telegraph(enemies[i]):
			granted += 1
	check.call("telegraph_cap_3", granted == MAX_SIMULTANEOUS_TELEGRAPHS)
	release_telegraph(enemies[0])
	check.call("telegraph_release", try_acquire_telegraph(enemies[3]))
	for e in enemies:
		release_telegraph(e)
	# Windup floor in every phase; phase 3 exactly on the floor.
	var floor_ok := true
	for p in [1, 2, 3]:
		boss.phase = p
		floor_ok = floor_ok and boss.windup_time() >= CorruptedRemnant.MIN_WINDUP_TIME
	boss.phase = 3
	check.call("windup_floor_045", floor_ok
		and is_equal_approx(boss.windup_time(), 0.45))
	# Drawn = strike: same polygon points test inside/outside.
	var sector := boss._make_attack_shape(
		CorruptedRemnant.AttackKind.SECTOR, Vector2.RIGHT)
	check.call("sector_shape_inside", Geometry2D.is_point_in_polygon(
		Vector2(100.0, 0.0), sector))
	check.call("sector_shape_outside", not Geometry2D.is_point_in_polygon(
		Vector2(-100.0, 0.0), sector)
		and not Geometry2D.is_point_in_polygon(Vector2(0.0, 140.0), sector))
	var circle := boss._make_attack_shape(
		CorruptedRemnant.AttackKind.CIRCLE, Vector2.RIGHT)
	check.call("circle_shape_exact", Geometry2D.is_point_in_polygon(
		Vector2(CorruptedRemnant.TELEGRAPH_RADIUS - 2.0, 0.0), circle)
		and not Geometry2D.is_point_in_polygon(
			Vector2(CorruptedRemnant.TELEGRAPH_RADIUS + 2.0, 0.0), circle))
	# Boss phases at 66 / 33.
	boss.revive(BOSS_POS)
	boss.take_damage(boss.max_hp * 0.34)
	check.call("boss_phase2_at_66", boss.phase == 2)
	boss.take_damage(boss.max_hp * 0.33)
	check.call("boss_phase3_at_33", boss.phase == 3)
	# Sanctuary ellipse = drawn ring; respawn point clear of foot box.
	check.call("sanctuary_ellipse", sanctuary.is_in_range(
		sanctuary.position + Vector2(100.0, 0.0))
		and not sanctuary.is_in_range(sanctuary.position + Vector2(0.0, 100.0)))
	check.call("respawn_point_south",
		sanctuary.respawn_point().y > sanctuary.position.y + 40.0)
	# Death -> sanctuary wiring (state, not timing): timer armed on death.
	_on_elyra_died()
	check.call("death_arms_respawn", _respawn_timer > 0.0)
	_respawn_timer = 0.0
	if failures.is_empty():
		print("GREYBOX PASS")
		get_tree().quit(0)
	else:
		print("GREYBOX FAIL: ", ", ".join(PackedStringArray(failures)))
		get_tree().quit(1)
