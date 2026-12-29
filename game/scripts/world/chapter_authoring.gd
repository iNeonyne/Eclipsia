class_name ChapterAuthoring
extends RefCounted
## Cycle4 integrator: authored Ch3-12 quest/enemy wiring DATA only.
## Cycle5: trigger points per beat wired in main (zone beats fire on
## entry, talk/collect/deliver on interact, defeat via enemy death
## with a zone fallback at the boss post if killed out of order).
## Beats are the story-bible outline (02_STORY_BIBLE three-arc);
## no dialogue text (unauthorised past Ch1), no new canon, no new
## character models: enemies reuse Combat3DRemnantDummy archetypes
## (frontline/rusher/caster/bruiser/boss), bosses are flag beats on
## the boss archetype until cast models land. Positions sit in the
## ModelStreaming compass regions. Main spawns only the save's
## current chapter (plus RegionAuthoring Ch1/Ch2), so later chapters
## cost nothing resident early. Flag order = beat order; advance()
## is idempotent/order-enforced like Chapter3Quest, close rolls
## chapter+1 (Ch12 close sets chapter 13 = epilogue, no Ch13 beats).

const ORIGINS := {
	3: Vector3(-190, 0, 190), 4: Vector3(0, 0, 380),
	5: Vector3(24, 0, 380), 6: Vector3(380, 0, 0),
	7: Vector3(0, 0, -380), 8: Vector3(24, 0, -380),
	9: Vector3(190, 0, 190), 10: Vector3(380, 0, 24),
	11: Vector3(190, 0, -190), 12: Vector3(214, 0, -190),
}
## chapter -> {title, region, beats:[[flag,type]...],
##   enemies:[[id,archetype,dx,dz,quest_flag]...]}
## Types from Chapter3Quest.OBJECTIVE_TYPES. Canon guards encoded:
## Ch3 Ashwing survived (never defeat), Ch8 no boss, Ch9 Corvin
## lives (defeat = boss fight won, flag name says confined),
## Ch10 Ashkar is the one normal god killed, Ch12 order
## refuse-mimic -> reveal -> kill/free -> absorb -> lose powers.
const CHAPTERS := {
	3: {"title": "What the Dead Leave", "region": "ch3", "beats": [
		["flag_ch3_scouts_named_elyra", "talk"],
		["flag_ch3_severance_limit_shown", "survive"],
		["flag_ch3_sanctuary_cleansed", "cleanse"],
		["flag_ch3_ashwing_arena_entered", "reach"],
		["flag_ch3_nia_shield_death", "survive"],
		["flag_ch3_entity_noticed_crystals_destabilised", "survive"],
		["flag_ch3_ashwing_survived", "survive"],
		["flag_ch3_close_done", "reach"]],
		"enemies": [["ch3_ashwing", "boss", 18, 0,
			"flag_ch3_ashwing_survived"],
			["ch3_pool_rusher", "rusher", -8, 6, ""],
			["ch3_pool_caster", "caster", -12, -6, ""]]},
	4: {"title": "Kingdom of Dust", "region": "south", "beats": [
		["flag_ch4_south_arrived", "reach"],
		["flag_ch4_pip_refuses_debt", "talk"],
		["flag_ch4_maren_leaves", "talk"],
		["flag_ch4_umbral_lance_unlocked", "collect"],
		["flag_ch4_thornmother_freed", "defeat"],
		["flag_ch4_close_done", "reach"]],
		"enemies": [["ch4_thornmother", "boss", 20, 0,
			"flag_ch4_thornmother_freed"],
			["ch4_dust_frontline", "frontline", -10, 8, ""],
			["ch4_dust_rusher", "rusher", -14, -8, ""]]},
	5: {"title": "The Ember Remnant", "region": "south", "beats": [
		["flag_ch5_hunt_sign_found", "collect"],
		["flag_ch5_aegis_bloom_unlocked", "collect"],
		["flag_ch5_ember_remnant_defeated", "defeat"],
		["flag_ch5_made_to_kill_a_god", "talk"],
		["flag_ch5_seraphine_clue", "reach"],
		["flag_ch5_close_done", "reach"]],
		"enemies": [["ch5_ember_remnant", "boss", 18, 4,
			"flag_ch5_ember_remnant_defeated"],
			["ch5_ash_bruiser", "bruiser", -8, -8, ""],
			["ch5_ash_caster", "caster", -12, 8, ""]]},
	6: {"title": "Fortresses of Stone", "region": "east", "beats": [
		["flag_ch6_selene_dead_drop", "collect"],
		["flag_ch6_stoneheart_guard_unlocked", "collect"],
		["flag_ch6_drowned_counterweight_defeated", "defeat"],
		["flag_ch6_stormstep_unlocked", "collect"],
		["flag_ch6_maren_letter_received", "collect"],
		["flag_ch6_close_done", "reach"]],
		"enemies": [["ch6_drowned_counterweight", "boss", 20, 0,
			"flag_ch6_drowned_counterweight_defeated"],
			["ch6_lift_frontline", "frontline", -10, 6, ""],
			["ch6_gallery_rusher", "rusher", 6, -12, ""]]},
	7: {"title": "The Frozen Archive", "region": "north", "beats": [
		["flag_ch7_archive_reached", "reach"],
		["flag_ch7_frostveil_unlocked", "collect"],
		["flag_ch7_morvain_killed", "defeat"],
		["flag_ch7_thaw_begins", "reach"],
		["flag_ch7_maren_page_found", "collect"],
		["flag_ch7_close_done", "reach"]],
		"enemies": [["ch7_morvain", "boss", 18, 0,
			"flag_ch7_morvain_killed"],
			["ch7_archive_caster", "caster", -10, -8, ""],
			["ch7_archive_frontline", "frontline", -14, 8, ""]]},
	8: {"title": "The Inland Sea / Eclipse Memory", "region": "north",
		"beats": [
		["flag_ch8_shore_reached", "reach"],
		["flag_ch8_tidebound_recall_unlocked", "collect"],
		["flag_ch8_echo_trial_endured", "survive"],
		["flag_ch8_eclipse_requiem_unlocked", "collect"],
		["flag_ch8_aurelith_fragment", "collect"],
		["flag_ch8_nia_voice_refused", "survive"],
		["flag_ch8_close_done", "reach"]],
		"enemies": [["ch8_echo_frontline", "frontline", -10, 6, ""],
			["ch8_echo_caster", "caster", 8, -10, ""]]}, # no boss, canon
	9: {"title": "The Hollow Choir", "region": "ch9", "beats": [
		["flag_ch9_grave_name_chosen_again", "reach"],
		["flag_ch9_maren_returned_confessed", "talk"],
		["flag_ch9_corvin_defeated_confined", "defeat"],
		["flag_ch9_vey_refuses_hunt_order", "talk"],
		["flag_ch9_selene_takes_power", "talk"],
		["flag_ch9_close_done", "reach"]],
		"enemies": [["ch9_corvin", "boss", 20, 0,
			"flag_ch9_corvin_defeated_confined"],
			["ch9_choir_caster", "caster", -10, 8, ""],
			["ch9_choir_bruiser", "bruiser", -14, -8, ""]]},
	10: {"title": "The Dragon's Terms", "region": "east", "beats": [
		["flag_ch10_nia_shape_refused", "survive"],
		["flag_ch10_kaizhar_terms_met", "talk"],
		["flag_ch10_pass_reopened", "reach"],
		["flag_ch10_ashkar_killed", "defeat"],
		["flag_ch10_forges_colder", "reach"],
		["flag_ch10_close_done", "reach"]],
		"enemies": [["ch10_ashkar", "boss", 20, 0,
			"flag_ch10_ashkar_killed"],
			["ch10_gate_frontline", "frontline", -10, 6, ""],
			["ch10_gate_rusher", "rusher", -14, -6, ""]]},
	11: {"title": "Capital of Ruin", "region": "center", "beats": [
		["flag_ch11_center_reached", "reach"],
		["flag_ch11_vexara_refused", "talk"],
		["flag_ch11_thalor_killed", "defeat"],
		["flag_ch11_serve_table", "deliver"],
		["flag_ch11_open_heart_gate", "reach"],
		["flag_ch11_close_done", "reach"]],
		"enemies": [["ch11_thalor", "boss", 20, 0,
			"flag_ch11_thalor_killed"],
			["ch11_rift_caster", "caster", -10, -8, ""],
			["ch11_rift_bruiser", "bruiser", -14, 8, ""]]},
	12: {"title": "Corpse of God / Eclipsia", "region": "center",
		"beats": [
		["flag_ch12_aevon_mimic_refused", "survive"],
		["flag_ch12_creator_revealed", "talk"],
		["flag_ch12_aevon_freed", "defeat"],
		["flag_ch12_corruption_absorbed", "cleanse"],
		["flag_ch12_powers_lost", "survive"],
		["flag_ch12_close_done", "reach"]],
		"enemies": [["ch12_corpse_of_god", "boss", 22, 0,
			"flag_ch12_aevon_freed"],
			["ch12_anchor_caster", "caster", -10, 8, ""],
			["ch12_anchor_frontline", "frontline", -14, -8, ""]]},
}


static func beats(chapter: int) -> Array:
	return (CHAPTERS.get(chapter, {}) as Dictionary).get("beats", [])


static func next_flag(state: Dictionary) -> String:
	var chapter := int(state.get("chapter", 1))
	var flags: Dictionary = state.get("quest_flags", {})
	for beat: Array in beats(chapter):
		if not bool(flags.get(String(beat[0]), false)):
			return String(beat[0])
	return ""


## Order-enforced, idempotent; wrong chapter/skip refused. Enemy
## defeat beats fire through here too (quest_flag on the spawn).
static func advance(state: Dictionary, flag: String) -> Dictionary:
	var chapter := int(state.get("chapter", 1))
	if not CHAPTERS.has(chapter):
		return {"ok": false, "reason": "no_authored_chapter"}
	if typeof(state.get("quest_flags")) != TYPE_DICTIONARY:
		state["quest_flags"] = {}
	var flags: Dictionary = state["quest_flags"]
	if bool(flags.get(flag, false)):
		return {"ok": true, "reason": "already_set"}
	if next_flag(state) != flag:
		return {"ok": false, "reason": "out_of_order",
			"expected": next_flag(state), "flag": flag}
	flags[flag] = true
	if flag.ends_with("_close_done"):
		state["chapter"] = chapter + 1
	return {"ok": true, "reason": "", "chapter": int(state["chapter"])}


## Spawn rows in RegionAuthoring shape for one chapter ({} = none).
static func spawns_for_chapter(chapter: int) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	if not CHAPTERS.has(chapter):
		return out
	var origin: Vector3 = ORIGINS[chapter]
	for e: Array in CHAPTERS[chapter]["enemies"]:
		out.append({"id": String(e[0]),
			"region": String(CHAPTERS[chapter]["region"]),
			"archetype": String(e[1]),
			"pos": origin + Vector3(float(e[2]), 0, float(e[3])),
			"quest_event": "", "quest_flag": String(e[4]),
			"chapter": chapter,
			"aggro_radius": 14.0 if String(e[1]) == "boss" else 12.0,
			"leash_radius": 22.0})
	return out


## Beat type -> trigger kind. Zone = entry fires; interact = verb
## offered, explicit action fires (Ch2 authored pattern); defeat =
## enemy death owns it, zone fallback only if it is the next beat.
const TRIGGER_KINDS := {"reach": "zone", "cleanse": "zone",
		"survive": "zone", "talk": "interact", "collect": "interact",
		"deliver": "interact", "defeat": "defeat"}
const TRIGGER_RADIUS := 4.5


## One trigger point per beat, laid along the region approach west
## of the chapter origin (boss post stays east). Deterministic.
static func trigger_points(chapter: int) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	if not CHAPTERS.has(chapter):
		return out
	var origin: Vector3 = ORIGINS[chapter]
	var chapter_beats := beats(chapter)
	for i in chapter_beats.size():
		out.append({"flag": String(chapter_beats[i][0]),
				"type": String(chapter_beats[i][1]),
				"kind": String(TRIGGER_KINDS.get(
						String(chapter_beats[i][1]), "zone")),
				"chapter": chapter,
				"pos": origin + Vector3(-28.0 + float(i) * 7.0, 0,
						5.0 if i % 2 == 0 else -5.0),
				"radius": TRIGGER_RADIUS})
	return out


## Trigger offered at pos for the save's NEXT beat only (ordered:
## later beats never offer early), or {}.
static func trigger_at(state: Dictionary, pos: Vector3) -> Dictionary:
	var chapter := int(state.get("chapter", 1))
	var flag := next_flag(state)
	if flag == "":
		return {}
	for point: Dictionary in trigger_points(chapter):
		if String(point["flag"]) != flag:
			continue
		var flat := pos - (point["pos"] as Vector3)
		flat.y = 0.0
		return point if flat.length() <= float(point["radius"]) else {}
	return {}


static func title(chapter: int) -> String:
	return String((CHAPTERS.get(chapter, {}) as Dictionary).get(
			"title", ""))


static func validate() -> Array[String]:
	var errs: Array[String] = []
	var seen := {}
	for chapter: int in CHAPTERS:
		var flags := {}
		for beat: Array in beats(chapter):
			if String(beat[1]) not in Chapter3Quest.OBJECTIVE_TYPES:
				errs.append("bad type %s" % beat[0])
			if seen.has(beat[0]):
				errs.append("dup flag %s" % beat[0])
			seen[beat[0]] = true
			flags[beat[0]] = true
		if not String(beats(chapter)[-1][0]).ends_with("_close_done"):
			errs.append("ch%d does not close last" % chapter)
		var bosses := 0
		for s: Dictionary in spawns_for_chapter(chapter):
			if String(s["archetype"]) not in \
					Combat3DRemnantDummy.ARCHETYPES:
				errs.append("bad archetype %s" % s["id"])
			if String(s["quest_flag"]) != "" \
					and not flags.has(s["quest_flag"]):
				errs.append("enemy flag not a beat %s" % s["id"])
			bosses += 1 if String(s["archetype"]) == "boss" else 0
		if chapter == 8 and bosses != 0:
			errs.append("ch8 must have no boss (canon)")
		if chapter != 8 and bosses != 1:
			errs.append("ch%d bosses=%d" % [chapter, bosses])
		var points := trigger_points(chapter)
		if points.size() != beats(chapter).size():
			errs.append("ch%d trigger count" % chapter)
		for point: Dictionary in points:
			if String(point["kind"]) not in ["zone", "interact",
					"defeat"]:
				errs.append("bad trigger kind %s" % point["flag"])
			var off: Vector3 = point["pos"] - ORIGINS[chapter]
			if Vector2(off.x, off.z).length() > 74.0:
				errs.append("trigger outside region %s" % point["flag"])
	return errs
