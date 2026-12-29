# Elyra cycle24 lane B — attack re-keyframe + portraits CANDIDATE (fix of cycle23-b)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle24-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle24_b.py` (~80s).

Base = **cycle23-a sprite layers** (idle f0). **Shared palette =
cycle23-a `palette_cycle21.json` canonical**: `palette_cycle24.json` is an
exact copy of its 128 colours; attack, layers, weapon, effects and
portraits re-snapped. Off-palette pixels: **0** (`checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 coil / f2 step-slash-R /
f3 step-through-slash-L / f4 cross-at-sternum / f5 recover; 48 composites
512×768 + 256×384)

- **Real lunge step-through (authored legs, not warp-only):** old leg mass
  erased, two authored legs per frame (skin thigh → black thigh boot, gold
  band + diamond, foot wedge). f1 coil (feet narrow, weight back) → f2
  striker leg steps forward (+96px step, front knee bent, trailing heel
  raised) → f3 other leg **steps through past** (+96px opposite side;
  s front-foot x 322 → 190) → f4 wide plant (134px separation) → f5
  recover. Torso lean/twist on top: head-vs-hip lunge offset **54.4px**
  (e f2), shoulder twist dy up to **33.1px**. **Feet anchor: bottom
  729–735** all 48 (planted foot 736 target, trailing heel raised).
- **Larger crystal daggers:** blade **118px** (cycle23-b: 80px short
  dagger), half-width ≤15.5px, faceted crystal planes + facet cuts/shard
  notches + white ridge, wider gold guard, wrapped grip, pommel.
  **Both daggers fully visible in e/w** (far dagger no longer occluded;
  min per-dagger pixels e/w **3,311**), also both in diagonals.
- **Chest/shoulder line visible:** painted collarbone + gold neckline V +
  bust shading + sternum line (front/diag), shoulder-blade lines (back),
  chest profile line (e/w) — not hidden by scarf/arms.
- **Slash arc crosses sternum:** f2/f3 striker fist at sternum height,
  blade cuts across chest; effects crescent runs blade → sternum →
  opposite shoulder (front sternum-box arc px min **863**), across chest
  profile in e/w. Arc-to-blade distance **0.0px**, 16 arc frames.
  Cross finisher f4 kept at sternum: crossing y **249.5–312.0** all dirs,
  crotch-box weapon px **0**.
- **Painted arms/hands:** wider tapered anatomy polygons (deltoid →
  biceps → pointed elbow → glove forearm bulge → narrow wrist), 3-tone
  planes, seam/gold cuff/diamond; palm + **4 curled tapered fingers +
  thumb over grip** in effects (finger-over-grip ≥**1,123px/frame**),
  detached weapon **0**, arm-to-torso gap **0.0px** max.
- **Clean 6 layers** body/core/scarf/halo/weapon/effects per frame at both
  sizes (purple only in scarf: outside-scarf purple **0px**, purple
  ≤12.95% <15%). **Recomposite exact: master 48/48 and cell 48/48.**
  6px transparent MC padding enforced on every layer.

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime)

- **Repainted at sprite proportions:** bob hair ending at jaw (hair width
  276px, tips ~y500) instead of cycle23-b helmet mass; **adult face**
  (forehead y238 → chin y480, narrow jaw, defined chin), small almond
  eyes with **solid crimson iris** (`#cd1e2c`, no ring) + dark crescent +
  pupil + highlight, nose, cheek/jaw planes, per-expression brows/mouths,
  grief tear.
- **Same scarf as sprite:** two folded purple wraps + knot + long tail
  over dress, multi-tone folds; **halo stages H0→H4** kept (canonical
  stage sheets in `portraits/halo-canonical/`), transparent halo interior
  (0 opaque px), no gold choker, purple above scarf 0px.
  Base + halo layers recomposite exact at master and runtime.

## Validator / previews

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle24.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle24.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```

**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files, cell)**;
WARNs only. Own checks `checks.json`: failures [].

**Attack GIFs all 8 dirs:** `preview_attack_<dir>.gif` (6 frames, cell).
**Sequence sheet all 8 dirs × 6 frames:** `preview_attack_sequence_dark.png`.
Plus `preview_attack_8dir_dark.png`, `preview_attack_cross_8dir_dark.png`,
`preview_grip_zoom_dark.png`, `preview_layers_dark.png`,
`preview_portraits_dark.png`, `preview_design_sheet_dark.png`,
`preview_before_after_dark.png` (23-b → 24-b).

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Legs/arms/daggers
  are explicit anatomy polygons over a warped cycle23-a base, not painted
  keyframes: front thighs read pale/wide, diagonal slash torso warp shows
  banding (se/ne f2), glove forearm can read as a black bar at grip zoom,
  side-dir cross X is small in profile, skirt panels still warp-posed.
- Portraits: bob proportions + adult face + solid iris are real, but hair
  fringe/side locks still read graphic/sawtooth at full size and scarf
  folds are stylised bands, not painted cloth.
- In-engine playback/integration, device, independent code QC: **NOT RUN**
  (validator + checks are maker-run).
