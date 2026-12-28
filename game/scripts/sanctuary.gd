class_name Sanctuary
extends Node2D
## Golden shrine landmark + sanctuary (Gate 1A greybox, Godot port).
##
## Origin is the FOOT line of the shrine: the sprite is drawn upward from
## y=0 and the node lives in Main's y-sorted world container, so Elyra
## walking north of the shrine (smaller foot-Y) is drawn behind it and
## walking south is drawn in front. Collision is a foot box at the plinth
## base only (92x24) — narrower than the 155 px sprite — never sprite bounds.
##
## Interact shape = drawn shape: the gold ground ring is an ellipse with
## radii (INTERACT_RADIUS, INTERACT_RADIUS * 0.5) and is_in_range() tests
## exactly that ellipse.
##
## Rest / respawn / fast-travel policy lives in Main; this node owns its
## identity, discovered state and respawn point.

signal discovered(sanctuary: Sanctuary)

const INTERACT_RADIUS := 124.0
const FOOT_BOX_SIZE := Vector2(92.0, 24.0)
const SPRITE_TARGET_HEIGHT := 190.0
const SPRITE_CANDIDATES: Array[String] = [
	"res://assets/props/prop_sanctuary_shrine.png",
	"res://assets/sanctuary.png",
	"res://assets/props/sanctuary.png",
	"res://assets/shrine.png",
]

## Playbook 95 closed service list. Adding a service (shop/craft/
## storage) is a scope decision, never a sanctuary ticket. A shrine
## (Banner Road) is a landmark only: examine/resonance, NEVER a
## respawn or fast-travel node (95 §1, 21 §9.2).
## "repair" + "skill_reset" added cycle12 (S-12): canon sanctuaries
## provide healing/repair/saving/skill management/skill-tree resets
## (doc00 §13, doc01, doc02; doc03: sanctuary rest = full
## heal/repair, free respec at sanctuaries, crystal ranks
## permanent, resets only here). Execution lives in
## Main3D.try_sanctuary_service; see gate1a-cycle12 evidence for
## what is still NOT PASS (no allocatable skill state, no crystal
## integrity pool in the 3D main path). Cycle16: the service UI
## IS reachable from the live sanctuary interact (rest, then
## menu; resonance dialogue takes precedence on that one visit).
const SERVICES: Array[String] = ["activate", "rest_heal", "save_point",
	"respawn_anchor", "fast_travel", "cleanse_beat", "repair",
	"skill_reset"]
const SHRINE_SERVICES: Array[String] = ["examine", "resonance"]
const KIND_SANCTUARY := &"sanctuary"
const KIND_SHRINE := &"shrine"
const SAFETY_RADIUS := 180.0 ## px ellipse x-radius; no aggro inside (95).

var sanctuary_id: StringName = &"western_shrine"
var node_kind: StringName = KIND_SANCTUARY
var _ledger: RefCounted = null ## SanctuaryLedger, attached by integrator.
var display_name := "Western Shrine Sanctuary"
var is_discovered := false
var player_near := false ## Set by Main; brightens the prompt ring.
## Where Elyra reappears: south of the plinth, clear of the foot box.
var respawn_offset := Vector2(0.0, 76.0)

var _sprite: Texture2D = null
var _pulse := 0.0


func _ready() -> void:
	y_sort_enabled = true
	# Foot-box collision: plinth base only, so Elyra can hug the shrine
	# sides and pass behind/in front without clipping or invisible walls.
	var body := StaticBody2D.new()
	body.name = "FootBox"
	var shape := CollisionShape2D.new()
	var rect := RectangleShape2D.new()
	rect.size = FOOT_BOX_SIZE
	shape.shape = rect
	shape.position = Vector2(0.0, -FOOT_BOX_SIZE.y * 0.5 + 4.0)
	body.add_child(shape)
	add_child(body)
	for path: String in SPRITE_CANDIDATES:
		if ResourceLoader.exists(path):
			_sprite = load(path) as Texture2D
			break


func _process(delta: float) -> void:
	_pulse += delta * 2.2
	queue_redraw()


## Exact test of the drawn interact ellipse.
func is_in_range(world_pos: Vector2) -> bool:
	var local := world_pos - global_position
	var nx := local.x / INTERACT_RADIUS
	var ny := local.y / (INTERACT_RADIUS * 0.5)
	return nx * nx + ny * ny <= 1.0


func respawn_point() -> Vector2:
	return global_position + respawn_offset


func mark_discovered() -> bool:
	if node_kind == KIND_SHRINE:
		return false # shrines are seen, never discovered as travel nodes
	if is_discovered:
		return false
	is_discovered = true
	if _ledger != null:
		_ledger.call("discover", String(sanctuary_id))
	discovered.emit(self)
	queue_redraw()
	return true


## Restore discovered state from the save's discovered_sanctuaries
## list without emitting `discovered` (loading is not discovering).
## Exact, not sticky: loading a slot that lacks this sanctuary
## un-discovers it (no fast-travel node leaking across slots), and
## a shrine never becomes discovered even if a save lists it.
## Returns the restored discovered state.
func restore_discovered(saved_ids: Array) -> bool:
	is_discovered = node_kind != KIND_SHRINE \
		and saved_ids.has(String(sanctuary_id))
	queue_redraw()
	return is_discovered


static func services_for(kind: StringName) -> Array[String]:
	# Fail closed: an unknown/corrupt kind grants no services,
	# never the full sanctuary list.
	if kind == KIND_SHRINE:
		return SHRINE_SERVICES.duplicate()
	if kind == KIND_SANCTUARY:
		return SERVICES.duplicate()
	return []


static func is_service_allowed(kind: StringName, service: String) -> bool:
	return services_for(kind).has(service)


## Errors for any service outside the closed list for `kind`.
static func validate_services(kind: StringName, services: Array) -> Array[String]:
	var errors: Array[String] = []
	if kind != KIND_SANCTUARY and kind != KIND_SHRINE:
		errors.append("unknown sanctuary kind: " + String(kind))
	for service: Variant in services:
		if not is_service_allowed(kind, String(service)):
			errors.append("service not in closed list for %s: %s"
				% [String(kind), String(service)])
	return errors


func services() -> Array[String]:
	return services_for(node_kind)


func can_use_service(service: String) -> bool:
	if not is_service_allowed(node_kind, service):
		return false
	# Travel/respawn/repair/reset need discovery; activate is how
	# discovery happens. Resets are sanctuary-only (doc01/doc02).
	if service in ["fast_travel", "respawn_anchor", "repair",
			"skill_reset"] and not is_discovered:
		return false
	return true


## Attach the fast-travel/cleanse ledger (scripts/world/
## sanctuary_ledger.gd). Discovery/rest then mirror into it; the
## node still owns only identity + respawn point.
func attach_ledger(ledger: RefCounted) -> void:
	_ledger = ledger
	if _ledger != null and is_discovered:
		_ledger.call("discover", String(sanctuary_id))


## Rest through the ledger when attached (sets respawn anchor);
## shrines refuse. Returns {ok, reason, services}.
func rest() -> Dictionary:
	if node_kind == KIND_SHRINE:
		return {"ok": false, "reason": "shrine_not_sanctuary", "services": []}
	mark_discovered()
	if _ledger != null:
		return _ledger.call("rest", String(sanctuary_id))
	return {"ok": true, "reason": "", "services": services()}


## Safety ellipse (same dimetric shape as the interact ring, larger):
## enemies leash/reset at this edge, never camp the exit (95).
func is_inside_safety(world_pos: Vector2) -> bool:
	if node_kind == KIND_SHRINE:
		return false
	var local := world_pos - global_position
	var nx := local.x / SAFETY_RADIUS
	var ny := local.y / (SAFETY_RADIUS * 0.5)
	return nx * nx + ny * ny <= 1.0


## Fast travel may only target a discovered sanctuary other than the
## one Elyra is standing at. Pure: testable without a scene.
static func can_fast_travel_to(target_id: String, from_id: String,
		discovered_ids: Array) -> bool:
	return target_id != "" and target_id != from_id \
		and discovered_ids.has(target_id)


## Next fast-travel destination cycling `ordered_ids` after `from_id`
## (Main's rest-again stub policy), or "" when none is discovered.
static func next_fast_travel_target(ordered_ids: Array, from_id: String,
		discovered_ids: Array) -> String:
	var start := ordered_ids.find(from_id)
	for i in range(1, ordered_ids.size() + 1):
		var candidate := String(ordered_ids[(start + i) % ordered_ids.size()]) \
			if not ordered_ids.is_empty() else ""
		if can_fast_travel_to(candidate, from_id, discovered_ids):
			return candidate
	return ""


func _draw() -> void:
	# Landmark light beam: the shrine is the area landmark, readable from
	# the battlefield spawn and from the banner road (level_design skill:
	# one landmark per area, framed at decision points).
	var beam_alpha := 0.10 + 0.04 * sin(_pulse)
	draw_colored_polygon(PackedVector2Array([
		Vector2(-16.0, -SPRITE_TARGET_HEIGHT), Vector2(16.0, -SPRITE_TARGET_HEIGHT),
		Vector2(44.0, -SPRITE_TARGET_HEIGHT - 260.0),
		Vector2(-44.0, -SPRITE_TARGET_HEIGHT - 260.0),
	]), Color(1.0, 0.82, 0.35, beam_alpha))
	# Interact ring on the ground (dimetric ellipse, = is_in_range shape).
	var ring_alpha := 0.8 if player_near else 0.32
	var ring := PackedVector2Array()
	for i in 49:
		var angle := TAU * float(i) / 48.0
		ring.append(Vector2(cos(angle) * INTERACT_RADIUS,
			sin(angle) * INTERACT_RADIUS * 0.5))
	draw_polyline(ring, Color(1.0, 0.82, 0.35, ring_alpha), 2.5)
	# Warm light pool + contact shadow at the foot line.
	draw_circle(Vector2(0.0, -6.0), 66.0 + sin(_pulse) * 4.0,
		Color(1.0, 0.8, 0.35, 0.13))
	_draw_ellipse(Vector2(0.0, 3.0), 52.0, 13.0, Color(0.0, 0.0, 0.0, 0.35))

	if _sprite != null:
		var tex_size := _sprite.get_size()
		var draw_size := tex_size * (SPRITE_TARGET_HEIGHT / maxf(tex_size.y, 1.0))
		var tint := Color.WHITE if is_discovered else Color(0.92, 0.9, 0.86)
		draw_texture_rect(_sprite,
			Rect2(Vector2(-draw_size.x * 0.5, -draw_size.y), draw_size), false, tint)
	else:
		_draw_fallback_shrine()

	if player_near:
		var font := ThemeDB.fallback_font
		# Shrines are examine/resonance only (95 §1): the prompt
		# must never promise rest/respawn/fast-travel there.
		var text := ("E / USE — examine %s" % display_name) \
			if node_kind == KIND_SHRINE \
			else ("E / USE — rest at %s" % display_name)
		var text_size := font.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1.0, 19)
		draw_string(font, Vector2(-text_size.x * 0.5, -SPRITE_TARGET_HEIGHT - 18.0),
			text, HORIZONTAL_ALIGNMENT_LEFT, -1.0, 19, Color(1.0, 0.9, 0.55))


func _draw_fallback_shrine() -> void:
	# Drawn shrine: white marble plinth, gold arch, floating Radiance crystal.
	var marble := Color(0.93, 0.91, 0.86)
	var gold := Color(1.0, 0.78, 0.28)
	draw_colored_polygon(PackedVector2Array([
		Vector2(-46.0, 0.0), Vector2(46.0, 0.0), Vector2(34.0, -20.0), Vector2(-34.0, -20.0),
	]), marble)
	draw_colored_polygon(PackedVector2Array([
		Vector2(-34.0, -20.0), Vector2(34.0, -20.0), Vector2(26.0, -34.0), Vector2(-26.0, -34.0),
	]), Color(0.82, 0.8, 0.74))
	draw_rect(Rect2(-30.0, -120.0, 10.0, 88.0), marble)
	draw_rect(Rect2(20.0, -120.0, 10.0, 88.0), marble)
	draw_arc(Vector2(0.0, -120.0), 30.0, PI, TAU, 32, gold, 7.0)
	var cy := -78.0 + sin(_pulse) * 4.0
	draw_colored_polygon(PackedVector2Array([
		Vector2(0.0, cy - 20.0), Vector2(11.0, cy), Vector2(0.0, cy + 20.0), Vector2(-11.0, cy),
	]), Color(1.0, 0.82, 0.3))


func _draw_ellipse(centre: Vector2, radius_x: float, radius_y: float, color: Color) -> void:
	var points := PackedVector2Array()
	for i in 36:
		var angle := TAU * float(i) / 36.0
		points.append(centre + Vector2(cos(angle) * radius_x, sin(angle) * radius_y))
	draw_colored_polygon(points, color)
