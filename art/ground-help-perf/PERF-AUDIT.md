# Ground performance / texture-memory audit — help agent 2 of 3

Snapshot: **2026-12-27 01:09 UTC** (04:09 Asia/Damascus). Read-only on
`~/workspace/Eclipsia`; the ground integrator was actively integrating
during the audit. Headline numbers were rechecked at the end of the
audit window and were unchanged (378 Ground PNGs, atlas file mtime
01:02 UTC, 379 GUID lines). Anything the integrator lands after this
snapshot invalidates the counts below — re-run before acting.
Candidate art throughout; strictly-final stays 10 HD props; Gate 1A
not passed. No files edited, no build/APK/publish/push.

Skills followed: `eclipsia_game_dev`, `level_design` +
`ground-terrain-design.md` (atlas by family, merge/instance ground
detail, budget per cell, prove renderer counts), `game_making_workflow`
(independent reviewer, disjoint scope).

## Headline verdict

Ground texture memory is **not a crisis** — unlike cast256, there is
**no canvas-over-cap downscale** and the whole 378-tile set is ~21 MiB
resident at its current ASTC 6×6 setting. The real costs are
**duplication** (atlas pages + loose Resources tiles both ship),
**atlas page waste** (diamond tiles are ~50% transparent; rectangular
packing wastes ~35% over the tiles' own ASTC size), and **residency
granularity** (one atlas for the whole West means the full set loads
for any area). Renderer count is already solved by the merged-mesh
design, provided the atlas stays packed.

## Measured: ground texture sets on disk

| Set | PNGs | Canvas | Disk | Android meta | PPU | Mips |
|---|---:|---|---:|---|---:|---|
| `Resources/Production256/Ground/` | 378 | all 512×256 | 15.69 MiB | max 2048, fmt 50 = ASTC 6×6 (all 378) | 256 | off |
| `Resources/Production/Tiles/` (legacy/env) | 78 | 74× 512×256, 4× 256×128 | 1.02 MiB | max 2048, ASTC 6×6 | 256 | off |
| `Resources` `TIL_*` (all folders) | 90 | 86× 512×256, 4× 256×128 | 1.83 MiB | max 2048, ASTC 6×6 | 256 | off |
| `Resources/Production/tile_hd_*.png` (legacy) | 20 | 256×128 | 0.49 MiB | max 2048, fmt 48 = ASTC 4×4 | 128 | off |

ASTC enum verified against `Docs/CH1-ENV-VFX-256-INTEGRATION.md`
(4×4=48, 6×6=50). All ground metas: `isReadable: 0`, mipmaps off
(correct for point-filtered pixel art at fixed camera; no +33% mip
tax), Default platform format Automatic (-1), Android override ASTC.

**Canvas-over-cap check: 0 violations in every ground set.** Largest
canvas dimension is 512 vs a 2048 cap. The cast256 failure mode
(6144-high sheets halved by a 3072 cap) does not exist here; ground
density on Android really is 256 PPU.

## Atlas state

`Resources/Production256/GroundAtlas.spriteatlas` exists (58,915 B,
mtime 01:02 UTC): **378 packables** (one per Ground tile), padding 8,
rotation off, tight packing off, variant multiplier 1, Android
platform override **ASTC 6×6, maxTextureSize 8192**, Default
RGBA32/8192, `generateMipMaps: 0`, sRGB on. `ProductionArt.Ground256`
resolves atlas-first, then loose `Production256/Ground/<name>`, then
contract/legacy aliases — so the atlas is the intended runtime path
and loose tiles are fallback.

Page estimate (Unity page layout not inspected in-editor; shelf-pack
arithmetic at 512+8 × 256+8 per tile): a 4096² page holds ~105 tiles
→ **4 pages**; an 8192² page holds ~465 → **1 page**. Either way the
padded page area is 67.1 Mpx vs 49.5 Mpx of tile canvas.

## Resident-memory model (all ground tiles loaded)

378 tiles × 512×256 = 49.5 Mpx.

| Format | Unpacked tiles | Atlas pages (67.1 Mpx) |
|---|---:|---:|
| RGBA32 (editor/Default) | 189.0 MiB | 256.0 MiB |
| ASTC 4×4 (8 bpp) | 47.3 MiB | 64.0 MiB |
| ASTC 5×5 (5.12 bpp) | 30.2 MiB | 41.0 MiB |
| **ASTC 6×6 (3.56 bpp) — current Android** | **21.0 MiB** | **28.4 MiB** |
| ASTC 8×8 (2 bpp) | 11.8 MiB | 16.0 MiB |
| ASTC 10×10 (1.28 bpp) | 7.6 MiB | 10.2 MiB |

Per-area reality check: one West area/zone only touches a subset of
materials. At ASTC 6×6 unpacked, 40 tiles = 2.2 MiB, 80 = 4.4 MiB,
120 = 6.7 MiB — but **the single atlas defeats subset residency**:
loading the atlas for Briarford loads marsh, snow, corruption and
every transition family too (28.4 MiB). That is affordable once, but
it scales badly if later regions add their own 300+ tiles to the same
atlas, and an 8192² page is a compatibility risk on lower-end GPUs
(many support 8192, some cap at 4096 — Unity would split pages, so
the failure mode is more pages, not a crash; still, cap the atlas at
4096 deliberately rather than discovering it per-device).

Alpha occupancy: mean 44.5%, median 50% (the diamond). Decals are
1–5% opaque. Rectangular packing therefore stores roughly half
transparent texels; that is inherent to diamond tiles unless the
merger learns trimmed UVs (see optimisation 3).

## Duplication findings

1. **Atlas + loose tiles both ship.** All 378 source PNGs live under
   `Resources/`, so they are included in the build *and* baked into
   atlas pages. Runtime loads the atlas; loose textures load only on
   atlas miss/alias fallback. Build-size cost ≈ the ASTC size of the
   loose set (~21 MiB before build compression) for insurance that
   the contract tests should make unnecessary.
2. **59 exact-duplicate files inside Ground** (55 SHA-256 groups):
   e.g. `decal_corruption_front_{e,n,s,w}_a` are byte-identical,
   `ground_cobble_*` == `ground_road_regional_*`,
   `decal_road_edge_local_*` == `decal_road_edge_regional_*`.
   Unique tiles = 319; deduped ASTC 6×6 = 17.7 MiB unpacked
   (**−3.3 MiB**, and −59 atlas slots). Some duplicates are
   directional names for identical art — the flip/alias system in
   `GroundField.ContractAliases` already exists for this; identical
   bytes under 4 direction names is pack waste, not variation.
3. Legacy sets (`Production/Tiles` 78, `tile_hd_*` 20, `TIL_*` 90
   across Resources, plus Presentation twins inventoried by the
   earlier organise pass) still ship and still load as fallback.
   Their combined ASTC residency is small (~5 MiB if all loaded) but
   they are the reason fallback paths stay alive; retire per family
   as 256 coverage is proven, via the delete gate.

## Repetition / variant counts per material

140 families across 378 tiles. Bases are healthy: most `ground_*`
materials have 3–4 variants (grass/cobble/marble/road_regional 4;
ash/cleansed/corrupted/dirt/ford_gravel/marble_cracked/mud/packed/
road_local/road_service/rock/scree/silt/water_deep/water_shallow 3;
field/grass_dry/graves/marsh_pool/road_desire 2). Transitions
dominate the count: ~35 `trans_*` families × 3–8 pieces (edge ×4
directions, convex/concave, `_es` singles) — that is the autotile
contract working as designed, but it is also where dedupe/flip
reduction pays most. Roads: 4 classes × (straight 4 + corner/end/
tee/cross) ≈ 40 tiles. Decals/skirts/trims ≈ 60 tiles, mostly
1–5% opaque — the worst texel efficiency in the set.

Variant budget guidance: 3–4 base variants per material is the right
band (repetition budget per camera view in ground-terrain-design);
do not grow bases past 4 without cutting a transition family.
Snow (3) and other non-West families are paying residency for
Chapter 1 — candidates for a later-region atlas.

## Renderer / merged-mesh implications (code inspection)

- `GreyboxLevelBuilder.GroundMerger` groups quads by
  **texture × sorting order × 32×32 chunk**; one group = one
  MeshRenderer/draw. With the atlas packed, a cell costs ~1–2 ground
  groups per sorting layer (ground −1000, decals/tufts −999) instead
  of one renderer per tile (~10k in a 3×3 ring vs the 2000 budget,
  per code comments). Unpacked, the same code measured ~4050 groups
  West-wide vs 180 legacy — **the atlas is load-bearing for the
  renderer budget, not an optimisation nicety.** Flush warns above
  64 groups/cell.
- Grass tufts and decals merge into the same mesh (extra texture
  group per chunk for tuft art), no per-tuft renderers. Good.
- Mesh memory: 4 verts + 2 tris per quad, vertex colours, UVs.
  A full 128×128 West ground layer = 16,384 quads ≈ 65k verts
  (~2–3 MiB CPU+GPU per resident copy) before decals/tufts/terraces;
  per 32×32 cell ≈ 1k quads. Streaming residency (≤13 cells) keeps
  this bounded; cell unload destroys runtime meshes. No issue found.
- `GroundSampler` memoises material/band per cell per job — build
  cost is one `TileKeyFor` per cell, not nine. No per-frame ground
  cost beyond draws.
- Risk: every additional atlas page is another texture group per
  chunk × sorting. 4 pages × 2 sorting layers × 9–13 resident cells
  ≈ 72–104 ground draws — fine. 18 pages (if max size were 2048)
  would be ~300+ — keep page size ≥4096.

## Ranked optimisations (estimates, integrator to implement)

1. **Move loose Ground sources out of `Resources/` once atlas
   contract tests pass** (keep them as packables from a non-Resources
   folder; delete the loose-Resources fallback path or keep it
   editor-only). Saves ~21 MiB build size (ASTC terms) and removes
   the double-ship. Needs Neonyne delete/move gate for the folder
   move; zero runtime change if atlas coverage is proven first.
2. **Dedupe the 59 byte-identical tiles** via contract aliases
   (directional decals, cobble==road_regional, road-edge
   local==regional). −3.3 MiB resident, −59 atlas slots; may drop
   the atlas from 4 pages to 3 at 4096² (−7.1 MiB page area).
3. **Split the atlas by residency family** — West-core (grass/dirt/
   road/cobble/marble/transitions in use) vs branch/seasonal
   (snow, marsh, corruption-front, graves) — or per-region atlases
   from Chapter 2 on. Keeps any one area's ground residency near
   7–14 MiB instead of 28.4 MiB and stops atlas growth coupling
   regions. Cost: +1 texture group per chunk for split families
   actually on screen; negligible.
4. **Cap atlas page size at 4096** in platform settings (from 8192)
   for device compatibility predictability; same total page area at
   current tile count (4×4096² = 1×8192²), more texture groups but
   bounded (see renderer math). Verify on device before/after.
5. **ASTC block choice per family**: keep 6×6 for bases/transitions
   (current, artifacts below pixel-art threshold per env256 doc);
   trial **8×8 for decals/skirts/trims** (mostly transparent, low
   detail): ~60 tiles, 3.3 → 1.9 MiB unpacked. Do not go 4×4 for
   ground — doubles residency for no visible gain at phone size.
   Any change needs the on-device ASTC visual check already owed.
6. **Trim-aware packing (bigger change, later)**: teach
   `GroundMerger.AddSprite` to use trimmed sprite rects + offset
   (it already reads `textureRect`; the quad is full-bounds today)
   and enable tight packing. Diamond tiles are ~50% transparent, so
   page area could roughly halve (28.4 → ~15 MiB at 6×6). Risk:
   pivot/UV bugs at seams; only with fixed-camera seam proof.
   Decals (1–5% opaque) benefit most.
7. **Variant budget enforcement in the validator**: bases ≤4,
   transitions must declare flip/alias coverage, byte-identical
   tiles fail QC (extend the canvas-cap validator added in the
   organise pass). Prevents silent regrowth.
8. **Retire legacy ground sets per family** (`tile_hd_*`,
   `Production/Tiles`, Presentation twins) as 256 coverage is
   proven, through the delete gate: ~5 MiB residency + build size,
   and it kills the fallback paths that keep duplication alive.

## What was not checked

- Actual atlas page count/layout in Unity (no editor import run;
  integrator active). Page math is shelf-pack estimate.
- On-device ASTC quality, FPS, thermal — device proof still owed,
  needs Neonyne's APK go.
- Build-size delta in a real APK/AAB (no build made).
- Whether every one of the 378 contract names is reachable from
  `GroundField.Resolve` on the West map (dead-tile count unknown;
  a reachability sweep would sharpen optimisation 1/3 numbers).
