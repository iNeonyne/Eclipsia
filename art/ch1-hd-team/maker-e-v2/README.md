# Eclipsia Ch1 VFX v2 — maker-e-v2 — FINAL CANDIDATE (awaiting QC verdict, not final)

Re-author of the 5 QC-FAIL maker-e effects per `../QC-REPORT.md`, concept-first:
generated concepts in `concepts/` (player 2×2 sheet + boss sweep), peak frames
extracted/cleaned (silhouette-filled alpha, dark shard outlines preserved,
hue-masked glow), animated by iso wedge reveal / staggered diagonal bands /
radial burst / wrapping mote rise. Boss cone is redrawn exact geometry, never
extracted. Generator: `generate_vfx_v2.py` (rerunnable, deterministic).
No Unity touched.

**Scale standard: HD PPU 128, Elyra 192px = 1.5u.** Radii are ground units.
Filtering: bilinear (HD painterly family), no compression.

| Effect | Cell | Frames | FPS | Pivot (UV, Unity y-up) | Radius | Peak |
|---|---|---|---|---|---|---|
| vfx_dawnbrand_arc | 512×384 | 10 | 16 | 0.273, 0.479 | 2.0u reach | f6 |
| vfx_dualblade_basic | 448×384 | 8 | 16 | 0.384, 0.500 | 1.45u | f4 |
| vfx_hit_spark | 320×320 | 6 | 18 | 0.500, 0.500 | 1.17u (contact) | f2 |
| vfx_sanctuary_heal | 384×512 | 12 loop | 12 | 0.500, 0.160 (foot) | 1.41u ring | — |
| vfx_boss_sweep | 640×448 | 12 | 14 | 0.172, 0.500 (cone apex) | 3.20u cone, 110° | f7 |
| vfx_enemy_telegraph_circle | 288×176 | 8 | 10 | 0.500, 0.500 | 1.02u exact edge | f7 |

What changed vs maker-e (QC fixes):
- **Dawnbrand**: faceted **white crystal shard** arc, gold-white edge only,
  dark plum outlines (reads on light floors), iso-tilted wedge sweep reveal.
  No gold crescent moon.
- **Dualblade**: two distinct white shard ribbons, staggered A f0–5 / B f2–7,
  dark outlines, stepped fade, no dither dissolve.
- **Hit spark**: irregular radial white/gold splinter burst from a clear
  contact centre, larger peak (Ø2.34u), **no cross silhouette, no ring**.
- **Sanctuary heal**: rising white crystal motes/shards (extracted +
  procedural, dark-edged) over a gold iso ground ring, soft stepped glow.
  **No block pillar.** Loop-safe (mote wrap + sine ring pulse; wrap diff
  13.4 ≈ adjacent-frame diffs 10.9–14.9, see `qc.json`).
- **Boss sweep**: **red ground cone telegraph = exact danger area**
  (110° cone, 3.20u, iso squash 0.5, hatch ticks, growing inner cone = time,
  lock f3; edge bbox identical (108,54)–(522,393) in all telegraph+active
  frames, redrawn above the corruption) + separate violet-black organic
  corruption sweep above it (no crystal shapes). Phases in metadata:
  telegraph f0–3 (stretch to windup, never <0.45s), active/damage f4–8,
  dissipate f9–11.
- **Telegraph circle**: QC PASS, kept **pixel-identical** (sha256 verified in
  `qc.json`), radius re-declared at PPU128: 130px semi-axis = 1.02u.

Files: `*_sheet.png` transparent flipbooks (5 cols), `frames/<id>/*.png`,
`*.json` per-effect metadata, `manifest.json`, `*_preview.gif`,
`preview_peak_{dark,light,small}.png`, `preview_all_frames_dark.png`,
`qc.json` (bboxes/margins/cone exactness/loop/telegraph hash), `concepts/`
(generated concepts + extracted peak sprites).

Visual QC done by maker: peak + all frames on dark/light, small (50%) read,
edge margins ≥4px all frames (most ≥8px). Honest label: FINAL CANDIDATE for
independent QC + Neonyne verdict. Not integrated, not playtested on POCO.
Known soft spots: heal ring is a clean drawn ellipse (less painterly than the
extracted shards); dualblade X is symmetric (stagger carries the two-slash
read); boss corruption body sits in the cone's northern half during sweep.
