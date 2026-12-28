# Eclipsia Blender practice v3 — well + stairs remake

Practice/remake only, not final game assets. Originals untouched
(`../well-blender-v2/`, `../stone-stairs-3d/`). `elyra-prop/` in this folder is
another agent's work, untouched.

## Files
- `well_v3.blend/.glb`, `well_v3_preview_iso.png`, `well_v3_preview_front.png`
- `stairs_v3.blend/.glb`, `stairs_v3_preview_iso.png`, `stairs_v3_preview_front.png`
- `comparison.png` — well old vs new, stairs old vs new, labelled
- `textures/` — 13 painted pixel textures, 256px, Closest interpolation
- Scripts: `gen_textures.py` (PIL), `common.py`, `make_well_v3.py`,
  `make_stairs_v3.py`, `make_comparison.py`

Rebuild:
```
python3 gen_textures.py
export BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config
export BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts
~/workspace/tools/blender/blender -b --python make_well_v3.py
~/workspace/tools/blender/blender -b --python make_stairs_v3.py
python3 make_comparison.py
```

## Research applied
- Low-poly well: beveled brick first, then jitter, scale applied before
  modifiers so bevels stay even —
  https://blender.tekriss.com/low-poly-well-blender-4-2-stones-bend-decimate/
  and https://www.atmind.nl/en/2.8/Learn/Blender2.8/well.html
- Modifier order shape → Bevel (angle limit, ~0.02–0.04m, 2 seg) → Weighted
  Normal (Face Area, weight 50, Keep Sharp, threshold 0 on small props),
  smooth shading so flats stay flat —
  https://mekaigames.com/devlog/blender-modifiers-for-game-assets and
  https://bobject.dev/articles/face-weighted-normals/
- Stylized readability: strong silhouette, chunky exaggerated forms, mid-value
  desaturated base colours with painted gradient (darker/cooler bottom,
  lighter top), detail in texture not micro-geometry —
  https://docs.mint.gg/guides/stylized-hand-painted-3d-textures-and-pbr-material-workflow-guide
  and https://www.artstation.com/blogs/blacksteinn/jBqBN/features-of-creating-stylized-weapons-in-3d

## What changed vs old
Well (Ø2.0m ring on a 2×2m module, ~3.2m tall): slate roof instead of
patchwork brown/grey shingles; darker desaturated stone; chunkier staggered
bricks (12/course) with dark mortar core in the joints; fewer, bigger
overhanging cap stones; water lowered below the rim and darkened to deep teal
so the shaft reads; iron post straps + hanging lantern as warm focal point;
flagstone plinth + rubble; preview ground disc excluded from the GLB (v2
exported it). 237 objects.
Stairs (modular 3.0 wide × 2.4 deep × 1.2 high; 6 rises × 0.20m, 0.40m
treads): rebuilt in Blender as 164 individual beveled parts (old: 557 sharp
Sculta boxes) — 3 tread slabs/step with nosing overhang and worn jitter,
darker riser blocks, stepped cheek-wall block courses with stepped cap stones
(old: two giant ramp slabs), desaturated teal-grey cheeks (old: saturated
teal), moss only in tread/cap/cheek joints (old: bright blobs everywhere),
plinth + fallen block.
Both: box-projection UVs at consistent texel density (0.75 repeats/m) instead
of per-primitive 0–1 UVs; bevel modifier (2 seg, angle limit, harden normals)
+ weighted normals on every box; smooth-by-angle on cylinders; jitter on
position/rotation/vertices; painted 256px textures with gradient, blotches,
cracks, speckle, restrained moss.

## Proof
- Blender 5.2.4 headless Cycles CPU, ortho iso + front, 900px. Three visual
  passes inspected: pass 1 caught moss-texture overload (green stripes),
  shaft cap hiding the water, lantern overlapping the bucket in iso, and a
  stairs core box swallowing the steps; pass 2 caught eave beam striping the
  roof, checkerboard cap stones, pale treads; pass 3 is the shipped previews.
- GLB verified by parsing headers/JSON: `well_v3.glb` glTF v2, length OK,
  237 meshes/nodes, 13 materials, 10 embedded images, 30,916 tris, 1.5MB.
  `stairs_v3.glb` glTF v2, length OK, 164 meshes/nodes, 8 materials,
  7 embedded images, 17,296 tris, 913KB. Modifiers applied on export;
  ground/lights/camera excluded.

## Honest limits
- Procedural painted textures, not hand-painted; moss in texture still reads
  as green patches on some stone faces (box-UV orientation is per-face).
- Parts are many separate meshes (237/164) — fine for practice, would want
  joining/atlas + LOD/collision before game use; tri counts are bevel-heavy.
- No sculpted wear, no normal-map bake (bump from albedo only), no in-engine
  (Blazium) import test, no device/FPS proof. Candidate practice, not final.
