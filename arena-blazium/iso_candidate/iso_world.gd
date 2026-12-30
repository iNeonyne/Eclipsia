class_name IsoWorld
extends RefCounted
## Elevation/collision model in grid space. Cells keyed Vector2i.
## kind: ground, stair, ramp, bridge, cliff, water, blocked (house/prop footprint)
## level: int elevation of the walkable surface (bridge = deck level; ground
## under a bridge is a separate visual layer, not walkable through the deck cell
## unless the actor is at deck level -- enforced by can_step dz rules).
const IsoMathScript := preload("res://iso_candidate/iso_math.gd")

var cells: Dictionary = {} # Vector2i -> {level:int, kind:String}
var default_level := 1


func set_cell(c: Vector2i, level: int, kind: String = "ground", dir: Vector2i = Vector2i(1, 0)) -> void:
	cells[c] = {"level": level, "kind": kind, "dir": dir} # dir: stair/bridge travel axis


func fill_rect(r: Rect2i, level: int, kind: String = "ground") -> void:
	for x in range(r.position.x, r.position.x + r.size.x):
		for y in range(r.position.y, r.position.y + r.size.y):
			set_cell(Vector2i(x, y), level, kind)


func cell_at(g: Vector2) -> Dictionary:
	var c := Vector2i(floori(g.x), floori(g.y))
	return cells.get(c, {"level": 0, "kind": "blocked", "dir": Vector2i(1,0)}) # outside map = blocked


func level_at(g: Vector2) -> float:
	# Stairs/ramps interpolate z across the cell along +x/+y entry axis stored
	# implicitly: use fractional position toward higher neighbour average.
	var cell := cell_at(g)
	var lvl := float(cell["level"])
	if cell["kind"] in ["stair", "ramp"]:
		var d: Vector2i = cell.get("dir", Vector2i(1, 0))
		var frac := g.x - floorf(g.x) if d.x == 1 else (1.0 - (g.x - floorf(g.x)) if d.x == -1 else (g.y - floorf(g.y) if d.y == 1 else 1.0 - (g.y - floorf(g.y))))
		return lvl - 1.0 + clampf(frac, 0.0, 1.0) # rises along dir only
	return lvl


static func _connector(kind: String) -> bool:
	return kind in ["stair", "ramp", "bridge"]


## Can an actor at surface level `from_z` step from cell a into cell b?
func can_step(a: Vector2, b: Vector2) -> bool:
	var ca := cell_at(a)
	var cb := cell_at(b)
	if cb["kind"] in ["blocked", "water", "cliff"]:
		return false
	var dz := int(cb["level"]) - int(ca["level"])
	if dz == 0:
		return true
	if absi(dz) == 1:
		# Level change only along the connector's travel axis (no side-entry).
		var move := b - a
		for cell in [ca, cb]:
			if _connector(cell["kind"]):
				var d: Vector2i = cell.get("dir", Vector2i(1, 0))
				if absf(move.x) >= absf(move.y) and d.x != 0:
					return true
				if absf(move.y) > absf(move.x) and d.y != 0:
					return true
		return false
	return false # cliff edge: no falling/climbing in Chapter 1


## Attempt a continuous move; axis-separated sliding so walls/cliffs slide.
## Returns {pos: Vector2, z: float, blocked: bool}
func move_actor(pos: Vector2, delta: Vector2) -> Dictionary:
	# Substep <=0.25 cell: no tunneling over water/cliff/blocked on dash/low FPS.
	var steps := maxi(1, int(ceil(delta.length() / 0.25)))
	var blocked_any := false
	for i in steps:
		var r := _move_step(pos, delta / float(steps))
		pos = r["pos"]
		blocked_any = blocked_any or r["blocked"]
	return {"pos": pos, "z": level_at(pos), "blocked": blocked_any}


func _move_step(pos: Vector2, delta: Vector2) -> Dictionary:
	var target := pos + delta
	var blocked := false
	if can_step(pos, target):
		pos = target
	else:
		blocked = true
		var tx := Vector2(target.x, pos.y)
		var ty := Vector2(pos.x, target.y)
		if can_step(pos, tx):
			pos = tx
		elif can_step(pos, ty):
			pos = ty
	return {"pos": pos, "z": level_at(pos), "blocked": blocked}
