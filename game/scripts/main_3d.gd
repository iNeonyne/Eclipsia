class_name Main3D
extends Node3D
## Composition root for the 3D isometric build (integrator ticket).
## Wires the parallel work into one playable main scene:
## - Cycle3 truth: Briarford 3D models/greybox/west-route scenes
##   were deleted in the Cainos pivot (d451b2ce). The layer loaders
##   below skip missing scenes and report *_loaded=false on the
##   proto-ground fallback; the 2D town candidate lives in
##   arena-blazium/maps/ with story/combat wiring (cycle3).
## - Elyra capsule proto (scripts/combat3d/player_proto.gd, attached
##   in main.tscn) with its 12-shard rig; dash/attack run through
##   the player's 200 ms buffer, fed by keyboard AND MobileHud touch
##   signals. The player's own _physics_process is disabled here:
##   it clamps to the combat arena (+/-11 m) and reads keyboard only,
##   so main drives movement and calls player.tick(delta) instead.
## - Compact mobile HUD (scenes/ui/mobile_hud.tscn) replaces the old
##   hud.gd/touch_controls.gd pair: joystick movement, HP bind,
##   objective chip, touch action/interact/form-swap signals.
## - Dialogue/quest/save: dialogue_finished -> SecondBowlQuest.
##   on_dialogue_finished + persist, choice_made -> apply_choice_sets
##   + persist (the wiring both scripts document as owed). Alba-door
##   interact triggers the first-meal / Second Bowl chain through
##   the trigger-registry gates, never around them.
## Six-lane integration (2026-12-27): FrontEndFlow boot -> SaveGame
## slots; HUD combat/dialogue/map/journal binding; player death ->
## SaveGame.respawn_at_sanctuary; objective-fail routing (Second Bowl
## + Ch2 proto, retry in place, never canon death); WorldSystems
## focus/camera + interactables/ford/occlusion/sanctuary ledger;
## AudioWiring+registry+duck and pooled VFX dispatch on combat,
## telegraph, transform and surface steps; systems (progression/
## inventory/cooking/crafting/recovery) state via save world_deltas
## (SaveGame.validate drops unknown top-level keys by design).
## No character models, no day/night/dynamic lights (roadmap only).
## D1 DECIDED (2026-12-28): capped refillable flask wired here —
## touch FLASK button / keyboard flask action -> SysRecovery
## use_flask (charge spent at drink start, 1.2 s movement/attack
## lock, damage interrupts), ticked in _physics_process, refilled
## at sanctuary rest + cooking/meal rest + death respawn only
## (shrine examine never refills), charges persisted in
## world_deltas.systems and shown as HUD pips. Canon flask
## name/flavour + tutorial beat are still owed (not invented).
## Story lane: fresh-save chain is wired here (wake on start, combat-
## pocket first-fight/boss, sanctuary resonance, Alba meal/Second
## Bowl, delivery/cart staging points, close after quest complete).
## NPC staging (Nia/Maren/Repairer/Trader bodies, Millow geography)
## is cast/world lane; sequences play at the staging points below.
## Ch2: no dialogue authorised in canon (s31), so no Ch2 scene
## content starts from main; quest machine + fail routing only.
## Integrator cycle: ServiceScreen (vendor/cooking/crafting) opens
## from registry service interactables; RegionAuthoring spawns the
## authored Ch1/Ch2 enemies + Ch2 quest zones (zone beats only);
## Elyra HQ LOD socket lives in player_proto (capsule until drop).

const GREYBOX_PATH := "res://scenes/greybox_briarford.tscn"
const MODELS_PATH := "res://scenes/world/briarford_models.tscn"
const WEST_ROUTE_PATH := "res://scenes/world/west_route_3d.tscn"
const MOBILE_HUD_PATH := "res://scenes/ui/mobile_hud.tscn"
const DIALOGUE_PATH := "res://scripts/dialogue.gd"
const SAVE_PATH_SCRIPT := "res://scripts/save_game.gd"
const QUEST_PATH := "res://scripts/quest_second_bowl.gd"
const FRONT_END_PATH := "res://scenes/ui/front_end_flow.tscn"
const WORLD_SYSTEMS_PATH := "res://scenes/world/world_systems.tscn"
## HD-2D Elyra (Elyra lane owns scripts/hd2d/*, cycle2 retargeting
## it to the Ch1 candidate assets/characters/elyra_ch1: 96 anims
## = 12 actions x 8 dirs, cell 256x384, feet pivot (128,368),
## separate 12-shard layer; integrator only hooks it here).
## Dynamic load, not preload, so a mid-edit Elyra-lane script
## cannot break main parse; on failure the 3D capsule/shards stay
## visible as playable fallback.
const ELYRA_HD2D_PATH := "res://scripts/hd2d/elyra_hd2d_controller.gd"
## Cycle18 residency adoption: shared cast adapter (flag
## default ON) for poll/encounter call sites below.
const ResidencyAdapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
## Provisional display height of one 256x384 candidate cell, in
## metres (integrator pin, 2026-12-28; judge at ortho 9 in town,
## not final). Set on the controller BEFORE add_child/bind_player
## so its build() derives pixel_size/offset from 2.07, whatever
## default the retargeted controller ships. Frozen interface:
## bind_player(player), unbind_player(), crystal_count() == 12,
## attack_pulse(strength); display prop display_height_m (aliases
## display_cell_m/display_cell_height_m tolerated mid-retarget).
const ELYRA_DISPLAY_CELL_M := 2.07
const FORM_IDS: Array[String] = ["dual_blades", "sword", "scythe"]
## Sanctuary ledger id -> world position (ledger default_west defs).
const SANCTUARY_POS := {
	"western_shrine": Vector3(-15.0, 1.2, -10.6),
	"briarford": Vector3(-12.2, 1.2, -10.6),
	"western_awakening": Vector3(-15.0, 1.2, -10.6), # legacy alias
}

const CAMERA_PITCH_DEG := -35.264
const CAMERA_YAW_DEG := 45.0
## Lock 2026-12-28 (Ch1 2h): iso ortho 9 (was 12). Scene
## main.tscn Camera3D size must match; judge HUD/occlusion at 9.
const CAMERA_ORTHO_SIZE := 9.0
const MOVE_SPEED := 5.2 ## matches Combat3DPlayerProto.MOVE_SPEED
const GRAVITY := 24.0
const ALBA_INTERACT_RANGE := 2.6
## NPC sprite cell height (m) for NpcSpriteLayer: ONE shared
## pixel_size = NPC_CELL_M / 384, same cell/pivot as Elyra's
## retargeted 256x384 controller (feet y368). Aliased to
## ELYRA_DISPLAY_CELL_M so the A/B lock flips ONE const and
## NPC/Elyra scale can never drift apart (2.07 provisional
## kit-parity: Alba 308px -> 1.66m = her kit height; A/B
## 1.8/2.07/2.9 pack AB-CELL-HEIGHT-CYCLE5.md, NOT a lock).
const NPC_CELL_M := ELYRA_DISPLAY_CELL_M
## AUDIO-02: enemy strike at/above this is elyra_heavy_hurt (bruiser
## 24 / boss 22 heavy; caster 16 / frontline 14 / rusher 12 normal).
const HEAVY_HURT_DAMAGE := 20.0
const COMBAT_HOLD_S := 4.0 ## combat music lingers past last aggro
const CLOSE_HOLD_S := 20.0 ## close music/zone lingers past dialogue
const SANCTUARY_AUDIO_RADIUS := 6.0
const ALBA_DOOR_FALLBACK := Vector3(1.8, 0.0, -6.8)
const COMBAT_POCKET_FALLBACK := Vector3(29.0, 0.0, 5.0)
## Second Bowl staging points (world lane replaces with real Millow
## door / ford camp / cart): orchard west, ford warden east.
const STORY_POINTS := {
	"sq_second_bowl_millow": Vector3(-14.0, 0.0, 10.0),
	"sq_second_bowl_ford": Vector3(20.5, 0.0, 2.2),
	"sq_second_bowl_cart": Vector3(24.5, 0.0, 2.2),
}
const STORY_POINT_RANGE := 2.6
## Early-visit zone centres (triggers_ch1 enter_*_zone): Alba's
## street, Millow delivery staging, Veywatch sealed gate
## (interactable_registry veywatch.gate). Solo/escort chosen by
## flag_ch1_found_done; requires/forbids/seen gates stay in
## SecondBowlQuest.can_start_main_sequence via try_story_trigger.
const EARLY_VISIT_ZONES := {
	"briarford": [Vector3(1.8, 0.0, -6.8), 5.0],
	"millow": [Vector3(-14.0, 0.0, 10.0), 4.0],
	"veywatch": [Vector3(18.0, 0.0, -14.0), 4.0],
}
const MAIN_OBJECTIVE_TEXT := [
	["flag_ch1_wake_done", "Wake."],
	["flag_ch1_first_fight_done", "Face the remnant at the ford pocket."],
	["flag_ch1_found_done", "Meet Nia and Maren."],
	["flag_dawnbrand_resonance_done", "Rest at the sanctuary."],
	["flag_elyra_named", "Accept your name."],
	["flag_remnant_boss_outro_done", "Cleanse the remnant on the causeway."],
	["flag_first_meal_done", "Go to Alba's kitchen in Briarford."],
]

## Objective id -> player text (data/dialogue_sq_west_second_bowl.json
## objectives[]; displayed_objectives() returns ids, not text).
const OBJECTIVE_TEXT := {
	"obj_sq_west_second_bowl_00_pot": "Take Alba's pot.",
	"obj_sq_west_second_bowl_01_millow":
		"Carry a bowl to the repairers at Millow.",
	"obj_sq_west_second_bowl_02_ford":
		"Carry a bowl to the trader at the ford.",
	"obj_sq_west_second_bowl_03_cart": "Push the cart back to Briarford.",
	"obj_sq_west_second_bowl_04_sit": "Sit and eat.",
}

# Ground-plane screen axes for the locked iso camera (yaw 45).
const SCREEN_RIGHT := Vector3(0.707107, 0.0, -0.707107)
const SCREEN_UP := Vector3(-0.707107, 0.0, -0.707107)

## Greybox node-name prefixes the Briarford models replace. Hiding
## them avoids double geometry/z-fighting at identical positions;
## their collision bodies are disabled so model collision governs.
const GREYBOX_REPLACED_PREFIXES: Array[String] = [
	"PROTO_Ground", "PROTO_House_", "PROTO_Tree", "PROTO_Fence",
	"PROTO_Well", "PROTO_Banner", "PROTO_MarketStall",
	"PROTO_ShrineTerrace", "PROTO_ShrineStep", "PROTO_ShrinePillar",
	"PROTO_ShrineRoof", "PROTO_ShrineAltar",
	"PROTO_SanctuaryShrineCrystal", "PROTO_Label",
	# Cycle7 authored ground replaces greybox ground dressing.
	"PROTO_StreetSeg", "PROTO_Plaza", "PROTO_FordWater",
	"PROTO_FordStone", "PROTO_CombatPocket",
]

var dialogue: Node = null ## DialogueBox (CanvasLayer), guarded.
var npc_staging: NpcStaging = null ## Cycle9 NPC lane bodies/talk-freeze.
var mobile_hud: Node = null ## MobileHud assembly, guarded.
var save: Node = null ## SaveGame, guarded.
var quest: RefCounted = null ## SecondBowlQuest (static API), guarded.
var greybox_loaded := false
var models_loaded := false
var west_route_loaded := false
var west_route: Node3D = null
var hidden_duplicates := 0
var last_dialogue_result: Dictionary = {}
var last_choice_result: Dictionary = {}
## Test seams: integration tests must not read/write the real save.
var load_save_on_ready := true
var persist_enabled := true
var boot_front_end := true ## title first in-tree; off-tree tests drive handlers
var slot_summaries_override: Array = [] ## test seam, [] = read SaveGame slots
var slot_summary_override: Callable ## test seam (slot)->Dictionary; invalid = SaveGame.slot_summary
var load_slot_override: Callable ## test seam (slot)->Dictionary; invalid = SaveGame.load_slot
var last_load_refusal: Dictionary = {} ## {slot, source, errors} of last refused front-end load

var front_end: Node = null ## FrontEndFlow, guarded.
var world_systems: Node = null ## WorldSystems, guarded.
var audio: Node = null ## AudioWiring ("AudioManager"), guarded.
var audio_registry: RefCounted = null ## AudioEventRegistry
var duck: Node = null ## AudioDuckController, guarded.
## AUDIO-02 emitter state: last dispatched music state / ambience
## zone (&"" = nothing dispatched yet), combat-exit and chapter-close
## holds so music does not flap on leash/dialogue edges.
var _audio_music_state: StringName = &""
var _audio_ambience_zone: StringName = &""
var _combat_hold_left := 0.0
var _close_hold_left := 0.0
var _audio_dialogue_id := ""
var last_audio_event: StringName = &"" ## last routed event (attempt)
var last_audio_result: Dictionary = {}
var audio_event_history: Array[StringName] = [] ## capped, test/debug seam
var _low_hp_warned := false
var _dawnbrand_cooling := false
var _interact_prompt_id := ""
var _was_on_floor := true
var _prev_move_dir := Vector3.ZERO
var vfx: Node = null ## VfxManager, guarded.
var surface: RefCounted = null ## SurfaceResponse
var ch2_quest: RefCounted = null ## Ch2CinderHaloQuest (proto)
var systems: Dictionary = {} ## progression/inventory/cooking/crafting/recovery
var current_slot := -1
var game_started := false
var last_respawn: Dictionary = {}
var last_respawn_refusal: Dictionary = {} ## {slot, reason, errors, cause}; surfaced until a respawn/load/new game succeeds
var last_fast_travel_refusal: Dictionary = {} ## {from_id, to_id, reason}; G5 refusal is recorded, never a silent teleport/no-op
var last_objective_fail: Dictionary = {}
var last_chunk_plan: Dictionary = {}
var current_interactable: Dictionary = {}
var perf_report: Dictionary = {}
var service_screen: ServiceScreen = null
var region_enemies: Array[Dictionary] = [] ## {node,id,quest_event,...}
var last_service_result: Dictionary = {}
var last_sanctuary_service_result: Dictionary = {} ## S-12 repair/skill_reset verdict, recorded never silent
var last_persist_kind := "" ## S-10: kind of the LAST persist attempt iff it landed; "" = last attempt wrote nothing (never stale from an earlier success)
var last_persist_ok := false ## central verdict of the last _persist attempt
var last_persist_reason := "" ## ok|save_missing|state_not_validatable|persist_disabled|write_failed|no_slot|autosave_deferred_combat
var autosave_pending_combat := false ## G5 S-10: autosave deferred mid-combat, flushed on combat exit
var last_flask_result: Dictionary = {} ## last try_use_flask verdict
var _prev_player_hp := -1.0 ## damage-interrupt edge detect (flask)
var last_zone_result: Dictionary = {}
var last_authored_result: Dictionary = {}
var last_swap_errors: Array = []
## Settings consumers (PauseSettingsPanel via MobileHud): live
## values, applied at boot and on setting_changed. Defaults match
## PauseSettingsPanel.DEFAULTS until the panel exists.
var marker_mode := "Full" ## Full | Direction | Off (screen data)
var haptics_enabled := true
var text_speed := 1.0 ## dialogue reveal multiplier (see apply)

var _alba_door := ALBA_DOOR_FALLBACK
var _dummy: Combat3DRemnantDummy = null
var _interact_shown := false
var _interact_label := ""
var _composed := false
var _world_accum := 0.0
var _ford_speed := 1.0
var _step_accum := 0.0
var _telegraph_left := 0.0
var _telegraph_marker: Node = null
var _enemy_cooldown := 0.0
var _telegraph_grant_left := 0.0 ## spacing between windup grants
var _last_death_cause := "corrupted_remnant"
var _last_form := -1 ## transform VFX only on a real form change
## Alba talk session routing: reoffer/abandon line shows on the
## first talk in offered/abandoned, the offer/reaccept beat on the
## next, so both authored lines and the accept path stay reachable.
var _alba_reoffer_shown := false
var _alba_abandon_shown := false

var elyra_hd2d: Node3D = null ## ElyraHd2dController, guarded.
## Residency hook (cycle3): streamed attack/ultimate/death pages
## preload (threaded) on combat entry, release on combat exit /
## sanctuary / fast travel. Latched = preload issued this combat;
## release_pending = controller refused (mid streamed action or
## preload in flight), retried per physics tick until it lands.
var _hd2d_streamed_latched := false
var _hd2d_release_pending := false
var _npc_sprites: NpcSpriteLayer = null ## detailed NPC sprites, guarded.
var hd2d_status := "not_run" ## bound|placeholder_mc|missing|load_failed|no_bind_player|bad_crystal_count|no_player
var player: Combat3DPlayerProto = null
var _rig: Node3D = null
var _camera: Camera3D = null


func _ready() -> void:
	if _composed:
		return # composition is once-only (off-tree tests re-enter)
	_composed = true
	# Resolve explicitly (not @onready) so off-tree integration
	# tests can drive _ready() deterministically.
	if player == null:
		player = $ElyraProto
	if _rig == null:
		_rig = $CameraRig
	if _camera == null:
		_camera = $CameraRig/Camera3D
	_lock_camera()
	# Main drives movement (touch joystick + no arena clamp); the
	# player script still owns dash/attack/shards/HP via tick().
	player.set_physics_process(false)
	player._build() # capsule + 12 shards exist from frame one
	_load_world()
	_hook_elyra_hd2d() # after spawn pos set; hides 3D MC + 3D shards
	# PERF-03 shadow setup: small/flat/label casters off (classes
	# in SysPerfBudget); buildings/actors/merged chunks keep
	# casting, so the plaza look is unchanged.
	SysPerfBudget.apply_shadow_caster_policy(self)
	_wire_systems()
	_spawn_combat_dummy()
	_rig.global_position = player.global_position
	if boot_front_end and front_end != null and is_inside_tree():
		_set_hud_visible(false) # title first, HUD after a slot starts
		front_end.call("show_title")
	else:
		game_started = true


## Integrator hook: HD-2D Elyra + 12 white 2D crystals replace the
## 3D MC/shard rig visually (lock: no 3D MC). bind_player() follows
## the player, syncs form via form_changed, hides MeshInstance3D /
## VisualSocket / 3D shards. Attack/skill/ultimate pulse the 2D
## crystal field via _pulse_hd2d_crystals(). Elyra lane retargets
## the controller canvas to 256x384 v3 / 8-dir core (16 stretch);
## this hook is canvas-agnostic. HQ GLB still loads in player._build
## (hidden, not unloaded) so has_visual tests stay green this run;
## unloading it is a gameplay/QC-lane follow-up.
func _hook_elyra_hd2d() -> void:
	# Placeholder MC (McVisualConfig, user 2026-12-29): simple 3D
	# shapes on the player, NO Elyra art -- never load/bind the
	# HD-2D sprite controller. Flip USE_PLACEHOLDER off to restore.
	if McVisualConfig.USE_PLACEHOLDER:
		hd2d_status = "placeholder_mc"
		return
	if elyra_hd2d != null and is_instance_valid(elyra_hd2d):
		return # once-only; never bind a second controller
	elyra_hd2d = null
	if player == null or not is_instance_valid(player):
		hd2d_status = "no_player"
		push_warning("Main3D: HD2D no player; 3D fallback.")
		return
	if not ResourceLoader.exists(ELYRA_HD2D_PATH):
		hd2d_status = "missing"
		push_warning("Main3D: HD2D controller missing; 3D fallback.")
		return
	var script := load(ELYRA_HD2D_PATH) as Script
	if script == null or not script.can_instantiate():
		hd2d_status = "load_failed"
		push_warning("Main3D: HD2D controller load failed; 3D fallback.")
		return
	var ctrl := script.new() as Node3D
	if ctrl == null or not ctrl.has_method("bind_player"):
		hd2d_status = "no_bind_player"
		push_warning("Main3D: HD2D no bind_player; 3D fallback.")
		return
	ctrl.name = "ElyraHd2d"
	# Provisional 2.07 m cell before build() runs (add_child ->
	# _ready, bind_player -> build): pixel_size must derive from it.
	for prop in ["display_height_m", "display_cell_m",
			"display_cell_height_m"]:
		if ctrl.get(prop) != null:
			ctrl.set(prop, ELYRA_DISPLAY_CELL_M)
			break
	add_child(ctrl)
	ctrl.call("bind_player", player)
	# Frozen interface: exactly 12 crystals. A mid-retarget lane
	# build that breaks this must not claim bound or hide the 3D
	# fallback -- unbind (restores 3D visual), drop it, warn.
	var crystals := int(ctrl.call("crystal_count")) \
			if ctrl.has_method("crystal_count") else -1
	if crystals != 12:
		hd2d_status = "bad_crystal_count"
		push_warning("Main3D: HD2D crystal_count=%d != 12; 3D fallback."
				% crystals)
		if ctrl.has_method("unbind_player"):
			ctrl.call("unbind_player")
		remove_child(ctrl)
		ctrl.queue_free()
		return
	elyra_hd2d = ctrl
	hd2d_status = "bound"
	# Belt-and-braces: no 3D MC/shard child may re-show this run.
	for child in player.get_children():
		if child is MeshInstance3D or child.name == "VisualSocket" \
				or child == player.get("shards"):
			var n3 := child as Node3D
			if n3 != null:
				n3.visible = false


func _pulse_hd2d_crystals(strength: float = 1.0) -> void:
	if elyra_hd2d != null and is_instance_valid(elyra_hd2d) \
			and elyra_hd2d.has_method("attack_pulse"):
		elyra_hd2d.call("attack_pulse", strength)


## Combat entry: threaded preload of the streamed group, once per
## combat (latch is the double-call guard; the controller also
## skips loaded/pending pages). A beat landing mid-preload still
## sync-loads its own pages via play_action, so entry never waits.
func _preload_hd2d_streamed() -> void:
	if _hd2d_streamed_latched:
		return
	_hd2d_streamed_latched = true
	_hd2d_release_pending = false # re-entry cancels a refused release
	if elyra_hd2d != null and is_instance_valid(elyra_hd2d) \
			and elyra_hd2d.has_method("preload_streamed_group"):
		elyra_hd2d.call("preload_streamed_group")


## Combat exit / sanctuary / region change: release the streamed
## group. The controller refuses while a streamed action is on
## screen or a preload is in flight; a refusal stays pending and
## _tick_hd2d_residency retries it, so the saving is delayed by
## the anim, never lost and never forced mid-action.
func _release_hd2d_streamed() -> void:
	_hd2d_streamed_latched = false
	if elyra_hd2d == null or not is_instance_valid(elyra_hd2d) \
			or not elyra_hd2d.has_method("release_streamed_group"):
		_hd2d_release_pending = false # 3D fallback: nothing held
		return
	_hd2d_release_pending = not bool(
			elyra_hd2d.call("release_streamed_group"))


## Per-physics-tick residency edges, driven by the same aggro
## state as combat music. Exit waits out COMBAT_HOLD_S so a leash
## flap does not release/re-preload churn; sanctuary, respawn,
## fast travel and save-to-title release immediately instead.
func _tick_hd2d_residency() -> void:
	# Cycle18: collect threaded split-page loads each tick
	# (bounded hitch budget); no-op when flag-off.
	ResidencyAdapter.shared().poll(2)
	if bool(_aggro_state()["any"]):
		if not _hd2d_streamed_latched:
			_request_cast_encounter()
		_preload_hd2d_streamed()
	elif _hd2d_release_pending:
		_release_hd2d_streamed() # retry a refused release
	elif _hd2d_streamed_latched and _combat_hold_left <= 0.0:
		_release_hd2d_streamed() # combat exit, hold expired


## Cycle18 encounter composition: aggroed archetypes'
## split-state groups through the adapter encounter gate
## (<=3 distinct archetypes; excess defers, displayed
## pinned groups still load flagged). Also prefetches
## locomotion/attack states for aggroed sets. Flag-off:
## adapter request is a no-op.
func _request_cast_encounter() -> void:
	if CastVisualConfig.USE_3D_PLACEHOLDERS:
		return # no enemy sprite pages resident for capsules
	var groups := {}
	var paths := {}
	var pinned: Array = []
	for entry: Dictionary in region_enemies:
		if not bool(entry.get("aggroed", false)):
			continue
		var enemy = entry.get("node")
		if enemy == null or not enemy.alive:
			continue
		var archetype := String(enemy.archetype)
		var set_id := EnemySpriteLayer.sprite_id_for(
				archetype, String(enemy.sprite_id))
		if set_id == "":
			continue
		EnemySpriteLayer.prefetch_residency(
				archetype, String(enemy.sprite_id))
		var gids: Array = groups.get(archetype, [])
		for state_name: String in EnemySpriteLayer \
				.split_states_for(set_id):
			var gid := EnemySpriteLayer.residency_group_for(
					set_id, state_name)
			if gid not in gids:
				gids.append(gid)
			paths[gid] = EnemySpriteLayer.split_path(
					set_id, state_name)
			if state_name == "idle" and gid not in pinned:
				pinned.append(gid)
		groups[archetype] = gids
	if not groups.is_empty():
		ResidencyAdapter.shared().request_encounter(
				groups, pinned, paths)


func _lock_camera() -> void:
	_camera.projection = Camera3D.PROJECTION_ORTHOGONAL
	_camera.size = CAMERA_ORTHO_SIZE
	_camera.rotation_degrees = Vector3(CAMERA_PITCH_DEG, CAMERA_YAW_DEG, 0.0)
	_camera.current = true
	# Camera sits 30 m from Elyra; view depth spans ~21-39 m.
	# Tight near/far frustum-culls far resident geometry instead
	# of the default 4000 m far plane (audit order3 perf).
	_camera.near = 8.0
	_camera.far = 75.0
	var sun := get_node_or_null("Sun") as DirectionalLight3D
	if sun != null:
		# Shadow casters only need to cover the view + margin;
		# 60 m pulled most of the town into the shadow pass.
		sun.directional_shadow_max_distance = \
				SysPerfBudget.SHADOW_MAX_DISTANCE
		# One orthogonal cascade for the fixed iso view: PSSM
		# splits redraw every caster per split (shadow was 281
		# of 499 plaza draws under llvmpipe before this).
		# PERF-03: there is no directional_shadow_orthogonal_size
		# property in Blazium 0.9.149 (setting it was the script
		# error seen in cycle1); ortho mode + max_distance above
		# are the knobs, and a 20-50 m max_distance sweep changed
		# plaza draws by 0, so 50 m stays (no far-edge pop risk).
		sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL


# --------------------------------------------------------------- world
func _load_world() -> void:
	var greybox := _instance_scene(GREYBOX_PATH, "GreyboxBriarford")
	if greybox != null:
		greybox_loaded = true
		var spawn := greybox.find_child(
				"Marker_Spawn_Player", true, false) as Node3D
		if spawn != null:
			player.global_position = spawn.global_position + Vector3.UP
		var alba := greybox.find_child(
				"Marker_NPC_AlbaDoor", true, false) as Node3D
		if alba != null:
			_alba_door = alba.global_position
	var models := _instance_scene(MODELS_PATH, "BriarfordModels")
	if models != null:
		models_loaded = true
		# The models scene is standalone: it ships its own Sun and
		# Camera3D. Main owns both; drop the duplicates so light and
		# the locked iso camera stay single-sourced.
		for dup_name in ["Sun", "Camera3D"]:
			var dup := models.get_node_or_null(dup_name)
			if dup != null:
				models.remove_child(dup)
				dup.queue_free()
		if greybox != null:
			_hide_greybox_duplicates(greybox)
		# CAST8-06 roof fade: explicit occlusion target (town
		# _process otherwise falls back to the ElyraProto sibling
		# name); camera is read from the viewport per tick.
		if player != null and models.has_method("set_occlusion_target"):
			models.call("set_occlusion_target", player)
	# West route 3D connected (2026-12-29): crater -> sanctuary ->
	# gate -> Remnant -> resonance gate -> Briarford plaza, grey
	# no textures, plaza aligned to the real town. Its duplicate
	# grey town/placeholders are skipped in connected mode; main
	# owns Sun/Camera, so drop the route scene's copies.
	if ResourceLoader.exists(WEST_ROUTE_PATH):
		var west := (load(WEST_ROUTE_PATH) as PackedScene).instantiate()
		west.name = "WestRoute3D"
		west.set("connected_to_town", true)
		for dup_name in ["Sun", "Camera3D", "WorldEnvironment"]:
			var dup := west.get_node_or_null(dup_name)
			if dup != null:
				west.remove_child(dup)
				dup.queue_free()
		add_child(west)
		west_route = west as Node3D
		west_route_loaded = true
	if greybox == null and models == null:
		_proto_ground()
	# All-chapters region models stream in around Briarford by distance
	# (scripts/world/model_streaming.gd); focus = ElyraProto sibling.
	_instance_scene("res://scenes/world/model_streaming.tscn",
			"ModelStreaming")
	# Cycle4 NPC staging: existing cast bodies as culled billboards.
	var npcs := NpcStaging.new()
	npcs.name = "NpcStaging"
	add_child(npcs)
	npcs.build()
	npc_staging = npcs # cycle9: talk-freeze + npc_world_pos seam
	# NPC visuals (CastVisualConfig): only-3D placeholders show
	# the NpcStaging kit/placeholder bodies and bind no sprite
	# layer; flipping the config restores detailed NPC sprites
	# over kit bodies (per-id atomic fallback, never a hole).
	if CastVisualConfig.USE_3D_PLACEHOLDERS:
		print("NpcVisuals: placeholder_3d (kit bodies, ",
				npcs.placeholder_ids.size(), " detailed)")
	else:
		_npc_sprites = NpcSpriteLayer.new()
		_npc_sprites.name = "NpcSpriteLayer"
		add_child(_npc_sprites)
		print("NpcSpriteLayer: ",
				_npc_sprites.bind(npcs, NPC_CELL_M))
	# Cycle8 authored dressing: existing-prop clusters Briarford/Ch2.
	var dressing := AuthoredDressing.new()
	dressing.name = "AuthoredDressing"
	add_child(dressing)
	dressing.build()
	_apply_state_swaps() # flags may already be loaded


func _instance_scene(path: String, node_name: String) -> Node:
	if not ResourceLoader.exists(path):
		push_warning("Main3D: %s missing; skipping %s." % [path, node_name])
		return null
	var packed := load(path) as PackedScene
	if packed == null:
		push_warning("Main3D: %s failed to load; skipping." % path)
		return null
	var node := packed.instantiate()
	node.name = node_name
	add_child(node)
	return node


func _hide_greybox_duplicates(greybox: Node) -> void:
	# Depth-first: a replaced subtree root hides + de-collides whole.
	var stack: Array[Node] = []
	stack.append_array(greybox.get_children())
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		var replaced := false
		for prefix in GREYBOX_REPLACED_PREFIXES:
			if node.name.begins_with(prefix):
				replaced = true
				break
		if replaced:
			if node is Node3D:
				(node as Node3D).visible = false
			_disable_collision(node)
			hidden_duplicates += 1
			continue # subtree handled; do not descend
		# Marker beads/poles are proto dressing, not gameplay: hide
		# the visuals, keep the Marker3D anchors themselves.
		if node is Marker3D:
			for child in node.get_children():
				if child is Node3D:
					(child as Node3D).visible = false
			continue
		stack.append_array(node.get_children())


func _disable_collision(node: Node) -> void:
	if node is CollisionShape3D:
		(node as CollisionShape3D).disabled = true
	if node is CollisionObject3D:
		(node as CollisionObject3D).collision_layer = 0
		(node as CollisionObject3D).collision_mask = 0
	for child in node.get_children():
		_disable_collision(child)


func _proto_ground() -> void:
	var body := StaticBody3D.new()
	body.name = "ProtoGround"
	var shape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(80.0, 1.0, 80.0)
	shape.shape = box
	shape.position.y = -0.5
	body.add_child(shape)
	add_child(body)


func _spawn_combat_dummy() -> void:
	# Authored region enemies (RegionAuthoring): Ch1 ford pocket is
	# the primary first-fight/boss staging enemy (_dummy); the rest
	# are placed pockets/route guards. Capsule protos until cast
	# models land; archetype data owns stats/telegraphs.
	region_enemies.clear()
	var spawns: Array = RegionAuthoring.ENEMY_SPAWNS.duplicate()
	if save != null: # Ch3-12 authored enemies, current chapter only
		spawns.append_array(ChapterAuthoring.spawns_for_chapter(
				int((save.get("state") as Dictionary).get("chapter", 1))))
	for spawn: Dictionary in spawns:
		_spawn_enemy(spawn)
	_sync_boss_load_state() # save was wired before spawn (A-118)


func _spawn_enemy(spawn: Dictionary) -> void:
	var enemy := Combat3DRemnantDummy.new()
	enemy.name = "Enemy_" + String(spawn["id"])
	enemy.position = spawn["pos"]
	add_child(enemy)
	enemy._build()
	# CAST8-01: enemy sprite cell shares the Elyra/NPC display
	# height; spawn may override the archetype sprite id.
	enemy.sprite_display_height_m = NPC_CELL_M
	enemy.sprite_id = String(spawn.get("sprite_id", ""))
	enemy.configure(String(spawn["archetype"]))
	# Cycle18: spawn prefetch (non-pinned; planner caps it).
	if not CastVisualConfig.USE_3D_PLACEHOLDERS:
		EnemySpriteLayer.prefetch_residency(
				String(spawn["archetype"]), enemy.sprite_id)
	enemy.arena_clamp = false # authored world pos, not arena box
	var entry := {"node": enemy, "id": String(spawn["id"]),
			"quest_event": String(spawn["quest_event"]),
			"quest_flag": String(spawn.get("quest_flag", "")),
			"chapter": int(spawn.get("chapter", 0)),
			"cooldown": 0.0, "telegraph_left": 0.0, "marker": null,
			"home": spawn["pos"],
			"aggro_radius": float(spawn["aggro_radius"]),
			"leash_radius": float(spawn["leash_radius"]),
			"aggroed": false, "returning": false, "strike": {},
			"boss_rise_done": false}
	region_enemies.append(entry)
	enemy.hurt.connect(_on_enemy_hurt.bind(entry))
	enemy.died.connect(_on_region_enemy_died.bind(entry))
	enemy.poise_broken.connect(_on_enemy_poise_broken.bind(entry))
	enemy.phase_changed.connect(_on_enemy_phase_changed.bind(entry))
	if String(spawn["id"]) == "ch1_ford_frontline":
		_dummy = enemy
	elif enemy.is_boss and _boss_retired(entry):
		# A-118: an authored boss whose ordered beat is done in
		# this save does not respawn on load/chapter re-entry. A
		# first defeat alone (out-of-order kill, beat refused)
		# must NOT retire it: the Ch2 Gate Widow has no zone
		# fallback, so retiring her there softlocked the chapter.
		_retire_boss(enemy, entry)


## A-118 boss persistence: first defeat is recorded in quest_flags
## at death (persisted by the died handler), never only in-session.
## The Ch1 ford boss reuses its story flag (outro sets it again,
## idempotent); other bosses get a per-id flag so recording a
## first defeat can never forge an ordered chapter beat.
static func _boss_first_defeat_flag(enemy_id: String) -> String:
	return "flag_remnant_boss_defeated" \
			if enemy_id == "ch1_ford_frontline" \
			else "flag_first_defeat_" + enemy_id


func _retire_boss(enemy: Combat3DRemnantDummy,
		entry: Dictionary) -> void:
	enemy.alive = false
	enemy.hp = 0.0
	enemy.visible = false
	entry["aggroed"] = false
	entry["returning"] = false
	entry["boss_rise_done"] = false


## Ordered story beat this boss's death completes, "" = none:
## Ch3-12 spawns carry quest_flag, the Ch2 Gate Widow carries
## quest_event (mapped through the Ch2 flag machine).
func _boss_beat_flag(entry: Dictionary) -> String:
	var quest_flag := String(entry.get("quest_flag", ""))
	if quest_flag != "":
		return quest_flag
	var quest_event := String(entry.get("quest_event", ""))
	if quest_event != "":
		return String(Ch2CinderHaloQuest.EVENTS.get(quest_event, ""))
	return ""


## A beat boss retires only once its beat is recorded; killed
## out of order it respawns so the in-order kill can still land
## (the first-defeat gate blocks repeat reward, like the ford
## outro recovery). A boss with no beat retires on first defeat.
func _boss_retired(entry: Dictionary) -> bool:
	var beat := _boss_beat_flag(entry)
	if beat != "":
		return _flag(beat)
	return _flag(_boss_first_defeat_flag(String(entry.get("id", ""))))


## True when this boss's beat is the save's next ordered beat.
func _boss_beat_is_next(entry: Dictionary) -> bool:
	var beat := _boss_beat_flag(entry)
	if beat == "" or save == null:
		return false
	var state: Dictionary = save.get("state")
	if String(entry.get("quest_flag", "")) != "":
		return ChapterAuthoring.next_flag(state) == beat
	return int(state.get("chapter", 1)) == 2 \
			and Ch2CinderHaloQuest.next_flag(state) == beat


## A-118 authored-boss load state: every non-ford boss body is
## derived from the CURRENT save flags, so a slot switch / new
## game never leaves the previous slot's boss stale (defeated
## boss missing in a fresh slot, or live boss in a cleared
## slot). The Ch3-12 enemy set is likewise swapped when the
## loaded chapter differs from the spawned one. Idempotent: a
## correctly staged live boss is untouched (no mid-fight heal).
## only_next_beat (Ch2 beat progression) revives a beat boss
## killed out of order once its beat comes up, in-session,
## without instantly respawning it after the early kill.
func _sync_authored_bosses(only_next_beat: bool = false) -> void:
	if save == null:
		return
	if not only_next_beat:
		var chapter := int((save.get("state") as Dictionary).get(
				"chapter", 1))
		var want := {}
		for spawn: Dictionary in \
				ChapterAuthoring.spawns_for_chapter(chapter):
			want[String(spawn["id"])] = true
		var have := {}
		for e: Dictionary in region_enemies:
			if int(e.get("chapter", 0)) >= 3:
				have[String(e.get("id", ""))] = true
		if have.size() != want.size() \
				or not want.keys().all(func(id: String) -> bool:
					return have.has(id)):
			_respawn_chapter_enemies()
	for entry: Dictionary in region_enemies:
		if String(entry.get("id", "")) == "ch1_ford_frontline":
			continue # _dummy staging, _sync_boss_load_state owns it
		var enemy: Combat3DRemnantDummy = entry.get("node")
		if enemy == null or not enemy.is_boss:
			continue
		if _boss_retired(entry):
			if enemy.alive or enemy.visible:
				_cancel_telegraph(entry)
				_retire_boss(enemy, entry)
		elif not enemy.alive or not enemy.visible:
			if only_next_beat and not _boss_beat_is_next(entry):
				continue
			_cancel_telegraph(entry)
			enemy.position = entry.get("home", enemy.position)
			enemy.configure(enemy.archetype) # revive at full HP
			enemy.visible = true
			entry["aggroed"] = false
			entry["returning"] = false
			entry["boss_rise_done"] = false
			entry["cooldown"] = 0.0


## A-118 load state for the Ch1 ford remnant, whose boss identity
## was session-only (configure("boss") ran only in the naming
## dialogue callback): a save past naming must reload it AS the
## boss, a save past the outro must not respawn it, and a fresh
## save must get the first-fight frontline back. Defeated but
## outro unfinished respawns as boss so the outro can still fire
## on the next kill; the first-defeat gate blocks repeat reward.
## Idempotent: an already-correct live staging is left untouched
## (no mid-fight heal from a redundant apply).
func _sync_boss_load_state() -> void:
	if save == null:
		return
	_sync_authored_bosses() # slot switch/new game: no stale boss
	if _dummy == null:
		return
	var entry: Dictionary = {}
	for e: Dictionary in region_enemies:
		if String(e.get("id", "")) == "ch1_ford_frontline":
			entry = e
			break
	if _flag("flag_remnant_boss_outro_done"):
		if _dummy.archetype != "boss":
			_dummy.position = COMBAT_POCKET_FALLBACK
			_dummy.configure("boss")
		if _dummy.alive or _dummy.visible:
			_retire_boss(_dummy, entry)
		return
	var want := "boss" if _flag("flag_elyra_named") else "frontline"
	if _dummy.archetype == want and _dummy.alive and _dummy.visible:
		return
	_dummy.position = COMBAT_POCKET_FALLBACK
	_dummy.configure(want) # revives at full HP: boss reset on load
	_dummy.visible = true
	if not entry.is_empty():
		entry["aggroed"] = false
		entry["returning"] = false
		entry["boss_rise_done"] = false
		entry["cooldown"] = 0.0


## Chapter rolled over (close beat): swap Ch3-12 enemies to the new
## chapter's authored set without a reload. Ch1/Ch2 spawns stay.
func _respawn_chapter_enemies() -> void:
	if save == null:
		return
	for entry: Dictionary in region_enemies.duplicate():
		if int(entry.get("chapter", 0)) >= 3:
			_cancel_telegraph(entry)
			(entry["node"] as Node).queue_free()
			region_enemies.erase(entry)
	for spawn: Dictionary in ChapterAuthoring.spawns_for_chapter(
			int((save.get("state") as Dictionary).get("chapter", 1))):
		_spawn_enemy(spawn)

# ------------------------------------------------------------- systems
func _instantiate_script(path: String, node_name: String) -> Node:
	if not ResourceLoader.exists(path):
		push_warning("Main3D: %s missing; skipping %s." % [path, node_name])
		return null
	var script := load(path) as GDScript
	if script == null:
		push_warning("Main3D: %s failed to load; skipping %s." % [path, node_name])
		return null
	var node := script.new() as Node
	if node == null:
		push_warning("Main3D: %s is not a Node script; skipping." % path)
		return null
	node.name = node_name
	add_child(node)
	return node


func _wire_systems() -> void:
	save = _instantiate_script(SAVE_PATH_SCRIPT, "SaveGame")
	if save != null and load_save_on_ready and save.has_method("load_now"):
		save.call("load_now")

	if ResourceLoader.exists(QUEST_PATH):
		var quest_script := load(QUEST_PATH) as GDScript
		if quest_script != null:
			quest = quest_script.new() as RefCounted

	dialogue = _instantiate_script(DIALOGUE_PATH, "DialogueBox")
	if dialogue != null:
		# Trigger-contract skip policy is allowed_after_first_
		# viewing: enable the guard and feed the save's seen list
		# so a first viewing can never be skipped (meal retry in
		# SecondBowlQuest stays the second line of defence).
		dialogue.set("first_viewing_skip_guard", true)
		_sync_dialogue_seen()
		# The owed wiring (dialogue.gd / quest_second_bowl.gd headers).
		if dialogue.has_signal("dialogue_finished"):
			dialogue.connect("dialogue_finished", _on_dialogue_finished)
		if dialogue.has_signal("choice_made"):
			dialogue.connect("choice_made", _on_choice_made)
		if dialogue.has_signal("dialogue_started"):
			dialogue.connect("dialogue_started", _on_dialogue_started)
		if dialogue.has_signal("line_shown"):
			dialogue.connect("line_shown", _on_dialogue_line_shown)

	mobile_hud = _instance_scene(MOBILE_HUD_PATH, "MobileHud")
	if mobile_hud != null:
		_bind_hud()
		mobile_hud.connect("action_pressed", _on_touch_action)
		mobile_hud.connect("interact_requested", _on_interact_requested)
		mobile_hud.connect("form_swap_requested", _on_form_swap)
		mobile_hud.connect("journal_requested", _on_journal_requested)
		mobile_hud.connect("map_requested", _on_map_requested)
		mobile_hud.connect("objective_tapped", _on_objectives_requested)
		mobile_hud.connect("save_and_title_requested", _on_save_and_title)
		mobile_hud.connect("fast_travel_requested", _on_fast_travel)
		mobile_hud.connect("objective_track_requested",
				_on_objective_track)
		mobile_hud.connect("setting_changed", _on_setting_changed)
		if mobile_hud.has_signal("quest_abandon_requested"):
			mobile_hud.connect("quest_abandon_requested",
					_on_quest_abandon)
		_apply_initial_settings()
		# screens/choice_polish exist only after MobileHud._ready
		# (in-tree); off-tree tests wire signals only.
		if mobile_hud.get("screens") != null:
			mobile_hud.call("set_screen_data_provider", _screen_data)
		if mobile_hud.get("choice_polish") != null and dialogue != null:
			mobile_hud.call("bind_dialogue", dialogue)
		_set_hud_context(&"town")
	_wire_lanes()
	_apply_loaded_state(false)
	_refresh_objective()


## MobileHud builds its children in its own _ready; bind only once
## they exist (in-tree this is already true when added above).
func _hud_ready() -> bool:
	return mobile_hud != null and mobile_hud.get("hud") != null \
			and mobile_hud.get("touch") != null


func _bind_hud() -> void:
	if not _hud_ready():
		return
	# MobileHud sets FULL_RECT anchors with keep_offsets, which
	# leaves the touch cluster at size 0 (invisible, no joystick).
	# Integrator workaround from main; sibling fix owed in
	# scenes/ui/mobile_hud.gd (set_anchors_and_offsets_preset).
	var touch: Control = mobile_hud.get("touch")
	if touch != null and touch.size == Vector2.ZERO:
		touch.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	if mobile_hud.has_method("bind_elyra"):
		mobile_hud.call("bind_elyra", player)


func _set_hud_context(context: StringName) -> void:
	if _hud_ready() and mobile_hud.has_method("set_context"):
		mobile_hud.call("set_context", context)


## Returns true only when a write actually landed. confirm=true is
## reserved for explicit save points (sanctuary rest, slot claim,
## save-and-title): save_confirm must not chirp on every quest-beat
## persist (audio cycle2 row 14).
## S-10 (doc05/doc06): confirm=true is a MANUAL save and writes the
## slot file; confirm=false is an AUTOSAVE and writes only the
## slot's disjoint autosave file — autosave never clobbers a
## manual save. Continue/Load merges the two (newer valid wins,
## SaveGame.load_slot_with_autosave). Doc05 throttle +
## never-mid-combat autosave gating are not implemented yet.
## Central persist verdict: every attempt, landed or not, updates
## last_persist_ok/reason and clears last_persist_kind on failure,
## so no caller/UI can read a stale earlier success as "saved".
func _persist_verdict(ok: bool, confirm: bool, reason: String) -> bool:
	last_persist_ok = ok
	last_persist_reason = reason
	last_persist_kind = ("manual" if confirm else "autosave") \
		if ok else ""
	return ok


func _persist(confirm: bool = false) -> bool:
	if save == null:
		return _persist_verdict(false, confirm, "save_missing")
	# Unvalidatable (e.g. newer-schema) state: never sync live values
	# into it or write it. Syncing would mutate data this build does
	# not understand; save_slot would refuse the write, but the
	# in-memory dict (title/continue) must stay byte-identical too.
	if not bool(SaveGame.validate(save.get("state")).get("ok", false)):
		return _persist_verdict(false, confirm,
				"state_not_validatable")
	_sync_state_from_live()
	if not persist_enabled:
		return _persist_verdict(false, confirm, "persist_disabled")
	if not confirm and bool(_aggro_state()["any"]):
		autosave_pending_combat = true
		return _persist_verdict(false, confirm,
				"autosave_deferred_combat")
	var wrote := false
	if current_slot >= 0:
		var result: Dictionary = SaveGame.save_slot(
				save.get("state"), current_slot) if confirm \
			else SaveGame.save_autosave(
				save.get("state"), current_slot)
		wrote = bool(result.get("ok", false))
		var checked: Dictionary = SaveGame.validate(save.get("state"))
		if bool(checked.get("ok", false)):
			save.set("state", checked["state"])
	else:
		# No slot claimed: write NOTHING. The old save_now()
		# fallback wrote the legacy default path (= slot 0's
		# file) no matter which slot, if any, the player chose.
		return _persist_verdict(false, confirm, "no_slot")
	if wrote and confirm:
		autosave_pending_combat = false
		_dispatch_audio(&"save_confirm")
	return _persist_verdict(wrote, confirm,
			"ok" if wrote else "write_failed")


## G5 S-10 flush: deferred autosave lands on the first tick
## with no aggroed enemy. _persist re-checks, so a re-aggro
## between ticks simply re-defers.
func _tick_autosave_deferred() -> void:
	if autosave_pending_combat and not bool(_aggro_state()["any"]):
		autosave_pending_combat = false
		_persist(false)


func _refresh_objective() -> void:
	if _hud_ready() and mobile_hud.has_method("set_objective"):
		mobile_hud.call("set_objective", _current_objective_text())


## Truthful objective text for the current story state (66 s9):
## derived from flags/quest only, testable without a HUD tree.
func _current_objective_text() -> String:
	if not last_respawn_refusal.is_empty():
		# SAVE-02: refused respawn stays visible, never silent.
		return "Your save could not be restored at a sanctuary. " \
				+ "Progress was not overwritten."
	if quest != null and save != null \
			and quest.has_method("displayed_objectives"):
		var objectives: Array = quest.call(
				"displayed_objectives", save.get("state"))
		if not objectives.is_empty():
			var texts: Array[String] = []
			for objective_id in objectives:
				texts.append(OBJECTIVE_TEXT.get(
						str(objective_id), str(objective_id)))
			return "\n".join(texts)
	if save != null and int((save.get("state") as Dictionary).get(
			"chapter", 1)) == 2 and ch2_quest != null:
		var ch2_objective := String(ch2_quest.call(
				"current_objective", save.get("state")))
		if ch2_objective != "":
			return ServiceScreen.pretty(ch2_objective.trim_prefix(
					"obj_ch2_").substr(3))
	if save != null:
		var chapter := int((save.get("state") as Dictionary).get(
				"chapter", 1))
		if chapter >= 3:
			var flag := ChapterAuthoring.next_flag(save.get("state"))
			return "Chapter %d: %s%s" % [
					chapter, ChapterAuthoring.title(chapter),
					"" if flag == "" else " — " + flag.trim_prefix(
							"flag_ch%d_" % chapter).replace("_", " ")]
	# Post-meal Second Bowl states with no displayed objective yet:
	# objective must still point at Alba, never generic explore.
	if save != null and quest != null and _flag("flag_first_meal_done") \
			and int((save.get("state") as Dictionary).get(
				"chapter", 1)) == 1:
		var quest_state := String(quest.call("quest",
			save.get("state")).get("state", ""))
		if quest_state in ["not_offered", "offered", "abandoned"]:
			return "Talk to Alba in Briarford."
		if quest_state == "complete":
			return "Rest at Alba's house. The light that stayed."
	for pair: Array in MAIN_OBJECTIVE_TEXT:
		if not _flag(String(pair[0])):
			return String(pair[1])
	return "Explore Briarford"


# ------------------------------------------------- six-lane wiring
func _wire_lanes() -> void:
	# Systems lane: plain RefCounted state holders.
	systems = {
		"progression": SysProgression.new(),
		"inventory": SysInventory.new(),
		"cooking": SysCooking.new(),
		"crafting": SysCrafting.new(),
		"recovery": SysRecovery.new(),
	}
	ch2_quest = Ch2CinderHaloQuest.new()
	# Audio lane: wiring + event registry + controller-owned duck.
	audio = AudioWiring.new()
	audio.name = "AudioManager"
	add_child(audio)
	audio_registry = AudioEventRegistry.new()
	# UiKit cues (front-end/pause/HUD/dialogue skip) share this
	# registry's cooldown domain instead of bypassing it (cycle20).
	audio.set("event_registry", audio_registry)
	duck = AudioDuckController.new()
	duck.name = "AudioDuckController"
	add_child(duck)
	# Dialogue duck + advance cue are main-owned (AUDIO-02):
	# _on_dialogue_started/finished duck, line_shown dispatches the
	# registry dialogue_advance event. AudioWiring.bind_dialogue is
	# deliberately not also bound, or the advance cue would double.
	# Pause panel was built before the audio buses existed; re-apply
	# its persisted volumes now that AudioWiring owns the buses.
	if mobile_hud != null:
		var panel: Node = mobile_hud.get("pause_panel")
		if panel != null:
			panel.set("audio_manager", audio)
			panel.set("duck_controller", duck)
			if panel.has_method("apply_volumes"):
				panel.call("apply_volumes")
	# VFX lane: pooled manager + surface table.
	vfx = VfxManager.new()
	vfx.name = "VfxManager"
	add_child(vfx)
	if vfx.has_method("prewarm"):
		vfx.call("prewarm") # off-tree tests never get _ready
	surface = SurfaceResponse.new()
	# World lane: focus/camera paths + plan/interactable signals.
	# Main drives update_focus (auto_tick off) so ctx carries combat/
	# flags and the ford speed factor lands in the same tick.
	world_systems = _instance_scene(WORLD_SYSTEMS_PATH, "WorldSystems")
	if world_systems != null:
		world_systems.set("auto_tick", false)
		world_systems.set("focus_path", NodePath("../ElyraProto"))
		world_systems.set("camera_path", NodePath("../CameraRig/Camera3D"))
		world_systems.connect("chunk_plan", _on_chunk_plan)
		world_systems.connect("current_interactable_changed",
				_on_current_interactable)
	# Front-end lane: boot title over the composed world.
	front_end = _instance_scene(FRONT_END_PATH, "FrontEndFlow")
	if front_end != null:
		front_end.set("slot_provider", _slot_summaries)
		front_end.connect("continue_requested", _on_front_load)
		front_end.connect("load_requested", _on_front_load)
		front_end.connect("new_game_requested", _on_front_new_game)
		front_end.connect("delete_slot_requested", _on_front_delete)
		front_end.connect("settings_requested", _on_front_settings)
	# Combat lane signals -> audio/VFX/HUD/death routing.
	player.attacked.connect(_on_player_attacked)
	player.skill_used.connect(_on_player_skill)
	player.form_changed.connect(_on_player_form_changed)
	player.ultimate_activated.connect(_on_player_ultimate)
	player.dashed.connect(func() -> void: _dispatch_audio(&"dash"))
	player.health_changed.connect(_on_player_health)
	player.died.connect(_on_player_died)
	# Service screens + authored region service points.
	service_screen = ServiceScreen.new()
	service_screen.name = "ServiceScreen"
	add_child(service_screen)
	service_screen.changed.connect(_on_service_changed)
	service_screen.service_requested.connect(_on_service_requested)
	service_screen.closed.connect(func() -> void:
		# Sanctuary has its own registered close cue (cycle20: it
		# sat silent while the generic cancel played); mode is
		# retained after close(), other modes keep ui_cancel.
		_dispatch_audio(&"sanctuary_menu_close"
				if service_screen.mode == "sanctuary"
				else &"ui_cancel")
		_set_hud_context(&"town") # flow exists to menu-close (row 11)
		_refresh_audio_state())
	if world_systems != null:
		var registry: RefCounted = world_systems.get("interactables")
		if registry != null:
			RegionAuthoring.register_services(registry)
	perf_report = SysPerfBudget.audit(self) # estimate only; device NOT RUN
	perf_report["culled_worst"] = SysPerfBudget.culled_audit(
			self, player.global_position)


func _slot_summaries() -> Array:
	if not slot_summaries_override.is_empty():
		return slot_summaries_override.duplicate()
	if not persist_enabled and not slot_summary_override.is_valid():
		return [{}, {}, {}] # tests never read the real slots
	var out: Array = []
	for slot in 3:
		var summary: Dictionary = slot_summary_override.call(slot) \
				if slot_summary_override.is_valid() \
				else SaveGame.slot_summary(slot)
		out.append(_presentable_summary(summary))
	return out


## Only a truly empty slot collapses to {} (FrontEndFlow's empty
## marker). Corrupt/recovered/occupied summaries keep status+errors
## verbatim even at saved_at_unix <= 0: collapsing those presented a
## damaged save as Empty and let New Game overwrite it silently.
static func _presentable_summary(summary: Dictionary) -> Dictionary:
	var status := String(summary.get("status", ""))
	if status != "" and status != "empty":
		return summary
	return summary if int(summary.get("saved_at_unix", 0)) > 0 else {}


func _set_hud_visible(shown: bool) -> void:
	if mobile_hud == null:
		return
	for child: Node in mobile_hud.get_children():
		if child is CanvasLayer:
			(child as CanvasLayer).visible = shown


func _start_game() -> void:
	game_started = true
	_set_hud_visible(true)
	if front_end != null and front_end.get("_root") != null:
		front_end.call("hide_flow")
	_apply_loaded_state(true)
	_refresh_objective()
	_dispatch_audio(&"ui_confirm")
	try_story_trigger("ch1_wake") # fresh save; gate no-ops on resume
	_audio_music_state = &"" # force re-dispatch from live state
	_audio_ambience_zone = &""
	_refresh_audio_state()


func _on_front_load(slot: int) -> void:
	if save == null:
		return
	if persist_enabled or load_slot_override.is_valid():
		var result: Dictionary = load_slot_override.call(slot) \
				if load_slot_override.is_valid() \
				else SaveGame.load_slot_with_autosave(slot) # S-10 merge
		if not bool(result.get("ok", false)):
			# Damaged/empty slot: refuse honestly. Never swap in the
			# default state as a silent new game, never claim the
			# slot, never start; surface the damaged state on the
			# title (FrontEndFlow warning + refreshed summaries).
			var errs: Variant = result.get("errors", [])
			last_load_refusal = {"slot": slot,
					"source": String(result.get("source", "default")),
					"errors": (errs as Array).duplicate()
							if typeof(errs) == TYPE_ARRAY else [str(errs)]}
			if front_end != null \
					and front_end.has_method("set_slot_summaries"):
				front_end.call("set_slot_summaries", _slot_summaries())
				if front_end.get("_root") != null:
					front_end.call("show_title")
			return
		save.set("state", result.get("state", SaveGame.default_state()))
	last_load_refusal = {}
	last_respawn_refusal = {}
	current_slot = slot
	_start_game()


func _on_front_new_game(slot: int) -> void:
	if save == null:
		return
	current_slot = slot
	save.set("state", SaveGame.default_state())
	last_respawn_refusal = {}
	_reset_systems()
	if world_systems != null:
		world_systems.get("ledger").call("import_state", {})
	player.hp = Combat3DPlayerProto.MAX_HP
	_sync_story_unlocks() # fresh state: Dual only, Dawnbrand locked
	player.set_form(Combat3DFormKit.Form.DUAL)
	if persist_enabled:
		# S-10: the previous profile's autosave in this slot must
		# never resurrect over the fresh manual claim.
		SaveGame.clear_autosave(slot)
	# Claim the slot at once (overwrite confirmed). A failed claim
	# is recorded centrally (last_persist_*) and warned, never
	# silently presented as claimed: the old manual file is still
	# what the title will show until a later write lands.
	if persist_enabled and not _persist(true):
		push_warning("New-game slot claim did not land: %s"
				% last_persist_reason)
	elif not persist_enabled:
		_persist(true)
	_start_game()


func _on_front_delete(slot: int) -> void:
	if persist_enabled:
		SaveGame.clear_autosave(slot) # S-10: delete means both files
		var path := SaveGame.slot_path(slot)
		if path != "":
			for suffix: String in ["", ".bak", ".tmp"]:
				var full := ProjectSettings.globalize_path(path + suffix)
				if FileAccess.file_exists(path + suffix):
					DirAccess.remove_absolute(full)
	if front_end != null and front_end.has_method("set_slot_summaries"):
		front_end.call("set_slot_summaries", _slot_summaries())


func _on_front_settings() -> void:
	if _hud_ready():
		var panel: Node = mobile_hud.get("pause_panel")
		if panel != null and panel.has_method("open_settings"):
			panel.call("open_settings")


func _on_save_and_title() -> void:
	# Exit to title either way (never trap the player in-session),
	# but a failed manual write is recorded centrally and warned:
	# the title summaries below show the last landed save, and
	# last_persist_ok=false is the honest verdict, not "saved".
	if not _persist(true) and persist_enabled:
		push_warning("Save-and-title write did not land: %s"
				% last_persist_reason)
		_dispatch_audio(&"ui_denied")
	_release_hd2d_streamed() # session boundary: title holds loco only
	game_started = false
	_set_hud_visible(false)
	if front_end != null and front_end.get("_root") != null:
		front_end.call("set_slot_summaries", _slot_summaries())
		front_end.call("show_title")


# ---------------------------------------------- systems state <-> save
func _reset_systems() -> void:
	systems = {
		"progression": SysProgression.new(),
		"inventory": SysInventory.new(),
		"cooking": SysCooking.new(),
		"crafting": SysCrafting.new(),
		"recovery": SysRecovery.new(),
	}


## Systems + ledger + interactable deltas ride in world_deltas plain
## data (validate() drops unknown top-level keys; depth/breadth caps
## in SaveGame bound them). D1 flask charges + ult debt ride here
## too (recovery dict + flat mirrors for older readers).
func _sync_state_from_live() -> void:
	if save == null:
		return
	var state: Dictionary = save.get("state")
	state["hp"] = player.hp
	state["max_hp"] = Combat3DPlayerProto.MAX_HP
	state["form"] = FORM_IDS[clampi(player.form, 0, 2)]
	var deltas: Dictionary = state.get("world_deltas", {})
	var sys: Dictionary = {"consumable_model": SysBalance.CONSUMABLE_MODEL}
	for key: String in ["progression", "inventory", "cooking", "crafting"]:
		var holder: RefCounted = systems.get(key)
		if holder != null and holder.has_method("to_dict"):
			sys[key] = holder.call("to_dict")
	var recovery: RefCounted = systems.get("recovery")
	if recovery != null:
		sys["ult_debt"] = float(recovery.get("ult_debt"))
		if recovery.has_method("to_dict"):
			sys["recovery"] = recovery.call("to_dict")
		if recovery.has_method("flask_charges"):
			sys["flask_charges"] = int(recovery.call("flask_charges"))
	deltas["systems"] = sys
	if world_systems != null:
		deltas["sanctuary_ledger"] = world_systems.get("ledger") \
				.call("export_state")
		deltas["interactables"] = world_systems.get("interactables") \
				.call("export_deltas")
	state["world_deltas"] = deltas
	save.set("state", state)


func _apply_loaded_state(place_player: bool) -> void:
	if save == null:
		return
	var state: Dictionary = save.get("state")
	_sync_story_unlocks() # proto gates must match quest truth first
	_low_hp_warned = float(state.get("hp", 100.0)) \
			<= 0.25 * Combat3DPlayerProto.MAX_HP
	_dawnbrand_cooling = false
	player.hp = clampf(float(state.get("hp", player.hp)), 1.0,
			Combat3DPlayerProto.MAX_HP)
	var form_index := FORM_IDS.find(String(state.get("form", "dual_blades")))
	# Story unlocks govern restore too: a save naming Sword in
	# Ch.1 (or Scythe before Ch.4) wakes as Dual, and the state
	# is corrected so the next persist cannot resurrect it.
	if form_index < 0 or not _can_use_form_id(FORM_IDS[form_index]):
		form_index = 0
		state["form"] = FORM_IDS[0]
	player.set_form(form_index)
	var deltas: Dictionary = state.get("world_deltas", {})
	# Corrupt-save inner types fail closed: only Dictionaries reach
	# from_dict (typed param would error on string/array slots).
	var sys: Dictionary = deltas.get("systems", {}) \
			if typeof(deltas.get("systems")) == TYPE_DICTIONARY else {}
	for key: String in ["progression", "inventory", "cooking", "crafting"]:
		var holder: RefCounted = systems.get(key)
		if holder != null and typeof(sys.get(key)) == TYPE_DICTIONARY \
				and holder.has_method("from_dict"):
			holder.call("from_dict", sys[key])
	var recovery: RefCounted = systems.get("recovery")
	if recovery != null:
		if typeof(sys.get("recovery")) == TYPE_DICTIONARY \
				and recovery.has_method("from_dict"):
			recovery.call("from_dict", sys["recovery"])
		else:
			# Pre-flask save: ult debt as before, charges missing
			# key = legacy full flask (SysRecovery.from_dict rule);
			# a flat flask_charges mirror, if present, is honoured.
			var legacy := {"ult_debt": sys.get("ult_debt", 0.0)}
			if sys.has("flask_charges"):
				legacy["flask_charges"] = sys["flask_charges"]
			if recovery.has_method("from_dict"):
				recovery.call("from_dict", legacy)
			else:
				recovery.set("ult_debt",
						maxf(float(sys.get("ult_debt", 0.0)), 0.0))
		_prev_player_hp = player.hp
		_refresh_flask_hud()
	if world_systems != null:
		var ledger: RefCounted = world_systems.get("ledger")
		if deltas.has("sanctuary_ledger"):
			ledger.call("import_state", deltas["sanctuary_ledger"])
		else: # seed ledger from the save's own sanctuary fields
			ledger.call("import_state", {
				"discovered_sanctuaries":
					state.get("discovered_sanctuaries", []),
				"sanctuary_id": String(state.get("sanctuary_id", ""))})
		var registry: RefCounted = world_systems.get("interactables")
		if deltas.has("interactables") \
				and registry.has_method("import_deltas"):
			registry.call("import_deltas", deltas["interactables"])
	if place_player:
		var sid := String(state.get("sanctuary_id", "western_awakening"))
		if SANCTUARY_POS.has(sid) \
				and not (state.get("quest_flags", {}) as Dictionary).is_empty():
			player.global_position = SANCTUARY_POS[sid] + Vector3.UP
			_rig.global_position = player.global_position
	_apply_state_swaps()
	_sync_boss_load_state() # A-118: boss identity from save flags
	_sync_dialogue_seen()
	_alba_reoffer_shown = false
	_alba_abandon_shown = false
	_sync_hud_combat()


## Feed DialogueBox the save's seen_dialogue (authoritative for
## the first-viewing skip guard). Called on wire, on load/new
## game (via _apply_loaded_state) and after every dialogue finish.
func _sync_dialogue_seen() -> void:
	if dialogue == null or save == null \
			or not dialogue.has_method("set_seen_sequences"):
		return
	var seen: Variant = (save.get("state") as Dictionary).get(
			"seen_dialogue", [])
	dialogue.call("set_seen_sequences",
			(seen as Array).duplicate() if typeof(seen) == TYPE_ARRAY
			else [])


## Authoritative proto sync (combat cycle2): the 3D player now
## enforces locked verbs itself, so every load/new-game/unlock
## beat (and every input gate below, in case state moved through
## a path main did not witness) re-derives from quest truth.
## apply_story_unlocks replaces, never widens; debug_unlock_all
## (QA probe/arena only) is untouched by it.
func _sync_story_unlocks() -> void:
	if player == null or quest == null or save == null \
			or not quest.has_method("story_unlocks"):
		return
	player.apply_story_unlocks(
			quest.call("story_unlocks", save.get("state")))


## Objectives-tab abandon initiation (UI cycle2): Second Bowl only;
## quest.abandon guards active/retired, returns pot to kitchen,
## deliveries persist. Alba reaccept flow is try_alba_interact.
func _on_quest_abandon(quest_id: String) -> bool:
	if quest_id != "sq_west_second_bowl" or quest == null \
			or save == null or not quest.has_method("abandon"):
		return false
	var verdict: Dictionary = quest.call("abandon", save.get("state"))
	if not bool(verdict.get("ok", false)):
		_dispatch_audio(&"ui_denied")
		return false
	_alba_abandon_shown = false # first Alba talk plays abandon line
	_dispatch_audio(&"quest_update")
	_persist()
	_refresh_objective()
	return true


# ------------------------------------------------- story unlock gates
## SecondBowlQuest.can_use_* is the single unlock truth (Dual at
## spawn, Dawnbrand Arc at resonance, Sword Ch.2, Scythe Ch.4,
## ultimate Ch.8). Missing quest/save fails closed except Dual,
## the spawn form, so a wiring gap can never grant late forms.
func _can_use_form_id(form_id: String) -> bool:
	if quest == null or save == null \
			or not quest.has_method("can_use_form"):
		return form_id == "dual_blades"
	return bool(quest.call("can_use_form", save.get("state"), form_id))


func _can_use_skill_slot(slot: int) -> bool:
	if quest == null or save == null or player == null \
			or not quest.has_method("can_use_skill"):
		return false
	return bool(quest.call("can_use_skill", save.get("state"),
			FORM_IDS[clampi(player.form, 0, 2)], slot))


func _can_use_ultimate() -> bool:
	if quest == null or save == null \
			or not quest.has_method("can_use_ultimate"):
		return false
	return bool(quest.call("can_use_ultimate", save.get("state")))


## Next form a swap would actually reach ("" when only the
## current form is unlocked, so the HUD shows no swap arrow).
func _next_unlocked_form_id() -> String:
	for step in range(1, 4):
		var candidate := FORM_IDS[(player.form + step) % 3]
		if _can_use_form_id(candidate):
			return candidate if candidate != FORM_IDS[player.form] \
					else ""
	return ""


# ---------------------------------------------------- settings wiring
func _apply_initial_settings() -> void:
	if mobile_hud == null or not mobile_hud.has_method("get_setting"):
		return
	for key: StringName in [&"marker_mode", &"haptics", &"text_speed"]:
		var value: Variant = mobile_hud.call("get_setting", key)
		if value != null:
			_on_setting_changed(key, value)


func _on_setting_changed(key: StringName, value: Variant) -> void:
	match key:
		&"marker_mode":
			marker_mode = String(value) if String(value) in \
					["Full", "Direction", "Off"] else "Full"
		&"haptics":
			haptics_enabled = bool(value)
		&"text_speed":
			text_speed = clampf(float(value), 0.5, 2.0)
			_apply_text_speed()


## DialogueBox currently reveals at a const CHARS_PER_SECOND and
## exposes no text_speed property/setter (dialogue.gd is outside
## this lane), so this applies the moment that interface lands
## and stores the value meanwhile; reveal speed is unchanged
## until then (reported, not faked).
func _apply_text_speed() -> void:
	if dialogue == null:
		return
	if dialogue.has_method("set_text_speed"):
		dialogue.call("set_text_speed", text_speed)
		return
	for prop: Dictionary in dialogue.get_property_list():
		if String(prop.get("name", "")) == "text_speed":
			dialogue.set("text_speed", text_speed)
			return


func _vibrate(duration_ms: int) -> void:
	if haptics_enabled:
		Input.vibrate_handheld(duration_ms)


func _sync_hud_combat() -> void:
	_sync_story_unlocks()
	if not _hud_ready():
		return
	_bind_hud()
	if mobile_hud.has_method("set_form_state"):
		mobile_hud.call("set_form_state", FORM_IDS[player.form],
				_next_unlocked_form_id())
	if mobile_hud.has_method("set_shards"):
		mobile_hud.call("set_shards", 12, 12)
	_refresh_flask_hud()
	_refresh_cooldown_hud()


## D1 flask HUD truth: charge pips + locked state (empty flask or
## mid-drink press = denied cue, never a silent no-op). Safe
## before the HUD exists (off-tree tests, boot order).
func _refresh_flask_hud() -> void:
	if not _hud_ready():
		return
	var recovery: RefCounted = systems.get("recovery")
	var charges := SysBalance.CONSUMABLE_CHARGES_MAX
	var drinking := false
	if recovery != null:
		if recovery.has_method("flask_charges"):
			charges = int(recovery.call("flask_charges"))
		if recovery.has_method("is_drinking"):
			drinking = bool(recovery.call("is_drinking"))
	if mobile_hud.has_method("set_flask_charges"):
		mobile_hud.call("set_flask_charges", charges,
				SysBalance.CONSUMABLE_CHARGES_MAX)
	if mobile_hud.has_method("set_action_state"):
		mobile_hud.call("set_action_state", &"flask",
				charges < 1 or drinking, 0.0 if drinking else 1.0)


func _refresh_cooldown_hud() -> void:
	_tick_dawnbrand_ready()
	if not _hud_ready() or not mobile_hud.has_method("set_action_state"):
		return
	var actions: Array[StringName] = [&"skill_dawnbrand", &"skill_2",
			&"skill_3"]
	for slot in 3:
		var total := float(Combat3DFormKit.skill(player.form, slot) \
				.get("cooldown", 1.0))
		var left := player.skill_cooldown_left(slot)
		# Story-locked skills read locked (denied cue on press),
		# not merely on cooldown: Dawnbrand before resonance,
		# S2/S3 until their crystal milestones exist in save.
		mobile_hud.call("set_action_state", actions[slot],
				left > 0.0 or not _can_use_skill_slot(slot),
				1.0 - clampf(left / maxf(total, 0.01), 0.0, 1.0))
	mobile_hud.call("set_action_state", &"ultimate",
			player.ult_cooldown_left > 0.0 or player.hp <= 1.0
					or not _can_use_ultimate(),
			1.0 if player.ult_cooldown_left <= 0.0 else 0.0)


# ------------------------------------------------------- audio / VFX
## Single audio route (audio cycle2): emit_event dispatches and
## acquires the controller-owned duck (ultimate/death) itself;
## main must not also acquire (one owner). Attempts are recorded
## (last_audio_event/history) so routing is headless-testable
## off-tree, where play_cue honestly refuses; audibility/mix
## remain NOT RUN. Wiring-owned ducks never bus-acquire.
func _record_audio(event: StringName,
		result: Dictionary) -> Dictionary:
	last_audio_event = event
	last_audio_result = result
	audio_event_history.append(event)
	while audio_event_history.size() > 64:
		audio_event_history.pop_front()
	return result


func _dispatch_audio(event: StringName) -> Dictionary:
	if audio_registry == null or audio == null:
		return _record_audio(event,
				{"ok": false, "reason": "audio_missing"})
	if audio_registry.has_method("emit_event"):
		return _record_audio(event, audio_registry.call(
				"emit_event", event, audio, duck))
	return _record_audio(event,
			audio_registry.call("dispatch", event, audio))


func _dispatch_enemy_audio(enemy: Combat3DRemnantDummy,
		verb: StringName) -> Dictionary:
	if audio_registry == null or audio == null or enemy == null:
		return _record_audio(verb,
				{"ok": false, "reason": "audio_missing"})
	var event := StringName(audio_registry.call("enemy_event",
			StringName(enemy.archetype), verb)) \
			if audio_registry.has_method("enemy_event") else verb
	return _record_audio(event, audio_registry.call("emit_enemy",
			StringName(enemy.archetype), verb, audio, duck))


func _dispatch_boss_audio(verb: StringName) -> Dictionary:
	if audio_registry == null or audio == null:
		return _record_audio(verb,
				{"ok": false, "reason": "audio_missing"})
	var event := StringName(audio_registry.call("boss_event", verb)) \
			if audio_registry.has_method("boss_event") else verb
	return _record_audio(event, audio_registry.call("emit_boss",
			verb, audio, duck))


## Music-state priority (AUDIO-02, Playbook 14 §3.2): boss > combat
## (incl. exit hold) > chapter close > sanctuary > explore. Pure so
## the transition table is headless-testable.
static func music_state_for(boss_aggro: bool, any_aggro: bool,
		combat_hold: bool, close_hold: bool,
		near_sanctuary: bool) -> StringName:
	if boss_aggro:
		return &"boss"
	if any_aggro or combat_hold:
		return &"combat"
	if close_hold:
		return &"close"
	if near_sanctuary:
		return &"sanctuary"
	return &"explore"


## Ambience zone from geography alone (AUDIO-02). Anchor radii reuse
## authored spawns/zones (RegionAuthoring) and staging points; the
## world lane owns refining these into authored zone volumes.
## Interior/sanctuary-hum/close overrides live in
## _desired_ambience_zone. Far from every anchor is road_ruins
## (wilds), never the Briarford town loop in a later chapter region.
static func ambience_zone_at(pos: Vector3) -> StringName:
	# [zone, centre, radius] in priority order.
	var anchors: Array = [
		[&"corruption_pool", Vector3(29, 0, 5), 9.0], # ford pocket
		[&"corruption_pool", Vector3(218, 0, 0), 9.0], # Gate Widow
		[&"battlefield", Vector3(-30, 0, -14), 16.0], # west approach
		[&"aldenmere", Vector3(192, 0, 0), 18.0], # Ch2 ruin approach
		[&"road_ruins", Vector3(18, 0, -14), 10.0], # Veywatch gate
		[&"road_ruins", Vector3(146, 0, 0), 14.0], # Millow route
		[&"road_ruins", Vector3(226, 0, 0), 12.0], # Ch2 close road
		[&"briarford", Vector3(1.8, 0, -6.8), 32.0], # town+spawn (4,22)
	]
	for anchor: Array in anchors:
		if _flat_dist(pos, anchor[1]) <= float(anchor[2]):
			return anchor[0]
	return &"road_ruins"


func _near_sanctuary() -> bool:
	for sid: String in SANCTUARY_POS:
		if _flat_dist(player.global_position, SANCTUARY_POS[sid]) \
				<= SANCTUARY_AUDIO_RADIUS:
			return true
	return false


func _aggro_state() -> Dictionary:
	var any_aggro := false
	var boss_aggro := false
	for entry: Dictionary in region_enemies:
		var enemy: Combat3DRemnantDummy = entry["node"]
		if enemy != null and enemy.alive \
				and bool(entry.get("aggroed", false)):
			any_aggro = true
			if enemy.is_boss:
				boss_aggro = true
	return {"any": any_aggro, "boss": boss_aggro}


func _desired_music_state() -> StringName:
	var aggro := _aggro_state()
	return music_state_for(bool(aggro["boss"]), bool(aggro["any"]),
		_combat_hold_left > 0.0, _close_hold_left > 0.0,
		_near_sanctuary())


func _desired_ambience_zone() -> StringName:
	if _close_hold_left > 0.0:
		return &"interior_night" # night close (listening-prep doc)
	if _near_sanctuary():
		return &"sanctuary_hum"
	var hearth_dialogue := _audio_dialogue_id in [
		"ch1_briarford", "sq_second_bowl_offer",
		"sq_second_bowl_complete"]
	if hearth_dialogue or (service_screen != null
			and service_screen.is_open()):
		return &"interior_hearth"
	return ambience_zone_at(player.global_position)


## Dispatch music/ambience transitions from live game state; only
## on change. Off-tree/missing audio leaves the dispatched markers
## stale so the first in-tree tick still sends the state.
func _refresh_audio_state() -> bool:
	if audio_registry == null or audio == null \
			or not is_inside_tree() or player == null:
		return false
	var music := _desired_music_state()
	if music != _audio_music_state:
		if bool(audio_registry.call("set_music_state", music, audio)):
			_audio_music_state = music
	var zone := _desired_ambience_zone()
	if zone != _audio_ambience_zone:
		if bool(audio_registry.call("set_ambience_zone", zone, audio)):
			_audio_ambience_zone = zone
	return true


## Dawnbrand ready: cooldown >0 -> 0 edge, once per cycle, only
## while unlocked. Armed only by seeing it cooling, so load /
## resonance itself never chirps.
func _tick_dawnbrand_ready() -> void:
	if player == null:
		return
	var cooling := player.skill_cooldowns[0] > 0.0
	if cooling:
		_dawnbrand_cooling = true
	elif _dawnbrand_cooling:
		_dawnbrand_cooling = false
		if player.is_dawnbrand_unlocked():
			_dispatch_audio(&"dawnbrand_ready")


## Low-HP warn: crossing <=25% downward, re-armed above 35%.
func _tick_low_hp() -> void:
	if player == null:
		return
	var frac := player.hp / Combat3DPlayerProto.MAX_HP
	if frac > 0.35:
		_low_hp_warned = false
	elif frac <= 0.25 and player.hp > 0.0 and not _low_hp_warned:
		_low_hp_warned = true
		_dispatch_audio(&"low_hp_warn")


## Per-physics-tick audio state: holds decay, aggro refreshes the
## combat hold, a live close dialogue pins the close hold.
func _tick_audio_state(delta: float) -> void:
	_tick_dawnbrand_ready()
	_tick_low_hp()
	if bool(_aggro_state()["any"]):
		_combat_hold_left = COMBAT_HOLD_S
	else:
		_combat_hold_left = maxf(_combat_hold_left - delta, 0.0)
	if _audio_dialogue_id.ends_with("_close"):
		_close_hold_left = maxf(_close_hold_left, CLOSE_HOLD_S)
	else:
		_close_hold_left = maxf(_close_hold_left - delta, 0.0)
	_refresh_audio_state()


func _on_player_attacked(_target_id: int, hit: bool) -> void:
	_pulse_hd2d_crystals(1.0)
	_dispatch_audio(&"hit_confirm" if hit else &"shard_swing")
	if hit and _dummy != null and vfx != null:
		vfx.call("spawn_hit_sparks", _dummy.global_position + Vector3.UP,
				player.facing)


func _on_player_skill(form: int, slot: int, hits: int) -> void:
	_pulse_hd2d_crystals(1.2)
	if Combat3DFormKit.skill_id(form, slot) == "dawnbrand_arc":
		_dispatch_audio(&"dawnbrand_cast")
		_dispatch_audio(&"dawnbrand_arc")
		if hits > 0:
			_dispatch_audio(&"dawnbrand_impact")
	else:
		_dispatch_audio(&"hit_confirm" if hits > 0 else &"shard_swing")
	if hits > 0 and _dummy != null and vfx != null:
		vfx.call("spawn_hit_sparks", _dummy.global_position + Vector3.UP,
				player.facing)
	_refresh_cooldown_hud()


func _on_player_form_changed(form: int) -> void:
	if form == _last_form: # set_form re-emits on load/attack; no re-transform
		_sync_hud_combat()
		return
	_last_form = form
	_dispatch_audio(&"shard_assemble")
	if vfx != null and player.shards != null:
		var positions: Array = player.shards.shard_positions()
		vfx.call("spawn_shard_transform",
				player.global_position + Vector3.UP, positions, positions)
	_sync_hud_combat()
	if save != null:
		(save.get("state") as Dictionary)["form"] = FORM_IDS[form]


func _on_player_ultimate(cost_paid: float, _mult: float) -> void:
	_vibrate(60)
	_pulse_hd2d_crystals(1.5)
	var recovery: RefCounted = systems.get("recovery")
	if recovery != null:
		recovery.call("note_ultimate_self_damage", cost_paid)
	_dispatch_audio(&"ultimate")
	if vfx != null:
		vfx.call("spawn_halo", player.global_position + Vector3.UP, 1.4)
	_refresh_cooldown_hud()


## D1 flask drink (touch FLASK / keyboard flask action). Charge
## spends at drink start inside SysRecovery; refusals (empty,
## already drinking, full/ceiling HP, dialogue/service open, game
## not started) spend nothing and deny audibly. Returns the
## recovery verdict dict for tests/UI.
func try_use_flask() -> Dictionary:
	var recovery: RefCounted = systems.get("recovery")
	if recovery == null or not recovery.has_method("use_flask"):
		last_flask_result = {"ok": false, "reason": "recovery_missing"}
		return last_flask_result
	var talking := (dialogue != null
			and dialogue.has_method("is_active")
			and bool(dialogue.call("is_active"))) \
			or (service_screen != null and service_screen.is_open())
	if talking or (boot_front_end and not game_started
			and is_inside_tree()):
		last_flask_result = {"ok": false, "reason": "busy",
				"charges_left": int(recovery.call("flask_charges"))}
		_dispatch_audio(&"ui_denied")
		return last_flask_result
	last_flask_result = recovery.call("use_flask", player.hp,
			Combat3DPlayerProto.MAX_HP, {})
	if bool(last_flask_result.get("ok", false)):
		# No dedicated flask cue exists in the registry yet; the
		# sanctuary heal cue is the honest existing heal sound
		# (audio lane may split a flask cue later, not invented).
		_dispatch_audio(&"sanctuary_heal")
		_persist() # spent charge must survive a crash/quit
	else:
		_dispatch_audio(&"ui_denied")
	_refresh_flask_hud()
	return last_flask_result


func _flask_drinking() -> bool:
	var recovery: RefCounted = systems.get("recovery")
	return recovery != null and recovery.has_method("is_drinking") \
			and bool(recovery.call("is_drinking"))


func _flask_locked() -> bool:
	var recovery: RefCounted = systems.get("recovery")
	return recovery != null and recovery.has_method("flask_lock_left") \
			and float(recovery.call("flask_lock_left")) > 0.0


## Advance the drink; heal lands on live HP. Called every physics
## tick (also while talking: a drink started before dialogue
## finishes rather than wedging, lock still gates movement).
func _tick_flask(delta: float) -> void:
	if not _flask_drinking():
		return
	var recovery: RefCounted = systems.get("recovery")
	var r: Dictionary = recovery.call("tick_flask", delta,
			player.hp, Combat3DPlayerProto.MAX_HP)
	if bool(r.get("ok", false)):
		player.hp = float(r.get("new_hp", player.hp))
		_prev_player_hp = player.hp # heal tick is not damage
	if not bool(r.get("drinking", false)):
		_refresh_flask_hud()
		_persist() # healed HP + spent charge land together


## Damage interrupts the drink (charge stays spent, D1). Any HP
## drop while drinking counts, including ult self-damage.
func _interrupt_flask_on_damage() -> void:
	var recovery: RefCounted = systems.get("recovery")
	if recovery != null and recovery.has_method("cancel_flask") \
			and bool(recovery.call("cancel_flask")):
		_dispatch_audio(&"ui_denied")
		_refresh_flask_hud()
		_persist()


func _on_player_health(hp: float, _max_hp: float) -> void:
	if _prev_player_hp >= 0.0 and hp < _prev_player_hp - 0.001 \
			and _flask_drinking():
		_interrupt_flask_on_damage()
	_prev_player_hp = hp
	_tick_low_hp()
	_refresh_cooldown_hud()


func _on_enemy_hurt(_amount: float, _hp_left: float,
		entry: Dictionary = {}) -> void:
	# Resist feedback: a hit landed while hyperarmor was active was
	# poise-resisted (no interrupt). 3D forms are not element-coded,
	# so there is no elemental-resist hook to emit from instead.
	var enemy: Combat3DRemnantDummy = entry.get("node")
	if enemy != null and enemy.alive and enemy.hyperarmor_active():
		_dispatch_audio(&"hit_resist") # resist replaces the hit cue
	elif enemy != null and not enemy.is_boss and _hp_left > 0.0:
		_dispatch_enemy_audio(enemy, &"hit") # lethal: defeat cue owns it
	if vfx != null and _dummy != null:
		vfx.call("spawn_hit_sparks", _dummy.global_position + Vector3.UP,
				-player.facing)


func _on_enemy_poise_broken(entry: Dictionary) -> void:
	var enemy: Combat3DRemnantDummy = entry.get("node")
	if enemy != null and enemy.is_boss:
		_dispatch_boss_audio(&"stagger")
	else:
		_dispatch_audio(&"stagger_break")


## Phase escalation (66/33) is a rise, not a telegraph: the next
## windup grant emits its own shape telegraph.
func _on_enemy_phase_changed(_phase: int, _entry: Dictionary) -> void:
	_dispatch_boss_audio(&"rise")


func _on_enemy_died() -> void:
	_on_region_enemy_died({"node": _dummy, "id": "ch1_ford_frontline",
			"quest_event": ""})


func _on_region_enemy_died(entry: Dictionary) -> void:
	_cancel_telegraph(entry)
	if String(entry.get("id", "")) == "ch1_ford_frontline":
		try_story_trigger("ch1_boss_outro") # gate: only after naming
	var quest_flag := String(entry.get("quest_flag", ""))
	if quest_flag != "" and save != null: # Ch3-12 boss beat (ordered)
		var before := int((save.get("state") as Dictionary).get(
				"chapter", 1))
		last_zone_result = ChapterAuthoring.advance(
				save.get("state"), quest_flag)
		if int((save.get("state") as Dictionary).get(
				"chapter", 1)) != before:
			_sync_story_unlocks() # chapter unlock beat
			_respawn_chapter_enemies()
	var quest_event := String(entry.get("quest_event", ""))
	if quest_event != "" and ch2_quest != null and save != null:
		last_zone_result = ch2_quest.call("on_event",
				save.get("state"), quest_event)
	var dead: Combat3DRemnantDummy = entry.get("node")
	if dead != null and dead.is_boss:
		_dispatch_boss_audio(&"defeat")
	elif dead != null:
		_dispatch_enemy_audio(dead, &"defeat")
	else:
		_dispatch_audio(&"hit_weakness") # legacy dummy-less entry
	# A-118 first-defeat gate: record a boss defeat in the save at
	# death (the _persist below lands it), so quitting before the
	# outro/beat dialogue finishes cannot re-farm the boss reward
	# or downgrade the boss to a normal enemy on reload. A repeat
	# boss kill (outro recovery, out-of-order chapter boss) pays
	# no XP/coin; normal enemies keep their repeat reward. An
	# out-of-order beat boss (Gate Widow) respawns on load / when
	# its beat comes up next — first defeat alone never retires
	# it, or the refused beat could never land (softlock).
	var reward := true
	if dead != null and dead.is_boss and save != null:
		var defeat_flag := _boss_first_defeat_flag(
				String(entry.get("id", "")))
		reward = not _flag(defeat_flag)
		if reward:
			var state: Dictionary = save.get("state")
			if typeof(state.get("quest_flags")) != TYPE_DICTIONARY:
				state["quest_flags"] = {}
			(state["quest_flags"] as Dictionary)[defeat_flag] = true
	var progression: RefCounted = systems.get("progression")
	if reward and progression != null and int(progression.call(
			"gain_xp", 25.0)) > 0: # tuning proposal, 48 owns balance
		_dispatch_audio(&"level_up")
	var inv: RefCounted = systems.get("inventory")
	if reward and inv != null: # coin source: vendor trade reachable (82)
		inv.set("coin", int(inv.get("coin"))
				+ (60 if dead != null and dead.is_boss else 12))
		_dispatch_audio(&"pickup_material")
	_persist()
	_refresh_objective()


# ------------------------------------------- death / objective failure
## Death is a full restore: ult debt never survives it (SAVE-01/02)
## and the flask refills (D1). A refused respawn wakes in-session at
## full HP, so debt still clears there — refill=false, because no
## sanctuary was reached and the flask must not refill.
func _clear_ult_debt(refill: bool = true) -> void:
	var recovery: RefCounted = systems.get("recovery")
	if recovery != null and recovery.has_method("clear_ult_debt"):
		recovery.call("clear_ult_debt", refill)


## Death -> sanctuary respawn (92/95). Quest/objective failure is a
## separate retry-in-place route and never comes through here.
func _on_player_died() -> void:
	_dispatch_audio(&"elyra_death")
	if save == null:
		_clear_ult_debt() # full restore + flask refill (D1)
		player.hp = Combat3DPlayerProto.MAX_HP
		_prev_player_hp = player.hp
		_refresh_flask_hud()
		player.velocity = Vector3.ZERO
		return
	last_respawn = SaveGame.respawn_at_sanctuary(
			save.get("state"), _last_death_cause,
			SANCTUARY_POS.keys())
	player.hp = float(last_respawn.get("hp", Combat3DPlayerProto.MAX_HP))
	player.velocity = Vector3.ZERO
	_cancel_telegraph()
	_combat_hold_left = 0.0 # respawn is sanctuary, not combat exit
	_close_hold_left = 0.0
	if not bool(last_respawn.get("ok", false)):
		# Honest refusal (e.g. newer-schema state): respawn left the
		# state untouched, so do not persist/sync, teleport, discover
		# or claim a sanctuary heal. Wake in-session at returned HP,
		# surface the refusal (objective chip + record + warning),
		# and leave slot/game_started/title-continue exactly as-is.
		var errs: Variant = last_respawn.get("errors", [])
		last_respawn_refusal = {"slot": current_slot,
				"reason": String(last_respawn.get("reason", "respawn_refused")),
				"errors": (errs as Array).duplicate()
						if typeof(errs) == TYPE_ARRAY else [str(errs)],
				"cause": String(last_respawn.get("cause", _last_death_cause))}
		push_warning("Respawn refused, save untouched: %s"
				% str(last_respawn_refusal))
		_clear_ult_debt(false) # in-session full-HP wake; no flask refill
		_prev_player_hp = player.hp
		_refresh_flask_hud()
		_refresh_objective()
		_refresh_audio_state()
		return
	last_respawn_refusal = {}
	_clear_ult_debt() # respawn is real: debt cleared, flask refilled
	_prev_player_hp = player.hp
	_refresh_flask_hud()
	var sid := String(last_respawn.get("sanctuary_id", "western_awakening"))
	if SANCTUARY_POS.has(sid):
		player.global_position = SANCTUARY_POS[sid] + Vector3.UP
		_rig.global_position = player.global_position
	if world_systems != null:
		world_systems.get("ledger").call("discover",
				"western_shrine" if sid == "western_awakening" else sid)
	if vfx != null:
		vfx.call("spawn_sanctuary_glow", player.global_position, 2.2)
	_dispatch_audio(&"sanctuary_heal")
	_release_hd2d_streamed() # respawned at sanctuary, combat over
	_persist()
	_refresh_objective()
	_refresh_audio_state()


## Route an objective failure to its owner: Ch2 proto machine when in
## its play window, else the current Second Bowl objective. Retry in
## place; story flags untouched; hint surfaces on the HUD chip only.
func fail_current_objective(cause: String = "") -> Dictionary:
	if save == null:
		return {"ok": false, "reason": "save_missing", "retry": false}
	var state: Dictionary = save.get("state")
	if int(state.get("chapter", 1)) == 2 and ch2_quest != null:
		last_objective_fail = ch2_quest.call(
				"fail_current_objective", state, cause)
	elif quest != null:
		var displayed: Array = quest.call("displayed_objectives", state)
		last_objective_fail = quest.call("fail_objective", state,
				String(displayed[0]) if not displayed.is_empty() else "",
				cause)
	else:
		last_objective_fail = {"ok": false, "reason": "quest_missing"}
	if bool(last_objective_fail.get("ok", false)):
		_persist()
		_refresh_objective()
	return last_objective_fail


# ---------------------------------------------------------- world lane
func _on_chunk_plan(plan: Dictionary) -> void:
	last_chunk_plan = plan # plans only; StreamingCoordinator executes loads


func _on_current_interactable(avail: Dictionary) -> void:
	current_interactable = avail
	var id := String(avail.get("id", ""))
	if id != "" and _interact_prompt_id == "":
		_dispatch_audio(&"interact_prompt") # edge only, not per-frame
	_interact_prompt_id = id


func _world_ctx() -> Dictionary:
	var flags: Dictionary = {}
	if save != null:
		flags = (save.get("state") as Dictionary).get("quest_flags", {})
	var in_combat := false
	for entry: Dictionary in region_enemies:
		var enemy: Combat3DRemnantDummy = entry["node"]
		if enemy.alive and player.global_position.distance_to(
				enemy.global_position) \
				< float(Combat3DRemnantDummy.ARCHETYPES[
						enemy.archetype]["aggro"]):
			in_combat = true
			break
	return {"flags": flags, "keys": [], "in_combat": in_combat}


func _tick_world(delta: float) -> void:
	if world_systems == null:
		return
	_world_accum += delta
	if _world_accum < 0.25:
		return
	_world_accum = 0.0
	var result: Dictionary = world_systems.call("update_focus",
			player.global_position, _camera.global_position, 0.25,
			_world_ctx())
	var water: RefCounted = world_systems.get("water")
	_ford_speed = float(water.call("speed_factor_for_depth",
			float(result.get("water_depth", 0.0))))
	_tick_quest_zones()


## Authored quest zones: Ch2 reach beats + Ch3-12 zone/defeat-
## fallback beats fire on entry through their flag machines (order/
## chapter refused upstream, never queued). Ch3-12 talk/collect/
## deliver beats are interact-only (try_chapter_interact).
func _tick_quest_zones() -> void:
	if save == null:
		return
	var state: Dictionary = save.get("state")
	var chapter := int(state.get("chapter", 1))
	if chapter == 1:
		_tick_early_visit_zones()
	elif chapter == 2 and ch2_quest != null:
		var zone := RegionAuthoring.zone_at(player.global_position)
		if zone.is_empty():
			return
		var result: Dictionary = ch2_quest.call("on_event", state,
				String(zone["event"]))
		if bool(result.get("ok", false)) \
				and not bool(result.get("already_done", false)):
			last_zone_result = result
			_dispatch_audio(&"quest_update")
			_sync_story_unlocks()
			_apply_state_swaps() # e.g. masonry ruins the marble house
			_sync_authored_bosses(true) # A-118: Widow beat up next
			_persist()
			_refresh_objective()
	elif chapter >= 3:
		var point := ChapterAuthoring.trigger_at(
				state, player.global_position)
		if point.is_empty() or String(point["kind"]) == "interact":
			return
		_fire_chapter_beat(String(point["flag"]))


## Early-arrival scenes (66 order protection): entering Briarford/
## Millow/Veywatch before the first meal plays the solo (pre-found)
## or escort (post-found) variant once; never sets main-chain flags.
func _tick_early_visit_zones() -> void:
	if dialogue != null and dialogue.has_method("is_active") \
			and bool(dialogue.call("is_active")):
		return
	var suffix := "escort" if _flag("flag_ch1_found_done") else "solo"
	for place: String in EARLY_VISIT_ZONES:
		var zone: Array = EARLY_VISIT_ZONES[place]
		if _flat_dist(player.global_position, zone[0]) <= float(zone[1]):
			try_story_trigger("ch1_early_%s_%s" % [place, suffix])
			return


## Advance one Ch3-12 beat + shared side effects. Returns result.
func _fire_chapter_beat(flag: String) -> Dictionary:
	var state: Dictionary = save.get("state")
	var before := int(state.get("chapter", 1))
	var result := ChapterAuthoring.advance(state, flag)
	if bool(result.get("ok", false)) \
			and String(result.get("reason", "")) != "already_set":
		last_zone_result = result
		_dispatch_audio(&"quest_update")
		_sync_story_unlocks() # chapter unlock beat (Sword/Scythe/ult)
		_apply_state_swaps()
		if int(state.get("chapter", 1)) != before:
			_respawn_chapter_enemies()
		_persist()
		_refresh_objective()
	return result


## Explicit-action Ch3-12 beat (talk/collect/deliver): proximity
## only offers the verb; interact fires it. No dialogue starts
## (none authorised past Ch1). "" = nothing offered here.
func try_chapter_interact() -> String:
	if save == null:
		return ""
	var state: Dictionary = save.get("state")
	if int(state.get("chapter", 1)) < 3:
		return ""
	var point := ChapterAuthoring.trigger_at(
			state, player.global_position)
	if point.is_empty() or String(point["kind"]) != "interact":
		return ""
	var result := _fire_chapter_beat(String(point["flag"]))
	return "chapter:" + String(point["flag"]) \
			if bool(result.get("ok", false)) \
			else "blocked:" + String(result.get("reason", "refused"))

func _quest_flags() -> Dictionary:
	if save == null:
		return {}
	var flags: Variant = (save.get("state") as Dictionary).get(
			"quest_flags", {})
	return flags if flags is Dictionary else {}


## State-alternate swaps everywhere models live: Briarford bases
## under main + streamed regions (present and future loads).
func _apply_state_swaps() -> void:
	var flags := _quest_flags()
	last_swap_errors = RegionAuthoring.apply_state_swaps(self, flags)
	var streaming := get_node_or_null("ModelStreaming")
	if streaming != null and streaming.has_method("set_state_flags"):
		streaming.call("set_state_flags", flags)


## Authored Ch2 trigger offering its verb here, or {}.
func _authored_trigger() -> Dictionary:
	return RegionAuthoring.authored_trigger_at(player.global_position)


## Explicit-action authored beat (protect/choice/Cinder): proximity
## only offers the verb; interact fires it through the quest flag
## machine. No dialogue starts (none authorised for Ch2).
func try_authored_interact() -> String:
	var trigger := _authored_trigger()
	if trigger.is_empty() or save == null:
		return ""
	last_authored_result = RegionAuthoring.try_authored_action(
			save.get("state"), player.global_position,
			String(trigger["action"]))
	if bool(last_authored_result.get("ok", false)):
		_dispatch_audio(&"quest_update")
		_sync_story_unlocks()
		_apply_state_swaps()
		_sync_authored_bosses(true) # A-118: Widow beat up next
		_persist()
		_refresh_objective()
		return "authored:" + String(trigger["id"])
	return "blocked:" + String(
			last_authored_result.get("reason", "refused"))


func _surface_tag() -> StringName:
	if _ford_speed < 0.9:
		return &"ford_bed"
	if player.global_position.distance_to(Vector3(-12.2, 0, -10.6)) < 4.0:
		return &"sanctuary_marble"
	return &"grass" if absf(player.global_position.x) > 14.0 \
			else &"plaza_stone"


func _tick_surface(delta: float, moving: bool) -> void:
	if not moving or surface == null:
		return
	_step_accum += delta
	if _step_accum < 0.38:
		return
	_step_accum = 0.0
	# Particles via SurfaceResponse, cue via registry step_* event
	# (cooldown/priority owned there; no double play). step_wood
	# still has no surface tag, so it stays silent until VFX lane.
	var response: Dictionary = surface.call("trigger", _surface_tag(),
			player.global_position, null, vfx)
	var cue := String(response.get("cue", ""))
	if cue != "":
		_dispatch_audio(StringName(cue))


## Sanctuary/shrine/door execution through the registry + ledger.
## Returns a result id for tests/UI; blocked shows its reason, never
## silently succeeds.
func try_world_interact() -> String:
	if world_systems == null or current_interactable.is_empty():
		return "no_interactable"
	var id := String(current_interactable.get("id", ""))
	var kind := String(current_interactable.get("kind", ""))
	var registry: RefCounted = world_systems.get("interactables")
	var ctx := _world_ctx()
	ctx["position"] = player.global_position
	var result: Dictionary = registry.call("execute", id, ctx)
	if not bool(result.get("ok", false)):
		_dispatch_audio(&"gate_resonance_denied"
				if _is_gate_id(id) else &"ui_denied")
		return "blocked:" + String(result.get("reason", ""))
	if kind == "sanctuary":
		var ledger_id := id.trim_suffix(".sanctuary")
		var first_discover := not _sanctuary_discovered(ledger_id)
		var rest: Dictionary = world_systems.call("rest_at", ledger_id)
		if not bool(rest.get("ok", false)):
			_dispatch_audio(&"ui_denied")
			return "blocked:" + String(rest.get("reason", ""))
		var recovery: RefCounted = systems.get("recovery")
		if recovery != null:
			var healed: Dictionary = recovery.call("heal",
					"sanctuary_rest", player.hp,
					Combat3DPlayerProto.MAX_HP, {"at_sanctuary": true})
			player.hp = float(healed.get("new_hp", player.hp))
		else:
			player.hp = Combat3DPlayerProto.MAX_HP
		if save != null and save.has_method("set_respawn_sanctuary"):
			save.call("set_respawn_sanctuary", ledger_id,
					Vector2(SANCTUARY_POS.get(ledger_id,
						Vector3.ZERO).x,
						SANCTUARY_POS.get(ledger_id, Vector3.ZERO).z))
		if vfx != null:
			vfx.call("spawn_sanctuary_glow", player.global_position, 2.2)
		_dispatch_audio(&"sanctuary_heal")
		if first_discover:
			_dispatch_audio(&"sanctuary_secured")
		_refresh_flask_hud() # sanctuary rest refilled the flask
		var manual_saved := _persist(true) # explicit save point (row 14)
		_release_hd2d_streamed() # sanctuary: streamed pages go
		var story := try_story_trigger("ch1_sanctuary") # resonance
		# Cycle16: sanctuary service UI is reachable from the live
		# interact. Rest semantics are unchanged (above); the menu
		# (repair / skill reset / leave) opens after resting,
		# except when the resonance dialogue just started — the
		# menu must not cover it, so it waits for the next
		# interact (the beat is one-shot, so that opens at once).
		var talking := dialogue != null \
			and dialogue.has_method("is_active") \
			and bool(dialogue.call("is_active"))
		if story != "ch1_sanctuary" and not talking \
				and service_screen != null:
			if service_screen.open_sanctuary(ledger_id, true,
					manual_saved):
				_dispatch_audio(&"sanctuary_menu_open") # cycle20
				_set_hud_context(&"dialogue") # gated like talk
				_refresh_audio_state()
		return "rest:" + ledger_id
	if kind in ["vendor", "hearth", "bench"]:
		var opened := open_service_screen(
				String(result.get("screen", kind)),
				String(result.get("vendor_id", "")))
		if not opened:
			_dispatch_audio(&"ui_denied")
		return ("service:" + kind) if opened else "blocked:screen"
	if kind == "shrine":
		# D1: shrine examine/resonance NEVER refills the flask.
		if vfx != null:
			vfx.call("spawn_sanctuary_glow", player.global_position, 1.4)
		_dispatch_audio(&"sanctuary_resonance")
		_persist()
		return "examine:" + id
	if kind in ["door", "lock", "shortcut"] and _is_gate_id(id) \
			and String(result.get("to_state", "")) == "open":
		_dispatch_audio(&"gate_resonance_open")
	else:
		_dispatch_audio(&"ui_tap")
	_persist()
	return "toggle:" + id


static func _is_gate_id(id: String) -> bool:
	return id.ends_with(".gate") or id.ends_with("_gate") \
			or id.contains(".gate.")


func _sanctuary_discovered(ledger_id: String) -> bool:
	if save == null:
		return true # unknown: never claim a first discover
	var state: Dictionary = save.get("state")
	var discovered: Array = state.get("discovered_sanctuaries", [])
	if discovered.has(ledger_id):
		return true
	# Ledger/save id alias for the awakening shrine.
	return ledger_id == "western_shrine" and (
			discovered.has("western_awakening")
			or String(state.get("sanctuary_id", ""))
				== "western_awakening" and not discovered.is_empty())


## Recipe unlocks from story beats (teachers in SysBalance data):
## first meal teaches Alba's soup; Second Bowl complete teaches the
## compote + repairer recipes; Ch2 teaches Maren/inn recipes.
## Writer triggers replace this mapping when they land.
func _sync_recipe_unlocks() -> void:
	var cooking: RefCounted = systems.get("cooking")
	var crafting: RefCounted = systems.get("crafting")
	if cooking == null or crafting == null:
		return
	if _flag("flag_first_meal_done"):
		cooking.call("learn", "alba_soup")
	var quest_state: Dictionary = quest.call("quest",
			save.get("state")) if quest != null and save != null else {}
	if String(quest_state.get("state", "")) == "complete":
		cooking.call("learn", "orchard_compote")
		crafting.call("learn", "craft_repair_kit")
		crafting.call("learn", "craft_carved_bird")
	if save != null and int((save.get("state") as Dictionary).get(
			"chapter", 1)) >= 2:
		cooking.call("learn", "trout_supper")
		cooking.call("learn", "honey_tea")
		# D1: no craftable heal (flask only); cleanse tonic remains.
		crafting.call("learn", "craft_cleanse_tonic")


func open_service_screen(screen: String, vendor_id: String) -> bool:
	if service_screen == null or systems.is_empty():
		return false
	_sync_recipe_unlocks()
	var inv: RefCounted = systems["inventory"]
	var opened := false
	match screen:
		"vendor":
			opened = service_screen.open_vendor(vendor_id, inv)
		"cooking":
			opened = service_screen.open_cooking(systems["cooking"],
					inv, {"at_hearth": true,
					"in_combat": bool(_world_ctx()["in_combat"]),
					"shared": false})
		"crafting":
			var chapter := 1
			if save != null:
				chapter = int((save.get("state") as Dictionary).get(
						"chapter", 1))
			opened = service_screen.open_crafting(
					systems["crafting"], inv, chapter)
	if opened:
		_set_hud_context(&"dialogue") # combat input gated like talk
		_dispatch_audio(&"ui_tap")
		_refresh_audio_state() # interior_hearth while screen is open
	return opened


func _on_service_changed(_mode: String) -> void:
	_dispatch_audio(&"interact_confirm")
	_persist()


## S-12 sanctuary repair / skill-reset (doc00 §13 sanctuaries
## provide healing, repair, saving, skill management, skill-tree
## resets; doc03: sanctuary rest = full heal/repair, FREE respec
## at sanctuaries, crystal ranks permanent; doc01/doc02: resets
## only here). Honest limits (gate1a-cycle12): the 3D main path
## has no crystal-integrity pool (that pool lives in 2D elyra.gd)
## and no allocatable skill-point state to refund — skill_
## milestones ARE the crystal ranks and stay permanent. So repair
## applies the full-restore leg that exists (HP + ult debt +
## flask) and reports integrity_modelled=false; skill_reset is
## free, sanctuary-only, resets 0 allocations and preserves
## milestones verbatim. Neither is a silent no-op: every verdict
## is recorded in last_sanctuary_service_result. Shrines refuse
## (not in SANCTUARY_POS as a service node / not discovered).
func try_sanctuary_service(service: String,
		sanctuary_id: String = "") -> Dictionary:
	var fail := func(reason: String) -> Dictionary:
		last_sanctuary_service_result = {"ok": false,
			"service": service, "sanctuary_id": sanctuary_id,
			"reason": reason, "persisted": false}
		_dispatch_audio(&"ui_denied")
		return last_sanctuary_service_result
	if service not in ["repair", "skill_reset"]:
		return fail.call("unknown_service")
	if sanctuary_id == "" and save != null:
		sanctuary_id = String((save.get("state") as Dictionary).get(
			"sanctuary_id", ""))
	if sanctuary_id == "western_awakening":
		sanctuary_id = "western_shrine" # legacy anchor alias
	if not SANCTUARY_POS.has(sanctuary_id) \
			or sanctuary_id == "western_awakening":
		return fail.call("not_a_sanctuary")
	if not _sanctuary_discovered(sanctuary_id):
		return fail.call("not_discovered")
	if bool(_world_ctx()["in_combat"]):
		return fail.call("in_combat")
	if service == "repair":
		var recovery: RefCounted = systems.get("recovery")
		if recovery == null:
			return fail.call("recovery_missing")
		var healed: Dictionary = recovery.call("heal",
			"sanctuary_rest", player.hp,
			Combat3DPlayerProto.MAX_HP, {"at_sanctuary": true})
		if not bool(healed.get("ok", false)):
			return fail.call(String(healed.get("reason", "refused")))
		player.hp = float(healed.get("new_hp", player.hp))
		_refresh_flask_hud()
		last_sanctuary_service_result = {"ok": true,
			"service": service, "sanctuary_id": sanctuary_id,
			"reason": "", "hp": player.hp,
			"flask_charges": int(healed.get("charges_left", -1)),
			"integrity_modelled": false,
			"crystal_integrity": null}
		_dispatch_audio(&"sanctuary_repair_confirm")
	else: # skill_reset: free respec, crystal ranks permanent
		var milestones: Dictionary = {}
		if save != null:
			milestones = ((save.get("state") as Dictionary).get(
				"skill_milestones", {}) as Dictionary).duplicate()
		last_sanctuary_service_result = {"ok": true,
			"service": service, "sanctuary_id": sanctuary_id,
			"reason": "", "cost": 0, "allocations_reset": 0,
			"allocation_system": "none_yet",
			"skill_milestones_preserved": milestones}
		_dispatch_audio(&"interact_confirm")
	# Autosave leg (S-10); never the manual slot file. The write
	# result is part of the verdict: a failed/disabled persist must
	# never be reported to the player as "Autosaved" (G5 honesty).
	last_sanctuary_service_result["persisted"] = _persist()
	return last_sanctuary_service_result


## Paid services: pay first (closed table), then apply the effect
## through recovery; a refused payment changes nothing.
func _on_service_requested(vendor_id: String, service: String) -> void:
	# S-12: sanctuary services are free and never vendor-paid;
	# vendor_id carries the sanctuary id from the sanctuary screen.
	if service in ["repair", "skill_reset"]:
		var verdict := try_sanctuary_service(service, vendor_id)
		# S-10 in the verdict text: services autosave only; the
		# manual save from resting here is untouched. Claim the
		# autosave only when the write actually landed (G5).
		var saved_note := "(Autosaved.)" \
			if bool(verdict.get("persisted", false)) \
			else "(Autosave failed — not saved.)"
		var text := "Repaired. Shards whole again. " + saved_note \
			if service == "repair" \
			else "Skills reset. Crystal ranks remain. " + saved_note
		service_screen.report_service(verdict, text)
		return
	var inv: RefCounted = systems.get("inventory")
	var recovery: RefCounted = systems.get("recovery")
	if inv == null or recovery == null:
		return
	var paid: Dictionary = inv.call("pay_service", vendor_id, service)
	if not bool(paid.get("ok", false)):
		last_service_result = paid
		_dispatch_audio(&"repair_denied"
				if service == "repair_town_object" else &"ui_denied")
		service_screen.report_service(paid, "")
		return
	var text := ServiceScreen.pretty(service) + " done."
	match service:
		"rest", "meal":
			var healed: Dictionary = recovery.call("heal", "meal_rest",
					player.hp, Combat3DPlayerProto.MAX_HP,
					{"at_hearth": true})
			player.hp = float(healed.get("new_hp", player.hp))
			inv.call("restock")
			_refresh_flask_hud() # meal/cooking rest refills flask
			text = "Rested and fed. Wares restocked."
		"heal", "cleanse":
			var healed2: Dictionary = recovery.call("heal",
					"healer_service", player.hp,
					Combat3DPlayerProto.MAX_HP, {"at_hearth": true})
			player.hp = float(healed2.get("new_hp", player.hp))
			text = "Maren's care: wounds eased."
		"repair_town_object":
			text = "Repaired. Briarford stands a little straighter."
	# Persist BEFORE reporting (paid economy leg, G5 honesty like
	# the sanctuary services above): coin spent + effect applied
	# must land together, or the verdict/text must say not saved --
	# otherwise a reload silently refunds the payment while the
	# player was told the service was simply "done".
	var persisted := _persist()
	last_service_result = {"ok": true, "service": service,
			"spent": int(paid.get("spent", 0)),
			"persisted": persisted}
	if persist_enabled:
		text += " (Autosaved.)" if persisted \
			else " (Autosave failed — not saved.)"
	match service:
		"cleanse":
			_dispatch_audio(&"sanctuary_cleanse")
		"repair_town_object":
			# Generic repair completion, not the sanctuary-specific
			# confirm cue (cycle20; REGISTRY triggers are distinct).
			# repair_start stays silent: no timed repair flow exists
			# to start, and stacking start+complete would double-play.
			_dispatch_audio(&"repair_complete")
		_:
			_dispatch_audio(&"interact_confirm")
	service_screen.report_service(last_service_result, text)


# ------------------------------------------------------------- HUD lane
func _on_journal_requested() -> void:
	if _hud_ready() and mobile_hud.has_method("open_journal"):
		pass # pause-menu path already opens; HUD tap emits only (auto_open off)


func _on_map_requested() -> void:
	pass # pause-menu path opens the screen; data via _screen_data provider


func _on_objectives_requested() -> void:
	pass


func _on_objective_track(objective_id: String) -> void:
	if save != null:
		var deltas: Dictionary = (save.get("state") as Dictionary) \
				.get("world_deltas", {})
		deltas["tracked_objective"] = {"id": objective_id}
		(save.get("state") as Dictionary)["world_deltas"] = deltas
		_persist()
	_refresh_objective()


func _on_fast_travel(place_id: String) -> void:
	if world_systems == null or save == null:
		return
	var from_id := String((save.get("state") as Dictionary) \
			.get("sanctuary_id", ""))
	if from_id == "western_awakening":
		from_id = "western_shrine"
	# G5 (doc06): sanctuary-to-sanctuary, free, NEVER in combat or
	# a boss room. The map button is not the guard — this is: an
	# aggroed boss counts as both, any aggroed enemy as combat.
	var aggro := _aggro_state()
	var ctx := {"in_combat": bool(_world_ctx()["in_combat"])
			or bool(aggro["any"]),
			"boss_room": bool(aggro["boss"])}
	var verdict: Dictionary = world_systems.call(
			"fast_travel", from_id, place_id, ctx)
	if not bool(verdict.get("ok", false)):
		last_fast_travel_refusal = {"from_id": from_id,
				"to_id": place_id,
				"reason": String(verdict.get("reason", ""))}
		_dispatch_audio(&"ui_denied")
		return
	last_fast_travel_refusal = {}
	if SANCTUARY_POS.has(place_id):
		player.global_position = SANCTUARY_POS[place_id] + Vector3.UP
		_rig.global_position = player.global_position
		_dispatch_audio(&"sanctuary_resonance")
		_combat_hold_left = 0.0
		_release_hd2d_streamed() # region change via fast travel
		_persist()
		_refresh_audio_state()


func _screen_data() -> Dictionary:
	var state: Dictionary = save.get("state") if save != null else {}
	var discovered: Array = state.get("discovered_sanctuaries", [])
	var travel_blocked := bool(_world_ctx()["in_combat"]) \
			or bool(_aggro_state()["any"])
	var places: Array = []
	for sid: String in ["western_shrine", "briarford"]:
		var pos: Vector3 = SANCTUARY_POS[sid]
		places.append({"id": sid, "name": sid.replace("_", " ").capitalize(),
				"pos": Vector2(clampf((pos.x + 30.0) / 70.0, 0.0, 1.0),
					clampf((pos.z + 25.0) / 55.0, 0.0, 1.0)),
				"discovered": discovered.has(sid)
					or sid == String(state.get("sanctuary_id", "")),
				"sanctuary": true,
				"current": sid == String(state.get("sanctuary_id", "")),
				"travel_blocked": travel_blocked})
	var objectives: Array = []
	if quest != null and save != null:
		for oid: Variant in quest.call("displayed_objectives", state):
			var entry := {"id": String(oid),
					"title": OBJECTIVE_TEXT.get(String(oid), String(oid)),
					"tracked": true, "done": false}
			if String(oid).begins_with("obj_sq_west_second_bowl_"):
				entry["quest_id"] = "sq_west_second_bowl"
				entry["abandonable"] = true
			objectives.append(entry)
	var journal: Dictionary = {}
	if dialogue != null and dialogue.has_method("side_quest_data"):
		journal = JournalCodex.entries(state,
				dialogue.call("side_quest_data"))
	return {"places": places, "objectives": objectives, "journal": journal,
			"player_pos": Vector2(
				clampf((player.global_position.x + 30.0) / 70.0, 0.0, 1.0),
				clampf((player.global_position.z + 25.0) / 55.0, 0.0, 1.0)),
			"marker_mode": marker_mode}


# ---------------------------------------------------- dialogue / quest
func _on_dialogue_started(sequence_id: String) -> void:
	_audio_dialogue_id = sequence_id
	if npc_staging != null: # cycle9: bodies hold while talked to
		npc_staging.set_talk_freeze("all", true)
	if sequence_id.ends_with("_close"):
		_close_hold_left = CLOSE_HOLD_S
	if audio != null and audio.has_method("set_dialogue_ducked"):
		audio.call("set_dialogue_ducked", true)
	_set_hud_context(&"dialogue")
	_refresh_audio_state()


func _on_dialogue_line_shown(_line_id: String, speaker: String) -> void:
	_dispatch_audio(&"dialogue_advance")
	if _npc_sprites != null:
		_npc_sprites.set_talking(speaker)


func _on_dialogue_finished(sequence_id: String, skipped: bool) -> void:
	if _npc_sprites != null:
		_npc_sprites.set_talking("")
	if npc_staging != null: # cycle9: ambient loops resume
		npc_staging.set_talk_freeze("all", false)
	if _audio_dialogue_id == sequence_id:
		_audio_dialogue_id = ""
	if sequence_id.ends_with("_close"):
		_close_hold_left = CLOSE_HOLD_S
	if audio != null and audio.has_method("set_dialogue_ducked"):
		audio.call("set_dialogue_ducked", false)
	if quest != null and save != null \
			and quest.has_method("on_dialogue_finished"):
		last_dialogue_result = quest.call("on_dialogue_finished",
				save.get("state"), sequence_id, skipped)
		# retry (meal skipped before first viewing): do not persist
		# seen; the Alba interact re-offers the meal.
		if bool(last_dialogue_result.get("ok", false)):
			_sync_story_unlocks() # resonance / chapter-close beats
			_persist()
	# Seen list may have grown (or not, on meal retry): re-feed
	# the skip guard from the authoritative save either way.
	_sync_dialogue_seen()
	if sequence_id == "sq_second_bowl_offer" and skipped:
		_alba_reoffer_shown = false # skip-as-defer re-offers afresh
	_set_hud_context(&"town")
	_refresh_objective()
	# Staging chain (cast/world lane places the bodies): found follows
	# the first fight, naming follows resonance, boss stages at naming.
	if bool(last_dialogue_result.get("ok", false)):
		match sequence_id:
			"ch1_first_fight":
				try_story_trigger("ch1_found")
			"ch1_sanctuary":
				try_story_trigger("ch1_naming")
			"ch1_naming":
				if _dummy != null:
					_dummy.position = COMBAT_POCKET_FALLBACK
					_dummy.configure("boss")
	_refresh_audio_state() # after any chained sequence re-ducked


func _on_choice_made(_choice_id: String, _option_id: String,
		sets: Dictionary) -> void:
	if quest != null and save != null \
			and quest.has_method("apply_choice_sets"):
		last_choice_result = quest.call("apply_choice_sets",
				save.get("state"), sets)
		if bool(last_choice_result.get("ok", false)):
			_dispatch_audio(&"ui_choice")
			_sync_story_unlocks()
			_persist()
			_alba_reoffer_shown = false # accept/defer restarts talk
	_refresh_objective()


func _flag(flag_name: String) -> bool:
	if save == null:
		return false
	var flags: Dictionary = (save.get("state") as Dictionary).get(
			"quest_flags", {})
	return bool(flags.get(flag_name, false))


## Trigger-registry gate (requires/forbids) for a main-chain sequence.
func _registry_gate_open(sequence_id: String) -> bool:
	if quest == null or not quest.has_method("trigger_rules"):
		return false
	var rules: Dictionary = quest.call("trigger_rules")
	if not rules.has(sequence_id):
		return false
	var rule: Dictionary = rules[sequence_id]
	for required in rule.get("requires_flags", []):
		if not _flag(str(required)):
			return false
	for forbidden in rule.get("forbids_flags", []):
		if _flag(str(forbidden)):
			return false
	return true


func _start_sequence(sequence_id: String) -> bool:
	return dialogue != null and dialogue.has_method("start_sequence") \
			and bool(dialogue.call("start_sequence", sequence_id))


## Alba-door interact: first meal, then Second Bowl offer / pot /
## progress / complete, each through its own gate. Returns a result
## id so tests (and future UI) can see exactly what fired.
func try_alba_interact() -> String:
	if dialogue == null or save == null or quest == null:
		return "systems_missing"
	if dialogue.has_method("is_active") \
			and bool(dialogue.call("is_active")):
		return "dialogue_busy"
	var state: Dictionary = save.get("state")
	# 1. First meal at Alba's table (opens the West + Second Bowl).
	if _registry_gate_open("ch1_briarford"):
		return "ch1_briarford" if _start_sequence("ch1_briarford") \
				else "start_failed"
	var quest_state: Dictionary = quest.call("quest", state)
	var qstate := String(quest_state.get("state", ""))
	# 2. Deferred offer: the authored reoffer line plays on the
	# first talk back ("offered, talk again"); the next talk
	# re-runs the full offer so accept/defer stays reachable.
	# (can_offer is also true while offered, so this must precede
	# the offer gate or the reoffer line is unreachable.)
	if qstate == "offered" and not _alba_reoffer_shown:
		var reoffer := String(quest.call("select_progress_line", state))
		if reoffer != "" and dialogue.has_method("start_line") \
				and bool(dialogue.call("start_line", reoffer)):
			_alba_reoffer_shown = true
			return "reoffer_line"
	# 3. Second Bowl offer, gated by can_start_sequence.
	var offer_gate: Dictionary = quest.call(
			"can_start_sequence", state, "sq_second_bowl_offer")
	if bool(offer_gate.get("ok", false)):
		return "sq_second_bowl_offer" \
				if _start_sequence("sq_second_bowl_offer") \
				else "start_failed"
	if qstate == "active":
		# 4. Complete scene once the cart is home.
		var complete_gate: Dictionary = quest.call(
				"can_start_sequence", state, "sq_second_bowl_complete")
		if bool(complete_gate.get("ok", false)):
			return "sq_second_bowl_complete" \
					if _start_sequence("sq_second_bowl_complete") \
					else "start_failed"
		# 5. Take the pot from Alba's kitchen.
		if String(quest_state.get("pot", "")) == "kitchen":
			var took: Dictionary = quest.call("take_pot", state)
			if bool(took.get("ok", false)):
				_persist()
				_refresh_objective()
				return "take_pot"
		# 6. Otherwise Alba's progress line for the current beat.
		var line_id := String(quest.call("select_progress_line", state))
		if line_id != "" and dialogue.has_method("start_line") \
				and bool(dialogue.call("start_line", line_id)):
			return "progress_line"
		return "no_progress_line"
	if qstate == "complete":
		# Close only once Second Bowl is done, so Alba talk can never
		# retire it early (canon s31.3); advances chapter to 2.
		return try_story_trigger("ch1_close")
	if qstate == "abandoned":
		# 7. Abandoned: first talk plays the authored abandon
		# line for the delivery count; the next talk reaccepts
		# (quest gate re-checked inside reaccept) and plays the
		# matching reaccept line. Deliveries/cart persist.
		if not _alba_abandon_shown:
			var abandon_line := String(quest.call(
					"select_abandon_line", state))
			if abandon_line != "" and dialogue.has_method("start_line") \
					and bool(dialogue.call("start_line", abandon_line)):
				_alba_abandon_shown = true
				return "abandon_line"
			return "gate_closed"
		var reaccepted: Dictionary = quest.call("reaccept", state)
		if not bool(reaccepted.get("ok", false)):
			return "blocked:" + String(reaccepted.get("reason", "refused"))
		_alba_abandon_shown = false
		_persist()
		_refresh_objective()
		var reaccept_line := String(reaccepted.get("line_id", ""))
		if reaccept_line != "" and dialogue.has_method("start_line") \
				and bool(dialogue.call("start_line", reaccept_line)):
			return "reaccept_line"
		return "reaccepted"
	return "gate_closed"


## Start a gated story sequence (main chain or Second Bowl scene).
## Returns the sequence id, or "gate_closed"/"dialogue_busy" etc.
func try_story_trigger(sequence_id: String) -> String:
	if dialogue == null or save == null or quest == null:
		return "systems_missing"
	if dialogue.has_method("is_active") \
			and bool(dialogue.call("is_active")):
		return "dialogue_busy"
	var state: Dictionary = save.get("state")
	var gate: Dictionary = quest.call("can_start_main_sequence",
			state, sequence_id) if sequence_id.begins_with("ch1_") \
		else quest.call("can_start_sequence", state, sequence_id)
	if not bool(gate.get("ok", false)):
		return "gate_closed:" + String(gate.get("reason", ""))
	return sequence_id if _start_sequence(sequence_id) \
		else "start_failed"


## Delivery/cart staging-point interact; "" when not near one whose
## gate is open (caller falls through to world interactables).
func try_story_point_interact() -> String:
	for sequence_id: String in STORY_POINTS:
		var flat := player.global_position \
			- (STORY_POINTS[sequence_id] as Vector3)
		flat.y = 0.0
		if flat.length() <= STORY_POINT_RANGE:
			var result := try_story_trigger(sequence_id)
			if result == sequence_id:
				return result
	return ""


## Story-point verb when near one whose gate is open, else "".
func _story_point_verb() -> String:
	if save == null or quest == null:
		return ""
	for sequence_id: String in STORY_POINTS:
		if _flat_dist(player.global_position,
				STORY_POINTS[sequence_id]) <= STORY_POINT_RANGE \
				and bool(quest.call("can_start_sequence",
					save.get("state"), sequence_id).get("ok", false)):
			return "PUSH" if sequence_id.ends_with("_cart") else "TALK"
	return ""


func _near_alba() -> bool:
	var flat := player.global_position - _alba_door
	flat.y = 0.0
	return flat.length() <= ALBA_INTERACT_RANGE


func _on_interact_requested() -> void:
	if _near_alba():
		try_alba_interact()
	elif try_authored_interact() != "":
		pass # authored beat fired or honestly blocked
	elif try_chapter_interact() != "":
		pass # Ch3-12 talk/collect/deliver beat
	elif try_story_point_interact() == "":
		try_world_interact()


# ------------------------------------------------------------ combat
func _on_touch_action(action: StringName) -> void:
	if action == &"flask":
		try_use_flask()
		return
	_sync_story_unlocks()
	# Touch buttons feed the same 200 ms buffer as keyboard input.
	# Story-locked skill/ultimate presses never enter the buffer
	# (the cluster also shows them locked and denies with a cue);
	# the consume site in _physics_process re-checks for keyboard.
	var skill_actions: Array[StringName] = [&"skill_dawnbrand",
			&"skill_2", &"skill_3"]
	if action in skill_actions \
			and not _can_use_skill_slot(skill_actions.find(action)):
		_dispatch_audio(&"ui_denied")
		return
	if action == &"ultimate" and not _can_use_ultimate():
		_dispatch_audio(&"ui_denied")
		return
	if action in [&"attack", &"dash", &"skill_dawnbrand", &"skill_2",
			&"skill_3", &"ultimate"]:
		player.buffer.push(action, Time.get_ticks_msec())


func _on_form_swap() -> bool:
	_sync_story_unlocks()
	# Story-gated cycle: swap only to the next UNLOCKED form
	# (Ch.1 Dual-only = no-op, Ch.2 Dual<->Sword skipping the
	# locked Scythe, Ch.4+ full cycle). form_changed dispatch
	# plays transform VFX/audio and rebinds the HUD form row.
	var next := _next_unlocked_form_id()
	if next == "":
		_dispatch_audio(&"ui_denied")
		_sync_hud_combat() # HUD next-form stays truthful (none)
		return false
	return player.set_form(FORM_IDS.find(next))


func _cancel_telegraph(entry: Dictionary = {}) -> void:
	var entries: Array = [entry] if not entry.is_empty() \
			else region_enemies
	for e: Dictionary in entries:
		e["telegraph_left"] = 0.0
		var marker: Node = e.get("marker")
		if marker != null and is_instance_valid(marker) \
				and marker.has_method("cancel"):
			marker.call("cancel")
		e["marker"] = null
		e["strike"] = {}
	_telegraph_left = 0.0
	_telegraph_marker = null


## Telegraph tokens in use (bruiser/boss major = 2, others = 1;
## arena parity). Recomputed, never cached across a tick: a strike
## resolving or a windup starting mid-loop changes the budget the
## next enemy sees, so same-tick starts cannot overshoot the cap.
func _telegraph_tokens_used() -> int:
	var tokens := 0
	for entry: Dictionary in region_enemies:
		if float(entry.get("telegraph_left", 0.0)) > 0.0:
			var enemy: Combat3DRemnantDummy = entry.get("node")
			tokens += int(enemy.attack_params()["token_cost"]) \
					if enemy != null else 1
	return tokens


## Authored-enemy telegraph cycle in main (arena owns its own multi
## budget; canon: <=6 aggro, <=3 telegraph tokens, floor 0.45 s,
## marker = exact damage area). Dummy tick runs without a target:
## its chase clamps to the arena +/-11 m box, which would teleport
## region enemies; main moves them toward the player instead.
func _tick_enemy(delta: float) -> void:
	_update_aggro_leash(delta)
	_telegraph_grant_left = maxf(_telegraph_grant_left - delta, 0.0)
	for entry: Dictionary in region_enemies:
		var was_winding := float(entry["telegraph_left"]) > 0.0
		_tick_one_enemy(entry, delta, _telegraph_tokens_used())
		if float(entry["telegraph_left"]) > 0.0 and not was_winding:
			# Grants answer sequentially (17 §8.1, arena parity):
			# next windup waits GRANT_SPACING, impacts never stack.
			_telegraph_grant_left = Combat3DArena.GRANT_SPACING
	# Mirror primary state for legacy readers/tests.
	for entry: Dictionary in region_enemies:
		if entry["node"] == _dummy:
			_telegraph_left = float(entry["telegraph_left"])
			_telegraph_marker = entry["marker"]
			_enemy_cooldown = float(entry["cooldown"])


## Authored aggro/leash (103): aggro inside the spawn's authored
## radius, nearest first, capped at MAX_AGGRO; stays aggroed until
## player or enemy leaves the leash radius, then breaks off,
## cancels any telegraph, walks home and resets (full HP/phase).
func _update_aggro_leash(delta: float) -> void:
	var candidates: Array = [] # [dist, entry]
	for entry: Dictionary in region_enemies:
		var enemy: Combat3DRemnantDummy = entry["node"]
		if enemy == null or not enemy.alive or player.hp <= 0.0:
			entry["aggroed"] = false
			continue
		var dist := _flat_dist(enemy.global_position,
				player.global_position)
		var home_dist := _flat_dist(enemy.global_position,
				entry["home"])
		var leash := float(entry["leash_radius"])
		if dist <= float(entry["aggro_radius"]) or (
				bool(entry["aggroed"]) and dist <= leash
				and home_dist <= leash):
			candidates.append([dist, entry])
	candidates.sort_custom(func(a: Array, b: Array) -> bool:
		return float(a[0]) < float(b[0]))
	var allowed := {}
	for c: Array in candidates.slice(0, RegionAuthoring.MAX_AGGRO):
		allowed[(c[1] as Dictionary)["id"]] = true
	for entry: Dictionary in region_enemies:
		var enemy: Combat3DRemnantDummy = entry["node"]
		if enemy == null or not enemy.alive:
			continue
		var was := bool(entry["aggroed"])
		entry["aggroed"] = allowed.has(entry["id"])
		if not was and bool(entry["aggroed"]):
			if enemy.is_boss:
				if not bool(entry.get("boss_rise_done", false)):
					entry["boss_rise_done"] = true
					_dispatch_boss_audio(&"rise")
			else:
				_dispatch_enemy_audio(enemy, &"alert")
		if was and not bool(entry["aggroed"]):
			_cancel_telegraph(entry) # leash break interrupts windup
			entry["returning"] = true
		if bool(entry["aggroed"]):
			entry["returning"] = false
		elif bool(entry["returning"]):
			_tick_leash_return(entry, delta)


func _tick_leash_return(entry: Dictionary, delta: float) -> void:
	var enemy: Combat3DRemnantDummy = entry["node"]
	var home: Vector3 = entry["home"]
	var to_home := home - enemy.global_position
	to_home.y = 0.0
	if to_home.length() <= 0.4:
		enemy.global_position = home
		enemy.revive() # reset HP/poise/phase at the authored post
		entry["boss_rise_done"] = false
		entry["returning"] = false
		entry["cooldown"] = 0.0
		return
	var speed := float(Combat3DRemnantDummy.ARCHETYPES[
			enemy.archetype]["speed"]) * 1.4
	enemy.global_position += to_home.normalized() * speed * delta
	enemy.rotation.y = atan2(-to_home.x, -to_home.z)


static func _flat_dist(a: Vector3, b: Vector3) -> float:
	return Vector2(a.x - b.x, a.z - b.z).length()


## Exact hit test for a windup snapshot: lane = rectangle along dir
## from -0.2r to +1.8r, half-width 0.45r (arena/telegraph_decal
## geometry); circle = radius around the snapshot origin. Matches
## the drawn TelegraphMarker3D LINE/CIRCLE extent point for point.
static func _strike_contains(strike: Dictionary,
		point: Vector3) -> bool:
	var origin: Vector3 = strike.get("origin", Vector3.ZERO)
	var rel := point - origin
	rel.y = 0.0
	var radius := float(strike.get("radius", 0.0))
	if String(strike.get("shape", "circle")) == "ring":
		# Q-9 Signature annulus: safe centre inside inner_ratio.
		var d := rel.length()
		return d >= radius * float(strike.get("inner_ratio", 0.55)) \
				and d <= radius
	if String(strike.get("shape", "circle")) == "lane":
		var dir: Vector3 = strike.get("dir", Vector3(0, 0, -1))
		dir.y = 0.0
		dir = dir.normalized() if dir.length() > 0.01 \
				else Vector3(0, 0, -1)
		var along := rel.dot(dir)
		var side := rel.dot(Vector3(-dir.z, 0, dir.x))
		return along >= -0.2 * radius and along <= 1.8 * radius \
				and absf(side) <= 0.45 * radius
	return rel.length() <= radius


func _tick_one_enemy(entry: Dictionary, delta: float,
		active_tokens: int) -> void:
	var enemy: Combat3DRemnantDummy = entry["node"]
	if enemy == null or not enemy.alive:
		return
	enemy.tick(delta) # status/DoT/recovery timers, no arena clamp
	if float(entry["telegraph_left"]) > 0.0:
		if enemy.state != Combat3DRemnantDummy.State.WINDUP:
			_cancel_telegraph(entry) # poise break interrupts
			entry["cooldown"] = float(enemy.attack_params()["cooldown"])
			return
		entry["telegraph_left"] = float(entry["telegraph_left"]) - delta
		var marker: Node = entry["marker"]
		var strike: Dictionary = entry.get("strike", {})
		if marker != null and marker.has_method("set_progress"):
			# Snapshot total: a boss phase swap mid-windup must not
			# rescale the drawn fill (swap cancels via state anyway).
			var total := float(strike.get("telegraph",
					enemy.attack_params()["telegraph"]))
			marker.call("set_progress", 1.0 - clampf(
					float(entry["telegraph_left"]) / total, 0.0, 1.0))
		if float(entry["telegraph_left"]) <= 0.0:
			enemy.begin_active()
			var strike_shape := String(
					(entry.get("strike", {}) as Dictionary)
					.get("shape", "circle"))
			var strike_signature := bool(
					(entry.get("strike", {}) as Dictionary)
					.get("signature", false))
			if enemy.is_boss:
				# Q-9 Signature strike has its own cue (cycle16),
				# never the ordinary slam impact.
				if strike_signature:
					_dispatch_boss_audio(&"signature_strike")
				elif strike_shape == "lane":
					_dispatch_boss_audio(&"sweep")
				else:
					_dispatch_boss_audio(&"slam")
			else:
				_dispatch_enemy_audio(enemy, &"attack")
			# Strike = the shape drawn at windup start (snapshot),
			# never re-read attack_params(): phase/archetype swaps
			# after the marker spawned cannot move the hit area.
			var params: Dictionary = strike.duplicate()
			if params.is_empty(): # legacy entry, no snapshot taken
				params = enemy.attack_params()
				params["origin"] = enemy.global_position
				params["dir"] = Vector3(0, 0, -1)
			if marker != null and marker.has_method("strike"):
				marker.call("strike")
			entry["marker"] = null
			entry["strike"] = {}
			if _strike_contains(params, player.global_position) \
					and player.hp > 0.0:
				_last_death_cause = "corrupted_remnant"
				var damage := float(params["damage"])
				if player.take_damage(damage):
					_vibrate(80 if damage >= HEAVY_HURT_DAMAGE else 40)
					_dispatch_audio(&"elyra_heavy_hurt"
						if damage >= HEAVY_HURT_DAMAGE
						else &"elyra_hurt")
			enemy.begin_recovery(float(params.get("recovery", 0.8)))
			entry["cooldown"] = float(params["cooldown"])
		return
	entry["cooldown"] = maxf(float(entry["cooldown"]) - delta, 0.0)
	var to_player := player.global_position - enemy.global_position
	to_player.y = 0.0
	var dist := to_player.length()
	var params2 := enemy.attack_params()
	var arch: Dictionary = Combat3DRemnantDummy.ARCHETYPES[
			enemy.archetype]
	if not bool(entry.get("aggroed", false)) or player.hp <= 0.0:
		return # idle: outside authored aggro / over cap / leashed
	# F2 (qc-cast8-01): face the player whenever aggroed and
	# able to wind up, not only while closing -- a stationary
	# in-range enemy (cooldown/token/range wait) must track a
	# circling player so the sprite sector agrees with the
	# telegraph snapshot taken at grant below. can_windup()
	# excludes WINDUP/ACTIVE/RECOVERY/STAGGERED, so facing and
	# sector freeze on the snapshot through the strike; the
	# snapshot dir/origin themselves are untouched.
	if enemy.can_windup():
		enemy.face_toward(to_player)
	if dist > float(arch["preferred"]) and enemy.can_windup():
		enemy.global_position += to_player / dist \
				* float(arch["speed"]) * delta
	elif float(entry["cooldown"]) <= 0.0 and enemy.can_windup() \
			and dist <= float(params2["range"]) \
			and _telegraph_grant_left <= 0.0 \
			and active_tokens + int(params2["token_cost"]) \
				<= RegionAuthoring.MAX_TELEGRAPHS:
		enemy.begin_windup()
		# Floor is law at the grant site too, not only in archetype
		# data: no future data edit can shorten a windup under 0.45 s.
		entry["telegraph_left"] = maxf(0.45, float(params2["telegraph"]))
		# Boss P2 lane = sweep telegraph; P1/P3 circle = slam;
		# Q-9 Signature ring = its own 1.05 s telegraph cue
		# (cycle16, unique sound). No pool shape exists in
		# attack_params, so telegraph_pool stays silent rather
		# than faking a pool attack.
		if enemy.is_boss:
			if bool(params2.get("signature", false)):
				_dispatch_boss_audio(&"telegraph_signature")
			elif String(params2["shape"]) == "lane":
				_dispatch_boss_audio(&"telegraph_sweep")
			else:
				_dispatch_boss_audio(&"telegraph_slam")
		else:
			_dispatch_enemy_audio(enemy, &"telegraph")
		# Lane shape on the main path (rusher, boss P2): arena lane
		# geometry is radius=half-length, half-width=0.45r, centre
		# enemy+dir*0.8r (telegraph_decal/arena). TelegraphMarker3D
		# LINE is origin-at-start, +X forward, length=radius arg,
		# full width arg -- so origin=enemy-dir*0.2r, length=2r,
		# width=0.9r draws exactly the arena lane. Circle unchanged.
		var dir := to_player.normalized() if dist > 0.01 \
				else Vector3(0, 0, -1)
		var radius2 := float(params2["radius"])
		var is_lane := String(params2["shape"]) == "lane"
		entry["strike"] = {"shape": String(params2["shape"]),
				"radius": radius2, "damage": float(params2["damage"]),
				"cooldown": float(params2["cooldown"]),
				"telegraph": maxf(0.45, float(params2["telegraph"])),
				"recovery": float(params2.get("recovery", 0.8)),
				"signature": bool(params2.get("signature", false)),
				"inner_ratio": float(params2.get("inner_ratio", 0.0)),
				"origin": enemy.global_position, "dir": dir}
		if vfx != null:
			if String(params2["shape"]) == "ring":
				# Q-9 Signature: annulus marker on the boss, white
				# rim; drawn extent == _strike_contains annulus.
				entry["marker"] = vfx.call("spawn_telegraph",
						Vector3(enemy.global_position.x, 0.03,
								enemy.global_position.z),
						TelegraphMarker3D.Shape.RING, radius2, 0.0, 1.0,
						70.0, float(params2.get("inner_ratio", 0.55)),
						false, true)
			elif is_lane:
				var start := enemy.global_position - dir * radius2 * 0.2
				entry["marker"] = vfx.call("spawn_telegraph",
						Vector3(start.x, 0.03, start.z),
						TelegraphMarker3D.Shape.LINE, radius2 * 2.0,
						atan2(-dir.z, dir.x), radius2 * 0.9)
			else:
				entry["marker"] = vfx.call("spawn_telegraph",
						Vector3(enemy.global_position.x, 0.03,
						enemy.global_position.z),
						TelegraphMarker3D.Shape.CIRCLE, radius2)


func _pot_carried() -> bool:
	if quest == null or save == null:
		return false
	var quest_state: Dictionary = quest.call("quest", save.get("state"))
	return String(quest_state.get("state", "")) == "active" \
			and String(quest_state.get("pot", "")) == "carried"


## Cycle8 fix: candidates are ALL alive authored enemies near the
## player (was ford dummy only, so Ch1 orchard/shrine + every Ch2
## enemy was unhittable). Soft-target/AoE in player_proto picks.
func _attack_candidates() -> Array:
	var out: Array = []
	for i in region_enemies.size():
		var enemy: Combat3DRemnantDummy = region_enemies[i]["node"]
		if enemy == null or not enemy.alive:
			continue
		if enemy.global_position.distance_to(
				player.global_position) > 14.0:
			continue
		out.append({"id": i, "pos": enemy.global_position,
				"hp_frac": enemy.hp_frac(), "alive": enemy.alive,
				"telegraphing": enemy.telegraphing, "node": enemy})
	return out


func _input_vector() -> Vector2:
	var vec := Input.get_vector(
			"move_left", "move_right", "move_up", "move_down")
	if mobile_hud != null:
		var joy: Vector2 = mobile_hud.get("joystick_vector")
		if joy.length() > vec.length():
			vec = joy
	return vec.limit_length(1.0)


func _physics_process(delta: float) -> void:
	if boot_front_end and not game_started and is_inside_tree():
		return # title up: world composed, gameplay not started
	player.tick(delta) # dash/attack/i-frame timers + shard assembly
	_tick_flask(delta) # D1 drink heal-over-time + lock countdown
	_tick_enemy(delta)
	_tick_world(delta)
	_tick_audio_state(delta) # refreshes combat hold residency reads
	_tick_autosave_deferred() # G5: flush combat-deferred autosave
	_tick_hd2d_residency()
	if _dummy != null and _dummy.alive and player.global_position \
			.distance_to(_dummy.global_position) < 9.0:
		try_story_trigger("ch1_boss_intro") \
			if _flag("flag_elyra_named") \
			else try_story_trigger("ch1_first_fight")
	var talking := (dialogue != null
			and dialogue.has_method("is_active")
			and bool(dialogue.call("is_active"))) \
			or (service_screen != null and service_screen.is_open())
	# D1 drink lock: movement + attacks gated for the lock window
	# (heal keeps ticking after it, until done or interrupted).
	var flask_locked := _flask_locked()
	var vec := Vector2.ZERO if talking or flask_locked \
			else _input_vector()
	var move := SCREEN_RIGHT * vec.x + SCREEN_UP * -vec.y

	# Keyboard flask rides _unhandled_input (interact pattern);
	# polling here too would double-fire the drink.
	if flask_locked and not talking:
		# Drain buffered combat verbs so none fires the instant
		# the lock lifts (same rule as story-locked skills).
		var drain_now := Time.get_ticks_msec()
		for verb: StringName in [&"attack", &"dash",
				&"skill_dawnbrand", &"skill_2", &"skill_3",
				&"ultimate", &"form_switch"]:
			player.buffer.consume(verb, drain_now)
	if not talking and not flask_locked:
		var now := Time.get_ticks_msec()
		if InputMap.has_action("attack") \
				and Input.is_action_just_pressed("attack"):
			player.buffer.push(&"attack", now)
		if InputMap.has_action("dash") \
				and Input.is_action_just_pressed("dash"):
			player.buffer.push(&"dash", now)
		for action: StringName in [&"skill_dawnbrand", &"skill_2",
				&"skill_3", &"form_switch", &"ultimate"]:
			if InputMap.has_action(action) \
					and Input.is_action_just_pressed(action):
				player.buffer.push(action, now)
		if talking:
			player.buffer.clear() # no combat input through dialogue
		if player.buffer.has(&"skill_dawnbrand", now) \
				or player.buffer.has(&"skill_2", now) \
				or player.buffer.has(&"skill_3", now) \
				or player.buffer.has(&"ultimate", now):
			_sync_story_unlocks()
		if player.buffer.consume(&"form_switch", now):
			_on_form_swap() # story-gated inside
		if player.buffer.consume(&"ultimate", now):
			if _can_use_ultimate():
				player.try_ultimate()
			else: # drained: never fires late after an unlock
				_dispatch_audio(&"ui_denied")
		var skill_actions: Array[StringName] = [&"skill_dawnbrand",
				&"skill_2", &"skill_3"]
		for slot in 3:
			if not _can_use_skill_slot(slot):
				# Drain a locked press so it cannot fire late
				# if an unlock lands inside the buffer window.
				if player.buffer.consume(skill_actions[slot], now):
					_dispatch_audio(&"ui_denied")
			elif player.skill_cooldown_left(slot) <= 0.0 \
					and player.buffer.consume(skill_actions[slot], now):
				player.try_skill(slot, _attack_candidates())
		# Buffered dash: carrying Alba's pot disables dash (quest data).
		if player.buffer.consume(&"dash", now) and not _pot_carried():
			player.try_dash(move if move.length() > 0.05 else player.facing)
		# Buffered attack executes when cooldown allows; the soft
		# target is re-picked at execution (player.try_attack).
		if player.attack_cooldown_left <= 0.0 \
				and player.buffer.consume(&"attack", now):
			player.try_attack(_attack_candidates())

	var velocity := player.velocity
	if flask_locked:
		velocity.x = 0.0
		velocity.z = 0.0
	elif player.is_dashing():
		velocity.x = player.facing.x * Combat3DPlayerProto.DASH_SPEED
		velocity.z = player.facing.z * Combat3DPlayerProto.DASH_SPEED
	else:
		velocity.x = move.x * MOVE_SPEED * _ford_speed
		velocity.z = move.z * MOVE_SPEED * _ford_speed
	velocity.y = -2.0 if player.is_on_floor() \
			else velocity.y - GRAVITY * delta
	player.velocity = velocity
	var was_on_floor := _was_on_floor
	var fall_speed := velocity.y
	if is_inside_tree():
		player.move_and_slide() # no physics space off-tree (tests)
		# Landing/skid main edge-detect (audio row 18): real fall
		# only (step-down gravity baseline is -2), hard reversal
		# at speed on the floor. Registry cooldowns cap retrigger.
		if game_started and not was_on_floor \
				and player.is_on_floor() and fall_speed < -4.0:
			_dispatch_audio(&"landing")
		_was_on_floor = player.is_on_floor()
	if game_started and move.length() > 0.05 \
			and _prev_move_dir.length() > 0.05 \
			and move.normalized().dot(_prev_move_dir.normalized()) \
				< -0.7 and Vector2(velocity.x, velocity.z).length() > 3.0:
		_dispatch_audio(&"skid")
	_prev_move_dir = move
	_tick_surface(delta, move.length() > 0.05 and not talking)
	if move.length() > 0.05 and not player.is_dashing():
		player.facing = move.normalized()
		player.rotation.y = atan2(-player.facing.x, -player.facing.z)
	# Camera rig follows position only; pitch/yaw stay locked.
	_rig.global_position = _rig.global_position.lerp(
			player.global_position, 1.0 - exp(-8.0 * delta))
	# Contextual interact prompt: Alba's door, else the registry's
	# one current interactable (honest verb incl. blocked states).
	var authored := _authored_trigger()
	var story_verb := "" if talking else _story_point_verb()
	var show_interact := not talking and (_near_alba()
			or story_verb != ""
			or not authored.is_empty()
			or not current_interactable.is_empty())
	var label := "TALK" if _near_alba() else (
			story_verb if story_verb != "" else (
			String(authored["verb"]).to_upper()
			if not authored.is_empty() else String(
			current_interactable.get("verb", "USE")).to_upper()))
	if (show_interact != _interact_shown or label != _interact_label) \
			and _hud_ready() \
			and mobile_hud.has_method("set_interact_available"):
		_interact_shown = show_interact
		_interact_label = label
		mobile_hud.call("set_interact_available", show_interact, label)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("interact"):
		_on_interact_requested()
	elif InputMap.has_action("flask") \
			and event.is_action_pressed("flask"):
		try_use_flask()
