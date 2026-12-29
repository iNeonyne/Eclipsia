# Elyra cycle29 lane B — attack + portraits CANDIDATE (rebased on cycle28-A)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle29-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle29_b.py`.

Base = **cycle28-A idle f0 layers only, all 8 dirs**: short scarf, short
dress, smooth arms, exact outfit by construction (no cycle27/28-B outfit
parts). **Shared palette byte-identical to cycle28-A**
`palette_cycle21.json` (sha256
`ba8ccfbe6ce4106cb67800997ea6adff19b249475865fa56d340237e06471f00`),
off-palette **0** (`checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 coil / f2 lunge-slash-R /
f3 lunge-slash-L / f4 cross-at-sternum / f5 recover; 48 composites
512×768 + 256×384, 6 layers body/core/scarf/halo/weapon/effects each)

- **Exact short outfit:** no apron/long skirt — front/diag dress hem point
  between exposed thighs (thigh skin ≥2,586px front frames), back panel
  covers butt to mid-thigh (butt-window skin **0px**), outer side panels
  lag with the swing. Short scarf tail max y **538** (idle 504–514;
  cycle28-B reached ~660), purple ≤7.02%, purple outside scarf 0px.
- **Torso rotation:** upper body rotates about the hip pivot
  0° → coil **−10°** (yaw foreshorten −5.5%) → slash-R **+14°** →
  slash-L **−14°** → cross +6° → recover 0°; s-dir shoulder-line dy
  0/−10/+13.9/−13.9/+6/0px, head/halo/scarf follow, scarf trails lag.
- **Grounded lunge:** hip drop (crouch 38), bent striker leg flat sole +
  extended trailing leg toe, **both soles y=736** every slash frame,
  contact shadow under soles, feet bottom 736 all 48 frames.
- **Clear slash arcs:** tapered crescent trail in effects behind the
  blade-tip path on f2/f3 (≥506px after masking), gap from blade
  (weapon-dilation mask), clear of head and halo interior; crack glow
  on both 118px crystal daggers, axis deviation 0.0°, cross f4
  y 256–291 at sternum.
- **Wrapped grips + smooth arms:** cycle28-A ribbon arm system (one
  tapered silhouette, soft deltoid, elbow crease only — no ball joints);
  4 ribbon fingers curl across the grip with separation creases + opposed
  thumb locking over finger bases (body layer; weapon-over-hand 0px,
  skin-in-weapon 0px, no gold fingertip dots).
- **Recomposite exact master 48/48 + cell 48/48**
  (MC order body>core>scarf>halo>weapon>effects).
- **Non-uniform timing:** GIF durations **240/320/90/90/280/200 ms**
  (hold coil, fast double slash, hold cross), verified by GIF readback
  all 8 dirs (`checks.json timing_ms`).

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime,
base/halo/composite + halo-canonical H0–H4)

- **Sprite face/hair/arms exact:** cycle28-A idle-s body+scarf crop
  (148,4,364,308) scaled only — no repainted doll face, no ball
  shoulders, no helmet fringe. Expression edits (eyelid closure over the
  sprite iris, brow stroke, small mouth, blush/tear) are confined to the
  face box; **hair/arms/scarf/dress pixel-identical to the unedited
  sprite base outside it (0px diff, all 8)**. One iris pair (stray face
  red 0px), no teeth grid. Halo = sprite halo layer, same crop, damage
  stages H0–H4 by erased arc sectors.
  Expressions: cold/curious/gentle/hurt/determined/wonder/grief/
  human-smile. Base+halo recomposite exact, off-palette 0.

## Validator / previews

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files,
cell)**; logs beside this README. **GIFs all 8 dirs**
(`preview_attack_<dir>.gif`, non-uniform timing), sequence sheet 8×6
with per-frame ms, lunge f2/f3 sheet, cross sheet, grip zoom, layers
(s/n f2), timing strip, design sheet (cycle28-A idle beside attack),
before/after cycle28-b→29-b, portraits + portraits before/after.

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Torso rotation is
  a displacement warp (hair/dress shear slightly at slash extremes, e.g.
  se f2 fringe); slash-arc fragments behind the head can read horn-like
  in stills (clearer in motion); grip fingers are dark-on-dark at cell
  size; portrait expressions are subtle edits on the sprite face, not a
  painted dialogue portrait; scarf tail slab is the exact sprite shape.
- In-engine playback/integration, device, independent code QC: **NOT
  RUN** (validator + checks are maker-run).
