# m2props2 — Briarford props, ground/path fix (M2 candidate only)

Fixes props1 FAIL75 context: "ground checker-diamond and paths flat slabs".
Prop detail kept: the 12 m2props1 GLBs are reused unchanged (sha256-verified
copies, hashes in stats.json; visual+LOD1+COL+anchors as props1).
Look verdict Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN (local software raster 480x270, pixelated 2x), no raw store art /
spend / publish / push. No Blender (owner rule); Python construction.

## What changed vs props1 proof
- Ground: jittered-vertex faceted mesh, patch-noise grass/moss variation,
  irregular blob patches — no checker boxes, no diamond pattern.
- Paths: curved Catmull-Rom ribbons (main S-bend + branches to well/stall),
  varying width, worn grass-dirt underlay, lighter worn centre, pebbles on
  edges, irregular stepping stones on branches — no straight flat slabs.
- Dressing: 210 grass-tuft clusters (denser near path edges, calmer far),
  muted flower dots, faceted bush/rock blobs.
- Contact shadows: irregular dark blobs offset from camera under each prop.
- Curved stream with muddy banks + light current under bridge/ford stones.
- Night: grade + soft lamp/shrine/stall glow pools (composite, not engine).
- New `briar_ground_organic.glb`: ground/path_underlay/paths/path_detail/
  stream_banks/stream/stream_detail/dressing/contact_shadows nodes,
  metres +Y, vertex colours flat. No COL/LOD on ground kit yet.

Verified: GLB parse all 13 (12 props + ground kit), prop hashes match
props1, visual check insitu day/night 480x270 + preview_sheet — path reads
as one bent dirt ribbon, checker/slab gone, all 12 props readable in scene.
Maker QC 47/60 = 78.3 ABOVE75: variety 8, silhouette/read 8, palette 8,
density/calm 8, pack/proof 8, Cainos/Robert-K exact 7.
Fails: props still procedural box/cylinder, no textures/UV, LOD1 part-
omission, single-box COL, blank sign boards, crude cart spokes (props1
fails carry over); ground island edge still straight at scene bounds,
tufts read as small spikes at 480x270, stream/shadows/glow are flat
composite not engine water/lighting, painter-sorted proof not Robert-K
pipeline, ground kit has no COL/LOD. Style-fit blocker: none maker-side;
final look Neonyne's.
