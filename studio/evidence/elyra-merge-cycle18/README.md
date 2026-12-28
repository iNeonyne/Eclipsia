# Elyra cycle18 — merge colour + layers (CANDIDATE)

Date: 2026-12-28. Status: **candidate, maker conformance only — Neonyne
look/identity verdict owed (NOT RUN).** Nothing integrated; no git/commit/push;
`workflows/` untouched. This closes cycle17 blocker 2 (colour vs layers
divergence) as a merged candidate set.
Rebuild: `python3 build_merge_cycle18.py` then `python3 previews_checks_cycle18.py`
(writes only this folder; ~5 min unloaded).

## Merge method
Base = cycle16 **registered semantic layers** (`elyra-final-cycle16/layers`,
feet 736 master / 368 cell, composite order skirt→body→scarf→core-glow→halo).
Cycle16 **colour fixes applied per-layer** (underpaint transformed too, so
sway/damage states stay consistent), not pasted from the colour composites:

- **Crimson eyes**: magenta iris → crimson ramp + 1px dilation onto dark
  liner so it survives cell scale (front 110px master / 28px cell head,
  side 51 / 11; colour16 cell was 26 front).
- **Purple**: desaturated 40% toward luminance, cooled (R×0.86, B×1.05,
  hue 284/278/289 → 269/268/270, mean S 170/194/180 → 122/154/143).
- **Black lift + cool rim** on black-mass silhouette only, recoloured into
  the topmost layer at each rim px (front/back/side rim 3140/2595/3045px;
  near-black share 25.2/42.3/35.0%).
- **Leg gold**: antique bronze + interior thinning (370/853/591px thinned,
  outline ring kept). Halo/dress gold untouched by the bronze step.
- **Scarf shortened in registered coords, scarf layer only** — underpainted
  body/skirt is revealed, no hole-fill: front tail V-tip ~y400 (1097px
  removed), back tail 598→~470 (4691px), side streaming tail cut + white
  tip dropped (3206+366px). Registration/feet unchanged.
- **Detailed spine restored — cyan bar rejected.** The colour lane's flat
  segmented channel is NOT used. Back `core-glow` rebuilt as 9 discrete
  faceted orbs (r 8.5→4.5, oval, pale upper-left facet, deep lower-right,
  white sparkle, gold diagonal prongs, muted glow ring, dashed filament
  between centres, gaps between orbs) over a curve-limited deepened violet
  panel with the original gold studs warmed. Front/side core stays empty
  (spine back-only). Core is now opaque/binary-alpha (was semi-transparent
  glow) so layer reconstruction is exact; glow is painted, not alpha.
  Spine crop: 85 distinct colours, bright-blue max row run 13px (orb width,
  not a bar), 99/150 rows carry bright blue (gaps present).

## Purple/gold separation lift
Purple cooled/darkened (above) while upper gold (halo/trim, y<445) is warmed
and brightened (×[1.06,1.02,0.84]+[8,4,0]). Measured layers16 → merge18
(purple mask vs upper-gold mask; gold mask includes warm skin-shadow tones
sharing palette colours):

| view | hue gap (circular) | luminance gap | RGB centroid dist |
|---|---|---|---|
| front | 108.4° → **125.5°** | 125.6 → **130.7** | 197.6 → **217.3** |
| back | 117.5° → **127.7°** | 109.1 → **116.4** | 184.5 → **204.7** |
| side | 106.9° → **127.4°** | 109.7 → **124.9** | 178.4 → **212.3** |

## Shared palette + propagation
One merged **128-colour palette** (`palette_cycle18.json`, validator-readable
`colours` + `colours_rgb`): weighted k-means over transformed static layers +
idle/walk candidate masters, reserved crimson/rim/spine/violet/gold anchors
fixed. All sprite outputs snapped to it (0 off-palette px, checked over all
320 candidate sprite files + static).

Propagated (transform master → snap palette → derive 256×384 cell):
- `static/` front/back/side master+cell + skirt/body/scarf/core-glow/halo_h0–h4
  layers at master **and** cell size.
- `candidates/idle/` cardinal A/B/C × s/n/w × f0–f3 (36) + 8dir-derived
  A/B/C × se/e/ne/nw/sw × f0–f3 (60), master+cell.
- `candidates/walk/` cardinal S/N/W/E × f0–f7 (32, cycle15) + diagonal
  SE/SW/NE/NW × f0–f7 (32, cycle16 derived), master+cell.
  Back-facing dirs skip the eye step (no red hair specks); detailed orb
  spine in n/ne/nw frames is preserved and colour-graded, never barred.
- `candidates/portraits/` 8 expressions + 5 halo states: same colour grade
  (purple cool, gold warm, crimson eyes) but **not** palette-snapped and no
  black lift — baked dark bg, not sprite tier; snapping would posterize them.

Palette propagation only for anim candidates: scarf-length shortening, rim
and leg-gold thinning are static-only geometry/spatial edits (anim scarf
length still pre-shortening — owed per-frame if this look is approved).
Candidate layer splits (idle/walk master layers) not re-exported; composites
only. Registration of idle/walk unchanged (inherited feet WARNs, below).

## Validator — PASS (`validator-report.txt`)
```
sprite_validator.py --tier elyra --master --no-directions --elyra-final \
  --palette palette_cycle18.json static/elyra_{front,back,side}_master_512x768.png
# VERDICT PASS (3 files) — no WARNs
sprite_validator.py --tier elyra --no-directions --palette palette_cycle18.json \
  static/elyra_{front,back,side}_cell_256x384.png
# VERDICT PASS (3 files) — no WARNs
# idle A f0 full 8-dir cells: VERDICT PASS (8 files, inherited feet/height WARNs)
# walk f0 full 8-dir cells:   VERDICT PASS (8 files, inherited feet/height WARNs)
```
Own checks (`checks.json`): reconstruction from layers **exact** all views,
1 alpha component per master, 0 semi-alpha, 0 off-palette, feet bottom 736,
master colours 82/111/89, palette exactly 128.

## Previews
`preview_merge_before_after_dark.png` (layers16 | colour16 | merge18),
`preview_spine_detail_3x.png` (orbs | cyan bar | faceted orbs),
`preview_layers_checkerboard.png`, `preview_underpaint_offset.png`
(skirt −16, scarf +16, halo H4 — no transparent holes),
`preview_halo_damage.png` (H0–H4), `preview_candidates_8dir_dark.png`
(idle+walk f0 8-dir), `preview_portraits_before_after.png`.

## Caveats for look verdict
- Spine orbs are procedurally faceted (regular ovals/prongs), cleaner and
  more mechanical than the original painted orbs; radius/prong choices are
  candidate calls. Core-glow is opaque now — runtime glow/bloom would need
  the layer tinted/additive in engine, not alpha.
- Purple reads deep violet/indigo at cell scale (darker than colour16's
  muted purple); separation from gold is up, identity saturation is down.
- Rim is a hard 1px cool outline on black masses; may read as outline
  shimmer if ever applied per animation frame (not applied to candidates).
- Scarf dark outline/shadow partly rides body underpaint (inherited split),
  so offset scarf reveals a dark collar/shadow shape — by design, see
  underpaint preview.
- Idle/walk feet-line mismatch vs static (374–378 vs 368) inherited,
  not fixed here; unification still owed before adoption (cycle17 blocker 3).
- NOT RUN: Neonyne look/identity verdict, in-engine integration/playback,
  device/playtest, independent code QC of the builder scripts.
