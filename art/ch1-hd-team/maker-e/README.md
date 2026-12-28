# Eclipsia Ch1 VFX redo — maker E — FINAL CANDIDATE (awaiting QC verdict, not final)

Six core Chapter 1 VFX flipbook sheets, remade after the prior 4 sets failed
final QC. Procedural hard-pixel generation (`generate_vfx.py`, seed 20261226):
limited ramps (dark saturated edge -> near-white core), quantized alpha steps
only (80/140/200/255), no blur/AA/gradients baked in. PPU 48, point filtering,
no compression, integer scale only. Slashes/boss authored facing East (+X);
rotate to facing in engine. Telegraph/heal are ground-centred.

| Effect | Cell | Frames | FPS | Pivot (UV) | Radius |
|---|---|---|---|---|---|
| vfx_dawnbrand_arc | 256x256 | 10 | 16 | 0.39,0.50 | 2.46 u |
| vfx_dualblade_basic | 192x192 | 8 | 16 | 0.41,0.50 | 1.83 u |
| vfx_enemy_telegraph_circle | 288x176 | 8 | 10 | 0.50,0.50 | 2.67 u (exact drawn edge) |
| vfx_hit_spark | 128x128 | 6 | 16 | 0.50,0.50 | contact point |
| vfx_sanctuary_heal | 192x256 | 12 loop | 12 | 0.50,0.82 (foot) | 1.50 u ring |
| vfx_boss_sweep | 320x320 | 10 | 14 | 0.24,0.50 | 3.88 u |

Canon notes: Radiance = gold-white straight rays + halo arc (Dawnbrand);
basic dual-blade is smaller/whiter so it never outshines the skill; enemy
telegraph = red fill + bright pulsing edge + hatch/tick pattern (not colour
alone), shrinking inner ring = time left, final frame = lock snap — stretch
playback to the windup band, never below the 0.45 s floor; drawn iso ellipse
edge is the exact hit radius (verified 129x64 px incl. boundary line).
Sanctuary heal = white-crystal motes + gold ring/halo (canon gold motes, no
green). Boss sweep = violet-black corruption body + crimson danger rim,
jagged silhouette, distinct from player white/gold in greyscale.

Files: `*_sheet.png` transparent flipbooks, `frames/<id>/*.png` sliced
frames, `*.json` per-effect metadata, `manifest.json`, `*_preview.gif`
animated previews, `preview_frames_{dark,light,battlefield}.png`,
`preview_peak_and_small.png` (peak frame on 3 backgrounds + 50%/25% read),
`qc.json` mechanical QC (palette/alpha/margins/radius/loop).

Honest label: FINAL CANDIDATE for QC verdict. Not integrated in Unity, not
playtested on POCO, reduced-flash variant is a registry note in metadata,
not a separate sheet. Known soft spots: heal light columns are chunky at
native size; dual-blade second arc is subtle on light floors (rim carries it).
