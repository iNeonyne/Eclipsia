extends AutoworkTest
## Cycle18 residency adoption (Neonyne GO): cast + Elyra-body
## split pages placed, flag default ON, state-aware loaders,
## export excludes for superseded whole pages. Headless logic
## only: device VRAM/FPS/thermal/touch, look, APK NOT RUN.

const Adapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
const Controller := preload(
		"res://scripts/hd2d/elyra_hd2d_controller.gd")


func test_flag_on_and_split_files_placed() -> void:
	assert_true(Adapter.DEFAULT_ENABLED, "flag default ON")
	for path in [
			"res://assets/characters/split/alba_idle_dirhalf_spriteframes.tres",
			"res://assets/characters/split/alba_talk_dirhalf_spriteframes.tres",
			"res://assets/characters/split/banner_warden_attack_dirhalf_spriteframes.tres",
			"res://assets/characters/split/elyra_idle_body_dirhalf_spriteframes.tres",
			"res://assets/characters/split/elyra_attack_scythe_body_dirhalf_spriteframes.tres"]:
		assert_true(ResourceLoader.exists(path), path)
	# Unregisterable families were NOT placed (cycle16 scope).
	assert_false(ResourceLoader.exists(
			"res://assets/characters/split/elyra_idle_shards_dirhalf_spriteframes.tres"))
	assert_false(ResourceLoader.exists(
			"res://assets/characters/split/corrupted_remnant_boss_phase2_split_spriteframes.tres"))


func test_export_excludes_superseded_not_split() -> void:
	var presets := FileAccess.get_file_as_string(
			"res://export_presets.cfg")
	for pattern in ["*_cast8dir_atlas.png", "*_core8dir_atlas.png",
			"corrupted_remnant_boss_phases_atlas.png",
			"elyra_*_body.png", "elyra_*_shards.png",
			"elyra_body_spriteframes.tres"]:
		assert_true(pattern in presets, "excluded: " + pattern)
	assert_false("characters/split" in presets,
			"split pages ship")


func test_enemy_state_swap_acquire_release() -> void:
	Adapter.reset_shared()
	var layer := EnemySpriteLayer.new()
	add_child(layer)
	assert_eq(layer.bind("frontline"), "bound:remnant_soldier")
	assert_eq(layer.residency_status,
			"bound:cast:remnant_soldier:idle")
	var adapter = Adapter.shared()
	assert_eq(adapter.refcount("cast:remnant_soldier:idle"), 1)
	# Windup -> attack state swaps pages, idle released.
	layer.update_visual(0.0, EnemySpriteLayer.ST_WINDUP,
			EnemySpriteLayer.TOWARD_CAMERA * 2.0, false)
	assert_eq(layer.residency_status,
			"bound:cast:remnant_soldier:attack")
	assert_eq(adapter.refcount("cast:remnant_soldier:idle"), 0)
	assert_eq(adapter.refcount("cast:remnant_soldier:attack"), 1)
	assert_eq(String(layer.current_anim()), "attack_s")
	# Cycle19: caster is full; windup swaps to attack pages.
	layer.bind("caster")
	layer.update_visual(0.0, EnemySpriteLayer.ST_WINDUP,
			EnemySpriteLayer.TOWARD_CAMERA * 2.0, false)
	assert_eq(String(layer.current_anim()), "attack_s")
	assert_eq(adapter.refcount("cast:pool_acolyte:attack"), 1)
	layer.unbind()
	assert_eq(adapter.refcount("cast:pool_acolyte:attack"), 0)
	layer.queue_free()
	Adapter.reset_shared()


func test_elyra_split_body_anims_and_alias_speeds() -> void:
	Adapter.reset_shared()
	var ctrl := Controller.new()
	ctrl.manual_mode = true
	add_child(ctrl)
	ctrl.build()
	for action in Controller.RESIDENT_ACTIONS:
		assert_true(ctrl.is_action_loaded(action),
				"resident split anims: " + action)
	assert_true(ctrl.ensure_action_loaded("attack_sword"))
	assert_true(ctrl.ensure_action_loaded("attack_scythe"))
	var body := ctrl.get_node("ElyraBillboard") as AnimatedSprite3D
	assert_true(ctrl.ensure_action_loaded("attack_dual"))
	assert_eq(body.sprite_frames.get_animation_speed(
			"attack_dual_s"), 14.0)
	assert_eq(body.sprite_frames.get_animation_speed(
			"attack_sword_s"), 11.0, "alias speed kept")
	assert_eq(body.sprite_frames.get_animation_speed(
			"attack_scythe_s"), 9.0, "alias speed kept")
	ctrl.queue_free()
	Adapter.reset_shared()
