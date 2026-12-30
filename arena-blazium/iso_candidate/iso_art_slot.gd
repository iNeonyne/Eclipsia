class_name IsoArtSlot
extends RefCounted
## Art slot contract: every iso sprite placed in a scene declares footprint
## (grid), anchor (normalized sprite point pinned to footprint south vertex),
## elevation, and reserved moving-part anchors (door/sign/lantern/smoke...)
## so animation can be added later without remaking art (user 2026-12-30).
## Slots are data; scene builds Sprite2D + CanvasTexture(diffuse+Laigter
## normal+specular) from them. Candidate art swaps by changing paths only.

var id: String
var footprint: Rect2 # grid units
var level: int
var diffuse_path: String
var normal_path: String
var specular_path: String
var anchor_norm: Vector2 # 0..1 in sprite, pinned to footprint south vertex
var display_scale: float
var tint: Color
var anchors: Dictionary # name -> Vector2 normalized (moving parts later)
var occluder: bool


func _init(p_id: String, p_footprint: Rect2, p_level: int, p_diffuse: String,
		p_anchor: Vector2, p_scale: float = 1.0, p_tint: Color = Color.WHITE,
		p_anchors: Dictionary = {}, p_occluder: bool = true) -> void:
	id = p_id
	footprint = p_footprint
	level = p_level
	diffuse_path = p_diffuse
	normal_path = p_diffuse.replace(".png", "_n.png")
	specular_path = p_diffuse.replace(".png", "_s.png")
	anchor_norm = p_anchor
	display_scale = p_scale
	tint = p_tint
	anchors = p_anchors
	occluder = p_occluder


## Grid point the anchor pins to: footprint south vertex (max x, max y corner
## in screen terms = bottom vertex of footprint diamond).
func anchor_grid() -> Vector2:
	return footprint.position + footprint.size


## Sprite2D offset so anchor_norm lands on node origin (footprint vertex).
func sprite_offset(tex_size: Vector2) -> Vector2:
	return -anchor_norm * tex_size


## World(screen) position of a named moving-part anchor, given node origin.
func anchor_screen(name: String, tex_size: Vector2, origin_screen: Vector2) -> Vector2:
	if not anchors.has(name):
		return origin_screen
	var n: Vector2 = anchors[name]
	return origin_screen + (n - anchor_norm) * tex_size * display_scale
