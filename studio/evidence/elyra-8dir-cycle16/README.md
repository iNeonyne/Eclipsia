# Elyra 8-dir completion — cycle16 (DERIVED candidates)

Date: 2026-12-28. **CANDIDATES ONLY, DERIVED — not hand-authored
turnaround art, not final.** No git/commit/push, `workflows/` untouched,
no integration. Look/identity verdict: **NOT RUN** (Neonyne).

## Owed set closed (as derived candidates)

Cycle15 grounded idle s/n/w (A/B/C × f0–f3) and walk S/N/W/E (8f).
Owed: idle se/e/ne/nw/sw, walk se/sw/ne/nw (e-walk already existed in
cycle15 as mirror of W; referenced in sheets, not duplicated).

Built here (`build_elyra_8dir_cycle16.py`, reproducible):

- **Idle**: A/B/C × se/e/ne/nw/sw × f0–f3 = 60 composites, 4 layers each
  (body/core/scarf/halo), master 512×768 + cell 256×384.
- **Walk**: se/sw/ne/nw × f0–f7 = 32 composites, 3 layers each
  (skirt/body/scarf), master + cell, + 4 GIF previews (8f @120ms).
- 523 PNGs + 4 GIFs total incl. 3 contact sheets.

## Method — honest labelling

- `e` idle = **DERIVED-MIRROR** of cycle15 w layers (asymmetric scarf/
  spine details flip; same caveat as cycle15 e-walk).
- se/sw = **DERIVED-3/4** from cycle15 s / S-walk layers; ne/nw =
  **DERIVED-3/4** from cycle15 n / N-walk layers. Cycle15 layers derive
  from the locked refs `~/workspace/elyra-res/`
  (front-fixed / back-fixed / side-nocore 512×768 128c).
- 3/4 derivation: asymmetric horizontal remap (near side ×0.98, far
  side ×0.72, nearest-neighbour → source palette preserved), upper-body
  lean toward facing with feet planted, per-layer parallax (scarf
  trails opposite facing, halo leads, spine core near centre), far-side
  body/skirt shading ×0.85 snapped back to source palette. Walk adds a
  lower-leg stride shear toward facing, phased with the source cycle.
- This is **not** authored diagonal art: no new limb poses, face stays
  front/back-derived, far-side occlusion is shading, not redrawn forms.
  True authored se/e/ne/nw/sw turnaround remains owed for final.

## Locks / checks (maker conformance)

- No crystals/shards, no ear units (inherited from cleaned cycle15
  sources); purple = scarf/lining; full halo every idle frame
  (≥613 px master); blue spine core **only** in back-derived ne/nw
  (max 1,323 / 983 px master; se/e/sw core layers empty).
- Master colours ≤128, cell ≤128, 0 semi-transparent px (`manifest.json`).
- Sprite validator (`--tier elyra`, `validator-report.txt`): **PASS**
  idle A f0 full 8-dir cell set, **PASS** walk f0 full 8-dir cell set,
  **PASS** owed-master sample (`--master`). WARNs inherited from
  locked-ref framing (body height 365 vs 300–364, bbox bottom 374–375
  vs feet 368; ne feet-centre 147 vs 128) — not rescaled, reframe is a
  look-verdict call.
- Visual: diagonals read narrower than cardinals (expected 3/4
  foreshortening), scarf trails opposite facing, core visible ne/nw
  only, no mirror claimed as authored.

## Sheets

- `contact_idle_8dir_ABC_f0_dark.png` — 8 dirs × A/B/C f0, grounded vs
  DERIVED labelled per panel
- `contact_idle_owed_frames_A_dark.png` — owed dirs f0–f3, pose A
- `contact_walk_8dir_frames_dark.png` — 8 dirs × f0–f7
- `preview_walk_{SE,SW,NE,NW}.gif`, `manifest.json`,
  `validator-report.txt`

## Verdicts

- Owed dirs present as derived candidates (idle + walk): **PASS**
- Validator 8-dir sets: **PASS** (WARNs above)
- Hand-authored diagonal/e turnaround: **OWED / NOT RUN**
- Neonyne look verdict, integration, asset push: **NOT RUN**
