class_name Main3D
extends Node3D
## Composition root for the 3D isometric build (Playbook74 integrator ticket).
## Owns: greybox world instance (guarded), Elyra capsule PROTO body, locked
## iso camera follow rig, WASD + touch-joystick movement, and guarded wiring
## of DialogueBox / Hud / TouchControls / SaveGame / SecondBowlQuest.
## The capsule is a movement prototype only -- no placeholder art ships;
## final Elyra art replaces ElyraProto's mesh in a later ticket.

const GREYBOX_PATH := "res://scenes/greybox_briarford.tscn"
const DIALOGUE_PATH := "res://scripts/dialogue.gd"
const HUD_PATH := "res://scripts/hud.gd"
const TOUCH_PATH := "res://scripts/touch_controls.gd"
const SAVE_PATH_SCRIPT := "res://scripts/save_game.gd"
const QUEST_PATH := "res://scripts/quest_second_bowl.gd"

const CAMERA_PITCH_DEG := -35.264
const CAMERA_YAW_DEG := 45.0
const CAMERA_ORTHO_SIZE := 12.0
const MOVE_SPEED := 6.0
const GRAVITY := 24.0

# Ground-plane screen axes for the locked iso camera (yaw 45):
# screen-right and screen-up projected onto XZ, normalised.
const SCREEN_RIGHT := Vector3(0.707107, 0.0, -0.707107)
const SCREEN_UP := Vector3(-0.707107, 0.0, -0.707107)

var dialogue: Node = null ## DialogueBox (CanvasLayer), guarded.
var hud: Node = null ## Hud (CanvasLayer), guarded. NOT bound: bind() needs 2D Elyra.
var touch: Control = null ## TouchControls, guarded; read joystick_vector.
var save: Node = null ## SaveGame, guarded.
var quest: RefCounted = null ## SecondBowlQuest (static API), guarded.
var greybox_loaded := false

@onready var _elyra: CharacterBody3D = $ElyraProto
@onready var _rig: Node3D = $CameraRig
@onready var _camera: Camera3D = $CameraRig/Camera3D


func _ready() -> void:
	_lock_camera()
	_load_greybox()
	_wire_systems()
	_rig.global_position = _elyra.global_position


func _lock_camera() -> void:
	_camera.projection = Camera3D.PROJECTION_ORTHOGONAL
	_camera.size = CAMERA_ORTHO_SIZE
	_camera.rotation_degrees = Vector3(CAMERA_PITCH_DEG, CAMERA_YAW_DEG, 0.0)
	_camera.current = true


func _load_greybox() -> void:
	if not ResourceLoader.exists(GREYBOX_PATH):
		push_warning("Main3D: %s missing (sibling ticket); proto ground only." % GREYBOX_PATH)
		_proto_ground()
		return
	var packed := load(GREYBOX_PATH) as PackedScene
	if packed == null:
		push_warning("Main3D: %s failed to load; proto ground only." % GREYBOX_PATH)
		_proto_ground()
		return
	var world := packed.instantiate()
	world.name = "GreyboxBriarford"
	add_child(world)
	greybox_loaded = true
	var spawn := world.find_child("Marker_Spawn_Player", true, false) as Node3D
	if spawn == null:
		spawn = world.find_child("ElyraSpawn", true, false) as Node3D
	if spawn != null:
		_elyra.global_position = spawn.global_position + Vector3.UP


func _proto_ground() -> void:
	# Code-built collision slab so the proto body has a floor before the
	# greybox lands. Not art; removed once greybox_briarford.tscn exists.
	var body := StaticBody3D.new()
	body.name = "ProtoGround"
	var shape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(80.0, 1.0, 80.0)
	shape.shape = box
	shape.position.y = -0.5
	body.add_child(shape)
	add_child(body)


func _instantiate_script(path: String, node_name: String) -> Node:
	if not ResourceLoader.exists(path):
		push_warning("Main3D: %s missing; skipping %s." % [path, node_name])
		return null
	var script := load(path) as GDScript
	if script == null:
		push_warning("Main3D: %s failed to load; skipping %s." % [path, node_name])
		return null
	var node := script.new() as Node
	if node == null:
		push_warning("Main3D: %s is not a Node script; skipping." % path)
		return null
	node.name = node_name
	add_child(node)
	return node


func _wire_systems() -> void:
	save = _instantiate_script(SAVE_PATH_SCRIPT, "SaveGame")
	if save != null and save.has_method("load_now"):
		save.call("load_now")

	if ResourceLoader.exists(QUEST_PATH):
		var quest_script := load(QUEST_PATH) as GDScript
		if quest_script != null:
			quest = quest_script.new() as RefCounted

	dialogue = _instantiate_script(DIALOGUE_PATH, "DialogueBox")
	hud = _instantiate_script(HUD_PATH, "Hud")

	var touch_node := _instantiate_script(TOUCH_PATH, "TouchControls")
	if touch_node is Control:
		touch = touch_node
		var layer := CanvasLayer.new()
		layer.name = "TouchLayer"
		layer.layer = 5
		remove_child(touch)
		layer.add_child(touch)
		add_child(layer)
		touch.set_anchors_preset(Control.PRESET_FULL_RECT)

	_refresh_objective()


func _refresh_objective() -> void:
	if hud == null or not hud.has_method("set_objective"):
		return
	if quest != null and save != null and quest.has_method("displayed_objectives"):
		var objectives: Array = quest.call("displayed_objectives", save.get("state"))
		if not objectives.is_empty():
			hud.call("set_objective", str(objectives[0]))
			return
	hud.call("set_objective", "Explore Briarford")


func _input_vector() -> Vector2:
	var vec := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	if touch != null:
		var joy: Vector2 = touch.get("joystick_vector")
		if joy.length() > vec.length():
			vec = joy
	return vec.limit_length(1.0)


func _physics_process(delta: float) -> void:
	var talking := dialogue != null and dialogue.has_method("is_active") \
		and bool(dialogue.call("is_active"))
	var vec := Vector2.ZERO if talking else _input_vector()
	var move := SCREEN_RIGHT * vec.x + SCREEN_UP * -vec.y
	var velocity := _elyra.velocity
	velocity.x = move.x * MOVE_SPEED
	velocity.z = move.z * MOVE_SPEED
	velocity.y = -2.0 if _elyra.is_on_floor() else velocity.y - GRAVITY * delta
	_elyra.velocity = velocity
	_elyra.move_and_slide()
	if move.length() > 0.05:
		var target_yaw := atan2(move.x, move.z)
		_elyra.rotation.y = lerp_angle(_elyra.rotation.y, target_yaw, 12.0 * delta)
	# Camera rig follows position only; pitch/yaw stay locked on the camera.
	_rig.global_position = _rig.global_position.lerp(
		_elyra.global_position, 1.0 - exp(-8.0 * delta))


func _unhandled_input(event: InputEvent) -> void:
	# Wiring proof / debug entry: Interact starts the Ch1 opening sequence.
	if event.is_action_pressed("interact") and dialogue != null \
			and dialogue.has_method("start_sequence") \
			and not bool(dialogue.call("is_active")):
		dialogue.call("start_sequence", "ch1_wake")
