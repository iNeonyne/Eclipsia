# Elyra cycle24 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle24-a/`); no git/game/workflows
edits by this lane. Source: cycle23-a. Rebuild:
`python3 build_elyra_cycle24_a.py [state...]` then
`python3 previews_checks_cycle24_a.py`. Pixel Snapper NOT used.
Palette: `palette_cycle21.json` byte-identical to cycle21-a canonical
shared 128 (sha256 in `checks.json`).

## Deliverable
160 composites (idle 8×4, walk 8×8, hurt 8×4, death 8×4), each
**512×768 master + 256×384 cell**, plus **6 layers
body/core/scarf/halo/weapon/effects** per frame at both sizes
(2,240 state PNGs; 2,300 PNG/GIF incl. previews; `manifest.json`).
MC order **body>core>scarf>halo>weapon>effects** recomposites
**exactly 160/160 master and 160/160 cell** (`checks.json`).
Previews: 8-dir sheets (dark/light/checker/town), full sequence sheets
**all 8 dirs × all frames** (dark+town), GIFs for **every state × every
direction** (32), layers, turnaround e/w, before/after cycle23→24.

## Cycle24 work
- **Idle/turnaround kept**: 32/32 idle masters byte-identical to
  cycle23; e/w idle scarf+skirt mirror diff 0px.
- **Walk legs hand-painted all 8 dirs**: tapered armoured thigh boots
  (skin thigh, gold boot-top band, knee diamond plate, shin ridge +
  chevron plates, heel block) on an explicit 8-frame gait table
  contact/loading/midstance/**heel-lift**/**toe-off**/swing-fold/
  swing-pass/reach, with knee bend per phase, **hip sway ±7px + bob**,
  and **arm counter-swing** forearms opposite the same-side leg.
  **Side e/w separation**: stride ±86px, low-band foot separation
  e 64–175px / w 63–178px on non-passing frames (was merged/0 on most
  cycle23 e/w frames); walk scarf e/w mirror diff 0px.
  **Feet anchor exact**: planted sole/toe max-y = **735 on every walk
  frame, all dirs** (`walk_anchor_exact_735_all_frames: true`).
- **Death buckle→kneel→side-fall→prone**: f0 buckle (hips drop, torso
  folds 15°, painted bent legs, feet flat), f1 **kneel** (one knee
  grounded with shin folded back, other foot planted, torso folded
  27°, arm reaching down), f2 side-fall (torso diagonal 56°, thighs
  angled, shins folded along ground, trailing arm hand grounded),
  f3 **prone rebuilt all dirs** by rigid segment folding (torso 82°,
  thigh 68°, shin folded 138°, uniform 0.72 foreshorten + fit-shrink,
  never stretched) — **nw/n prone fixed**: heights nw 202 / n 181px
  (cycle23: 255/221 with pillar smear), bbox inside 11–498px, bottom
  exactly 735 all dirs/frames. Heights fall monotonically every dir
  (e.g. s 641→522→350→192).
- **Hurt clutch connected + stronger recoil**: recoil shear opposite
  facing up to 27px at head (f1) over cycle23 base; clutch rebuilt as
  one connected elbow→wrist→glove chain onto the chest in **all 8
  dirs** (scarf corridor cleared so the forearm reads; gold cuff +
  finger arcs, glove grips f0–f2, eases f3). Effects empty; steel
  blade px 0 front/side (ne/nw count = legitimate blue spine core).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
VERDICT PASS all 8 runs (mc-ready master idle 224 / walk 448 / hurt
224 / death 224 files; cell idle 32 / walk 64 / hurt 32 / death 32).
Logs `validator-mc-*.txt`, `validator-cell-*.txt`.
Purple ≤12.9% (<15%), blue front/side 0px, speckle <60px components
max body 1 / scarf 1 / halo 1 / others 0.

## Honest limits
Painted legs/arms are flatter and more graphic than the painted upper
body; front/back walk stride reads mainly as lift + sway; arm
counter-swing is forearm-only (upper arms kept from base); death
collapse is rigid-segment recomposition of the idle sprite with
painted legs (segment seams at hip/shoulder, prone uniformly
foreshortened 0.72 so it reads smaller); hurt clutch clearest
front/diagonal, side/back is a forearm wrapped to the chest edge;
kneel shin fold is thin. Maker conformance only — independent QC and
Neonyne look verdict NOT RUN. Device/playtest/integration NOT RUN.
