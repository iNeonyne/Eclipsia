# Elyra cycle22 lane A — MC-ready candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder; no git/game/workflows edits by this lane.
Source: cycle21-a idle f0 layers per direction (derived, not
hand-authored). Rebuild: `python3 build_elyra_cycle22_a.py`, delete
`.finalize_v7_done`, `python3 finalize_cycle22_a.py`, then
`python3 previews_checks_cycle22_a.py`. Pixel Snapper NOT used.
Palette: `palette_cycle21.json` copied **byte-identical** from
cycle21-a (canonical shared 128, sha256 in `checks.json`).

## Deliverable
160 composites (idle 8×4, walk 8×8, hurt 8×4, death 8×4), each
**512×768 master + 256×384 cell**, plus **6 true layers
body/core/scarf/halo/weapon/effects** per frame at both sizes
(2,240 state PNGs; 2,286 PNG/GIF incl. previews; `manifest.json`).
MC order **body>core>scarf>halo>weapon>effects** recomposites
**exactly 160/160 master and 160/160 cell** (cell composite built from
cell layers). Weapon empty in these states (daggers hidden, no
floating crystals); effects empty except hurt impact ticks (attached)
and death contact shadow. Body carries underpaint under core/scarf
central overlap (median coverage 92%; prone scarf pool over ground is
the low-coverage exception, correctly absent from body). Locks: white
bob, crimson eyes, purple scarf+lining only (purple ≤11.4% <15%),
black dress minimal gold, gloves, thigh boots, blue spine back only
(front/side blue 0px, core layer empty there), no floating elements.

## Cycle21-A FAILs fixed (measured, `checks.json`)
- **Diagonal copies → true 3/4**: asymmetric near/far foreshortening
  (torso near/far ratio 1.62–2.37), shoulder tilt, staggered legs,
  near arm forward / far arm occluded+shadowed, scarf+skirt trailing
  opposite facing. Front diagonals: hair sweep over far eye, one
  dominant crimson eye, nose/cheek shading. Back diagonals:
  face-profile sliver + crimson eye on facing side, spine offset to
  far side. Silhouette IoU vs cycle21 same-dir 0.45–0.73 (not copies).
- **Walk glide → stride**: leg scissor + foot lift/plant (foot
  separation max 43–113px side/diag/front; n/ne legs merge in the
  low-band measure, stride visible in sequence/GIF), opposite arm
  swing (arm-band cx range 23–70px), double bob (head range
  6.8–13.2px), hip sway + torso counter/roll, skirt+scarf lag on
  delayed phase (scarf tail cx range 24–59px).
- **Idle static → breathing secondary**: chest widen (width range
  23–34px), shoulder rise, head+hair lag (head-y range 5.2–10px),
  arm sway, skirt hem + scarf lag sway, halo float/tilt; 4/4 unique
  frames every dir, looped phase.
- **Hurt weak → recoil/clutch**: hard recoil lean, head snap→drop
  (head travel 31–44px), character-left clutch to chest, other-arm
  flail, knee buckle, step-back, scarf whip, steel chassis reveal +
  attached impact effect. No blue front (cycle21 seam dashes removed).
- **Death rigid rotation → grounded prone**: stagger → buckle →
  authored side-collapse (seated fall, halo fallen) → segmented
  non-rigid ground mapping (head low, torso thick, hips arched, shin
  folded, arms sprawled, skirt spread, scarf pooled flat, halo flat
  dim beside head, contact shadow). Prone bbox ~442×160–251 master,
  bottom on feet line 736.
- **Layers holes/speckle**: 6 layers, underpaint, speckle components
  <60px max body 1 / scarf 5 (scarf-window cuts) / others 0, small
  enclosed holes filled, fragments bridged. Toggle previews included.

## Validator — PASS all 8 runs
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state/*/layers/*_512x768.png
# idle 224 / walk 448 / hurt 224 / death 224 files: VERDICT PASS each
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
# idle 32 / walk 64 / hurt 32 / death 32: VERDICT PASS each
```
Logs `validator-mc-*.txt`, `validator-cell-*.txt`. WARNs only
(padding, feet-centre on death/walk, same-dir duplicate halo/core
layer frames in walk ping-pong). `--mc-ready` forces master size, so
cell MC-order exactness is proven by `checks.json` recomposite, cell
validator run is the non-MC tier run.

## Honest limits
Derived/warped from cycle21-a, not hand-authored keyframes; diagonal
3/4 is transform+repaint, walk far leg synthesised on side/diag,
prone is a segmented mapping of the standing sprite. Back-diagonal
walk boots read as a merged mass in some frames; hurt clutch reads
better in sequence than stills; death f1 hair elongates slightly;
spine core widened by finalize dilation/erosion passes. Maker
conformance only — independent QC and Neonyne look verdict NOT RUN.
Device/playtest/integration NOT RUN.
