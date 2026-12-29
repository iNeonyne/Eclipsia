# Elyra cycle23 lane B — attack + portraits CANDIDATE (fix of cycle22-b)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, nothing integrated/final, strictly-final art still 0.** Evidence
only in this folder (`studio/evidence/elyra-cycle23-b/`); no git/game/
workflows edits. Pixel Snapper **not used**.
Rebuild: `python3 build_cycle23_b.py` (full run, ~80s).

Base = **cycle22-a sprite layers** (idle f0 all frames; walk base dropped —
it skirt-blobbed under the lunge warp). **Shared palette =
elyra-cycle22-a canonical**: `palette_cycle23.json` is an exact copy of its
128 colours; attack, layers, weapon, effects and portraits re-snapped.
Off-palette pixels: **0** (measured, `checks.json` failures []).

## Attack 8-dir (`attack/<dir>/`, f0 ready / f1 windup / f2 slash-R /
f3 slash-L / f4 cross-at-chest / f5 recover; 48 composites 512×768 + 256×384)

- **Hand-authored arm anatomy (explicit tapered polygons, not capsules):**
  deltoid cap → biceps bulge → narrow above a **pointed elbow** with inner
  crease → black **glove forearm** (top flare, muscle bulge, narrow wrist,
  seam, gold cuff trim + forearm diamond) → hand. Far arm shaded darker.
  Arms rooted inside torso/scarf: arm-to-torso gap **0.0px max** all 48.
- **Glove fingers over grip:** palm heel behind grip + **4 curled tapered
  fingers** (index→pinky lengths differ, 2 segment creases each, knuckle
  highlight, grip gaps between) + diagonal thumb, all in the **effects**
  layer over the weapon layer. Finger-over-grip pixels **≥940/frame**;
  detached weapon pixels **0**. Grip zoom: `preview_grip_zoom_dark.png`
  (NEAREST upscale, 6 crops incl. cross + side slash).
- **Short daggers:** blade **80px** narrow leaf (cycle22-b: 132px broad
  cleaver), half-width ≤10.5px, slim swept guard, wrapped grip, small
  pommel. Slash arc is now a thin crescent + speed lines attached along
  the blade (arc-to-blade distance **0.0px**, 16 arc frames), not the
  cycle22 solid feather wedge.
- **Torso + legs twist/lunge:** stronger displacement warp — shoulder dy
  twist up to **28.2px**, hip counter-rotation, head-vs-hip lunge offset
  **43.3px** (e f2), crouch, leg scissor/stance spread with back heel
  raised and front knee bend (feet bottom 718–736, planted front foot),
  scarf lag, halo float. Slash striker blade cuts horizontally across,
  off-hand pulled back.
- **Cross at chest (f4):** fists at sternum height, elbows out/down,
  forearms up-in, short blades crossing at y **250.7–310.8** master in
  all 8 dirs (side dirs: sagittal X in front of chest); weapon pixels in
  front crotch box = **0**. No waist/crotch X.
- **Clean 6 layers** body/core/scarf/halo/weapon/effects per frame at both
  sizes (arms in body, fingers+arc in effects, daggers only in weapon,
  purple only in scarf: outside-scarf purple **0px**, purple ≤12.52% <15%,
  blue spine core back-only). **Recomposite exact: master 48/48 and
  cell 48/48** (cell composite built from cell layers).

## Portraits (`portraits/`, 8 expressions 512×720 + 256×360 runtime)

- **Adult face repaint:** longer narrower face, defined jaw/chin, smaller
  almond eyes (winged lash, crease, under-eye shadow), nose, cheek/jaw
  shading planes. **Ring iris removed:** solid crimson iris
  (`#cd1e2c`, 492–516px/expression) + dark bottom crescent + pupil +
  highlight, no concentric rings.
- **Hairline fixed:** black part blob covered (hairline dark-blob pixels
  **0** in the measured box), asymmetric strand locks sweep over the
  forehead, layered side locks frame the face to the shoulders.
- **Mouths fixed:** per-expression lips (flat / small-o / smile / grimace
  teeth / firm / parted / downturned / lip+teeth grin), mouth dark-blob
  pixels **0**; brows angled per expression, grief tear.
- **Painted scarf:** two curved folded wraps (multi-tone purple ramp,
  diagonal fold shading + highlights), knot, long tail over dress
  shoulders; halo golds + H0→H4 stage gaps kept (halo px 5,359 → 708),
  transparent halo interior, no gold choker (0px), purple above scarf 0px.
  Base + halo layers recomposite exact at master and runtime.

## Validator

```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle23.json \
  attack/*/elyra_attack_*_512x768.png attack/*/layers/elyra_attack_*_512x768.png
# validator-mc-ready-attack.txt (336 files)
sprite_validator.py --tier elyra --palette palette_cycle23.json \
  attack/*/elyra_attack_*_256x384.png
# validator-cell-attack.txt (48 files)
```
**VERDICT PASS (336 files, mc-ready)** and **VERDICT PASS (48 files, cell)**;
WARNs only (feet-bottom on lunge frames). Own checks `checks.json`: failures [].

## Previews

`preview_attack_8dir_dark.png`, `preview_attack_cross_8dir_dark.png`,
`preview_attack_sequence_dark.png` (s/e/n), `preview_grip_zoom_dark.png`,
`preview_layers_dark.png`, `preview_portraits_dark.png`,
`preview_design_sheet_dark.png`, `preview_before_after_dark.png` (22-b → 23-b).

## Honest limits / FAIL / NOT RUN

- **Look/identity verdict NOT RUN** (Neonyne); candidate only.
- **Hand-authored final quality: FAIL / not claimed.** Arms/hands/daggers
  are explicit anatomy polygons drawn in code over a warped cycle22-a
  base, not painted keyframes: upper arms still read plank-like at grip
  zoom, glove forearm can read as a black bar in horizontal slash,
  diagonal slash torso warp shows banding (se f2), side-dir cross X is
  small in profile, legs are warp-posed (no authored leg keyframes).
- Portraits: face is flatter/more graphic than a painted portrait, hair
  locks/fringe still read blocky/sawtooth at full size, scarf folds are
  stylised bands. Adult proportions + solid iris + mouth/hairline fixes
  are real, final painted quality is not claimed.
- In-engine playback/integration, device, independent code QC: **NOT RUN**
  (validator + checks are maker-run).
