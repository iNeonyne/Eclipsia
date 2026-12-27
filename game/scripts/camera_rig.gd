class_name CameraRig
extends Camera2D
## Follow camera for Elyra: deadzone + velocity lookahead + world clamp.
##
## Owned by Maker A; instantiated by Elyra (elyra.gd) as a top-level child
## so its world position is independent of Elyra's transform. Integrator
## wiring for a larger-than-screen world: set `world_bounds` to the playable
## world rect (and Elyra.camera_world_bounds, or this rig directly). With
## the current single-screen slice the default world rect equals the
## viewport, so the clamp pins the view exactly as before — deadzone and
## lookahead become visible as soon as the world is larger than the screen.
##
## Behaviour:
## - Deadzone: Elyra can move inside `deadzone_size` (centred on the camera)
##   without the camera moving at all.
## - Lookahead: the follow point leads Elyra by her velocity (capped), so
##   she runs toward visible space, not toward the screen edge.
## - Clamp: the view rect never leaves `world_bounds`; if the world is
##   smaller than the view on an axis, the camera centres on the world.
## - Smoothing: exponential approach (frame-rate independent), no overshoot.

var target: Node2D = null ## Elyra; set by Elyra on creation.
var world_bounds := Rect2(0.0, 0.0, 1280.0, 720.0)
var deadzone_size := Vector2(220.0, 140.0)
var lookahead_time := 0.35 ## Seconds of velocity to lead by.
var lookahead_max := 96.0
var follow_rate := 6.0 ## Exponential smoothing rate (1/s).
var enabled_follow := true

var _goal := Vector2.ZERO
var _has_goal := false


func _init() -> void:
	process_callback = Camera2D.CAMERA2D_PROCESS_PHYSICS


func _ready() -> void:
	top_level = true ## World-space position, independent of Elyra's node.
	position_smoothing_enabled = false ## Manual smoothing (deadzone-aware).
	enabled = true
	make_current()
	if target != null:
		snap_to_target()


func snap_to_target() -> void:
	if target == null:
		return
	_goal = _clamp_centre(target.global_position)
	global_position = _goal
	_has_goal = true
	reset_physics_interpolation()


func _physics_process(delta: float) -> void:
	# Physics tick: engine physics interpolation smooths render; a
	# render-frame camera would fight it (Godot warns + overrides).
	if not enabled_follow or target == null:
		return
	if not _has_goal:
		snap_to_target()
		return
	var follow_point := target.global_position + _lookahead()
	# Deadzone: only move the goal when the follow point leaves the box;
	# then move just enough to put it back on the box edge.
	var offset := follow_point - _goal
	var half := deadzone_size * 0.5
	var excess := Vector2(
		signf(offset.x) * maxf(0.0, absf(offset.x) - half.x),
		signf(offset.y) * maxf(0.0, absf(offset.y) - half.y))
	if excess != Vector2.ZERO:
		_goal = _clamp_centre(_goal + excess)
	var weight := 1.0 - exp(-follow_rate * delta)
	global_position = global_position.lerp(_goal, weight)
	global_position = _clamp_centre(global_position)


func _lookahead() -> Vector2:
	var velocity := Vector2.ZERO
	if target is CharacterBody2D:
		velocity = (target as CharacterBody2D).velocity
	elif "velocity" in target:
		velocity = target.get("velocity")
	return (velocity * lookahead_time).limit_length(lookahead_max)


## Clamp a camera centre so the whole view stays inside world_bounds.
func _clamp_centre(centre: Vector2) -> Vector2:
	var view := get_viewport_rect().size / zoom
	var min_centre := world_bounds.position + view * 0.5
	var max_centre := world_bounds.position + world_bounds.size - view * 0.5
	var out := centre
	out.x = (world_bounds.position.x + world_bounds.size.x * 0.5) if max_centre.x < min_centre.x \
		else clampf(centre.x, min_centre.x, max_centre.x)
	out.y = (world_bounds.position.y + world_bounds.size.y * 0.5) if max_centre.y < min_centre.y \
		else clampf(centre.y, min_centre.y, max_centre.y)
	return out


## Current goal centre (exposed for autotest/QA).
func goal_centre() -> Vector2:
	return _goal
