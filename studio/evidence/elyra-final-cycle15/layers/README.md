# Elyra final cycle15 lane1 — model sheet + layered master (CANDIDATE)

Date: 2026-12-28. Status: **candidate, maker conformance only — Neonyne
look/identity verdict owed.** Nothing integrated, no `git add`/commit/push,
`workflows/` untouched, no assets pushed. Rebuild: `python3 build_elyra_cycle15.py`
(reads locked views from `~/workspace/elyra-res/`, writes only this folder).

## Locked inputs
- `front-fixed-512x768-128c.png`, `back-fixed-512x768-128c.png`,
  `side-nocore-512x768-128c.png` (512×768 RGB on pure black; sha256 in metrics.json).

## Locks applied
512×768 master in 256×384 cell · shared 128-colour palette across all three
views · white bob, crimson eyes · FULL halo H0 with damage states H1–H4 ·
no ear units · purple scarf/inside lining only · black dress, minimal gold ·
black gloves · armoured legs · no centre panel · short blue spine core
**back only** · **NO floating crystals** (the white shards in the locked
views were removed as disconnected components: 14/14/13 components >50px).

## Deliverables (this folder)
- `model_sheet_elyra_cycle15.png` — masters, locks, palette strip, layers, cells, halo H0–H4.
- Per view (`front|back|side`): `elyra_<view>_master_512x768.png` (binary alpha),
  `elyra_<view>_body_512x768.png`, `elyra_<view>_scarf-skirt_512x768.png`,
  `elyra_<view>_halo_h0..h4_512x768.png`, `elyra_<view>_core-glow_512x768.png`
  (front/side intentionally empty: core is back-only),
  `elyra_<view>_cell_256x384.png`.
- Previews: `preview_layers_dark.png`, `preview_layers_checkerboard.png`,
  `preview_halo_damage_front.png`, `preview_cell_dark_checker.png`,
  `preview_back_master_with_core_glow_dark.png`.
- `palette_shared_128.json`, `metrics.json`, `validator-report.txt`,
  `build_elyra_cycle15.py`.

## Method (heuristic segmentation of locked art — not hand-authored layers)
- Alpha = largest non-pure-black component + enclosed holes ≤24px filled
  (dress speckle). Halo interior, arm/torso and inter-leg gaps stay
  transparent. Result: exactly 1 alpha component per view.
- Palette: weighted k-means (sqrt-count weights, farthest-point init,
  deterministic) over the 370-colour union → exactly 128 shared colours.
  Quantize mean abs error 1.12/1.25/1.36 (front/back/side), max 6–7.
  Per-view colours used: 59/66/52.
- Layers are a **disjoint partition** of alpha (halo > core > scarf-skirt >
  body), so body+scarf-skirt+halo H0+core reconstructs the master exactly
  (core-glow semi-transparent ring excepted: back, 4,492px at alpha 34/72).
  - halo: gold + dark outline + warm highlight inside fitted ellipse band.
  - core-glow: back-only blue spine panel (2,109px, bbox x224–293 y151–332)
    + glow ring dilated from its bright segments.
  - scarf-skirt: purple (bright scarf/lining + dark purple shades) anywhere,
    plus lower outer skirt panels (y≥460, outside leg columns). Upper/central
    skirt and bodice violet shading boundaries are heuristic — sway
    animation would need hand cleanup.
- Halo damage: angular sectors from top-right arc — H0 full, H1 crack
  (recolour), H2 gap, H3 large arc loss, H4 gone. Monotonic px per view
  (front 2278/2278/2143/1797/0).
- Cell: premultiplied BOX 0.5× downscale, alpha ≥128 binary, RGB snapped
  back to the shared palette (91/126/100 colours).

## Validator
Own checks: **all PASS** (see validator-report.txt) — palette ≤128, single
alpha component (no floating crystals), exact layer partition, halo
monotonic to 0, bright purple 7.57%/12.48%/13.60% (<15%; incl. dark dress
violet shading 10.68%/16.02%/14.22%), core back-only.
Repo `tools/studio/sprite_validator.py --tier elyra --master --no-directions`:
**VERDICT PASS** with WARNs inherited from locked art geometry: body height
738/732/730px vs 600–728 spec, bbox bottom 754/749/749 vs feet line 736.
Locked art was not rescaled/repositioned to hide this; normalising height/
feet origin is a user/integrator decision. Feet centroid x (bottom 64px):
242.5/241.3/236.5 vs centre 256.

## Caveats for look verdict
- Side scarf tail has a connected white tip in the locked art (kept; it is
  not a floating crystal).
- Layer split is colour/region heuristic: scarf shadow stays on body neck,
  some dress violet shading rides the scarf-skirt layer, halo H4 can leave
  faint outline speckles above the hair.
- Palette is a 128-colour reduction of three separately-quantized views;
  crimson eyes / blue core / gold halo survive, but exact hues shifted
  slightly (MAE above).
