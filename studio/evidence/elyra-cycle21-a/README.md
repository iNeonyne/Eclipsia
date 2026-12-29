# Elyra cycle21 lane A — MC-ready candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-28. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in this
folder; no git/game/workflows edits by this lane.
Source: cycle20 idle f0 per direction. Rebuild:
`python3 build_elyra_cycle21_a.py` then `python3 previews_checks_cycle21_a.py`.
Pixel Snapper NOT used. Normal 128 palette (`palette_cycle21.json`, cycle20
palette unchanged), blue allowed.

## Deliverable
160 composites (idle 8×4, walk 8×8, hurt 8×4, **death 8×4 new**), each
**512×768 master + 256×384 cell**, plus true layers
**body / scarf / halo / core** per frame at both sizes
(1,280 layer files; 1,631 PNGs incl. previews; `manifest.json` hashes).
Composite order body→scarf→core→halo reconstructs the composite
**exactly, master and cell, 160/160 each** (cell composite built from cell
layers). Identity: short white bob, crimson eyes, purple scarf + inside
lining only (purple ≤11.3% <15%), black dress minimal gold, gloves, thigh
boots, no ear units, no chest core, no floating crystals, blue spine core
back only (hurt blue seam dashes ≤58px front/side, under validator limit).

## Cycle20 FAILs fixed (measured, `checks.json`)
- **Halo**: black interior disc removed (interior dark-disc px max 1);
  one consistent thin gold ring rx56/ry20 master, 1 component,
  1,469–1,499px in idle/walk/hurt all dirs/frames; interior transparent.
- **Diagonal squash**: torso width (y240–360) diagonals = 225 master =
  cardinal mean, **0.0% deviation** (criterion ±10%); head width
  (y60–170) = 134 master **all 8 dirs, 0.0%** (criterion ≤3%).
- **Dark merge**: near-black lift + silhouette rim on owner layer;
  silhouette-edge pixels with lum<40: **0%** (was 30–45%); edge median
  lum 114. Readable on dark/light/checker/town-mock previews.
- **Layers false**: scarf layer = all purple (not fragment); core =
  spine orbs only, bbox height ≤121px idle/walk (not full-height),
  front/side core 0 except hurt seam; halo 1 component; body purple 0px,
  body blue-core 0px; scarf/halo/core pairwise overlap 0px; body∩scarf
  overlap ≤13% idle / ≤26% walk / ≤39% death (warp edge + minimal
  connectivity bridge; was 66–84% underpaint ghost). No daggers in these
  states, none in body.
- **Idle duplicate/squash**: breathing cycle (chest widen, head rise
  ~6px, scarf lag, halo float), 4/4 unique hashes every dir, adjacent
  diff ratio ≤1.10 incl. loop closure.
- **Walk glide**: stride leg scissor along facing + foot lift (planted
  foot at feet line), arm swing opposite, hip sway, bob, scarf lag.
  Foot separation max ≥49.6px every dir (criterion ≥16); foot-sep
  range 17.6–54.1px except e/w 10.4/7.7px by half-centroid measure
  (side boots overlap; stride visible in sequence/GIF).
- **Hurt sticker/wrong side/no acting**: chassis reveal on
  **character-left** (screen-right front, screen-left back, visible arm
  side), integrated torso seam + steel panel clipped to silhouette +
  forearm tear/gold joint + thin blue seam dashes on core layer;
  detached max 23px (was 15–17k panel). Acting: recoil lean, head
  snap→drop, character-left clutch, step-back; head travel
  31.6–41.2px (criterion joint ≥12).
- **Death missing**: 8-dir ×4 stagger → buckle → kneel-collapse →
  diagonal prone down, halo drops/tilts/dims beside head, scarf pooled.
  Head travel ≥79.8px.
- **Cell feet 367**: cell feet bottom = **368 all 160 frames**;
  master feet bottom 736 all frames. Head-top jitter: idle tops move
  only with breathing bob (≤8px back dirs, smooth f0→f3).

## Validator — PASS all 8 runs (`validator-{master,cell}-*.txt`)
```
sprite_validator.py --tier elyra --master --elyra-final \
  --palette palette_cycle21.json <state>/*/elyra_<state>_*_512x768.png
# idle 32 / walk 64 / hurt 32 / death 32: VERDICT PASS each
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/elyra_<state>_*_256x384.png
# idle 32 / walk 64 / hurt 32 / death 32: VERDICT PASS each
```
WARNs only (52 lines): feet-centre design-target on death f2/f3 +
back diagonals, body-height 729/365 on 2 frames, top padding 2–3px
cell on 2 frames. Own checks `checks.json`: failures [].

## Previews
Per state 8-dir on **dark/light/checker/town-mock**, sequences
(s/e/n dark, s/e town), death all-dirs, layers toggle checker+dark,
halo/hurt zooms checker, before/after diagonal dark, idle/walk GIFs
(s/e/se). Town background is a labelled mock, not in-engine capture.

## Honest limits / NOT RUN
- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Transform-derived, not hand-authored**: all motion is warp/pose-field
  over the cycle20 idle base (itself derived); diagonal widen is a
  horizontal warp (nw head ×1.30, body ×1.36). Hand-authored final
  poses/turnaround still owed; standing hand-final FAIL not claimed fixed.
- Death f2 kneel reads compressed; f3 prone is a rigid rotation, not a
  drawn lying pose. Hurt acting is lean/clutch warp, arms do not fully
  re-pose. Walk side-view boots split by warp, not drawn stride legs.
- Body layer alone shows transparent holes where scarf/core cover it
  (true visible partition, no underpaint); scarf sway can reveal a
  narrow gap at the tail.
- In-engine playback/integration, device, independent QC: NOT RUN.
