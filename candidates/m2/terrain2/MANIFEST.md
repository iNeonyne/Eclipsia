# m2terrain2 — organic terrain kit (candidate only)
Fix for terrain1 FAIL75 (grey slab cliff, flat checker ground): curved
irregular cliffs, arc terraces, bent ribbon paths, blob ground patches,
mounds — no square tiles, no checker, no slab faces in proof.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K
NOT RUN (Python software proof 480x270). No raw/spend/publish/push.
Python GLBs (not Marmor/Blender, disclosed), vertex colours flat, muted
Cainos (grass #72751B, path #7C7B6E/#939189), metres +Y base y=0 front -Z.
## Contents 16 GLBs, 2339 tris
| terr_mound_a | 160 | 2.87x0.531x2.572 |
| terr_mound_b | 160 | 3.61x0.443x3.097 |
| terr_patch_moss | 89 | 1.828x0.16x1.568 |
| terr_patch_dry | 89 | 2.054x0.16x1.685 |
| terr_patch_dirt | 89 | 1.871x0.16x1.928 |
| terr_patch_leaf | 89 | 2.134x0.16x1.591 |
| terr_path_curve_a | 174 | 2.199x0.16x3.2 |
| terr_path_curve_b | 174 | 2.236x0.16x3.255 |
| terr_cliff_curve_a | 258 | 4.014x2.158x2.824 |
| terr_cliff_curve_b | 258 | 4.072x1.748x2.853 |
| terr_terrace_curve | 240 | 4.102x1.32x1.219 |
| terr_stairs_wind | 168 | 3.337x1.3x3.012 |
| terr_ramp_curve | 48 | 2.5x1.2x3.0 |
| terr_water_curve | 108 | 4.4x0.12x2.9 |
| terr_rock_cluster | 83 | 2.423x0.845x1.939 |
| terr_log_bridge | 152 | 1.282x0.502x3.1 |
Proof: continuous jittered heightfield ground w/ smooth noise colour patches
(not tiled), curved cliffs back, terrace/stairs/ramp, bent paths, blob
patches, wavy water + log bridge front, trees context. Day+night.
COL proposals in anchors.json only. LOD1: halve arc segments, drop shrubs.
## Maker QC 46/60 = 76.7 ABOVE75 (maker-QC only)
variety 9 · silhouette/form 8 · palette/style 8 · scale/read 8 · pack/proof 8 · Cainos/Robert-K exact 5
Fails: procedural Python, proof painter-sort no shadows/AO, ground heightfield
proof-only not a shipped tile, cliff strata still banded, water opaque no anim,
seams/scale/COL in-engine NOT RUN, beside-real Robert-K NOT RUN.
