# Elyra cycle27 lane B — attack + portraits CANDIDATE (on cycle26-A identity)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle27-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle27_b.py`.

Base = **cycle26-A idle f0 layers, all 8 dirs** (not cycle25): same face,
bob, scarf, dress, skirt panels, boot mass, spine core by construction.
**Shared palette = cycle26-A `palette_cycle21.json` canonical**:
`palette_cycle27.json` is an exact copy of its 128 colours; everything
re-snapped, off-palette **0** (`checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 coil / f2 lunge-slash-R /
f3 lunge-slash-L / f4 cross-at-sternum / f5 recover; 48 composites
512×768 + 256×384, 6 layers body/core/scarf/halo/weapon/effects each)

- **Real front/diagonal lunge:** hip drop (crouch 38px) + shift over the
  striker, bent front leg (striker knee angle ≤146.9° f2 / ≤145.5° f3,
  knee forward of ankle), extended trailing leg (knee ≥170°, toe planted
  heel-raised), foot separation ≥123.5px diagonal / 211px front, torso
  lean + expansion toward facing. Front and diagonal read as lunge, not
  standing slash (see `preview_attack_lunge_8dir_dark.png`,
  before/after vs cycle26-b).
- **Straight short crystal daggers (68px blade):** straight spine + straight
  edge + straight ridge, two facet planes, short straight guard bar,
  collinear crystal pommel. **Grip axis clear:** pommel→fist→tip axis
  deviation **0.0°** all 96 daggers. No teeth, no cluster guard, no curved
  claw/scythe; effects are two thin straight speed streaks only.
- **Legs/boots/skirt match cycle26-A:** A `paint_leg` boot mass (thigh
  boot, gold top band, knee diamond, shin chevrons), A idle skirt panels
  restored as outer drapes at idle length with lag, centre slit open so
  the lunge legs read.
- **Back closed:** wide pointed centre back panel + layered side panels;
  **butt-window skin 0px** in back centre box, all frames.
- **Arms/hands painted, shared with A:** cycle26-A arm anatomy (pale
  tapered upper arm, black glove forearm, gold glove-top/wrist bands),
  glove hand with 4 separated fingers + thumb curled on the grip.
- **Layer separation:** forearms + hands **body only** (hand-in-body
  ≥3,287px/frame; weapon-over-hand **0px** — grip erased under fingers so
  fingers read over the grip in composite); dagger **weapon only**
  (skin-in-weapon **0px**, purple-in-weapon 0); **full scarf** (wrap +
  tail + outline, ≥97% of A idle scarf px) in the **scarf layer**;
  purple outside scarf **0px**, purple ≤9.23% of opaque.
- **Cross at sternum:** f4 blade crossing y **268–289** all dirs.
- Feet sole bottom **736** all 48 frames (A pivot).
- **Recomposite exact master 48/48 + cell 48/48**
  (MC order body>core>scarf>halo>weapon>effects).

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime,
base/halo/composite + halo-canonical H0–H4)

- **Repainted from the A sprite face itself** (idle-s head/scarf crop
  scaled to bust, dress extended, halo redrawn as stage layer): same
  eyes, same chin-length bob, same scarf wrap by construction — not a
  separate graphic face. Expression edits (widened eyes curious/wonder,
  softened lids gentle/human-smile, squeezed hurt, lowered brows
  determined/grief + tear, mouths) over that face; halo stage gaps
  H0→H4 kept. Base+halo recomposite exact, off-palette 0.

## Validator / previews

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle27.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle27.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files,
cell)**; logs beside this README. **GIFs all 8 dirs**
(`preview_attack_<dir>.gif`), sequence sheet 8×6, lunge f2/f3 sheet,
cross sheet, grip zoom, layers (s/n f2), design sheet (26-A idle beside
27-b), before/after 26-b→27-b, portraits.

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Arms/legs are
  A-style painted polygons over a warped A base, not painted keyframes:
  upper arms read pale/simple, thigh skin triangles + horizontal gold
  boot-top band are graphic, skirt panels are restored A pixels (stiff),
  back panels are flat pointed layers, scarf tail drapes over the striker
  thigh on some frames.
- Portraits: same sprite face/bob/scarf is real, but the upscale is soft
  and expression edits are small/graphic at full size; not a painted
  dialogue portrait.
- In-engine playback/integration, device, independent code QC: **NOT
  RUN** (validator + checks are maker-run).
