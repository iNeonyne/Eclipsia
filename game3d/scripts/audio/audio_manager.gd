extends Node
## Eclipsia audio runtime (Lane 5 candidate, 2026-12-31).
## Autoload "EclipsiaAudio". Built-in Blazium audio only (free/open, no
## middleware): buses + master hard limiter + sidechain ducking,
## AudioStreamSynchronized 5-stem music (72 BPM / 8-bar candidate set,
## conditional PASS 2026-12-26, owner listening verdict still owed),
## ambience crossfade, pooled SFX with variant families, persisted volumes.
## Candidate wiring only: POCO speaker/headphone mix NOT RUN.

const BUSES := ["Music", "Ambience", "SFX", "UI", "Telegraph"]
const STEMS := ["explore", "combat", "boss", "sanctuary", "close"]
# Stem gains per music state (dB). -60 = silent layer, still in sync.
# Combat layers over explore; boss replaces explore pad (registry spec).
# Music bus runs -3 dB headroom: summed combat peak measured -0.54 dBFS
# before SFX (QC-UI-AUDIO audio #5), limiter is the second line.
const MUSIC_HEADROOM_DB := -3.0
const STATES := {
	"off": [-60.0, -60.0, -60.0, -60.0, -60.0],
	"explore": [0.0, -60.0, -60.0, -60.0, -60.0],
	"combat": [-4.0, 0.0, -60.0, -60.0, -60.0],
	"boss": [-60.0, -6.0, 0.0, -60.0, -60.0],
	"sanctuary": [-60.0, -60.0, -60.0, 0.0, -60.0],
	"close": [-60.0, -60.0, -60.0, -60.0, 0.0],
}
const AMBIENCE := {
	"briarford_day": "res://assets/audio/ambience/amb_briarford_day_loop.ogg",
	"hearth": "res://assets/audio/ambience/amb_interior_hearth_loop.ogg",
	"interior_night": "res://assets/audio/ambience/amb_interior_night_loop.ogg",
	"battlefield": "res://assets/audio/ambience/amb_battlefield_loop.ogg",
}
const SFX_DIR := "res://assets/audio/sfx/"
# Variant families: play_sfx("swing") picks a take, never the same twice.
const FAMILIES := {
	"swing": ["sfx_blade_swing_1", "sfx_blade_swing_2", "sfx_blade_swing_3", "sfx_blade_swing_4"],
	"hit": ["sfx_blade_hit_1", "sfx_blade_hit_2", "sfx_blade_hit_3", "sfx_blade_hit_4"],
	"step_stone": ["sfx_step_stone_1", "sfx_step_stone_2", "sfx_step_stone_3"],
	"step_grass": ["sfx_step_grass_1", "sfx_step_grass_2", "sfx_step_grass_3"],
	"step_dirt": ["sfx_step_dirt_1", "sfx_step_dirt_2", "sfx_step_dirt_3"],
	"dash": ["sfx_dash_1", "sfx_dash_2"],
}
const POOL_SIZE := 16
const SETTINGS_PATH := "user://eclipsia_audio.cfg"
const DIALOGUE_DUCK_DB := -6.0

var music_state := "off"
var ambience_id := ""
var volumes := {"Music": 0.8, "Ambience": 0.7, "SFX": 0.9, "UI": 0.8}
var muted := false

var _music: AudioStreamPlayer
var _sync: AudioStreamSynchronized
var _stem_db := [-60.0, -60.0, -60.0, -60.0, -60.0]
var _stem_target := [-60.0, -60.0, -60.0, -60.0, -60.0]
var _amb: Array[AudioStreamPlayer] = []
var _amb_active := 0
var _pool: Array[AudioStreamPlayer] = []
var _pool_next := 0
var _cache := {}
var _last_take := {}
var _duck_db := 0.0
var _duck_target := 0.0
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	_rng.randomize()
	ensure_buses()
	_load_settings()
	# Music: one synchronized player, five stems sample-locked.
	_sync = AudioStreamSynchronized.new()
	_sync.stream_count = STEMS.size()
	for i in STEMS.size():
		var path := "res://assets/audio/music/music_west_%s_stem.ogg" % STEMS[i]
		_sync.set_sync_stream(i, load(path))
		_sync.set_sync_stream_volume(i, -60.0)
	_music = AudioStreamPlayer.new()
	_music.name = "MusicStems"
	_music.bus = "Music"
	_music.stream = _sync
	add_child(_music)
	for i in 2:
		var p := AudioStreamPlayer.new()
		p.name = "Ambience%d" % i
		p.bus = "Ambience"
		p.volume_db = -60.0
		add_child(p)
		_amb.append(p)
	for i in POOL_SIZE:
		var p := AudioStreamPlayer.new()
		p.name = "SfxPool%d" % i
		p.bus = "SFX"
		add_child(p)
		_pool.append(p)
	_apply_volumes()


## Idempotent: default_bus_layout.tres is the shipped layout; this is the
## fallback if the layout resource is missing/stale. Master gets a hard
## limiter (ceiling -1 dB); Music gets a compressor sidechained from the
## Telegraph bus so telegraphs/player-hurt duck music automatically.
func ensure_buses() -> void:
	for bus_name in BUSES:
		if AudioServer.get_bus_index(bus_name) == -1:
			AudioServer.add_bus()
			var idx := AudioServer.bus_count - 1
			AudioServer.set_bus_name(idx, bus_name)
			AudioServer.set_bus_send(idx, "Master")
	var master := AudioServer.get_bus_index("Master")
	var has_limiter := false
	for i in AudioServer.get_bus_effect_count(master):
		if AudioServer.get_bus_effect(master, i) is AudioEffectHardLimiter:
			has_limiter = true
	if not has_limiter:
		var lim := AudioEffectHardLimiter.new()
		lim.ceiling_db = -1.0
		lim.pre_gain_db = 0.0
		AudioServer.add_bus_effect(master, lim)
	var music := AudioServer.get_bus_index("Music")
	var has_duck := false
	for i in AudioServer.get_bus_effect_count(music):
		var fx := AudioServer.get_bus_effect(music, i)
		if fx is AudioEffectCompressor and fx.sidechain == "Telegraph":
			has_duck = true
	if not has_duck:
		var comp := AudioEffectCompressor.new()
		comp.threshold = -24.0
		comp.ratio = 6.0
		comp.attack_us = 5000.0
		comp.release_ms = 350.0
		comp.sidechain = "Telegraph"
		AudioServer.add_bus_effect(music, comp)


func set_music_state(state: String, _fade_sec := 1.2) -> void:
	if not STATES.has(state):
		push_warning("EclipsiaAudio: unknown music state " + state)
		return
	music_state = state
	_stem_target = (STATES[state] as Array).duplicate()
	if state != "off" and not _music.playing:
		_music.play()


func set_ambience(id: String) -> void:
	if id == ambience_id:
		return
	ambience_id = id
	var next := 1 - _amb_active
	if AMBIENCE.has(id):
		_amb[next].stream = load(AMBIENCE[id])
		_amb[next].volume_db = -60.0
		_amb[next].play()
	_amb_active = next  # _process crossfades active up, other down/stop


## Dialogue ducking: music -6 dB while a balloon is open (manual, on top
## of the telegraph sidechain). Call false on dialogue close.
func duck_for_dialogue(on: bool) -> void:
	_duck_target = DIALOGUE_DUCK_DB if on else 0.0


func play_sfx(id: String, pitch_jitter := 0.03) -> bool:
	var take := id
	if FAMILIES.has(id):
		var takes: Array = FAMILIES[id]
		take = takes[_rng.randi_range(0, takes.size() - 1)]
		if takes.size() > 1 and take == _last_take.get(id, ""):
			take = takes[(takes.find(take) + 1) % takes.size()]
		_last_take[id] = take
	if not _cache.has(take):
		var path := SFX_DIR + take + ".wav"
		if not ResourceLoader.exists(path):
			push_warning("EclipsiaAudio: missing SFX " + path)
			return false
		_cache[take] = load(path)
	var p := _pool[_pool_next]
	_pool_next = (_pool_next + 1) % POOL_SIZE
	p.stream = _cache[take]
	p.bus = "UI" if take.begins_with("sfx_ui_") or take == "sfx_dialogue_advance" \
		else ("Telegraph" if "telegraph" in take else "SFX")
	p.pitch_scale = 1.0 + _rng.randf_range(-pitch_jitter, pitch_jitter)
	p.play()
	return true


func play_ui(id: String) -> bool:
	return play_sfx(id, 0.0)


## One-call Hook event routing for Lane A: EclipsiaAudio.play_event(
## "hook_bell" / "dialogue_blip" / "save_chime" / "hit:6" /
## "move_started:dodge" / "telegraph_started"). Unknown = silence,
## returns false. Telegraph ids route to Telegraph bus (duck) inside
## play_sfx; dialogue id routes to UI bus there.
func play_event(event: String) -> bool:
	var id := CombatAudioMap.sfx_for(event)
	if id == "":
		return false
	return play_sfx(id)


func set_volume(bus_name: String, linear: float) -> void:
	if volumes.has(bus_name):
		volumes[bus_name] = clampf(linear, 0.0, 1.0)
		_apply_volumes()
		_save_settings()


func set_muted(on: bool) -> void:
	muted = on
	_apply_volumes()
	_save_settings()


func _apply_volumes() -> void:
	for bus_name in volumes:
		var idx := AudioServer.get_bus_index(bus_name)
		if idx == -1:
			continue
		var db := linear_to_db(maxf(volumes[bus_name], 0.0001))
		if bus_name == "Music":
			db += MUSIC_HEADROOM_DB + _duck_db
		AudioServer.set_bus_volume_db(idx, db)
		AudioServer.set_bus_mute(idx, muted or volumes[bus_name] <= 0.001)


func _process(delta: float) -> void:
	var k := 1.0 - exp(-2.2 * delta)  # ~1s stem crossfade, bar-ish at 72 BPM
	for i in STEMS.size():
		_stem_db[i] = lerpf(_stem_db[i], _stem_target[i], k)
		_sync.set_sync_stream_volume(i, _stem_db[i])
	if absf(_duck_db - _duck_target) > 0.01:
		_duck_db = lerpf(_duck_db, _duck_target, 1.0 - exp(-6.0 * delta))
		_apply_volumes()
	for i in _amb.size():
		var p := _amb[i]
		if not p.playing:
			continue
		var target := 0.0 if i == _amb_active and ambience_id != "" else -60.0
		p.volume_db = lerpf(p.volume_db, target, 1.0 - exp(-1.5 * delta))
		if target <= -59.0 and p.volume_db < -55.0:
			p.stop()


func _load_settings() -> void:
	var cfg := ConfigFile.new()
	if cfg.load(SETTINGS_PATH) == OK:
		for bus_name in volumes:
			volumes[bus_name] = float(cfg.get_value("audio", bus_name.to_lower(), volumes[bus_name]))
		muted = bool(cfg.get_value("audio", "muted", false))


func _save_settings() -> void:
	var cfg := ConfigFile.new()
	for bus_name in volumes:
		cfg.set_value("audio", bus_name.to_lower(), volumes[bus_name])
	cfg.set_value("audio", "muted", muted)
	cfg.save(SETTINGS_PATH)


## Mechanical report for tests/QC (not a listening verdict).
func bus_report() -> Dictionary:
	var report := {}
	for bus_name in ["Master"] + BUSES:
		var idx := AudioServer.get_bus_index(bus_name)
		var effects := []
		if idx != -1:
			for i in AudioServer.get_bus_effect_count(idx):
				effects.append(AudioServer.get_bus_effect(idx, i).get_class())
		report[bus_name] = {"index": idx, "effects": effects,
			"volume_db": AudioServer.get_bus_volume_db(idx) if idx != -1 else 0.0}
	report["music_state"] = music_state
	report["stem_target_db"] = _stem_target.duplicate()
	report["duck_target_db"] = _duck_target
	report["pool_size"] = _pool.size()
	return report
