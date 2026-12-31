---
name: eyes-hair
description: >
  Anime/chibi eyes and hair for Eclipsia characters — flat/emission eye
  construction, lashes/brows, hair shell + curve/mesh clumps, fringe.
  Blender (headless/MCP) and Marmor routes, 640 pixel readability,
  64-colour palette. Use when eyes read as dots or hair reads as
  helmet / icicle fringe / slab clumps. Candidate until IQC>=85 +
  owner verdict.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Eyes & Hair (Eclipsia)

Owner rulings: models must fit game pixel art at 640 (2026-12-30
14:31), 64-colour palette (14:32), Blender yes (14:37), Blender MCP
get it (14:51), skills proactively when something feels bad (14:26),
quality over tokens. Elyra identity: fluffy lavender-white bob,
crimson almond eyes, broken gold halo, purple scarf. Concept frozen
is identity target; candidate != done; maker never self-QC.

Why Elyra kept failing here: dot eyes (too small, lit like skin,
buried in a round head), helmet hair (one smooth shell, no clump
splits), icicle fringe (sharp cones, equal strands), slab clumps
(flat boxes, no lens section). Every rule below targets one of those.

## Judge at 640 first
- In-engine Blazium 640x360 pixel pipeline is the judge; HQ closeup
  is secondary evidence. Uniform scale only.
- At game size an eye is roughly 2-5 px wide. What must read:
  dark lash silhouette + crimson block + one white glint pixel.
  Iris rings, lower shine, brow detail below that size is waste —
  build it only if it survives downscale or HQ is also shipped.
- Hair at 640 reads as silhouette + 2-3 value blocks: light crown,
  mid sides, dark underside/tips. Strand detail that does not change
  the silhouette is waste; clump gaps that break the outline are gold.
- Palette: 64 colours game-wide. Eyes: crimson, dark pupil/outline,
  white glint, optional pale sclera — 4 max. Hair: base, shadow,
  highlight, tip/underside — 4 max. Flat blocks, hard breaks,
  2-4 value steps per material, no gradient banding steps.

## Eyes — construction
Anime eyes are drawings placed on a head, not eyeballs in sockets.
Build flat, shade flat, size big, place low.

### Size and placement (write numbers before modelling)
- Eye line at about the vertical midpoint of the head (anime-low),
  never high on the skull. Chibi: eyes even lower and bigger.
- Each eye 1/5 to 1/4 of head width; gap between eyes about one
  eye width. Adult Elyra: almond, half-lidded, height 18-25% of
  face height. Chibi Elyra: taller/rounder is allowed, still almond
  outer corners, never doll-round circles on the adult.
- Flatten the face plane first (shallow curve, not a sphere front):
  flat eyes on a round head slope away and foreshorten to dots.
  This is the single biggest dot-eye fix.
- Tilt: outer corner level or slightly up for Elyra; inner corner
  lower. Mirror for symmetry, then break symmetry only in glint.

### Layer stack (separate objects, front to back)
Build as stacked flat pieces, each a separate named object so size,
colour and position stay editable. Back to front:
1. Sclera: flat almond disc, pale/off-white, slightly larger than
   iris. Optional at 640 if iris fills the almond; keep for HQ.
2. Iris: flat disc/almond segment, crimson, top clipped by upper
   lash line (iris touching/going under the top lid reads anime;
   full circle floating in white reads doll).
3. Pupil: dark, centred or slightly high, about 1/3 iris width.
4. Lower shine: small lighter-crimson crescent/loop at iris bottom.
   HQ only; delete if it muddies 640.
5. Glint: white, offset up-and-outer, ONE main glint (second tiny
   glint HQ only). At 640 the glint is 1 px — make it pure white
   from palette or it vanishes.
6. Upper lash: thick extruded strip following the top almond edge,
   winged flick at outer corner, tapering at inner corner. This
   silhouette is what reads at 640 — thicker than feels right in HQ.
7. Lower lash: thin strip or short ticks at outer-lower edge only;
   full lower outline closes the eye into a ring/dot — avoid.
8. Eyelid fold: thin arc above upper lash, skin-shadow colour.
9. Brow: thin tapered arc/strip above fold, dark lavender-brown,
   NOT buried under fringe — if fringe covers brows, raise fringe
   or lower brow until a gap reads, or drop brow at 640 honestly.

### Material: flat/emission, always
- Eye pieces use emission/unlit material (colour straight out, no
  lighting, no specular). Lit eyes shade grey, sink into the head,
  and read as holes/dots; flat eyes read as drawn.
- In Blazium terms: unshaded material or vertex colour with a
  shader path that does not wash it white. Verify in-engine —
  washed-white face/eyes is a material/shader bug, fix before
  judging the look. Same check for vertex-colour cape/hair.
- Alternative carved-socket route (socket recess + floating iris)
  only works with flat emission removing depth cues; for our
  code-built heads, separate flat pieces on a flattened face are
  simpler, movable, and survive pixelation better. Prefer pieces.

### Blender route (eyes)
- Start from a low-vert circle/almond outline traced to concept,
  inset loops for stroke/sclera/iris/pupil rings, subdivision for
  smoothness, crease the corner verts to keep almond points.
- Lash/brow/fold: single-vert strip extruded along the eye edge,
  solidified thin, tapered ends. Curve with bevel also works;
  convert to mesh for export.
- Shrinkwrap or manually conform pieces to the flattened face
  plane; keep a small constant offset so pieces never z-fight skin.
- Shape keys for blink/close only if animation needs it; static
  chibi pixel use does not. Concentric eye loops (~12 verts) only
  if the head mesh itself must deform.

### Marmor route (eyes)
- Flat almond discs/sheets slightly proud of the face surface,
  stacked with small depth offsets in the layer order above.
- Lash as a swept tube/strip along the top edge, winged outer end;
  brow as a thin swept arc. Glint as a tiny white disc — check it
  survives 640 or enlarge to 1 px equivalent.
- Vertex/material colour from palette; no gradients inside the eye.
- If eyes still read as dots in Marmor proof: enlarge eye width
  first, thicken upper lash second, flatten face third — in that
  order. Do not add detail to a dot.

## Hair — construction
Anime hair is a handful of large sculpted locks, not fibres.
Silhouette first, flow second, strands last (or never).

### Mass before clumps (kills helmet)
1. Hair cap/shell: duplicate top/side/back of skull, scale out
   >=6mm, one continuous mass inside the hairline so no scalp
   shows. Crown volume checked from above and side — flat crown
   reads helmet even with good fringe.
2. Split the shell into 5-15 primary clumps (fringe, part, over-ear
   sections, back fall). A smooth unsplit shell IS the helmet
   defect; clump boundaries with real gaps/overlaps fix it.
3. Each clump is a flattened leaf/lens: thick in the middle,
   thinning to edges and tip, widest about 1/3 from root. Slab =
   constant thickness box; icicle = cone tapering from root.
   Neither is a clump.
4. Tips overlap the clump beneath; roots push INTO the cap so no
   floating roots or scalp gaps at any angle, including from below.
5. Break mirror symmetry before finishing: varied clump width,
   length and direction, fringe asymmetric. Exactly mirrored fringe
   is the fastest 3D-model tell. Equal strands read as a comb.

### Fringe / bangs (kills icicle fringe)
- 5-7 clumps, varied width AND length, choppy uneven hem — but
  soft points, not sharp cones. Taper in the last third only.
- Fringe sits on forehead with air/volume at root, tips above or
  just touching brow line; brows must still read or be honestly
  dropped. Outer fringe clumps shorter and angled inward.
- No crown spikes/cat-ears: sweep crown tufts flat along flow.
  Any upward point at the crown reads as ears at 640.
- Side locks frame the face, off the cheek surface, ending at jaw
  or shoulder per concept; back clumps pushed OUT of the shell so
  strands read from behind — buried back clumps = smooth ball.

### Blender route (hair)
- Curve locks (preferred for shaping): Bezier path root-to-tip per
  lock, bevel depth or custom lens profile, radius taper for tip,
  duplicate and vary. 10-30 main locks total for a bob; convert to
  mesh, join, clean overlaps before export. Leaf-section mesh
  strand + curve modifier is the same idea with more control.
- Mesh locks: extruded plane/strip along lock direction, solidify,
  taper verts to soft point. Better when clump must be wide/flat
  (fringe) rather than tube-like.
- Hair cards (alpha texture strips) and particle/curve grooms are
  for realistic/cinematic hair — wrong tool here: alpha cards
  shimmer at 640, strand grooms do not read as solid anime clumps
  and do not export to game GLB as strands. Do not use.
- Toon shade: 2-3 hard value bands + one highlight band following
  crown flow; inverted-hull outline if the pipeline uses it.
  Highlight band placement sells fluff more than strand count.

### Marmor route (hair)
- Shell volume + clump sheets/solids with lens section, SDF-melted
  at roots into the shell so clumps grow out of the mass instead
  of sitting on it. Melt roots, keep tips/gaps crisp.
- Fringe as 5-7 varied sheet clumps with soft-point tips; side and
  back clumps as separate volumes proud of the shell.
- Colour by height/flow mask: lavender-white crown, mid lavender
  sides, deeper purple underside/tips, one highlight band. Slight
  emissive lift if hair greys under studio light — grey helmet is
  a colour defect, not only a shape defect.
- Strand tubes are banned for Elyra hair: tubes read shardy/helmet
  in every past pass. Sheets and lens solids only.

### Colour and light
- Hair base lavender-white must stay light against dark cape/scarf
  at 640; if bob merges with background, darken underside/tips,
  not the crown.
- One soft cast-shadow rim on forehead under fringe (anime hair
  shadow) helps seat the fringe; keep it a flat palette step.
- No single flat colour (helmet), no many-step gradient (banding).
  3-4 palette steps, hard breaks.

## Work order (both routes)
1. Clean head, flattened face, no hair — check front/3-4/side/top.
2. Eyes placed and sized on clean head; 640 check: lash + crimson
   + glint read? If not, fix size/lash/face-flatness now.
3. Hair cap mass; silhouette check grey/uncoloured.
4. Primary clumps, fringe first, then sides, then back.
5. Colour blocks from palette; highlight band; forehead shadow.
6. In-engine 640 front/back/3-4 + HQ head closeup. Iterate:
   render, list defects, fix combined, re-render. Side view is
   mandatory — front view hides crown/fringe volume problems.

## QC checklist (state which remain, maker never self-QC)
Eyes: dot eyes? doll-round adult? iris floating full-circle?
lash silhouette reads at 640? glint survives? brows buried?
eyes grey/washed (material bug)? asymmetric drift?
Hair: helmet shell unsplit? icicle/cone fringe? cat-ear crown?
comb-equal strands? slab clumps? buried back clumps / smooth
ball back? grey hair? banding? floating roots / scalp gaps?
mirrored fringe? silhouette breaks at 640?
Gate: independent IQC >=85 + style >=85 to lock; 70-84 usable
candidate; <70 redo. Owner verdict final. Report tris, route
(Blender headless/MCP or Marmor), palette colours used.

## Sources (technique adapted, own words; cherry-picked)
- arjun988/blender-skills `hair-groom` (MIT): flow first, clumps
  over spaghetti, silhouette over strand count, scalp coverage;
  its game-card/cinematic-groom routes rejected for anime pixel
  (see below), principles kept.
- arjun988/blender-skills `character-artist` (MIT): hair method
  table (stylized mesh for lowpoly/stylized), concentric eye loops
  for deformation, proportion blockout order.
- arjun988/blender-skills `anime-style` (MIT): flat tonal regions
  2-4 steps, hard breaks, hair as masses, eyes/hair proportion
  language, emission+ramp graphic regions.
- Anime Blender workflow guides (build-an-anime-character.wiki):
  flat emission eyes, iris loop construction with lower shine,
  lash/brow as extruded strips, carved-socket alternative.
- Anime hair guides (omnikit3d, reformsculpt): cap + 10-30 tapered
  curve/mesh locks, leaf/lens clump section, split shell into
  5-15 clumps to kill helmet, break fringe symmetry, toon bands.
- HairMesh/CataRackta workflow descriptions: lock defined by edge
  curves with surface walls, fringe upper/lower boundary control —
  technique noted, addon NOT installed (script-bearing, headless
  fit unproven; revisit only if curve locks keep failing).
Rejected: particle/strand hair grooms and alpha hair cards (wrong
read at 640, no GLB strand export), itsmesarath hair-fur skill
(script-executing, safety CAUTION, realistic groom), paid eye/hair
asset packs and Gumroad rigs (owner no spend), whole skill packs
(anti-sprawl; blender-character already routes head/face), realistic
eye construction (sclera/cornea specular setups — doll/hole read
in anime pixel). No external skill installed wholesale; this file
is the adapted dedicated skill.
