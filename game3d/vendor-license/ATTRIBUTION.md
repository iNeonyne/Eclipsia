# Attribution (keep with any copy of this project)

- **Robert-K / godot-3d-pixel-art** (MIT, Copyright (c) 2021 teebarjunk;
  full text in `ROBERT-K-LICENSE.txt`): texel-snapped camera
  (`scripts/rendering/camera_3d_texel_snapped.gd`), display/sub-pixel
  shift (`scripts/rendering/display.gd`), sun uniform (`scripts/sun.gd`),
  FAKE godray quads (`godrays/`). User approved use 2026-12-30 after
  security-check warning. DebugDraw2D dependency already absent in the
  copied v3 versions.
- **Flexible Toon** (`shaders/flexible_toon.gdshader`): CaptainProton42,
  MIT; Godot 4 port atzuk4451. Bundled copy via Robert-K repo.
- **Pixel-art upscale** (`shaders/pixel_art_upscale.gdshader`): based on
  code by t3ssel8r, adapted to Godot by denovodavid (header kept in file).
- **Inverted-hull outline** (`shaders/inverted_hull_outline.gdshader`):
  Eclipsia proof code, warm brown #4F2913, Mobile-safe substitute for
  Forward+-only depth+normal outlines.
- **Models** (`assets/models/*.glb`): copied (not moved) from
  t3ssel8r-test-v3 proof — Blender-CLI house/Elyra/tree + Marmor/Python
  tree/well. Candidate proof assets, not final art.

- **Dialogue Manager 4.3.0** (`addons/dialogue_manager/`, MIT, Copyright
  (c) 2022-present Nathan Hoad and Dialogue Manager contributors; full
  text in `addons/dialogue_manager/LICENSE`): branching dialogue runtime.
  Free/open-source, $0. Game dialogue in `dialogue/`, narrow state facade
  in `scripts/dialogue/dialogue_state.gd`.
- **gdUnit4 6.2.3** (`addons/gdUnit4/`, MIT, Copyright (c) 2023 Mike
  Schulze; full text in `addons/gdUnit4/LICENSE`): unit-test framework,
  dev/CI only, excluded from Android export. Free/open-source, $0.
