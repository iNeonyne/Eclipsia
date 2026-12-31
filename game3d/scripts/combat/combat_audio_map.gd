class_name CombatAudioMap
extends RefCounted
## Lane D: combat event -> existing EclipsiaAudio hooks (candidate).
## Pure mapping, no playback: caller routes sfx via play_sfx()/play_ui()
## (telegraph ids already route to the Telegraph bus + sidechain duck)
## and music via set_music_state(). Unknown events map to silence,
## never to a guessed sound. Ids verified against audio_manager.gd
## FAMILIES + assets/audio/sfx on 2026-12-31.

const EVENT_SFX := {
	"move_started:light1": "swing",
	"move_started:light2": "swing",
	"move_started:light3": "swing",
	"move_started:heavy": "swing",
	"move_started:shard_dash": "dash",
	"move_started:dodge": "dash",
	"telegraph_started": "sfx_enemy_frontline_telegraph",
	"blocked": "sfx_interact_confirm",
	"perfect_parry": "sfx_dawnbrand_ready",
	"enemy_broken": "sfx_dawnbrand_ready",
	"enemy_down": "hit",
	"player_down": "hit",
	"quest_complete": "sfx_save_confirm",
	"reward_granted": "sfx_dawnbrand_ready",
	"saved": "sfx_save_confirm",
	# Chapter 1 Hook named events (Lane D). Bell is a candidate stub
	# synth (ours, free); dialogue/save reuse existing candidate ids.
	"hook_bell": "sfx_hook_bell",
	"bell": "sfx_hook_bell",
	"dialogue_blip": "sfx_dialogue_advance",
	"dialogue_advance": "sfx_dialogue_advance",
	"save_chime": "sfx_save_confirm",
	"dodge": "dash",
	"hit": "hit",
	"telegraph": "sfx_enemy_frontline_telegraph",
}


static func sfx_for(event: String) -> String:
	if event.begins_with("hit:") or event.begins_with("player_hurt:"):
		return "hit"
	return str(EVENT_SFX.get(event, ""))


## Music state for an encounter context; "" = leave music unchanged.
static func music_for(context: String) -> String:
	match context:
		"field_fight":
			return "combat"
		"remnant_boss":
			return "boss"
		"hearth":
			return "sanctuary"
		"town", "explore":
			return "explore"
		"dialogue_close":
			return "close"
	return ""
