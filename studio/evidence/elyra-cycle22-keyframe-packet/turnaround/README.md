# Elyra cycle22 keyframe packet lane B — turnaround n/e/w (2026-12-28)

Approval turnaround keyframes: **north (back), east, west** idle f0.
Candidate only, NOT final, NOT integrated. **Neonyne look/identity verdict: NOT RUN.**
Pixel Snapper NOT used. No git/game/workflows edits; other cycle22 dirs untouched.

- Sources: `studio/evidence/elyra-cycle21-a/idle/{n,e,w}` f0 layers;
  style reference `studio/evidence/elyra-keyframe-south/` (south shown in
  turnaround previews for comparison only, not rebuilt here).
- Rebuild: `python3 build_turnaround.py` (measurements in `checks.json`).
- Masters `elyra_idle_{n,e,w}_f0_512x768.png` + cells `..._256x384.png`;
  true layers in `layers/` (body/scarf/halo/core/weapon/effects, both sizes;
  weapon+effects empty, core empty e/w). Composite order
  body→core→scarf→halo→weapon→effects recomposites **exactly, master and cell**.
- Feet bottom **736 master / 368 cell** all dirs. Shared palette
  `palette_turnaround.json` = 128 colours (weighted median-cut over south+n/e/w,
  exact reserved core blues/halo golds/rim tones); union colours used = 92.

## Defects found in sources and fixed (measured)
1. **Halo**: cycle21 ring 123×45, 1,476px, top y46 (n) / y27 (e,w), thick,
   low over hair → south-style thin ring rx58/ry16, 121×33, **1,048px, top y18
   all dirs, 1 component, interior dark px 0** (transparent interior).
2. **North spine core**: 1 touching component, fragmented gold dashes →
   **8 separated blue orbs** (master sizes 134–143px, cell 33–40px, 8 blue
   components both sizes), gold side rails+caps, centres y188→298
   upper-back→waist per D25, **back only** (e/w blue px 0). Old gold frame
   residue in body repainted (454px).
3. **Scarf/body layers**: scarf wrap severed head in body partition
   (detached ~9.7–10.2k px, validator FAIL) → minimal dark underpaint bridges
   through scarf/core-covered pixels only (n 1,084px, e/w 475px; composite
   unchanged); body detached max now 45–48px. Body purple leak 0px;
   purple = scarf+lining only, 11.8% (e/w) / 13.8% (n) < 15%.
4. **Dark separation**: blue-grey sticker rim (122,126,153)/(86,98,120),
   edge median lum 114–133 → south outline tones (98,92,104)/(72,70,84),
   edge median lum **98 all dirs = south**, edge lum<40 ≤0.19% master.
5. **Head-top alignment**: body top 59/41/41 → **52 all dirs** (south 48),
   mild vertical NN rescale anchored at feet 736.

Locks kept: white bob, thin gold halo transparent interior, purple scarf +
inside lining only, black dress minimal gold, gloves, thigh boots,
no ear units / chest core / floating crystals.

## Validator — PASS
```
sprite_validator.py --tier elyra --master --no-directions --mc-ready \
  --palette palette_turnaround.json elyra_idle_{n,e,w}_f0_512x768.png layers/*_512x768.png
# VERDICT PASS (21 files, mc-ready), no WARNs   [validator-master.txt]
sprite_validator.py --tier elyra --no-directions \
  --palette palette_turnaround.json elyra_idle_{n,e,w}_f0_256x384.png
# VERDICT PASS (3 files), no WARNs              [validator-cell.txt]
```
(--mc-ready implies --elyra-final master geometry, so the cell set is validated
with the plain elyra tier + palette, as in cycle21.)

## Previews
`preview_turnaround_{dark,light,checker}.png` (s-ref/e/n/w),
`preview_new_{dark,light}.png`, `preview_spine_zoom_{dark,checker}.png`,
`preview_halo_n_zoom_dark.png`, `preview_layers_n_dark.png`,
`preview_cell_dark.png`.

## Honest limits / NOT RUN
- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- Derived from cycle21-a transforms, not hand-authored; north scarf tail and
  side-profile proportions inherited. Spine orbs/rails and halo are clean
  vector-style redraws — frame rectangularity is a look call for the verdict.
- Cell edge lum<40 2.0–7.3% (NN downscale sampling; master ≤0.19%).
- In-engine playback/integration, device, independent QC: NOT RUN.
