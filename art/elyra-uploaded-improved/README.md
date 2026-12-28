# Elyra uploaded-improved — worked on, textured, rigged

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Source: `workspace/user/files/elyra-improved-v1_1_unw4.glb` (the better uploaded one)
Reference: `workspace/user/files/1000536271_2_pbko.png` (Elyra MC Eclipsia sheet)
Goal look = reference sheet. Full health only.

## Done
- **White shards**: 12 crystals re-materialed white crystal (faceted texture + white emissive), no longer purple. Kept as 12 separate meshes for shard assembly. Small gems stay purple per sheet.
- **Textures applied**: model had 0 UVs / 0 textures. Generated box-projection UVs + 10 procedural textures from the sheet palette (void-black cloak weave + faint stars, deep-violet scarf/lining, dark armor panels + gold diamond filigree, bone ceramic, silver hair strands, skin, brushed gold, white crystal, purple gem) with bump. Textures are self-generated in `make_textures.py` — no external/CC0 downloads needed, licence-clean.
- **Shape fixes toward sheet**: cape/lining/feathers narrowed (x0.80, back depth x0.72) so body/legs read; head/hair/face +7%; eyes +12% with red glow; arms changed skin→black sleeves (skin hands kept, full-health canon); boots/armguards/arms thickened; chest narrowed; duplicate `.001` back-emblem/cape-edge copies and degenerate scarf meshes removed; feet grounded to z=0.
- **Rig**: 18-bone armature (root/hips/spine/chest/neck/head, arms, legs), per-vertex weights by part+position, cape/scarf follow torso bands, halo/head parts rigid to head.
- **Animations**: `idle`, `walk`, `dash` (walk swing axis verified in render).
- **Draw calls**: 159 meshes → 29 (merged by material, crystals separate).

## Files
- `elyra_uploaded_improved_rigged.glb` (2.3 MB) — 29 meshes, 44,478 polys, 10 images, 1 skin/18 bones, 3 animations. GLB JSON verified: no lights/camera nodes.
- `elyra_uploaded_improved_rigged.blend`
- `preview_iso/front/back/face/walk.png`
- `improve_uploaded.py`, `make_textures.py`, `textures/` (reproducible)

## Limits (candidate, not final)
- Cape is still a large cone (sheet also has a big cape, but in-game occlusion needs an engine check).
- Face/chest remain simple vs sheet; no damage state; rigid segment weights (no smooth blends/cloth/jiggle yet).
- ~44k polys — mobile decimation/LOD is the later optimize pass.
- NOT RUN: Blazium import, in-engine iso capture, device/FPS. Neonyne look verdict pending.
