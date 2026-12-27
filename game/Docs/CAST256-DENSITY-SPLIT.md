# Cast256 Android density split — pilot + migration plan (2026-12-27)

Status: **candidate**. Pilot character (Nia) implemented end-to-end;
remaining 18 sheets not migrated. No art identity changed (parts are
exact cell crops). Gate 1A not passed; device proof still owed.

## Problem

19 cast/FX sheets in `Assets/Resources/Production256/` are
8 direction rows × 6/7/9 action cols of 512×768 cells
(3072/3584/4608 × 6144 px). Android importer cap is
`maxTextureSize 3072` + ASTC 4×4 (format 48). Unity caps the
**largest** dimension, so every sheet imports at half size:
cells 256×384, **~128 effective PPU, not 256**
(`Tools/validate_ch1_art256.py:canvas_cap_fails`, 19 fails).
Editor cap is 8192, so editor screenshots/self-tests hid this.

Options rejected as default:
- **Raise cap to 6144/8192**: many Android GPUs cap textures at
  4096; import would still downscale there, and resident memory
  doubles with no device proof. Needs device matrix proof first.
- **Accept 128 PPU**: contradicts the locked 256 PPU direction.
- **SpriteAtlas**: atlas pages face the same max-size cap; packing
  512×768 cells into ≤3072 pages is exactly this split, with less
  control over residency. Split parts keep Resources loading.

## Chosen contract

`Tools/split_cast256_sheet.py` repacks cells row-major
(`index = row*cols + col`, row 0 = S) into parts of at most
6 cell-cols × 4 cell-rows = **3072×3072 px**, so every part canvas
is ≤ the Android cap on both axes and imports unscaled.
Part stems: `<Sheet>_P<n>_256` (e.g. `CHAR_Nia_Sheet_P0_256`).
Loader: `ProductionArt.CharSpec.Split` → `SplitSheetCell`
(part = index/24, local cell = index%24, foot pivot
(0.5, 128/768), PPU 256 at full import; proportional PPU keeps
world size if a smaller cap ever downscales a part).
Missing/invalid part = loud LogError, no fallback to capped source.

Part counts: NPC 56 cells → 3 parts (24/24/8, last 3072×1536);
enemy/boss/FX 72 cells → 3 parts (24/24/24, zero padding);
Elyra + white shards 48 cells → 2 parts (zero padding).

## Pilot: Nia (`cast_nia`, Split = true)

- Parts `CHAR_Nia_Sheet_P0/P1/P2_256.png` (+ cloned metas, same
  Android ASTC/cap/PPU/pivot) in `Assets/Resources/Production256/`,
  registered in `manifest_256.json` (category
  `cast256-split-candidate`) and `Tools/asset_naming_manifest.json`.
- [ran: `python3 Tools/split_cast256_sheet.py CHAR_Nia_Sheet_256
  --cols 7` → VERIFY PASS] every one of the 56 cells byte-identical
  to the source sheet; all part canvases ≤ 3072; Android cap in
  each meta ≥ canvas. Effective density **256 PPU** (cell stays
  512×768; `Cast256SelfTests` now asserts rect 512×768 +
  pixelsPerUnit 256 for all 56 Nia cells — integrator to run in
  Unity on the frozen tree; not run here, ground integrator active).
- Source `CHAR_Nia_Sheet_256.png` retained (authoring source;
  canvas-cap validator still flags it truthfully). It double-ships
  from Resources until the retirement step below.
- Deleted in-scope exact duplicates (Neonyne delete go
  2026-12-27, md5-verified identical to Resources copies):
  `Assets/Presentation/Production256/CHAR_Nia_Sheet_P1_256.png`
  (1,083,765 B) + `.meta` (3,630 B),
  `Assets/Presentation/Production256/CHAR_Nia_Sheet_P2_256.png`
  (497,028 B) + `.meta` (3,630 B). A parallel dedupe removed the
  rest of the Presentation pair tree during this ticket; the
  splitter now writes/registers Resources only while that tree's
  manifest is absent. Naming validator: pilot parts registered
  (unregistered=[]); its 2 failing checks are the dedupe agent's
  not-yet-cleaned Presentation registrations, not this pilot.

## Memory (ASTC 4×4 = 1 byte/px, resident if all parts loaded)

| Set | Capped import (~128 PPU) | Split parts (256 PPU) |
|---|---:|---:|
| Nia (pilot) | 5.2 MiB | 22.5 MiB (padding 1.5) |
| NPC each (Maren/Alba) | 5.2 MiB | 22.5 MiB |
| Elyra / shards each | 4.5 MiB | 18.0 MiB (padding 0) |
| Enemy/boss/FX each (14) | 6.8 MiB | 27.0 MiB (padding 0) |
| **All 19 sheets** | **119.2 MiB** | **481.5 MiB** (padding 4.5) |

True density costs ~4× the capped residency — that is the honest
price of 256 PPU, and all-19-resident is not viable. Mitigations,
in order:
1. **Residency by need**: parts load on first cell use; FX parts
   only on attack/death. Never preload all cast. Chapter 1 live
   set (Elyra+shards+Nia+Maren+Alba+≤6 enemies) still needs a
   measured budget on device.
2. **ASTC block trial**: 6×6 → all-19 ≈ 214 MiB, 8×8 → ≈ 120 MiB
   (same residency as today's capped import, at full canvas).
   Pixel-art quality at phone size must be judged from real
   captures before adopting; FX/transparent-heavy sheets first.
3. **FX trim**: FX sheets are mostly transparent; trimmed cells
   or a shared FX atlas could cut most of their 27 MiB each.
4. **Unload policy**: `DontUnloadUnusedAsset` currently pins every
   touched part; revisit with streaming-cell residency.

## Migration plan (remaining 18 sheets)

Per sheet, one ticket-sized pass, integrator-owned:
1. `python3 Tools/split_cast256_sheet.py <SHEET> --cols <6|7|9>`
   (Elyra/shards 6, Maren/Alba 7, enemies/boss/FX 9) → VERIFY PASS.
2. Set `Split = true` on the CharSpec (FX: extend
   `CharacterFxFrame` to pass split; Elyra: same contract in
   `ElyraSprite.cs` for body + shard sheets).
3. Extend `Cast256SelfTests` 512×768@256 assertions to the key.
4. Run naming + art256 validators; canvas-cap fails should drop
   by one per migrated sheet once step 5 lands.
5. **Retire the source from Resources** (delete go on record
   2026-12-27 for replaced/verified files): remove source PNG+meta
   from `Assets/Resources/Production256/`, its manifest/naming
   entries, and teach `production256_scan.py` that a split sheet's
   runtime contract is its parts. Keep one authoring copy outside
   Resources. Verify no references (`grep` stem) before deleting;
   report path+size+hash proof per deletion.
6. ASTC 6×6/8×8 quality trial on FX + one enemy from real Unity
   captures at phone size; adopt per-family only on evidence.
7. Frozen-tree compile + Cast256SelfTests + screenshot pass, then
   device proof (imported dims/format, FPS/thermal) under
   Neonyne's APK go. Only then can density be called proven.

Order: FX sheets first (largest waste, trim opportunity), then
enemies/boss, then Maren/Alba, Elyra+shards last (identity sheet,
independent QC side-by-side after).
