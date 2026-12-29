# Elyra cycle26 lane A — candidate (idle/walk/hurt/death 8-dir)

Date: 2026-12-29. Status: **candidate only — Neonyne look/identity verdict
NOT RUN, not integrated, strictly-final art still 0.** Evidence only in
this folder (`studio/evidence/elyra-cycle26-a/`); no git/game/workflows
edits by this lane. Painting pass on **cycle25-A idle identity base only**
(idle f0 layers); walk/hurt/death repainted from it. Rebuild:
`python3 build_elyra_cycle26_a.py` then
`python3 previews_checks_cycle26_a.py`. Pixel Snapper NOT used.
Palette: `palette_cycle21.json` byte-identical to cycle21-a canonical
shared 128 (sha256 in `checks.json`).

## Deliverable
160 composites (idle 8×4, walk 8×8, hurt 8×4, death 8×4), each
**512×768 master + 256×384 cell**, plus **6 layers
body/core/scarf/halo/weapon/effects** per frame at both sizes
(2,301 PNG/GIF incl. previews; `manifest.json`). MC order
**body>core>scarf>halo>weapon>effects** recomposites **exactly
160/160 master and 160/160 cell** (`checks.json`). Previews: 8-dir sheets
(dark/light/checker/town), full sequence sheets all 8 dirs × all frames
(dark+town), GIFs for every state × every direction (32), layers,
turnaround e/w, before/after cycle25→26, closeups (arms/gown/back/hurt
face/death).

## Cycle26 painting pass (vs cycle25)
- **Arms/hands repainted painted anatomy**: pale cream tapered upper arm
  (deltoid/bicep/elbow, highlight+shadow strips — not tan), **black glove
  forearm** with gold trim bands at glove-top and wrist, **real fingers**
  (4 separated two-segment fingers + thumb, gold fingertip/knuckle trim,
  curled for clutch/crumple, spread for trailing). Segment lengths match
  idle: upper ~108px, forearm+palm ~112px, fingers ~26–31px.
  **No tan planks, no gold circles.**
- **Gown/skirt panels restored to idle length in walk/hurt**: idle panels
  extracted and re-pasted over repainted legs with fabric lag (panel tip
  min over frames walk y≥668, hurt y≥674; cycle25 truncated at ~y500).
  Thigh-high boots (boot top raised) so no long bare thigh blocks.
- **Back closed**: butt-window skin **0px** in back centre box
  (idle/walk/hurt n/ne/nw, `checks.json`), trapezoid replaced by pointed
  layered back panels (centre point y~552, side points y~650, fold lines,
  purple lining, gold trim).
- **Death jointed collapse**: 3-segment spine fold (hip/chest/head angles
  diverge, e.g. f3 −62/−82/−102°), **knee fold** (f1 kneel shin folded
  back 84.5°, f2 tucked 51.5°, f3 near knee bent 79.9° vs far leg
  extended 179.1°), **arm crumple** (elbow f2 98.6°, f3 78.6°, curled
  fingers), **legs distinct** (f3 ankle separation 106px, dark far /
  near, separate boots). Heights fall monotonically every dir, grounded
  y=735, halo clear of neck, waist join sash-covered.
- **Hurt recoil**: head thrown+tilted (dx f1 s −16.9 / e −48.3px),
  shoulders (clutch raised, trailing dropped), **face wince**
  (squeezed eyes, slanted brows, grimace; back dirs faceless),
  **clutch glove hand** with curled fingers on sternum y=252
  (f3 ease 278), trailing arm open-fingered. Halo interior kept
  transparent; arms torso-connected (no detached components).
- **Idle e/w**: far leg offset behind near leg (darker boot visible
  behind), **scarf tail shorter** (e/w max y 652→576, tapered tip).

## Validator
```
sprite_validator.py --tier elyra --mc-ready --palette palette_cycle21.json \
  <state>/*/*_512x768.png <state>/*/layers/*_512x768.png
sprite_validator.py --tier elyra --palette palette_cycle21.json \
  <state>/*/*_256x384.png
```
**VERDICT PASS all 8 runs** (mc-ready master idle 224 / walk 448 /
hurt 224 / death 224 files; cell idle 32 / walk 64 / hurt 32 / death 32).
Logs `validator-mc-*.txt`, `validator-cell-*.txt`.
Purple ≤9.6% (<15%), blue front/side 0px, speckle <60px components 0
every layer, scarf-layer ghost 0px.

## Honest limits
Painted arms are still smoother/more graphic than the painted torso
(upper arm reads pale and simple at extremes); back centre panel is a
flat pointed triangle with fold lines, not textured cloth; wince face is
stylised line work; profile clutch forearm is foreshortened
(e/w 115/67px segments); death prone legs are dark and partly merge
with pooled gown, collapse is segment recomposition of the idle sprite
with painted limbs (f2 scale 0.92, f3 0.86); front/back walk stride
reads mainly as lift + sway + arm swing. Maker conformance only —
independent QC and Neonyne look verdict NOT RUN. Device/playtest/
integration NOT RUN.
