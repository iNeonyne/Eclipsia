extends AutoworkTest
## Open soft gating (Neonyne, 2026-12-28, LEDGER D28; maker).
## No borders: traversal is open, gating is soft only (story locks
## on gate interactables, quest machines refusing early beats,
## regional band scaling). Border FAIL legs GAP-BRIDGE-PLAIN /
## GAP-VISTA-FALLBACK are removed as G2/G10 border legs by design
## decision; the vista fallback box remains G3 collision debt
## (pinned by test_gate1a_cycle18_border_prep, not passed here).
## Streaming scope: proximity + hysteresis, every non-dormant
## region eligible regardless of story flags; PH-01 dormant
## duplicate is the sole exclusion. Headless only; marker-off
## human, device, look and independent QC legs NOT RUN.
## Gate 1A stays 0/2; no criterion passes on this file alone.
## Run: blazium --headless --path . \
##   --aw-file=res://tests/gdscript/test_gate_softgate_cycle18.gd


## Open plain, no border: bridge ground adds exactly its ground
## collision + mesh, no wall/border body, and extends far past
## both sealed gates (walk-around is intended, D28).
func test_open_plain_no_border_bodies() -> void:
	assert_true(ModelStreaming.SOFT_GATING_OPEN_WORLD,
			"D28 open soft gating contract")
	var bridge := ModelStreaming.new()
	bridge.call("_bridge_ground")
	var names: Array[String] = []
	for child: Node in bridge.get_children():
		names.append(child.name)
	names.sort()
	print("SG18 BRIDGE_CHILDREN %s" % ",".join(names))
	assert_eq(names, ["BridgeGround", "BridgeGroundCollision"],
			"bridge ground only, no border/wall bodies")
	var cs := bridge.get_node("BridgeGroundCollision").get_child(0) \
			as CollisionShape3D
	var shape := cs.shape as BoxShape3D
	assert_true(shape.size.x >= 1000.0 and shape.size.z >= 1000.0,
			"open plain extent pin (not a border gap)")
	var reg := InteractableRegistry.default_west()
	for id: String in InteractableRegistry.SOFT_GATE_STORY_LOCKS:
		var p: Vector3 = reg._entries[id]["position"]
		var beyond_east := cs.position.x + shape.size.x * 0.5 - p.x
		print("SG18 WALK_AROUND %s plain_beyond_east_m=%.0f" \
				% [id, beyond_east])
		assert_true(beyond_east > 100.0,
				id + " walk-around corridor open by design")
	bridge.free()


## Soft story locks: sealed gates refuse the interactable pre-flag
## and open post-flag; the lock is on the gate, not the geography.
func test_sealed_gates_are_soft_story_locks() -> void:
	var reg := InteractableRegistry.default_west()
	assert_eq(InteractableRegistry.SOFT_GATE_STORY_LOCKS.size(), 2)
	for id: String in InteractableRegistry.SOFT_GATE_STORY_LOCKS:
		var e: Dictionary = reg._entries[id]
		var flag := String(e["story_flag"])
		assert_eq(reg.state_of(id), "sealed_by_story", id)
		assert_true(flag != "", id + " story_flag named")
		var ctx := {"position": e["position"], "flags": {}}
		var pre := reg.availability(id, ctx)
		print("SG18 LOCK %s pre_flag status=%s reason=%s" \
				% [id, pre["status"], pre["reason"]])
		assert_eq(String(pre["status"]), "blocked", id + " pre-flag")
		assert_eq(String(pre["reason"]), "sealed_by_story", id)
		assert_false(bool(reg.execute(id, ctx)["ok"]),
				id + " execute refused pre-flag")
		assert_eq(reg.state_of(id), "sealed_by_story",
				id + " state unchanged pre-flag")
		var post_ctx := {"position": e["position"],
				"flags": {flag: true}}
		assert_eq(String(reg.availability(id, post_ctx)["status"]),
				"ok", id + " post-flag")
		assert_true(bool(reg.execute(id, post_ctx)["ok"]),
				id + " execute opens post-flag")
		assert_eq(reg.state_of(id), "open", id + " open post-flag")


## Streaming scope: proximity eligibility for every non-dormant
## region, no story-flag load gate; dormant/unknown refused;
## ch2 preload trigger west of the Aldenmere gate is intended.
func test_streaming_scope_proximity_only() -> void:
	var eligible: Array[String] = []
	for rid: String in ModelStreaming.REGIONS:
		var want := not RegionAuthoring.is_dormant_region(rid)
		assert_eq(ModelStreaming.streaming_eligible(rid), want,
				rid + " eligibility = non-dormant only")
		if want:
			eligible.append(rid)
	print("SG18 STREAM_ELIGIBLE %s" % ",".join(eligible))
	assert_eq(eligible.size(), ModelStreaming.REGIONS.size() - 1,
			"only PH-01 dormant region excluded")
	assert_false(ModelStreaming.streaming_eligible("no_such_region"))
	var streaming := ModelStreaming.new()
	streaming.force_load("west_ch1")
	streaming.force_load("no_such_region")
	assert_eq(streaming.loads_started, 0,
			"dormant/unknown load refused, no story gate needed")
	streaming.free()
	assert_true(ModelStreaming.UNLOAD_RADIUS \
			> ModelStreaming.LOAD_RADIUS, "load/unload hysteresis")
	var trigger_x: float = ModelStreaming.REGIONS["ch2"].x \
			- ModelStreaming.LOAD_RADIUS
	print("SG18 STREAM ch2_trigger_x=%.0f gate_x=64 preload=by_design" \
			% trigger_x)
	assert_true(trigger_x < 64.0,
			"ch2 preloads before gate (open world, D28)")


## Early exploration is not story progress: Ch2 beats refuse in
## Ch1 and out of order, flags unchanged; band scaling clamps
## (danger teaches the route, no geography lock).
func test_early_arrival_refused_by_quest_not_geography() -> void:
	var state := {"chapter": 1, "quest_flags": {}}
	var early := Ch2CinderHaloQuest.on_event(state,
			"enter_millow_route")
	print("SG18 EARLY_CH2 ok=%s reason=%s" \
			% [str(early["ok"]), early["reason"]])
	assert_false(bool(early["ok"]), "Ch2 beat refused during Ch1")
	assert_eq(String(early["reason"]), "outside_play_window_ch2")
	assert_true((state["quest_flags"] as Dictionary).is_empty(),
			"early arrival sets no story flag")
	var ch2 := {"chapter": 2, "quest_flags": {}}
	var ooo := Ch2CinderHaloQuest.on_event(ch2, "ch2_close")
	assert_false(bool(ooo["ok"]), "out-of-order beat refused")
	assert_eq(String(ooo["reason"]), "out_of_order")
	assert_true((ch2["quest_flags"] as Dictionary).is_empty(),
			"out-of-order sets no story flag")
	var lo := SysProgression.band_scale(1, 5, 10)
	var hi := SysProgression.band_scale(99, 5, 10)
	print("SG18 BAND_SCALE below=%.3f above=%.3f" % [lo, hi])
	assert_true(lo >= 0.85 and hi <= 1.15,
			"band scale clamped (soft danger gating)")
	print("SG18 SUMMARY borders=none soft_gating=open " \
			+ "border_fail_legs=removed_D28 gate1a=0/2")
