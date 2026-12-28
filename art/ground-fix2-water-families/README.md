# Eclipsia ground fix round 2 — Maker C: water + owed families (CANDIDATE)

**Status: candidate only, 0 final, not integrated.** Independent QC
(consistency + measured rubric + in-engine playtest + device where
applicable) decides final. No project code/art edited, no APK/publish/
push, no deletes. Integrator wiring: `INTEGRATOR-SPEC.md`.

Pure 2D isometric pixel art, 512×256 px, 256 PPU, hard alpha, exact
diamond mask, periodic in diamond-lattice (s,t) so tiles tessellate
(0 holes measured). Procedural PIL/numpy, deterministic seeds
(`tools/generate_ground_fix2.py`, proofs/QC `tools/proofs_qc.py`).
Palette law: no near-white (Elyra crystals), no purple (corruption),
no red (danger/heraldic), no navy (church); ground value below actors
(base mean luminance 69–111; foam decals ~152 over small area).

## Contents — 82 tiles

- `tiles/water/` (12): deep/shallow/marsh/silt a–c rework. Broken
  short flow marks (no full-length white lane lines), shallow
  128→106 and silt 137→95–99 mean luminance, marsh de-checkered
  (shared irregular pool/mud field, reed habitat, broken foam),
  silt dry→wet bank variation. Variant means matched ≤3.4 lum.
- `tiles/decals/` (8): broken foam-edge clusters e/n/s/w a/b.
- `tiles/anim/` (32): 4-frame flipbooks — deep, shallow, marsh,
  millrace, foam e/n/s/w. Hook/timing/phase/cost in spec §3.
- `tiles/families/` (18): furrow/crop field (crop/fallow/stubble,
  s + t plough axes, headland), graves + shrine ground, ford gravel,
  cleansed + cleansed-scar heart.
- `tiles/pieces/` (12): bridge approach, ford approach, millrace
  bank (4 edges), race/intake/outflow.
- `proofs/`: before/after channel + marsh (same layout, project
  tiles vs fix2), contact sheets (water/families/pieces+decals/anim),
  tessellation 4×4 ×6, grayscale + 50% channel, animated GIF preview
  (160 ms/frame).
- `manifest.json` (82 assets: role, note, luminance, colours, hash),
  `qc-results.json` (maker QC 0 fail / 0 warn; size/alpha/mask/
  palette-law/tessellation/flow metrics).

## Review items addressed (re-review R6/R12, P1)

Water flow lines as road markings; marsh checker rectangle + straight
foam; animated water/foam owed; furrow/crop, graves/shrine,
ford/bridge/millrace, cleansed-scar families owed (were proxies).
Elyra staged in channel is a fixture fix for the integrator (spec §4).
