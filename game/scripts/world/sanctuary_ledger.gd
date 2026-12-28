class_name SanctuaryLedger
extends RefCounted
## Fast-travel sanctuary ledger (Playbooks 95/21 §9/20 §5).
## Pure state, no nodes/UI/save IO: integrator mirrors export_state()
## into SaveGame (discovered_sanctuaries / sanctuary_id / world
## deltas) and feeds import_state() on load.
## Rules: closed services (Sanctuary.SERVICES); shrine != sanctuary
## (never respawn/travel); travel is sanctuary->sanctuary, free,
## discovered-only; cleanse ledger counts AUTHORED beats only --
## an early visit sets early_seen and earns no story credit (95).

const MAX_ENTRIES := 64

var _entries: Dictionary = {} ## id -> def Dictionary
var _order: Array[String] = []
var _discovered: Dictionary = {} ## id -> true
var _early_seen: Dictionary = {} ## id -> true
var _cleansed: Dictionary = {} ## id -> authored beat_id
var _respawn_id := ""
var _rest_count: Dictionary = {} ## id -> int


## def: {id, display_name, kind, position:Vector3, services:Array,
## cleanse_beat:String}. Services default to the full closed list
## for sanctuaries; any service outside it is rejected (95).
func register(def: Dictionary) -> Dictionary:
	var id := String(def.get("id", "")).strip_edges()
	var kind := StringName(String(def.get("kind", "sanctuary")))
	var errors: Array[String] = []
	if id == "":
		errors.append("empty id")
	elif _entries.has(id):
		errors.append("duplicate id: " + id)
	elif _entries.size() >= MAX_ENTRIES:
		errors.append("ledger full")
	var services: Array = def.get("services", Sanctuary.services_for(kind))
	errors.append_array(Sanctuary.validate_services(kind, services))
	if kind == Sanctuary.KIND_SHRINE and String(def.get("cleanse_beat", "")) != "":
		errors.append("shrine cannot own a cleanse beat: " + id)
	if not errors.is_empty():
		return {"ok": false, "errors": errors}
	_entries[id] = {
		"id": id, "kind": String(kind),
		"display_name": String(def.get("display_name", id)),
		"position": def.get("position", Vector3.ZERO),
		"services": services.duplicate(),
		"cleanse_beat": String(def.get("cleanse_beat", "")),
	}
	_order.append(id)
	return {"ok": true, "errors": errors}


func has(id: String) -> bool:
	return _entries.has(id)


func is_sanctuary(id: String) -> bool:
	return _entries.has(id) \
		and String(_entries[id]["kind"]) == String(Sanctuary.KIND_SANCTUARY)


func is_discovered(id: String) -> bool:
	return bool(_discovered.get(id, false))


func respawn_id() -> String:
	return _respawn_id


func discovered_ids() -> Array[String]:
	var out: Array[String] = []
	for id: String in _order:
		if is_discovered(id):
			out.append(id)
	return out


## Witnessed activation (95). Shrines/unknown ids refuse; repeat
## discovery is a quiet no-op returning false.
func discover(id: String) -> bool:
	if not is_sanctuary(id) or is_discovered(id):
		return false
	_discovered[id] = true
	if _respawn_id == "":
		_respawn_id = id
	return true


## Early visit before the authored beat: seen-flag only, no credit.
func mark_early_seen(id: String) -> bool:
	if not _entries.has(id) or _cleansed.has(id):
		return false
	_early_seen[id] = true
	return true


## Record a cleansing. Only the authored beat for that sanctuary
## counts; anything else is refused and leaves the ledger untouched.
func record_cleanse(id: String, beat_id: String) -> Dictionary:
	if not is_sanctuary(id):
		return {"ok": false, "reason": "not_a_sanctuary"}
	if String(_entries[id]["cleanse_beat"]) == "" \
			or beat_id != String(_entries[id]["cleanse_beat"]):
		mark_early_seen(id)
		return {"ok": false, "reason": "not_the_authored_beat"}
	if _cleansed.has(id):
		return {"ok": false, "reason": "already_cleansed"}
	_cleansed[id] = beat_id
	_early_seen.erase(id)
	discover(id)
	return {"ok": true, "reason": ""}


func is_cleansed(id: String) -> bool:
	return _cleansed.has(id)


## Rest: discover + move respawn anchor + count. Heal/save effects
## belong to their owners (96/20); this returns the closed service
## list the menu may offer, nothing more.
func rest(id: String) -> Dictionary:
	if not _entries.has(id):
		return {"ok": false, "reason": "unknown_id", "services": []}
	if not is_sanctuary(id):
		return {"ok": false, "reason": "shrine_not_sanctuary", "services": []}
	discover(id)
	_respawn_id = id
	_rest_count[id] = int(_rest_count.get(id, 0)) + 1
	return {"ok": true, "reason": "",
		"services": (_entries[id]["services"] as Array).duplicate(),
		"respawn_id": _respawn_id}


## Sanctuary-to-sanctuary only, both discovered, never to self,
## never from/to a shrine (21 §9 canon wording), never in combat
## or a boss room (doc06 G5: free, sanctuary-to-sanctuary, never
## in combat/boss room). ctx: {in_combat: bool, boss_room: bool};
## absent ctx = legacy pure-ledger callers, no combat known.
func can_travel(from_id: String, to_id: String,
		ctx: Dictionary = {}) -> Dictionary:
	if bool(ctx.get("boss_room", false)):
		return {"ok": false, "reason": "boss_room"}
	if bool(ctx.get("in_combat", false)):
		return {"ok": false, "reason": "in_combat"}
	if not is_sanctuary(from_id):
		return {"ok": false, "reason": "origin_not_sanctuary"}
	if not is_sanctuary(to_id):
		return {"ok": false, "reason": "target_not_sanctuary"}
	if from_id == to_id:
		return {"ok": false, "reason": "already_there"}
	if not is_discovered(from_id):
		return {"ok": false, "reason": "origin_undiscovered"}
	if not is_discovered(to_id):
		return {"ok": false, "reason": "target_undiscovered"}
	return {"ok": true, "reason": ""}


## Validated travel: moves the respawn anchor, returns spawn data.
## Chunk residency for the destination is the streaming contract's
## job (pin the target chunk before calling this in the integrator).
func travel(from_id: String, to_id: String,
		ctx: Dictionary = {}) -> Dictionary:
	var verdict := can_travel(from_id, to_id, ctx)
	if not bool(verdict["ok"]):
		return verdict
	_respawn_id = to_id
	verdict["spawn_position"] = _entries[to_id]["position"]
	verdict["to_id"] = to_id
	return verdict


## Next discovered destination cycling authored order (menu helper).
func next_destination(from_id: String) -> String:
	return Sanctuary.next_fast_travel_target(
		_order, from_id, discovered_ids())


func export_state() -> Dictionary:
	return {
		"discovered_sanctuaries": discovered_ids(),
		"sanctuary_id": _respawn_id,
		"early_seen": _early_seen.keys(),
		"cleansed": _cleansed.duplicate(),
		"rest_count": _rest_count.duplicate(),
	}


## Sanitising import: unknown/shrine ids dropped, respawn anchor
## must be a discovered sanctuary or it falls back to the first.
func import_state(data: Dictionary) -> void:
	_discovered.clear()
	_early_seen.clear()
	_cleansed.clear()
	_rest_count.clear()
	_respawn_id = ""
	for raw: Variant in data.get("discovered_sanctuaries", []):
		discover(String(raw))
	for raw: Variant in data.get("early_seen", []):
		mark_early_seen(String(raw))
	var cleansed: Variant = data.get("cleansed", {})
	if typeof(cleansed) == TYPE_DICTIONARY:
		for id: Variant in cleansed:
			# Re-validate against the authored beat; forged/legacy
			# entries earn nothing.
			record_cleanse(String(id), String(cleansed[id]))
	var rests: Variant = data.get("rest_count", {})
	if typeof(rests) == TYPE_DICTIONARY:
		for id: Variant in rests:
			if is_sanctuary(String(id)) \
					and typeof(rests[id]) in [TYPE_INT, TYPE_FLOAT]:
				_rest_count[String(id)] = maxi(int(rests[id]), 0)
	var anchor := String(data.get("sanctuary_id", ""))
	if is_sanctuary(anchor) and is_discovered(anchor):
		_respawn_id = anchor
	elif not discovered_ids().is_empty():
		_respawn_id = discovered_ids()[0]


## West/Ch1 seed. IDs match SaveGame pinned ids + WestLayout;
## positions are greybox-local metres (integrator re-anchors).
static func default_west() -> SanctuaryLedger:
	var ledger := SanctuaryLedger.new()
	ledger.register({"id": "western_shrine",
		"display_name": "Western Shrine Sanctuary",
		"position": Vector3(-15, 1.2, -10.6)})
	ledger.register({"id": "banner_road", "kind": "shrine",
		"display_name": "Banner Road Shrine",
		"position": Vector3(0, 0, 18)})
	ledger.register({"id": "briarford",
		"display_name": "Briarford Sanctuary",
		"position": Vector3(-12.2, 1.2, -10.6),
		"cleanse_beat": "beat_briarford_resonance"})
	return ledger
