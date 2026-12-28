extends AutoworkTest
## Integrator lane (cycle1 lane6 escalation): Main3D must not discard
## SaveGame corrupt/recovered slot status, and must refuse an ok=false
## front-end load instead of silently starting a default new game.
## Test seams only: never reads/writes the real save slots.
## Device/touch/visual verdict: NOT RUN.


func _main_with_rows(rows: Array) -> Main3D:
	var main := Main3D.new()
	main.persist_enabled = false
	main.slot_summary_override = func(slot: int) -> Dictionary:
		var row: Dictionary = rows[slot]
		return row
	return main


func test_corrupt_and_recovered_summaries_survive_main() -> void:
	var rows: Array = [
		{"slot": 0, "ok": false, "status": "corrupt", "source": "default",
			"errors": ["primary: corrupt JSON", "backup: no file"],
			"saved_at_unix": 0},
		{"slot": 1, "ok": true, "status": "recovered", "source": "backup",
			"errors": ["primary: corrupt JSON"], "saved_at_unix": 0},
		{"slot": 2, "ok": true, "status": "occupied", "source": "primary",
			"errors": [], "saved_at_unix": 1798000000},
	]
	var main := _main_with_rows(rows)
	var out := main._slot_summaries()
	assert_eq(out.size(), 3)
	# saved_at_unix <= 0 no longer collapses damaged/recovered to {}.
	assert_eq(String(out[0].get("status", "")), "corrupt")
	assert_eq((out[0].get("errors", []) as Array).size(), 2)
	assert_eq(String(out[1].get("status", "")), "recovered")
	assert_eq((out[1].get("errors", []) as Array).size(), 1)
	assert_eq(String(out[2].get("status", "")), "occupied")
	# Title data path end-to-end: FrontEndFlow pulls via the same
	# slot_provider Main3D wires in _wire_lanes.
	var fe := FrontEndFlow.new()
	fe.slot_provider = main._slot_summaries
	var shown := fe.slot_summaries()
	assert_true(FrontEndFlow.is_corrupt(shown[0]))
	assert_true(FrontEndFlow.slot_summary_text(shown[0], 0)
			.contains("Damaged"))
	assert_eq(FrontEndFlow.most_recent_slot(shown), 2,
			"Continue never targets corrupt/recovered-at-0")
	fe.free()
	main.free()
	# Only a truly empty slot still collapses to the {} marker.
	var empty := _main_with_rows([
		{"slot": 0, "ok": false, "status": "empty", "errors": [],
			"saved_at_unix": 0},
		{"slot": 1, "ok": false, "status": "empty", "errors": [],
			"saved_at_unix": 0},
		{"slot": 2, "ok": false, "status": "empty", "errors": [],
			"saved_at_unix": 0},
	])
	assert_true((empty._slot_summaries()[0] as Dictionary).is_empty())
	empty.free()


func test_front_load_refuses_damaged_slot_honestly() -> void:
	var rows: Array = [
		{"slot": 0, "ok": false, "status": "empty", "errors": [],
			"saved_at_unix": 0},
		{"slot": 1, "ok": false, "status": "corrupt", "source": "default",
			"errors": ["primary: corrupt JSON", "backup: no file"],
			"saved_at_unix": 0},
		{"slot": 2, "ok": false, "status": "empty", "errors": [],
			"saved_at_unix": 0},
	]
	var main := _main_with_rows(rows)
	var save := SaveGame.new()
	var sentinel: Dictionary = save.get("state")
	sentinel["chapter"] = 3 # prove state is not swapped for a default
	main.save = save
	var fe := FrontEndFlow.new()
	main.front_end = fe
	main.load_slot_override = func(slot: int) -> Dictionary:
		return {"ok": false, "source": "default", "recovered": true,
				"errors": ["primary: corrupt JSON", "backup: no file"],
				"state": SaveGame.default_state(), "slot": slot}
	main._on_front_load(1)
	assert_false(main.game_started, "damaged load must not start game")
	assert_eq(main.current_slot, -1, "damaged slot must not be claimed")
	assert_eq(int((save.get("state") as Dictionary)["chapter"]), 3,
			"live state untouched, no silent default new game")
	assert_eq(int(main.last_load_refusal.get("slot", -9)), 1)
	assert_eq((main.last_load_refusal.get("errors", []) as Array).size(), 2)
	# Damaged state surfaced to the front-end summaries it renders.
	var refreshed: Array = fe.get("_summaries")
	assert_eq(refreshed.size(), 3)
	assert_true(FrontEndFlow.is_corrupt(refreshed[1]))
	fe.free()
	save.free()
	main.free()
