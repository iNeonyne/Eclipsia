# ROUTE-01 — shrine walk + town placement/clipping (Lane 3/6)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Design pointers: Playbook 06 §15 (morphology, clear path ≥2.2 m,
clipping is a defect), 43 §5–6 (occlusion), 53 §5.3–5.4 (terrace,
visible steps over ramp collider, town ramp 15–25°); studio
CURRENT.md + 07 touch map. Chapter 1 NOT READY, Gate 1A 0/2.

## Verdict: route FAIL (maker no-teleport PASS claim NOT reproduced)

Existing tool `tools/playthrough_ch1_3d.gd`, real Input +
move_and_slide, max_step 0.397 m (<0.5, no teleports):
- Before: FAIL [walk_to_shrine, walk_to_boss, boss_intro,
  walk_to_alba]; stuck (-3.785,0,-4.848) target (-9.2,0,-8.2).
- After my fixes: FAIL [walk_to_shrine] only; wake→ford PASS,
  boss/Alba/Millow/cart/home PASS; stuck (-3.787,0,-4.849),
  same target. Logs: route01-playthrough-{before,after}.log.
- Root cause (occupancy probe, capsule r0.35 grid,
  route01-occupancy-before.log): target (-9.2,-8.2) is INSIDE
  the cottage_a_LOD0_3 (-9,-7.8) + shrine collision blob; the
  shrine street bezier (-3.5,-3.5)→(-8,-7)→(-11.5,-10.5) runs
  through that cottage. Corridor is pinched shut by banner
  (-4.38,-4.38) + lamp (-3.8,-5.5) + crates (-7.6,-4.6) +
  stall (-6.4,-0.6). A human route exists via z≈-2.5 west lane
  (segment probe below), but the authored waypoint/target and
  the cottage-on-street placement are wrong (06 §15.1: streets
  before buildings; backs/side walls never face a main street).
- All blocking placements live in `scenes/world/briarford_models.gd`
  = FORBIDDEN this lane (scenes). Escalation to its owner:
  move cottage_a_LOD0_3 off the shrine street (or re-route the
  street + playthrough waypoint to the z=-2.5 lane + south ramp
  below), move crates/lamp out of the pinch, shrink banner COL
  (1.34 m wide box for a pole). Until then walk_to_shrine
  cannot PASS; do not trust the cycle7 maker PASS on this tree.

## Fixes in allowed file `scripts/world/greybox_briarford.gd`

1. Invisible-collision defect: `_collide()` made the body a
   SIBLING of its mesh under PROTO_Generated, so Main3D's
   hide+de-collide of replaced greybox (terrace/steps/altar/
   well/banner poles/ground) hid visuals but left collision
   live in the model town (route01-collision-probe.log: greybox
   terrace box y0–1.2, well, poles all active). Body is now a
   child of its mesh (identity local transform); standalone
   greybox behaviour identical, model town now governed by
   model collision as Main3D documents.
2. Authored shrine approach `_shrine_ramp()`: south lane x=-12.6
   (only collision-free corridor between flanking cottages),
   rise 1.2 m / run 3.6 m = 18.4°, visible treads + cheeks over
   ramp collider (53 §5.4), landing top y1.14 (shrine surface
   measures ~1.10; 1.20 step blocked return), flush apron.
   Names ROUTE01_* avoid GREYBOX_REPLACED_PREFIXES so it
   survives in main. Candidate stone dressing, not final art.
   Slab 1.8 m tucks under both cottage eaves; true 2.2 m clear
   path needs cottages moved (escalation above).
3. Segment probe (scratch, plaza placed then WALKED, real
   Input/collision): plaza→z-2.5 lane→ramp foot→ramp (y0.42
   mid, y1.16 landing)→sanctuary (-12.3,1.14,-9.97) PASS;
   sanctuary→ramp→plaza PASS, all 11 waypoints
   (route01-walk-segment-after3.log). Segment only — not a
   full-route proof, and not a substitute for walk_to_shrine.
4. `occlusion_fade.gd` / `west_layout.gd`: read, no change.
   Occlusion core (hysteresis 0.15/0.45, protected, group force)
   matches 43 §5–6; 88 tall occluders register from
   briarford_models (forbidden). west_layout is 2D legacy data,
   not the 3D route.

## Clipping pairs: 44 before → 44 after (measured, unchanged)

`tools/audit_town_clipping.gd`: placements 133, pairs 44/44,
no_collision_tall 6 (ChunkStatic merges), sunk 18 (cottages
miny -0.73). Audit scene is briarford_models only — greybox
fixes cannot move this number; worst non-canopy pairs are all
forbidden-file placements: cottage_11×tree_25 4.5×3.9,
cottage_5×cottage_11 4.1×1.7, shrine×cottage_3 1.7×2.3,
cottage_3×crates 2.1×1.6, inn×cottage_4 0.4×1.9, plus ~25
orchard canopy×canopy (AABB incl. canopy; trunk collision is
separate). ~9 pairs are ChunkStatic merged-chunk AABB false
positives. Escalate list to briarford_models owner; audit tool
should exclude ChunkStatic and report canopy separately.

## Capture

No pic: `tools/capture_town.gd` under Xvfb timed out twice
(180 s / 170 s, route01-capture-{before,after}.log; first hit a
concurrent lane's transient parse error, second hung after
BRIARFORD_MODELS placed=127 occluders=88, no CAPTURE line).
Not cheap on llvmpipe this cycle; capture NOT RUN, retry owed
by QC/integrator on a quiet tree.

## NOT RUN / QC owed

- NOT RUN: device/FPS/touch, fresh-player walk (marker-off,
  06 CT2/CT3), Neonyne visual verdict, full Autowork suite
  (other lanes editing concurrently; playthrough+audit+segment
  probes only), listening.
- QC owed: independent QC of greybox diff (maker ≠ QC);
  briarford_models owner fix + playthrough waypoint re-route,
  then full no-teleport rerun; ramp look verdict (candidate).

CHANGELOG: 2026-12-28 · ROUTE-01 · world/greybox_briarford ·
invisible replaced-greybox collision live in model town +
shrine terrace unreachable on foot → collision parented to
mesh (de-collides with replaced visuals) + authored south
ramp/steps to sanctuary (segment walk PASS both ways);
full route still FAIL walk_to_shrine (cottage on shrine
street, forbidden file, escalated) · proof FAIL/PASS-segment ·
rollback: revert greybox_briarford.gd _collide/_shrine_ramp.
