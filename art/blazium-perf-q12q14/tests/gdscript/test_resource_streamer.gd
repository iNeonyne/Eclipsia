extends AutoworkTest
## Q12 streamer stub: queue/dedupe/cancel/priority/eviction/failure.
## Real threaded load exercised on an in-project icon texture.

const ICON := "res://assets/ui/icon/eclipsia_icon_192.png"


func _make() -> ResourceStreamer:
	var s := ResourceStreamer.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(s)
	return s


func test_missing_resource_fails_not_hangs() -> void:
	var s := _make()
	var failed: Array = []
	s.resource_failed.connect(func(p: String, _e: int) -> void: failed.append(p))
	assert_true(s.request("res://does/not/exist.png"))
	s.poll_once()
	assert_eq(failed.size(), 1)
	assert_eq(s.pending_count(), 0)
	s.queue_free()


func test_dedupe_and_cancel() -> void:
	var s := _make()
	# Fill in-flight slots is engine-timed; dedupe on queued path instead:
	# request same missing path twice before polling.
	assert_true(s.request("res://nope/a.png", 1))
	assert_false(s.request("res://nope/a.png", 9))
	assert_eq(int(s.stats["deduped"]), 1)
	assert_true(s.cancel("res://nope/a.png"))
	assert_false(s.cancel("res://nope/a.png"))
	assert_eq(s.pending_count(), 0)
	s.queue_free()


func test_threaded_load_real_resource() -> void:
	var s := _make()
	assert_true(s.request(ICON, 10))
	var guard := 0
	while s.pending_count() > 0 and guard < 600:
		s.poll_once()
		guard += 1
		await s.get_tree().process_frame
	assert_true(s.is_resident(ICON))
	assert_true(s.get_resident(ICON) != null)
	assert_false(s.request(ICON)) # resident dedupe
	s.queue_free()


func test_lru_eviction_respects_pin() -> void:
	var s := _make()
	s.pin("res://pinned")
	s._inject_resident_for_test("res://pinned", Resource.new())
	for i in ResourceStreamer.MAX_RESIDENT + 5:
		s._inject_resident_for_test("res://r%d" % i, Resource.new())
	assert_true(s.is_resident("res://pinned"))
	assert_true(s.resident_count() <= ResourceStreamer.MAX_RESIDENT)
	assert_gt(int(s.stats["evicted"]), 0)
	s.queue_free()
