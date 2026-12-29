# Old 3D assets list — 2026-12-29

Decision list only. **Nothing deleted, moved or archived.**

## Summary
- Total 3D files: **1045** / **711.8 MiB**
- By extension (count, MiB): {'.glb': (935, 391.1), '.blend': (83, 243.1), '.obj': (5, 16.6), '.blend1': (22, 61.0)}
- By location (count, MiB): {'art': (508, 666.5), 'game runtime': (537, 45.2)}
- By category (count, MiB): {'elyra/character': (193, 598.0), 'other': (380, 61.4), 'building/set-piece': (215, 33.2), 'prop/furniture': (50, 7.2), 'terrain/ground': (173, 9.3), 'weapon': (2, 0.2), 'vegetation': (32, 2.4)}
- By decision (count, MiB): {'REVIEW - non-runtime but doc-referenced': (142, 389.7), 'ARCHIVE CANDIDATE - zero-reference, non-runtime': (79, 192.1), 'ARCHIVE CANDIDATE - duplicate, non-runtime': (10, 56.7), 'RISKY - referenced/runtime, keep': (814, 73.3)}
- Runtime-referenced (basename/path in game code/scenes/data/import): **814**
- Zero-reference non-runtime: **83**
- Duplicate groups/files/extra-copy MiB: **20 / 40 / 31.4**
- Elyra/character: **193 files / 598.0 MiB**

Reference check is basename/path text search; load-by-convention/catalog-id assets can be missed, so game/ files are never marked safe. Catalog files excluded from doc-reference check.

## Recommendation
1. Archive first only ARCHIVE CANDIDATE rows (duplicate or zero-reference, non-runtime), after user picks scope. For duplicates, archive extra copies only — never every copy in a group (extra-copy total 31.4 MiB).
2. REVIEW rows: doc-referenced art/studio — archive only if superseded.
3. CAUTION game/ unreferenced: verify catalog/load paths + run suite/route before any move.
4. RISKY referenced/runtime: keep.

## Top 25 largest
| MiB | Path | Location | Category | Refs | Decision |
|---:|---|---|---|---|---|
| 12.85 | art/vroid-elyra-base/elyra_v9_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 11.14 | art/vroid-elyra-base/darkness_imported.blend | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 11.10 | art/vroid-elyra-base/hair/elyra_hair_v8_slick_full.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 11.05 | art/vroid-elyra-base/elyra_v10_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.93 | art/vroid-elyra-base/elyra_v9_gameplay.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.77 | art/elyra-anim-cycle1/elyra_anim_cycle1.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.75 | art/elyra-vroid-parallel/integrated/elyra_vroid_integrated.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.37 | art/elyra-merged-cycle1/elyra_merged_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.12 | art/vroid-elyra-base/elyra_v3.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.00 | art/vroid-elyra-base/elyra_dialogue.glb | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 10.00 | art/vroid-elyra-base/elyra_v4.glb | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 9.85 | art/vroid-elyra-base/elyra_v2.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.44 | art/vroid-elyra-base/elyra_vroid_base.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.38 | art/elyra-tripo-h25/fixed/elyra_h25_facefixed.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.27 | art/elyra-vroid-parallel/integrated/elyra_vroid_integrated.blend | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.14 | art/elyra-lineage/elyra_lineage_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.14 | art/vroid-elyra-base/elyra_v10_gameplay.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 8.94 | art/vroid-elyra-base/hair/elyra_hair_v1_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.94 | art/vroid-elyra-base/hair/elyra_hair_v2_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v3_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v4_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v5_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v6_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v7_full.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 8.77 | art/elyra-merged-cycle1/elyra_merged_gameplay.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |

## Top archive candidates
| MiB | Path | Location | Category | Refs | Decision |
|---:|---|---|---|---|---|
| 11.14 | art/vroid-elyra-base/darkness_imported.blend | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 10.00 | art/vroid-elyra-base/elyra_dialogue.glb | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 10.00 | art/vroid-elyra-base/elyra_v4.glb | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 8.94 | art/vroid-elyra-base/hair/elyra_hair_v1_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.94 | art/vroid-elyra-base/hair/elyra_hair_v2_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v3_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v4_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v5_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v6_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.73 | art/stone-stairs-3d/west_stone_steps_3d_textured.obj | art | other | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.23 | art/vroid-elyra-base/elyra_v9_gameplay.blend1 | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.23 | art/vroid-elyra-base/elyra_v9_textured.blend1 | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.20 | art/vroid-elyra-base/base_female_imported.blend | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.00 | art/vroid-elyra-base/elyra_vroid_base.blend1 | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 6.25 | art/elyra-anim-cycle1/elyra_anim_cycle1.blend | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 6.25 | art/elyra-anim-cycle2/elyra_anim_cycle2.blend | art | elyra/character | runtime=False doc=False dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 6.22 | art/vroid-elyra-base/elyra_v10_gameplay.blend1 | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 6.22 | art/vroid-elyra-base/elyra_v10_textured.blend1 | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 6.07 | art/vroid-elyra-base/elyra_v3.blend1 | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 5.81 | art/vroid-elyra-base/elyra_dialogue.blend | art | elyra/character | runtime=False doc=False dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 5.81 | art/vroid-elyra-base/elyra_v4.blend | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 5.79 | art/vroid-elyra-base/elyra_gameplay.blend | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 5.79 | art/vroid-elyra-base/elyra_gameplay.blend1 | art | elyra/character | runtime=False doc=False dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 5.38 | art/stone-stairs-3d/west_stone_steps_3d.obj | art | other | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 5.12 | art/vroid-elyra-base/hair/elyra_hair_v1.blend | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |

## Largest Elyra/character
| MiB | Path | Location | Category | Refs | Decision |
|---:|---|---|---|---|---|
| 12.85 | art/vroid-elyra-base/elyra_v9_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 11.14 | art/vroid-elyra-base/darkness_imported.blend | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 11.10 | art/vroid-elyra-base/hair/elyra_hair_v8_slick_full.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 11.05 | art/vroid-elyra-base/elyra_v10_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.93 | art/vroid-elyra-base/elyra_v9_gameplay.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.77 | art/elyra-anim-cycle1/elyra_anim_cycle1.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.75 | art/elyra-vroid-parallel/integrated/elyra_vroid_integrated.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.37 | art/elyra-merged-cycle1/elyra_merged_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.12 | art/vroid-elyra-base/elyra_v3.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 10.00 | art/vroid-elyra-base/elyra_dialogue.glb | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 10.00 | art/vroid-elyra-base/elyra_v4.glb | art | elyra/character | runtime=False doc=True dup=2 | ARCHIVE CANDIDATE - duplicate, non-runtime |
| 9.85 | art/vroid-elyra-base/elyra_v2.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.44 | art/vroid-elyra-base/elyra_vroid_base.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.38 | art/elyra-tripo-h25/fixed/elyra_h25_facefixed.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.27 | art/elyra-vroid-parallel/integrated/elyra_vroid_integrated.blend | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.14 | art/elyra-lineage/elyra_lineage_dialogue.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 9.14 | art/vroid-elyra-base/elyra_v10_gameplay.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 8.94 | art/vroid-elyra-base/hair/elyra_hair_v1_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.94 | art/vroid-elyra-base/hair/elyra_hair_v2_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v3_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v4_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v5_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v6_full.glb | art | elyra/character | runtime=False doc=False dup=1 | ARCHIVE CANDIDATE - zero-reference, non-runtime |
| 8.93 | art/vroid-elyra-base/hair/elyra_hair_v7_full.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |
| 8.77 | art/elyra-merged-cycle1/elyra_merged_gameplay.glb | art | elyra/character | runtime=False doc=True dup=1 | REVIEW - non-runtime but doc-referenced |

Full list: `old-3d-assets.csv` · Machine summary: `summary.json`

## Duplicate extras deleted — 2026-12-29

User approved: "Delete duplicate extras only". Deleted only exact-duplicate extra non-runtime copies from groups marked `ARCHIVE CANDIDATE - duplicate, non-runtime`; one copy kept per group. No unique files, no `game/` runtime files, no zero-reference archive candidates, and no referenced art/runtime twins deleted. Current SHA-256 and size verified for both copies before deletion; kept copies re-verified after deletion.

- Deleted: **5 files / 29730304 bytes (28.353 MiB)**
- Kept duplicate-group copies: **5**

| Deleted path | Bytes | SHA-256 | Kept copy |
|---|---:|---|---|
| `art/vroid-elyra-base/elyra_dialogue.glb` | 10489928 | `ff61f65d763f05119ce767527958ab4451189c8b62acfb4cef06cc622f5c279f` | `art/vroid-elyra-base/elyra_v4.glb` |
| `art/elyra-anim-cycle2/elyra_anim_cycle2.blend` | 6551018 | `e3ad0ceee3ebff17df2841e06a7ad04eee132fcd5208bb1b3ade83688003e059` | `art/elyra-anim-cycle1/elyra_anim_cycle1.blend` |
| `art/vroid-elyra-base/elyra_dialogue.blend` | 6094384 | `fb232196b5996a7d60ee48694d535d2060566b43b34c59a7cde807a3e84f3faf` | `art/vroid-elyra-base/elyra_v4.blend` |
| `art/vroid-elyra-base/elyra_gameplay.blend1` | 6069798 | `0840d82a817bdb40592366135cd4fffb60e520461c72f4950db68c6869376e99` | `art/vroid-elyra-base/elyra_gameplay.blend` |
| `art/elyra-halo-test/marmor/thick/detailed/blender-mats/halo_blender_mats.glb` | 525176 | `21fa6fb8c29ca62cf97a4b12d6b55772f7fa9a4f21cc7a89dabae720a82f8ed8` | `art/elyra-halo-test/marmor/thick/detailed/halo_detailed.glb` |

Machine record: `duplicate-extras-deleted.json`
