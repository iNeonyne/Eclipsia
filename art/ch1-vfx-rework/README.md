# Eclipsia Ch1 VFX rework — CANDIDATE pack (not integrated, not final)

Agent 3/16, 2026-12-27. Pure 2D, directly authored SDF shapes quantized to
flat palette bands, 2px pixel clusters, hard alpha {0,255}, 256 PPU,
Point filter / alpha-test friendly. Generator + seed checked in
(`make_vfx_rework.py`, seed 20261227) per vfx-deep-merge procedural rule.
All 4 old VFX sets fail final grading; this pack aims final-grade
candidate. Final still requires independent QC + in-engine playtest +
device VFX/telegraph proof (maker never grades own work).

## Colour language (locked)
White crystal `#FFFFFF/#EEF0F8` core, gold Radiance
`#FFE08A/#E8B23E/#B0741C`, plum `#3A2642` outline (white reads on white).
Red = danger/telegraph/player-hurt ONLY. Purple = corruption ONLY
(boss impact + cleanse pool). Mint `#D8E8A8` heal/cleanse motes only.
Measured: dawnbrand/ribbons/heal/dash 0 red + 0 purple px; hit red only
in hurt row; cleanse purple only in shrinking pool/fragments; boss red
telegraph cols, purple impact cols. Full numbers in `qc.json`.

## Sheets (manifest.json)
| File | Cell | World | Grid | Notes |
|---|---|---|---|---|
| vfx_dawnbrand_arc_sheet.png | 512×384 | 2.0×1.5u | 1×10 @16fps | anticipation f0–2, peak f4 twin arcs+rays+shards, dissipate motes; rotate to facing |
| vfx_dual_blade_ribbons_sheet.png | 384×320 | 1.5×1.25u | 4×8 @20fps | combo1/2-mirror/3-rising/finisher-spin; echo ribbon = 2nd blade; peak f3 |
| vfx_heal_ring_sheet.png | 512×320 | 2.0×1.25u | 1×10 @12fps loop | iso double ring, rotating rune diamonds, rising motes, hovering shard; foot pivot |
| vfx_sanctuary_cleanse_sheet.png | 640×384 | 2.5×1.5u | 1×10 @12fps | corruption pool breaks into dull falling fragments (no sparkle), gold ring expands, normality motes |
| vfx_hit_spark_sheet.png | 256×256 | 1×1u | 4×8 @24fps | hit directional burst / crit cross-star+ring / block fan / hurt inward red shards; peak f2 |
| vfx_dash_trail_sheet.png | 512×256 | 2.0×1.0u | 2×8 @20fps | ground streaks / shard afterimage stamps; flip X by facing; gone fast, never a 2nd Elyra |
| vfx_boss_sweep_slam_sheet.png | 640×384 | 2.5×1.5u | 2×8 @12fps | sweep sector / slam circle; cols0–3 red telegraph fill→warn→lock(bright edge)→hold, 4–5 purple impact, 6–7 dissipate; drawn==true, scale uniformly |

Pivot (0.5,0.5) all sheets. Expand→peak→disperse: brightest frame is the
impact tick; dissipation shrinks/desaturates, never fade-only.

## Maker QC (measured, qc.json)
- Alpha exactly {0,255} every sheet; 0 empty frames (76 frames total).
- Colours per sheet 5–10 (flat bands, no gradients/blur/AA).
- Min cell margin: dawnbrand 56, ribbons 10, heal 22, cleanse 12,
  hit 6, dash 28, boss 44 px — no clipping.
- Opaque px/frame ranges in qc.json (peak boss 109k ≈ ground decal;
  budget FSE check owed in-engine).
- Contact sheets white/dark/grayscale visually checked: silhouettes
  read on white (plum outline) and dark; grayscale shape separation
  gold-arc vs ring vs sector vs streaks holds.
- Heal loop: uniform 36°/frame rune rotation, wrap step = normal step
  (no restart pulse authored; 3-loop watch owed in-engine).

## Honest limits / integrator notes
- Procedural candidate grade: cleaner/flatter than hand-authored
  painterly props; no baked glow (additive halo is a separate sprite
  with its own fill budget if wanted).
- Not integrated: slice by manifest cell, PPU 256, Point, pivot centre.
  Telegraph/boss/heal/cleanse on ground layer below actors (boundary
  edge above decorative VFX); arcs/ribbons/sparks above; dash behind.
- Cap 3 simultaneous telegraphs; lock column is the fairness read,
  never cut at quality tiers. Reduced-flash variant still owed.
- Device proof owed: overlap readability at phone size, 120 FPS /
  thermal with worst-case telegraphs. No perf claim made here.
- Nothing deleted; old VFX packs untouched (replacement/deletion is a
  later integrator + QC decision).
