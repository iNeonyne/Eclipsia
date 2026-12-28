# D13 residency APPLY — cycle9 — 2026-12-28

User approved 2026-12-28 14:43: shipping set + export-excludes /
`.import` / mipmap / page-split incl. asset-adjacent commits needed
for residency. NOT approved: asset deletion / LFS / history / force /
APK send — none done. No git add/commit/push/rebase (integrator owns
staging); `workflows/` untouched. **Maker only — independent QC owed.**

Reproduce: `python3 studio/evidence/d13-apply-cycle9/analyze_refs.py`
(log 02), `apply_d13.py` (log 03, idempotent, asserts no
runtime-referenced texture matches a new exclude),
`python3 game/tools/residency_audit.py` (logs 01 before / 04 after).

## Headline (audit model, RGBA MiB = decoded w·h·4)

| Measure | Before | After | Δ |
|---|---:|---:|---:|
| All shipped | 2,084.41 (913 tex) | **934.78 (570 tex)** | **−1,149.63** |
| Audit worst resident | 2,063.85 | **914.23** (always 907.60 + briarford 4.19 + west_ch1 2.44) | −1,149.62 |
| Residency audit | 8/15 PASS | **11/15 PASS** | +3 |
| Debug APK (local only, not sent) | 259,981,166 B (248 MiB, apk-cycle3) | **145,944,783 B (139.2 MiB)**, 2,866 entries, export exit 0 | **−114.0 MB / −43.8%** |
| Mip overhead est. on shipping 2D | ~94 MiB (Elyra atlas+shards) | **0** (mips off, below) | −94 est. |

**G6: FAIL (honest, unchanged verdict).** Worst resident 914.23 vs
80 hard / 64 target. Excludes were hygiene, exactly as cycle3 §4
warned; the remaining bound is the *wired* shipping set (Elyra
body+shards 282, wired cast/enemy/boss 516, detailed NPC ~85.5,
registry/UI rest). Runtime residency still needs the code-streaming
(already partly landed by other lanes) + per-crystal + ASTC path.
Device/FPS/thermal/playtest/listening: **NOT RUN**. APK built on a
moving tree (integrator + other lanes concurrent) — size proof only,
not a frozen-tree artefact. SHA-256
`44db40c9f7e5a0cdd02faa8dc39da770aee9345763616427d15f3474ba4984f8`;
do not commit the APK/`.idsig` in this dir.

## Deviation from cycle3 waterfall — cast gens are now WIRED

Cycle3 §4 assumed cast8dir/core8dir/enemy/boss unwired (−630 −93).
Fresh reference scan (log 02; scripts+scenes, `.tres` expanded,
dynamic Elyra `PAGE_DIR` pages added) shows the integrator's staged
code now wires them, so excluding them would break the shipping
game. **Kept (referenced, 516.00 MiB):** alba/maren/nia
`*_cast8dir_atlas` (3×30, `npc_sprite_layer.gd:152-158`), 8 enemy/boss
`*_core8dir_atlas` (4×72 + 4×30, `enemy_sprite_layer.gd:93-107`),
`corrupted_remnant_boss_phases_atlas` (18, ibid:129). Also kept:
`elyra_hd2d_8dir/crystal_shard_2d.png` (0.06, crystal_field +
per_crystal), Elyra `elyra_ch1/atlas+shards` pages (dynamic
`PAGE_DIR`, controller:63,278-279 — scan initially read them
unreferenced; they are the shipping set).

Excluded instead, all verified unreferenced: cast `*_idle8dir_atlas`
×11 (132.00), plain `*_atlas` ×11 + `telegraphs_atlas` (86.25;
npc_sprite_layer comment: old `<id>_spriteframes` sets no longer
referenced), plus their `.tres` so no broken resource ships.

## Exact preset diff

`game/export_presets.cfg` `exclude_filter`: 35 patterns appended
(full diff log 05; nothing removed/reordered):

```
*assets/characters/elyra_ch1/elyra_ch1_preview.png
*assets/characters/elyra_ch1/elyra_ch1_engine_capture.png
*assets/characters/elyra_hd2d_volume/*
*assets/characters/elyra_lane3_256/*
*assets/characters/elyra_hd2d_16dir/*
*assets/characters/elyra_hd2d_8dir/elyra_*.png
*assets/characters/elyra_ch1/emissive/*
*assets/characters/elyra_ch1/shadow/*
*assets/characters/elyra_ch1/rig_layers/*
*assets/characters/cast_ch1/*_idle8dir_atlas.png
*assets/characters/cast_ch1/*_idle8dir_spriteframes.tres
*assets/characters/cast_ch1/telegraphs_atlas.png
*assets/npc_detailed_ch1/sprites_y368/*_8dir_atlas_256x384.png
*assets/characters/cast_ch1/{alba,maren,nia,banner_warden,battlefield_brute,corrupted_remnant_boss,grave_mite,husk_runner,pool_acolyte,remnant_soldier,standard_remnant}_atlas.png   (11 patterns)
*assets/characters/cast_ch1/{same 11}_spriteframes.tres
```

Per-pattern hit (log 03, shipped textures): previews/capture 2 tex
34.43 (+4 more inside 16dir) · volume 58/141.06 · lane3 65/24.06 ·
16dir 53/287.82 · 8dir-alt 48/120.00 · emissive 12/141.00 · shadow
12/141.00 · rig_layers 64/24.00 · idle8dir 11/132.00 · plain cast +
telegraphs 12/86.25 · npc dup 8dir atlases 6/18.00.
**Total 343 tex / 1,149.63 MiB. No files deleted** — everything stays
in tree, re-includable by removing a pattern when a set gets wired.

APK read-back (log 07): zero entries for every excluded probe
(volume/lane3/16dir/emissive/shadow/rig/idle8dir/preview/capture/
telegraphs/npc-8dir-dup); shipping probes present (cast8dir,
core8dir, boss phases, Elyra body/shards, crystal_shard_2d — the
only `elyra_hd2d_8dir` entry left is its `.import`).

## Mipmap policy (applied, 52 tracked `.import` files, 1 line each)

- **Off** (`mipmaps/generate=true→false`): all 49 mipmapped 2D pages
  (elyra_ch1 atlas 12 + shards 13 + emissive 12 + shadow 12; log 03).
  Shipping-set saving ≈94 MiB mip overhead est. (282/3); audit
  `pixel_mipmaps_off_2d` FAIL→PASS. Cast/NPC pages already had mips
  off while sampling `LINEAR_WITH_MIPMAPS`, so Elyra now matches the
  existing shipping behaviour; EF9 sampling/look A/B still NOT RUN —
  Neonyne look verdict owed before this is called visually final.
- **On** (`false→true`): 3 model textures
  (`briar_building_atlas_640`, `briar_building_emission_640`,
  `ground_detail_grass_bright_512`); audit `model_mipmaps_on`
  FAIL→PASS.
- Reimport happened implicitly during the export proof; `.godot/`
  churn is untracked. Integrator stages the 52 `.import` edits.

## `.import` sidecars (63 untracked, left in tree for integrator)

Audit `no_missing_import_images` PASS (0 missing) before and after.
Classified against the new excludes:

- `import-commit-ready.txt` — **37 shipping sidecars to commit**:
  11 wired cast atlases (cast8dir×3 + core8dir×8), 12 npc portraits,
  14 npc_guard_captain frame pages. Without these, a cold import
  regenerates them (and the audit bound jumps, cycle3 §3).
- `import-excluded-set-do-not-commit.txt` — **26 excluded-set
  sidecars** (25× elyra_hd2d_16dir, 1× npc 8dir dup atlas): leave
  untracked / gitignore candidates; committing them re-ships nothing
  (export-excluded) but bloats the repo and re-arms the audit trap
  if patterns are ever dropped. Not deleted (no deletion approval).

## Page-split: none applied — evidence says it does not help here

Oversize shipped fell 72→36; all 36 remaining are wired shipping
pages (Elyra atlas/shards 24× 1024×3072-ish, cast 11, boss phases 1;
audit `shipped_page_le_2048` still FAIL). Splitting saves **0 MiB**
(cycle3 §3) and buys granularity only where per-action/per-state
loading exists. It does not: enemy/cast layers load whole
SpriteFrames `.tres`; Elyra controller code-builds from whole pages
via `PAGE_DIR` + `PAGE_ALIAS` + damage-page path contract — splitting
breaks those contracts mid-integration for no residency gain.
Revisit only paired with per-state cast loading or ASTC re-export
(cycle3 §5c), on a frozen tree, with QC. Duplicate waste likewise
remains 48.54 MiB (was 123.60): in-set attack/shard aliasing is
already code-side (`PAGE_ALIAS`), registry shared/UI dupes are
convention-referenced — no safe export-exclude (audit comment).

## Remaining audit FAILs (4/15)

`shipped_page_le_2048` (36 wired pages, above) ·
`worst_resident_le_hard` 914.23 vs 80 · `worst_resident_le_target`
vs 64 · `duplicate_shipped_waste_le_2mib` 48.54. Next levers are
not D13-config: ASTC/ETC2 (Q-10 decision), per-crystal default
removing baked shards from residency, cast per-state streaming,
device measurement. **G6 FAIL.**

## For the integrator (staging list, nothing staged by this lane)

1. `game/export_presets.cfg` (35 appended patterns).
2. 52 modified tracked `.import` (mip flips; `git diff --stat`).
3. 37 untracked shipping `.import` in `import-commit-ready.txt`.
4. This evidence dir minus `Eclipsia-debug.apk{,.idsig}`.
5. Do NOT stage the 26 in `import-excluded-set-do-not-commit.txt`.
Note: concurrent lanes changed other files during this lane (logs
00 vs 08: READMEs, GATE-MAP, other evidence dirs, 3 generated
`.uid` beside staged scripts) — not this lane's; verify before
staging. Independent QC owed on all of the above (maker ≠ QC).
