# Elyra cycle29 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle29-a/`); no git/game/workflows
edits by this lane. **Base = cycle28-A idle f0 layers only** (short
scarf / short dress identity kept). Rebuild:
`python3 build_elyra_cycle29_a.py` then
`python3 previews_checks_cycle29_a.py`. Pixel Snapper NOT used.
Palette `palette_cycle21.json` byte-identical shared 128 (sha256 in
`checks.json`).

## Deliverable
176 composites (idle 8x4, walk 8x8, hurt 8x4, death 8x6), each
512x768 master + 256x384 cell, 6 layers body/core/scarf/halo/weapon/
effects per frame at both sizes (2,533 PNG/GIF incl. previews;
`manifest.json`). MC order body>core>scarf>halo>weapon>effects
recomposites exactly 176/176 master and 176/176 cell. Previews: 8-dir
sheets (dark/light/checker/town/**pure black**), sequence sheets
(dark+town+black), GIFs every state x direction (32, on black,
**variable timing**, `timing.json`), layers, turnaround, before/after
cycle28->29, closeups (on black).

## Cycle29 re-authoring (vs cycle28)
- **Death anatomy, NO rigid rotation**: pelvis/waist/chest/head are
  separate segments with different angles per frame (spine spread
  19/26/30/32/28/27 deg f0-f5; e.g. f5 pelvis 72 / waist 80 / chest 87
  / head 99), segment lengths preserved, spine curls as she falls.
  Stagger -> **kneel** (front foot planted, shin vertical, front knee
  127 deg; back knee down on ground, shin folded flat behind, 93 deg)
  -> **hip-drop** side-sit (support arm straight, elbow ~175 deg, hand
  planted) -> torso fall (elbow collapse, forearm grounded) ->
  **prone** (one leg extended 179 deg, one bent 65 deg, near arm
  elbow-back hand toward cheek, far arm grounded by hip, hair spilled
  on ground, dress cloth re-draped over prone back + skirt fan pooled
  under limbs with gravity folds, halo past head on ground).
  Heights fall monotonically every dir (s 609/523/382/287/226/209),
  grounded y=735. Arm segment lengths normalised (~90-110 upper /
  97-108 forearm). Spine core nodes ride the flexed spine (back dirs).
- **Death scarf length = idle**: tail centreline arc length solved to
  exactly the idle tail length every frame/dir (**ratio 1.000**,
  `pose_metrics.json`/`checks.json`); hangs with gravity early, droops
  then S-fold pools in offset ground bands prone. Scarf-layer px ratio
  vs idle 0.59-1.13 (prone lower only from fold overlap, not shorter
  cloth). Wrap re-authored at the flexed neck; single scarf layer,
  ghost 0px.
- **Walk hip weight / knee / cloth lag**: weight-shift span 40px (s/n),
  pelvic roll up to 22px (swing hip drops, stance hikes), asymmetric
  bob (acceptance dip +3 -> passing rise -8), swing knee flexion to
  85 deg (s/n) with knee raised 86px, stance knee near-straight
  (157-176 deg), gown panel lag span 55.6px and scarf lag span 48px,
  both phase-delayed behind the hip (follow-through). Anchor y=735 all
  frames; pose foot separation min 60px s/n (low-band component metric
  merges through panels, same as cycle28).
- **Idle/hurt silhouette acting + rim on black**: idle contrapposto
  (weight hip +8, counter shoulder -6, head -3, one arm long/relaxed,
  other bent with negative-space triangle); hurt head thrown furthest
  (head > shoulder > chest > waist > anchored hip), clutch elbow out,
  trailing arm thrown wide. Rim light recolours dark silhouette-edge
  pixels in their owning layer (pale silver-gold key side + faint
  counter-edge, palette-exact purple on scarf): edge luminance on
  black s idle 94.9->143.2, hurt f1 66.2->146.1; dark-edge fraction
  idle 0.247->0.008, hurt 0.558->0.037. Pure-black sheets + GIFs prove
  separation.
- **Walk back skin window FIXED**: under-skirt + inner back panels
  redrawn over the repainted thighs (hem lagging stride) for n/ne/nw.
  Centre-box skin px (y400-620) max per dir: cycle28 n 1343 / ne 1505
  / nw 1351 -> **cycle29 0 / 0 / 0 all frames**. Swing shin/boot still
  reads below/beside panel tips.
- **Variable GIF timing** (authored ms, readback verified in
  `checks.json`; GIF centisecond quantisation 105->100 etc.):
  idle [280,170,340,170], walk [180,105,85,135]x2 (contact hold,
  passing quick), hurt [85,340,210,280] (impact snap, settle hold),
  death [240,420,360,270,460,950] (kneel/hip-drop holds, long final).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
**VERDICT PASS all 8 runs** (mc-ready idle 224 / walk 448 / hurt 224 /
death 336; cell 32/64/32/48). Logs `validator-mc-*.txt`,
`validator-cell-*.txt`. Purple <=8.2% (<15%), blue front/side 0px,
scarf ghost 0px, speckle <60px components: body/scarf/core 0,
halo/effects <=1.

## Honest limits
Segment bands are still warped sprite slices (joint overlaps hidden by
drape/wrap/hair, not hand-painted anatomy); prone front thigh skin
patch remains from the dress slit; hair spill reads as a grey sheet at
cell size; rim is a graphic 1px edge, strong on black by design and
may look outlined on light backgrounds; scarf prone area ratio <1 from
fold overlap though arc length is exact; walk s/n low-band foot
separation metric merges through gown panels (pose separation 60px).
Maker conformance only — independent QC and Neonyne look verdict NOT
RUN. Device/playtest/integration NOT RUN.
