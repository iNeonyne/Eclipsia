# ASSET-02 APPLY — dedupe_atlas --apply (Studio Production, cycle2)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker only; independent QC owed. Ch1 NOT ready, Gate 1A 0/2.
Playbook 41 §7.3/§13. Asset tree only; no code/scenes/canon touched.

## Verdict: PASS — residency audit 12/13 → 13/13

| Check | Before | After |
|---|---|---|
| duplicate_shipped_waste_le_2mib | FAIL 94 groups, 273.41 MiB RGBA, 11.70 MiB bytes | PASS 20 groups, 1.98 MiB RGBA, 0.06 MiB bytes |
| model_mipmaps_on | PASS 0/783 unmipmapped | PASS 0/119 (denominator shrank by dedupe) |
| worst_resident | 51.77 MiB | 37.15 MiB (30.52+4.19+2.44) |
| all_shipped | 325.83 MiB RGBA / 1006 textures | 54.39 MiB / 342 |
| textures total | 1962 | 1298 (−665 sidecars, +1 canonical) |

## Applied exactly as dry-run verified

Pre-apply manifest saved first:
`studio/fullparallel/cycle2/asset02-manifest.json` (1.58 MB: 75
canonicals, 514 GLBs with before-hash/size + image→uri map, 665
sidecars with hash, keeper, and full `.import` text). Verification
before apply: **all 665 deletion candidates hash-identical to their
keeper, 0 mismatches**; 74/75 canonicals pre-existed with matching
disk hash, 1 created (`shared/ch3_ch9_atlas_512.png`, bytes identical
to orphan `shared/ch9_atlas_512.png` — all 46 GLBs use the ch3_ch9
name). No group aborted.

`tools/dedupe_atlas.py --apply`: glbs=537 **rewritten=514** to
`shared/` uri refs, canonical=75, **sidecars_deleted=665** (+665
`.import` companions), **glb_bytes_saved=11.70 MiB**; sidecar bytes
removed 12,227,921. Post-check vs manifest: sidecars gone 665/665,
canonicals hash-ok 75/75, GLB sizes exact 514/514, embedded images
left 0, uri refs resolve 665/665, missing 0.

One fix beyond the script: the newly created canonical imported with
`mipmaps/generate=false` (Godot default); set to `true` in its
`.import` to match all 74 sibling canonicals (Playbook 41 §7.3).

## Proof

- Headless reimport #1: exit 0; exactly 665×2 UID errors = deleted
  sidecars in stale UID cache. Reimport #2: exit 0, **0 errors**.
- `residency_audit.py`: **13/13 PASS**, exit 0 (table above).
- Boot (`run 180`): exit 0, 0 errors, Briarford models placed=127.
- Playthrough spot check: exit 0, `PLAYTHROUGH PASS`, 0 errors.

## Residual / follow-up ticket

Dup waste 1.98/2.00 MiB passes with thin margin: 1.0 MiB is the
orphan pair `shared/ch9_atlas_512.png` vs `shared/ch3_ch9_atlas_512.png`
(same bytes; ch9 referenced by nothing), rest UI convention dupes
(42 files/19 groups). Deleting the orphan was forbidden here
(not a sidecar); needs coordinator go → waste ≈0.98 MiB. UI dedupe
ticket from ASSET-01 still stands for margin.

CHANGELOG: ASSET-02 dedupe_atlas --apply: 514 GLBs → shared/ uri
refs, 665 hash-identical sidecars deleted, −11.70 MiB GLB bytes,
residency audit 13/13 PASS (dup waste 273.41→1.98 MiB RGBA).

## Rollback

From `asset02-manifest.json`: copy each sidecar's keeper canonical
back to its `path` (hash-identical, verify sha256), restore its
`.import` from `import_text`; delete created
`shared/ch3_ch9_atlas_512.png(.import)`. GLBs: inverse-rewrite per
manifest image map (re-embed keeper bytes as bufferView, drop uri)
or restore the 514 listed GLBs from backup; verify `sha256_before`.
Then headless reimport + audit (expect 12/13, dup FAIL 273.41).

NOT RUN: APK build/export read-back, device/FPS/touch, listening,
playtest, Neonyne verdict, independent QC (owed), capture.
