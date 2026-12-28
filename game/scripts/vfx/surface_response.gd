class_name SurfaceResponse
extends RefCounted
## Surface/material response hooks (Playbook 99): one authored tag per
## ground area drives footstep cue (14), pooled particles (15), grass
## bend/rustle (45) and speed/friction modifier (60/85) so feet, ears and
## eyes agree. Closed Ch1 tag set; unknown/missing tag FAILS validation —
## never silently defaults. Wet/corrupted/night are modifiers, not tags;
## corruption response never in Briarford plaza (canon). Response is
## feedback, never sole-carrier information. Tag source (chunk data) and
## movement application are world/combat lanes; this is the table + hook.

signal response_triggered(tag: StringName, response: Dictionary)

const TAGS: Array[StringName] = [&"plaza_stone", &"grass", &"stone_path",
	&"worn_road", &"sanctuary_marble", &"grass_plaza_edge", &"ford_bed"]
## cue: existing AudioWiring step family. particle: VfxManager surface kind.
## speed: multiplier hook for movement (ford wading slow = 85/53 law).
const TABLE := {
	&"plaza_stone": {"cue": "step_stone", "particle": &"dust", "speed": 1.0, "bend": false, "gain_db": 0.0},
	&"grass": {"cue": "step_grass", "particle": &"leaf", "speed": 0.97, "bend": true, "gain_db": -2.0},
	&"stone_path": {"cue": "step_stone", "particle": &"dust", "speed": 1.0, "bend": false, "gain_db": -1.0},
	&"worn_road": {"cue": "step_dirt", "particle": &"dust", "speed": 0.99, "bend": false, "gain_db": -1.0},
	&"sanctuary_marble": {"cue": "step_marble", "particle": &"none", "speed": 1.0, "bend": false, "gain_db": -4.0},
	&"grass_plaza_edge": {"cue": "step_grass", "particle": &"leaf", "speed": 0.98, "bend": true, "gain_db": -2.0},
	&"ford_bed": {"cue": "step_ford", "particle": &"splash", "speed": 0.72, "bend": false, "gain_db": 0.0},
}
const MODIFIERS: Array[StringName] = [&"wet", &"corrupted", &"night"]


static func is_valid_tag(tag: StringName) -> bool:
	return TABLE.has(tag)


## Response for tag (+modifiers), or {} for unknown tag/modifier and for
## corrupted-in-plaza. Callers must treat {} as a data bug, not a default.
static func response_for(tag: StringName, modifiers: Array = [],
		in_briarford_plaza: bool = false) -> Dictionary:
	if not TABLE.has(tag):
		return {}
	for m: StringName in modifiers:
		if not MODIFIERS.has(m):
			return {}
	if in_briarford_plaza and modifiers.has(&"corrupted"):
		return {} ## canon: corruption never in Briarford plaza
	var r: Dictionary = (TABLE[tag] as Dictionary).duplicate()
	r["tag"] = tag
	r["modifiers"] = modifiers.duplicate()
	if modifiers.has(&"wet") and tag != &"ford_bed":
		r["particle"] = &"splash" if r["particle"] == &"dust" else r["particle"]
		r["speed"] = float(r["speed"]) * 0.98
	if modifiers.has(&"corrupted"):
		r["particle"] = &"corruption_mote"
		r["gain_db"] = float(r["gain_db"]) - 2.0
	# night: no response change (audio/VFX readability floor, 24 §16.3)
	return r


static func validate() -> Dictionary:
	var failures: Array[String] = []
	for tag: StringName in TAGS:
		if not TABLE.has(tag):
			failures.append("tag without response: " + String(tag))
			continue
		var cue := String((TABLE[tag] as Dictionary)["cue"])
		if not AudioWiring.CUES.has(cue):
			failures.append("tag %s cue missing: %s" % [tag, cue])
	for tag: StringName in TABLE:
		if not TAGS.has(tag):
			failures.append("response for non-Ch1 tag: " + String(tag))
	return {"ok": failures.is_empty(), "failures": failures, "tags": TAGS.size()}


## Hook: resolve + optionally play footstep cue and spawn surface particles
## via VfxManager (duck-typed spawn_surface(kind, position)). NPC/enemy
## feet: same tags, caller rate-caps (99 §1); gain_db is advisory for the
## audio lane (AudioWiring owns final levels). Returns response or {}.
func trigger(tag: StringName, position: Vector3, wiring: AudioWiring = null,
		vfx: Node = null, modifiers: Array = [],
		in_briarford_plaza: bool = false) -> Dictionary:
	var r := response_for(tag, modifiers, in_briarford_plaza)
	if r.is_empty():
		return r
	if wiring != null:
		wiring.play_cue(String(r["cue"]))
	if vfx != null and StringName(r["particle"]) != &"none" \
			and vfx.has_method("spawn_surface"):
		vfx.call("spawn_surface", StringName(r["particle"]), position)
	response_triggered.emit(tag, r)
	return r
