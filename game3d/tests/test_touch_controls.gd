extends GdUnitTestSuite
## gdUnit4 tests for touch_controls state/signals (synthetic events +
## demo_set hook). Real finger/touch feel on POCO NOT RUN.

const TOUCH_SCRIPT := "res://scripts/demo/touch_controls.gd"


func _make_touch() -> CanvasLayer:
	var touch: CanvasLayer = load(TOUCH_SCRIPT).new()
	touch._ready()
	return touch


func test_demo_set_move_and_buttons() -> void:
	var touch := _make_touch()
	var events: Array[String] = []
	touch.attack_pressed.connect(func() -> void: events.append("atk"))
	touch.interact_pressed.connect(func() -> void: events.append("use"))
	touch.demo_set(Vector2(0.5, -0.25))
	assert_vector(touch.move_vector).is_equal(Vector2(0.5, -0.25))
	touch.demo_set(Vector2.ZERO, true)
	touch.demo_set(Vector2.ZERO, false, true)
	assert_array(events).is_equal(["atk", "use"])
	touch.free()


func test_joystick_drag_and_release() -> void:
	var touch := _make_touch()
	var press := InputEventScreenTouch.new()
	press.index = 1
	press.pressed = true
	press.position = Vector2(100, 200)
	touch._input(press)
	var drag := InputEventScreenDrag.new()
	drag.index = 1
	drag.position = Vector2(100 + 52, 200)  # full right deflection
	touch._input(drag)
	assert_vector(touch.move_vector).is_equal(Vector2(1, 0))
	var release := InputEventScreenTouch.new()
	release.index = 1
	release.pressed = false
	release.position = drag.position
	touch._input(release)
	assert_vector(touch.move_vector).is_equal(Vector2.ZERO)
	touch.free()


func test_button_tap_emits_and_deadzone() -> void:
	var touch := _make_touch()
	var events: Array[String] = []
	touch.attack_pressed.connect(func() -> void: events.append("atk"))
	var tap := InputEventScreenTouch.new()
	tap.index = 2
	tap.pressed = true
	tap.position = Vector2(578, 292)  # ATK button centre
	touch._input(tap)
	assert_array(events).is_equal(["atk"])
	assert_vector(touch.move_vector).is_equal(Vector2.ZERO)
	touch.free()


func test_dodge_tap_emits_and_owns_touch() -> void:
	var touch := _make_touch()
	var events: Array[String] = []
	touch.dodge_pressed.connect(func() -> void: events.append("dodge"))
	touch.attack_pressed.connect(func() -> void: events.append("atk"))
	var tap := InputEventScreenTouch.new()
	tap.index = 3
	tap.pressed = true
	tap.position = Vector2(578, 214)  # DODGE button centre
	touch._input(tap)
	assert_array(events).is_equal(["dodge"])
	assert_str(touch._btn_touch[3]).is_equal("dodge")
	assert_vector(touch.move_vector).is_equal(Vector2.ZERO)
	var release := InputEventScreenTouch.new()
	release.index = 3
	release.pressed = false
	release.position = tap.position
	touch._input(release)
	assert_bool(touch._btn_touch.has(3)).is_false()
	touch.free()


func test_demo_set_dodge_and_priority() -> void:
	var touch := _make_touch()
	var events: Array[String] = []
	touch.attack_pressed.connect(func() -> void: events.append("atk"))
	touch.interact_pressed.connect(func() -> void: events.append("use"))
	touch.dodge_pressed.connect(func() -> void: events.append("dodge"))
	touch.demo_set(Vector2.ZERO, false, false, true)
	assert_str(touch._btn_touch[99]).is_equal("dodge")
	# Priority atk > use > dodge; back-compat calls above stay valid.
	touch.demo_set(Vector2.ZERO, true, true, true)
	touch.demo_set(Vector2.ZERO, false, true, true)
	assert_array(events).is_equal(["dodge", "atk", "use"])
	touch.demo_set(Vector2.ZERO)
	assert_bool(touch._btn_touch.has(99)).is_false()
	touch.free()


func test_dodge_slide_off_cancels_held() -> void:
	var touch := _make_touch()
	var events: Array[String] = []
	touch.dodge_pressed.connect(func() -> void: events.append("dodge"))
	var press := InputEventScreenTouch.new()
	press.index = 4
	press.pressed = true
	press.position = Vector2(578, 214)
	touch._input(press)
	assert_str(touch._btn_touch[4]).is_equal("dodge")
	var drag := InputEventScreenDrag.new()
	drag.index = 4
	drag.position = Vector2(578 - 80, 214)  # beyond BTN_R + 20 slide-off
	touch._input(drag)
	assert_bool(touch._btn_touch.has(4)).is_false()
	assert_array(events).is_equal(["dodge"])  # fired on press only
	touch.free()
