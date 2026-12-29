# Elyra 3D head as pixel art (v8)

Candidate only, user look verdict pending, not integrated/final.

Source: `elyra_head_basemesh_v8.blend` rendered in Blender Cycles, transparent, 920x1120 (`source/`), then downscaled (BOX), colour/contrast pop, palette-quantized (no dither), alpha binarized for crisp edges.

Sizes (width): 48 / 64 / 96 / 128 / 192 px, views front / threequarter / right / back. Palette: 32/40/48/64/80 colours by size. Plus 96px outlined variant per view.

Files: `elyra_head_<view>_pixel_<w>px.png` = actual pixel size (transparent). `preview_*` = nearest-neighbour enlarged on dark. `contact_front_sizes.png`, `contact_views_96px.png` = sheets.
