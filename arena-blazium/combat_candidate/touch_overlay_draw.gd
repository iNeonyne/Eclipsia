extends Control
## Drawing surface for a touch CanvasLayer. CanvasLayer itself cannot draw
## (cycle 1 defect: controls were invisible); this full-rect Control child
## delegates _draw to its owner's draw_touch_overlay(canvas) method.
## mouse_filter IGNORE so it never eats the touches it visualises.

var drawer: Object = null


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	set_anchors_preset(Control.PRESET_FULL_RECT)


func _draw() -> void:
	if drawer != null and drawer.has_method("draw_touch_overlay"):
		drawer.call("draw_touch_overlay", self)


func refresh() -> void:
	queue_redraw()
