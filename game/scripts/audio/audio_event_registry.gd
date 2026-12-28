class_name AudioEventRegistry
extends RefCounted
## Gameplay-event -> cue registry over AudioWiring (Playbook 14 §5/§10.2:
## gameplay sends events, never file paths). AudioWiring already owns
## buses (Music/SFX/UI/Ambience->Master, limiter -1dB), cue files, pool,
## music/ambience crossfade and dialogue+priority ducking; this layer adds
## the event table, priority/cooldown stacking guard (§5.4: identical
## family retrigger <30-50ms collapses), music-state map and duck profiles.
## Listening/mix verdict NOT RUN.

signal event_dispatched(event: StringName, cue: String)
signal event_suppressed(event: StringName, reason: String)

## priority: lower wins voice stealing (14 §5.4). cooldown_ms: stack guard.
## duck: profile name in DUCK_PROFILES or &"" (AudioWiring priority-ducks
## telegraph/hurt/death cues itself; profiles here are for the integrator/
## AudioDuckController and must not double-duck the same bus — see below).
const EVENTS := {
	&"telegraph_enemy": {"cue": "enemy_frontline_telegraph", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_boss": {"cue": "boss_telegraph_slam", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"elyra_hurt": {"cue": "player_hit", "bus": "SFX", "priority": 1, "cooldown_ms": 80, "duck": &"telegraph"},
	&"elyra_heavy_hurt": {"cue": "player_heavy_hit", "bus": "SFX", "priority": 1, "cooldown_ms": 120, "duck": &"telegraph"},
	&"elyra_death": {"cue": "death_transition", "bus": "SFX", "priority": 1, "cooldown_ms": 500, "duck": &"death"},
	&"hit_confirm": {"cue": "blade_hit", "bus": "SFX", "priority": 2, "cooldown_ms": 40, "duck": &""},
	&"hit_weakness": {"cue": "weakness_hit", "bus": "SFX", "priority": 2, "cooldown_ms": 60, "duck": &""},
	&"hit_resist": {"cue": "resist_hit", "bus": "SFX", "priority": 2, "cooldown_ms": 60, "duck": &""},
	&"shard_swing": {"cue": "blade_swing", "bus": "SFX", "priority": 3, "cooldown_ms": 40, "duck": &""},
	&"shard_assemble": {"cue": "dual_blades_assembly", "bus": "SFX", "priority": 3, "cooldown_ms": 200, "duck": &""},
	&"dash": {"cue": "dash", "bus": "SFX", "priority": 3, "cooldown_ms": 80, "duck": &""},
	&"ultimate": {"cue": "blade_finisher", "bus": "SFX", "priority": 1, "cooldown_ms": 500, "duck": &"ultimate"},
	&"sanctuary_heal": {"cue": "sanctuary_heal", "bus": "SFX", "priority": 2, "cooldown_ms": 300, "duck": &""},
	&"sanctuary_resonance": {"cue": "sanctuary_resonance", "bus": "SFX", "priority": 2, "cooldown_ms": 300, "duck": &""},
	&"ui_tap": {"cue": "ui_tap", "bus": "UI", "priority": 5, "cooldown_ms": 30, "duck": &""},
	&"ui_confirm": {"cue": "ui_confirm", "bus": "UI", "priority": 5, "cooldown_ms": 30, "duck": &""},
	&"dialogue_advance": {"cue": "dialogue_advance", "bus": "UI", "priority": 5, "cooldown_ms": 30, "duck": &"dialogue"},
	# Emitted by main_3d (quest beats x3, service change) but previously
	# unregistered: dispatch returned unknown_event and stayed silent.
	&"quest_update": {"cue": "unlock_card", "bus": "UI", "priority": 5, "cooldown_ms": 500, "duck": &""},
	&"interact_confirm": {"cue": "interact_confirm", "bus": "UI", "priority": 5, "cooldown_ms": 80, "duck": &""},
}
## Music state (14 §3.2) -> looping cue; ambience zone -> looping cue.
const MUSIC_STATES := {&"explore": "music_explore", &"combat": "music_combat",
	&"sanctuary": "music_sanctuary", &"boss": "music_boss", &"close": "music_close"}
const AMBIENCE_ZONES := {&"battlefield": "amb_battlefield", &"briarford": "amb_briarford",
	&"road_ruins": "amb_road_ruins", &"aldenmere": "amb_aldenmere",
	&"interior_hearth": "amb_interior_hearth", &"interior_night": "amb_interior_night",
	&"corruption_pool": "amb_corruption_pool", &"sanctuary_hum": "amb_sanctuary_hum"}
## Duck profiles (14 §5.3 proposals, tune by ear). Offsets are bus-level
## ADDITIONS for AudioDuckController. dialogue/telegraph already duck the
## music *player* inside AudioWiring (-8/-5 dB): applying those two profiles
## at bus level too would double-duck, so they are marked wiring_owned and
## the controller refuses them. ultimate/pause/death are controller-owned.
const DUCK_PROFILES := {
	&"dialogue": {"Music": -8.0, "attack_s": 0.4, "release_s": 1.0, "wiring_owned": true},
	&"telegraph": {"Music": -5.0, "attack_s": 0.05, "release_s": 0.7, "wiring_owned": true},
	&"ultimate": {"Ambience": -3.0, "attack_s": 0.1, "release_s": 0.8, "wiring_owned": false},
	&"pause": {"Music": -6.0, "Ambience": -12.0, "SFX": -12.0, "attack_s": 0.2, "release_s": 0.4, "wiring_owned": false},
	&"death": {"Music": -10.0, "Ambience": -8.0, "attack_s": 0.3, "release_s": 1.5, "wiring_owned": false},
}
const MAX_STACK_DUCK_DB := -14.0 ## stacked profiles never bury the mix

var _last_ms: Dictionary = {}


static func has_event(event: StringName) -> bool:
	return EVENTS.has(event)


static func cue_for(event: StringName) -> String:
	return String((EVENTS.get(event, {}) as Dictionary).get("cue", ""))


## Every event/music/ambience cue must exist in AudioWiring, on a known bus,
## with a known duck profile. Unknown = failure, never silent default.
static func validate() -> Dictionary:
	var failures: Array[String] = []
	for event: StringName in EVENTS:
		var e: Dictionary = EVENTS[event]
		if not AudioWiring.CUES.has(String(e["cue"])):
			failures.append("event %s cue missing: %s" % [event, e["cue"]])
		if not AudioWiring.BUSES.has(String(e["bus"])):
			failures.append("event %s bus unknown: %s" % [event, e["bus"]])
		elif AudioWiring.bus_for_cue(String(e["cue"])) != String(e["bus"]):
			# Registry bus was previously decorative: play_cue routed by
			# cue prefix, so a mismatch silently played on the wrong bus.
			failures.append("event %s bus %s != routed bus %s" % [event,
				e["bus"], AudioWiring.bus_for_cue(String(e["cue"]))])
		if AudioWiring.MUSIC_CUES.has(String(e["cue"])) \
				or AudioWiring.AMBIENCE_CUES.has(String(e["cue"])):
			failures.append("event %s cue is a looping channel cue" % event)
		if int(e["priority"]) != AudioWiring.cue_priority(String(e["cue"])):
			failures.append("event %s priority %s != cue priority %s" % [
				event, e["priority"],
				AudioWiring.cue_priority(String(e["cue"]))])
		if int(e["cooldown_ms"]) < 30 or int(e["cooldown_ms"]) > 1000:
			failures.append("event %s cooldown out of range" % event)
		var duck := StringName(e["duck"])
		if duck != &"" and not DUCK_PROFILES.has(duck):
			failures.append("event %s duck unknown: %s" % [event, duck])
	for state: StringName in MUSIC_STATES:
		if not AudioWiring.MUSIC_CUES.has(String(MUSIC_STATES[state])):
			failures.append("music state %s not a music cue" % state)
	for zone: StringName in AMBIENCE_ZONES:
		if not AudioWiring.AMBIENCE_CUES.has(String(AMBIENCE_ZONES[zone])):
			failures.append("ambience zone %s not an ambience cue" % zone)
	for profile: StringName in DUCK_PROFILES:
		var d: Dictionary = DUCK_PROFILES[profile]
		if float(d.get("attack_s", 0.0)) <= 0.0 \
				or float(d.get("release_s", 0.0)) <= 0.0:
			failures.append("duck %s timing not positive" % profile)
		for key: String in d:
			if key in ["attack_s", "release_s", "wiring_owned"]:
				continue
			if not AudioWiring.BUSES.has(key):
				failures.append("duck %s bus unknown: %s" % [profile, key])
			elif float(d[key]) > 0.0:
				failures.append("duck %s boosts %s" % [profile, key])
	return {"ok": failures.is_empty(), "failures": failures,
		"events": EVENTS.size(), "listening": "NOT RUN"}


## Stacked bus offset for a set of active profiles, capped per bus.
static func stacked_offset_db(profiles: Array, bus: String) -> float:
	var total := 0.0
	for p: StringName in profiles:
		total += float((DUCK_PROFILES.get(p, {}) as Dictionary).get(bus, 0.0))
	return maxf(total, MAX_STACK_DUCK_DB)


## Dispatch one event through wiring. now_ms injectable for deterministic
## tests; -1 uses the real clock. Returns {ok, cue, duck, reason}.
func dispatch(event: StringName, wiring: AudioWiring, now_ms: int = -1) -> Dictionary:
	if not EVENTS.has(event):
		event_suppressed.emit(event, "unknown_event")
		return {"ok": false, "cue": "", "duck": &"", "reason": "unknown_event"}
	var e: Dictionary = EVENTS[event]
	var now := Time.get_ticks_msec() if now_ms < 0 else now_ms
	if now - int(_last_ms.get(event, -100000)) < int(e["cooldown_ms"]):
		event_suppressed.emit(event, "cooldown")
		return {"ok": false, "cue": String(e["cue"]), "duck": &"", "reason": "cooldown"}
	if wiring == null or not wiring.play_cue(String(e["cue"])):
		event_suppressed.emit(event, "cue_unavailable")
		return {"ok": false, "cue": String(e["cue"]), "duck": &"", "reason": "cue_unavailable"}
	_last_ms[event] = now
	event_dispatched.emit(event, String(e["cue"]))
	return {"ok": true, "cue": String(e["cue"]), "duck": StringName(e["duck"]),
		"bus": String(e["bus"]), "priority": int(e["priority"]), "reason": ""}


func set_music_state(state: StringName, wiring: AudioWiring,
		fade_s: float = AudioWiring.DEFAULT_FADE_SECONDS) -> bool:
	if wiring == null or not MUSIC_STATES.has(state):
		return false
	return wiring.play_music(String(MUSIC_STATES[state]), fade_s)


func set_ambience_zone(zone: StringName, wiring: AudioWiring,
		fade_s: float = AudioWiring.DEFAULT_FADE_SECONDS) -> bool:
	if wiring == null or not AMBIENCE_ZONES.has(zone):
		return false
	return wiring.play_ambience(String(AMBIENCE_ZONES[zone]), fade_s)
