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
## telegraph/hurt/boss-slam cues itself; profiles here are for the
## integrator/AudioDuckController and must not double-duck — see below).
## duck_s (controller-owned profiles only): timed hold emit_event()
## acquires; absent = wiring-owned or no duck.
const EVENTS := {
	&"telegraph_enemy": {"cue": "enemy_frontline_telegraph", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_boss": {"cue": "boss_telegraph_slam", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"elyra_hurt": {"cue": "player_hit", "bus": "SFX", "priority": 1, "cooldown_ms": 80, "duck": &"telegraph"},
	&"elyra_heavy_hurt": {"cue": "player_heavy_hit", "bus": "SFX", "priority": 1, "cooldown_ms": 120, "duck": &"telegraph"},
	&"elyra_death": {"cue": "death_transition", "bus": "SFX", "priority": 1, "cooldown_ms": 500, "duck": &"death", "duck_s": 1.2},
	&"hit_confirm": {"cue": "blade_hit", "bus": "SFX", "priority": 2, "cooldown_ms": 40, "duck": &""},
	&"hit_weakness": {"cue": "weakness_hit", "bus": "SFX", "priority": 2, "cooldown_ms": 60, "duck": &""},
	&"hit_resist": {"cue": "resist_hit", "bus": "SFX", "priority": 2, "cooldown_ms": 60, "duck": &""},
	&"shard_swing": {"cue": "blade_swing", "bus": "SFX", "priority": 3, "cooldown_ms": 40, "duck": &""},
	&"shard_assemble": {"cue": "dual_blades_assembly", "bus": "SFX", "priority": 3, "cooldown_ms": 200, "duck": &""},
	&"dash": {"cue": "dash", "bus": "SFX", "priority": 3, "cooldown_ms": 80, "duck": &""},
	&"ultimate": {"cue": "blade_finisher", "bus": "SFX", "priority": 1, "cooldown_ms": 500, "duck": &"ultimate", "duck_s": 1.2},
	&"sanctuary_heal": {"cue": "sanctuary_heal", "bus": "SFX", "priority": 2, "cooldown_ms": 300, "duck": &""},
	&"sanctuary_resonance": {"cue": "sanctuary_resonance", "bus": "SFX", "priority": 2, "cooldown_ms": 300, "duck": &""},
	&"ui_tap": {"cue": "ui_tap", "bus": "UI", "priority": 5, "cooldown_ms": 30, "duck": &""},
	&"ui_confirm": {"cue": "ui_confirm", "bus": "UI", "priority": 5, "cooldown_ms": 30, "duck": &""},
	&"dialogue_advance": {"cue": "dialogue_advance", "bus": "UI", "priority": 5, "cooldown_ms": 30, "duck": &"dialogue"},
	# Emitted by main_3d (quest beats x3, service change) but previously
	# unregistered: dispatch returned unknown_event and stayed silent.
	&"quest_update": {"cue": "unlock_card", "bus": "UI", "priority": 5, "cooldown_ms": 500, "duck": &""},
	&"interact_confirm": {"cue": "interact_confirm", "bus": "UI", "priority": 5, "cooldown_ms": 80, "duck": &""},
	# --- Cycle 2: every previously emitter-less one-shot cue gets an
	# event (existing 92 cues / 111 files only; no new audio).
	# Per-archetype telegraphs: telegraph_enemy above stays as the
	# legacy generic alias (frontline cue); new callers use these.
	&"telegraph_frontline": {"cue": "enemy_frontline_telegraph", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_rusher": {"cue": "enemy_rusher_telegraph", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_shield": {"cue": "enemy_shield_telegraph", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_swarm": {"cue": "enemy_swarm_telegraph", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_boss_sweep": {"cue": "boss_telegraph_sweep", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	&"telegraph_boss_pool": {"cue": "boss_telegraph_pool", "bus": "SFX", "priority": 0, "cooldown_ms": 50, "duck": &"telegraph"},
	# Cycle16 Q-9 Signature: unique candidate cues, NOT the slam pair.
	# Telegraph is 1.05 s (exact Signature windup); strike is tier 1
	# + priority-duck like boss_slam. Listening NOT RUN.
	&"telegraph_boss_signature": {"cue": "boss_telegraph_signature", "bus": "SFX", "priority": 0, "cooldown_ms": 500, "duck": &"telegraph"},
	&"boss_signature_strike": {"cue": "boss_signature_strike", "bus": "SFX", "priority": 1, "cooldown_ms": 500, "duck": &"telegraph"},
	# Enemy archetype families x alert/attack/hit/defeat (16).
	&"enemy_frontline_alert": {"cue": "enemy_frontline_alert", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"enemy_frontline_attack": {"cue": "enemy_frontline_attack", "bus": "SFX", "priority": 4, "cooldown_ms": 120, "duck": &""},
	&"enemy_frontline_hit": {"cue": "enemy_frontline_hit", "bus": "SFX", "priority": 4, "cooldown_ms": 60, "duck": &""},
	&"enemy_frontline_defeat": {"cue": "enemy_frontline_defeat", "bus": "SFX", "priority": 2, "cooldown_ms": 200, "duck": &""},
	&"enemy_rusher_alert": {"cue": "enemy_rusher_alert", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"enemy_rusher_attack": {"cue": "enemy_rusher_attack", "bus": "SFX", "priority": 4, "cooldown_ms": 120, "duck": &""},
	&"enemy_rusher_hit": {"cue": "enemy_rusher_hit", "bus": "SFX", "priority": 4, "cooldown_ms": 60, "duck": &""},
	&"enemy_rusher_defeat": {"cue": "enemy_rusher_defeat", "bus": "SFX", "priority": 2, "cooldown_ms": 200, "duck": &""},
	&"enemy_shield_alert": {"cue": "enemy_shield_alert", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"enemy_shield_attack": {"cue": "enemy_shield_attack", "bus": "SFX", "priority": 4, "cooldown_ms": 120, "duck": &""},
	&"enemy_shield_hit": {"cue": "enemy_shield_hit", "bus": "SFX", "priority": 4, "cooldown_ms": 60, "duck": &""},
	&"enemy_shield_defeat": {"cue": "enemy_shield_defeat", "bus": "SFX", "priority": 2, "cooldown_ms": 200, "duck": &""},
	&"enemy_swarm_alert": {"cue": "enemy_swarm_alert", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"enemy_swarm_attack": {"cue": "enemy_swarm_attack", "bus": "SFX", "priority": 4, "cooldown_ms": 120, "duck": &""},
	&"enemy_swarm_hit": {"cue": "enemy_swarm_hit", "bus": "SFX", "priority": 4, "cooldown_ms": 60, "duck": &""},
	&"enemy_swarm_defeat": {"cue": "enemy_swarm_defeat", "bus": "SFX", "priority": 2, "cooldown_ms": 200, "duck": &""},
	# Boss set pieces (slam cue also wiring priority-ducks).
	&"boss_rise": {"cue": "boss_rise", "bus": "SFX", "priority": 4, "cooldown_ms": 1000, "duck": &""},
	&"boss_slam": {"cue": "boss_slam", "bus": "SFX", "priority": 4, "cooldown_ms": 150, "duck": &"telegraph"},
	&"boss_sweep": {"cue": "boss_sweep", "bus": "SFX", "priority": 4, "cooldown_ms": 150, "duck": &""},
	&"boss_stagger": {"cue": "boss_stagger", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"boss_defeat": {"cue": "boss_defeat", "bus": "SFX", "priority": 2, "cooldown_ms": 1000, "duck": &""},
	# Dawnbrand skill family.
	&"dawnbrand_cast": {"cue": "dawnbrand_cast", "bus": "SFX", "priority": 4, "cooldown_ms": 200, "duck": &""},
	&"dawnbrand_arc": {"cue": "dawnbrand_arc", "bus": "SFX", "priority": 4, "cooldown_ms": 200, "duck": &""},
	&"dawnbrand_impact": {"cue": "dawnbrand_impact", "bus": "SFX", "priority": 2, "cooldown_ms": 120, "duck": &""},
	&"dawnbrand_ready": {"cue": "dawnbrand_ready", "bus": "SFX", "priority": 4, "cooldown_ms": 500, "duck": &""},
	# Sanctuary services + gate/repair/save/progression.
	&"sanctuary_cleanse": {"cue": "sanctuary_cleanse", "bus": "SFX", "priority": 4, "cooldown_ms": 500, "duck": &""},
	&"sanctuary_secured": {"cue": "sanctuary_secured", "bus": "SFX", "priority": 4, "cooldown_ms": 500, "duck": &""},
	&"sanctuary_menu_open": {"cue": "sanctuary_menu_open", "bus": "SFX", "priority": 4, "cooldown_ms": 150, "duck": &""},
	&"sanctuary_menu_close": {"cue": "sanctuary_menu_close", "bus": "SFX", "priority": 4, "cooldown_ms": 150, "duck": &""},
	&"sanctuary_repair_confirm": {"cue": "sanctuary_repair_confirm", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"gate_resonance_open": {"cue": "gate_resonance_open", "bus": "SFX", "priority": 4, "cooldown_ms": 500, "duck": &""},
	&"gate_resonance_denied": {"cue": "gate_resonance_denied", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"repair_start": {"cue": "repair_start", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"repair_complete": {"cue": "repair_complete", "bus": "SFX", "priority": 4, "cooldown_ms": 500, "duck": &""},
	&"repair_denied": {"cue": "repair_denied", "bus": "SFX", "priority": 4, "cooldown_ms": 300, "duck": &""},
	&"save_confirm": {"cue": "save_confirm", "bus": "UI", "priority": 5, "cooldown_ms": 500, "duck": &""},
	&"pickup_material": {"cue": "pickup_material", "bus": "SFX", "priority": 4, "cooldown_ms": 80, "duck": &""},
	&"low_hp_warn": {"cue": "low_hp_warn", "bus": "SFX", "priority": 2, "cooldown_ms": 1000, "duck": &""},
	&"level_up": {"cue": "level_up", "bus": "SFX", "priority": 4, "cooldown_ms": 500, "duck": &""},
	&"analysis_complete": {"cue": "analysis_complete", "bus": "UI", "priority": 5, "cooldown_ms": 500, "duck": &""},
	# Combat/movement feedback + UI remainder.
	&"shield_block": {"cue": "shield_block", "bus": "SFX", "priority": 4, "cooldown_ms": 80, "duck": &""},
	&"stagger_break": {"cue": "stagger_break", "bus": "SFX", "priority": 2, "cooldown_ms": 200, "duck": &""},
	&"landing": {"cue": "landing", "bus": "SFX", "priority": 4, "cooldown_ms": 150, "duck": &""},
	&"skid": {"cue": "skid", "bus": "SFX", "priority": 4, "cooldown_ms": 200, "duck": &""},
	&"interact_prompt": {"cue": "interact_prompt", "bus": "UI", "priority": 5, "cooldown_ms": 300, "duck": &""},
	&"ui_cancel": {"cue": "ui_cancel", "bus": "UI", "priority": 5, "cooldown_ms": 50, "duck": &""},
	&"ui_denied": {"cue": "ui_denied", "bus": "UI", "priority": 5, "cooldown_ms": 50, "duck": &""},
	&"ui_choice": {"cue": "ui_choice", "bus": "UI", "priority": 5, "cooldown_ms": 50, "duck": &""},
	&"ui_skip": {"cue": "ui_skip", "bus": "UI", "priority": 5, "cooldown_ms": 50, "duck": &""},
	# Footsteps (SurfaceResponse may route through these;
	# step_wood has no surface tag yet — event ready for it).
	&"step_stone": {"cue": "step_stone", "bus": "SFX", "priority": 4, "cooldown_ms": 50, "duck": &""},
	&"step_grass": {"cue": "step_grass", "bus": "SFX", "priority": 4, "cooldown_ms": 50, "duck": &""},
	&"step_marble": {"cue": "step_marble", "bus": "SFX", "priority": 4, "cooldown_ms": 50, "duck": &""},
	&"step_dirt": {"cue": "step_dirt", "bus": "SFX", "priority": 4, "cooldown_ms": 50, "duck": &""},
	&"step_ford": {"cue": "step_ford", "bus": "SFX", "priority": 4, "cooldown_ms": 50, "duck": &""},
	&"step_wood": {"cue": "step_wood", "bus": "SFX", "priority": 4, "cooldown_ms": 50, "duck": &""},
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
## Death duck total on Music (tuning proposal, ear NOT RUN): the
## controller death profile alone. death_transition is deliberately
## NOT a wiring priority-duck cue any more — profile (-10) + wiring
## (-5) stacked to -15 dB, then stepped up to -10 when the 0.7 s
## priority window expired mid-respawn. validate() pins both halves.
const DEATH_MUSIC_DUCK_DB := -10.0
## Game archetype (Combat3DRemnantDummy.ARCHETYPES) -> cue family.
## The pack was authored frontline/rusher/shield/swarm; the game
## spawns frontline/rusher/caster/bruiser/boss. Provisional alias by
## elimination so every archetype keeps a distinct telegraph identity
## (bruiser=heavy/armoured -> shield; caster -> swarm, the remaining
## family). Dedicated caster/bruiser cues need asset approval; ear
## check owed (listening NOT RUN). shield/swarm stay identity-mapped
## for future archetypes of those names.
const ARCHETYPE_CUE_FAMILY := {
	&"frontline": &"frontline", &"rusher": &"rusher",
	&"caster": &"swarm", &"bruiser": &"shield",
	&"shield": &"shield", &"swarm": &"swarm"}
const ENEMY_VERBS: Array[StringName] = [&"alert", &"attack", &"hit",
	&"defeat", &"telegraph"]
const BOSS_EVENTS := {
	&"rise": &"boss_rise", &"slam": &"boss_slam",
	&"sweep": &"boss_sweep", &"stagger": &"boss_stagger",
	&"defeat": &"boss_defeat",
	&"telegraph_slam": &"telegraph_boss",
	&"telegraph_sweep": &"telegraph_boss_sweep",
	&"telegraph_pool": &"telegraph_boss_pool",
	&"telegraph_signature": &"telegraph_boss_signature",
	&"signature_strike": &"boss_signature_strike"}

var _last_ms: Dictionary = {}


static func has_event(event: StringName) -> bool:
	return EVENTS.has(event)


static func cue_for(event: StringName) -> String:
	return String((EVENTS.get(event, {}) as Dictionary).get("cue", ""))


## Event for one enemy archetype + verb, or &"" when unknown (never a
## silent frontline default: a wrong telegraph identity is a data
## bug). Boss is not an enemy family here — use boss_event().
static func enemy_event(archetype: StringName,
		verb: StringName) -> StringName:
	var family := StringName(ARCHETYPE_CUE_FAMILY.get(archetype, &""))
	if family == &"" or not ENEMY_VERBS.has(verb):
		return &""
	var event := StringName("telegraph_" + String(family)) \
		if verb == &"telegraph" \
		else StringName("enemy_%s_%s" % [family, verb])
	return event if EVENTS.has(event) else &""


static func boss_event(verb: StringName) -> StringName:
	return StringName(BOSS_EVENTS.get(verb, &""))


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
		# duck_s: timed hold for controller-owned profiles only.
		# Wiring-owned (dialogue/telegraph) ducks are timed inside
		# AudioWiring; a duck_s there would promise a second timer.
		var duck_s := float(e.get("duck_s", 0.0))
		if duck != &"" and DUCK_PROFILES.has(duck):
			var wiring_owned := bool(
				(DUCK_PROFILES[duck] as Dictionary).get(
					"wiring_owned", false))
			if wiring_owned and duck_s != 0.0:
				failures.append(
					"event %s duck_s on wiring-owned duck" % event)
			if not wiring_owned and (duck_s <= 0.0 or duck_s > 10.0):
				failures.append(
					"event %s controller duck_s out of range" % event)
	# Coverage: every one-shot cue is reachable from >=1 event and
	# every looping cue from the music/ambience maps. A cue with no
	# emitter path is how 68 files sat unwired (cycle D) — fail loud.
	var covered := {}
	for event: StringName in EVENTS:
		covered[String((EVENTS[event] as Dictionary)["cue"])] = true
	for cue: String in AudioWiring.CUES:
		if AudioWiring.MUSIC_CUES.has(cue) \
				or AudioWiring.AMBIENCE_CUES.has(cue):
			continue
		if not covered.has(cue):
			failures.append("one-shot cue has no event: " + cue)
	# Q-9 Signature uniqueness guard (cycle16): the Signature must
	# never silently fall back to the ordinary slam pair again.
	if cue_for(&"telegraph_boss_signature") == cue_for(&"telegraph_boss") \
			or cue_for(&"telegraph_boss_signature") == "":
		failures.append("signature telegraph cue not unique")
	if cue_for(&"boss_signature_strike") == cue_for(&"boss_slam") \
			or cue_for(&"boss_signature_strike") == "":
		failures.append("signature strike cue not unique")
	if boss_event(&"telegraph_signature") != &"telegraph_boss_signature" \
			or boss_event(&"signature_strike") != &"boss_signature_strike":
		failures.append("signature boss verbs unresolved")
	# Death double-duck guard (see DEATH_MUSIC_DUCK_DB).
	if AudioWiring.is_priority_duck_cue(cue_for(&"elyra_death")):
		failures.append("death cue priority-ducks: double-duck")
	if not is_equal_approx(float(
			(DUCK_PROFILES[&"death"] as Dictionary).get("Music", 0.0)),
			DEATH_MUSIC_DUCK_DB):
		failures.append("death profile Music != DEATH_MUSIC_DUCK_DB")
	# Alias tables must resolve to registered events.
	for archetype: StringName in ARCHETYPE_CUE_FAMILY:
		for verb: StringName in ENEMY_VERBS:
			if enemy_event(archetype, verb) == &"":
				failures.append("enemy_event unresolved: %s/%s" % [
					archetype, verb])
	for verb: StringName in BOSS_EVENTS:
		if not EVENTS.has(boss_event(verb)):
			failures.append("boss_event unresolved: " + String(verb))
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


## Emitter API for gameplay callers: dispatch + acquire the event's
## controller-owned duck (ultimate/death, timed by duck_s) in one
## call, so no call site can play the cue and forget the duck — or
## acquire it twice. Wiring-owned ducks (dialogue/telegraph) are
## never acquired here. Result adds duck_acquired. Callers that
## still dispatch() directly keep the old contract (result["duck"]
## is theirs to acquire); do not do both for one event.
func emit_event(event: StringName, wiring: AudioWiring,
		duck_controller: AudioDuckController = null,
		now_ms: int = -1) -> Dictionary:
	var result := dispatch(event, wiring, now_ms)
	result["duck_acquired"] = false
	if not bool(result["ok"]) or duck_controller == null:
		return result
	var profile := StringName(result.get("duck", &""))
	var p: Dictionary = DUCK_PROFILES.get(profile, {})
	if p.is_empty() or bool(p.get("wiring_owned", false)):
		return result
	var duck_s := float((EVENTS[event] as Dictionary).get("duck_s", 0.0))
	result["duck_acquired"] = duck_controller.acquire(profile, duck_s)
	return result


## emit_event for one enemy archetype/verb (alert/attack/hit/defeat/
## telegraph). Unknown archetype/verb fails as unknown_event.
func emit_enemy(archetype: StringName, verb: StringName,
		wiring: AudioWiring,
		duck_controller: AudioDuckController = null,
		now_ms: int = -1) -> Dictionary:
	var event := enemy_event(archetype, verb)
	if event == &"":
		event_suppressed.emit(event, "unknown_enemy_event")
		return {"ok": false, "cue": "", "duck": &"",
			"duck_acquired": false, "reason": "unknown_enemy_event"}
	return emit_event(event, wiring, duck_controller, now_ms)


## emit_event for a boss verb (rise/slam/sweep/stagger/defeat/
## telegraph_slam/telegraph_sweep/telegraph_pool/
## telegraph_signature/signature_strike).
func emit_boss(verb: StringName, wiring: AudioWiring,
		duck_controller: AudioDuckController = null,
		now_ms: int = -1) -> Dictionary:
	var event := boss_event(verb)
	if event == &"":
		event_suppressed.emit(event, "unknown_boss_event")
		return {"ok": false, "cue": "", "duck": &"",
			"duck_acquired": false, "reason": "unknown_boss_event"}
	return emit_event(event, wiring, duck_controller, now_ms)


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
