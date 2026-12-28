# Elyra props lane — candidate

- `build_elyra_props.py` — deterministic Blender Python build (headless).
- `elyra_props.glb` — 15 meshes, 954 tris: `Shard_01`..`Shard_12` (24 tris each,
  white faceted, origin at shard centre, elliptical orbit pose around body),
  `Halo` (542 tris, incomplete thin tilted gold ring R=0.175 m at z=1.665 m,
  5 tick plates + 3 red gems, origin at ring centre), `EarUnit_L/R` (62 tris each,
  gold shell/wing/fin + red gem at x=±0.124 m, z=1.468 m).
- `preview_props.png` — Cycles preview; grey blob is a scale guide only, NOT in the GLB.

Scale/axes matched to `elyra_uploaded_improved_rigged.glb` (read-only reference):
metres, glTF Y-up, front +Z, head bone ~1.38 m, hair top ~1.59 m.

Assembly metadata is in each shard node's glTF `extras`:
Dual = Shard_01–06 (L) + 07–12 (R); Sword = 01–10 blade + 11–12 guard;
Scythe = 01–09 blade + 10–12 counterweight. Halo/ears carry `attach: head (rigid)`
— integrator parents them to the head bone; no skinning/weights in this GLB.

Limits: candidate only. No weapon-form poses built (orbit pose only; assembly is
animation/integration work). Gold is metallic PBR with slight emission — needs an
environment/light in the target renderer or it reads dark. Shard facets are flat
shaded with no texture/normal detail. Ear/halo placement estimated from the
existing rig bbox, not fitted against final hair mesh. Reference sheet shards are
violet; canon for this lane (white) was followed.
