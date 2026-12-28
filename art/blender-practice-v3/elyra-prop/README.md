# Elyra prop remake — floating shards + halo + ear units (practice)

Separate, unskinned prop set for Eclipsia: 9 white crystal shards (varied
size/angle/height, each with an emissive core spine), thin gold halo with
4 red gems, 2 round gold ear units (dark inset + red gem centre).
Arranged around an invisible Elyra; every object has its own origin and is
parented to empty `OrbitPivot` at world origin — in Godot, rotate
`OrbitPivot` to orbit the cluster, or detach/animate shards individually
(e.g. assemble into weapon forms). Shards are never skinned.

## Files
- `elyra_shards_halo.blend` / `.glb` (GLB verified: glTF 2.0, 31 meshes,
  6 materials, 3 embedded textures, 4,208 tris)
- `make_elyra_prop.py` — reproducible build (Blender 5.2.4):
  `BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts ~/workspace/tools/blender/blender -b --python make_elyra_prop.py`
- `textures/` — 64px pixel textures (crystal_white, gold_trim, red_gem),
  generated in-script, nearest-neighbour sampling
- `preview_iso/front` + `_dark/_light` variants (ortho, Cycles — EEVEE
  needs libEGL, absent headless), `pass1_iso_dark.png`,
  `comparison_vs_prior.png` (prior Elyra v2 crop vs new set)

## Lessons
- **Faceted crystal**: elongated 6-sided ring loft (tip→upper→widest→lower→
  long tip), flat shading, 1-segment angle-limited bevel (0.008) so edges
  catch light without rounding the silhouette. Pass 1 shards were too
  narrow/flat (papery); widening ~1.5× and reducing Y-squash 0.55→0.74
  gave real volume.
- **Facet contrast**: two-tone material assignment by face normal
  (white vs blue-grey shade facet) reads far better at iso distance than
  texture alone — cheap pixel-art-style shading baked into materials.
- **Emissive core**: a fully enclosed core is invisible under an opaque
  shell. Rotating the core 90° about the shard's long axis makes it poke
  through the flat faces as a glowing spine — no transparency/sorting cost.
  Crystal emission 0.8, core 2.4, red gem 0.85.
- **Gold trim**: metallic 1.0 / roughness 0.27 + brighter pixel texture;
  pass-1 gold read muddy brown under Cycles. Halo = 48×8 torus
  (r 0.42, tube 0.018) — thin but readable.
- **Silhouette/variation**: 9 shards, lengths 0.36–0.72, ring radius
  0.68–0.88, tilts 28–60°, tangential yaw; tightening the ring in pass 2
  stopped the set looking sparse/scattered.
- **Pivot**: `OrbitPivot` at origin, shard origins at their centres —
  orbiting, bobbing (per-shard phase) and weapon-form assembly all become
  simple transform animation in Godot.
- **Budget**: 4,208 tris total including cores, halo, ears — trivially
  mobile-safe; could drop cores (−~700 tris) if emission alone suffices.

## Limits
- Practice prop, not final art; not integrated/tested in Godot/Blazium,
  scale vs Elyra body unverified (arranged by eye around empty space).
- Halo gems sit approximately on the tilted ring (slight float in iso).
- Ear units are anatomically side-facing, so front view shows them
  edge-on; red centre reads in iso/side.
- No transparency/refraction on crystal (deliberate: sorting + cost);
  glow is emissive only, no bloom in preview.

## References
- Gem & Crystal Forge (faceted low-poly crystal points, glow material,
  low tri counts): https://mamehu.itch.io/gem-crystal-forge-free-procedural-gem-and-crystal-generator-for-blender
- Crystal animation tutorial (inner emissive core + outer shell layering):
  https://blender.tekriss.com/blender-2-8-crystal-animation-in-cycles-tutorial/
- Glowing gemstones guide (bevelled facets catch light, emission maps):
  https://birthstones.guru/post/23381/mastering-the-art-of-textured-glowing-gemstones-a-technical-guide-to-realistic-3d-modeling/
- Quartz crystal notes (low roughness, faint emissive tint to read in dark):
  https://blog.opeture.com/2026/08/crystal-quartz-textures.html
