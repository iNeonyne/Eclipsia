class_name AudioWiring
extends Node
## Candidate audio wiring (NOT final; listening/mix verdict NOT RUN —
## Neonyne ear + phone speaker owed). FIX cycle D (audio audit
## 2026-12-27): normalized pack installed (loops -18 LUFS, TP <= -1,
## OGG q6, close stem repaired), .import loop=true, ALL 111 files in
## the cue map (68 previously unwired, telegraphs first), master
## Cycle16: +2 Q-9 Signature candidate cues (113 files / 94 cues):
## boss_telegraph_signature + boss_signature_strike (see registry).
## limiter ceiling -1 dB, bus/cue gains and tier-1 priority ducking
## per audit MANIFEST. Buses (Music/SFX/UI/Ambience), SFX pool,
## looping music/ambience channels with crossfade/stop, dialogue
## ducking. Looping is also forced at runtime on a duplicated stream
## (defence in depth; shared imported resource never mutated).
##
## Integrator hookup (this module is wired in main (candidate cues; listening NOT RUN)): add one
## AudioWiring node named "AudioManager" (it also joins the
## "audio_manager" group, which is how the HUD finds set_volume), then
## bind_dialogue(dialogue) and play_music/play_ambience per area.
## Text-only dialogue: no voices.

signal cue_missing(cue: String, path: String)
signal cue_played(cue: String)
signal volume_changed(bus: StringName, linear: float)

const STATUS := "candidate"
const LISTENING := "NOT RUN"
const AUDIO_ROOT := "res://assets/audio/"
const BUSES: Array[String] = ["Music", "SFX", "UI", "Ambience"]
const POOL_SIZE := 12 ## SFX one-shots (14 §5.4 combat sub-cap ~12).
const UI_POOL_SIZE := 4 ## Separate UI pool: UI taps never steal combat
## voices, and UI players run in pause (world SFX players do not).
const STACK_GUARD_MS := 40 ## 14 §5.4 identical-cue retrigger collapse.
const DUCK_DB := -8.0 ## Dialogue duck (music under text).
const PRIORITY_DUCK_DB := -5.0 ## Tier-1 duck (audit: -4..-6 dB).
const PRIORITY_DUCK_SECONDS := 0.7
const LIMITER_CEILING_DB := -1.0 ## Master limiter (audit: -1 dBTP).
## Audit bus gains: ambience files normalized to -18 LUFS, bus -5 dB
## gives effective -23 (5 LU under music) in every area.
const BUS_GAIN_DB := {"Music": 0.0, "SFX": 0.0, "UI": 0.0,
	"Ambience": -5.0}
## Per-cue gain on top of bus gain: combat stem is a layer (-6 dB
## relative, audit); hum/pool loops sit lower (-8 dB total).
const CUE_GAIN_DB := {"music_combat": -6.0,
	"amb_corruption_pool": -3.0, "amb_sanctuary_hum": -3.0}
## Cues that duck music: every telegraph (canon: damaging attacks are
## telegraphed in sound and must cut through), player hurt, boss slam.
## NOT death_transition: death ducking is owned by the registry's
## controller death profile (-10 dB Music held 1.2 s); listing it here
## too stacked -15 dB then stepped up mid-respawn (cycle 2 fix,
## pinned by AudioEventRegistry.validate()).
const PRIORITY_DUCK_CUES: Array[String] = [
	"player_hit", "player_heavy_hit", "boss_slam",
	"boss_signature_strike"]
const DEFAULT_FADE_SECONDS := 1.5
const SILENT_DB := -60.0

## cue -> clip path(s) relative to AUDIO_ROOT, subdir included
## (variants rotate). Every path must exist: validate() fails otherwise.
const CUES := {
	"ui_tap": ["sfx/sfx_ui_tap.wav"],
	"ui_confirm": ["sfx/sfx_ui_confirm.wav"],
	"ui_cancel": ["sfx/sfx_ui_cancel.wav"],
	"ui_denied": ["sfx/sfx_ui_denied.wav"],
	"ui_choice": ["sfx/sfx_ui_choice.wav"],
	"ui_skip": ["sfx/sfx_ui_skip.wav"],
	"dialogue_advance": ["sfx/sfx_dialogue_advance.wav"],
	"interact_prompt": ["sfx/sfx_interact_prompt.wav"],
	"interact_confirm": ["sfx/sfx_interact_confirm.wav"],
	"save_confirm": ["sfx/sfx_save_confirm.wav"],
	"dash": ["sfx/sfx_dash_1.wav", "sfx/sfx_dash_2.wav"],
	"blade_swing": ["sfx/sfx_blade_swing_1.wav", "sfx/sfx_blade_swing_2.wav",
		"sfx/sfx_blade_swing_3.wav", "sfx/sfx_blade_swing_4.wav"],
	"blade_hit": ["sfx/sfx_blade_hit_1.wav", "sfx/sfx_blade_hit_2.wav",
		"sfx/sfx_blade_hit_3.wav", "sfx/sfx_blade_hit_4.wav"],
	"dawnbrand_cast": ["sfx/sfx_dawnbrand_cast.wav"],
	"dawnbrand_arc": ["sfx/sfx_dawnbrand_arc.wav"],
	"dawnbrand_impact": ["sfx/sfx_dawnbrand_impact.wav"],
	"player_hit": ["sfx/sfx_player_hit.wav"],
	"low_hp_warn": ["sfx/sfx_low_hp_warn.wav"],
	"sanctuary_heal": ["sfx/sfx_sanctuary_heal.wav"],
	"sanctuary_resonance": ["sfx/sfx_sanctuary_resonance.wav"],
	"step_stone": ["sfx/sfx_step_stone_1.wav", "sfx/sfx_step_stone_2.wav",
		"sfx/sfx_step_stone_3.wav"],
	"step_grass": ["sfx/sfx_step_grass_1.wav", "sfx/sfx_step_grass_2.wav",
		"sfx/sfx_step_grass_3.wav"],
	"step_marble": ["sfx/sfx_step_marble_1.wav", "sfx/sfx_step_marble_2.wav",
		"sfx/sfx_step_marble_3.wav"],
	# --- FIX cycle D: the 68 previously unwired files, telegraphs first.
	"enemy_frontline_telegraph": ["sfx/sfx_enemy_frontline_telegraph.wav"],
	"enemy_rusher_telegraph": ["sfx/sfx_enemy_rusher_telegraph.wav"],
	"enemy_shield_telegraph": ["sfx/sfx_enemy_shield_telegraph.wav"],
	"enemy_swarm_telegraph": ["sfx/sfx_enemy_swarm_telegraph.wav"],
	"boss_telegraph_slam": ["sfx/sfx_boss_telegraph_slam.wav"],
	"boss_telegraph_sweep": ["sfx/sfx_boss_telegraph_sweep.wav"],
	"boss_telegraph_pool": ["sfx/sfx_boss_telegraph_pool.wav"],
	# Cycle16 Q-9 Signature candidates (unique sound, doc06 Q-9):
	# 1.05 s pulsed crystal telegraph + annulus strike. Candidate
	# only — listening/mix/phone-speaker NOT RUN.
	"boss_telegraph_signature": ["sfx/sfx_boss_telegraph_signature.wav"],
	"boss_signature_strike": ["sfx/sfx_boss_signature_strike.wav"],
	"enemy_frontline_alert": ["sfx/sfx_enemy_frontline_alert.wav"],
	"enemy_frontline_attack": ["sfx/sfx_enemy_frontline_attack.wav"],
	"enemy_frontline_hit": ["sfx/sfx_enemy_frontline_hit.wav"],
	"enemy_frontline_defeat": ["sfx/sfx_enemy_frontline_defeat.wav"],
	"enemy_rusher_alert": ["sfx/sfx_enemy_rusher_alert.wav"],
	"enemy_rusher_attack": ["sfx/sfx_enemy_rusher_attack.wav"],
	"enemy_rusher_hit": ["sfx/sfx_enemy_rusher_hit.wav"],
	"enemy_rusher_defeat": ["sfx/sfx_enemy_rusher_defeat.wav"],
	"enemy_shield_alert": ["sfx/sfx_enemy_shield_alert.wav"],
	"enemy_shield_attack": ["sfx/sfx_enemy_shield_attack.wav"],
	"enemy_shield_hit": ["sfx/sfx_enemy_shield_hit.wav"],
	"enemy_shield_defeat": ["sfx/sfx_enemy_shield_defeat.wav"],
	"enemy_swarm_alert": ["sfx/sfx_enemy_swarm_alert.wav"],
	"enemy_swarm_attack": ["sfx/sfx_enemy_swarm_attack.wav"],
	"enemy_swarm_hit": ["sfx/sfx_enemy_swarm_hit.wav"],
	"enemy_swarm_defeat": ["sfx/sfx_enemy_swarm_defeat.wav"],
	"boss_rise": ["sfx/sfx_boss_rise.wav"],
	"boss_slam": ["sfx/sfx_boss_slam.wav"],
	"boss_sweep": ["sfx/sfx_boss_sweep.wav"],
	"boss_stagger": ["sfx/sfx_boss_stagger.wav"],
	"boss_defeat": ["sfx/sfx_boss_defeat.wav"],
	"death_transition": ["sfx/sfx_death_transition.wav"],
	"player_heavy_hit": ["sfx/sfx_player_heavy_hit.wav"],
	"blade_finisher": ["sfx/sfx_blade_finisher.wav"],
	"dual_blades_assembly": ["sfx/sfx_dual_blades_assembly.wav"],
	"dawnbrand_ready": ["sfx/sfx_dawnbrand_ready.wav"],
	"analysis_complete": ["sfx/sfx_analysis_complete.wav"],
	"weakness_hit": ["sfx/sfx_weakness_hit.wav"],
	"resist_hit": ["sfx/sfx_resist_hit.wav"],
	"shield_block": ["sfx/sfx_shield_block.wav"],
	"stagger_break": ["sfx/sfx_stagger_break.wav"],
	"landing": ["sfx/sfx_landing.wav"],
	"skid": ["sfx/sfx_skid.wav"],
	"level_up": ["sfx/sfx_level_up.wav"],
	"pickup_material": ["sfx/sfx_pickup_material.wav"],
	"unlock_card": ["sfx/sfx_unlock_card.wav"],
	"gate_resonance_open": ["sfx/sfx_gate_resonance_open.wav"],
	"gate_resonance_denied": ["sfx/sfx_gate_resonance_denied.wav"],
	"repair_start": ["sfx/sfx_repair_start.wav"],
	"repair_complete": ["sfx/sfx_repair_complete.wav"],
	"repair_denied": ["sfx/sfx_repair_denied.wav"],
	"sanctuary_cleanse": ["sfx/sfx_sanctuary_cleanse.wav"],
	"sanctuary_secured": ["sfx/sfx_sanctuary_secured.wav"],
	"sanctuary_menu_open": ["sfx/sfx_sanctuary_menu_open.wav"],
	"sanctuary_menu_close": ["sfx/sfx_sanctuary_menu_close.wav"],
	"sanctuary_repair_confirm": ["sfx/sfx_sanctuary_repair_confirm.wav"],
	"step_dirt": ["sfx/sfx_step_dirt_1.wav", "sfx/sfx_step_dirt_2.wav",
		"sfx/sfx_step_dirt_3.wav"],
	"step_ford": ["sfx/sfx_step_ford_1.wav", "sfx/sfx_step_ford_2.wav",
		"sfx/sfx_step_ford_3.wav"],
	"step_wood": ["sfx/sfx_step_wood_1.wav", "sfx/sfx_step_wood_2.wav",
		"sfx/sfx_step_wood_3.wav"],
	"music_explore": ["music/music_west_explore_stem.ogg"],
	"music_combat": ["music/music_west_combat_stem.ogg"],
	"music_sanctuary": ["music/music_west_sanctuary_stem.ogg"],
	"music_boss": ["music/music_west_boss_stem.ogg"],
	"music_close": ["music/music_west_close_stem.ogg"],
	"amb_battlefield": ["ambience/amb_battlefield_loop.ogg"],
	"amb_briarford": ["ambience/amb_briarford_day_loop.ogg"],
	"amb_road_ruins": ["ambience/amb_road_ruins_loop.ogg"],
	"amb_aldenmere": ["ambience/amb_aldenmere_approach_loop.ogg"],
	"amb_interior_hearth": ["ambience/amb_interior_hearth_loop.ogg"],
	"amb_interior_night": ["ambience/amb_interior_night_loop.ogg"],
	"amb_corruption_pool": ["ambience/sfx_corruption_pool_loop.ogg"],
	"amb_sanctuary_hum": ["ambience/sfx_sanctuary_hum_loop.ogg"],
}
## Non-ui_-prefixed cues that still belong on the UI bus (14 §5.2:
## every player routes to a named bus; registry bus must match this).
const UI_CUES: Array[String] = ["dialogue_advance", "interact_prompt",
	"interact_confirm", "save_confirm", "unlock_card",
	"analysis_complete"]
## Voice-stealing priority (14 §5.4, lower wins): telegraph 0,
## Elyra hurt/death/ultimate 1, hit-confirm family 2, shard/dash 3,
## other SFX 4, UI 5. Registry event priorities must match cue_priority.
const PRIORITY_1_CUES: Array[String] = ["player_hit",
	"player_heavy_hit", "death_transition", "blade_finisher",
	# Signature strike: sole band above heavy (Q-9), never stolen
	# by ordinary combat cues; telegraph itself is tier 0.
	"boss_signature_strike"]
const PRIORITY_2_CUES: Array[String] = ["blade_hit", "weakness_hit",
	"resist_hit", "sanctuary_heal", "sanctuary_resonance",
	# Cycle 2: payoff/warning cues a footstep must never steal.
	"dawnbrand_impact", "low_hp_warn", "stagger_break", "boss_defeat",
	"enemy_frontline_defeat", "enemy_rusher_defeat",
	"enemy_shield_defeat", "enemy_swarm_defeat"]
const PRIORITY_3_CUES: Array[String] = ["blade_swing",
	"dual_blades_assembly", "dash"]
const MUSIC_CUES: Array[String] = [
	"music_explore", "music_combat", "music_sanctuary", "music_boss",
	"music_close"]
const AMBIENCE_CUES: Array[String] = [
	"amb_battlefield", "amb_briarford", "amb_road_ruins",
	"amb_aldenmere", "amb_interior_hearth", "amb_interior_night",
	"amb_corruption_pool", "amb_sanctuary_hum"]

var _pool: Array[AudioStreamPlayer] = []
var _ui_pool: Array[AudioStreamPlayer] = []
var _pool_meta: Dictionary = {} ## player -> {priority, seq} for stealing
var _pool_seq := 0
var _last_cue_ms: Dictionary = {} ## cue -> last play (stack guard)
## Two players per looping channel so the next cue can fade in while
## the previous fades out; _*_active indexes the audible one.
var _music_players: Array[AudioStreamPlayer] = []
var _ambience_players: Array[AudioStreamPlayer] = []
var _music_active := 0
var _ambience_active := 0
var _music_cue := ""
var _ambience_cue := ""
var _tweens: Dictionary = {} ## channel name -> Array[Tween]
var _looped_streams: Dictionary = {} ## path -> loop-enabled duplicate
var _stream_cache: Dictionary = {} ## path -> one-shot stream (load once;
## ResourceLoader already retains it, this skips per-play path lookup)
var _variant_index: Dictionary = {}
var _volumes: Dictionary = {} ## bus StringName -> linear 0..1 last set
var _music_base_db := 0.0
var _ducked := false
var _priority_ducked := false
var _priority_timer: Timer = null
## Cycle20: main's AudioEventRegistry (untyped RefCounted to avoid a
## class cycle). When set, UiKit UI cues route through the registry
## (per-event cooldown/priority/history) instead of play_cue direct,
## which bypassed the registry cooldown domain main dispatches in.
var event_registry: RefCounted = null
var last_ui_event_result: Dictionary = {} ## test/debug seam
static var _mix_applied := false ## Bus gains/limiter applied once.


func _init() -> void:
	## Buses/players exist from construction (idempotent), so volume and
	## validate() work before/without entering the tree; playback itself
	## defers to _resume_channels() on tree entry.
	ensure_buses()
	_ensure_players()


func _enter_tree() -> void:
	add_to_group("audio_manager") ## HUD volume panel lookup.
	## Deferred: children enter the tree after this node, so players
	## cannot play yet here. _ready also resumes; second call no-ops.
	_resume_channels.call_deferred(false)


func _ready() -> void:
	ensure_buses()
	_ensure_players()
	_resume_channels(true)


## Music/ambience requested before this node entered the tree starts
## here instead of erroring in AudioStreamPlayer.play() off-tree.
func _resume_channels(create_players: bool) -> void:
	ensure_buses()
	if create_players:
		_ensure_players() ## not in _enter_tree: parent is busy with children
	var music := current_music_player()
	if _music_cue != "" and music != null and not music.playing:
		music.volume_db = _music_target_db()
		music.play()
	var ambience := current_ambience_player()
	if _ambience_cue != "" and ambience != null and not ambience.playing:
		ambience.volume_db = cue_gain_db(_ambience_cue)
		ambience.play()
	if _priority_ducked and _priority_timer != null \
			and _priority_timer.is_stopped():
		# Duck requested off-tree must still expire, never stick.
		_priority_timer.start(PRIORITY_DUCK_SECONDS)


func _ensure_players() -> void:
	if _music_players.is_empty():
		for i: int in 2:
			# Music keeps playing (ducked) in pause per 14 §5.3;
			# ambience/world SFX pause with the tree.
			_music_players.append(_make_player("Music", true))
			_ambience_players.append(_make_player("Ambience"))
	if _pool.is_empty():
		for i: int in POOL_SIZE:
			_pool.append(_make_player("SFX"))
	if _ui_pool.is_empty():
		for i: int in UI_POOL_SIZE:
			_ui_pool.append(_make_player("UI", true))
	if _priority_timer == null:
		_priority_timer = Timer.new()
		_priority_timer.one_shot = true
		# Music players run in pause, so the duck expiry must too:
		# a pausable timer left music ducked for the whole pause.
		_priority_timer.process_mode = Node.PROCESS_MODE_ALWAYS
		_priority_timer.timeout.connect(_on_priority_duck_timeout)
		add_child(_priority_timer)


func _make_player(bus: String, always: bool = false) -> AudioStreamPlayer:
	var player := AudioStreamPlayer.new()
	player.bus = bus
	if always:
		player.process_mode = Node.PROCESS_MODE_ALWAYS
	add_child(player)
	return player


func pool_sizes() -> Dictionary:
	_ensure_players()
	return {"SFX": _pool.size(), "UI": _ui_pool.size(),
		"Music": _music_players.size(),
		"Ambience": _ambience_players.size()}


func pool_busy_count(bus: String) -> int:
	_ensure_players()
	if bus != "UI" and bus != "SFX":
		return -1 ## unknown pool, never silently report the SFX pool
	var pool := _ui_pool if bus == "UI" else _pool
	var busy := 0
	for player: AudioStreamPlayer in pool:
		if player.playing:
			busy += 1
	return busy


## Idempotent: safe if the integrator also defines buses in the project.
## First call applies audit bus gains + master limiter exactly once
## (static guard: later calls must not stomp HUD volume settings).
func ensure_buses() -> void:
	for bus_name: String in BUSES:
		if AudioServer.get_bus_index(bus_name) == -1:
			var idx := AudioServer.bus_count
			AudioServer.add_bus(idx)
			AudioServer.set_bus_name(idx, bus_name)
			# A bus created after the one-time mix apply (e.g. removed
			# and recreated) still gets its audit gain, not 0 dB.
			AudioServer.set_bus_volume_db(idx,
				float(BUS_GAIN_DB.get(bus_name, 0.0)))
		# A pre-defined bus sending elsewhere would bypass the limiter.
		var bus_idx := AudioServer.get_bus_index(bus_name)
		if bus_idx >= 0 and String(AudioServer.get_bus_send(bus_idx)) != "Master":
			AudioServer.set_bus_send(bus_idx, "Master")
	if _mix_applied:
		if not has_master_limiter():
			_ensure_master_limiter() ## self-heal a removed limiter
		return
	_mix_applied = true
	for bus_name: String in BUS_GAIN_DB:
		var idx := AudioServer.get_bus_index(bus_name)
		if idx >= 0:
			AudioServer.set_bus_volume_db(idx,
				float(BUS_GAIN_DB[bus_name]))
	_ensure_master_limiter()


## Master limiter, ceiling -1 dB (audit: summed stems + telegraph
## peaked +0.93 dBTP without it). Idempotent per Master bus.
func _ensure_master_limiter() -> void:
	var master := AudioServer.get_bus_index("Master")
	if master < 0:
		return
	for i: int in AudioServer.get_bus_effect_count(master):
		var effect := AudioServer.get_bus_effect(master, i)
		if effect is AudioEffectLimiter:
			(effect as AudioEffectLimiter).ceiling_db = LIMITER_CEILING_DB
			return
	var limiter := AudioEffectLimiter.new()
	limiter.ceiling_db = LIMITER_CEILING_DB
	limiter.threshold_db = -3.0
	AudioServer.add_bus_effect(master, limiter)


func has_master_limiter() -> bool:
	var master := AudioServer.get_bus_index("Master")
	if master < 0:
		return false
	for i: int in AudioServer.get_bus_effect_count(master):
		var effect := AudioServer.get_bus_effect(master, i)
		if effect is AudioEffectLimiter:
			return is_equal_approx(
				(effect as AudioEffectLimiter).ceiling_db,
				LIMITER_CEILING_DB)
	return false


static func cue_gain_db(cue: String) -> float:
	return float(CUE_GAIN_DB.get(cue, 0.0))


static func is_priority_duck_cue(cue: String) -> bool:
	return cue.contains("telegraph") or PRIORITY_DUCK_CUES.has(cue)


static func bus_for_cue(cue: String) -> String:
	if MUSIC_CUES.has(cue):
		return "Music"
	if AMBIENCE_CUES.has(cue):
		return "Ambience"
	if cue.begins_with("ui_") or UI_CUES.has(cue):
		return "UI"
	return "SFX"


static func cue_priority(cue: String) -> int:
	if cue.contains("telegraph"):
		return 0
	if PRIORITY_1_CUES.has(cue):
		return 1
	if PRIORITY_2_CUES.has(cue):
		return 2
	if PRIORITY_3_CUES.has(cue):
		return 3
	if bus_for_cue(cue) == "UI":
		return 5
	return 4


func cue_paths(cue: String) -> Array:
	var out: Array = []
	for rel_path: String in CUES.get(cue, []):
		out.append(AUDIO_ROOT + rel_path)
	return out


## "cue path" for every variant file in cue_map that is not in the tree.
static func missing_paths_for(cue_map: Dictionary) -> Array[String]:
	var missing: Array[String] = []
	for cue: String in cue_map:
		for rel_path: String in cue_map[cue]:
			var path := AUDIO_ROOT + rel_path
			if not ResourceLoader.exists(path):
				missing.append(cue + " " + path)
	missing.sort()
	return missing


func missing_paths() -> Array[String]:
	return missing_paths_for(CUES)


## Cues with at least one variant file missing from the project tree.
func missing_cues() -> Array[String]:
	var missing: Array[String] = []
	for entry: String in missing_paths():
		var cue := entry.get_slice(" ", 0)
		if not missing.has(cue):
			missing.append(cue)
	return missing


## UI event through the registry when main wired one; a registry
## refusal (cooldown/unknown) is final — never fall back to a direct
## play, or the cooldown is decoration. No registry (title/tests
## before main boots audio) keeps the direct-cue path. UI event ids
## equal their cue ids (ui_tap/ui_skip/... in the registry table).
func emit_ui_event(event: StringName) -> Dictionary:
	if event_registry != null and event_registry.has_method("emit_event"):
		last_ui_event_result = event_registry.call(
				"emit_event", event, self, null)
	else:
		var ok := play_cue(String(event))
		last_ui_event_result = {"ok": ok, "cue": String(event),
			"reason": "" if ok else "cue_unavailable",
			"route": "direct_cue_fallback"}
	return last_ui_event_result


## Play a cue: music/ambience cues crossfade on their looping channel,
## everything else plays one-shot from the SFX/UI pool. Returns false
## (and emits cue_missing) for an unknown cue or a missing clip.
func play_cue(cue: String) -> bool:
	if MUSIC_CUES.has(cue):
		return play_music(cue)
	if AMBIENCE_CUES.has(cue):
		return play_ambience(cue)
	if not CUES.has(cue):
		cue_missing.emit(cue, "")
		return false
	if not is_inside_tree():
		return false ## one-shot cannot defer; add node to tree first
	var now_ms := Time.get_ticks_msec()
	if now_ms - int(_last_cue_ms.get(cue, -100000)) < STACK_GUARD_MS:
		return false ## identical retrigger collapsed (14 §5.4)
	ensure_buses()
	_ensure_players()
	var bus := bus_for_cue(cue)
	var pool := _ui_pool if bus == "UI" else _pool
	if not _has_voice(pool, cue):
		return false ## refused before loading: variant not consumed
	var stream := _load_cue_stream(cue)
	if stream == null:
		return false
	var player := _free_player(pool, cue)
	if player == null:
		return false ## pool full of higher-priority voices; never steal up
	player.bus = bus
	player.stream = stream
	player.volume_db = cue_gain_db(cue)
	## Footstep/dash/swing variation (audit: 3 takes/surface is thin).
	player.pitch_scale = randf_range(0.94, 1.06) \
		if cue.begins_with("step_") or cue in ["dash", "blade_swing"] \
		else 1.0
	player.play()
	_pool_seq += 1
	_pool_meta[player] = {"priority": cue_priority(cue), "seq": _pool_seq}
	_last_cue_ms[cue] = now_ms
	if is_priority_duck_cue(cue):
		duck_priority()
	cue_played.emit(cue)
	return true


## Crossfade the music channel to a looping music cue. Re-requesting
## the cue already playing is a no-op (no restart). fade_seconds <= 0
## switches instantly.
## Non-finite fades must never reach a tween (NaN duration = stuck
## silent channel in-tree). NaN falls back, +/-inf clamps.
static func sanitize_fade_seconds(fade_seconds: float,
		fallback: float = DEFAULT_FADE_SECONDS) -> float:
	if is_nan(fade_seconds):
		return fallback
	return clampf(fade_seconds, 0.0, 30.0)


static func sanitize_duck_seconds(seconds: float) -> float:
	if is_nan(seconds):
		return PRIORITY_DUCK_SECONDS
	return clampf(seconds, 0.05, 30.0)


func play_music(cue: String, fade_seconds: float = DEFAULT_FADE_SECONDS) -> bool:
	fade_seconds = sanitize_fade_seconds(fade_seconds)
	if not MUSIC_CUES.has(cue):
		cue_missing.emit(cue, "")
		return false
	if cue == _music_cue and current_music_player() != null \
			and (current_music_player().playing or not is_inside_tree()):
		return true
	var stream := _load_looping_cue_stream(cue)
	if stream == null:
		return false
	ensure_buses()
	_ensure_players()
	_music_active = _crossfade("music", _music_players, _music_active,
		stream, fade_seconds, _music_target_db(cue))
	_music_cue = cue
	cue_played.emit(cue)
	return true


## Crossfade the ambience channel to a looping ambience cue.
func play_ambience(cue: String,
		fade_seconds: float = DEFAULT_FADE_SECONDS) -> bool:
	fade_seconds = sanitize_fade_seconds(fade_seconds)
	if not AMBIENCE_CUES.has(cue):
		cue_missing.emit(cue, "")
		return false
	if cue == _ambience_cue and current_ambience_player() != null \
			and (current_ambience_player().playing or not is_inside_tree()):
		return true
	var stream := _load_looping_cue_stream(cue)
	if stream == null:
		return false
	ensure_buses()
	_ensure_players()
	_ambience_active = _crossfade("ambience", _ambience_players,
		_ambience_active, stream, fade_seconds,
		cue_gain_db(cue))
	_ambience_cue = cue
	cue_played.emit(cue)
	return true


func stop_music(fade_seconds: float = DEFAULT_FADE_SECONDS) -> void:
	_stop_channel("music", _music_players,
		sanitize_fade_seconds(fade_seconds, 0.0))
	_music_cue = ""


func stop_ambience(fade_seconds: float = DEFAULT_FADE_SECONDS) -> void:
	_stop_channel("ambience", _ambience_players,
		sanitize_fade_seconds(fade_seconds, 0.0))
	_ambience_cue = ""


func current_music_cue() -> String:
	return _music_cue


func current_ambience_cue() -> String:
	return _ambience_cue


func current_music_player() -> AudioStreamPlayer:
	if _music_players.is_empty():
		return null
	return _music_players[_music_active]


func current_ambience_player() -> AudioStreamPlayer:
	if _ambience_players.is_empty():
		return null
	return _ambience_players[_ambience_active]


## Fade players[active] out and the other player in with stream;
## returns the new active index. Instant when fade <= 0 or off-tree
## (tweens need the tree), so headless/tests stay deterministic.
func _crossfade(channel: String, players: Array[AudioStreamPlayer],
		active: int, stream: AudioStream, fade_seconds: float,
		target_db: float) -> int:
	_kill_tween(channel)
	var old := players[active]
	var next := players[1 - active]
	if next.playing:
		next.stop() ## was still fading out from an interrupted crossfade
	next.stream = stream
	if fade_seconds <= 0.0 or not is_inside_tree():
		old.stop()
		old.volume_db = target_db
		next.volume_db = target_db
		if is_inside_tree():
			next.play() ## else _resume_channels() starts it on entry
	else:
		next.volume_db = SILENT_DB
		next.play()
		var tween := create_tween()
		tween.set_parallel(true)
		tween.tween_property(next, "volume_db", target_db, fade_seconds)
		if old.playing:
			tween.tween_property(old, "volume_db", SILENT_DB, fade_seconds)
			tween.chain().tween_callback(old.stop)
		_tweens[channel] = [tween]
	return 1 - active


func _stop_channel(channel: String, players: Array[AudioStreamPlayer],
		fade_seconds: float) -> void:
	_kill_tween(channel)
	for player: AudioStreamPlayer in players:
		if fade_seconds <= 0.0 or not is_inside_tree():
			player.stop()
			player.volume_db = 0.0
		elif not player.playing:
			continue
		else:
			var tween := create_tween()
			tween.tween_property(player, "volume_db", SILENT_DB,
				fade_seconds)
			tween.tween_callback(player.stop)
			# Both channel players may fade at once; keep every tween
			# so a restart kills them all (a leftover stop-tween must
			# never silence the newly started cue).
			var channel_tweens: Array = _tweens.get(channel, [])
			channel_tweens.append(tween)
			_tweens[channel] = channel_tweens


func _kill_tween(channel: String) -> void:
	for tween: Tween in _tweens.get(channel, []):
		if tween != null and tween.is_valid():
			tween.kill()
	_tweens.erase(channel)


func _load_cue_stream(cue: String) -> AudioStream:
	if not CUES.has(cue):
		cue_missing.emit(cue, "")
		return null
	var paths := cue_paths(cue)
	if paths.is_empty():
		cue_missing.emit(cue, "")
		return null
	var idx := int(_variant_index.get(cue, 0)) % paths.size()
	_variant_index[cue] = idx + 1
	var path := String(paths[idx])
	if _stream_cache.has(path):
		return _stream_cache[path] as AudioStream
	if not ResourceLoader.exists(path):
		cue_missing.emit(cue, path)
		return null
	var stream := load(path) as AudioStream
	if stream == null:
		cue_missing.emit(cue, path)
	else:
		_stream_cache[path] = stream
	return stream


## Music/ambience stream with looping forced on, cached per path. The
## imported resource is duplicated first so its loop=false import
## setting is not mutated for other users of the same clip.
func _load_looping_cue_stream(cue: String) -> AudioStream:
	var paths := cue_paths(cue)
	if paths.is_empty():
		cue_missing.emit(cue, "")
		return null
	var path := String(paths[0])
	if _looped_streams.has(path):
		return _looped_streams[path] as AudioStream
	var stream := _load_cue_stream(cue)
	if stream == null:
		return null
	var looped := stream.duplicate() as AudioStream
	if looped is AudioStreamOggVorbis:
		(looped as AudioStreamOggVorbis).loop = true
	elif looped is AudioStreamWAV:
		(looped as AudioStreamWAV).loop_mode = AudioStreamWAV.LOOP_FORWARD
		(looped as AudioStreamWAV).loop_begin = 0
		(looped as AudioStreamWAV).loop_end = -1
	_looped_streams[path] = looped
	return looped


## Voice availability without stealing (play_cue checks this before
## loading so a refused cue consumes no variant rotation).
func _has_voice(pool: Array[AudioStreamPlayer], cue: String) -> bool:
	for player: AudioStreamPlayer in pool:
		if not player.playing:
			return true
	var priorities: Array = []
	var seqs: Array = []
	for player: AudioStreamPlayer in pool:
		var meta: Dictionary = _pool_meta.get(player, {})
		priorities.append(int(meta.get("priority", 4)))
		seqs.append(int(meta.get("seq", 0)))
	return steal_index(priorities, seqs, cue_priority(cue)) >= 0


## Free slot, else steal the oldest lowest-priority voice. Returns
## null when every voice outranks the incoming cue (a footstep/UI tap
## must never cut a telegraph; previously slot 0 was always stolen).
func _free_player(pool: Array[AudioStreamPlayer],
		cue: String) -> AudioStreamPlayer:
	for player: AudioStreamPlayer in pool:
		if not player.playing:
			return player
	var priorities: Array = []
	var seqs: Array = []
	for player: AudioStreamPlayer in pool:
		var meta: Dictionary = _pool_meta.get(player, {})
		priorities.append(int(meta.get("priority", 4)))
		seqs.append(int(meta.get("seq", 0)))
	var victim_index := steal_index(priorities, seqs, cue_priority(cue))
	if victim_index < 0:
		return null
	pool[victim_index].stop()
	return pool[victim_index]


## Pure victim choice (headless-testable): oldest lowest-priority
## voice, or -1 when the incoming cue is outranked by every voice.
static func steal_index(priorities: Array, seqs: Array,
		incoming_priority: int) -> int:
	var victim := -1
	for i: int in priorities.size():
		if victim < 0 or int(priorities[i]) > int(priorities[victim]) \
				or (int(priorities[i]) == int(priorities[victim])
				and int(seqs[i]) < int(seqs[victim])):
			victim = i
	if victim < 0 or incoming_priority > int(priorities[victim]):
		return -1
	return victim


## Dialogue ducking: music dips under text, restores after — including
## music crossfaded in while ducked, whose target already includes the
## duck. Ambience and SFX keep their level (telegraphs stay audible).
func set_dialogue_ducked(ducked: bool) -> void:
	_ducked = ducked
	_kill_tween("music") ## a fade in flight would fight the duck level
	for other: AudioStreamPlayer in _music_players:
		if other != current_music_player():
			other.stop() ## interrupted crossfade leftover must not loop on
	var player := current_music_player()
	if player != null:
		player.volume_db = _music_target_db()


func is_ducked() -> bool:
	return _ducked


func _music_target_db(cue: String = "") -> float:
	return _music_base_db + cue_gain_db(cue if cue != "" else _music_cue) \
		+ (DUCK_DB if _ducked else 0.0) \
		+ (PRIORITY_DUCK_DB if _priority_ducked else 0.0)


## Tier-1 duck: music dips under telegraphs/player-hurt/boss-slam for a
## short window, then restores (dialogue duck stacks). Off-tree the
## state still applies to the target level; the timer runs in-tree.
func duck_priority(seconds: float = PRIORITY_DUCK_SECONDS) -> void:
	_priority_ducked = true
	_apply_music_volume()
	if _priority_timer != null and is_inside_tree():
		# NaN seconds previously left the timer stopped = duck stuck on.
		_priority_timer.start(sanitize_duck_seconds(seconds))


func is_priority_ducked() -> bool:
	return _priority_ducked


func _on_priority_duck_timeout() -> void:
	_priority_ducked = false
	_apply_music_volume()


func _apply_music_volume() -> void:
	var player := current_music_player()
	if player != null and (player.playing or not is_inside_tree()):
		player.volume_db = _music_target_db()


## Integrator hookup: dialogue open/close + advance cue. Binding the
## same dialogue twice to this instance is a no-op.
func bind_dialogue(dialogue: Node) -> void:
	var bound_by := int(dialogue.get_meta("audio_wiring_bound_by", 0))
	if bound_by == get_instance_id():
		return
	if bound_by != 0 and is_instance_id_valid(bound_by):
		return ## another live wiring owns it; binding both doubles cues
	dialogue.set_meta("audio_wiring_bound_by", get_instance_id())
	if dialogue.has_signal("dialogue_started"):
		dialogue.connect("dialogue_started",
			func(_id: String) -> void: set_dialogue_ducked(true))
	if dialogue.has_signal("dialogue_finished"):
		dialogue.connect("dialogue_finished",
			func(_id: String, _skipped: bool) -> void:
				set_dialogue_ducked(false))
	if dialogue.has_signal("line_shown"):
		dialogue.connect("line_shown",
			func(_line: String, _speaker: String) -> void:
				play_cue("dialogue_advance"))


## HUD volume API: set_volume(bus, linear 0..1), clamped, perceptual
## (squared) mapping matching the HUD's AudioServer fallback. Accepts
## Master plus the wiring buses; unknown bus returns false.
func set_volume(bus: StringName, linear: float) -> bool:
	if is_nan(linear):
		return false ## NaN would poison _volumes/get_volume/persistence
	ensure_buses()
	var idx := AudioServer.get_bus_index(bus)
	if idx == -1:
		return false
	var value := clampf(linear, 0.0, 1.0)
	_volumes[bus] = value
	AudioServer.set_bus_mute(idx, value <= 0.001)
	if value > 0.001:
		# Slider 1.0 = audit bus gain (Ambience -5 dB), not 0 dB:
		# previously touching the slider erased the mix offset.
		AudioServer.set_bus_volume_db(idx, linear_to_db(value * value)
			+ float(BUS_GAIN_DB.get(String(bus), 0.0)))
	volume_changed.emit(bus, value)
	return true


## Last linear volume set for bus (derived from the bus if never set).
func get_volume(bus: StringName) -> float:
	if _volumes.has(bus):
		return float(_volumes[bus])
	ensure_buses()
	var idx := AudioServer.get_bus_index(bus)
	if idx == -1:
		return 1.0
	if AudioServer.is_bus_mute(idx):
		return 0.0
	var relative_db := AudioServer.get_bus_volume_db(idx) \
		- float(BUS_GAIN_DB.get(String(bus), 0.0))
	var derived := clampf(sqrt(db_to_linear(relative_db)), 0.0, 1.0)
	return 1.0 if is_nan(derived) else derived ## externally poisoned bus


func set_bus_volume_db(bus_name: String, db: float) -> bool:
	if is_nan(db):
		return false ## clampf(NaN) is NaN: bus volume became NaN
	ensure_buses()
	var idx := AudioServer.get_bus_index(bus_name)
	if idx == -1:
		return false
	var clamped := clampf(db, SILENT_DB, 6.0)
	AudioServer.set_bus_volume_db(idx, clamped)
	AudioServer.set_bus_mute(idx, clamped <= SILENT_DB)
	var linear := clampf(sqrt(db_to_linear(
		clamped - float(BUS_GAIN_DB.get(bus_name, 0.0)))), 0.0, 1.0)
	_volumes[StringName(bus_name)] = linear
	volume_changed.emit(StringName(bus_name), linear)
	return true


## Fails if any bus is missing or any cue variant file is missing.
func validate() -> Dictionary:
	var failures: Array[String] = []
	for bus_name: String in BUSES:
		if AudioServer.get_bus_index(bus_name) == -1:
			failures.append("bus not created: " + bus_name)
	for entry: String in missing_paths():
		failures.append("cue file missing: " + entry)
	if not has_master_limiter():
		failures.append("master limiter missing/ceiling wrong")
	for cue: String in PRIORITY_DUCK_CUES + UI_CUES + PRIORITY_1_CUES \
			+ PRIORITY_2_CUES + PRIORITY_3_CUES:
		if not CUES.has(cue):
			failures.append("routing/priority cue unknown: " + cue)
	for cue: String in CUE_GAIN_DB:
		if not CUES.has(cue):
			failures.append("cue gain for unknown cue: " + cue)
	for bus_name: String in BUS_GAIN_DB:
		if not BUSES.has(bus_name):
			failures.append("bus gain for unknown bus: " + bus_name)
	for cue: String in MUSIC_CUES:
		if not CUES.has(cue) or AMBIENCE_CUES.has(cue):
			failures.append("music cue invalid/also ambience: " + cue)
	for cue: String in AMBIENCE_CUES:
		if not CUES.has(cue):
			failures.append("ambience cue unknown: " + cue)
	for bus_name: String in BUSES:
		var idx := AudioServer.get_bus_index(bus_name)
		if idx >= 0 and String(AudioServer.get_bus_send(idx)) != "Master":
			failures.append("bus does not send to Master: " + bus_name)
	var wired_files := {}
	for cue: String in CUES:
		if (CUES[cue] as Array).is_empty():
			failures.append("cue has no variants: " + cue)
		for rel_path: String in CUES[cue]:
			wired_files[rel_path] = true
	return {"ok": failures.is_empty(), "failures": failures,
		"cues": CUES.size(), "wired_files": wired_files.size(),
		"missing_cues": missing_cues(), "limiter": has_master_limiter(),
		"status": STATUS, "listening": LISTENING}
