extends AutoworkTest
## HD-2D town/environment-fit lane (Playbooks 04 EF1-EF9, 01
## s11-s12, 05 8-dir/16-stretch, 31 G31-9, 120 tool lock).
## Headless code/metrics only: EF9 visual leg, device leg and user
## look verdict are NOT RUN and asserted as such, never as PASS.

const EnvFit := preload("res://scripts/hd2d/env_fit.gd")
const Ef9 := preload("res://scripts/hd2d/ef9_probe.gd")


func test_ef1_density_bands() -> void:
	# Current provisional: 349px figure at H=1.88m = ~185.5 px/m.
	var cast := EnvFit.authored_px_per_m(349.0,
			EnvFit.figure_height_m(2.07, 349.0))
	assert_true(absf(cast - 185.5) < 1.0, "cast density %.1f" % cast)
	assert_eq(EnvFit.density_band(cast, 128.0), "in_band",
			"128px/m town lands EF1 1.25-1.75 ratio")
	assert_eq(EnvFit.density_band(cast, 64.0), "over_cap",
			"superseded 64px/m town is over the 2:1 hard cap")
	assert_eq(EnvFit.density_band(cast, 160.0), "under_band",
			"160 hero density leaves cast under hierarchy band")
	assert_eq(EnvFit.density_band(0.0, 128.0), "invalid", "guard")


func test_ef6_scale_ratios_current_town() -> void:
	var h := EnvFit.figure_height_m(2.07, 349.0)
	assert_true(absf(h - 1.88) < 0.01, "figure H %.3f" % h)
	# Greybox door was 1.7m = 0.90H (below EF6); cycle2 code-side
	# constants raised it to 2.35m = 1.25H, inside 1.15-1.35H.
	# Model-town GLB doors still await asset rescale approval.
	assert_true(EnvFit.ratio_in_band(2.35, h, EnvFit.DOOR_H_RATIO),
			"greybox door 2.35m inside EF6 band at current H")
	assert_true(not EnvFit.ratio_in_band(1.7, h, EnvFit.DOOR_H_RATIO),
			"old 1.7m door remains below band (regression guard)")
	assert_true(EnvFit.ratio_in_band(0.9, h, EnvFit.FENCE_H_RATIO),
			"fence 0.9m inside EF6 fence band")
	assert_true(EnvFit.ratio_in_band(0.9, h, EnvFit.DOOR_W_RATIO),
			"door width inside EF6 band")
	var frac := EnvFit.screen_height_fraction(h)
	assert_true(frac > 0.18 and frac < 0.22,
			"screen fraction %.3f in G31-9 upper arm" % frac)


func test_ef7_contact_ellipse_geometry() -> void:
	for figure_h in [1.64, 1.88, 2.64]:
		var radii := EnvFit.contact_radii(figure_h)
		var ratio := EnvFit.contact_screen_ratio(radii)
		assert_true(ratio >= 0.28 and ratio <= 0.38,
				"H %.2f screen ratio %.3f in EF7 band"
				% [figure_h, ratio])
		assert_true(absf(radii.x
				- EnvFit.CONTACT_RADIUS_PER_H * figure_h) < 0.001,
				"blob radius scales with H")
	# A plain ground circle would read 0.577: too round for EF7.
	assert_true(EnvFit.contact_screen_ratio(Vector2(0.34, 0.34)) > 0.38,
			"unsquashed circle fails EF7 (regression guard)")


func test_ef8_clamped_tint_floor() -> void:
	assert_eq(EnvFit.clamped_tint(Color.WHITE), Color.WHITE,
			"daylight unchanged")
	var night := EnvFit.clamped_tint(Color.BLACK)
	assert_true(night.r >= EnvFit.TINT_FLOOR_MIN
			and night.r <= EnvFit.TINT_FLOOR_MAX,
			"black zone lifts to readability floor, not silhouette")
	var warm := EnvFit.clamped_tint(Color(0.2, 0.1, 0.05), 0.18)
	assert_true(warm.r > warm.g and warm.g > warm.b,
			"zone hue direction preserved under clamp")
	assert_true(EnvFit.clamped_tint(Color.BLACK, 5.0).r
			<= EnvFit.TINT_FLOOR_MAX, "floor argument clamped")


func test_sorting_bands_contract() -> void:
	assert_eq(EnvFit.PRIORITY_BODY, 0, "scissor layers priority 0")
	assert_true(EnvFit.PRIORITY_BLOB < EnvFit.PRIORITY_TELEGRAPH
			and EnvFit.PRIORITY_TELEGRAPH + 1 < EnvFit.PRIORITY_BODY,
			"blob < telegraph fill/rim < body blend order (121 s6)")
	assert_true(absf(EnvFit.SHARD_SORTING_OFFSET_M) <= 0.10,
			"sorting_offset inside 01 s12.4 tie-break cap")


func test_facing8_mapping_and_hysteresis() -> void:
	var f := Hd2dFacing16.new()
	var expect8 := ["s", "se", "se", "e", "e", "ne", "ne", "n",
			"n", "nw", "nw", "w", "w", "sw", "sw", "s"]
	for sector in 16:
		f.snap_world(Hd2dFacing16.screen_angle_to_world(
				Hd2dFacing16.sector_center(sector)))
		assert_eq(f.sector, sector, "sector %d snap" % sector)
		assert_eq(f.name8(), expect8[sector],
				"sector %d nearest 8-dir row" % sector)
	# Hysteresis: nudging 3 deg past a boundary must not flicker.
	f.snap_world(Hd2dFacing16.screen_angle_to_world(0.0))
	f.update_angle(deg_to_rad(11.25 + 3.0))
	assert_eq(f.sector, 0, "inside hysteresis band, sector holds")
	f.update_angle(deg_to_rad(11.25 + 8.0))
	assert_eq(f.sector, 1, "past hysteresis, sector switches")


func test_elyra_facing_agrees_with_facing16() -> void:
	var a := Hd2dFacing16.new()
	var b := ElyraFacing.new()
	for sector in 16:
		var angle := Hd2dFacing16.sector_center(sector)
		a.snap_world(Hd2dFacing16.screen_angle_to_world(angle))
		b.snap_angle(angle)
		assert_eq(b.art_name(), a.name8(),
				"sector %d art row agrees" % sector)
		assert_true(absf(b.lean_rad() - a.lean_rad(true)) < 0.001,
				"sector %d lean agrees (%.4f vs %.4f)"
				% [sector, b.lean_rad(), a.lean_rad(true)])


func test_occlusion_camera_inside_and_unregister_signal() -> void:
	var occ := OcclusionFade.new()
	var seen: Array = []
	occ.alpha_changed.connect(
			func(id: String, alpha: float) -> void:
				seen.append([id, alpha]))
	assert_true(bool(occ.register({"id": "roof",
			"aabb": AABB(Vector3(-2, 2, -2), Vector3(4, 2, 4))})["ok"]),
			"register roof")
	# Camera inside the roof AABB, target outside below it: fade.
	occ.update(Vector3(0, 3, 0), Vector3(6, 0, 0), 0.25)
	assert_true(occ.is_fading("roof"),
			"camera-inside occluder still fades")
	assert_true(occ.alpha_of("roof") < 1.0, "alpha dropping")
	# Target inside too (interior): no fade from this rule.
	occ.update(Vector3(0, 3, 0), Vector3(0, 2.5, 0), 0.25)
	assert_true(not occ.is_fading("roof"),
			"both inside: segment rule does not fade")
	occ.update(Vector3(0, 3, 0), Vector3(6, 0, 0), 0.05)
	assert_true(occ.alpha_of("roof") < 1.0, "faded again")
	var before := seen.size()
	assert_true(occ.unregister("roof"), "unregister")
	assert_true(seen.size() > before
			and is_equal_approx(float(seen[-1][1]), 1.0),
			"unregister emits restore alpha_changed")
	var tp := OcclusionFade.target_point(Vector3(1, 0, 2), 1.88)
	assert_true(absf(tp.y - 1.41) < 0.01, "target point 0.75H")


func test_controller_envfit_wiring() -> void:
	var ctrl := ElyraHd2dController.new()
	ctrl.manual_mode = true
	add_child(ctrl)
	ctrl.build()
	var body := ctrl.get_node_or_null("ElyraBillboard") as AnimatedSprite3D
	var shards := ctrl.get_node_or_null("ElyraShards") as AnimatedSprite3D
	var blob := ctrl.get_node_or_null("ContactShadow") as MeshInstance3D
	assert_true(body != null and shards != null and blob != null,
			"body/shard/blob nodes built")
	assert_eq(body.render_priority, 0, "body scissor priority 0")
	assert_eq(shards.render_priority, 0,
			"shard scissor priority 0 (was 1, ignored + hid bug)")
	assert_true(shards.sorting_offset > 0.0
			and shards.sorting_offset <= 0.10,
			"shard coplanar tie-break offset")
	assert_eq((blob.mesh as CylinderMesh).material.render_priority,
			EnvFit.PRIORITY_BLOB, "blob material in -10 band")
	assert_true(blob.scale.z < blob.scale.x,
			"blob ellipse squashed on depth axis")
	var ratio := EnvFit.contact_screen_ratio(
			Vector2(blob.scale.x, blob.scale.z))
	assert_true(ratio >= 0.28 and ratio <= 0.38,
			"blob screen ratio %.3f EF7" % ratio)
	# Scale arm: blob follows display height.
	var r0 := blob.scale.x
	ctrl.display_height_m = 2.9
	assert_true(blob.scale.x > r0 * 1.3,
			"blob rescales with EF9 scale arm")
	ctrl.display_height_m = 2.07
	# Zone tint: neutral default, night floor, daylight restore.
	assert_eq(body.modulate, Color.WHITE, "neutral tint default")
	ctrl.set_zone_tint(Color.BLACK)
	assert_true(body.modulate.r >= EnvFit.TINT_FLOOR_MIN,
			"night tint floored")
	ctrl.set_zone_tint(Color.WHITE)
	assert_eq(body.modulate, Color.WHITE, "daylight tint restored")
	# Dash re-tick must not restart the clip every frame.
	ctrl.tick(0.1, Vector3.ZERO, Vector3(0, 0, 1),
			ElyraHd2dController.State.DASH)
	var t0: float = ctrl.get("_anim_t")
	ctrl.tick(0.1, Vector3.ZERO, Vector3(0, 0, 1),
			ElyraHd2dController.State.DASH)
	assert_true(float(ctrl.get("_anim_t")) > t0,
			"repeated DASH tick advances, not restarts")
	ctrl.queue_free()


func test_npc_contact_blob_and_tint() -> void:
	var blob := NpcSpriteLayer._make_contact_blob(1.66)
	assert_eq((blob.mesh as CylinderMesh).material.render_priority,
			EnvFit.PRIORITY_BLOB, "NPC blob material band")
	var ratio := EnvFit.contact_screen_ratio(
			Vector2(blob.scale.x, blob.scale.z))
	assert_true(ratio >= 0.28 and ratio <= 0.38,
			"NPC blob EF7 ratio %.3f" % ratio)
	blob.free()
	var layer := NpcSpriteLayer.new()
	layer.set_zone_tint(Color.BLACK)
	assert_true(EnvFit.clamped_tint(Color.BLACK).r
			>= EnvFit.TINT_FLOOR_MIN, "NPC tint floor contract")
	layer.free()


func test_ef9_probe_matrix_headless_only() -> void:
	var arms := Ef9.arms()
	assert_true(arms.size() >= 14, "arm matrix size %d" % arms.size())
	var factors := {}
	for arm in arms:
		factors[String(arm["factor"])] = true
		var m := Ef9.metrics(arm)
		assert_eq(String(m["visual_verdict"]), "NOT RUN",
				"arm %s visual verdict NOT RUN" % m["arm"])
		assert_eq(String(m["user_look_verdict"]), "NOT RUN",
				"arm %s user verdict NOT RUN" % m["arm"])
	for factor in ["density", "outline", "grounding", "palette",
			"scale"]:
		assert_true(factors.has(factor), "EF9 factor %s" % factor)
	var base := Ef9.metrics(arms[0])
	assert_eq(String(base["density_band"]), "in_band",
			"baseline 128px/m in EF1 band")
	# Cycle20: probe props synced to greybox EF6 constants
	# (door 2.35m = 1.25H); greybox only, model-town GLB rescale
	# still pending asset approval.
	assert_true(bool(base["door_h_in_ef6"]),
			"baseline greybox door 2.35m inside EF6 band")
	var ratios: Dictionary = base["prop_h_ratios"]
	assert_true(absf(float(ratios["counter_h"]) - 0.43) < 0.02,
			"counter 0.8m = 0.43H in EF6 table band")
	assert_true(float(ratios["awning_h"]) > 1.15,
			"awning clearance 2.45m above 1.15H")
	var report := Ef9.report()
	assert_eq(String(report["visual_verdict"]), "NOT RUN",
			"report never claims visual PASS")
	assert_true(JSON.stringify(report).length() > 100,
			"report JSON-serialisable for evidence")
