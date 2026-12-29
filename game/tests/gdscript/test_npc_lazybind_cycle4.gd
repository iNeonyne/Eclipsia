extends AutoworkTest
## NPC proximity lazy-bind (maker lane, cycle4; residency-cycle3
## S5a3). Detailed/background ids bind within
## LAZY_BIND_RADIUS_M, release SpriteFrames/page refs beyond
## LAZY_UNBIND_RADIUS_M (hysteresis between); named Alba/Nia/
## Maren/Millow/Ford are always resident (Millow/Ford added
## cycle19; pins updated 2026-12-29 after the cycle20 FAIL:
## far report measured 8 pages / 48.0 MiB with Ford unloaded
## on a missing .godot/imported .ctex, vs stale 6 / 36.0 pin).
## Measured page delta via
## residency_report() (unique pages, RGBA w*h*4 audit model):
## named-only 10 pages / 60.0 MiB (5 named x cycle18/19 idle
## split halves; was 6 / 36.0 for 3 named, 3 cast8dir atlases
## / 90.0 MiB before adoption),
## all 6 detailed bound +174 pages / +67.5 MiB (cycle20:
## walk frame3 aliased to byte-identical frame1, was
## +204 pages / +78.75 MiB). Release is
## proven by refcount delta across unbind (order-independent:
## load() shares the cached frames with other tests/scenes)
## plus weakref-free whenever this test is sole holder.
## Headless logic only: look/pop-in/device VRAM NOT RUN.

const NAMED := ["alba", "nia", "maren",
		"millow_repairer", "ford_trader"] ## +cycle19
const DETAILED := ["shrine_keeper", "guard_captain", "innkeeper",
		"scout_cartographer", "smith", "messenger_boy"]
const PLAZA := Vector3(0, 0, 2)
const FAR := Vector3(100, 0, 100)
const NAMED_PAGES := 10 ## 5 named x 2 idle dirhalves
const NAMED_MIB := 60.0 ## 5 x cast:<id>:idle 12 MiB
const DETAILED_PAGES := 174 ## 6 ids x 29 unique frame pages (cycle20 alias)
const DETAILED_MIB := 67.5 ## 6 x 11.25 (cycle20 alias)


func _make_layer() -> Array:
	var staging := NpcStaging.new()
	add_child(staging)
	staging.build()
	var layer := NpcSpriteLayer.new()
	layer.manual_mode = true
	add_child(layer)
	return [staging, layer]


func test_residency_specs_and_radii() -> void:
	for id: String in NAMED:
		assert_eq(NpcSpriteLayer.residency_of(id), "always",
				id + " story-critical: always resident")
		assert_false(NpcSpriteLayer.is_lazy(id), id + " not lazy")
	for id: String in DETAILED:
		assert_eq(NpcSpriteLayer.residency_of(id), "lazy",
				id + " detailed/background: lazy")
	# Bind radius must clear the locked iso view corner
	# (~12.9 m incl. sprite head over the near edge) so loads
	# happen off-screen; unbind beyond it = hysteresis band.
	assert_gte(NpcSpriteLayer.LAZY_BIND_RADIUS_M, 14.0,
			"bind radius clears visible ground extent")
	assert_gt(NpcSpriteLayer.LAZY_UNBIND_RADIUS_M,
			NpcSpriteLayer.LAZY_BIND_RADIUS_M,
			"unbind radius beyond bind radius (hysteresis)")


func test_bind_far_defers_detailed_named_resident() -> void:
	var pair := _make_layer()
	var staging := pair[0] as NpcStaging
	var layer := pair[1] as NpcSpriteLayer
	var status := layer.bind(staging, 2.07, FAR)
	for id: String in NAMED:
		assert_eq(String(status[id]), "bound",
				id + " binds at boot even when focus is far")
	for id: String in DETAILED:
		assert_eq(String(status[id]), "lazy:unbound",
				id + " deferred, pages not loaded")
		assert_null(layer.get_node_or_null("NPCSprite_" + id),
				id + " no sprite node while unbound")
	var report := layer.residency_report()
	assert_eq(int(report["pages"]), NAMED_PAGES,
			"far residency = named atlases only")
	assert_almost_eq(float(report["rgba_mib"]), NAMED_MIB, 0.001,
			"far residency MiB = named only")
	assert_eq((report["lazy_unbound_ids"] as Array).size(), 6,
			"all 6 detailed reported unbound")
	# tick(null) (capture/no player) must not change lazy state.
	layer.tick(null)
	assert_eq(String(layer.status["smith"]), "lazy:unbound",
			"tick(null) leaves lazy state untouched")
	layer.free()
	staging.free()


func test_proximity_bind_hysteresis_unbind_page_delta() -> void:
	# Isolate from other tests: flush queue_free'd layers/
	# scenes that may still hold the shared cached smith
	# frames, so the release checks below measure THIS layer.
	await (Engine.get_main_loop() as SceneTree).process_frame
	await (Engine.get_main_loop() as SceneTree).process_frame
	var pair := _make_layer()
	var staging := pair[0] as NpcStaging
	var layer := pair[1] as NpcSpriteLayer
	layer.bind(staging, 2.07, FAR)
	var far_report := layer.residency_report()

	# Plaza: every detailed post is within 12.3 m, so all bind.
	layer.tick(PLAZA)
	for id: String in DETAILED:
		assert_eq(String(layer.status[id]), "bound",
				id + " binds on approach to plaza")
	var plaza_report := layer.residency_report()
	assert_eq(int(plaza_report["pages"]),
			NAMED_PAGES + DETAILED_PAGES,
			"plaza pages = named + all detailed")
	assert_almost_eq(float(plaza_report["rgba_mib"]),
			NAMED_MIB + DETAILED_MIB, 0.001, "plaza MiB")
	print("LAZYBIND measured: far %.3f MiB/%d pages -> plaza "
			% [float(far_report["rgba_mib"]), int(far_report["pages"])]
			+ "%.3f MiB/%d pages (delta +%.3f MiB/+%d pages)"
			% [float(plaza_report["rgba_mib"]),
			int(plaza_report["pages"]),
			float(plaza_report["rgba_mib"])
			- float(far_report["rgba_mib"]),
			int(plaza_report["pages"]) - int(far_report["pages"])])

	# Release proof that does not depend on other tests'
	# refs: load() returns the shared cached SpriteFrames, so
	# a bare weakref-null assert fails whenever another test/
	# scene still holds smith (order-fragile in full suite).
	# Instead: (a) refcount DELTA across unbind proves this
	# layer dropped its ref whoever else holds one, and
	# (b) when this test is the sole remaining holder, the
	# weakrefs must actually free (weak cache, pages too) --
	# the production claim, checked whenever it is checkable.
	var smith := layer.get_node("NPCSprite_smith") as AnimatedSprite3D
	var frames := smith.sprite_frames
	var page := frames.get_frame_texture(&"idle_s", 0)
	var weak_frames: WeakRef = weakref(frames)
	var weak_page: WeakRef = weakref(page)
	var frames_refs_bound := frames.get_reference_count()
	# Shared adapter: its strong ref drops only when ITS
	# refcount reaches zero, so in the full suite (another
	# holder still acquired) unbind drops 1 frames ref, not
	# 2. Capture both counts; assert exact deltas below.
	var adapter = load("res://scripts/world/"
			+ "cast_residency_adapter.gd").shared()
	var smith_gid := NpcSpriteLayer.residency_group_for("smith")
	var adapter_refs_bound: int = adapter.refcount(smith_gid)
	smith = null

	# Hysteresis band: 18 m south of smith. Smith (18.0) and
	# shrine_keeper (16.6) are past bind radius but inside
	# unbind radius, so they stay; innkeeper (24.7) releases.
	var smith_ground: Vector3 = NpcStaging.DETAILED_STAGED["smith"]
	layer.tick(smith_ground + Vector3(0, 0, -18))
	assert_eq(String(layer.status["smith"]), "bound",
			"smith held inside hysteresis band")
	assert_eq(String(layer.status["shrine_keeper"]), "bound",
			"shrine_keeper held inside hysteresis band")
	assert_eq(String(layer.status["innkeeper"]), "lazy:unbound",
			"innkeeper released beyond unbind radius")
	assert_null(layer.get_node_or_null("NPCSprite_innkeeper"),
			"innkeeper sprite freed on unbind")

	# Far: all detailed release, named never do.
	layer.tick(FAR)
	for id: String in DETAILED:
		assert_eq(String(layer.status[id]), "lazy:unbound",
				id + " released when far")
	for id: String in NAMED:
		assert_eq(String(layer.status[id]), "bound",
				id + " still resident when far")
		assert_not_null(layer.get_node_or_null("NPCSprite_" + id),
				id + " sprite survives proximity sweep")
	var after := layer.residency_report()
	assert_eq(int(after["pages"]), NAMED_PAGES,
			"page delta fully released back to named-only")
	assert_almost_eq(float(after["rgba_mib"]), NAMED_MIB, 0.001,
			"MiB delta fully released back to named-only")
	# (a) Delta: adapter acquire ref drops by exactly one
	# (this layer's), and the frames refcount drops by the
	# sprite's ref plus the adapter's strong ref iff that
	# was the last acquire. Local `frames` still holds one,
	# so both are exact regardless of other suite holders.
	assert_eq(adapter.refcount(smith_gid),
			adapter_refs_bound - 1,
			"unbind released exactly one adapter acquire")
	var adapter_strong_dropped := 1 \
			if adapter.refcount(smith_gid) == 0 else 0
	assert_eq(frames.get_reference_count(),
			frames_refs_bound - 1 - adapter_strong_dropped,
			"unbind dropped sprite (+adapter if last) refs")
	var page_refs_held := page.get_reference_count()
	frames = null
	# Flush any queue_free'd holders from earlier tests, then
	# (b) sole-holder free proof when reachable.
	await (Engine.get_main_loop() as SceneTree).process_frame
	await (Engine.get_main_loop() as SceneTree).process_frame
	if weak_frames.get_ref() == null:
		# Frames held the page via 1+ frame slots (shared
		# AtlasTexture), so the drop is >= 1, not exactly 1.
		assert_lt(page.get_reference_count(), page_refs_held,
				"freed SpriteFrames dropped its frame page refs")
		if page.get_reference_count() == 1: # only local left
			page = null
			assert_null(weak_page.get_ref(),
					"smith frame page freed after unbind")
		else:
			print("LAZYBIND page held by %d other refs; "
					% (page.get_reference_count() - 1)
					+ "delta above proves layer release")
			page = null
	else:
		print("LAZYBIND smith frames held by other tests/scenes; "
				+ "refcount delta proves layer release")
		page = null
	layer.free()
	staging.free()


func test_rebind_anims_resolve_after_release() -> void:
	var pair := _make_layer()
	var staging := pair[0] as NpcStaging
	var layer := pair[1] as NpcSpriteLayer
	# No focus and no ElyraProto sibling: detailed deferred.
	var status := layer.bind(staging, 2.07)
	assert_eq(String(status["smith"]), "lazy:unbound",
			"bind without focus defers detailed")
	assert_eq(String(status["alba"]), "bound",
			"bind without focus still binds named")

	var smith_ground: Vector3 = NpcStaging.DETAILED_STAGED["smith"]
	# Approach from the front (s sector): bind + sector idle.
	layer.tick(smith_ground + NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	var smith := layer.get_node_or_null(
			"NPCSprite_smith") as AnimatedSprite3D
	assert_not_null(smith, "smith sprite spawned on approach")
	assert_eq(String(smith.animation), "idle_s",
			"rebound smith resolves sector idle")
	assert_false(smith.flip_h, "sector8 rebind never sets flip_h")
	# Detailed plain-talk route still resolves after rebind.
	layer.set_talking("smith")
	assert_eq(String(smith.animation), "talk",
			"rebound smith talks in front arc")
	layer.set_talking("")
	assert_eq(String(smith.animation), "idle_s",
			"talk end returns to sector idle after rebind")
	smith = null

	# Release + rebind a second time: anims resolve again and
	# the named cast8dir talk route is untouched throughout.
	layer.tick(FAR)
	assert_null(layer.get_node_or_null("NPCSprite_smith"),
			"smith released again when far")
	layer.tick(smith_ground + NpcSpriteLayer.TOWARD_CAMERA * 2.0)
	smith = layer.get_node_or_null("NPCSprite_smith") as AnimatedSprite3D
	assert_not_null(smith, "smith respawned on second approach")
	assert_eq(String(smith.animation), "idle_s",
			"second rebind resolves sector idle")
	var alba := layer.get_node("NPCSprite_alba") as AnimatedSprite3D
	assert_true(String(alba.animation).begins_with("idle_"),
			"alba sector idle intact: " + String(alba.animation))
	layer.free()
	staging.free()
