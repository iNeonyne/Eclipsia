class_name OcclusionFade
extends RefCounted
## Occlusion fade hooks (Playbooks 43/85/97: roof/door/ledge fade
## so Elyra + landing zone stay readable at iso pitch).
## Pure decision core + thin node hook: an occluder whose AABB the
## camera->target segment pierces fades toward faded_alpha with
## enter/exit hysteresis (no flicker on the boundary); everything
## else recovers to base_alpha. Applying alpha is a hook, in order:
## node.set_occlusion_alpha(a) if the owner defines it, else
## GeometryInstance3D.transparency. Protected occluders (sanctuary
## crystal, telegraphs) never fade. No per-frame group scans: the
## owner registers/unregisters explicitly (42 §13 budget).

signal alpha_changed(id: String, alpha: float)

const DEFAULT_FADED_ALPHA := 0.25
const FADE_RATE := 6.0 ## alpha units/sec toward target.
const ENTER_INFLATE := 0.15 ## m AABB inflation to start fading.
const EXIT_INFLATE := 0.45 ## larger: hysteresis band to stop.

var _occluders: Dictionary = {} ## id -> entry Dictionary


## entry: {id, aabb:AABB, node:Node (optional, weak-held),
## base_alpha, faded_alpha, group:String, protected:bool}
func register(entry: Dictionary) -> Dictionary:
	var id := String(entry.get("id", ""))
	if id == "":
		return {"ok": false, "errors": ["empty id"]}
	if _occluders.has(id):
		return {"ok": false, "errors": ["duplicate id: " + id]}
	var aabb: AABB = entry.get("aabb", AABB())
	if aabb.size.x <= 0.0 or aabb.size.y <= 0.0 or aabb.size.z <= 0.0:
		return {"ok": false, "errors": ["empty aabb: " + id]}
	var base := clampf(float(entry.get("base_alpha", 1.0)), 0.0, 1.0)
	var node: Variant = entry.get("node", null)
	_occluders[id] = {
		"id": id, "aabb": aabb,
		"node_ref": weakref(node) if node is Node else null,
		"base_alpha": base,
		"faded_alpha": clampf(float(entry.get("faded_alpha",
			DEFAULT_FADED_ALPHA)), 0.0, base),
		"group": String(entry.get("group", "")),
		"protected": bool(entry.get("protected", false)),
		"alpha": base, "fading": false, "forced": false,
	}
	return {"ok": true, "errors": []}


func unregister(id: String) -> bool:
	if not _occluders.has(id):
		return false
	var base := float(_occluders[id]["base_alpha"])
	_apply(_occluders[id], base)
	# Listeners (x-ray, prompt) must hear the restore too, not only
	# update()-driven changes, or they stick in the faded state.
	if not is_equal_approx(float(_occluders[id]["alpha"]), base):
		alpha_changed.emit(id, base)
	return _occluders.erase(id)


## Point the camera->target segment should aim at: feet alone let
## a roof hide the head/torso while the segment to the feet misses
## its AABB. 0.75H covers head+torso read (EF3 priority zone).
static func target_point(feet: Vector3, figure_h_m: float) -> Vector3:
	return feet + Vector3(0.0, maxf(figure_h_m, 0.0) * 0.75, 0.0)


func alpha_of(id: String) -> float:
	return float(_occluders.get(id, {}).get("alpha", 1.0))


func is_fading(id: String) -> bool:
	return bool(_occluders.get(id, {}).get("fading", false))


## Force a whole group (e.g. one house roof + walls) faded/clear,
## e.g. on interior entry (43). Segment test still applies after
## the force is released.
func set_group_forced(group: String, forced: bool) -> int:
	var n := 0
	for id: String in _occluders:
		if String(_occluders[id]["group"]) == group and group != "":
			_occluders[id]["forced"] = forced
			n += 1
	return n


## Segment vs AABB slab test. Returns entry t in [0,1] or -1.
## t near 0 = at camera, near 1 = at target: only a pierce strictly
## between them occludes (an occluder behind Elyra never fades).
static func segment_aabb_t(from: Vector3, to: Vector3, aabb: AABB) -> float:
	var dir := to - from
	var t_min := 0.0
	var t_max := 1.0
	for axis: int in 3:
		var origin := from[axis]
		var d := dir[axis]
		var lo := aabb.position[axis]
		var hi := aabb.end[axis]
		if absf(d) < 0.000001:
			if origin < lo or origin > hi:
				return -1.0
		else:
			var t1 := (lo - origin) / d
			var t2 := (hi - origin) / d
			if t1 > t2:
				var swap := t1
				t1 = t2
				t2 = swap
			t_min = maxf(t_min, t1)
			t_max = minf(t_max, t2)
			if t_min > t_max:
				return -1.0
	return t_min


## One update tick. Returns ids whose alpha changed this tick.
func update(camera_pos: Vector3, target_pos: Vector3, delta: float) -> Array[String]:
	var changed: Array[String] = []
	var step := FADE_RATE * clampf(delta, 0.0, 0.25)
	for id: String in _occluders:
		var entry: Dictionary = _occluders[id]
		var want_fade := false
		if not bool(entry["protected"]):
			if bool(entry["forced"]):
				want_fade = true
			else:
				var inflate := EXIT_INFLATE if bool(entry["fading"]) \
					else ENTER_INFLATE
				var grown := (entry["aabb"] as AABB).grow(inflate)
				var t := segment_aabb_t(camera_pos, target_pos, grown)
				# t == 0 with the camera inside the grown AABB is
				# still occlusion (roof around the camera), not a
				# miss: fade unless the target is inside it too.
				want_fade = t >= 0.0 and t < 0.98 and (t > 0.02 or (grown.has_point(camera_pos) and not grown.has_point(target_pos)))
		entry["fading"] = want_fade
		var goal := float(entry["faded_alpha"]) if want_fade \
			else float(entry["base_alpha"])
		var alpha := move_toward(float(entry["alpha"]), goal, step)
		if not is_equal_approx(alpha, float(entry["alpha"])):
			entry["alpha"] = alpha
			_apply(entry, alpha)
			alpha_changed.emit(id, alpha)
			changed.append(id)
	return changed


func _apply(entry: Dictionary, alpha: float) -> void:
	var ref: Variant = entry.get("node_ref", null)
	if ref == null:
		return
	var node: Variant = (ref as WeakRef).get_ref()
	if node == null or not is_instance_valid(node):
		return
	if node.has_method("set_occlusion_alpha"):
		node.call("set_occlusion_alpha", alpha)
	elif node is GeometryInstance3D:
		(node as GeometryInstance3D).transparency = 1.0 - alpha
