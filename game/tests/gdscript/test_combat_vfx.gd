extends AutoworkTest
## Blazium Autowork tests — CombatVfx budgets / signature / compat API.
## Run: blazium --headless --path . --aw-dir=res://tests/gdscript
## Contract: hard <=300 live particles (bursts included), <=100/emitter,
## <=12 additive glows, <=8 shadowless lights, Q9 signature hue/contrast,
## arena compat API (burst_for_skill/STATUS/total_particle_budget).

func _make_vfx() -> CombatVfx:
	var vfx := CombatVfx.new()
	vfx._ready() ## Pre-tree init must be safe and idempotent.
	vfx._ready()
	return vfx


func test_hard_particle_cap_300_including_bursts() -> void:
	assert_eq(CombatVfx.MAX_PARTICLES_NORMAL, 300)
	assert_eq(CombatVfx.MAX_PARTICLES_BURST, 300)
	assert_eq(CombatVfx.MAX_PARTICLES_TOTAL, 300)
	assert_true(CombatVfx.MAX_PER_EMITTER <= 100)
	var vfx := _make_vfx()
	for i in 20:
		vfx.spawn_burst(Vector2(100.0 * i, 0.0), &"void", 100)
		assert_true(vfx.live_particle_count() <= 300,
				"burst flood exceeded hard 300 cap")
	for i in 20:
		vfx.spawn_hit_spark(Vector2.ZERO, Vector2.RIGHT,
				CombatVfx.Tier.KILL, &"ember")
		assert_true(vfx.live_particle_count() <= 300)
	assert_true(int(vfx.stats()["peak_particles"]) <= 300)
	vfx.clear_all()
	assert_eq(vfx.live_particle_count(), 0)
	vfx.free()


func test_additive_glow_and_light_caps() -> void:
	var vfx := _make_vfx()
	for i in 30:
		vfx.spawn_shard_trail_stamp(Vector2(10.0 * i, 0.0), Vector2.RIGHT)
	assert_true(vfx._active_additive_count() <= CombatVfx.MAX_ADDITIVE_GLOWS)
	for i in CombatVfx.MAX_LIGHTS_HARD + 6:
		vfx.flash_light(Vector2(50.0 * i, 0.0), Color.WHITE, 0.5, 120.0, 0.4, 1)
	assert_true(int(vfx.stats()["active_lights"]) <= CombatVfx.MAX_LIGHTS_HARD)
	for light in vfx._light_pool:
		assert_false((light as PointLight2D).shadow_enabled)
	vfx.clear_all()
	assert_eq(int(vfx.stats()["active_lights"]), 0)
	vfx.free()


func test_signature_hue_contrast_gate() -> void:
	var result := CombatVfx.validate_signature()
	assert_true(bool(result["ok"]), str(result["failures"]))
	# Red is danger-only: no element edge may enter the danger window.
	for element in [&"radiance", &"ember", &"void"]:
		assert_false(CombatVfx.is_danger_red(CombatVfx.element_edge(element)))
	assert_true(CombatVfx.is_danger_red(CombatVfx.COL_DANGER_FILL))
	assert_true(CombatVfx.contrast_ratio(CombatVfx.COL_CRYSTAL_CORE,
			CombatVfx.COL_CORRUPTION_DEEP) >= 4.5)


func test_arena_compat_api() -> void:
	assert_eq(CombatVfx.STATUS, "candidate")
	var vfx := _make_vfx()
	assert_true(vfx.total_particle_budget() <= CombatVfx.MAX_PARTICLES_TOTAL)
	for skill in [&"dawnbrand_arc", &"cinder_halo", &"umbral_lance",
			&"pale_harvest", &"unknown_skill"]:
		assert_true(vfx.burst_for_skill(skill, Vector2.ZERO) >= 0)
		assert_true(vfx.live_particle_count() <= 300)
	vfx.free()


func test_telegraph_and_corruption_handles() -> void:
	var vfx := _make_vfx()
	assert_eq(vfx.spawn_danger_telegraph(Vector2.ZERO, 0.0), -1)
	assert_eq(vfx.spawn_corruption_pool(Vector2.ZERO, -5.0), -1)
	var tele := vfx.spawn_danger_telegraph(Vector2(200, 200), 88.0)
	var pool := vfx.spawn_corruption_pool(Vector2(400, 200), 90.0, 7)
	assert_true(tele > 0 and pool > 0 and tele != pool)
	# Progress/cleanse clamp instead of erroring out of range.
	vfx.set_telegraph_progress(tele, 2.5)
	vfx.set_corruption_cleanse(pool, -1.0)
	var before := vfx.live_particle_count()
	vfx.remove_ground(pool) ## Mote reservation freed immediately.
	assert_true(vfx.live_particle_count() < before)
	vfx.remove_ground(tele)
	vfx.remove_ground(99999) ## Unknown handle: no-op, no crash.
	vfx.free()


func test_shard_trail_point_cap_and_fade() -> void:
	var vfx := _make_vfx()
	var trail := vfx.begin_shard_trail(&"radiance")
	for i in 80:
		vfx.update_shard_trail(trail, Vector2(20.0 * i, 100.0))
	var line: Line2D = vfx._trails[trail]["line"]
	assert_true(line.get_point_count() <= CombatVfx.MAX_TRAIL_POINTS)
	assert_true(line.z_index < 4, "trail must stay below telegraph disc")
	vfx.end_shard_trail(trail)
	vfx.clear_all()
	assert_eq(int(vfx.stats()["active_trails"]), 0)
	vfx.free()
