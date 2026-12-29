# Elyra cycle28 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle28-a/`); no git/game/workflows
edits by this lane. Base identity = cycle27-A idle f0 layers. Rebuild:
`python3 build_elyra_cycle28_a.py` then
`python3 previews_checks_cycle28_a.py`. Pixel Snapper NOT used.
Palette `palette_cycle21.json` byte-identical shared 128 (sha256 in
`checks.json`).

## Deliverable
176 composites (idle 8x4, walk 8x8, hurt 8x4, death 8x6), each
512x768 master + 256x384 cell, 6 layers body/core/scarf/halo/weapon/
effects per frame at both sizes (2,525 PNG/GIF incl. previews;
`manifest.json`). MC order body>core>scarf>halo>weapon>effects
recomposites exactly 176/176 master and 176/176 cell. Previews: 8-dir
sheets (dark/light/checker/town), sequence sheets (dark+town), GIFs
every state x direction (32), layers, turnaround, before/after
cycle27->28, closeups.

## Cycle28 repaint (vs cycle27)
- **Death key poses repainted, no shear/flatten**: whole upper body is
  one rigid rotation (uniform scale 1.00->0.90 only, shear 0, no
  segment cuts) through stagger -> readable kneel (front foot planted,
  back knee down, shin folded flat) -> hip-drop side-sit (support arm
  straight) -> torso fall (elbow collapse, forearm grounded) -> prone
  settle -> pooled final. Heights fall monotonically every dir
  (s 646/547/411/259/192/182), grounded y=735. Prone limbs separated
  (f5 ankle sep ~136px, hand sep ~350px, near arm past head, far arm
  bent at waist, one leg extended / one bent), soft scalloped pooled
  gown cloth under limbs + pooled scarf folds, halo beside head on
  ground f4/f5.
- **Arms/hands natural painted, no mannequin/rake**: one smooth tapered
  ribbon silhouette shoulder->elbow->wrist (soft deltoid, no ball
  joints, skin elbow crease only, thin gold cuff/wrist lines), rounded
  palm, fingers close together gently curled with thin separation
  lines (no fan, no gold fingertip dots/knuckle band), thumb along
  palm. Same system all states/dirs.
- **Walk s/n weight + leg readability + cloth lag**: weight shift span
  34px over stance leg, bob -6, swing foot lift 74px with raised knee
  and pointed boot painted over gown panels (stance under panels),
  panel lag 19px and scarf lag 16px behind stride phase.
- **Hurt faces clean + sternum clutch**: soft closed lash curves,
  gentle brows, small mouth (no scribble/zigzag); clutch hand on
  sternum y=240 at settle (276 impact -> 240 grip -> 250 -> 302
  return), diagonal forearm across chest, eyes reopen on return.
- **Scarf shorter + animated, full wrap+tail in scarf layer**: tail
  tip y504-514 idle (was 625-657), narrower S-curve cloth, tip sway in
  idle, stride lag in walk, recoil lag in hurt, drapes into connected
  pooled folds in death (single component, ghost 0px).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
**VERDICT PASS all 8 runs** (mc-ready idle 224 / walk 448 / hurt 224 /
death 336; cell 32/64/32/48). Logs `validator-mc-*.txt`,
`validator-cell-*.txt`. Purple <=11.1% (<15%), blue front/side 0px,
speckle <60px components 0, scarf ghost 0px.

## Honest limits
Prone torso is a rigid-rotated sprite (proportions preserved, but
cloth does not re-drape over the back); pooled cloth is scalloped
fold mounds, still graphic; glove hands read dark/mitten-like at cell
size though fingers are painted at master; arms smoother than painted
torso; walk thigh partly occluded by panels. Maker conformance only —
independent QC and Neonyne look verdict NOT RUN. Device/playtest/
integration NOT RUN.
