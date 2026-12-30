# generators/ — offline generator sources (kept beside outputs)

Source is kept next to output so every asset is reproducible; a mesh
alone is not reproducible. Routes (see `../../tools/model_pipeline.py`):

| Route | Source here | Output | Use |
|---|---|---|---|
| Blender CLI | `*.py` (bpy script) | `assets/models/*.glb` | hero/organic: Elyra, cast, boss, landmarks, careful low-poly house |
| Marmor | `*.pipe` | `assets/models/*.glb` | single props, exact dims, strict eval |
| Python -> Marmor | `*.py` emitting `.pipe` | seeded GLB family | variant families (trees, rocks) |

Naming: `class_name_variant_vN` (e.g. `tree_oak_a_v2.glb`); status lives
in the QC ledger, not the filename alone. Old differing versions are
kept as variants, never deleted on vague instruction.
