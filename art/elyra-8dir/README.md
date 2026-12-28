# Elyra 8-direction HD-2D sheet + game assets (candidate)
Detailed v3 style, concept-led. Order S SE E NE / N NW W SW.
- elyra_8dir_preview.png labelled dark/light preview
- elyra_8dir_atlas_256x384.png transparent atlas 1024x768, cell 256x384, feet baseline y=368
- directions/elyra_<dir>.png 8 sprites
- rig_layers/elyra_<dir>_<part>.png 48 layers: halo head scarf_cloak torso legs shards
- elyra_rig.json bones/pivots/z-order (Skeleton2D, Playbook 05 16D)
- elyra_spriteframes.tres Godot SpriteFrames idle_<dir> (fix res:// path on import)
- make_assets.py reproducible chroma/slice/layer script
Limits: candidate, Neonyne verdict pending. Purple cloak tails stronger than lining-only,
shards not reliably countable 12, idle pose only (no walk/combat), rig layers are
y-band cutouts - painted-under joints + arm split owed before large rotations.
Not integrated in Briarford, device NOT RUN.
