extends AutoworkTest
## Residency cycle3 maker test: per-action-group Elyra loading
## (residency-cycle3 README s5a items 1-2). Resident loco set at
## build, attacks/ultimate/death on demand, byte-identical page
## aliasing. Page/MiB counts are held-ref accounting (decoded
## RGBA estimate, mips excluded); device VRAM NOT RUN.

const Controller := preload(
	"res://scripts/hd2d/elyra_hd2d_controller.gd")


func _md5(path: String) -> String:
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_MD5)
	ctx.update(FileAccess.get_file_as_bytes(path))
	return ctx.finish().hex_encode()


func test_alias_pages_are_byte_identical() -> void:
	# Aliasing is only safe while the files stay identical; an art
	# replacement must fail here, not silently show wrong frames.
	for key in Controller.PAGE_ALIAS:
		var layer: String = key.split(":")[0]
		var action: String = key.split(":")[1]
		var aliased := Controller.page_path(layer, action)
		var own := Controller.PAGE_DIR + (
			"atlas/elyra_" + action + "_body.png" if layer == "body"
			else "shards/elyra_" + action + "_shards.png")
		assert_eq(_md5(aliased), _md5(own),
			"alias %s byte-identical to %s" % [key, own])


func test_resident_set_at_build() -> void:
	var ctrl := Controller.new()
	ctrl.manual_mode = true
	# CAST8-05: this suite pins the BAKED-sheet residency
	# contract (fallback flag); per-crystal residency (8 pages
	# / ~75 MiB) is asserted in test_cast8_05.
	ctrl.per_crystal_shards = false
	add_child(ctrl)
	ctrl.build()
	# Cycle18 split body: 7 resident x 2 halves + 6 shard
	# pages (7 - idle/talk alias) = 20 pages, same MiB.
	assert_eq(ctrl.resident_page_count(), 20,
		"resident split pages at build")
	# 150 MiB loco set - 12 alias = 138 base (mips excluded).
	assert_true(absf(ctrl.resident_mib_estimate() - 138.0) < 0.01,
		"resident MiB %.2f" % ctrl.resident_mib_estimate())
	for action in Controller.RESIDENT_ACTIONS:
		assert_true(ctrl.is_action_loaded(action),
			"resident anims resolve: " + action)
	for action in Controller.STREAMED_ACTIONS:
		assert_true(not ctrl.is_action_loaded(action),
			"streamed not resident at build: " + action)
	assert_eq(ctrl.crystal_count(), 12, "shard layer intact")
	var body := ctrl.get_node("ElyraBillboard") as AnimatedSprite3D
	assert_true(absf(body.offset.y - 176.0) < 0.001,
		"feet pivot offset unchanged")
	ctrl.queue_free()


func test_streamed_loads_on_demand_and_releases() -> void:
	var ctrl := Controller.new()
	ctrl.manual_mode = true
	# CAST8-05: this suite pins the BAKED-sheet residency
	# contract (fallback flag); per-crystal residency (8 pages
	# / ~75 MiB) is asserted in test_cast8_05.
	ctrl.per_crystal_shards = false
	add_child(ctrl)
	ctrl.build()
	var before := ctrl.resident_page_count()
	assert_true(ctrl.play_action("attack_sword"),
		"attack beat accepted")
	assert_true(ctrl.is_action_loaded("attack_sword"),
		"attack anims resolve after on-demand load")
	# Attack body aliases attack_dual's page: +2 pages, not +2
	# distinct... body page + sword shard page.
	assert_eq(ctrl.resident_page_count(), before + 3,
		"one attack adds body+shard pages")
	var body := ctrl.get_node("ElyraBillboard") as AnimatedSprite3D
	assert_eq(String(body.animation), "attack_sword_s",
		"<action>_<dir8> naming on body layer")
	var shards := ctrl.get_node("ElyraShards") as AnimatedSprite3D
	assert_eq(String(shards.animation), "attack_sword_s",
		"<action>_<dir8> naming on shard layer")
	assert_true(not ctrl.release_streamed_group(),
		"release refused while streamed action on screen")
	ctrl.set_state(Controller.State.IDLE)
	ctrl.play_action("idle")
	# Load the rest of the streamed group, check totals.
	for action in Controller.STREAMED_ACTIONS:
		assert_true(ctrl.ensure_action_loaded(action),
			"streamed resolves: " + action)
	# 20 resident + 11 streamed (attack halves shared) = 31.
	assert_eq(ctrl.resident_page_count(), 31,
		"all-loaded distinct split pages")
	assert_true(absf(ctrl.resident_mib_estimate() - 246.0) < 0.01,
		"all-loaded MiB %.2f (was 282)" % ctrl.resident_mib_estimate())
	# Every action x dir8 resolves on both layers, spec-exact.
	for action in Controller.ACTIONS:
		for dir8 in Controller.DIRS8:
			var anim: String = action + "_" + dir8
			assert_true(body.sprite_frames.has_animation(anim),
				"body " + anim)
			assert_true(shards.sprite_frames.has_animation(anim),
				"shards " + anim)
		var spec: Array = Controller.ACTION_SPEC[action]
		assert_eq(body.sprite_frames.get_frame_count(action + "_s"),
			int(spec[0]), action + " frame count")
		assert_true(absf(body.sprite_frames.get_animation_speed(
			action + "_s") - float(spec[1])) < 0.001,
			action + " fps")
		assert_eq(body.sprite_frames.get_animation_loop(action + "_s"),
			bool(spec[2]), action + " loop")
	ctrl.set_state(Controller.State.IDLE)
	assert_true(ctrl.release_streamed_group(),
		"release on combat exit")
	assert_eq(ctrl.resident_page_count(), 20,
		"back to resident pages after release")
	assert_true(absf(ctrl.resident_mib_estimate() - 138.0) < 0.01,
		"back to resident MiB after release")
	assert_true(ctrl.is_action_loaded("idle"),
		"loco still resolves after release")
	assert_true(not ctrl.is_action_loaded("ultimate"),
		"ultimate freed after release")
	# Death still reachable after a release (reload on demand).
	assert_true(ctrl.play_action("death"), "death beat accepted")
	assert_true(ctrl.is_action_loaded("death"),
		"death reloads after release")
	ctrl.queue_free()


func test_threaded_preload_completes() -> void:
	var ctrl := Controller.new()
	ctrl.manual_mode = true
	# CAST8-05: this suite pins the BAKED-sheet residency
	# contract (fallback flag); per-crystal residency (8 pages
	# / ~75 MiB) is asserted in test_cast8_05.
	ctrl.per_crystal_shards = false
	add_child(ctrl)
	ctrl.build()
	ctrl.preload_streamed_group()
	# Poll via advance() like the frame loop; bounded wait.
	var tries := 0
	while not ctrl.is_action_loaded("ultimate") and tries < 600:
		ctrl.advance(0.016)
		OS.delay_msec(10)
		tries += 1
	assert_true(ctrl.is_action_loaded("ultimate"),
		"threaded preload resolves ultimate (%d polls)" % tries)
	assert_eq(ctrl.resident_page_count(), 31,
		"preload loads whole streamed group")
	ctrl.queue_free()


## Integrator hook (residency-hook-cycle3): main_3d preloads on
## combat entry and releases on exit/sanctuary/fast travel. Fake
## controller seam: latch double-call guard, combat-hold exit
## gate, refused-release retry, re-entry cancelling the retry.
class FakeHd2d:
	extends Node3D
	var preload_calls := 0
	var release_calls := 0
	var release_ok := true
	func preload_streamed_group() -> void:
		preload_calls += 1
	func release_streamed_group() -> bool:
		release_calls += 1
		return release_ok


func test_main_hook_latch_hold_and_refused_release_retry() -> void:
	var main := Main3D.new() # off-tree: no _ready, vars default
	var fake := FakeHd2d.new()
	var enemy := Combat3DRemnantDummy.new()
	main.elyra_hd2d = fake
	main.region_enemies.append(
		{"node": enemy, "aggroed": false})
	main._tick_hd2d_residency()
	assert_eq(fake.preload_calls, 0, "no preload without aggro")
	assert_eq(fake.release_calls, 0, "no release without combat")
	main.region_enemies[0]["aggroed"] = true
	for i in 3:
		main._tick_hd2d_residency()
	assert_eq(fake.preload_calls, 1,
		"combat entry preloads once (latch guard)")
	main.region_enemies[0]["aggroed"] = false
	main._combat_hold_left = Main3D.COMBAT_HOLD_S
	main._tick_hd2d_residency()
	assert_eq(fake.release_calls, 0,
		"exit waits out combat hold (leash-flap guard)")
	main._combat_hold_left = 0.0
	fake.release_ok = false # streamed action still on screen
	main._tick_hd2d_residency()
	assert_eq(fake.release_calls, 1, "exit attempts release")
	assert_true(main._hd2d_release_pending,
		"refused release stays pending")
	main._tick_hd2d_residency()
	assert_eq(fake.release_calls, 2, "pending release retries")
	main.region_enemies[0]["aggroed"] = true
	main._tick_hd2d_residency()
	assert_eq(fake.preload_calls, 2, "re-entry preloads again")
	assert_true(not main._hd2d_release_pending,
		"re-entry cancels pending release")
	fake.release_ok = true
	main._release_hd2d_streamed() # sanctuary/fast-travel path
	assert_eq(fake.release_calls, 3, "immediate release lands")
	assert_true(not main._hd2d_streamed_latched,
		"latch cleared after release")
	main.elyra_hd2d = null # 3D fallback: hooks must not crash
	main._release_hd2d_streamed()
	main._preload_hd2d_streamed()
	assert_true(not main._hd2d_release_pending,
		"no pending release without controller")
	main.free()
	fake.free()
	enemy.free()


## Same hook against the real controller: aggro tick threaded-
## preloads the streamed group, hold-expired exit tick releases
## back to the resident set.
func test_main_hook_drives_real_controller() -> void:
	var main := Main3D.new()
	var ctrl := Controller.new()
	ctrl.manual_mode = true
	# CAST8-05: this suite pins the BAKED-sheet residency
	# contract (fallback flag); per-crystal residency (8 pages
	# / ~75 MiB) is asserted in test_cast8_05.
	ctrl.per_crystal_shards = false
	add_child(ctrl)
	ctrl.build()
	var enemy := Combat3DRemnantDummy.new()
	main.elyra_hd2d = ctrl
	main.region_enemies.append(
		{"node": enemy, "aggroed": true})
	assert_eq(ctrl.resident_page_count(), 20, "resident at build")
	main._tick_hd2d_residency() # combat entry
	var tries := 0
	while not ctrl.is_action_loaded("ultimate") and tries < 600:
		ctrl.advance(0.016)
		OS.delay_msec(10)
		tries += 1
	assert_true(ctrl.is_action_loaded("ultimate"),
		"hook preload resolves streamed group (%d polls)" % tries)
	assert_eq(ctrl.resident_page_count(), 31, "streamed resident")
	main.region_enemies[0]["aggroed"] = false
	main._combat_hold_left = 0.0
	main._tick_hd2d_residency() # combat exit
	assert_eq(ctrl.resident_page_count(), 20,
		"exit tick releases to resident set")
	assert_true(not ctrl.is_action_loaded("ultimate"),
		"ultimate freed by hook release")
	main.free()
	enemy.free()
	ctrl.queue_free()
