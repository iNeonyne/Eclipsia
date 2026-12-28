# Q-4 — Elyra + white shards cast-split prep (maker, 2026-12-27)

Status: **prep only, candidate**. Nothing live was edited or deleted.
Everything the integrator needs is in this folder; live integration is a
separate ticket (CAST256 doc order puts Elyra+shards last, after FX /
enemies / Maren / Alba, with independent QC side-by-side after).

Skills used: eclipsia-autonomous-studio, eclipsia_game_dev,
game_making_workflow. Source contract: `Docs/CAST256-DENSITY-SPLIT.md`
+ `Tools/split_cast256_sheet.py` + `ProductionArt.SplitSheetCell` (Nia pilot).

## Problem (recap, measured)

`CHAR_ElyraCHoodOff_Sheet_256` and `CRY_ElyraWhiteShards_Sheet_256` are
3072×6144 (8 rows × 6 cols of 512×768). Android importer cap
`maxTextureSize 3072` + ASTC 4×4 (format 48) caps the largest dimension,
so both import at half size on Android: cells 256×384, ~128 effective
PPU, not the locked 256. Editor cap 8192 hides this in screenshots.

## Parts produced (`parts/`, byte-verified)

Repacked row-major (`index = row*6 + col`, row 0 = S) into 6×4-cell
parts = 3072×3072, ≤ cap on both axes, zero padding. P0 = rows
S,SE,E,NE (index 0–23); P1 = rows N,NW,W,SW (index 24–47); local
col = col, local row = row mod 4.

| Part | Canvas | Bytes | SHA-256 (first 16) | Meta GUID |
|---|---|---:|---|---|
| CHAR_ElyraCHoodOff_Sheet_P0_256 | 3072×3072 | 2,359,070 | 95181aac1357a6a8 | 4eb421035926ba016944ccf583789a3a |
| CHAR_ElyraCHoodOff_Sheet_P1_256 | 3072×3072 | 2,307,419 | 4ff9303322a1ff2a | c751668e816732f34d88673b37b18182 |
| CRY_ElyraWhiteShards_Sheet_P0_256 | 3072×3072 | 164,092 | 1e2301c221ced979 | 314c17750187f7c38c7610b59566f4c2 |
| CRY_ElyraWhiteShards_Sheet_P1_256 | 3072×3072 | 164,092 | 1e2301c221ced979 | 27f4ad856015b1b0b07191d8993b2d00 |

Sources (read-only): body 4,677,011 B sha256 `424ef4ec37d9ef68…`,
shards 334,278 B sha256 `f0055db6d0c3842f…`.

- [ran: `python3 make_q4_parts.py` → VERIFY PASS] all **96 cells**
  (48 body + 48 shards) RGBA-byte-identical to source cells; canvases
  ≤3072; cloned metas keep Android cap 3072 / ASTC format 48 / PPU 256 /
  pivot (0.5, 0.1667); GUIDs use the live tool's deterministic formula
  keyed on the eventual Resources path (formula re-verified against the
  three live Nia part metas — exact match). Full record:
  `verification.json` (per-cell index/row/col/local mapping).
- Parts are byte-for-byte what `Tools/split_cast256_sheet.py <sheet>
  --cols 6` would write into Resources (same repack, PIL `optimize=True`
  save, meta transforms). Integrator may copy `parts/*` verbatim **or**
  re-run the live tool and diff — expect zero diff. Re-running the tool
  also registers manifests (see deltas below).
- Shard P0/P1 are byte-identical to each other — **expected, not a copy
  error**: all 8 direction rows of the shard source are pixel-identical
  (direction-invariant shards; verified row hashes). Metas still differ
  (GUID/name). Optional future saving: load one shard part for both
  halves (−9.0 MiB resident); not taken here — uniform contract first,
  and it would diverge from `ProductionArt.SplitSheetCell` naming.
- Memory honesty (CAST256 doc table): each sheet 18.0 MiB ASTC 4×4
  resident with both parts loaded at true 256 PPU (vs ~4.5 MiB capped
  at ~128 PPU); body+shards together 36.0 MiB. Parts load eagerly in
  `ElyraSprite.EnsureInitialized` (both parts, both layers) — she is
  always on screen, so no lazy-load win; budget it in the Ch.1 live set.

## ElyraSprite split-aware patch (`ElyraSprite.split.patch`)

Unified diff against live `Assets/Presentation/ElyraSprite.cs`;
[ran: `patch -p1 --dry-run` + apply on a pristine copy → applies clean,
result byte-identical to `ElyraSprite.patched.cs`]. Not compiled in
Unity here (no live edit; integrator compiles on frozen tree).

Changes, and only these:
1. `TryBuildFrames(path, cellW, cellH, ppu, pivotY)` →
   `internal static TryBuildSplitFrames(sheetPath)`: derives part stems
   `<stem>_P<n>_256` exactly like `ProductionArt.SplitSheetCell`
   (strip `_256`, insert `_P<n>`), loads both parts, slices
   index→part/local with the same row-major contract. Internal (not
   private) as the self-test seam — see SELF-TEST-SPEC.md.
2. Geometry validation per part: width divisible by 6, contracted
   512×768 cell aspect, full 4-row part height. Proportional PPU kept,
   so a smaller future cap downscales uniformly and preserves world
   size/pivot (at full import: exactly 512×768 @ 256 PPU, pivot
   (0.5, 128/768) — unchanged).
3. `DontUnloadUnusedAsset` on part textures + sprites (new for Elyra;
   mirrors ProductionArt's streaming-unload guard — current ElyraSprite
   lacks it, so this also closes a fake-null risk on cell streaming).
4. Failure semantics: body part missing/invalid → `_frames == null` →
   existing loud LogError, no fallback (unchanged contract, part named
   in the log). Shard part missing/invalid → **new** loud LogError,
   shard layer absent, body continues (today shard failure is silent;
   CAST256 contract says loud, no fallback to capped source).
5. Doc comment updated (split parts, source = authoring only).
   Untouched: rows/cols, RowForFacing, timing, flash, sorting, pivot,
   PPU, shard sorting offset. No identity/art change — exact cell crops.

## Integrator steps (live ticket, in order)

1. Copy `parts/*.png(.meta)` → `Assets/Resources/Production256/`
   (or re-run live splitter ×2 with `--cols 6` and diff vs `parts/`).
2. Append `registration-entries.json` entries: 4× `manifest_256.json`
   assets, 4× `asset_naming_manifest.json` newAssets. If the live tool
   registered instead, fix its two known deltas: manifest note hardcodes
   "loader ProductionArt split path" (wrong for Elyra — say ElyraSprite)
   and naming entries gain `pairId` (harmless; live Nia entries omit it).
3. Apply `ElyraSprite.split.patch`; add self-test per SELF-TEST-SPEC.md.
4. Validators: naming + `validate_ch1_art256.py`. Expect canvas-cap
   fails to still flag both **source** sheets until retirement (step 6)
   — truthful, same as Nia pilot. Parts must not add new fails.
5. Frozen-tree compile + Cast256/ElyraSplit self-tests + screenshot
   pass (all 8 directions, body+shards aligned, phone size), then
   independent QC side-by-side (identity sheet). Device proof (imported
   dims/format, FPS/thermal) under Neonyne's APK go — NOT RUN here.
6. Source retirement (separate, delete-gated): remove source PNG+meta
   from Resources + manifest/naming entries, keep one authoring copy
   outside Resources, teach `production256_scan.py` the parts contract,
   grep stems for references first. Until then sources double-ship
   from Resources (~5.0 MB PNG) but are never loaded by the patch.
   Note other referencers to check before retiring: validators/scan
   tools and any docs naming the source stems.

## Risks / open items

- NOT RUN: Unity compile, self-tests in-engine, screenshots, device
  import proof. Prep verdict is PASS for parts+patch-plan only.
- Resident memory +31.5 MiB vs capped import for body+shards at true
  density; ASTC 6×6/8×8 trial (CAST256 doc) is the lever if Ch.1 live
  set busts budget — judge from real captures, not here.
- Meta clone inherits source `spriteSheet` rect rewritten to
  3072×3072 by the tool's width/height substitution (same as Nia
  parts); runtime slicing is code-side, importer sprite rect unused.
- If live Elyra/shard sheets change before integration, re-run
  `make_q4_parts.py` — source hashes in `verification.json` are the
  staleness check.
