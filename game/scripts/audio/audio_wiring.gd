class_name AudioWiring
extends Node
## Candidate audio wiring (NOT final; listening/mix verdict NOT RUN —
## Neonyne ear + phone speaker owed). Buses (Music/SFX/UI/Ambience), a
## small SFX pool, looping music/ambience channels with crossfade and
## stop, dialogue ducking, and the cue map for the Chapter 1 clips.
## Clips live in the project tree under res://assets/audio/{sfx,music,
## ambience}/ and CUES paths carry that subdir. Music/ambience .import
## files have loop=false, so looping is enabled at runtime on a
## duplicated stream (the shared imported resource is never mutated).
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
const POOL_SIZE := 8
const DUCK_DB := -8.0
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
	"music_explore": ["music/music_west_explore_stem.ogg"],
	"music_combat": ["music/music_west_combat_stem.ogg"],
	"music_sanctuary": ["music/music_west_sanctuary_stem.ogg"],
	"music_boss": ["music/music_west_boss_stem.ogg"],
	"amb_battlefield": ["ambience/amb_battlefield_loop.ogg"],
	"amb_briarford": ["ambience/amb_briarford_day_loop.ogg"],
	"amb_road_ruins": ["ambience/amb_road_ruins_loop.ogg"],
}
const MUSIC_CUES: Array[String] = [
	"music_explore", "music_combat", "music_sanctuary", "music_boss"]
const AMBIENCE_CUES: Array[String] = [
	"amb_battlefield", "amb_briarford", "amb_road_ruins"]

var _pool: Array[AudioStreamPlayer] = []
## Two players per looping channel so the next cue can fade in while
## the previous fades out; _*_active indexes the audible one.
var _music_players: Array[AudioStreamPlayer] = []
var _ambience_players: Array[AudioStreamPlayer] = []
var _music_active := 0
var _ambience_active := 0
var _music_cue := ""
var _ambience_cue := ""
var _tweens: Dictionary = {} ## channel name -> Tween
var _looped_streams: Dictionary = {} ## path -> loop-enabled duplicate
var _variant_index: Dictionary = {}
var _volumes: Dictionary = {} ## bus StringName -> linear 0..1 last set
var _music_base_db := 0.0
var _ducked := false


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
		ambience.volume_db = 0.0
		ambience.play()


func _ensure_players() -> void:
	if _music_players.is_empty():
		for i: int in 2:
			_music_players.append(_make_player("Music"))
			_ambience_players.append(_make_player("Ambience"))
	if _pool.is_empty():
		for i: int in POOL_SIZE:
			_pool.append(_make_player("SFX"))


func _make_player(bus: String) -> AudioStreamPlayer:
	var player := AudioStreamPlayer.new()
	player.bus = bus
	add_child(player)
	return player


## Idempotent: safe if the integrator also defines buses in the project.
func ensure_buses() -> void:
	for bus_name: String in BUSES:
		if AudioServer.get_bus_index(bus_name) == -1:
			var idx := AudioServer.bus_count
			AudioServer.add_bus(idx)
			AudioServer.set_bus_name(idx, bus_name)
			AudioServer.set_bus_send(idx, "Master")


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


## Play a cue: music/ambience cues crossfade on their looping channel,
## everything else plays one-shot from the SFX/UI pool. Returns false
## (and emits cue_missing) for an unknown cue or a missing clip.
func play_cue(cue: String) -> bool:
	if MUSIC_CUES.has(cue):
		return play_music(cue)
	if AMBIENCE_CUES.has(cue):
		return play_ambience(cue)
	var stream := _load_cue_stream(cue)
	if stream == null:
		return false
	if not is_inside_tree():
		return false ## one-shot cannot defer; add node to tree first
	ensure_buses()
	_ensure_players()
	var player := _free_player()
	player.bus = "UI" if cue.begins_with("ui_") \
		or cue == "dialogue_advance" else "SFX"
	player.stream = stream
	player.volume_db = 0.0
	player.play()
	cue_played.emit(cue)
	return true


## Crossfade the music channel to a looping music cue. Re-requesting
## the cue already playing is a no-op (no restart). fade_seconds <= 0
## switches instantly.
func play_music(cue: String, fade_seconds: float = DEFAULT_FADE_SECONDS) -> bool:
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
		stream, fade_seconds, _music_target_db())
	_music_cue = cue
	cue_played.emit(cue)
	return true


## Crossfade the ambience channel to a looping ambience cue.
func play_ambience(cue: String,
		fade_seconds: float = DEFAULT_FADE_SECONDS) -> bool:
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
		_ambience_active, stream, fade_seconds, 0.0)
	_ambience_cue = cue
	cue_played.emit(cue)
	return true


func stop_music(fade_seconds: float = DEFAULT_FADE_SECONDS) -> void:
	_stop_channel("music", _music_players, fade_seconds)
	_music_cue = ""


func stop_ambience(fade_seconds: float = DEFAULT_FADE_SECONDS) -> void:
	_stop_channel("ambience", _ambience_players, fade_seconds)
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
		_tweens[channel] = tween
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
			_tweens[channel] = tween


func _kill_tween(channel: String) -> void:
	var tween := _tweens.get(channel) as Tween
	if tween != null and tween.is_valid():
		tween.kill()
	_tweens.erase(channel)


func _load_cue_stream(cue: String) -> AudioStream:
	if not CUES.has(cue):
		cue_missing.emit(cue, "")
		return null
	var paths := cue_paths(cue)
	var idx := int(_variant_index.get(cue, 0)) % paths.size()
	_variant_index[cue] = idx + 1
	var path := String(paths[idx])
	if not ResourceLoader.exists(path):
		cue_missing.emit(cue, path)
		return null
	var stream := load(path) as AudioStream
	if stream == null:
		cue_missing.emit(cue, path)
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


func _free_player() -> AudioStreamPlayer:
	for player: AudioStreamPlayer in _pool:
		if not player.playing:
			return player
	return _pool[0] ## steal oldest slot; pool is a cap, not a queue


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


func _music_target_db() -> float:
	return _music_base_db + (DUCK_DB if _ducked else 0.0)


## Integrator hookup: dialogue open/close + advance cue. Binding the
## same dialogue twice to this instance is a no-op.
func bind_dialogue(dialogue: Node) -> void:
	if int(dialogue.get_meta("audio_wiring_bound_by", 0)) == get_instance_id():
		return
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
	ensure_buses()
	var idx := AudioServer.get_bus_index(bus)
	if idx == -1:
		return false
	var value := clampf(linear, 0.0, 1.0)
	_volumes[bus] = value
	AudioServer.set_bus_mute(idx, value <= 0.001)
	if value > 0.001:
		AudioServer.set_bus_volume_db(idx, linear_to_db(value * value))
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
	return clampf(sqrt(db_to_linear(AudioServer.get_bus_volume_db(idx))),
		0.0, 1.0)


func set_bus_volume_db(bus_name: String, db: float) -> bool:
	ensure_buses()
	var idx := AudioServer.get_bus_index(bus_name)
	if idx == -1:
		return false
	var clamped := clampf(db, SILENT_DB, 6.0)
	AudioServer.set_bus_volume_db(idx, clamped)
	AudioServer.set_bus_mute(idx, clamped <= SILENT_DB)
	_volumes[StringName(bus_name)] = clampf(
		sqrt(db_to_linear(clamped)), 0.0, 1.0)
	return true


## Fails if any bus is missing or any cue variant file is missing.
func validate() -> Dictionary:
	var failures: Array[String] = []
	for bus_name: String in BUSES:
		if AudioServer.get_bus_index(bus_name) == -1:
			failures.append("bus not created: " + bus_name)
	for entry: String in missing_paths():
		failures.append("cue file missing: " + entry)
	return {"ok": failures.is_empty(), "failures": failures,
		"cues": CUES.size(), "missing_cues": missing_cues(),
		"status": STATUS, "listening": LISTENING}
