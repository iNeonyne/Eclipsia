---
name: art-qc
description: Art QC for Eclipsia HD-2D art - 128px/4-head/160-cell/8-drawn-dir characters, 64 game palette, dark outline, normal+ellipse shadow, env diorama fit, texel density, density-without-noise, 1080p in-context readability. Use before showing any sprite/env/UI proof. QC only not making; independent-qc owns method; visual>=85+style>=85 lock, 70-84 usable, <70 redo.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# Art QC (re-based 2026-12-31; Cainos/iso axes retired to history)
Reviewer named QC only, maker never self-QCs. Maker scores/captions
are evidence to check, never verdict.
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

## Inputs before scoring (missing = axis NOT RUN)
Claim+version; native files + tier (hero320/named144/background96/
enemy208/env/UI); spec anchor + owner concept (reference only);
palette file/version; provenance/licence per asset; changed-since
list. Proof: native 1x + nearest x4/x8 (characters), dark+light+
checker, greyscale, in-context 1080p in-engine beside Elyra/cast/
buildings at final size, temporal GIF/contact sheet if animated,
day/dusk/night if lighting claimed. Isolated-sheet-only = style
NOT RUN, disposition at best usable. Pretty at x8, mush at 1x = FAIL.
## Scoring: visual /100 and style /100 separately
Visual axes (pts): spec/geometry 20 (size/cell/anchor/heads/frame
counts/dirs), clusters/alpha/outline 15, palette/value 15,
identity/silhouette 15, animation/temporal 15, normal/shadow/light
10, in-context readability 10. Style axes (pts): style-bible fit 25
(palette ramps/value tiers/outline/texel), character-env cohesion 20,
density-without-noise 15, per-location identity 15, day/night read
15, beside-anchor match 10. N/A axis: mark N/A, rescale, say so;
never free points. Each axis PASS/FAIL/NOT RUN + measured evidence.
Disposition per independent-qc: 85+85 lock candidate, 70-84 usable,
<70 redo, Blocker FAIL any score.
## Character checks (measured)
- [ ] 128px hair-to-feet (halo above), head 32px, landmarks chin~32
  shoulders~42 navel~64 crotch72-80 knees~96 feet128; 160 cell,
  nothing clips, anchor (80,144), drift<=4px, feet no slide.
- [ ] 8 dirs drawn, asymmetry side correct every dir; exact flip
  pair = Blocker; repainted flip still lock violation.
- [ ] Tier counts exact (hero idle4 walk8 run8 attack6 cast6 hurt2
  death6 =320; named 144; background 96/base, variant own validate).
  Partial = proof only, completeness % stated (e.g. 9/320).
- [ ] Colours subset of locked 64 game palette, hero ~34 (report
  union count + top off-palette hexes; forcing 64/char = defect),
  shared palette all frames, no per-frame palette, no dither/gradient,
  2-3 hard bands+highlight, hue-shifted shadows, binary alpha,
  no fringe/mixels/blur, min feature 2px (1px catchlight only).
- [ ] 1px dark outline silhouette; interior separation by value
  (black-on-black lifted: bodysuit vs arm/boot), greyscale separates.
- [ ] Identity at 1x dark+light: silhouette+3-5 colour blocks, canon
  (Elyra lavender-white bob, crimson eyes, broken segmented gold
  halo, purple scarf, flame cape, black gloves gold trim, no idle
  crystals). Concept traced/converted = Blocker.
- [ ] Temporal: limbs actually move (no bob/tilt placeholder), cape/
  scarf/halo lag, loop seam, frame-diff mean/max, 24fps holds.
- [ ] Normal same cells/atlas, moving-light in-engine check (derived
  normal unchecked = NOT RUN axis); ellipse shadow runtime, ground+
  jump height; Nearest import, no AA fringe.
- [ ] NPC same 128/4-head/cell/palette/outline/shadow, judged beside
  Elyra in frame, never alone; swap variant QC spot-check own folder.
## Environment / UI checks
- [ ] Layout from map-planner roll adapted to canon/height, anchors
  (west ford/bridge, Market Green, Alba's Hearth), never grid/arena;
  terraces/cliffs/stairs/bridges, not flat, not cramped.
- [ ] 5 layers: textures/trim/props/ground/light-life; calm grounds,
  busy objects; paths/doors/objective readable; no empty plots,
  no noise clutter blocking movement/sightlines.
- [ ] Texel density one ratio vs 128px sprite at 1080p (mixed density
  = cohesion FAIL); buildings scaled to 4-head sprite, door/path
  widths vs character measured; collision=visible footprint.
- [ ] Palette/value inside 64, per-location identity, RED telegraph
  only, sprite readability floor at night (fake pools/emissive first,
  real lights budgeted), occlusion fade/cutaway on walk route.
- [ ] No seams/cuts/repeat-lock at 1080p (repeat+transition proof
  where tiled), z-fight pairs named, draw calls/tris reported.
- [ ] UI/icons: readable at POCO size, palette reserve, identity
  match, touch targets (device NOT RUN until POCO).
## Blockers (FAIL any score)
Raw store art in public repo/redistributed; licence unknown; canon
broken; mirrored/missing dirs claimed complete; concept traced;
identity unreadable 1x; mixed scale tiers in scene; blur/mixels
unrecoverable; floating parts (support check side+3/4); isolated-only
proof claimed in-context; old-rule basis (Cainos/iso/640) as target.
## Known failures, encode don't repeat
Owner catches first: floating well parts, empty/flat town, style
clash beside town, boxy torsos/simple faces claimed 75-76.7 vs IQC
57-68, day/night ground grid, dark-on-dark merge, detail-as-noise.
Current proof art FAIL ~65/68 class, 9/320 frames: pipeline mechanics
proven, art not. Final art 0.
## Report format
Asset+version+tier · maker · QC · round · visual/style · axis tables
with measured evidence · Blockers · defects (measured+fix+owner) ·
temporal diff% · NOT RUN (in-engine/POCO/verdict as applicable) ·
proof paths · disposition. Candidate only.
