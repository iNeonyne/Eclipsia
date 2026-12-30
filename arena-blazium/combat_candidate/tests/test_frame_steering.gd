extends SceneTree
## Frame data + steering + A-114 tests. Run headless with blazium -s.
const FrameData := preload("res://combat_candidate/frame_data.gd")
const Steering := preload("res://combat_candidate/context_steering.gd")
const BladeData := preload("res://combat_candidate/elyra_blade/blade_data.gd")
const DummyScript := preload("res://combat_candidate/enemy_dummy.gd")
var failures := 0
var total := 0

func check(name: String, ok: bool) -> void:
	total += 1
	if not ok:
		failures += 1
		print("FAIL ", name)

func _init() -> void:
	check("frame data validates", FrameData.validate().is_empty())
	check("enemy telegraph=RED wedge", FrameData.row(&"enemy_swipe")["telegraph_shape"] == &"red_wedge")
	check("enemy total", absf(FrameData.total_s(&"enemy_swipe") - 1.53) < 0.001)
	check("frames 60fps", FrameData.frames(0.65) == 39)
	for i in 3:
		var r := FrameData.row(StringName("blade_slash_%d" % (i + 1)))
		var c: Dictionary = BladeData.COMBO[i]
		check("blade%d sync startup" % i, absf(float(r["startup_s"]) - float(c["assemble"])) < 0.001)
		check("blade%d sync active" % i, absf(float(r["active_s"]) - float(c["swing"])) < 0.001)
		check("blade%d sync recovery" % i, absf(float(r["recovery_s"]) - float(c["recovery"])) < 0.001)
	check("A-114 dual disabled Ch1", not BladeData.is_form_enabled(&"dual", 1))
	check("A-114 blade enabled Ch1", BladeData.is_form_enabled(&"crystal_blade", 1))
	# Steering: clear path exact, neighbour ahead deflects, boxed stops.
	check("steer clear", Steering.steer(Vector2.ZERO, Vector2.RIGHT, []).is_equal_approx(Vector2.RIGHT))
	var deflected := Steering.steer(Vector2.ZERO, Vector2.RIGHT, [Vector2(30, 0)])
	check("steer separation deflects", deflected != Vector2.ZERO and absf(deflected.y) > 0.1)
	var boxed := Steering.steer(Vector2.ZERO, Vector2.RIGHT,
			[Vector2(20, 0), Vector2(-20, 0), Vector2(0, 20), Vector2(0, -20),
			Vector2(14, 14), Vector2(14, -14), Vector2(-14, 14), Vector2(-14, -14)])
	check("steer boxed stops", boxed == Vector2.ZERO)
	check("slot claim ok", Steering.claim_allowed([], 0))
	check("slot escape gap enforced", not Steering.claim_allowed([0, 1, 2, 4, 5, 6], 7))
	check("slot adjacent cap", not Steering.claim_allowed([0, 1, 2], 3))
	# Enemy movement: approaches idle, holds during windup.
	var dummy = DummyScript.new()
	root.add_child(dummy)
	dummy.position = Vector2.ZERO
	dummy.target_position = Vector2(260, 0)
	dummy.advance(0.5)
	check("enemy approaches", dummy.position.x > 40.0)
	dummy.position = Vector2.ZERO
	dummy.target_position = Vector2(100, 0)
	check("enemy attack starts", dummy.try_start_attack())
	dummy.advance(0.3)
	check("enemy holds windup", dummy.position == Vector2.ZERO)
	check("steer stacked deflects", Steering.steer(Vector2.ZERO, Vector2.RIGHT, [Vector2.ZERO], [], 76.0, 1) != Vector2.RIGHT)
	check("steer close neighbour deflects", Steering.steer(Vector2.ZERO, Vector2.RIGHT, [Vector2(10, 0)]) != Vector2.RIGHT)
	check("claim slot bounds", not Steering.claim_allowed([], 8) and not Steering.claim_allowed([], -1))
	print("FRAME_STEERING %d/%d PASS" % [total - failures, total])
	quit(1 if failures > 0 else 0)
