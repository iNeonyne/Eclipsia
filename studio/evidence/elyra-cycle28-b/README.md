# Elyra cycle28 lane B — attack + portraits CANDIDATE (rebased on cycle27-A idle)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle28-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle28_b.py`.

Base = **cycle27-A idle f0 layers, all 8 dirs**: same scarf, gloves, skirt,
back and face by construction. **Shared palette = cycle27-A
`palette_cycle21.json` canonical 128 colours (colours byte-equal)**;
everything re-snapped, off-palette **0** (`checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 coil / f2 lunge-slash-R /
f3 lunge-slash-L / f4 cross-at-sternum / f5 recover; 48 composites
512×768 + 256×384, 6 layers body/core/scarf/halo/weapon/effects each)

- **Centre trapezoid / blue rod / open slit REMOVED:** no flat waist cut
  (curved hem erase), closed layered skirt over both thighs — front/diag
  curved apron panel + overlapping side panels (plum lining, gold hem,
  fold shading, lag swing), back = cycle27-A layered side/inner panels
  over dark under-skirt, side = wrap panels. Centre-slit skin **0px**,
  butt-window skin **0px** all frames. Leg shin highlight offset along
  the leg perpendicular and clipped to the leg silhouette — no detached
  blue rod.
- **Arms/hands repainted:** cycle27-A `paint_arm` anatomy (deltoid cap,
  bicep bulge, elbow knob+crease, glove cuff flare, tapered forearm,
  narrow wrist, paint strokes) ending in a **fist wrapped over the grip**
  (4 finger bands across the handle with joint creases/knuckles/gold
  fingertip trim + opposed thumb, body layer only; weapon grip erased
  under fingers, weapon-over-hand **0px**, skin-in-weapon **0px**).
- **Daggers larger crystal:** **118px blade** (was 68), 27px base,
  multi-facet planes (spine/centre/edge/inner-shard/tip), **branching
  cracks with pale-white glow** (effects layer, every frame; glow colour
  kept out of blue-core cyan so front/side stays core-free), crystal
  guard bar, faceted pommel, grip/pommel/blade axis deviation **0.0°**.
  **Cross at sternum:** f4 crossing y **256–291** all dirs.
- **Full scarf in scarf layer:** cycle27-A wrap+tail warped per frame
  (13,401–16,054px, ≥96.5% of idle), purple outside scarf **0px**,
  purple ≤9.76% of opaque. Spine core back-only as in cycle27-A.
- **Recomposite exact master 48/48 + cell 48/48**
  (MC order body>core>scarf>halo>weapon>effects). Feet bottom 736.

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime,
base/halo/composite + halo-canonical H0–H4)

- **Painted bust** from cycle27-A idle-s **body+scarf layers only** (halo
  layer excluded — no baked forehead line): hair strand strokes, scarf
  fold strokes, dress folds, repainted arms (deltoid/upper-arm/glove
  forearm to bust edge), tapered scarf tail.
- **Face erased and repainted per expression** at the measured sprite
  eye anchors: **one eye pair only** (iris px/eye in `checks.json`,
  stray face red ≤2px), **single lid line** per eye, **no teeth grid**
  (hurt = dark gritted mouth, one teeth band), **no forehead line**
  (halo is upper-arc only, hard-clipped above forehead; forehead gold
  in base 19px). Expressions alter the whole face: aperture, iris
  size/position, brow angle/height/asymmetry, nose, mouth, cheek
  planes/blush, tears, tilt (cold/curious/gentle/hurt/determined/
  wonder/grief/human-smile). Base+halo recomposite exact, off-palette 0.

## Validator / previews

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files, cell)**; logs beside this README. **GIFs all 8 dirs**
(`preview_attack_<dir>.gif`), sequence sheet 8×6, lunge f2/f3 sheet,
cross sheet, grip zoom, layers (s/n f2), design sheet (cycle27-A idle
beside attack), before/after cycle27-b→28-b, portraits.

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Arms/legs/skirt
  are painted polygons over the warped cycle27-A base; apron skirt is
  stiff, scarf tail still drapes over the striker thigh on some frames,
  portrait face is a repainted graphic face (fringe/shoulders simple),
  not a painted dialogue portrait.
- In-engine playback/integration, device, independent code QC: **NOT
  RUN** (validator + checks are maker-run).
