# HD-2D lane D — Briarford town integration proof

Candidate proof only. Not integrated into the game project (other lanes
were actively importing 8-dir assets there; standalone scene copies the
approach, disjoint + reversible). Playbooks 01 §11, 06, 28.

## What is proven (real Blazium 0.9.149 renderer, Xvfb/llvmpipe Compatibility)
- True iso camera: orthographic, pitch −35.264°, yaw 45° (not 3/4).
  Bigger characters via sprite scale + camera size A/B only:
  ortho 9.0 (Elyra ≈28% of 720p frame height) vs ortho 12.0 (≈21%).
- 3D Briarford candidate GLBs (inn, Alba cottage ×2, shrine, well,
  stalls, banners, lamps, table, crates, trees; COL/LOD1 helper nodes
  hidden — leaving them visible cost ~170 extra draws + teal boxes).
- Bigger 2D Elyra: Skeleton2D 5-bone cutout (torso/head/cloak/legs)
  with 8-direction part texture sets swapped by movement sector,
  transparent SubViewport 640×1024 → Sprite3D `FIXED_Y`, alpha-cut
  discard 0.5, scale.y 1.12 foreshorten compensation, contact blob.
- 8 NPC Sprite3D (Alba, Nia, Maren, repairer, trader, 3 villagers),
  FIXED_Y alpha-cut, shaded, contact blobs.
- 12 2D crystal shard sprites orbiting Elyra (Sprite3D, not 3D mesh).
- Walk path plaza → stairs up to shrine terrace (feet track height,
  back view) → shrine front → behind foreground cottage roof
  (lower body occluded per-pixel, head/torso visible) → street.

## Captures (1280×720)
- `briarford_hd2d_plaza_ortho9.png` hero; `captures/01..06`:
  plaza ortho9, plaza ortho12 A/B, stairs, door/terrace,
  roof occlusion, street. `captures/perf.txt` raw numbers.

## Perf (VM llvmpipe, NOT device)
Draws 206–254, primitives 35k–46k, objects 206–254 per shot
(incl. shadow pass; directional shadow 1024 in proof project).
Device/FPS/touch on POCO: NOT RUN. HD1–HD5 gates: NOT RUN.

## Honest limits
- Elyra sprite canvas scaled 3.30 m so the rendered character reads
  bigger than NPCs/doors; exact proportion vs door height is
  Neonyne's look verdict. Parts are rectangle slices (overlap
  duplication), walk = bone swing only, no painted walk frames.
- NPCs single-pose, no direction sets/animation. Crystals faint
  white on pale plaza — may need outline/glow pass.
- Terrace/street ground is flat proof geometry, not the real town
  layout/ground; buildings scaled 0.62 to fit proof framing.
- SubViewport per hero character = 1 extra render target; NPCs are
  plain Sprite3D (no viewport). No combat/dash/hurt, no save/quest.
- Integration into `Eclipsia-Godot` still owed as its own ticket
  once parallel art lanes settle (replace NPC billboard mode
  ENABLED→FIXED_Y + scale in npc_staging.gd, Elyra body swap).

Run: `xvfb-run -a ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 --path project --resolution 1280x720 -- <abs captures dir>`
