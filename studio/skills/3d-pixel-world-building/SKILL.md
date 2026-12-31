---
name: 3d-pixel-world-building
description: HD-2D environment building in Blazium (re-scoped from 3d-pixel-world-building; rename to hd2d-environment candidate, keep name for refs) - tiered 3D diorama set for 128px sprites, map-planner layout, terraces/height, modular kit, fake light pools, occlusion, MultiMesh/LOD, 1080p proof. Mue2 maker, Mue1 gate; no characters.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# HD-2D Environment (re-based 2026-12-31)
Octopath-lite recipe: tiered 3D diorama + lit 128px sprite + narrow-
FOV fixed-ish camera + per-location grade. Not Sea of Stars/Eastward
dynamic-light/hand-bump scale; not pixel-filter/640; not Cainos iso.
## Current lock (2026-12-31, wins over history in this file)
- Blazium 0.9.149 + GDScript, Android, POCO X6 Pro 5G (12 GB) class first.
  Chapter 1 NOT READY, Slice Proof NOT PASSED (only gate), final art 0.
  POCO/FPS/touch/thermal + fresh-player playtest NOT RUN until run.
- Character: 128px hair-to-feet, 4 heads (head 32px), 160x160 cell,
  anchor (80,144), 8 directions ALL DRAWN (no mirror/flip), walk 8,
  full MC set 40/dir=320 (named NPC 144, background 96, same 128px),
  24fps timeline holds, 64-colour GAME palette (~34/hero, ~24-34 NPC),
  1px dark outline, normal map (+spec where needed), ellipse runtime
  shadow, 1080p (1920x1080) internal/judging. Concept = reference only,
  redraw simplified; never trace/convert the concept image as sprite.
- QC: visual >=85 AND style >=85 = lock candidate; 70-84 usable for
  integration/device only; <70 redo. Maker never self-QC. Owner look
  verdict final both ways. Candidate != done (validator PASS + IQC
  PASS + integration + owner verdict). Temporal proof for motion.
  Specific measured defects + concrete fixes. Breaker max 3 rounds.
- Roles: Mue1 orchestrator/code/pipeline/characters only; Mue2
  art/environment, no characters; Mue3 research/QC/acquisition.
- Money excluded (owner 2026-12-31): free/open/our-built only. Any
  step needing money = parked, free alternative or NOT RUN
  (blocked-money-excluded). No spend/publish/delete without owner.
- Superseded, do not judge by: 75+75 lock bar (raised to 85+85,
  owner 2026-12-31), Cainos/iso 64x32/48px, >=90 sendable,
  iso >=80, 640x360 judging, pixel filter, selout, mirrored dirs,
  150px/720p cast, Unity. History/variants kept, not authority.
  Authority: Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md,
  CHARACTER-PIPELINES.md, STUDIO-PIPELINES.md.

## Order of work (no env art before scale truth)
1. Camera lock one page: pitch/FOV/distance, sprite % of 1080p height
   (~11.9% at 1x), fixed travel yaw (8 drawn facings correct for one
   yaw; yaw movement makes facing lie). 2. Style bible v1 palette/
   value/outline/texel (colour-palette-pixel). 3. Map-planner layout
   -> greybox importer, Elyra S+walk in greybox at final size.
   4. One-street proof (Briarford spine) IQC+owner. Then kit multiply.
## Layout law
Settlements from good Watabou natural roll adapted to canon/height,
never grid/arena; Azgaar region only. Briarford anchors west ford/
bridge entry, Market Green, Alba's Hearth visible sightline from
ford. Height mandatory terraces/cliffs/stairs/ramps/bridges/
retaining, back tiers raised; not flat slab, no checker ground, no
diorama edge in frame, big maps neither empty nor cramped.
Context-first super-custom: exact plot/neighbours/elevation/door/
path/collision/scale/palette/light, greybox slot measured first,
proof in situ 1080p; isolated-only proof = style NOT RUN.
## Kit building
Modular low-poly pieces to grid/sockets (walls/roofs/doors/windows/
chimneys), split-by-structure, colour-blocked from 64 palette
(vertex colour/palette atlas), pixel-pattern texture only where
pattern names material (roof bands/awning/sign), gradient tint vs
repetition. Texel density one measured ratio vs sprite pixel.
Buildings shrunk to 4-head sprite (less than Octopath 2-head shrink);
door/path widths measured vs character controller, collision =
visible footprint. Density: calm grounds, busy objects, 5 layers
textures/trim/props/ground/light-life, clutter/vignettes, routes
clear. Scatter (ProtonScatter staged MIT, demo textures not shipped;
or our scatter) with exclusion, bake/freeze if runtime cost shows.
Terrain: authored terraced meshes Ch1; heightmap tools only if
justified vs crisp terraces. Interiors separate scene/roof-hide.
## Light, occlusion, gameplay geometry
Static sun/ambient per day/dusk/night state, fake pools/emissive/
decals first, blob/ellipse shadows, sprite readability floor at
night, coloured shadows; real lights budgeted, moving-light normal
check. Bloom/DOF/vignette subtle-or-off decided by POCO proof.
Occlusion fade/roof cutaway/silhouette on walk route (contact-sheet
temporal proof, flicker/z-fight named). Navigation baked per area,
stairs/bridges walked by controller, Y-sort/overlap with sprite quad.
## Performance (guardrails, POCO decides)
MultiMesh repeats chunked by area (one MultiMesh can't cull
instances), shared materials/atlases, LOD/visibility ranges,
occlusion culling where it works, validator: tris/materials/draw
estimate, missing collision, coplanar z-fight, off-palette, texel
outliers. Proof bookmarks day/dusk/night 1080p same framing +
walk-route contact sheet. IQC>=85+85, owner verdict, POCO NOT RUN
until run. Free/open/our-built tools only (Blazium, Marmor, LDtk/
Tiled, Krita/Pixelorama, Laigter); money step = parked/NOT RUN.
