# Elyra final cycle16 lane B — registration + semantic layers fix (CANDIDATE)

Date: 2026-12-28. Status: **candidate, maker conformance only — Neonyne
look/identity verdict owed.** Nothing integrated, no git add/commit/push,
`workflows/` untouched, no assets pushed.
Rebuild: `python3 build_elyra_cycle16.py` (reads cycle15 layers from
`../../elyra-final-cycle15/layers/`, writes only this folder, ~40s).

## What was wrong in cycle15 (this lane's fix list)
- Registration: body height 738/732/730px vs 600–728 spec, bbox bottom
  754/749/749 vs feet line 736, feet centroid x 242.5/241.3/236.5 vs
  centre 256 (validator PASS but with WARNs on every view).
- Layers were a disjoint partition: `scarf-skirt` combined, no
  underpainting — any sway/damage state revealed transparent holes
  (H4 showed speckle holes in the hair + a stray white dot).
- Halo mask included hair/background pixels; ring pixels were also
  left in the body partition (back lower arc, side arc chunk), so
  H4 still showed a gold arc band/ghost.
- Palette file used a `colours_rgb` key the sprite validator cannot
  read, so `--elyra-final --palette` failed with exit 2.
- Cells carried detached/contrast speckle clusters (side cell had a
  detached 1px alpha component).

## Fixes
### Registration (one common scale, anchor = feet centre)
Common scale 0.975610 for all views (front 738 → 720px, inside
600–728 with 8px sway/bob headroom; relative view heights preserved,
not independently stretched). Premultiplied bilinear resample about
the anchor, binary alpha, palette-snapped, integer shift correction.

| view | height | bbox (exclusive) | feet bottom | feetCx (bottom 64px) |
|---|---|---|---|---|
| front | 720 | [148,16,409,736] | **736** | **256.03** |
| back | 714 | [85,22,366,736] | **736** | **255.97** |
| side | 712 | [186,24,476,736] | **736** | **255.92** |
| front cell | 360 | [74,8,205,368] | 368 | 127.91 |
| back cell | 357 | [42,11,183,368] | 368 | 127.93 |
| side cell | 356 | [93,12,238,368] | 368 | 128.17 |

### Semantic layers with underpainting (scarf/skirt separate)
Composite order **skirt → body → scarf → core-glow → halo**;
master := composite, reconstruction exact by construction (verified
from saved files). Per view, master 512×768 + cell 256×384 for:
`master`, `skirt`, `body`, `scarf`, `halo_h0..h4`, `core-glow`
(front/side core intentionally empty: spine core is back-only).
- Split: eroded purple cores seeded by origin zone (neck/tail =
  scarf, lower lining = skirt), purple assigned to nearest seed,
  dark cloth to scarf only within 3px outline of scarf purple,
  skirt panel tops extended into the dress area (y424–472, outer
  columns, components touching the panels), small garment fragments
  reassigned to body. Central dress panel stays on body by design
  (sway panels + lining are the skirt layer).
- Underpainting: body carries inpainted fill under scarf (14px band
  + interior holes), core, and halo-over-hair (hair-tone seeded);
  skirt carries fill under body/scarf (12px band). Native underpaint
  px — body 10629/15607/13699, skirt 8779/8717/7983 (front/back/side).
  `preview_underpaint_offset.png` (skirt −14, scarf +14/+6, halo H4)
  shows no transparent holes.

### Halo H1/H2/H4 speckle clean
Mask reclassified to gold ring + outline only: hair pixels returned
to body, background pixels made transparent, ring pixels reclaimed
from the body partition by iterative growth along the fitted ellipse
band (front 102px, back 388px, side 147px). Grey hair-shadow band
and gold/violet head speckle recoloured to hair tone.
- H1: single thin radial crack line (18/19/7px recoloured), alpha
  unchanged — no sector speckle.
- H2/H3: clean angular sector gaps, detached fragments <24px removed.
- H4: empty; underpainted hair underneath, no stray dot/gold band
  (faint arc shadow remains on back/side hair — see caveats).
- Halo px H0→H4: front 2004/2004/1735/1349/0,
  back 2286/2286/2159/1780/0, side 1937/1937/1851/1573/0.

### Cell cluster cleanup
Cells built from registered layers (premultiplied BOX 0.5×, binary
alpha, palette-snapped), then: detached alpha components <4px
(4-connected) removed, single-pixel colour clusters recoloured to
majority neighbour **only when high-contrast** (RGB distance >70 —
speckle, not shading detail): front 50px, back 93px, side 67px.
Master layers get the same treatment at ≤2px clusters, plus detached
alpha speckle <64px and per-layer fragments <16px deleted.
Result: every master and cell is exactly **1 alpha component**,
0 off-palette colours.

### Palette file
Same shared 128 colours, now with a validator-readable `colours`
hex list alongside `colours_rgb`.

## Validator — PASS, no WARNs
Own checks: **25/25 PASS** (`validator-report.txt`, `metrics.json`).
Repo validator, both runs exit 0, every file PASS (cycle15 had WARNs):
```
python3 tools/studio/sprite_validator.py --tier elyra --master \
  --no-directions --elyra-final --palette palette_shared_128.json \
  elyra_{front,back,side}_master_512x768.png
# VERDICT PASS (3 files, tier=elyra, cell=512x768 master D23)
python3 tools/studio/sprite_validator.py --tier elyra \
  --no-directions --palette palette_shared_128.json \
  elyra_{front,back,side}_cell_256x384.png
# VERDICT PASS (3 files, tier=elyra, cell=256x384)
```

## Previews
`preview_registration_guides.png` (centre/feet guides),
`preview_layers_checkerboard.png`, `preview_underpaint_offset.png`,
`preview_halo_damage.png` (all views H0–H4 head crops),
`preview_cell_dark_checker.png`.

## Caveats for look verdict
- Layer split is still heuristic segmentation of locked art, not
  hand-authored: scarf dark shadow/outline partly rides body
  underpaint (by design — it reads as shadow when the scarf sways),
  back left skirt panel under the scarf tail is split by colour, and
  underpaint is smooth inpaint, not redrawn cloth/hair strands.
- H4 back/side hair keeps a faint arc shadow where the halo sat.
- Side scarf white tip kept (connected to tail, as in cycle15;
  not a floating crystal). Master is 1 alpha component per view.
- Resampling at 0.9756 scale + palette snap shifts edge pixels by
  ≤1px vs cycle15; identity hues unchanged (same 128 palette).
- NOT RUN: in-engine integration/playback, device/playtest,
  animation sway in engine, Neonyne look/identity verdict.
