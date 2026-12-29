extends AutoworkTest
## A-116: ModelStreaming failure backoff/blacklist. A failed region
## load previously retried on every 0.25 s proximity tick (retry +
## warning storm). Automatic retries now back off exponentially and
## blacklist after FAILURE_BLACKLIST_AFTER consecutive failures;
## explicit force_load()/leaving the area is the recovery path.
## Headless logic only (off-tree node, seeded failures via the
## _note_failure seam every real failure path funnels through);
## device NOT RUN.


func test_backoff_blocks_auto_retry_until_delay_elapses() -> void:
	var streaming := ModelStreaming.new()
	# One failure at t=0: retry allowed at t=1, not before.
	assert_almost_eq(streaming._note_failure("ch2", "test"), 1.0, 0.001)
	streaming.set_focus(ModelStreaming.REGIONS["ch2"])
	assert_eq(streaming.loads_started, 0,
			"no auto retry inside backoff window")
	streaming._clock = 0.99
	streaming.tick_now()
	assert_eq(streaming.loads_started, 0, "still blocked at 0.99s")
	streaming._clock = 1.0
	streaming.tick_now()
	assert_eq(streaming.loads_started, 1,
			"auto retry fires once backoff elapses")
	streaming.tick_now()
	assert_eq(streaming.loads_started, 1, "in-flight load not duplicated")
	streaming.free()


func test_backoff_grows_exponentially_then_blacklists() -> void:
	var streaming := ModelStreaming.new()
	var delays: Array[float] = []
	for i in ModelStreaming.FAILURE_BLACKLIST_AFTER:
		delays.append(streaming._note_failure("ch2", "test"))
	assert_eq(delays, [1.0, 2.0, 4.0, 8.0, -1.0],
			"1/2/4/8s backoff, then blacklisted")
	var state := streaming.failure_state("ch2")
	assert_eq(int(state["count"]),
			ModelStreaming.FAILURE_BLACKLIST_AFTER)
	assert_true(bool(state["blacklisted"]))
	# Blacklist holds no matter how much time passes: proximity
	# ticks never restart the load on their own.
	streaming._clock = 100000.0
	streaming.set_focus(ModelStreaming.REGIONS["ch2"])
	assert_eq(streaming.loads_started, 0, "blacklisted: no auto retry")
	assert_true(streaming.stats()["failures"].has("ch2"),
			"failure state surfaced in stats")
	streaming.free()


func test_blacklist_is_per_region() -> void:
	var streaming := ModelStreaming.new()
	for i in ModelStreaming.FAILURE_BLACKLIST_AFTER:
		streaming._note_failure("ch2", "test")
	streaming.set_focus(ModelStreaming.REGIONS["east"])
	assert_eq(streaming.loads_started, 1,
			"healthy neighbour still auto-loads")
	streaming.free()


func test_explicit_force_load_recovers_from_blacklist() -> void:
	var streaming := ModelStreaming.new()
	for i in ModelStreaming.FAILURE_BLACKLIST_AFTER:
		streaming._note_failure("ch2", "test")
	streaming.force_load("ch2")
	assert_eq(streaming.loads_started, 1,
			"explicit force_load bypasses blacklist")
	assert_true(streaming.failure_state("ch2").is_empty(),
			"failure state cleared for the fresh attempt")
	streaming.free()


func test_leaving_area_clears_blacklist() -> void:
	var streaming := ModelStreaming.new()
	for i in ModelStreaming.FAILURE_BLACKLIST_AFTER:
		streaming._note_failure("ch2", "test")
	# Focus past UNLOAD_RADIUS from ch2 (diagonal, so no neighbour
	# region enters load radius): tick ends the failure episode.
	streaming.set_focus(ModelStreaming.REGIONS["ch2"] +
			Vector3(195.0, 0, -195.0))
	assert_true(streaming.failure_state("ch2").is_empty(),
			"blacklist cleared after leaving")
	streaming.set_focus(ModelStreaming.REGIONS["ch2"])
	assert_eq(streaming.loads_started, 1,
			"re-approach retries fresh")
	streaming.free()


func test_unknown_region_never_counts_as_failure() -> void:
	var streaming := ModelStreaming.new()
	streaming.force_load("no_such_region")
	assert_eq(streaming.loads_started, 0)
	assert_true(streaming.failure_state("no_such_region").is_empty(),
			"ineligible id is not a load failure")
	streaming.free()
