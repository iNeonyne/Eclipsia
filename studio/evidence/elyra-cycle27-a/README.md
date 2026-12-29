# Elyra cycle27 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle27-a/`); no git/game/workflows
edits by this lane. Fix pass on cycle26 artist faults, identity base =
cycle25-A idle f0 layers only. Rebuild:
`python3 build_elyra_cycle27_a.py` then
`python3 previews_checks_cycle27_a.py`. Pixel Snapper NOT used.
Palette: `palette_cycle21.json` byte-identical to cycle21-a canonical
shared 128 (sha256 in `checks.json`).

## Deliverable
176 composites (idle 8×4, walk 8×8, hurt 8×4, **death 8×6**), each
**512×768 master + 256×384 cell**, plus **6 layers
body/core/scarf/halo/weapon/effects** per frame at both sizes
(2,525 PNG/GIF incl. previews; `manifest.json`). MC order
**body>core>scarf>halo>weapon>effects** recomposites **exactly
176/176 master and 176/176 cell** (`checks.json`). Previews: 8-dir sheets
(dark/light/checker/town), full sequence sheets all 8 dirs × all frames
(dark+town), GIFs for every state × every direction (32; death GIFs
6 frames), layers, turnaround e/w, before/after cycle26→27, closeups
(arms/hands, walk lift, hurt impact/return, back panels+core, pooled
death e/w).

## Cycle27 fixes (vs cycle26)
- **Arms/hands one shared painted system** (`paint_arm`/`paint_hand`)
  in **all states incl. idle** (cycle26 idle kept base arms): deltoid
  cap → bicep bulge → **elbow knob + crease** → glove **cuff flare** →
  tapered forearm → **narrow wrist + crease** → thenar/hypothenar palm,
  knuckle row, **4 separated two-segment fingers** (joint creases, rim
  light, gold fingertip trim) + **opposed thumb**. Highlight/core-shadow/
  rim strips + paint strokes; segment lengths ~108 upper / ~112
  forearm+palm. Back elbows out with hands clear of panels; e/w far arm
  peeks behind torso. Detached body fragments dropped (MC4).
- **Back rebuilt, no centre slab**: layered outer side panels (tips
  y~664) + inner back panels (asymmetric tips y592/618) overlapping,
  centre V gap over recessed folded under-skirt (butt-window skin
  **0px** all back states), plum lining inner edges, gold hems, fold
  shading; scapula/corset-lacing detail around spine. **Core
  consistent**: same 3 spine segments (idle n/ne/nw bbox y177–243) in
  every state, rides chest segment, scarf tail clear of it; in prone
  death further spine segments show toward waist along the spine line.
- **Walk front/back leg lift + weight shift**: sway 13px (span 26px)
  over stance leg + shoulder counter-tilt + pelvic tilt (swing hip
  drops); swing leg **foot lift to 64px** (per-frame lift in
  `checks.json`), knee raised/out, pointed toe-down boot, crosses toward
  centre; stance planted, anchor y=735 all frames. Gown panels at idle
  length (walk tip min y640) with fabric lag, hole-filled extraction
  (no shredded panel fringe).
- **Hurt impact → settle → recover → return** (4f): recoil strength
  38/26/14/4 (head dx s −18.9/−12.9/−7.0/−2.0, e −54.0→−5.7), impact
  head snap-back + clutch hand flying in (y300, fingers open), settle
  clutch grips sternum (y252, curled) + knees buckle, recover loosens,
  return hand lowers (y316), wince eases and **eyes reopen**. Back-dir
  clutch offset clear of core.
- **Death 6 frames, directional fall**: stagger → kneel → hip-drop →
  elbow-collapse → prone-settle → pooled-final. Head lands toward
  facing side (s/se/e/ne viewer-right, n/nw/w/sw viewer-left); heights
  fall monotonically every dir (s 606/515/383/262/209/199), grounded
  y=735. **Halo ends beside head on ground** (f5 centre y720, head
  distance ~73px pose metric), **pooled cloth** (gown fold pool under
  limbs + scarf fold mounds, pool rx 0→188 across frames), **separated
  limbs** (f5 ankle separation 136px, near knee bent 67° vs far leg
  extended 180°, hand separation 358px, near arm extended past head,
  far arm bent at waist).
- **Full scarf in scarf layer**: complete connected wrap + full-length
  tail every dir/state (idle scarf 13,741–16,113px, tip y625–657; no
  truncation, occluded fragments removed, tail paths clear of arms and
  core); death tail re-drapes under gravity from neck into pooled
  folds, all in scarf layer (non-purple ghost 0px).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
**VERDICT PASS all 8 runs** (mc-ready master idle 224 / walk 448 /
hurt 224 / death 336 files; cell idle 32 / walk 64 / hurt 32 / death 48).
Logs `validator-mc-*.txt`, `validator-cell-*.txt`.
Purple ≤12.7% (<15%), blue front/side 0px, speckle <60px components 0
every layer, scarf-layer ghost 0px.

## Honest limits
Scarf tail is still a fairly straight ribbon (full-length and layered
correctly, but stiff); death pooled cloth reads as layered fold mounds
rather than soft fabric, and prone limbs are dark against the pool;
painted arms are smoother/more graphic than the painted torso; back
corset lacing is bold; front/back walk lift reads mainly in the boot/
knee (gown panels occlude thigh); collapse is segment recomposition of
the idle sprite with painted limbs (f5 scale 0.86). Maker conformance
only — independent QC and Neonyne look verdict NOT RUN.
Device/playtest/integration NOT RUN.
