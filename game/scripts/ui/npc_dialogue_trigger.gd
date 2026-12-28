class_name NpcDialogueTrigger
extends Area2D
## Cycle 8 Q4 candidate NPC: candidate cast sprite (CastCatalog) + a
## dialogue trigger over the writer's existing sequences. Emits
## dialogue_requested(sequence_id, npc_id); the integrator connects it
## to DialogueBox.start_sequence and owns flags/save. This node never
## writes state and never starts dialogue by itself on proximity —
## the player presses USE/E (fixed story, no surprise cutscenes).
##
## Readability/grounding (candidate, visual QC + capture still owed):
## the prompt is text on a dark scrim panel, sized to its text and
## centred over the head at a height derived from the cast cell and
## world_scale (CastCatalog.prompt_position) — Maren's prompt sits
## higher than Nia's, and both track scale, instead of one hard-coded
## offset floating differently over every NPC. A soft ellipse contact
## shadow and a foot-footprint CollisionShape2D sit on the foot pivot
## (the node origin, where Y-sort already keys). The footprint shape
## ships inert — layer/mask 0, monitoring/monitorable off — so it
## documents the feet for the integrator/QA without changing physics
## or proximity, which stays distance-based via set_player_position.
##
## Integrator use:
##   var npc := NpcDialogueTrigger.new()
##   npc.setup("nia", "meet_nia_maren", registry)
##   npc.position = ...; add_child(npc)
##   npc.dialogue_requested.connect(func(seq, _id): dialogue.start_sequence(seq))
##   # per frame / on interact action:
##   npc.set_player_position(elyra.position)
##   if interact_pressed: npc.try_interact(state_dict)

signal dialogue_requested(sequence_id: String, npc_id: String)
signal prompt_changed(visible: bool, npc_id: String)

const Catalog := preload("res://scripts/ui/cast_catalog.gd")
const Registry := preload("res://scripts/ui/dialogue_trigger_registry.gd")

const PROMPT_FONT_SIZE := 20
const PROMPT_MIN_WIDTH := 180.0
const PROMPT_PAD := Vector2(14.0, 7.0) ## scrim padding around text
## Footprint width as a fraction of the scaled cell width; height is
## squashed by FOOT_ISO_SQUASH so feet read as an iso ground contact,
## not a circle standing on the sprite.
const FOOT_WIDTH_FRACTION := 0.36
const FOOT_ISO_SQUASH := 0.35
const SHADOW_WIDTH_FRACTION := 0.62
const SHADOW_COLOR := Color(0.0, 0.0, 0.0, 0.28)

@export var npc_id: String = "nia" ## cast id in CastCatalog (nia/maren/alba)
@export var trigger_id: String = "" ## writer trigger, e.g. meet_nia_maren
@export var interact_radius: float = 110.0
@export var world_scale: float = 0.20: ## 512x640 candidate cell -> ~112px body
	set(value):
		world_scale = value
		if _sprite != null:
			_build()
@export var display_name: String = ""
var prompt_anchor := Vector2.INF ## authored interact centre; INF = own pos
var prompt_enabled := true: ## story gating (integrator-owned)
	set(value):
		prompt_enabled = value
		if _sprite != null:
			_build()

var _registry: RefCounted = null
var _sprite: AnimatedSprite2D = null
var _prompt: PanelContainer = null
var _prompt_label: Label = null
var _shadow: Polygon2D = null
var _foot_shape: CollisionShape2D = null
var _player_near := false
var _player_position := Vector2.INF


func setup(p_npc_id: String, p_trigger_id: String,
		registry: RefCounted = null) -> void:
	npc_id = p_npc_id
	trigger_id = p_trigger_id
	_registry = registry
	## Build even before entering the tree so setup() alone yields a
	## complete NPC; _ready() rebuilds on tree entry (theme metrics).
	_build()


func _ready() -> void:
	y_sort_enabled = true
	_build()


func _clear_built() -> void:
	for node: Node in [_sprite, _prompt, _shadow, _foot_shape]:
		if node != null:
			remove_child(node)
			node.queue_free()
	_sprite = null
	_prompt = null
	_prompt_label = null
	_shadow = null
	_foot_shape = null


func _build() -> void:
	if _registry == null:
		_registry = Registry.new()
	_clear_built()
	## Inert by default: see header. Proximity is distance-based.
	collision_layer = 0
	collision_mask = 0
	monitoring = false
	monitorable = false
	var scale_factor := maxf(world_scale, 0.01)
	var cell := Catalog.cell_size(npc_id)
	if cell == Vector2.ZERO: ## Unknown id: keep marker/footprint sane.
		cell = Vector2(190.0, 314.0)

	_shadow = Polygon2D.new()
	_shadow.name = "FootShadow"
	_shadow.polygon = _ellipse_points(
		cell.x * SHADOW_WIDTH_FRACTION * scale_factor * 0.5)
	_shadow.color = SHADOW_COLOR
	_shadow.show_behind_parent = true
	add_child(_shadow)

	_foot_shape = CollisionShape2D.new()
	_foot_shape.name = "FootFootprint"
	var rect := RectangleShape2D.new()
	rect.size = foot_footprint_size()
	_foot_shape.shape = rect
	add_child(_foot_shape)

	_sprite = AnimatedSprite2D.new()
	_sprite.name = "CastSprite"
	_sprite.sprite_frames = Catalog.load_frames(npc_id)
	_sprite.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_sprite.scale = Vector2.ONE * scale_factor
	_sprite.offset = Catalog.foot_offset(npc_id, 1.0)
	if _sprite.sprite_frames != null \
			and _sprite.sprite_frames.has_animation(&"idle"):
		_sprite.play(&"idle")
	add_child(_sprite)

	_prompt_label = Label.new()
	var label_name := display_name if display_name != "" \
		else Catalog.speaker_name(npc_id)
	# Mobile-only (PB29): the verb is the USE touch button, no key.
	_prompt_label.text = "USE — " + label_name
	_prompt_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_prompt_label.add_theme_font_size_override("font_size", PROMPT_FONT_SIZE)
	_prompt_label.add_theme_color_override("font_color",
		Color(1.0, 0.92, 0.68))
	## Dark outline under the scrim: text stays readable even where a
	## bright banner/marble edge shows past the panel border.
	_prompt_label.add_theme_color_override("font_outline_color",
		Color(0.0, 0.0, 0.0, 0.95))
	_prompt_label.add_theme_constant_override("outline_size", 6)
	_prompt_label.mouse_filter = Control.MOUSE_FILTER_IGNORE

	_prompt = PanelContainer.new()
	_prompt.name = "InteractPrompt"
	var scrim := StyleBoxFlat.new()
	scrim.bg_color = Color(0.04, 0.03, 0.09, 0.88)
	scrim.border_color = Color(1.0, 0.78, 0.28, 0.9)
	scrim.set_border_width_all(2)
	scrim.set_corner_radius_all(8)
	scrim.set_content_margin_all(0.0)
	_prompt.add_theme_stylebox_override("panel", scrim)
	_prompt.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_prompt.add_child(_prompt_label)
	add_child(_prompt)
	## Size to the actual text (long names widen the scrim instead of
	## clipping), then place from the cast cell height, not a constant.
	var text_size := _prompt_label.get_minimum_size()
	var prompt_size := Vector2(
		maxf(PROMPT_MIN_WIDTH, text_size.x + PROMPT_PAD.x * 2.0),
		text_size.y + PROMPT_PAD.y * 2.0)
	_prompt.size = prompt_size
	_prompt.position = Catalog.prompt_position(
		npc_id, scale_factor, prompt_size)
	_prompt.visible = _player_near and prompt_enabled


func _ellipse_points(radius_x: float) -> PackedVector2Array:
	var points := PackedVector2Array()
	var radius_y := radius_x * FOOT_ISO_SQUASH
	for i in 24:
		var angle := TAU * float(i) / 24.0
		points.append(Vector2(cos(angle) * radius_x, sin(angle) * radius_y))
	return points


## Foot footprint in world units, centred on the foot pivot (origin).
func foot_footprint_size() -> Vector2:
	var cell_width := Catalog.cell_size(npc_id).x
	if cell_width <= 0.0:
		cell_width = 190.0
	var width := cell_width * FOOT_WIDTH_FRACTION \
		* maxf(world_scale, 0.01)
	return Vector2(width, width * FOOT_ISO_SQUASH)


## Prompt rect in local (foot-origin) space, for QA/integrator checks.
func prompt_rect() -> Rect2:
	if _prompt == null:
		return Rect2()
	return Rect2(_prompt.position, _prompt.size)


func is_prompt_visible() -> bool:
	return _prompt != null and _prompt.visible


## Integrator feeds the player position (no group/world coupling here).
func set_player_position(pos: Vector2) -> void:
	_player_position = pos
	var centre := prompt_anchor if prompt_anchor != Vector2.INF else global_position
	var near := prompt_enabled and pos.distance_to(centre) <= interact_radius
	if near != _player_near:
		_player_near = near
		if _prompt != null:
			_prompt.visible = near
		prompt_changed.emit(near, npc_id)


func is_player_near() -> bool:
	return _player_near


## Fire if near and gating allows. Returns the registry verdict dict.
func try_interact(state: Dictionary = {}) -> Dictionary:
	if not prompt_enabled:
		return {"ok": false, "reason": "prompt_disabled",
			"sequence_id": ""}
	if not _player_near:
		return {"ok": false, "reason": "not_near", "sequence_id": ""}
	if _registry == null:
		_registry = Registry.new()
	var verdict: Dictionary = _registry.call("can_fire", trigger_id, state)
	if bool(verdict.get("ok", false)):
		dialogue_requested.emit(String(verdict["sequence_id"]), npc_id)
	return verdict
