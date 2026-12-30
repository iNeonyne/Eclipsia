---
name: 3d-pixel-art
description: t3ssel8r-style 3D pixel art in Blazium/Godot — texel-snapped orthographic camera, low-res SubViewport + Nearest upscale, toon/outline shaders, Forward+ vs Mobile renderer limits on POCO/Android, Marmor/code/Python/voxel prop routes, installed free stack and licences. Use for any 3D-pixel rendering, camera, shader or prop-pipeline decision. Iso Cainos locks stay in isometric-game-art/cainos-style-copy until user adopts a pivot.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: art-production
  domain: 3d-pixel-candidate
---

# 3D Pixel Art (Eclipsia, candidate — pivot NOT adopted 2026-12-30)

Status: bounded proof only. Iso Cainos direction and Chapter 1 locks are
NOT overwritten by this skill. Candidate != done; QC >=75, style-fit
blocker below 75, user look verdict final, device proof before scale-up.

## Core trick
Normal 3D mesh + flat colours, rendered tiny, stretched big with no
smoothing. Pixel look comes from the camera/render target, not the model.
Silhouette and big colour blocks survive; faces, shingles, small detail die.
Design for silhouette first (Elyra: white bob, halo, petal skirt, purple
scarf, gold accents).

## Render pipeline (Phase 1, do first, never skip)
- 3D scene inside `SubViewport` at low internal res: 640x360 default
  (mild pixels, readable), 320x180 chunkier/retro, 480x270 middle.
- Upscale via `TextureRect`/`Sprite2D`, texture filter **Nearest**,
  integer scale where possible (640x360 -> 1280x720 = clean 2x).
- MSAA 3D **off** (blurs pixel edges, breaks depth outlines).
- Orthographic camera for iso (yaw 45, pitch ~35.264 true iso or 30
  dimetric — state which, never mix). Perspective only if design demands;
  texel snap math below assumes ortho.
- Nearest on all textures; no mip blur on albedo that must stay crisp.

## Texel-snapped camera (kills swimming/shimmer)
Reference: Robert-K/godot-3d-pixel-art @7dd89cf (MIT, user approved use
2026-12-30 after security-check warning), local
`~/workspace/tools/3d-pixel-art/godot-3d-pixel-art/`.
`scripts/rendering/camera_3d_texel_snapped.gd` (needs DebugDraw2D stub/
removal — one line) + `scripts/rendering/display.gd` (sub-pixel shift).
Math:
- texel_size = camera.size / SubViewport height (world units per pixel).
- Snap camera position to texel grid **in camera rotation space**
  (snap_space = camera global_transform, refresh on rotation change):
  `snapped = (pos * snap_space).snapped(Vector3.ONE * texel_size)`.
- Apply snap error via `h_offset`/`v_offset` (don't move real transform);
  leftover `texel_error = error / texel_size` shifts the upscaled image
  sub-pixel in the display shader so panning stays smooth.
- Optional: snap moving objects (group "snap") to texel grid in snap
  space before draw, revert after `frame_post_draw`.
- Stepped animation 8-12 fps (quantize time/pose) so motion jumps
  pixel-to-pixel instead of crawling.

## Toon + outline
- Flexible Toon (CaptainProton42, MIT; Godot 4 port atzuk4451 1.4.0):
  cuts/bands, wrap, steepness, colour ramps, specular, rim, hatch variant.
  Bundled copy in Robert-K repo `shaders/flexible_toon.gdshader`;
  standalone clone `~/workspace/tools/3d-pixel-art/flexible-toon-shader/`
  (3.1M, MIT read; not run/imported — separate security flag, approval
  was Robert-K only; bundled copy makes it redundant).
  Headless load PASS in Blazium 0.9.149 Mobile project 2026-12-30
  (parse only; on-device GLSL compile NOT RUN).
- Outline/crease: depth + normal Sobel (`outline_and_edge.gdshader` in
  Robert-K). **Normal/roughness buffer is Forward+ only** — Mobile and
  Compatibility do not provide `hint_normal_roughness_texture`
  (Godot docs renderer comparison). Depth texture works in all three.
  Mobile-safe outline options: depth-only edge detect (weaker creases),
  inverted-hull outline mesh pass (extra draw, gaps on hard corners),
  or bake edge colour into palette/vertex colours. Decide by proof on
  Mobile, never assume Forward+ outline ports.
- God rays: Robert-K `godrays/` stylized volumetric quads (fake,
  additive, sun_direction global uniform) — label fake; real light-space
  shadow-map sampling is a later, costlier step. Modulate by time/weather.

## Forward+ vs Mobile on POCO (key risk)
- Forward+: desktop renderer, clustered lighting, normal buffer, SDFGI,
  volumetric fog; on mobile "supported but poorly optimized" (Godot docs).
- Mobile: Vulkan, tile-GPU friendly, default on Android; no normal
  buffer, limited HDR, compute with penalty. Depth/screen textures OK
  but reading them breaks sub-pass optimisation — budget it.
- Compatibility: weakest, no normal buffer/compute; Robert-K project
  itself is Godot 4.2 GL Compatibility (its outline shader still wants
  the normal texture — expect outline broken there).
- Rule: build proof in **Mobile** from day one; Forward+-only effects
  (normal outlines, paid kits below) are guilty until device-proven.
  POCO X6 Pro FPS/thermal/touch = NOT RUN until on-device test.

## Prop routes (hybrid wins)
1. **Marmor** (installed, pipe language, strict eval, GLB): single props,
   exact dimensions, materials/paint, LOD/collision packaging. GPL tool —
   binary use/output fine, don't copy bundled skill/code into game.
2. **Godot code** (GDScript procedural mesh): modular houses, terrain,
   assembly, runtime variants, gameplay data (doors/lights/collision),
   parameter animation. Painful for organic single shapes.
3. **Python generator -> Marmor pipe -> GLB**: seeded variant families
   (50 trees), checked + exported offline. Python never runs in-game
   (Android export has no Python); pipeline only.
4. **vengi VoxEdit/voxconvert** (installed, MIT): voxel authoring +
   CLI conversion (.vox -> glTF/OBJ/Godot scene), Lua, MCP server binary.
   `bin/vengi-voxedit` 0.7.1 AppImage-extracted; `bin/vengi-voxconvert`
   0.4.0 deb + AppImage libs (0.6/0.7 debs need GLIBC 2.43 > system 2.39).
   Verified: .vox tree -> glTF conversion PASS 2026-12-30.
   Goxel (GPL, stale since 2024, GUI) and Blockbench (GPL, GUI box
   modeller + animation) not installed — vengi wins agent/headless.
   MagicaVoxel Win/Mac only, skipped.
5. **Blender CLI**: hero/organic only (Elyra, cast, boss, landmarks).
- Kenney CC0 kits (Nature ~330 models/12.5MB, Graveyard ~90) = reference/
  test models only, never final Eclipsia art; not downloaded 2026-12-30
  (kenney.nl 403 to curl; get via browser/itch if wanted, cherry-pick).

## Paid options (NOT bought, ask user first)
- Pixel 3D Rendering shader, fcidade.itch.io, **$10**, Godot 4.6
  **Forward+ only** (outline reads normal texture), commercial use OK.
- Godot 3D Pixel Art Starter Kit, atsaturn.itch.io, **$7.19** (per brief;
  page shows CC0 for author's content), Godot 4.6 **Forward+**, prototype.
- 3D Pixel Art Kit, juliusschmidt.itch.io, full **$4.79** (search) /
  Lite free; Forward+ only, no-redistribute licence. Free Lite could be
  evaluated via itch download if user wants; Forward+ limit still applies.
All paid kits are Forward+ — wrong default for POCO until proven.

## QC proof rules
- Proof at game size in context: 1280x720 screenshot from 640x360 render,
  native-res comparison same scene, video/GIF for stepped motion/shimmer.
- QC >=75 move on, style-fit <75 blocker, maker never self-QCs, reviewer
  named QC only. Candidate until integration + user verdict.
- Report PASS/FAIL/NOT RUN honestly: device FPS, thermal, touch, Mobile
  shader compile, god-ray method (fake vs real) always explicit.

## Additions 2026-12-30 (research pass)
- ProtonScatter 4.2.0 staged (MIT @7198cc0) godot-addons/proton_scatter_src; demo textures not redistributable.
- Pixel fonts: tools/fonts/pixel/ Press Start 2P + Silkscreen (OFL). UI native-res layer, see 3d-pixel-ui skill.
- Companion skills: low-poly-character-3d, 3d-pixel-world-building, 3d-pixel-vfx-weather, 3d-pixel-ui, android-device-proof.
- Terrain3D NOT installed (clone timeout); modular terraces first.
