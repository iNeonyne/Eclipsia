class_name RegionAuthoring
extends RefCounted
## Authored Ch1/Ch2 region wiring (integrator): quest-zone triggers,
## enemy spawns and service points placed in world space, on top of
## the algorithmic region dressing (RegionModels). Ch1 = Briarford
## origin; Ch2 = the streamed "ch2" region at +190 m east
## (model_streaming compass layout). Pure data + validation; main
## executes: proximity -> Ch2CinderHaloQuest.on_event (zone beats
## only — protect/choice/defeat beats stay authored story/combat
## triggers, never faked by walking into a circle), spawns ->
## Combat3DRemnantDummy.configure(archetype), services ->
## InteractableRegistry kinds vendor/hearth/bench.
## Canon guards: <=6 enemies aggro at once, <=3 telegraphs (main
## enforces), telegraph floor lives in archetype data, corruption
## never in Briarford plaza (all Ch1 spawns are off-plaza pockets),
## Ch2 dialogue still unauthorised — zones move flags/objectives
## only, no scene text starts from here.

const CH2_ORIGIN := Vector3(190.0, 0.0, 0.0)
const MAX_AGGRO := 6
const MAX_TELEGRAPHS := 3

## PH-01 ruling (B7/Q-8, studio decides): the streamed "west_ch1"
## algorithmic ring town is NOT a second settlement and must not be
## instantiated/presented as one — Briarford (origin, always resident)
## is the authored town. Its code/data stay, labelled dormant, no
## unique source deleted. This file owns the ruling data; the
## instantiation switch lives in ModelStreaming (REGIONS/tick_now/
## force_load), which must refuse dormant ids — see ph01.md.
## D28 (no borders/open soft gating) does not change PH-01: the
## ground there is open plain like everywhere else; only the
## duplicate town scene is refused. That is content disposition,
## not a border, wall, or story gate.
## escalation for the exact guard. Nothing authored here may sit
## inside a dormant region's ground (validate() enforces), so
## disabling it can never strand Ch1 content. Note the Ch1 spawn
## rows below keep region tag "west_ch1" as the Ch1-west pocket
## label (ford/battlefield/Veywatch road, all near Briarford);
## that tag is not the streamed region at (-190,0,0).
const DORMANT_STREAMED_REGIONS := {
	"west_ch1": "algorithmic ring town, not authored geography; "
		+ "Briarford is the Ch1 town (PH-01)",
}
## Dormant region ground bounds (centre, half-extent metres):
## region ground is 164x164 (Q-8 register).
const DORMANT_REGION_BOUNDS := {
	"west_ch1": [Vector3(-190, 0, 0), 82.0],
}


static func is_dormant_region(region_id: String) -> bool:
	return DORMANT_STREAMED_REGIONS.has(region_id)

## Enemy spawns: {id, region, archetype, pos (world), quest_event}
## quest_event = Ch2 beat this enemy's defeat completes, "" = none.
const ENEMY_SPAWNS: Array[Dictionary] = [
	# Ch1 west: ford pocket (main's first-fight/boss staging enemy),
	# battlefield approach west, Veywatch road caster. Off-plaza.
	{"id": "ch1_ford_frontline", "region": "west_ch1",
		"archetype": "frontline", "pos": Vector3(29, 0, 5),
		"quest_event": "", "aggro_radius": 12.0, "leash_radius": 20.0},
	{"id": "ch1_battlefield_rusher", "region": "west_ch1",
		"archetype": "rusher", "pos": Vector3(-30, 0, -14),
		"quest_event": "", "aggro_radius": 14.0, "leash_radius": 22.0},
	{"id": "ch1_veywatch_caster", "region": "west_ch1",
		"archetype": "caster", "pos": Vector3(20, 0, -20),
		"quest_event": "", "aggro_radius": 13.0, "leash_radius": 20.0},
	# Ch2 east region (local offsets from CH2_ORIGIN): Millow route
	# pair, Marble Ruin pair, Gate Widow boss at the ruin gate.
	{"id": "ch2_millow_rusher", "region": "ch2",
		"archetype": "rusher", "pos": Vector3(150, 0, 8),
		"quest_event": "", "aggro_radius": 13.0, "leash_radius": 20.0},
	{"id": "ch2_millow_frontline", "region": "ch2",
		"archetype": "frontline", "pos": Vector3(158, 0, -6),
		"quest_event": "", "aggro_radius": 12.0, "leash_radius": 20.0},
	{"id": "ch2_ruin_caster", "region": "ch2",
		"archetype": "caster", "pos": Vector3(196, 0, -14),
		"quest_event": "", "aggro_radius": 13.0, "leash_radius": 18.0},
	{"id": "ch2_ruin_bruiser", "region": "ch2",
		"archetype": "bruiser", "pos": Vector3(204, 0, 6),
		"quest_event": "", "aggro_radius": 11.0, "leash_radius": 18.0},
	{"id": "ch2_gate_widow", "region": "ch2",
		"archetype": "boss", "pos": Vector3(218, 0, 0),
		"quest_event": "gate_widow_defeated", "aggro_radius": 16.0, "leash_radius": 24.0},
]

## Quest zones: walking in fires the beat (reach/survive-entry beats
## only). Ordered west->east along the Ch2 route so the flag machine
## order matches geography; out-of-order entry is refused upstream.
const QUEST_ZONES: Array[Dictionary] = [
	{"id": "zone_ch2_millow_route", "event": "enter_millow_route",
		"pos": Vector3(146, 0, 0), "radius": 9.0},
	{"id": "zone_ch2_aldenmere_ruin", "event": "enter_aldenmere_ruin",
		"pos": Vector3(192, 0, 0), "radius": 10.0},
	{"id": "zone_ch2_masonry", "event": "masonry_threat",
		"pos": Vector3(202, 0, -4), "radius": 8.0},
	{"id": "zone_ch2_close", "event": "ch2_close",
		"pos": Vector3(226, 0, 0), "radius": 9.0},
]
## Beats deliberately NOT zone-wired: AUTHORED_TRIGGERS below own
## protect/choice/Cinder (explicit action, never proximity);
## gate_widow_defeated is enemy death above.

## Service points beyond Briarford (registry default_west owns town):
## ford trader (Second Bowl delivery point), Ch2 Millow hearth/bench
## so cooking/crafting stay reachable on the route.
const SERVICE_POINTS: Array[Dictionary] = [
	{"id": "ford.vendor.trader", "kind": "vendor",
		"vendor_id": "vendor_travelling_trader",
		"pos": Vector3(20.5, 0, 2.2), "display_name": "Travelling Trader"},
	{"id": "millow.hearth", "kind": "hearth", "vendor_id": "",
		"pos": Vector3(152, 0, 12), "display_name": "Millow Hearth"},
	{"id": "millow.bench", "kind": "bench", "vendor_id": "",
		"pos": Vector3(155, 0, 12), "display_name": "Millow Workbench"},
	{"id": "millow.vendor.repairer", "kind": "vendor",
		"vendor_id": "vendor_briarford_repairer",
		"pos": Vector3(158, 0, 12), "display_name": "Millow Repairer"},
]


## Authored action triggers (Ch2 Marble Ruin, east of masonry zone,
## west of Gate Widow): proximity only *offers* the verb; the beat
## fires solely on the named explicit action through the quest flag
## machine (order/chapter refused there). No dialogue is started or
## invented: sequence_id stays "" until a writer pack authorises it.
const AUTHORED_TRIGGERS: Array[Dictionary] = [
	{"id": "trigger_ch2_protect_nia_choice", "region": "ch2",
		"event": "protect_nia_choice", "kind": "choice",
		"action": "choose_protect", "verb": "Protect",
		"pos": Vector3(204, 0, -2), "radius": 4.0,
		"sequence_id": ""},
	{"id": "trigger_ch2_cinder_halo_shield", "region": "ch2",
		"event": "cinder_halo_shield_succeeds", "kind": "protect",
		"action": "shield_nia", "verb": "Shield",
		"pos": Vector3(206, 0, -2), "radius": 4.0,
		"sequence_id": ""},
]

## State-alternate swaps, Ch1/Ch2 only: exactly one of base/alternate
## is visible+collidable. Ch2 house ruins when masonry threat lands;
## Ch1 variant flags are dormant (no writer/quest sets them yet), so
## defaults stay placed — capability, not a canon claim.
const STATE_SWAPS: Array[Dictionary] = [
	{"id": "swap_ch2_marble_house", "region": "ch2",
		"base": "ch2_aldenmere_marble_house_occupied",
		"alternate": "ch2_aldenmere_marble_house_ruined",
		"flag": "flag_ch2_masonry_threat_seen"},
	{"id": "swap_ch1_inn_sign", "region": "briarford",
		"base": "var_inn_sign-rose_lantern-warm",
		"alternate": "var_inn_sign-teal_lantern-cool",
		"flag": "flag_briarford_inn_sign_teal_cool"},
	{"id": "swap_ch1_shrine_banner", "region": "briarford",
		"base": "var_shrine_banner",
		"alternate": "var_shrine_no-banner",
		"flag": "flag_briarford_shrine_no_banner"},
]


## Enemy triggers: spawns whose authored aggro radius contains pos,
## nearest first, capped at the canon aggro budget.
static func enemy_triggers_at(pos: Vector3) -> Array[Dictionary]:
	var hits: Array = []
	for s: Dictionary in ENEMY_SPAWNS:
		var flat := pos - (s["pos"] as Vector3)
		flat.y = 0.0
		if flat.length() <= float(s.get("aggro_radius", 0.0)):
			hits.append([flat.length(), s])
	hits.sort_custom(func(a: Array, b: Array) -> bool:
		return float(a[0]) < float(b[0]))
	var out: Array[Dictionary] = []
	for h: Array in hits.slice(0, MAX_AGGRO):
		out.append(h[1])
	return out


## Authored trigger offering its verb at pos, or {} (nearest wins).
static func authored_trigger_at(pos: Vector3) -> Dictionary:
	var best: Dictionary = {}
	var best_dist := INF
	for t: Dictionary in AUTHORED_TRIGGERS:
		var flat := pos - (t["pos"] as Vector3)
		flat.y = 0.0
		if flat.length() <= float(t["radius"]) \
				and flat.length() < best_dist:
			best = t
			best_dist = flat.length()
	return best


## Fire an authored beat. Walking in / wrong action never fires it;
## quest machine refuses out-of-order or wrong chapter. Result
## always reports dialogue_started=false (none authorised for Ch2).
static func try_authored_action(state: Dictionary, pos: Vector3,
		action: String) -> Dictionary:
	var t := authored_trigger_at(pos)
	if t.is_empty():
		return {"ok": false, "reason": "no_authored_trigger",
			"dialogue_started": false}
	if action == "" or action == "enter":
		return {"ok": false, "reason": "explicit_action_required",
			"trigger": String(t["id"]), "verb": String(t["verb"]),
			"dialogue_started": false}
	if action != String(t["action"]):
		return {"ok": false, "reason": "wrong_action",
			"trigger": String(t["id"]), "dialogue_started": false}
	var r := Ch2CinderHaloQuest.on_event(state, String(t["event"]))
	r["trigger"] = String(t["id"])
	r["dialogue_started"] = false
	r["sequence_id"] = String(t["sequence_id"])
	return r


## Pure swap plan for a flag set: show/hide ids per swap.
static func swap_plan(flags: Dictionary) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	for sw: Dictionary in STATE_SWAPS:
		var alt := bool(flags.get(String(sw["flag"]), false))
		out.append({"id": String(sw["id"]),
			"region": String(sw["region"]),
			"show": String(sw["alternate" if alt else "base"]),
			"hide": String(sw["base" if alt else "alternate"]),
			"alternate_active": alt})
	return out


## Apply swaps under root: alternate instanced once as sibling of
## its placed base (same transform, catalog path), then exactly one
## side visible+collidable. Missing base = reported, never faked.
static func apply_state_swaps(root: Node, flags: Dictionary) -> Array:
	var errors: Array = []
	var paths := {}
	for e: Dictionary in RegionModels.catalog():
		paths[String(e.get("id", ""))] = String(e.get("path", ""))
	for sw: Dictionary in STATE_SWAPS:
		var base := root.find_child(String(sw["base"]), true, false)
		if base == null:
			continue # region not loaded/built yet; plan still valid
		var alt := root.find_child(String(sw["alternate"]), true, false)
		if alt == null:
			var path := String(paths.get(String(sw["alternate"]), ""))
			if path == "" or not ResourceLoader.exists(path):
				errors.append("swap_alternate_missing:" + String(sw["id"]))
				continue
			var packed := load(path) as PackedScene
			if packed == null:
				errors.append("swap_alternate_unloadable:" + String(sw["id"]))
				continue
			alt = packed.instantiate()
			alt.name = String(sw["alternate"])
			base.get_parent().add_child(alt)
			if alt is Node3D and base is Node3D:
				(alt as Node3D).transform = (base as Node3D).transform
				RegionModels.share_atlas_textures(alt)
				# Merged child of alt: swap visibility toggles it.
				RegionModels.merge_by_material(alt as Node3D,
						alt, 0.0, SysPerfBudget.PROP_END)
		var alt_active := bool(flags.get(String(sw["flag"]), false))
		_set_active(base, not alt_active)
		_set_active(alt, alt_active)
	return errors


static func _set_active(node: Node, active: bool) -> void:
	if node is Node3D and not node.has_meta("merged_hidden"):
		(node as Node3D).visible = active
	if node is CollisionShape3D:
		(node as CollisionShape3D).disabled = not active
	if node is CollisionObject3D:
		(node as CollisionObject3D).collision_layer = 1 if active else 0
		(node as CollisionObject3D).collision_mask = 1 if active else 0
	for child in node.get_children():
		_set_active(child, active)


static func spawns_for(region: String) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	for s: Dictionary in ENEMY_SPAWNS:
		if String(s["region"]) == region:
			out.append(s)
	return out


## Zone containing pos, or {} — nearest wins if zones overlap.
static func zone_at(pos: Vector3) -> Dictionary:
	var best: Dictionary = {}
	var best_dist := INF
	for z: Dictionary in QUEST_ZONES:
		var flat := pos - (z["pos"] as Vector3)
		flat.y = 0.0
		if flat.length() <= float(z["radius"]) \
				and flat.length() < best_dist:
			best = z
			best_dist = flat.length()
	return best


## Register service points into a registry; returns error list.
static func register_services(registry: InteractableRegistry) -> Array:
	var errors: Array = []
	for p: Dictionary in SERVICE_POINTS:
		var r := registry.register({"id": p["id"], "kind": p["kind"],
				"position": p["pos"], "vendor_id": p["vendor_id"],
				"display_name": p["display_name"], "radius": 2.6})
		if not bool(r["ok"]):
			errors.append_array(r["errors"])
	return errors


## Data audit: unique ids, known archetypes/vendors/events, plaza
## corruption guard, aggro budget per region, zone order eastward.
static func validate() -> Array[String]:
	var e: Array[String] = []
	var seen := {}
	for s: Dictionary in ENEMY_SPAWNS:
		var id := String(s["id"])
		if seen.has(id):
			e.append("duplicate_spawn:" + id)
		seen[id] = true
		if String(s["archetype"]) not in Combat3DRemnantDummy.ARCHETYPES:
			e.append("unknown_archetype:" + id)
		var pos: Vector3 = s["pos"]
		if String(s["region"]) == "west_ch1" \
				and Vector2(pos.x, pos.z).length() < 10.0:
			e.append("corruption_in_plaza:" + id)
		var qe := String(s["quest_event"])
		if qe != "" and qe not in Ch2CinderHaloQuest.EVENTS:
			e.append("unknown_quest_event:" + id)
	for region: String in ["west_ch1", "ch2"]:
		if spawns_for(region).size() > MAX_AGGRO:
			e.append("aggro_budget:" + region)
	var last_x := -INF
	for z: Dictionary in QUEST_ZONES:
		if String(z["event"]) not in Ch2CinderHaloQuest.EVENTS:
			e.append("unknown_zone_event:" + String(z["id"]))
		if float(z["radius"]) < 2.0:
			e.append("zone_too_small:" + String(z["id"]))
		if (z["pos"] as Vector3).x < last_x:
			e.append("zone_order:" + String(z["id"]))
		last_x = (z["pos"] as Vector3).x
	for p: Dictionary in SERVICE_POINTS:
		if String(p["kind"]) not in InteractableRegistry.KINDS:
			e.append("unknown_service_kind:" + String(p["id"]))
		if String(p["kind"]) == "vendor" \
				and String(p["vendor_id"]) not in SysBalance.VENDORS:
			e.append("unknown_vendor:" + String(p["id"]))
	for s: Dictionary in ENEMY_SPAWNS:
		var aggro := float(s.get("aggro_radius", 0.0))
		if aggro < 4.0 or aggro > 20.0:
			e.append("aggro_radius:" + String(s["id"]))
		if float(s.get("leash_radius", 0.0)) <= aggro:
			e.append("leash_not_beyond_aggro:" + String(s["id"]))
	var trigger_events := {}
	for t: Dictionary in AUTHORED_TRIGGERS:
		if String(t["event"]) not in Ch2CinderHaloQuest.EVENTS:
			e.append("unknown_trigger_event:" + String(t["id"]))
		if String(t["action"]) in ["", "enter"]:
			e.append("trigger_not_explicit:" + String(t["id"]))
		if String(t["sequence_id"]) != "":
			e.append("trigger_dialogue_invented:" + String(t["id"]))
		trigger_events[String(t["event"])] = true
	for required: String in ["protect_nia_choice",
			"cinder_halo_shield_succeeds"]:
		if not trigger_events.has(required):
			e.append("missing_authored_trigger:" + required)
	var catalog := {}
	for entry: Dictionary in RegionModels.catalog():
		catalog[String(entry.get("id", ""))] = \
			String(entry.get("disposition", ""))
	for sw: Dictionary in STATE_SWAPS:
		if String(catalog.get(String(sw["base"]), "")) != "placed":
			e.append("swap_base_not_placed:" + String(sw["id"]))
		if String(catalog.get(String(sw["alternate"]), "")) \
				!= "state_alternate":
			e.append("swap_alternate_not_alternate:" + String(sw["id"]))
	# PH-01: no authored Ch1/Ch2 content inside dormant ground, so
	# refusing west_ch1 instantiation strands nothing.
	var authored: Array = []
	for s: Dictionary in ENEMY_SPAWNS:
		authored.append([String(s["id"]), s["pos"]])
	for z: Dictionary in QUEST_ZONES:
		authored.append([String(z["id"]), z["pos"]])
	for p: Dictionary in SERVICE_POINTS:
		authored.append([String(p["id"]), p["pos"]])
	for t: Dictionary in AUTHORED_TRIGGERS:
		authored.append([String(t["id"]), t["pos"]])
	for rid: String in DORMANT_REGION_BOUNDS:
		var centre: Vector3 = DORMANT_REGION_BOUNDS[rid][0]
		var half := float(DORMANT_REGION_BOUNDS[rid][1])
		for row: Array in authored:
			var pos: Vector3 = row[1]
			if absf(pos.x - centre.x) <= half \
					and absf(pos.z - centre.z) <= half:
				e.append("authored_in_dormant_region: "
					+ String(row[0]) + " in " + rid)
	return e
