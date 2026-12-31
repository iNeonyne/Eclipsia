extends Node
## Headless smoke + input-replay harness for the demo candidate.
## Boots the real demo scene, replays tests/smoke/replay_briarford.json
## through the same touch state a finger would set (touch.demo_set),
## and asserts movement / dialogue / flag / save-load outcomes.
## Prints SMOKE PASS/FAIL + JSON summary; exit 0 only if all steps pass.
## Run: blazium --headless --path game3d res://tests/smoke/smoke.tscn
## Headless logic only — POCO install/FPS/touch/thermal NOT RUN.

const DEMO_SCENE := "res://scenes/demo.tscn"
const REPLAY_PATH := "res://tests/smoke/replay_briarford.json"
const SMOKE_SAVE_DIR := "user://smoke_saves"

var demo: Node3D
var failures: Array[String] = []
var checks := 0


func _check(name: String, cond: bool, detail: String = "") -> void:
	checks += 1
	print(("SMOKE ok   " if cond else "SMOKE FAIL ") + name
			+ (("  (" + detail + ")") if detail != "" else ""))
	if not cond:
		failures.append(name + ((": " + detail) if detail != "" else ""))


func _frames(n: int) -> void:
	for i in n:
		await get_tree().physics_frame


func _ready() -> void:
	var replay: Variant = JSON.parse_string(FileAccess.get_file_as_string(REPLAY_PATH))
	if not (replay is Dictionary):
		_check("replay file parses", false, REPLAY_PATH)
		_finish()
		return
	demo = (load(DEMO_SCENE) as PackedScene).instantiate()
	add_child(demo)
	await _frames(5)
	# Isolate from the player's real save: fresh flags (in place, so the
	# DialogueState shared reference stays valid) + smoke-only save dir.
	demo.flags.clear()
	demo.saves = SaveSystem.new(SMOKE_SAVE_DIR)
	demo.saves.reset_slot(0)
	demo.player.position = demo.SPAWN
	demo.player.velocity = Vector3.ZERO
	for step in replay.get("steps", []):
		await _run_step(step)
	_finish()


func _run_step(step: Dictionary) -> void:
	match str(step.get("action", "")):
		"assert_boot":
			_check("demo booted with dialogue resource",
					demo.dialogue_resource != null
					and demo.player != null and demo.touch != null)
		"move":
			var v: Array = step.get("vector", [0, 0])
			var before: Vector3 = demo.player.position
			demo.touch.demo_set(Vector2(float(v[0]), float(v[1])))
			await _frames(int(step.get("frames", 1)))
			demo.touch.demo_set(Vector2.ZERO)
			var moved := before.distance_to(demo.player.position)
			_check("replay move", moved >= float(step.get("assert_moved_min", 0.0)),
					"moved=%.2fm" % moved)
		"attack":
			demo.touch.demo_set(Vector2.ZERO, true)
			await _frames(int(step.get("frames", 1)))
			_check("replay attack placeholder fires", demo.attack_t > 0.0
					or demo.slash.visible)
		"teleport":
			var p: Array = step.get("position", [0, 0, 0])
			demo.player.position = Vector3(float(p[0]), float(p[1]), float(p[2]))
			demo.player.velocity = Vector3.ZERO
		"wait_frames":
			await _frames(int(step.get("frames", 1)))
		"use":
			demo.touch.demo_set(Vector2.ZERO, false, true)
			await _frames(3)
		"advance":
			await demo._advance_dialogue()
			await _frames(2)
		"choose":
			var ok: bool = await demo._choose(str(step.get("text", "")))
			await _frames(2)
			_check("choose '" + str(step.get("text", "")) + "'", ok)
		"assert_dialogue":
			var line: DialogueLine = demo.dialogue_line
			_check("dialogue '" + str(step.get("id", "")) + "' showing",
					demo.dialogue_id == str(step.get("id", "")) and line != null
					and str(step.get("text_contains", "")) in line.text,
					line.text if line != null else "no line")
		"assert_no_dialogue":
			_check("dialogue closed", demo.dialogue_id == ""
					and not demo.dialogue_panel.visible)
		"assert_flag":
			_check("flag " + str(step.get("id", "")),
					str(demo.flags.get(step.get("id", ""), ""))
					== str(step.get("equals", "")),
					str(demo.flags))
		"assert_saved_flag":
			var r: Dictionary = demo.saves.load_slot(0)
			_check("saved flag " + str(step.get("id", "")),
					bool(r.get("ok", false))
					and str(r["data"]["flags"].get(step.get("id", ""), ""))
					== str(step.get("equals", "")),
					str(r.get("error", "")))
		_:
			_check("unknown replay action", false, str(step))


func _finish() -> void:
	var summary := {"checks": checks, "failures": failures,
			"verdict": "PASS" if failures.is_empty() and checks > 0 else "FAIL"}
	print("SMOKE_SUMMARY ", JSON.stringify(summary))
	print("SMOKE ", summary["verdict"], " checks=", checks,
			" failures=", failures.size())
	get_tree().quit(0 if summary["verdict"] == "PASS" else 1)
