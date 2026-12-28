# CAST8-05 per-crystal shard layer — cycle8 maker lane — 2026-12-28

Maker only; independent QC owed; look/device/playtest/listening
**NOT RUN**. No git add/commit/push, no `workflows/`, no asset
edits/creation. Inputs: `cast8dir-cycle3` CAST8-05 ticket +
`residency-cycle3` per-crystal lever (−141 MiB base / ~−188
with mips).

## Inventory (measured this lane)

- Metadata: `elyra_shard_forms.json` = 376 entries × exactly
  12 shards, v1 fields only (`i,x,y,rot_deg,scale`); v2
  `depth_band/variant/alpha/emissive/mirror_of` absent on all
  4,512 shards. 34 centres outside the 256×384 cell (baked
  sheet clipped them). Poses are identical across dirs for
  most actions (only walk varies by dir, 5 distinct f0 poses);
  consumed as authored, dir variation not invented.
- Single-crystal art **present in the current set**:
  `elyra_ch1/shards/crystal_shard_2d.png` 44×88 palette+tRNS
  (alpha extrema 0–255, 2,271/3,872 px transparent, alpha bbox
  38×85). The cast8dir audit's "no alpha channel" is the
  palette encoding; runtime alpha is real (verified by the
  layer's alpha check + headless test). Fallback candidate:
  `elyra_hd2d_8dir/crystal_shard_2d.png` 128×128 RGBA.
- Baked shard size parity: largest baked idle component
  17×38 px at metadata scale 1.1 → `BASE_HEIGHT_PX=34` at
  scale 1.0 (44×88 art displays ~17×34 px).

## What landed

- **New** `game/scripts/hd2d/per_crystal_shard_layer.gd`
  (`Hd2dPerCrystalShardLayer`): 12 `Sprite3D` crystals posed
  per action/dir/frame via `Hd2dShardMetadata.frame_specs()`
  (form assembly poses included — attack_dual/sword/scythe/
  ultimate/death poses differ and match metadata positions,
  in-plane `rot_deg`, scale). Manual screen-right/up/normal
  basis (locked iso camera) instead of billboard, which would
  drop the metadata rotation. Alpha-scissor, priority 0,
  tint/shaded/alpha-threshold/squash forwarded from controller.
- **Depth sorting per crystal is real geometry**: each crystal
  is offset along the camera normal (front + toward camera)
  so the scissor depth test occludes against the body plane;
  `sorting_offset` mirrors the same value. Depth is
  **derived, not authored** (v2 `depth_band` absent): authored
  band wins when present; assembled forms +0.05 m front;
  otherwise cell-y term + facing term (n ring all behind body,
  s ring splits lower-front/upper-back), clamped ±0.06 m.
- **Controller** (`elyra_hd2d_controller.gd`): per-crystal is
  the default (`per_crystal_shards=true`); baked sheet is the
  fallback flag and the automatic fallback if metadata/art is
  absent or unusable (`shard_mode` =
  per_crystal|baked|baked_fallback, `shard_status` names the
  cause). Live toggle swaps layers and loads/releases baked
  shard pages. `crystal_count()` counts the 12 nodes (main_3d
  gate unchanged). In per-crystal mode baked shard pages are
  never loaded/preloaded.
- **Tests** `game/tests/gdscript/test_cast8_05_per_crystal_shards.gd`
  (8 tests): inventory/art selection, 12-count over all
  12 actions × 8 dirs + all 376 entries, pose position/
  rotation/size vs metadata, form poses differ + out-of-cell
  unclipped, depth bands (n behind / s split / forms front /
  authored override), fallback (opaque texture, empty and
  11-shard metadata, missing pose), controller default +
  residency, baked flag + live toggle both ways.
- Existing suites adjusted minimally: residency suite pins
  the baked fallback flag (its 13-page/138 MiB contract);
  CAST8-03 shard assert now checks per-crystal mode instead
  of the hidden baked sheet's animation name.

## Residency (held-ref accounting, audit model, mips excluded)

| State | Pages | MiB |
|---|---:|---:|
| Baked resident (before) | 13 | 138.00 |
| Per-crystal resident | 8 (7 body + 1 crystal tex) | 75.01 |
| Baked all-loaded | 21 | 246.00 |
| Per-crystal, one attack loaded | 9 | — (body page only) |

The −141 MiB lever is the full baked shard set; resident-set
saving at boot is −63 MiB base (138→75), the rest is streamed
attack/ultimate/death shard pages that no longer load at all.
Device VRAM NOT RUN.

## Verification

Full Autowork suite headless (`autowork.log` in this dir):
**589 tests, 43,925 passing asserts, 0 failing, exit 0.**
First run had 16 failing asserts, all in the new CAST8-05
suite (test assumed the ch1 crystal art would be rejected for
no alpha; runtime alpha is real) — expectations corrected to
the measured inventory, rerun green. No other suite regressed.

## Honest status / open

- Look: **NOT RUN** — one uniform crystal variant replaces
  baked per-frame shard art; unclipped attack reach and the
  derived depth split are visual changes for Neonyne's verdict.
  Baked fallback flag reverts instantly.
- Depth bands and dir behaviour are derived rules until an
  approved v2 metadata pass authors `depth_band`/`variant`;
  metadata poses themselves barely vary by dir.
- Manual orientation assumes the locked iso camera yaw
  (`set_screen_right()` is the re-pose seam if it changes).
- QC owed (maker ≠ QC). Capture (n-dir countable 12) NOT RUN.
