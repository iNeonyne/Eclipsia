# Eclipsia Ch1 VFX — 256 PPU re-author (CANDIDATE, not final)

Maker pass 2026-12-26. Pure 2D, directly authored (distance-field shapes
quantized to flat palette bands; no 3D, no upscale of 48 PPU sheets).
Hard alpha: alpha ∈ {0,255} only — import as alpha-test/cutout friendly,
Point filter, no compression artefacts expected, Pixels Per Unit = 256.
Status: **candidate** — independent QC + in-engine playtest + POCO
VFX/perf/telegraph proof still owed before any final claim. Not wired
into Unity by this ticket (integration notes only; no code/level/audio
touched).

## Colour language (locked)
White crystal `#FFFFFF` core, gold Radiance `#FFE08A/#E8B23E/#B0741C`,
plum `#3A2642` outline (keeps white readable on white/marble).
Red `#FF5448/#CD2028/#7A0E1A/#460812` = danger/telegraph ONLY.
Purple `#D65CFF/#802CC4/#3E1468/#180A28` = corruption ONLY (boss impact).

## Sheets (manifest: ch1-vfx-256.json, generator: make_vfx_256.py)
| File | Cell px | World u | Grid | Use |
|---|---|---|---|---|
| vfx_dawnbrand_arc_sheet.png | 512×384 | 2.00×1.50 | 1×8 @12fps | Twin crossing arcs; peak f3 = hit frame; rotate to facing |
| vfx_dual_blade_ribbons_sheet.png | 384×320 | 1.50×1.25 | 4×6 @18fps | Rows combo1 right / combo2 left / combo3 low sweep / finisher spin; peak f2; twin echo ribbon = second blade |
| vfx_sanctuary_heal_ring_sheet.png | 512×320 | 2.00×1.25 | 1×8 @10fps loop | Iso double ring + rune diamonds + rising motes + bobbing shard; pivot foot-centre |
| vfx_enemy_telegraphs_sheet.png | 512×320 | 2.00×1.25 | 4×4 | Rows circle/cone/iso-lane/targeted-diamond; cols fill→warn→lock(bright edge)→active; hold lock col until strike, scale cell to true radius |
| vfx_boss_sweep_slam_sheet.png | 640×384 | 2.50×1.50 | 2×6 | Rows sweep sector / slam circle; cols 0–3 red telegraph, 4 purple corruption impact (fills full true shape), 5 dissipate |
| vfx_hit_flash_damage_sheet.png | 256×256 | 1.00×1.00 | 3×6 @24fps | Rows hit spark / crit sunburst / player-hurt red shard ring; peak f2 |

Pivot (0.5, 0.5) all sheets. Telegraph/boss shapes are drawn == true:
the full declared shape is marked from col 0 (dark red), fill only
brightens inside it — scale uniformly in world units, never stretch
one axis, or drawn ≠ true. Cone apex at cell left-of-centre
(cx−170px = −0.66u): offset sprite so apex sits on attacker.
Lane is along the iso (2,1) axis; rotate in 90° ground steps only.

## Measured QC (PIL, maker)
- Empty frames: 0 / 96 total. Min cell margin: dawnbrand 46, dual 49,
  heal 11, telegraph 27, boss 34, hit 7 px (no clipping).
- Alpha values: exactly {0,255} every sheet. Colours per sheet: 4–9.
- Palette purity: dawnbrand/dual/heal 0 red + 0 purple px;
  telegraphs red-only (0 purple); boss red cols 0–3, purple impact
  cols 4–5; hit sheet red only in hurt row.
- Opaque px/frame: dawnbrand 1,932–25,038; dual 1,025–16,460;
  heal ~30–32k; telegraph 36–63k; boss 51–90k; hit 946–17,942.
- Readability: contact previews on white / dark / marble +
  phone-size strip (96px tiles) in this folder; shapes + colour
  language legible at phone size, white core held by plum/gold bands.

## Integration notes (for code ticket, not done here)
1. Slice by manifest cell size, PPU 256, Point, pivot centre.
2. Sort: telegraphs/boss/heal ring on ground layer below characters;
   arcs/ribbons/hit sparks above; hurt ring screen-space or on Elyra.
3. Cap simultaneous telegraphs at 3 (canon); lock column is the
   fairness read — never cut telegraph edge at quality tiers.
4. Prior wiring gaps (boss sheet + heal not wired) still owed in code.
5. POCO proof owed: 3 telegraphs + player VFX overlap at phone size,
   120 FPS render / thermal — no perf claim made here.
