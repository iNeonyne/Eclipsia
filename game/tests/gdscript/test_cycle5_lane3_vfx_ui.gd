extends AutoworkTest
## Cycle5 Lane3 candidate: CainosCrystalVfx2D budgets/pools/weather clamp
## + CainosHudCandidate HP/shards/objective/prompt state. Maker tests only;
## independent QC + user look verdict still owed. Visual/device NOT RUN here.


func _vfx() -> CainosCrystalVfx2D:
	var node := CainosCrystalVfx2D.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(node)
	return node


func _hud() -> CainosHudCandidate:
	var node := CainosHudCandidate.new()
	(Engine.get_main_loop() as SceneTree).root.add_child(node)
	return node


func test_crystal_hit_budget_and_pool_cap() -> void:
	var vfx := _vfx()
	assert_true(vfx.spawn_crystal_hit(Vector2(100, 100), Vector2.RIGHT))
	var stats := vfx.stats()
	assert_eq(stats["status"], "candidate")
	assert_true(int(stats["live_particles_est"]) > 0)
	assert_true(int(stats["live_particles_est"]) <= CainosCrystalVfx2D.MAX_LIVE_PARTICLES)
	assert_eq(int(stats["active_spark_pairs"]), 1)
	# Pool cap: at most MAX_SPARK_PAIRS concurrent bursts, rest denied.
	var granted := 1
	for i in 20:
		if vfx.spawn_crystal_hit(Vector2(100, 100), Vector2.RIGHT):
			granted += 1
	assert_true(granted <= CainosCrystalVfx2D.MAX_SPARK_PAIRS)
	assert_true(int(vfx.stats()["denied_spawns"]) > 0)
	assert_true(int(vfx.stats()["live_particles_est"]) <= CainosCrystalVfx2D.MAX_LIVE_PARTICLES)
	vfx.free()


func test_corruption_pool_and_weather_clamps() -> void:
	var vfx := _vfx()
	assert_true(vfx.spawn_corruption_pool(Vector2(200, 200), 999.0, 5.0))
	assert_eq(int(vfx.stats()["active_pools"]), 1)
	vfx.set_weather(5.0, Vector2(640, 360))  # clamps to 1.0
	assert_eq(float(vfx.stats()["rain_intensity"]), 1.0)
	assert_true(int(vfx.stats()["rain_amount"]) <= CainosCrystalVfx2D.MAX_RAIN)
	assert_eq(int(vfx.stats()["cloud_sprites"]), CainosCrystalVfx2D.CLOUD_COUNT)
	vfx.set_weather(0.0, Vector2(640, 360))  # sparing default: fully off
	assert_eq(float(vfx.stats()["rain_intensity"]), 0.0)
	vfx.quality_tier = 0
	vfx.set_weather(1.0, Vector2(640, 360))
	assert_true(int(vfx.stats()["rain_amount"]) < CainosCrystalVfx2D.MAX_RAIN)
	vfx.free()


func test_hud_state_clamps_and_prompt() -> void:
	var hud := _hud()
	hud.set_hp(1.7, "100 / 100")
	assert_eq(float(hud.stats()["hp_fraction"]), 1.0)
	hud.set_hp(-0.5, "0 / 100")
	assert_eq(float(hud.stats()["hp_fraction"]), 0.0)
	hud.set_hp(0.24, "24 / 100")
	hud.set_shards(99)
	assert_eq(String(hud.stats()["shards"]), "12/12")
	hud.set_shards(4)
	assert_eq(String(hud.stats()["shards"]), "4/12")
	hud.set_objective("Bring the second bowl to Alba")
	assert_eq(String(hud.stats()["objective"]), "Bring the second bowl to Alba")
	assert_false(bool(hud.stats()["prompt_visible"]))
	hud.show_interact("Talk to Alba")
	assert_true(bool(hud.stats()["prompt_visible"]))
	assert_true(float(hud.stats()["prompt_height"]) >= CainosHudCandidate.MIN_TOUCH)
	hud.hide_interact()
	assert_false(bool(hud.stats()["prompt_visible"]))
	# Flat, not glossy: corner radius stays small on the plate stylebox.
	var plate := hud.get("_plate") as PanelContainer
	var box := plate.get_theme_stylebox(&"panel") as StyleBoxFlat
	assert_true(box.corner_radius_top_left <= 6)
	assert_true(box.border_width_left >= 2)
	hud.free()
