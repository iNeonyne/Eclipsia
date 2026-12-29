extends AutoworkTest
## CAST8-03 (maker lane): damage-state selection plumbing.
## Elyra D1/D2 left chassis reveal (LEDGER D16 android cues
## options 1+2; ceramic doll option 3 NOT chosen) + enemy
## <=50/<=25% overlay;
## boss overlay enters at phase 66/33 (121 s4, cycle7 D1).
## NO runtime damage art exists: these tests prove (a) honest
## base fallback + status with the real tree, (b) switch to
## variant anims when a FAKE variant set is merged in,
## (c) tier-by-tier fallback (D2 absent -> D1 -> base),
## (d) HP thresholds + heal hysteresis, (e) no anim restart /
## phase preserved on tier change, (f) shard count invariant.
## Fake textures are 4x4 logic stand-ins, NOT art; visual /
## device / playtest verdicts NOT RUN. QC owed (maker lane).

const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]


## Fake overlay SpriteFrames: complete 8-dir <state>_d<tier>
## anims for each [state, tier, frames] spec.
func _fake_overlay(specs: Array) -> SpriteFrames:
	var img := Image.create(4, 4, false, Image.FORMAT_RGBA8)
	img.fill(Color.WHITE)
	var tex := ImageTexture.create_from_image(img)
	var frames := SpriteFrames.new()
	if frames.has_animation("default"):
		frames.remove_animation("default")
	for spec: Array in specs:
		for dir_name: String in DIRS:
			var anim := StringName(String(spec[0]) + "_"
					+ dir_name + "_d" + str(int(spec[1])))
			frames.add_animation(anim)
			frames.set_animation_speed(anim, 8.0)
			frames.set_animation_loop(anim, true)
			for i in int(spec[2]):
				frames.add_frame(anim, tex)
	return frames


func _elyra() -> ElyraHd2dController:
	var ctrl := ElyraHd2dController.new()
	ctrl.manual_mode = true
	add_child(ctrl)
	ctrl.build() # test node is off-tree: _ready never fires
	return ctrl


func test_thresholds_and_hysteresis() -> void:
	var V := Hd2dDamageVariant
	assert_eq(V.TIER1_ENTER, 0.50, "D1 enters at <=50%")
	assert_eq(V.TIER2_ENTER, 0.25, "D2 enters at <=25%")
	# Damage direction: exact thresholds enter.
	assert_eq(V.tier_for(1.0, 0), 0, "full = base")
	assert_eq(V.tier_for(0.51, 0), 0, "51% = base")
	assert_eq(V.tier_for(0.50, 0), 1, "50% = D1")
	assert_eq(V.tier_for(0.26, 1), 1, "26% stays D1")
	assert_eq(V.tier_for(0.25, 1), 2, "25% = D2")
	assert_eq(V.tier_for(0.10, 0), 2, "full->10% jumps to D2")
	assert_eq(V.tier_for(0.0, 0), 2, "0% = D2")
	# Heal direction: hysteresis band holds the shown tier.
	assert_eq(V.tier_for(0.52, 1), 1, "heal to 52% holds D1")
	assert_eq(V.tier_for(0.55, 1), 1, "55% edge holds D1")
	assert_eq(V.tier_for(0.56, 1), 0, "56% clears to base")
	assert_eq(V.tier_for(0.28, 2), 2, "heal to 28% holds D2")
	assert_eq(V.tier_for(0.30, 2), 2, "30% edge holds D2")
	assert_eq(V.tier_for(0.31, 2), 1, "31% steps down to D1")
	assert_eq(V.tier_for(0.52, 2), 1, "52% from D2 lands D1")
	assert_eq(V.tier_for(1.0, 2), 0, "full heal clears both")
	# Bad numbers never claim damage art / never crash.
	assert_eq(V.tier_for(NAN, 1), 1, "NaN frac keeps tier")
	assert_eq(V.tier_for(2.0, 2), 0, "frac clamps high")
	assert_eq(V.tier_for(-1.0, 0), 2, "frac clamps low")
	assert_eq(V.frac_of(50.0, 100.0), 0.5, "frac_of half")
	assert_eq(V.frac_of(10.0, 0.0), 1.0, "max 0 reads full")
	assert_eq(V.frac_of(NAN, 100.0), 1.0, "NaN hp reads full")


func test_boss_thresholds_66_33_generic_stays_50_25() -> void:
	var V := Hd2dDamageVariant
	assert_eq(V.BOSS_TIER1_ENTER, 0.66, "boss D1 enters <=66%")
	assert_eq(V.BOSS_TIER2_ENTER, 0.33, "boss D2 enters <=33%")
	# Boss damage enters are the phase thresholds: no drift.
	assert_eq(V.BOSS_TIER1_ENTER,
			float(Combat3DRemnantDummy.PHASE_THRESHOLDS[0]),
			"boss tier1 = phase 2 threshold")
	assert_eq(V.BOSS_TIER2_ENTER,
			float(Combat3DRemnantDummy.PHASE_THRESHOLDS[1]),
			"boss tier2 = phase 3 threshold")
	# Damage direction: exact phase thresholds enter.
	assert_eq(V.tier_for_boss(1.0, 0), 0, "boss full = base")
	assert_eq(V.tier_for_boss(0.67, 0), 0, "boss 67% = base")
	assert_eq(V.tier_for_boss(0.66, 0), 1, "boss 66% = D1")
	assert_eq(V.tier_for_boss(0.60, 0), 1, "boss 60% = D1")
	assert_eq(V.tier_for_boss(0.34, 1), 1, "boss 34% stays D1")
	assert_eq(V.tier_for_boss(0.33, 1), 2, "boss 33% = D2")
	assert_eq(V.tier_for_boss(0.30, 0), 2, "boss full->30% = D2")
	# Same fracs on the generic route stay 50/25.
	assert_eq(V.tier_for(0.60, 0), 0, "generic 60% = base")
	assert_eq(V.tier_for(0.30, 0), 1, "generic 30% = D1 only")
	# Heal hysteresis at boss enters (+5% band holds).
	assert_eq(V.tier_for_boss(0.71, 1), 1, "71% edge holds D1")
	assert_eq(V.tier_for_boss(0.72, 1), 0, "72% clears to base")
	assert_eq(V.tier_for_boss(0.38, 2), 2, "38% edge holds D2")
	assert_eq(V.tier_for_boss(0.39, 2), 1, "39% steps down D1")
	assert_eq(V.tier_for_boss(1.0, 2), 0, "full heal clears")
	assert_eq(V.tier_for_boss(NAN, 1), 1, "NaN keeps boss tier")


func test_boss_dummy_syncs_66_33_generic_dummy_50_25() -> void:
	# Boss dummy (600 HP): 60% is already damage tier 1 and
	# phase 2; 30% is tier 2 / phase 3. No overlay art, so
	# status stays honest fallback at the boss tiers.
	var b := Combat3DRemnantDummy.new()
	add_child(b)
	b.configure("boss")
	assert_true(b.is_boss, "boss archetype flagged")
	assert_eq(b.damage_tier, 0, "boss starts tier 0")
	b.take_damage(240.0) # 600 -> 360 = 60%
	assert_eq(b.damage_tier, 1, "boss 60% HP -> tier 1")
	assert_eq(b.phase, 2, "boss 60% HP -> phase 2")
	# Boss set is full since cycle19 (attack/hurt/death landed):
	# status names the played state (resolver contract) and
	# fallback_base = still no damage-overlay art. First hit
	# plays hurt; the phase-3 transition beat is RECOVERY,
	# which reads as attack.
	assert_eq(b.damage_status, "d1:fallback_base:hurt",
			"boss D1 fallback honest (no overlay art)")
	b.take_damage(180.0) # 360 -> 180 = 30%
	assert_eq(b.damage_tier, 2, "boss 30% HP -> tier 2")
	assert_eq(b.phase, 3, "boss 30% HP -> phase 3")
	assert_eq(b.damage_status, "d2:fallback_base:attack",
			"boss D2 fallback honest (no overlay art)")
	b.revive()
	assert_eq(b.damage_tier, 0, "boss revive clears tier")
	assert_eq(b.phase, 1, "boss revive resets phase")
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	b.free()
	# Generic dummy at the same fractions: 60% base, 30% D1.
	var g := Combat3DRemnantDummy.new()
	add_child(g)
	g.configure("bruiser") # 160 HP, generic thresholds
	g.take_damage(64.0) # 160 -> 96 = 60%
	assert_eq(g.damage_tier, 0, "generic 60% HP stays base")
	g.take_damage(48.0) # 96 -> 48 = 30%
	assert_eq(g.damage_tier, 1, "generic 30% HP -> tier 1")
	g.free()
	# Layer seam directly: is_boss flag selects the enters.
	var layer := EnemySpriteLayer.new()
	add_child(layer)
	assert_eq(layer.set_hp_fraction(0.60, "idle", true), 1,
			"layer boss 60% -> tier 1")
	assert_eq(layer.set_hp_fraction(0.70, "idle", true), 1,
			"layer boss heal 70% holds D1 (hysteresis)")
	assert_eq(layer.set_hp_fraction(0.72, "idle", true), 0,
			"layer boss heal 72% clears")
	assert_eq(layer.set_hp_fraction(0.60, "idle"), 0,
			"layer generic 60% stays base")
	layer.free()


func test_resolver_fallback_chain_and_status() -> void:
	var V := Hd2dDamageVariant
	var frames := _fake_overlay([["idle", 1, 4]])
	# Base anim must exist in the set for tier 0 resolution.
	for dir_name: String in DIRS:
		frames.add_animation(StringName("idle_" + dir_name))
		frames.add_frame(StringName("idle_" + dir_name),
				frames.get_frame_texture(&"idle_s_d1", 0))
	var r := V.resolve_state_anim(frames, "idle", "e", 2, DIRS)
	assert_eq(r["anim"], &"idle_e_d1", "D2 absent -> D1 anim")
	assert_eq(r["tier_used"], 1, "D2 absent -> tier_used 1")
	assert_true(r["fell_back"], "fallback flagged")
	assert_eq(V.status_for("idle", 2, 1),
			"d2:fallback_d1:idle", "honest D2->D1 status")
	r = V.resolve_state_anim(frames, "walk", "e", 1, DIRS)
	assert_eq(r["anim"], &"walk_e", "no walk variant -> base")
	assert_eq(V.status_for("walk", 1, 0),
			"d1:fallback_base:walk", "honest base status")
	assert_eq(V.status_for("idle", 1, 1),
			"d1:variant:idle", "variant status")
	assert_eq(V.status_for("idle", 0, 0),
			"d0:base:idle", "base status")
	# Partial variant (7 dirs) counts absent, merge refuses it.
	var partial := _fake_overlay([["walk", 1, 4]])
	partial.remove_animation(&"walk_n_d1")
	assert_false(V.has_variant_state(partial, "walk", 1, DIRS),
			"7-dir variant is absent")
	var dst := SpriteFrames.new()
	assert_eq(V.merge_variant_anims(dst, partial, DIRS), 0,
			"partial variant never half-merged")
	assert_eq(V.merge_variant_anims(dst, frames, DIRS), 8,
			"complete idle_d1 merges 8 anims")
	assert_eq(V.merge_variant_anims(dst, frames, DIRS), 0,
			"re-merge never overwrites")


func test_real_tree_has_no_damage_art_fallback_honest() -> void:
	# The premise of this lane, asserted so art landing
	# flips the test loudly instead of silently passing.
	for action: String in ElyraHd2dController.ACTIONS:
		for tier in [1, 2]:
			assert_false(ResourceLoader.exists(
					ElyraHd2dController.damage_page_path(
							action, tier)),
					"no Elyra %s d%d page yet" % [action, tier])
	for id: String in EnemySpriteLayer.SPRITE_SETS:
		assert_false(ResourceLoader.exists(
				EnemySpriteLayer.damage_overlay_path(id)),
				"no enemy damage overlay for " + id)


func test_elyra_fallback_then_fake_variant_switch() -> void:
	var ctrl := _elyra()
	var body := ctrl.get_node("ElyraBillboard") \
			as AnimatedSprite3D
	var shards := ctrl.get_node("ElyraShards") \
			as AnimatedSprite3D
	assert_eq(ctrl.damage_status, "d0:base:idle", "starts base")
	# Real tree: D1 requested, no art, base plays, status says so.
	assert_eq(ctrl.set_hp_fraction(0.50), 1, "50% -> D1 tier")
	assert_eq(ctrl.damage_status, "d1:fallback_base:idle",
			"no D1 art: honest fallback")
	assert_eq(String(body.animation), "idle_s", "base body plays")
	assert_eq(ctrl.damage_tier_used, 0, "tier_used 0")
	assert_eq(ctrl.crystal_count(), 12, "12 shards at D1 request")
	# Fake D1 idle+walk, D2 idle only: switch + tier fallback.
	var copied := ctrl.merge_damage_variant_frames(
			_fake_overlay([["idle", 1, 4], ["walk", 1, 4],
					["idle", 2, 4]]))
	assert_eq(copied, 24, "fake variant anims merged")
	assert_eq(ctrl.damage_status, "d1:variant:idle",
			"D1 art present now plays")
	assert_eq(String(body.animation), "idle_s_d1", "body D1 anim")
	# CAST8-05: shards are per-crystal nodes now; the invariant
	# is the pose stays the base action pose, never a variant.
	assert_eq(ctrl.shard_mode, "per_crystal",
			"per-crystal shard layer active")
	assert_true(not shards.visible,
			"baked shard sheet hidden (fallback only)")
	assert_eq(ctrl.set_hp_fraction(0.25), 2, "25% -> D2 tier")
	assert_eq(String(body.animation), "idle_s_d2", "body D2 anim")
	# Walk has D1 only: D2 request falls back to D1, phase kept.
	ctrl.play_action("walk")
	ctrl.advance(0.3) # walk 8 fps -> frame 2
	assert_eq(String(body.animation), "walk_s_d1",
			"walk D2 absent -> D1")
	assert_eq(ctrl.damage_status, "d2:fallback_d1:walk",
			"walk fallback status")
	assert_eq(body.frame, 2, "walk frame advanced")
	ctrl.set_damage_state(1)
	assert_eq(body.frame, 2, "tier change does not restart")
	assert_eq(String(body.animation), "walk_s_d1", "still D1 walk")
	ctrl.set_damage_state(0)
	assert_eq(String(body.animation), "walk_s", "back to base")
	assert_eq(body.frame, 2, "phase kept back to base")
	assert_eq(ctrl.crystal_count(), 12, "12 shards throughout")
	ctrl.free()


func test_elyra_health_signal_hook() -> void:
	var ctrl := _elyra()
	var player := Combat3DPlayerProto.new()
	add_child(player)
	player.hp = 20.0 # 20% before bind: initial sync -> D2
	ctrl.bind_player(player)
	assert_eq(ctrl.damage_state, 2, "bind syncs low HP to D2")
	assert_eq(ctrl.damage_status, "d2:fallback_base:idle",
			"D2 fallback honest (no art)")
	player.hp = 90.0
	player.health_changed.emit(90.0, 100.0)
	assert_eq(ctrl.damage_state, 0, "heal signal clears tier")
	player.health_changed.emit(40.0, 100.0)
	assert_eq(ctrl.damage_state, 1, "damage signal -> D1")
	ctrl.unbind_player()
	player.health_changed.emit(10.0, 100.0)
	assert_eq(ctrl.damage_state, 1, "unbound: signal ignored")
	ctrl.free()
	player.free()


func test_enemy_fallback_then_fake_overlay_switch() -> void:
	var d := Combat3DRemnantDummy.new()
	# Sprite-contract test: force the sprite bind seam, production
	# spawns use only-3D placeholders (CastVisualConfig).
	d.use_sprite_visual = true
	add_child(d)
	d.configure("rusher") # husk_runner full set, 45 HP
	assert_eq(d.damage_tier, 0, "enemy starts tier 0")
	# Real tree: cross 50%, no overlay art, base + honest status.
	d.take_damage(22.5) # 45 -> 22.5 = exactly 50%
	assert_eq(d.damage_tier, 1, "50% HP -> tier 1")
	assert_eq(d.damage_status, "d1:fallback_base:hurt",
			"no overlay art: honest fallback")
	var layer := d.get_node("EnemySpriteLayer") \
			as EnemySpriteLayer
	var spr := layer.get_child(0) as AnimatedSprite3D
	assert_true(String(spr.animation).begins_with("hurt_"),
			"base hurt anim plays: " + String(spr.animation))
	assert_false(String(spr.animation).ends_with("_d1"),
			"no fake D1 suffix")
	# Fake overlay: hurt/idle/walk D1+D2 switch live.
	var copied := layer.merge_damage_variant_frames(
			_fake_overlay([["hurt", 1, 2], ["hurt", 2, 2],
					["idle", 1, 4], ["idle", 2, 4],
					["walk", 1, 6]]))
	assert_eq(copied, 40, "fake enemy variant anims merged")
	assert_eq(d.damage_status, "d1:fallback_base:hurt",
			"dummy status refreshes on next HP sync")
	assert_true(String(spr.animation).ends_with("_d1"),
			"layer switched to hurt D1: "
			+ String(spr.animation))
	assert_eq(layer.damage_status, "d1:variant:hurt",
			"layer status variant")
	# Frame preserved across tier change (no restart).
	spr.frame = 1
	spr.frame_progress = 0.5
	layer.set_damage_tier(2)
	assert_true(String(spr.animation).ends_with("_d2"),
			"tier 2 hurt anim")
	assert_eq(spr.frame, 1, "frame preserved on tier change")
	# Walk D2 absent -> D1 fallback via resolver directly.
	var r := EnemySpriteLayer.anim_for_damage(
			spr.sprite_frames, "walk", 2, true, 2)
	assert_eq(r["anim"], &"walk_e_d1", "walk D2->D1 fallback")
	assert_eq(r["status"], "d2:fallback_d1:walk", "status")
	# Revive clears tier; capsule-fallback enemy still records.
	d.revive()
	assert_eq(d.damage_tier, 0, "revive clears damage tier")
	assert_eq(layer.damage_status, "d0:base:idle",
			"revive status base")
	d.free()
	var g := Combat3DRemnantDummy.new()
	add_child(g)
	g.sprite_id = "no_such_sprite"
	g.configure("frontline")
	assert_false(g.sprite_bound(), "capsule fallback enemy")
	g.take_damage(30.0) # 60 -> 30 = 50%
	assert_eq(g.damage_tier, 1, "capsule enemy tier recorded")
	assert_eq(g.damage_status, "d1:fallback_base:hurt",
			"capsule enemy status honest")
	g.free()


func test_enemy_partial_set_variant_on_played_state() -> void:
	# Constructed partial (caster full since cycle19): strip
	# attack so windup plays idle, and idle_d1 (fake) is what
	# a tier-1 windup must resolve to.
	var frames := (load(String(EnemySpriteLayer.SPRITE_SETS[
			"pool_acolyte"])) as SpriteFrames).duplicate() \
			as SpriteFrames
	for dir_name: String in DIRS:
		frames.remove_animation(StringName("attack_" + dir_name))
	Hd2dDamageVariant.merge_variant_anims(frames,
			_fake_overlay([["idle", 1, 4]]), DIRS)
	var r := EnemySpriteLayer.anim_for_damage(frames,
			"attack", 0, false, 1)
	assert_eq(r["anim"], &"idle_s_d1",
			"windup fallback state carries variant")
	assert_eq(r["status"], "d1:variant:idle", "played-state status")
	r = EnemySpriteLayer.anim_for_damage(frames,
			"attack", 0, false, 2)
	assert_eq(r["anim"], &"idle_s_d1", "tier2 -> idle D1")
	assert_eq(r["status"], "d2:fallback_d1:idle", "status")
