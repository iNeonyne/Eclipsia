---
name: low-poly-character-3d
description: Careful low-poly 3D characters for t3ssel8r-style pixel rendering in Blazium — Elyra/cast/mob silhouette, proportions, Marmor/vengi/Blender-CLI routes, rigging, stepped 8-12fps animation, weapon/shards. Use for any 3D-pixel character model or animation decision. Candidate until QC>=85 + user verdict.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Low-Poly Character 3D (Eclipsia, candidate)

Pivot NOT adopted until user verdict on v2 proof. Iso locks preserved.

## Method
Careful low-poly mesh (method 1), NOT voxel cubes, NOT CSG. Faceted
clusters, flat colour blocks, hard edges. Tools: Marmor pipe (parts,
strict eval), Python->Marmor variants, vengi voxel only if silhouette
needs it, Blender CLI/MCP hero shapes (owner 2026-12-30: Blender yes, get MCP; see blender-character).
Rigify available in Blender 5.2.4 if skeletal rig needed; deform bones
only on export. Mixamo: free with Adobe ID, royalty-free commercial
games, raw files must not be redistributed / no AI training — reference/
retarget source only, verify terms before shipping, account needed.

## Silhouette law (640x360, character ~48-96px tall on screen)
- Readable at game size or it fails: hair shape, halo, scarf colour,
  skirt/cape outline, weapon. Face detail will NOT survive; do not spend on it.
- Elyra locks: adult woman, short white bob, crimson eyes (1-2px, may
  vanish — accept), detailed broken segmented gold halo (big segments,
  not thin tiara), purple scarf, bodysuit + twin flame cape (concept5, no petal dress),
  black gloves gold trim, subtle robo cues, 3 short blue spine cores
  back-view only, no centre cloth panel, no idle floating crystals.
- Combat A-114: one crystal blade Chapter 1, shards on attack only.
- Proportions: slightly heroic head/hands for readability; test against
  townsfolk scale in scene, never isolated sheet only.
- Palette: flat blocks, outline #4F2913 spirit (inverted hull or depth
  outline on Mobile; normal-buffer outline is Forward+ only).

## Animation
- Stepped 8-12 fps: quantize pose/time, position steps pixel-to-pixel.
- States: idle/walk/run/attack/dash/hit/death; facing snapped (8-dir
  feel from continuous yaw is fine if stepped).
- Parts-based rig (separate mesh parts, procedural swing) is acceptable
  and cheaper than skeletal for Chapter 1; skeletal only if parts read stiff.
- Telegraphs: RED, thick, never hidden by pixelation; test at 640x360.

## QC
In-situ 1280x720 from 640x360 render + native comparison + stepped video.
QC >=85, style-fit <85 blocker, maker never self-QCs, user verdict final.
Device FPS/touch NOT RUN until POCO proof.
