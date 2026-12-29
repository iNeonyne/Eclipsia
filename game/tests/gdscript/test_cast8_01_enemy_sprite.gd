extends AutoworkTest
## CAST8-01 (maker lane): EnemySpriteLayer 8-dir wiring for
## enemies/boss on the existing cast_ch1 core8dir sets.
## Proves: archetype->sprite-id map covers every archetype,
## all 8 sets validate (idle+walk core), full sets carry
## idle4/walk6/attack7/hurt2/death5 in all 8 dirs, partial
## sets report missing attack/hurt/death and fall back to
## locomotion anims (never capsule pop, never invented art),
## sector8 selection + 5 deg hysteresis, state->anim for
## idle/walk/attack(held through windup)/hurt/death, capsule
## +dressing hidden on bind / shown on fallback, shared
## pixel_size + feet pivot + archetype counter-scale, boss
## phase recorded with NO visual swap (p2/p3 art is
## single-direction). Cycle5 fixes (qc-cast8-01 F1/F2):
## contact blob stays iso-aligned in world space at every
## facing, and a stationary in-range enemy in main tracks a
## circling player's sector until the windup snapshot freezes
## facing/sector/strike. Headless logic only: look/device/
## playtest NOT RUN.

const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const FULL := ["banner_warden", "grave_mite", "husk_runner",
		"remnant_soldier", "battlefield_brute", "pool_acolyte",
		"standard_remnant", "corrupted_remnant_boss"] # cycle19: all 8


## World vector facing sector i (screen-relative, 2 m long).
func _sector_vec(sector: int) -> Vector3:
	var phi := deg_to_rad(float(sector) * 45.0)
	return (EnemySpriteLayer.TOWARD_CAMERA * cos(phi)
			+ EnemySpriteLayer.SCREEN_RIGHT * sin(phi)) * 2.0


func _face(d: Combat3DRemnantDummy, sector: int) -> void:
	var f := _sector_vec(sector)
	d.rotation.y = atan2(-f.x, -f.z)


func _spawn(archetype: String,
		override_id: String = "") -> Combat3DRemnantDummy:
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	# Only-3D placeholders are the shipped default; this file is
	# the sprite-bind contract, so force the sprite path.
	d.use_sprite_visual = true
	d.sprite_id = override_id
	d.configure(archetype)
	return d


func _sprite(d: Combat3DRemnantDummy) -> AnimatedSprite3D:
	return d.get_node_or_null(
			"EnemySpriteLayer/EnemySprite_" + d.sprite_status
			.trim_prefix("bound:").split(":")[0]) \
			as AnimatedSprite3D


func test_archetype_map_covers_every_archetype() -> void:
	assert_eq(EnemySpriteLayer.ARCHETYPE_SPRITE, {
			"frontline": "remnant_soldier",
			"rusher": "husk_runner",
			"caster": "pool_acolyte",
			"bruiser": "battlefield_brute",
			"boss": "corrupted_remnant_boss"},
			"archetype->sprite map (CAST8-01 decision)")
	for arch: String in Combat3DRemnantDummy.ARCHETYPES:
		var id := EnemySpriteLayer.sprite_id_for(arch)
		assert_true(EnemySpriteLayer.SPRITE_SETS.has(id),
				arch + " maps to a known set: " + id)
	assert_eq(EnemySpriteLayer.sprite_id_for("nope"), "",
			"unknown archetype unmapped -> capsule")
	assert_eq(EnemySpriteLayer.sprite_id_for("frontline",
			"grave_mite"), "grave_mite", "spawn override wins")
	assert_eq(EnemySpriteLayer.sprite_id_for("frontline",
			"nope"), "", "unknown override unmapped -> capsule")


func test_all_eight_sets_validate_and_report_missing() -> void:
	assert_eq(EnemySpriteLayer.SPRITE_SETS.size(), 8,
			"all 8 enemy core8dir sets catalogued")
	for id: String in EnemySpriteLayer.SPRITE_SETS:
		var path := String(EnemySpriteLayer.SPRITE_SETS[id])
		assert_true(ResourceLoader.exists(path), id + " exists")
		var frames := load(path) as SpriteFrames
		assert_not_null(frames, id + " frames load")
		assert_eq(EnemySpriteLayer.validate_frames(frames), "",
				id + " idle+walk core validates")
		assert_true(id in FULL, id + " known full set (cycle19)")
		assert_eq(EnemySpriteLayer.missing_states(frames), [],
				id + " full set, nothing missing")


func test_full_set_frame_counts_and_cell() -> void:
	var frames := load(String(EnemySpriteLayer.SPRITE_SETS[
			"husk_runner"])) as SpriteFrames
	var counts := {"idle": 4, "walk": 6, "attack": 7,
			"hurt": 2, "death": 5}
	for state_name: String in counts:
		for dir_name: String in DIRS:
			var anim := StringName(state_name + "_" + dir_name)
			assert_eq(frames.get_frame_count(anim),
					int(counts[state_name]),
					"husk_runner %s frames" % anim)
			assert_eq(frames.get_frame_texture(anim, 0).get_size(),
					Vector2(256, 384), "husk_runner %s cell" % anim)


func test_sector_selection_and_hysteresis() -> void:
	assert_eq(EnemySpriteLayer.SECTOR_DIRS, DIRS, "sector order")
	for sector in 8:
		assert_eq(EnemySpriteLayer.sector_for(
				_sector_vec(sector)), sector,
				"centre vector %d -> %s" % [sector, DIRS[sector]])
		assert_eq(NpcSpriteLayer.sector_for(_sector_vec(sector)),
				sector, "NPC layer agrees on centre %d" % sector)
	# 5 deg hysteresis past the 22.5 boundary (contract 121).
	var inside := deg_to_rad(22.5 + 4.0)
	var v_in := EnemySpriteLayer.TOWARD_CAMERA * cos(inside) \
			+ EnemySpriteLayer.SCREEN_RIGHT * sin(inside)
	assert_eq(EnemySpriteLayer.sector_for(v_in * 2.0, 0), 0,
			"inside hysteresis band keeps s")
	var outside := deg_to_rad(22.5 + 6.0)
	var v_out := EnemySpriteLayer.TOWARD_CAMERA * cos(outside) \
			+ EnemySpriteLayer.SCREEN_RIGHT * sin(outside)
	assert_eq(EnemySpriteLayer.sector_for(v_out * 2.0, 0), 1,
			"past hysteresis band switches to se")
	assert_eq(EnemySpriteLayer.sector_for(Vector3.ZERO, 4), 4,
			"deadzone keeps current sector")


func test_state_int_parity_with_dummy() -> void:
	assert_eq(EnemySpriteLayer.ST_IDLE,
			Combat3DRemnantDummy.State.IDLE, "IDLE parity")
	assert_eq(EnemySpriteLayer.ST_CHASE,
			Combat3DRemnantDummy.State.CHASE, "CHASE parity")
	assert_eq(EnemySpriteLayer.ST_WINDUP,
			Combat3DRemnantDummy.State.WINDUP, "WINDUP parity")
	assert_eq(EnemySpriteLayer.ST_ACTIVE,
			Combat3DRemnantDummy.State.ACTIVE, "ACTIVE parity")
	assert_eq(EnemySpriteLayer.ST_RECOVERY,
			Combat3DRemnantDummy.State.RECOVERY, "RECOVERY parity")
	assert_eq(EnemySpriteLayer.ST_STAGGERED,
			Combat3DRemnantDummy.State.STAGGERED, "STAGGERED parity")
	assert_eq(EnemySpriteLayer.ST_DEAD,
			Combat3DRemnantDummy.State.DEAD, "DEAD parity")
	assert_eq(EnemySpriteLayer.ST_RETURN,
			Combat3DRemnantDummy.State.RETURN, "RETURN parity")


func test_visual_state_and_anim_selection() -> void:
	var S := Combat3DRemnantDummy.State
	assert_eq(EnemySpriteLayer.visual_state(S.IDLE, false, false),
			"idle", "idle still")
	assert_eq(EnemySpriteLayer.visual_state(S.CHASE, false, true),
			"walk", "chase moving walks")
	assert_eq(EnemySpriteLayer.visual_state(S.RETURN, false, true),
			"walk", "return moving walks")
	assert_eq(EnemySpriteLayer.visual_state(S.CHASE, false, false),
			"idle", "chase at preferred range idles")
	assert_eq(EnemySpriteLayer.visual_state(S.WINDUP, false, false),
			"attack", "windup attacks (held)")
	assert_eq(EnemySpriteLayer.visual_state(S.ACTIVE, true, false),
			"attack", "active attacks over hurt")
	assert_eq(EnemySpriteLayer.visual_state(S.RECOVERY, false, false),
			"attack", "recovery holds attack pose")
	assert_eq(EnemySpriteLayer.visual_state(S.STAGGERED, false, false),
			"hurt", "stagger hurts")
	assert_eq(EnemySpriteLayer.visual_state(S.CHASE, true, true),
			"hurt", "hurt flash over walk")
	assert_eq(EnemySpriteLayer.visual_state(S.DEAD, true, false),
			"death", "death over hurt")
	var full := load(String(EnemySpriteLayer.SPRITE_SETS[
			"husk_runner"])) as SpriteFrames
	for sector in 8:
		for visual: String in ["idle", "walk", "attack", "hurt",
				"death"]:
			assert_eq(EnemySpriteLayer.anim_for(full, visual,
					sector), StringName(visual + "_"
					+ DIRS[sector]),
					"full %s sector %d" % [visual, sector])
	# Ticket acceptance: partial set attack missing -> fallback
	# (constructed partial; all shipped sets full since cycle19).
	var partial := (load(String(EnemySpriteLayer.SPRITE_SETS[
			"standard_remnant"])) as SpriteFrames).duplicate() \
			as SpriteFrames
	for state_name: String in ["attack", "hurt", "death"]:
		for dir_name: String in DIRS:
			partial.remove_animation(
					StringName(state_name + "_" + dir_name))
	for sector in 8:
		assert_eq(EnemySpriteLayer.anim_for(partial, "attack",
				sector), StringName("idle_" + DIRS[sector]),
				"standard_remnant attack falls back idle %d"
				% sector)
		assert_eq(EnemySpriteLayer.anim_for(partial, "death",
				sector), StringName("idle_" + DIRS[sector]),
				"standard_remnant death falls back idle %d"
				% sector)
		assert_eq(EnemySpriteLayer.anim_for(partial, "hurt",
				sector, true), StringName("walk_" + DIRS[sector]),
				"standard_remnant hurt keeps walking %d" % sector)
		assert_eq(EnemySpriteLayer.anim_for(partial, "walk",
				sector), StringName("walk_" + DIRS[sector]),
				"standard_remnant walk plays %d" % sector)


func test_partial_core_set_rejected_whole() -> void:
	var frames := (load(String(EnemySpriteLayer.SPRITE_SETS[
			"husk_runner"])) as SpriteFrames).duplicate() \
			as SpriteFrames
	frames.remove_animation(&"walk_n")
	assert_eq(EnemySpriteLayer.validate_frames(frames),
			"missing_anim:walk_n",
			"partial core falls back whole to capsule")
	assert_eq(EnemySpriteLayer.validate_frames(null),
			"frames_not_spriteframes", "null frames rejected")


func test_bind_hides_capsule_shared_scale_feet_pivot() -> void:
	for arch: String in Combat3DRemnantDummy.ARCHETYPES:
		var d := _spawn(arch)
		assert_true(d.sprite_bound(), arch + " sprite bound: "
				+ d.sprite_status)
		assert_true(d.sprite_status.begins_with("bound:"),
				arch + " status bound")
		var spr := _sprite(d)
		assert_not_null(spr, arch + " sprite node")
		assert_eq(spr.billboard,
				BaseMaterial3D.BILLBOARD_FIXED_Y,
				arch + " fixed-Y billboard")
		assert_eq(spr.alpha_cut,
				SpriteBase3D.ALPHA_CUT_DISCARD,
				arch + " alpha scissor")
		assert_almost_eq(spr.pixel_size, 2.07 / 384.0, 0.000001,
				arch + " shared pixel_size")
		assert_almost_eq(spr.position.y,
				EnemySpriteLayer.feet_offset_m(2.07), 0.0001,
				arch + " feet pivot (368 baseline)")
		var layer := d.get_node("EnemySpriteLayer") as Node3D
		var arch_scale := float(Combat3DRemnantDummy
				.ARCHETYPES[arch]["scale"])
		assert_almost_eq(layer.scale.x, 1.0 / arch_scale, 0.0001,
				arch + " counter-scale vs archetype scale")
		assert_false(spr.flip_h, arch + " flip_h never set")
		for child: Node in d.get_children():
			if child is MeshInstance3D:
				assert_false((child as MeshInstance3D).visible,
						arch + " capsule mesh hidden")
		assert_false((d.get_node("Presentation") as Node3D)
				.visible, arch + " dressing hidden")
		assert_not_null(layer.get_node_or_null("ContactShadow"),
				arch + " contact blob")
		# free() not queue_free(): off-tree test roots never flush the
		# deletion queue before Autowork counts orphans (whole subtree).
		d.free()


func test_live_drive_sectors_walk_attack_hurt_death() -> void:
	var d := _spawn("rusher") # husk_runner, full set
	for sector in 8:
		_face(d, sector)
		d.tick(0.016)
		assert_eq(String(_sprite(d).animation),
				"idle_" + DIRS[sector],
				"rusher idle sector %d" % sector)
	# Walk: ground movement between ticks selects walk_<dir>.
	_face(d, 2)
	d.tick(0.016)
	d.position += _sector_vec(2) * 0.5
	d.tick(0.1)
	assert_eq(String(_sprite(d).animation), "walk_e",
			"moving rusher walks east")
	d.tick(0.1)
	assert_eq(String(_sprite(d).animation), "idle_e",
			"stopped rusher idles")
	# Attack held through windup, sector frozen.
	d.begin_windup()
	assert_eq(String(_sprite(d).animation), "attack_e",
			"windup plays attack_e")
	_face(d, 6)
	d.tick(0.016)
	assert_eq(String(_sprite(d).animation), "attack_e",
			"sector frozen through windup (pose held)")
	d.begin_active()
	assert_eq(String(_sprite(d).animation), "attack_e",
			"active keeps attack_e")
	d.begin_recovery()
	assert_eq(String(_sprite(d).animation), "attack_e",
			"recovery keeps attack_e")
	d.tick(1.0) # recovery expires -> chase/idle, facing w now
	assert_eq(String(_sprite(d).animation), "idle_w",
			"recovery end re-faces")
	# Hurt anim + tint, then expiry.
	d.take_damage(5.0)
	assert_eq(String(_sprite(d).animation), "hurt_w",
			"hurt plays hurt_w")
	assert_eq(_sprite(d).modulate, EnemySpriteLayer.HURT_TINT,
			"hurt tint on")
	d.tick(0.3)
	assert_eq(_sprite(d).modulate, Color.WHITE, "hurt tint off")
	# Death anim owns the corpse: no capsule fall.
	d.take_damage(9999.0)
	assert_false(d.alive, "rusher dead")
	assert_eq(String(_sprite(d).animation), "death_w",
			"death plays death_w")
	assert_almost_eq(d.rotation_degrees.x, 0.0, 0.001,
			"no capsule death-fall rotation")
	assert_almost_eq(d.position.y, 0.0, 0.001,
			"corpse stays at ground point")
	d.revive() # revive zeroes rotation (facing ne sector)
	assert_true(d.alive, "revived")
	assert_eq(String(_sprite(d).animation), "idle_ne",
			"revive returns to sector idle for reset facing")
	_face(d, 6)
	d.tick(0.016)
	assert_eq(String(_sprite(d).animation), "idle_w",
			"revived rusher re-faces west idle")
	d.free()


func test_former_partial_archetype_full_no_capsule_pop() -> void:
	# Cycle19: caster pool_acolyte is a full 5-state set now.
	var d := _spawn("caster")
	assert_eq(d.sprite_status, "bound:pool_acolyte",
			"caster full status, nothing missing")
	_face(d, 0)
	d.tick(0.016)
	d.begin_windup()
	assert_eq(String(_sprite(d).animation), "attack_s",
			"caster windup plays attack_s (cycle19 art)")
	assert_true(d.sprite_bound(), "caster stays sprite in windup")
	d.take_damage(9999.0)
	assert_eq(String(_sprite(d).animation), "death_s",
			"caster death plays death_s (cycle19 art)")
	assert_almost_eq(d.rotation_degrees.x, 0.0, 0.001,
			"no capsule pop/fall on death")
	d.free()


func test_capsule_fallback_and_override() -> void:
	var d := _spawn("frontline", "no_such_sprite")
	assert_false(d.sprite_bound(), "unknown override unbound")
	assert_eq(d.sprite_status,
			"capsule_fallback:unmapped:frontline/no_such_sprite",
			"fallback reason recorded")
	var capsule_visible := false
	for child: Node in d.get_children():
		if child is MeshInstance3D \
				and (child as MeshInstance3D).visible:
			capsule_visible = true
	assert_true(capsule_visible, "capsule visible on fallback")
	assert_true((d.get_node("Presentation") as Node3D).visible,
			"dressing visible on fallback")
	d.free()
	var g := _spawn("frontline", "grave_mite")
	assert_eq(g.sprite_status, "bound:grave_mite",
			"override binds full grave_mite set")
	g.free()


func test_boss_phase_recorded_no_fake_swap() -> void:
	# Phase art proof: p2/p3 anims exist, no 8-dir anims.
	var phases := load(EnemySpriteLayer.BOSS_PHASES_PATH) \
			as SpriteFrames
	assert_not_null(phases, "boss phases set exists")
	for anim: StringName in [&"idle_p2", &"walk_p2", &"attack_p2",
			&"hurt_p2", &"death_p2", &"idle_p3", &"walk_p3",
			&"attack_p3", &"hurt_p3", &"death_p3"]:
		assert_true(phases.has_animation(anim),
				"phases set has " + String(anim))
	for dir_name: String in DIRS:
		assert_false(phases.has_animation(
				StringName("idle_" + dir_name)),
				"phases set has no idle_" + dir_name
				+ " (single-direction, unwired)")
	var d := _spawn("boss")
	assert_eq(d.sprite_status, "bound:corrupted_remnant_boss",
			"boss bound full (cycle19)")
	var frames_before := _sprite(d).sprite_frames
	assert_true(frames_before.resource_path.contains(
			"corrupted_remnant_boss_"),
			"boss starts on its split set: "
			+ frames_before.resource_path)
	d.take_damage(240.0) # 600 -> 360 = 60% crosses 66%
	assert_eq(d.phase, 2, "boss phase 2 at <=66%")
	# No fake swap = never the single-direction phases set.
	# The frames object itself may legitimately change: the
	# hit swaps the per-state split pages (idle -> hurt/attack;
	# exposed 2026-12-29 when the boss attack/hurt/death split
	# pages were finally imported and started loading).
	assert_ne(_sprite(d).sprite_frames, phases,
			"phase 2 does not swap to phases set")
	assert_true(_sprite(d).sprite_frames.resource_path.contains(
			"corrupted_remnant_boss_")
			and not _sprite(d).sprite_frames.resource_path
			.contains("_phases_"),
			"phase 2 keeps boss split set: "
			+ _sprite(d).sprite_frames.resource_path)
	assert_eq((d.get_node("EnemySpriteLayer")
			as EnemySpriteLayer).phase, 2, "layer recorded p2")
	d.take_damage(180.0) # 360 -> 180 = 30% crosses 33%
	assert_eq(d.phase, 3, "boss phase 3 at <=33%")
	assert_ne(_sprite(d).sprite_frames, phases,
			"phase 3 does not swap to phases set")
	assert_true(_sprite(d).sprite_frames.resource_path.contains(
			"corrupted_remnant_boss_")
			and not _sprite(d).sprite_frames.resource_path
			.contains("_phases_"),
			"phase 3 keeps boss split set: "
			+ _sprite(d).sprite_frames.resource_path)
	d.free()


func test_archetype_swap_rebinds_sprite() -> void:
	var d := _spawn("frontline")
	assert_eq(d.sprite_status, "bound:remnant_soldier",
			"frontline wears remnant_soldier")
	d.configure("boss") # main naming beat reuses the dummy
	assert_eq(d.sprite_status, "bound:corrupted_remnant_boss",
			"boss swap rebinds sprite")
	assert_not_null(_sprite(d), "boss sprite node after swap")
	var layer := d.get_node("EnemySpriteLayer") as Node3D
	assert_almost_eq(layer.scale.x, 1.0 / 1.9, 0.0001,
			"boss counter-scale after swap")
	d.free()


## F1: blob world yaw is the EF7 iso 45 deg at every facing
## (counter-rotated against the dummy), ellipse radii still
## grow by archetype scale. Rusher 0.9 + boss 1.9 bracket it.
func test_contact_blob_iso_aligned_at_every_facing() -> void:
	var radii := Hd2dEnvFit.contact_radii(2.07 * 0.85)
	var tree := Engine.get_main_loop() as SceneTree
	for arch: String in ["rusher", "boss"]:
		# Inside the real tree: off-tree global transforms do
		# not propagate, and world yaw is the claim under test.
		var d := Combat3DRemnantDummy.new()
		d.use_sprite_visual = true # sprite contract, see _spawn
		tree.root.add_child(d)
		await tree.process_frame
		await tree.process_frame
		d.configure(arch)
		var blob := d.get_node(
				"EnemySpriteLayer/ContactShadow") as MeshInstance3D
		assert_not_null(blob, arch + " contact blob")
		var arch_scale := float(Combat3DRemnantDummy
				.ARCHETYPES[arch]["scale"])
		for sector in 8:
			_face(d, sector)
			d.tick(0.016)
			var yaw_err := absf(wrapf(blob.global_rotation.y
					- deg_to_rad(45.0), -PI, PI))
			assert_almost_eq(yaw_err, 0.0, 0.001,
					"%s blob world yaw iso at sector %d"
					% [arch, sector])
			var basis := blob.global_transform.basis
			assert_almost_eq(basis.x.length(),
					radii.x * arch_scale, 0.001,
					"%s blob rx world at sector %d"
					% [arch, sector])
			assert_almost_eq(basis.z.length(),
					radii.y * arch_scale, 0.001,
					"%s blob rz world at sector %d"
					% [arch, sector])
		# Frozen states align too: windup facing held, blob iso.
		_face(d, 6)
		d.begin_windup()
		var windup_err := absf(wrapf(blob.global_rotation.y
				- deg_to_rad(45.0), -PI, PI))
		assert_almost_eq(windup_err, 0.0, 0.001,
				arch + " blob iso through windup")
		d.free()


## F2: main stationary in-range enemy tracks a circling
## player (rotation + sprite sector same tick, no movement,
## no grant while on cooldown); at grant the sector agrees
## with the snapshot dir, and windup/recovery freeze facing,
## sector and strike while the player keeps circling.
func test_main_stationary_enemy_tracks_circling_player() -> void:
	var main := Main3D.new() # off-tree: tick logic only
	var player := Combat3DPlayerProto.new()
	main.player = player
	var d := _spawn("frontline") # preferred 2.2, range 3.2
	var entry := {"node": d, "aggroed": true,
			"telegraph_left": 0.0, "cooldown": 5.0,
			"marker": null, "strike": {}}
	# Closing branch still moves + faces (sector e, 5 m out).
	player.global_position = _sector_vec(2) * 2.5
	main._tick_one_enemy(entry, 0.016, 0)
	assert_gt(d.global_position.length(), 0.0,
			"closing enemy moves toward player")
	assert_almost_eq(Vector3(-sin(d.rotation.y), 0.0,
			-cos(d.rotation.y)).dot(_sector_vec(2).normalized()),
			1.0, 0.001, "closing enemy faces player")
	# Stationary at 2 m (inside preferred + range), cooldown
	# blocks the grant: sector must track every circling step.
	d.global_position = Vector3.ZERO
	for settle in 2: # movement sample settles after teleport
		player.global_position = _sector_vec(0)
		main._tick_one_enemy(entry, 0.016, 0)
	for sector in 8:
		player.global_position = _sector_vec(sector)
		main._tick_one_enemy(entry, 0.016, 0)
		assert_eq(d.global_position, Vector3.ZERO,
				"stationary enemy does not move sector %d"
				% sector)
		assert_false(d.telegraphing,
				"cooldown blocks grant sector %d" % sector)
		assert_eq(String(_sprite(d).animation),
				"idle_" + DIRS[sector],
				"stationary sector tracks player %d" % sector)
		assert_almost_eq(Vector3(-sin(d.rotation.y), 0.0,
				-cos(d.rotation.y)).dot(
				_sector_vec(sector).normalized()), 1.0, 0.001,
				"stationary facing tracks player %d" % sector)
	# Grant facing w: sector, facing and snapshot dir agree.
	entry["cooldown"] = 0.0
	player.global_position = _sector_vec(6)
	main._tick_one_enemy(entry, 0.016, 0)
	assert_true(d.telegraphing, "windup granted in range")
	assert_eq(String(_sprite(d).animation), "attack_w",
			"grant sector matches snapshot facing")
	var strike_dir: Vector3 = entry["strike"]["dir"]
	assert_almost_eq(strike_dir.dot(
			_sector_vec(6).normalized()), 1.0, 0.001,
			"snapshot dir is grant-time to_player")
	var frozen_yaw := d.rotation.y
	# Player circles on during windup: nothing re-faces.
	player.global_position = _sector_vec(2)
	main._tick_one_enemy(entry, 0.016, 0)
	assert_almost_eq(d.rotation.y, frozen_yaw, 0.0001,
			"windup facing frozen on snapshot")
	assert_eq(String(_sprite(d).animation), "attack_w",
			"windup sector frozen on snapshot")
	assert_eq(entry["strike"]["dir"], strike_dir,
			"strike snapshot untouched in windup")
	# Expiry resolves the snapshot (player 2 m out, circle
	# r=1.7: no hit), recovery still does not track.
	entry["telegraph_left"] = 0.001
	main._tick_one_enemy(entry, 0.016, 0)
	assert_eq(d.state, Combat3DRemnantDummy.State.RECOVERY,
			"strike resolves into recovery")
	player.global_position = _sector_vec(4)
	main._tick_one_enemy(entry, 0.016, 0)
	assert_almost_eq(d.rotation.y, frozen_yaw, 0.0001,
			"recovery facing frozen (punish window)")
	assert_eq(String(_sprite(d).animation), "attack_w",
			"recovery sector frozen")
	d.free()
	player.free()
	main.free()
