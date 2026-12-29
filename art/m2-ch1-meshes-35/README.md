# Eclipsia Marmor workplace

Tool: Marmor 0.8.0 (AndreaDev3D/Marmor, npm `marmor-3d`)
- Install: `~/workspace/tools/marmor/`
- Wrapper: `~/workspace/tools/bin/marmor` (`marmor --version`)
- Skills: `~/workspace/eclipsia-playbooks/marmor-skills/` (21 skills)
- Playbooks: `~/workspace/eclipsia-playbooks/` (139 Marmor workflow, 140 parallel modelling, 03 prop modeling)

## Folders
- `scripts/` — Marmor-Pipe scripts (`.marmor`), one per prop/batch
- `props/` — exported GLB meshes
- `grey/` — grey/clay renders
- `wire/` — wire renders
- `qc/` — QC/review notes per prop

## Rules (playbooks 139/140/03)
- Always Marmor for props, not Blender.
- Mesh only, no textures.
- Grey + wire renders for every prop.
- 100–900 tris per prop.
- COL (collision) included.
- Base origin: metres, base/feet at origin (`align_z0(0)` in Marmor Z-up), facing -Z in game.
- Review/fix loop until 90% QC/reviews pass; do not send/show before that bar.
- Find-before-make: check registry/catalog for reuse before modelling (03).
- Parallel only on separable parts/batches (140).

## Test
`scripts/test_crate.marmor` → `props/test_crate.glb`, `grey/test_crate_grey.png`, `wire/test_crate_wire.png`
Strict eval PASS: watertight, bbox 0.60×0.60×0.60 m, base z=0.
