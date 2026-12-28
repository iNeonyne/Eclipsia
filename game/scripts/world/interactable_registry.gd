class_name InteractableRegistry
extends RefCounted
## Interactables registry (Playbooks 42/97/95). CLOSED kind list:
## door, lock, shortcut, sanctuary, shrine, vendor, hearth, bench
## (service kinds added by integrator for vendor/cooking/crafting
## screens; execute returns the screen to open, main owns UI).
## A new kind needs a Playbook 42 taxonomy row first. Sanctuary
## services are the closed Sanctuary.SERVICES list; shrines offer
## examine/resonance only and never act as travel/respawn nodes.
## Pure state + selection: prompt UI, dialogue, combat and node
## animation belong to their owners. One current target (42 §1):
## band first, then distance score with a persistence bonus and an
## exit-radius hysteresis so the prompt cannot flicker.

const KINDS: Array[String] = ["door", "lock", "shortcut",
	"sanctuary", "shrine", "vendor", "hearth", "bench"]
## Service kind -> ServiceScreen mode main opens on execute.
const SERVICE_SCREENS := {"vendor": "vendor", "hearth": "cooking",
	"bench": "crafting"}
## 97 door states, authored data, one writer per door.
const DOOR_STATES: Array[String] = ["open", "closed", "locked_by_key",
	"sealed_by_story", "barred_from_this_side"]
const BANDS := {"sanctuary": 0, "door": 1, "lock": 1, "shortcut": 1,
	"vendor": 1, "hearth": 1, "bench": 1,
	"shrine": 2} ## lower wins (42 §5.1)
## D28 open soft gating: these sealed gates are story locks on the
## gate interactable/shortcut only. Geography around them stays
## traversable (no border ring); early arrival is exploration and
## quest machines refuse early/out-of-order story beats.
const SOFT_GATE_STORY_LOCKS: Array[String] = ["veywatch.gate",
	"aldenmere.gate"]
const EXIT_RADIUS_FACTOR := 1.25
const PERSISTENCE_BONUS := 0.75 ## metres of score for current target
const MAX_ENTRIES := 512

var _entries: Dictionary = {} ## id -> def+state Dictionary
var _current_id := ""


## def: {id, kind, position:Vector3, radius, state (door kinds),
## key_id, story_flag, paired_id (shortcut far side), side
## ("near"/"far" for barred), services (sanctuary/shrine),
## verb (override), display_name}
func register(def: Dictionary) -> Dictionary:
	var id := String(def.get("id", "")).strip_edges()
	var kind := String(def.get("kind", ""))
	var errors: Array[String] = []
	if id == "":
		errors.append("empty id")
	elif _entries.has(id):
		errors.append("duplicate id: " + id)
	elif _entries.size() >= MAX_ENTRIES:
		errors.append("registry full")
	if not KINDS.has(kind):
		errors.append("kind not in closed list: " + kind)
	var state := String(def.get("state", "closed"))
	if kind in ["door", "lock", "shortcut"] and not DOOR_STATES.has(state):
		errors.append("door state not in closed list: " + state)
	if kind == "lock" and String(def.get("key_id", "")) == "" \
			and state == "locked_by_key":
		errors.append("locked_by_key needs key_id: " + id)
	if state == "sealed_by_story" and String(def.get("story_flag", "")) == "":
		errors.append("sealed_by_story needs story_flag: " + id)
	if kind == "shortcut" and state == "barred_from_this_side" \
			and String(def.get("paired_id", "")) == "":
		errors.append("barred shortcut needs paired_id (far side): " + id)
	var services: Array = def.get("services", [])
	if kind in ["sanctuary", "shrine"]:
		if services.is_empty():
			services = Sanctuary.services_for(StringName(kind))
		errors.append_array(Sanctuary.validate_services(
			StringName(kind), services))
	elif not services.is_empty():
		errors.append("only sanctuary/shrine carry services: " + id)
	var vendor_id := String(def.get("vendor_id", ""))
	if kind == "vendor" and vendor_id == "":
		errors.append("vendor needs vendor_id: " + id)
	if kind != "vendor" and vendor_id != "":
		errors.append("only vendor carries vendor_id: " + id)
	if not errors.is_empty():
		return {"ok": false, "errors": errors}
	_entries[id] = {
		"id": id, "kind": kind, "state": state,
		"position": def.get("position", Vector3.ZERO),
		"radius": clampf(float(def.get("radius", 2.2)), 0.3, 12.0),
		"key_id": String(def.get("key_id", "")),
		"story_flag": String(def.get("story_flag", "")),
		"paired_id": String(def.get("paired_id", "")),
		"side": String(def.get("side", "near")),
		"services": services.duplicate(),
		"vendor_id": vendor_id,
		"verb": String(def.get("verb", "")),
		"display_name": String(def.get("display_name", id)),
		"seen": false,
	}
	return {"ok": true, "errors": errors}


func has(id: String) -> bool:
	return _entries.has(id)


func state_of(id: String) -> String:
	return String(_entries.get(id, {}).get("state", ""))


func current_id() -> String:
	return _current_id


## Availability + honest label (42 charter: executed exactly as
## shown, or visibly refused with a reason). ctx: {position,
## keys:Array, flags:Dictionary, discovered:Array, in_combat:bool,
## side:String}. Status: ok / blocked (shown, refused) / hidden.
func availability(id: String, ctx: Dictionary) -> Dictionary:
	if not _entries.has(id):
		return {"status": "hidden", "verb": "", "reason": "unknown_id"}
	var e: Dictionary = _entries[id]
	var kind := String(e["kind"])
	var pos: Vector3 = ctx.get("position", Vector3.ZERO)
	var dist := pos.distance_to(e["position"])
	var reach := float(e["radius"]) * (EXIT_RADIUS_FACTOR
		if id == _current_id else 1.0)
	if dist > reach:
		return {"status": "hidden", "verb": "", "reason": "out_of_range",
			"distance": dist}
	var out := {"status": "ok", "verb": _verb_for(e, ctx), "reason": "",
		"distance": dist, "id": id, "kind": kind,
		"vendor_id": String(e.get("vendor_id", "")),
		"screen": String(SERVICE_SCREENS.get(kind, "")),
		"display_name": String(e.get("display_name", id))}
	if bool(ctx.get("in_combat", false)) and kind in ["sanctuary",
			"shrine", "vendor", "hearth", "bench"]:
		out["status"] = "blocked"
		out["reason"] = "in_combat"
		return out
	match kind:
		"door", "lock", "shortcut":
			match String(e["state"]):
				"locked_by_key":
					if not (ctx.get("keys", []) as Array).has(e["key_id"]):
						out["status"] = "blocked"
						out["reason"] = "needs_key:" + String(e["key_id"])
				"sealed_by_story":
					if not bool((ctx.get("flags", {}) as Dictionary)
							.get(e["story_flag"], false)):
						out["status"] = "blocked"
						out["reason"] = "sealed_by_story"
				"barred_from_this_side":
					if String(ctx.get("side", "near")) != "far":
						out["status"] = "blocked"
						out["reason"] = "barred_from_this_side"
		"sanctuary":
			pass # rest menu resolves services; discovery not required
		"shrine", "vendor", "hearth", "bench":
			pass # service screen resolves the rest
	return out


func _verb_for(e: Dictionary, _ctx: Dictionary) -> String:
	if String(e["verb"]) != "":
		return String(e["verb"])
	match String(e["kind"]):
		"sanctuary":
			return "Rest"
		"shrine":
			return "Examine"
		"vendor":
			return "Trade"
		"hearth":
			return "Cook"
		"bench":
			return "Craft"
		_:
			match String(e["state"]):
				"open":
					return "Close"
				"locked_by_key":
					return "Locked"
				"sealed_by_story":
					return "Sealed"
				"barred_from_this_side":
					return "Barred"
				_:
					return "Open"


## One current target: candidates in reach, band first, then
## distance minus persistence bonus for the incumbent (42 §5).
## Blocked targets still show (honest refusal); hidden never do.
func select_current(ctx: Dictionary) -> Dictionary:
	var best: Dictionary = {}
	var best_band := 999
	var best_score := INF
	for id: String in _entries:
		var avail := availability(id, ctx)
		if String(avail["status"]) == "hidden":
			continue
		var band := int(BANDS.get(String(avail["kind"]), 9))
		var score := float(avail["distance"]) \
			- (PERSISTENCE_BONUS if id == _current_id else 0.0)
		if band < best_band or (band == best_band
				and (score < best_score
					or (is_equal_approx(score, best_score)
						and id < String(best.get("id", "~"))))):
			best = avail
			best_band = band
			best_score = score
	_current_id = String(best.get("id", ""))
	return best


## Execute exactly what availability() showed. Door transitions
## (97): closed->open, open->closed, locked+key->open (key kept;
## consumed keys are an inventory-owner decision), sealed+flag->
## open, barred from far side->open and the paired shortcut opens
## too and stays open. Sanctuary execute needs ctx.service in the
## closed list (travel also needs ctx.ledger verdict upstream).
func execute(id: String, ctx: Dictionary) -> Dictionary:
	var avail := availability(id, ctx)
	if String(avail["status"]) != "ok":
		return {"ok": false, "reason": String(avail["reason"]),
			"verb": String(avail["verb"])}
	var e: Dictionary = _entries[id]
	match String(e["kind"]):
		"door", "lock", "shortcut":
			var from := String(e["state"])
			e["state"] = "closed" if from == "open" else "open"
			var paired := String(e["paired_id"])
			if from == "barred_from_this_side" and _entries.has(paired):
				_entries[paired]["state"] = "open"
			return {"ok": true, "reason": "", "from_state": from,
				"to_state": String(e["state"]), "id": id}
		"sanctuary", "shrine":
			var service := String(ctx.get("service",
				"rest_heal" if String(e["kind"]) == "sanctuary"
				else "examine"))
			if not (e["services"] as Array).has(service):
				return {"ok": false,
					"reason": "service_not_offered:" + service, "id": id}
			if service == "fast_travel" and not (ctx.get("discovered", [])
					as Array).has(id):
				return {"ok": false, "reason": "undiscovered", "id": id}
			e["seen"] = true
			return {"ok": true, "reason": "", "service": service, "id": id}
		"vendor", "hearth", "bench":
			e["seen"] = true
			return {"ok": true, "reason": "", "id": id,
				"screen": String(SERVICE_SCREENS[String(e["kind"])]),
				"vendor_id": String(e.get("vendor_id", ""))}
	return {"ok": false, "reason": "unhandled_kind", "id": id}


## Save deltas keyed by stable id (20 §10.4: recorded at change
## time, applied before a chunk's interactables activate).
func export_deltas() -> Dictionary:
	var out := {}
	for id: String in _entries:
		out[id] = {"state": String(_entries[id]["state"]),
			"seen": bool(_entries[id]["seen"])}
	return out


func import_deltas(deltas: Dictionary) -> int:
	var applied := 0
	for id: Variant in deltas:
		if not _entries.has(String(id)) \
				or typeof(deltas[id]) != TYPE_DICTIONARY:
			continue
		var state := String(deltas[id].get("state", ""))
		if DOOR_STATES.has(state):
			_entries[String(id)]["state"] = state
		_entries[String(id)]["seen"] = bool(deltas[id].get("seen", false))
		applied += 1
	return applied


## Key-before-door reachability audit (97 soft-lock law), shallow
## form: every locked door's key must be authored somewhere that
## is not behind that same door (ctx.key_locations: key->door id
## it sits behind, "" = open world).
static func audit_keys(registry: InteractableRegistry,
		key_locations: Dictionary) -> Array[String]:
	var errors: Array[String] = []
	for id: String in registry._entries:
		var e: Dictionary = registry._entries[id]
		if String(e["key_id"]) == "":
			continue # audit authored locks even after they open
		var key := String(e["key_id"])
		if not key_locations.has(key):
			errors.append("key has no authored location: " + key)
		elif String(key_locations[key]) == id:
			errors.append("key behind its own door: " + key + " / " + id)
	return errors


## Ch1/Ch2 seed (97 slice): Briarford barred shortcut pair,
## Veywatch sealed gate, Aldenmere diegetic gate, sanctuaries +
## Banner Road shrine. Positions greybox-local metres.
static func default_west() -> InteractableRegistry:
	var r := InteractableRegistry.new()
	r.register({"id": "briarford.sanctuary", "kind": "sanctuary",
		"position": Vector3(-12.2, 1.2, -10.6),
		"display_name": "Briarford Sanctuary"})
	r.register({"id": "western_shrine.sanctuary", "kind": "sanctuary",
		"position": Vector3(-15, 1.2, -10.6),
		"display_name": "Western Shrine Sanctuary"})
	r.register({"id": "banner_road.shrine", "kind": "shrine",
		"position": Vector3(0, 0, 18), "display_name": "Banner Road Shrine"})
	r.register({"id": "briarford.shortcut.orchard_gate", "kind": "shortcut",
		"state": "barred_from_this_side", "side": "near",
		"paired_id": "briarford.shortcut.orchard_gate_far",
		"position": Vector3(-9, 0, 6)})
	r.register({"id": "briarford.shortcut.orchard_gate_far",
		"kind": "shortcut", "state": "barred_from_this_side",
		"side": "far", "paired_id": "briarford.shortcut.orchard_gate",
		"position": Vector3(-10.5, 0, 6)})
	# PH-01 (B10/Q-8): gate interactables sit ON their gate models
	# (briarford_models _outskirts), not at old greybox staging
	# points: Veywatch post model (48,0,-36), sealed Aldenmere
	# gate model (64,0,0) — the (42,0,2) east gate is Briarford's
	# own town gate. D28: no borders; both sealed gates are soft
	# story locks (SOFT_GATE_STORY_LOCKS), walk-around is intended.
	# Radius 4.0:
	# landmark-scale models (post ~4.1 m, sealed gate ~8.6 m wide)
	# whose collision keeps the player off the centre point, so
	# the default 2.2 m prompt radius would be unreachable.
	r.register({"id": "veywatch.gate", "kind": "door",
		"state": "sealed_by_story", "story_flag": "flag_veywatch_open",
		"position": Vector3(48, 0, -36), "radius": 4.0,
		"display_name": "Veywatch Post"})
	r.register({"id": "aldenmere.gate", "kind": "lock",
		"state": "sealed_by_story", "story_flag": "flag_aldenmere_open",
		"position": Vector3(64, 0, 0), "radius": 4.0,
		"display_name": "Aldenmere Gate"})
	r.register({"id": "briarford.door.well_house", "kind": "door",
		"state": "closed", "position": Vector3(1.8, 0, -6.8)})
	# Service points at the greybox market stalls / inn / sanctuary
	# camp: trade, cook and craft are reachable in town from Ch1.
	r.register({"id": "briarford.vendor.market", "kind": "vendor",
		"vendor_id": "vendor_briarford_market",
		"position": Vector3(3.4, 0, -1.6), "radius": 2.6,
		"display_name": "Briarford Market"})
	r.register({"id": "briarford.vendor.repairer", "kind": "vendor",
		"vendor_id": "vendor_briarford_repairer",
		"position": Vector3(-3.6, 0, -2.6), "radius": 2.6,
		"display_name": "Repairer"})
	r.register({"id": "briarford.bench.repairer", "kind": "bench",
		"position": Vector3(-5.2, 0, -1.2), "radius": 2.4,
		"display_name": "Repairer's Workbench"})
	r.register({"id": "briarford.vendor.inn", "kind": "vendor",
		"vendor_id": "vendor_second_bowl_inn",
		"position": Vector3(4.0, 0, 2.8), "radius": 2.6,
		"display_name": "Second Bowl Inn"})
	r.register({"id": "briarford.hearth.inn", "kind": "hearth",
		"position": Vector3(6.2, 0, 4.6), "radius": 2.6,
		"display_name": "Inn Hearth"})
	r.register({"id": "briarford.vendor.maren", "kind": "vendor",
		"vendor_id": "service_maren_healer",
		"position": Vector3(-9.5, 0, -7.5), "radius": 2.6,
		"display_name": "Maren, Healer"})
	return r
