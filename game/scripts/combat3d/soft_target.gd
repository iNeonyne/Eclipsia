class_name Combat3DSoftTarget
extends RefCounted
## Soft-target scoring (Playbook 77 §2-3). Pure + deterministic:
## candidates are Dictionaries {id:int, pos:Vector3, hp_frac:float,
## telegraphing:bool, alive:bool}. Priority: telegraphing threat >
## facing-cone centrality > distance > low HP% tiebreak > stickiness.
## No hard lock, no camera effect (fixed iso rotation).

const DEFAULT_RANGE := 4.5 ## ~1.2x Dual reach extension (77 §3, proposal)
const DEFAULT_CONE_DEG := 50.0 ## 77 §3 proposal 35-50; Dual strongest

static func pick(candidates: Array, origin: Vector3, facing: Vector3,
		last_attacked_id: int = -1, max_range: float = DEFAULT_RANGE,
		cone_deg: float = DEFAULT_CONE_DEG) -> int:
	var best_id := -1
	var best_score := -INF
	var flat_facing := Vector3(facing.x, 0.0, facing.z)
	if flat_facing.length_squared() < 0.0001:
		flat_facing = Vector3(0, 0, -1)
	flat_facing = flat_facing.normalized()
	for c in candidates:
		if not bool(c.get("alive", true)):
			continue
		var to: Vector3 = c["pos"] - origin
		to.y = 0.0
		var dist := to.length()
		if dist > max_range or dist < 0.001:
			continue
		var cosang := clampf(flat_facing.dot(to / dist), -1.0, 1.0)
		var ang_deg := rad_to_deg(acos(cosang))
		# Point-blank enemies are valid even behind (touch forgiveness);
		# beyond 1.2 m the cone applies.
		if ang_deg > cone_deg and dist > 1.2:
			continue
		var score := 0.0
		if bool(c.get("telegraphing", false)):
			score += 100.0
		score += (1.0 - ang_deg / 180.0) * 40.0 # centrality
		score += (1.0 - dist / max_range) * 30.0 # nearer wins
		score += (1.0 - clampf(float(c.get("hp_frac", 1.0)), 0.0, 1.0)) * 2.0
		if int(c["id"]) == last_attacked_id:
			score += 5.0 # combo stickiness, never overrides threat
		# Deterministic tiebreak: lower id wins exact ties.
		if score > best_score + 0.0001 or (absf(score - best_score) <= 0.0001
				and (best_id == -1 or int(c["id"]) < best_id)):
			best_score = score
			best_id = int(c["id"])
	return best_id
