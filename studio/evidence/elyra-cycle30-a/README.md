# Elyra cycle30 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle30-a/`); no git/game/workflows
edits by this lane. **Base = cycle29-A idle f0 layers only.** Rebuild:
`python3 build_elyra_cycle30_a.py` then
`python3 previews_checks_cycle30_a.py`. Pixel Snapper NOT used.
Palette `palette_cycle21.json` byte-identical to cycle29-A shared 128
(sha256 `ba8ccfbe…71f00`, in `checks.json`).

## Deliverable
176 composites (idle 8x4, walk 8x8, hurt 8x4, death 8x6), each
512x768 master + 256x384 cell, 6 layers body/core/scarf/halo/weapon/
effects per frame at both sizes (2,533 PNG/GIF incl. previews;
`manifest.json`). MC order body>core>scarf>halo>weapon>effects
recomposites exactly 176/176 master and 176/176 cell. Previews: 8-dir
sheets (dark/light/checker/town/pure black), sequence sheets
(dark+town+black), GIFs every state x direction (32, on black,
variable timing, `timing.json`), layers, turnaround, before/after
cycle29->30, closeups (on black, incl. scarf wrap, walk-back diagonal
arms, hurt-back clutch, prone death).

## Cycle30 fixes (vs cycle29)
- **Scarf cloth bend + taper, true full wrap + tail, scarf layer only**:
  scarf authored fresh every frame (no inherited slab): far band behind
  neck + side returns + main front/back band (front V dip, back arch
  clearing spine core) + diagonal flap over tail root = closed cloth
  ring; tail is a Catmull-Rom spline S-bend with accelerating taper
  (root 33px -> split pointed tip 10px), longitudinal fold stripes and
  diagonal bend creases. Single connected component (largest frac 1.0),
  ghost 0px, purple max 10.9% (<15%). Idle s tail band widths
  y240/320/400/460 = 39/35/31/20px. Death tail bends/droops then
  S-pools in offset ground bands, arc length still = idle tail
  (ratio 1.000, `pose_metrics.json`), taper 34->8. Scarf never covers
  spine-core nodes (cleared over dilated core below y182).
- **Death prone anatomy distinct, no mound**: f4/f5 torso trimmed to a
  spine tube (skirt-panel rectangle cut), pooled gown flattened
  (ry16, rx<=98) and fan narrowed, limbs painted ON TOP of torso with
  a separation groove between legs, head offset +26px with skin neck
  ribbon and separated hair strands, near arm extended forward past
  head, far arm bent grounded by hip, leg A extended low / leg B knee
  raised bent with skin thigh, ankle sep 138.5px, knee sep 84.1px,
  hand sep ~375px (pose, pre-fit). Heights fall monotonically
  (s 609/523/382/289/198/183), grounded y=735.
- **Walk back gait + diagonal arms**: n/ne/nw both arms painted after
  back panels/cover with halo separation, forearm diagonal sweeping
  -30..+30deg opposite phase per arm (exact 108/112 segments), hands
  clear of panels; back hem raised (inner tips y562-584) so diagonal
  shins/boots read, n feet step diagonally out/in with raised swing
  knee. Back centre skin window 0px all frames (n/ne/nw).
- **Idle slower living**: timing [460,300,560,300]ms = 1620ms loop
  (cycle29 960ms), breath rise 9px, weight drift -4/+2/+5/-1px, head
  micro-tilt -3/+1/+4/0, scarf tip bend sway -12/+5/+17/+2px, halo bob.
- **Hurt back clutch readable**: n/ne/nw elbow thrown out, forearm
  diagonal across lower back below spine core (-73..-58deg), glove
  hand gripping opposite ribs past centre at grip peak (f1/f2
  crosses centre), halo separation vs black dress. Front sternum
  clutch kept.
- **Interior black separation**: rim on every state plus interior
  owner-boundary lines (scarf/body, core/body, halo/body) and
  dark/light step edges (dress vs skin/hair/gold) recoloured in the
  owning layer, dress side/centre seams, glove/boot hi edges, arm
  halo outlines on back-walk/hurt-clutch/prone arms. Dark (<35 lum)
  pixel fraction drops vs cycle29 (e.g. walk n f4 0.345->0.305,
  hurt n f1 0.333->0.302, idle s 0.088->0.067); edge luminance on
  black idle s f2 142.3, dark-edge frac 0.006.
- **Timing**: idle [460,300,560,300], walk [180,105,85,135]x2,
  hurt [85,340,210,280], death [240,420,360,270,460,1100]ms;
  GIF readback verified in `checks.json` (centisecond quantisation
  on walk 105->100 etc.).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
**VERDICT PASS all 8 runs** (mc-ready idle 224 / walk 448 / hurt 224 /
death 336; cell 32/64/32/48). Logs `validator-mc-*.txt`,
`validator-cell-*.txt`. Blue front/side 0px, scarf ghost 0px, speckle
<60px components: body/scarf/core/effects 0, halo <=1.

## Honest limits
Segment bands are still warped sprite slices (joint overlaps hidden by
drape/wrap/hair, not hand-painted anatomy); prone torso still reads
slab-like at cell size though head/arms/legs are separated; scarf bend
is stylised/wavy and wrap reads cape-like in some dirs; separation
halo/rim is a graphic edge, strong on black by design and may look
outlined on light backgrounds; walk-back diagonal arm amplitude was
capped so the spine core stays in the validator's upper-central band;
death pose metrics are pre-fit (fit_layers may scale wide frames).
Maker conformance only — independent QC and Neonyne look verdict NOT
RUN. Device/playtest/integration NOT RUN.
