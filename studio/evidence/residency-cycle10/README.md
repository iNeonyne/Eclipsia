# Residency frozen-rerun attempt — cycle10 — 2026-12-28

Lane scope: read-only rerun only. No git add/commit/push, `workflows/`
untouched, no asset deletion/push, no engine import/export (would mutate
`.godot/`/`.import`). Source of D13 state:
`studio/evidence/d13-apply-cycle9/README.md` + `logs/04-audit-after.txt`
(11/15 PASS). Audit model: RGBA MiB = decoded w·h·4; **not** device VRAM.

Reproduce: `python3 game/tools/residency_audit.py` (logs 01, 02 — two runs).

## Verdict: audit FAIL 11/15 (unchanged from D13-after); G6 FAIL

| Measure | D13 cycle9 after | Cycle10 run1 | Cycle10 run2 |
|---|---:|---:|---:|
| Textures (.import) | 1,869 | 1,869 | 1,869 |
| Shipped | 570 tex / 934.78 MiB | 570 / 934.78 | 570 / 934.78 |
| Always | 907.60 | 907.60 | 907.60 |
| Briarford registry | 4.19 | 4.19 | 4.19 |
| Worst region | west_ch1 2.44 | west_ch1 2.44 | west_ch1 2.44 |
| **Worst resident** | **914.23** | **914.23** | **914.23** |
| All assets | 3,656.31 | 3,656.31 | 3,656.31 |
| Audit | 11/15 PASS, exit 1 | 11/15 PASS, exit 1 | identical output (except log header) |

Worst resident 914.23 MiB vs **80 hard (11.43×, +834.23 over)** /
**64 target (14.29×, +850.23 over)**. No drift since D13: every number
reproduced exactly. That is stability of the audit inputs, not a pass.

## Remaining FAILs (4/15) with owners

1. `worst_resident_le_hard` 914.23 vs 80 — owner: runtime streaming /
   cast per-state loading + ASTC/ETC2 decision (Q-10) + per-crystal
   default. Composition of always 907.60 (log 03): wired cast/enemy/boss
   516.00 (12 tex), Elyra body 141.00 (12) + baked shards 141.01 (13),
   detailed NPC 78.75 (204), UI 18.40 (174), models/other 9.88 (26),
   world 2.50 (8), characters/other 0.06 (1). Cast alone is 6.45× hard;
   Elyra alone 3.53× hard; NPC alone ~0.98× hard. No single lever closes
   this; D13 export-excludes are exhausted (already applied).
2. `worst_resident_le_target` 914.23 vs 64 — same owners as (1).
3. `shipped_page_le_2048` oversize_count=36, 798.00 MiB — owner: page-split
   paired with per-state/per-action loading (cast 12 pages/516.00,
   Elyra atlas 12/141.00, Elyra shards 12/141.00; log 03). Splitting
   alone saves 0 MiB (D13 README) and breaks whole-page contracts.
4. `duplicate_shipped_waste_le_2mib` dup_groups=52, waste=48.54 MiB RGBA
   (8.70 MiB file bytes), classes shared_canonical=14, ui_convention=91
   — owner: registry/UI dedupe (`tools/dedupe_atlas.py --apply` class
   fix; convention-referenced UI dupes have no safe export-exclude).

PASS (11): imports_found, pixel_lossless_mode0, pixel_mipmaps_off_2d
(0), model_mipmaps_on (121/121), nearest_filter,
etc2_astc_import_enabled, no_preview_capture_shipped (0),
no_missing_import_images (0), atlas_families_byte_identical (8 families),
streaming_resident_bounded (25/25), streaming_byte_budget_le_target
(64.0). Note the two streaming PASSes bound the region-streaming core
only; they do not make the always-resident character set resident-safe.

## Frozen enough? NO — not a frozen tree

- HEAD `6dff073a0a612b55d4e4bc957342e6c9b0c0ee6a` at start and end.
- Uncommitted (excl. this evidence dir): **671 → 672** entries
  (`git status --porcelain=v1 -uall`; logs 00/04). Default porcelain
  (untracked dirs collapsed): 551 at end. Breakdown at end: staged 173,
  unstaged 329, untracked 208 (MM/AM counted in both staged+unstaged);
  XY: ` M` 291, `??` 208, `A ` 97, `MM` 32, `M ` 38, `AM` 6.
- Tree **moved during the run**: +1 file appeared between snapshots
  (`?? studio/evidence/elyra-pixel-master-cycle10/validator-refs-cycle10.json`,
  another lane), none removed. So this cannot be called a frozen-tree
  rerun, and G6's frozen condition remains unmet.
- Audit inputs specifically were stable: relevant dirty set unchanged at
  117 (52 modified tracked `.import` = D13 mip flips, 63 untracked
  `.import` = exactly D13's 37 commit-ready + 26 excluded-set lists,
  verified set-equal, plus `game/export_presets.cfg` and
  `game/project.godot` modified; `residency_audit.py` itself clean),
  and run1/run2 outputs identical. The 914.23 / 11-of-15 result is
  trustworthy for the current audit-input set; it is not bound to a
  commit and will change when the integrator stages/commits or any lane
  touches shipped textures, `.import`, or export excludes.

## NOT RUN (honest)

Device VRAM / FPS / thermal / touch: NOT RUN — no device claim made.
APK rebuild/install: NOT RUN (read-only lane; D13 APK was moving-tree).
Autowork suite, Ch1 playthrough, FPS-equivalence 30/60/120, listening,
playtest, Neonyne look verdict (incl. EF9 mip sampling A/B): NOT RUN in
this lane. Therefore **G6: FAIL** (residency hard/target FAIL + tree not
frozen + truth-ladder items not rerun here).

## Logs

`logs/00-git-status-before.txt`, `00b-relevant-dirty.txt`,
`01-residency-audit-run1.txt`, `02-residency-audit-run2.txt`,
`03-breakdown.txt` (category composition via `residency_audit.collect()`),
`04-git-status-after.txt`. Nothing staged/committed by this lane.
