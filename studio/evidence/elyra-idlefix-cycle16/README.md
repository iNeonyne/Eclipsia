# Elyra idle tear fix — cycle16 (QC15 FAIL item 1)

Date: 2026-12-28. **CANDIDATES ONLY.** No git/commit/push, `workflows/`
untouched, no integration. Look verdict: **NOT RUN** (Neonyne).
Cycle15 artefacts left untouched (preserved as QC'd record); this dir
holds the rebuilt set in the same layout as
`elyra-final-cycle15/idle8/` (36 masters 512×768 + 144 layers + 36
cells 256×384 + 3 contact sheets = 219 PNG).

## Defect (QC15)

18/36 idle masters (poses A/C, f1–f3, dirs s/n/w) split into a detached
component of 18,051–40,600 px. Cause: `row_shift` forward-mapped each
source row to `round(y + bob·weight(y))`; with bob<0 the dy magnitude
shrinks as y grows, so consecutive source rows landed >1 target row
apart and the skipped target rows stayed fully empty inside the bbox.

## Fix (`build_idle8_cycle16.py`)

- **Inverse row warp:** every target row samples the nearest source row
  under the same dy(y)/dx(y) motion (`y+dy(y)` is strictly increasing,
  |dy′| ≤ 6/170 < 1). Stretch duplicates a row, compression drops one;
  no target row is skipped and none is overwritten. Palette-safe
  (nearest/integer only), feet stay planted (weight=0 below y=470).
- **Two measured connectivity caps** (inverse warp alone still detached
  in n/f2): A/C halo lag capped at 1 px (lag ≥2 breaks the halo/head-top
  bridge in the n ref: detached 4,050 px A/n/f2, 3,931 px C/n/f2);
  C scarf sway capped at 3, table `[0,2,3,2]` (sway ≥4 detaches the n
  scarf tail: 1,434 px at sway 5). Bob/lean/tilt, pose B, extraction,
  layers and palette handling unchanged from cycle15.
- 93/219 PNG byte-identical to cycle15 (all f0 A/C, f2 B, empty core
  layers, etc.); 126 changed (torn frames + B f0/f1/f3 compression
  rows no longer overwritten).

## Results

- Master largest detached component (4-conn, alpha>128): **0–60 px**
  across all 36 (gate ≥200 px); empty rows inside bbox: **0** in all 36.
  Cell largest detached ≤29 px. Per-frame numbers in `manifest.json`
  (`tear`/`cell_tear`).
- Master colours ≤128, 0 semi-transparent px; cell colours 101–113.
- `--elyra-final` on **all 36 masters**
  (`validator-elyra-final-all36.txt`, shared palette
  `elyra-final-cycle15/validator/elyra-shared-128.json`): **VERDICT
  FAIL, exit 1 — sole FAIL reason on every frame is off-palette**
  (source-ref palettes ≠ shared 128; pre-existing, remap still owed,
  as QC15 stated). **Zero detached-component FAILs** (was 18/36),
  zero purple/blue-placement FAILs. WARNs: body height (21), bbox
  bottom vs feet line (36) — inherited locked-ref framing, unchanged.
- Plain elyra tier (`validator-plain-all72.txt`): masters **PASS**
  36/36, cells **PASS** 36/36 (WARNs only), exit 0.
- Build log: `build.log` (shard removal s 5,478 / n 5,567 / w 5,440 px,
  same as cycle15).

## README misstatements flagged by QC15 — fixed in place

1. `elyra-final-cycle15/weapon-dual/README.md`: merged single-component
   weapon frame is **f07_hit3_cross_windup** (5,030 px), not the
   cross-finisher (f09: 2 components 2,529/2,255 px) — re-measured.
2. Same file: composite bbox heights **626** (f00/f10 ready/recover),
   **547** (hit1), **571** (hit2), **473** (hit3/hit4), not
   "≈625 px tall in attack frames" — re-measured.
3. `elyra-final-cycle15/idle8/README.md`: cell colours **101–113**,
   not 103–113 — re-measured from manifest.

Each correction is annotated in place as a cycle16/QC15 correction.

## Owed / NOT RUN

- Shared-128-palette remap of idle frames (`--elyra-final` off-palette
  FAIL): **OWED** (not this lane's fix; tear gate now passes).
- se/e/ne/nw/sw authored dirs, hand-authored A/B/C limb poses: **OWED**
  (unchanged from cycle15).
- Neonyne look verdict, integration, asset push: **NOT RUN**.
- Independent QC of this fix: **NOT RUN** (maker conformance only).
