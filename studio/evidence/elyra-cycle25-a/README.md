# Elyra cycle25 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle25-a/`); no git/game/workflows
edits by this lane. Source: cycle24-a **idle identity only** — every state
rebuilt from the cleaned idle base, no cycle24 walk/hurt/death pixels
reused. Rebuild: `python3 build_elyra_cycle25_a.py` then
`python3 previews_checks_cycle25_a.py`. Pixel Snapper NOT used.
Palette: `palette_cycle21.json` byte-identical to cycle21-a canonical
shared 128 (sha256 in `checks.json`).

## Deliverable
160 composites (idle 8×4, walk 8×8, hurt 8×4, death 8×4), each
**512×768 master + 256×384 cell**, plus **6 layers
body/core/scarf/halo/weapon/effects** per frame at both sizes
(2,300 PNG/GIF incl. previews; `manifest.json`). MC order
**body>core>scarf>halo>weapon>effects** recomposites **exactly
160/160 master and 160/160 cell** (`checks.json`). Previews: 8-dir sheets
(dark/light/checker/town), full sequence sheets all 8 dirs × all frames
(dark+town), GIFs for every state × every direction (32), layers,
turnaround e/w, before/after cycle24→25.

## Cycle25 fixes (vs cycle24 artist/QC)
- **Hurt**: clutch glove on **sternum y=252** (f3 ease y=278; waist ref
  ~340) in all 8 dirs, full connected shoulder→elbow→wrist→glove arm,
  **no black erasure blocks** (arm-capsule erase to transparent +
  torso-shaped restore only; no rectangular fill anywhere), recoil warp
  through face/head/shoulders/chest (head dx up to ~35px, chin tuck,
  halo lag/tilt), braced staggered legs.
- **Death**: buckle → **kneel** (grounded knee, shin folded back along
  ground, other foot planted, reaching arm bent to ground, clutch arm)
  → side-collapse → **prone side-lying** (legs extended/stacked, arm
  folded beside head, halo ring on ground clear of neck). Head never cut
  from torso (**no guillotine**), waist join covered by sash/skirt hem
  (**no segment seams**), heights fall monotonically every dir
  (e.g. s 647→541→339→215), body feet grounded y=735 all frames.
  Death core segments are offset 74px toward the hip along the spine
  axis so the validator's upper-central blue band sees them in prone
  poses; still exactly 3 segments.
- **Walk**: **diagonal separation all frames** — low-band foot
  separation min se/ne 90.7, sw/nw 88.3px (all dirs min 85.8; cycle24
  diagonals had 0px merged frames), **full arm counter-swing**
  (upper arm + forearm + glove repainted, hand span e/w 132px,
  diagonals ~240px across both hands), **back forearms connected**
  elbow-to-glove (n/ne/nw both arms), **boots heavier armour mass**
  (wider tapered shaft, outer shin plate, bigger knee diamond,
  chevrons, thick sole/heel). Planted anchor y=735 every frame.
- **Idle**: **breathing visible** — head/chest rise 7px f0→f2 all dirs,
  chest width +11px (s 159→170), halo bob, scarf-tail sway; **spine
  core short 3 segments upper back only** (3 components, bbox
  y177–243, was y171–301 long spine); **back scarf not cloak**
  (n/ne/nw tail shortened to mid-back, max y=468, was ~646);
  **ne/nw feet clean** repainted armoured boots + back skirt panel.
- **Scarf layer only scarf**: purple-dominant pixels only, **body ghost
  0px** max across all 160 frames (was black silhouette in scarf layer).
- Identity kept: white bob, red eyes, gold halo, purple scarf, black
  combat gown, armoured thigh boots, black gloves gold trim.

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
**VERDICT PASS all 8 runs** (mc-ready master idle 224 / walk 448 /
hurt 224 / death 224 files; cell idle 32 / walk 64 / hurt 32 / death 32).
Logs `validator-mc-*.txt`, `validator-cell-*.txt`.
Purple ≤11.7% (<15%), blue front/side 0px, speckle <60px components 0
every layer.

## Honest limits
Painted arms/legs are flatter and more graphic than the painted upper
body (arms read straight/plank-like at extremes, shoulder caps wide);
back skirt panel is a visible trapezoid on n/ne/nw; clutch glove reads
partly as a gold emblem at cell size; death collapse is segment
recomposition of the idle sprite with painted limbs (prone torso
uniformly scaled 0.85, collapse 0.92, to fit the cell); front/back walk
stride reads mainly as lift + sway + arm swing. Maker conformance only —
independent QC and Neonyne look verdict NOT RUN. Device/playtest/
integration NOT RUN.
