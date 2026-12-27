# Eclipsia — old art port to 256 PPU

Status: **migration started, no asset is 256 candidate/final yet.**
Authority: `PIXEL_ART_PRODUCTION_BIBLE.md` (256 PPU sole new world tier,
512×256 = 2×1 u ground diamond, UI screen-space excluded, 48/128 =
legacy, never blindly upscale) + `PIXEL-ART-UNITY-PIPELINE.md`.
Neonyne confirmed 2026-12-26: GitHub rules win, port the old art.

## Audit (2026-12-26, `Tools/port_art_256.py inventory`)

- 1,068 PNGs in `Assets/` (43.7 MB), **0 at 256 PPU**
  (meta PPU: 512 @100 default, 321 @128, 235 @48).
- Only **174 files are reachable Chapter 1 world art**; 390 files are
  duplicate copies (Presentation source = Resources runtime, byte-identical:
  port once, copy twice). 229 UI files excluded (screen-space).
- 52 dead Resources files must **not** be ported: all 40 PPU-48
  `Environment/*` (shadowed by HD), 9 shrine-v3, `tile_hd_corruption_b`,
  `fence_gate_ne_hd`, `occluder_fade_mask_hd`. Placeholders/Final10/A3
  likewise excluded. Deleting them is a Neonyne delete gate.
- Meta PPU is not runtime truth: loaders hard-code PPU in
  `ProductionArt.cs` (128/48), `ArtSweepArt.cs` (128),
  `ElyraPlaceholderSprite.cs` (48). Porting = texture + spec px +
  `Sprite.Create` PPU + scale denominator + manifest + meta + validator,
  changed together per family. Meta-only changes do nothing in game.

## Conversion rules

- World size = px ÷ PPU is preserved exactly; foot/sort pivot world
  offset preserved, never per-scene rescaling.
- 128→256 is exact ×2. Nearest-neighbour ×2 is a **scaffold/underlay
  only** (identical look, zero new detail) — never candidate/final,
  never wired in as 256 art. Candidate = native 256 re-author with
  legacy as locked reference (break 2×2 blocks, subdivide planes,
  material detail), then independent QC (consistency + rubric +
  in-engine playtest; device where applicable) for final.
- 48→256 is ×16/3 non-integer: Elyra cell 96×128 → 512×682.67 has no
  exact canvas. Recommended declared cell **512×768** (body 256×384 =
  1×1.5 u unchanged, pivotY 0.1111 preserves 0.333 u foot offset).
  VFX cells likewise need chosen canvases; telegraph/boss-telegraph
  scale exactly (512×256 / 1024×512).
- Camera reality: at the solved phone view (~96 screen px/unit) a
  256 texel is ~0.375 screen px. Author clusters ≥3–4 px, value masses
  carry readability; pilot must prove shimmer/readability in motion.
  No bilinear/mipmaps to hide it (banned).
- Memory: uncompressed RGBA32 area ×4 (128→256), ×28.4 (48→256).
  Ground tile 0.5 MiB; Elyra full-cell set ~64 MiB if untrimmed —
  trim, co-use atlases, region residency are load-bearing.

## Batches (manifest: `Docs/art-256-port-manifest.json`)

1. **Tiles (19):** HD tiles 256×128@128 → 512×256@256, canonical
   exact-diamond mask (never scale legacy alpha), directional
   transitions, 3×3 seam test. Scaffold pilot emitted to
   `~/workspace/your_files/art-256-port/scaffold-tiles/` (underlay only).
2. **Characters (29):** Elyra sheet first (cell decision above), then
   cast/enemies/boss/forms ×2 dims, `AbovePx` doubled, world heights
   unchanged; cast side-by-side gate before anything ships.
3. **Core HD props (44):** shrine/tree/HD props/walls/fences/grass;
   double `HeightAbovePivotPx`, keep declared heights/footprints;
   create missing Presentation sources for 17 Resources-only files.
4. **ArtSweep placed set (~60):** interior/night/village/graves/etc.;
   replace the 0.94 height approximation with measured px-above-pivot.
5. **VFX (17, last):** ambient ×2 easy; 7 PPU-48 sheets re-authored,
   telegraph true radius exact in world units, device perf proof.

Code migration (separate ticket, disjoint from art batches): central
`ArtSpec.WorldPpu=256` in Core + per-spec `SourcePpu` so each family
flips only when its re-authored art lands; `IsoTileSpec`,
`PixelPerfectCameraMath` (integer texels impossible at 256 on phones —
snapped fallback becomes normal, recorded decision), ArchitectureKit
density band, and the twin Python validators move with their family.
DONE 2026-12-26 (code team): `Assets/Core/ArtSpec.cs` (WorldPpu=256,
legacy 48/128, `SpriteArtSpec.SourcePpu` + world-size validation,
exact-conversion guard, Elyra declared 512x768 cell) wired into
`ElyraMetrics`/`IsoTileSpec` (256 tier 512x256)/`PixelPerfectCameraMath`
(WorldTexelScreenPixels) with zero runtime behaviour change — legacy
families stay at their SourcePpu until their art lands. Proof:
`ArtSpecSelfTests` in `Tools/run_self_tests.sh`, 27/27 suites green,
mutation (WorldPpu=128) fails 8 checks. Still owed per family:
loader `Sprite.Create` PPU + scale denominators (ProductionArt/
ArtSweepArt/ElyraPlaceholderSprite), ArchitectureKit density band,
twin Python validators — each moves with its art batch, not before.
Legacy stays wired until the candidate passes (rollback = manifest
swap back; no mass renames/GUID changes).

Manifest batch counts cover all copies (tiles 38 = 19 runtime + 19
source, etc.); batch sizes above are reachable runtime files.

## Proof so far

- [ran: `port_art_256.py inventory` → 1,068 PNG, 678 unique, 0 @256,
  manifest written]
- [ran: `port_art_256.py validate` → PASS]
- [ran: `port_art_256.py scaffold-tiles` → 19 scaffolds 512×256,
  exact-2× fidelity asserted per tile (downscale == source bytes)]
- [unproven: any native 256 re-author, in-engine screenshot, device
  FPS/thermal/memory — owed by pilot batch 1 + Elyra pilot]
