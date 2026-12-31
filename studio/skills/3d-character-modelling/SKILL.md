---
name: 3d-character-modelling
description: >
  How to make stylized 3D game characters as an agent (Eclipsia): proportions,
  anime/chibi head-face, hair clumps, topology, low-poly workflow, Blender
  headless/MCP + Marmor SDF routes, 640 3D-pixel fit, 64 palette, defect
  fixes, practice drills. Use before any character model lane.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.1", created: "2026-12-30"}
---

# 3D Character Modelling for Agents (Eclipsia)

Companions: blender-character (Blender head/face + MCP live loop),
marmor-character (Marmor SDF body/cloth), eyes-hair (eye/hair design
spec if present — do not duplicate it here), low-poly-character-3d
(silhouette/animation), blender-core (bpy execution; its routing table
names specialist skills NOT installed — treat as topic list, not paths).
This skill is the shared theory + drills.
Owner: quality > tokens, concept before model, models fit 640 pixel
art, 64 colours, candidate != done, IQC>=85 + owner verdict to lock.

## The one lesson
Characters fail from proportions/silhouette, not detail. Order is law:
numbers -> grey blockout silhouette (front/side/back/top) -> primary
forms -> secondary forms -> face/hair -> colour -> proof at game size.
Detail added to wrong proportions is waste; HQ closeup is secondary,
640 in-engine is the judge.

## Proportions (measure, write numbers)
- Realistic 7.5 heads; adult anime 6.5-7; moe/shojo 5.5-6.5;
  chibi 2-4 (commercial 2.5-3, head 33-40% height).
- Eye height % face: realistic ~10, adult anime 18-25, moe 28-33,
  chibi 30-40. Eyes LOW: eye line near head vertical midpoint,
  gap ~one eye width. High small eyes = doll/realistic drift.
- Chibi secondary: neck nearly absent, torso compressed, limbs short
  thick, hands/feet/hair oversized, head wider than tall (~1:0.9).
- Joint fractions adult: shoulder .82H elbow .63 wrist .49 hip .53
  knee .29 ankle .04. A-pose 45-60deg arms for modelling/rigging.

## Head/face construction
1. Clean head first, hair hidden. Sphere/subdiv cube scaled wider
   than tall; flatten front face plane to shallow curve (eyes sit
   flat, reads pixel); soft cheeks widest below eye line; small
   tapered chin; nose minimal wedge or mark only; excess loops =
   lumpy stylized face.
2. Check front/3-4/side/top/back-3-4 grey before features. Side
   profile: forehead-nose-lips-chin steps tiny in anime/chibi.
3. Eyes separate flattened objects (not carved sockets) for static
   pixel characters: almond, iris/pupil/glint zones, thick winged
   upper lash strip, thin lower lash, brow arc clear of fringe.
   Flat/unlit eye material survives pixelation.
4. Mouth/blush/brows are marks: shallow curve, flat sunk pads.
   Sculpted lips/nose at 640 = noise.

## Hair (biggest Elyra defect source)
Hair is shapes, not fibres: base cap/shell + 10-30 large tapered
locks (fringe 5-7). Recipe: shell >=6mm off skull for volume ->
locks as lens-section sheets/curves widest mid-length, soft point,
varied width/length/gap, clear gaps between clumps (fused = helmet)
-> side/back locks pushed out of shell -> root-dark/tip-light +
one highlight band. Curve route Blender: scalp verts to curves,
low-res bevel, taper radius, convert mesh. Marmor: sheet clumps
on SDF shell. Never: strand tubes (shardy), equal strands (comb),
cones (icicle/cat-ear), single smooth shell (helmet/ball back).
Eye windows in fringe (brows/lash visible), crown whorl radiating
locks, branching lock tips, clumps traced from concept sheet.

## Topology / low-poly game workflow
- Quad-dominant where deforming: loops around eyes (~12v), mouth
  (~16v, 3 loops), joints; no poles/ngons on deformation zones;
  even edge length; mirror X clipping during build.
- Static pixel hero: separate part objects OK (head/hair/eyes/trim),
  6-10k tris hero, LOD1 ~50%, decimate after subdiv, report tris/
  bbox/soles. Material count low; flat colour zones > texture detail.
- Tight cloth = grown body cut at hems; loose = sheets broad folds.
  Hidden skin sunk/deleted under cloth (poke-through).
- Rig after owner staging accept only; weights smooth across joints,
  range-test extremes, cloth clearance >0.

## Tool routes (honest capabilities)
- Marmor: code pipe, SDF melt (blend ~half thinner limb, limbs start
  inside trunk), fast repeatable, no brush sculpt. Best body/cloth/
  blockout; hair/face ceiling slab/flat if recipe skipped.
- Blender headless/MCP: scripted vertex shaping + render/screenshot
  feedback, not hand sculpting. Best head/hair refinement, curves,
  subdiv/smooth/displace, decimate, export checks. MCP 2.7.1 live
  (custom.blender connector): look/get_scene_info/execute_blender_code
  loop, DISABLE_TELEMETRY=1, paid generate_*/rig_model gated owner-only;
  same geometry quality as CLI, transport only.
- Image-to-3D: owner said no (Tripo free = public/non-commercial).
  Do not revive without owner.

## 3D-pixel fit (640, 64 colours)
Render at final pixel size, no AA, texel-snapped ortho, nearest
upscale, outline, uniform scale only. Make model hard/simple before
shrink: clear silhouette, 3-5 tones/material, consistent light,
thin parts >=2px or they flicker. Detail/softness becomes mud;
form/light/silhouette/contrast survive (t3ssel8r/Dead Cells lesson:
simple low-fidelity models, pixel carries it). Proof front/back/3-4
in-engine street + HQ closeup secondary. Palette 64 game-wide,
character 7-12 base colours.

## Defect -> fix table (Elyra failures)
- Helmet hair: shell too smooth/fused -> gaps, varied clumps, back
  locks out, highlight band, emissive lift if grey.
- Flat face: face plane too curved/eyes buried -> flatten plane,
  eyes forward separate objects, cheeks below eye line, chin taper.
- Slab clumps: sheets too wide/flat -> lens section, taper, bend
  along head curve, vary lengths, fewer bigger first.
- Icicle fringe: cones/sharp spikes -> delete crown spikes, sweep
  tufts flat, soft points, rounder clump tips.
- Dot/doll eyes: too small/high/round -> bigger, lower, almond,
  lash wing, glint.
- Squished: non-uniform scale/framing -> uniform scale, camera size
  so character ~150px at 640, check pitch foreshortening.
- Washed face/white cape: material/vertex-colour shader bug -> fix
  shader multiply COLOR before judging look.
- Banding: stepped vertex gradient -> height-mask smooth gradient,
  3-5 soft paint layers max.

## Practice plan (drills, each render front/side/640)
1. Grey heads: 3 proportion systems (adult/chibi/moe) silhouette only.
2. Face placement: eyes low/big vs high/small, judge at 640.
3. Hair: shell only -> +5 fringe -> +side/back, gaps check back view.
4. One full chibi head (practice proof in your_files/3d-learning).
5. Body blockout A-pose proportions, grey, in street scale test.
6. Cloth: grown bodysuit + cape sheet gradient, poke-through test.
Pass = silhouette reads grey at 640 before colour/detail allowed.

## Sources (own words, cherry-picked)
Anime Blender workflow (blockout->head->hair clumps->toon->outline,
chibi 1:1-1:2 extreme, flat face, minimal nose); chibi proportion
refs (2-4 heads, eyes 1/3 face low, hair separate shell); anime hair
guides (cap + 10-30 tapered locks, curve bevel taper, gaps); 3D-pixel
refs (render final size no AA, texel snap, simple models, palette
tones, thin >=2px); t3ssel8r interview (simple low-fidelity models).
Kagamins/polygonal-anime-modeling MIT (whorls/traced sheets/branching
locks, scripts not installed); Nerolithos anime-character-modeling
MIT code (eye windows/test matrix, not installed). Full URLs in
practice README. No packs installed, no paid tools.
