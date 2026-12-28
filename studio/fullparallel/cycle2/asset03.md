# ASSET-03 orphan + UI dedupe (Studio Production, cycle2)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker only; independent QC owed. Ch1 NOT ready, Gate 1A 0/2.
No gameplay scripts/scenes, canon, GitHub/APK/publish touched.

## Verdict: PASS — residency 13/13, dup waste 1.98 → 0.41 MiB

| Check | Before | After |
|---|---|---|
| duplicate_shipped_waste_le_2mib | PASS 20 groups, 1.98 MiB RGBA, 0.06 MiB bytes | PASS 6 groups, 0.41 MiB RGBA, 0.01 MiB bytes |
| worst_resident | 37.15 MiB | 36.40 MiB (29.77+4.19+2.44) |
| all_shipped | 54.39 MiB / 342 | 52.83 MiB / 324 |
| textures total | 1298 | 1280 (−18) |

## Orphan verified then deleted

`assets/models/registry/shared/ch9_atlas_512.png` (+`.import`,
uid `ckmnxnjusisqy`): sha256 `0b9be240…fa2918` identical to keeper
`shared/ch3_ch9_atlas_512.png` (uid `bvbc8oepj4hix`). Project-wide
grep (name + uid, excl. `.godot/`): only its own `.import`. GLB uri
scan, 537 GLBs: 46 refs to `shared/ch3_ch9_atlas_512.png`, 0 to the
orphan. Deleted.

## UI dedupe: 17 deleted, references updated

All hash-identical to keeper, `.import` params equal (uid/path
aside), 128×128. `assets/ui/manifest.json`: 17 entries' `file`
repointed to keeper (ids/categories/sha256 unchanged; post-check
235/235 entries exist + sha match). Deleted (+`.import` each):
icons/icon_{sword,scythe,void}_locked → icon_skill_locked;
icons/icon_quest + inventory/tab_quest → markers/marker_quest
(code-referenced keeper); icons/icon_mobility → icon_dash;
inventory/tab_{bread,codex,herb,key} → icons/icon_*;
markers/marker_{danger,fast_travel,fast_travel_emissive,inn,
quest_emissive,trader} → icons/icon_*; icons/icon_shield →
icon_defense. Total deleted bytes incl. orphan: 52,628.

Aborted as ambiguous (kept): button primary/secondary ×5 states
(both convention-referenced — primary via theme + UiKit default,
secondary via dynamic `style_button(btn,"secondary")` in
dialogue.gd; script edit forbidden); locked skill/ult pair (both
in scenes/ui/ui_test.gd); panels inventory/skilltree/map
(export-excluded, zero shipped saving, semantic future panels).
These 6 groups = remaining 0.41 MiB waste.

Known stale metadata: `assets/ui/atlas/ui_atlas.json` (spright,
export-excluded, no runtime consumer) still lists 12 deleted
icon/marker sprite ids; atlas PNG/rects unchanged. Regenerate with
spright in a tooling ticket — not hand-edited (generated indexes).

## Proof

- Manifest saved pre-delete: `asset03-manifest.json` (18 records:
  path, keeper, sha256, uid, bytes, full `.import` text, manifest
  before/after). Post: deleted gone 18/18, keepers hash-ok 18/18,
  orphan grep 0 hits.
- Headless import: exit 0, 0 errors (first run).
- Boot `run 180`: exit 0, 0 errors, Briarford placed=127.
- `residency_audit.py`: 13/13 PASS, exit 0 (table above).

CHANGELOG: ASSET-03 delete orphan ch9_atlas_512 + 17 hash-identical
UI dupes (manifest repointed); dup waste 1.98→0.41 MiB RGBA,
residency audit 13/13 PASS.

## Rollback

From `asset03-manifest.json`: copy each keeper back to its `path`
(verify sha256), restore `.import` from `import_text`, restore
manifest `file` fields from `manifest_file_before`. Then headless
import + audit (expect 13/13, dup waste back to 1.98 MiB).

NOT RUN: APK/export read-back, device/FPS/touch, listening,
playtest, capture, Neonyne verdict, independent QC (owed),
spright atlas regeneration.
