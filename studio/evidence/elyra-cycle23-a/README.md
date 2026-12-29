# Elyra cycle23 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder; no git/game/workflows edits by this lane.
Source: cycle22-a (idle kept; see below). Rebuild:
`python3 build_elyra_cycle23_a.py [state...]` then
`python3 previews_checks_cycle23_a.py`. Pixel Snapper NOT used.
Palette: `palette_cycle21.json` byte-identical to cycle21-a canonical
shared 128 (sha256 in `checks.json`).

## Deliverable
160 composites (idle 8×4, walk 8×8, hurt 8×4, death 8×4), each
**512×768 master + 256×384 cell**, plus **6 layers
body/core/scarf/halo/weapon/effects** per frame at both sizes
(2,240 state PNGs; 2,300 PNG/GIF incl. previews; `manifest.json`).
MC order **body>core>scarf>halo>weapon>effects** recomposites
**exactly 160/160 master and 160/160 cell** (`checks.json`).
Weapon empty in these states; effects empty except death contact
shadow. Previews: 8-dir sheets (dark/light/checker/town), full
sequence sheets **all 8 dirs × all frames** (dark+town), GIFs for
**every state × every direction** (32), layers, turnaround e/w,
before/after cycle22→23.

## Cycle22 artist FAILs fixed
- **Death f1–f2 redrawn collapse**: f1 buckle (hips drop, torso folds
  17° rigidly, knees bend, halo tilts) → f2 side collapse (torso
  diagonal 47° toward ground, thighs angled, shins folded back, scarf
  trailing, halo fallen by head) → f3 prone (cycle22, vertical smear
  columns stripped). Segments rotate/translate **rigidly — no
  stretching**, so no chair pose, no smear pillars, no head/hair
  elongation. f0 stagger kept from cycle22.
- **Walk n/ne/nw/se authored stride**: merged boot mass erased and
  replaced with two authored legs (skin thigh, black thigh boot, gold
  band+diamond, foot) alternating lift/plant with clear background
  gap between boots; skirt hem points over thigh tops. Foot
  separation (low-band component measure) n 72–108px, ne 65–131px,
  nw 74–126px, se 72–129px across frames (nw f5–f6 / se f6 merge in
  that measure via scarf-tail contact; boots visually separate).
  Grey fragments in leg zone ≤12px (was merged grey mass).
- **Hurt recoil+clutch**: red/white flag-star impact removed
  (effects layer empty, 0px all dirs); steel blade-arm recoloured to
  black glove shading (steel-grey px = 0 front/side; ne/nw count is
  the legitimate blue spine core); authored skin forearm + black
  glove with gold cuff/fingers clutching chest f0–f2, relaxing f3,
  over cycle22 recoil. Hanging blade forearm erased.
- **Turnaround e/w skirt/scarf consistency**: w scarf layer is the
  exact mirror of e and w skirt panel zone is the exact mirror of e
  (mirror diff 0px idle; walk scarf 0px, skirt zone ≤41px speckle
  cleanup) in idle+walk; death rebuilt from that base.
- **Idle kept**: 28/32 idle masters byte-identical to cycle22; only
  w idle skirt/scarf changed (mirror consistency above).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
VERDICT PASS all 8 runs (mc-ready master idle 224 / walk 448 / hurt 224 / death 224 files; cell idle 32 / walk 64 / hurt 32 / death 32). Logs `validator-mc-*.txt`, `validator-cell-*.txt`.
Purple ≤12.9% (<15%), blue front/side 0px, speckle <60px components
max body 1 / others 0.

## Honest limits
Derived from cycle22-a, not hand-authored keyframes: death collapse
is rigid-segment recomposition of the idle sprite (segment seams at
hip/shoulder, prone f3 still cycle22 segmented mapping); authored
walk boots are flatter/more graphic than the painted upper body and
stride is mostly lift+sway on back views; hurt clutch reads clearest
front/diagonal, side/back clutch is a wrapped forearm at the torso
edge; e/w consistency is by mirroring, so w loses its own scarf
variation. Maker conformance only — independent QC and Neonyne look
verdict NOT RUN. Device/playtest/integration NOT RUN.
