---
name: marmor-character
description: >
  Elyra-grade stylized character modelling in Marmor (scripted/headless;
  Blender also owner-approved 2026-12-30 14:37 + MCP 14:51 — Marmor for
  SDF body/cloth, blender-character for head/face/hair refinement). Proportions, SDF-melted body, hair
  shell + clumps, anime face/eyes, tight cloth as grown body, cape sheets,
  gloves/boots, materials/paint, LOD/collision, render proof, QC gate. Use for
  Elyra/cast/mob character builds. Candidate until IQC>=75 + owner verdict.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.1", created: "2026-12-30"}
---

# Marmor Character (Eclipsia)

Why this exists: code-primitive Elyra capped IQC 68-72 (flat face, shardy
fringe, flat cape panels, banding). The fix is not more primitives — it is
SDF melting, a hair shell with clumps, and cloth derived from the body.
Marmor binary is GPL-3.0-or-later: use the binary and read its bundled
guides (`marmor skills marmor-characters|marmor-organic|marmor-reference|
marmor-faces|marmor-topology|marmor-game-assets`) for technique; never copy
bundled text/code into repo or skills. Consult `marmor spec --topic T`
before scripting; do not guess syntax. Keep the `.pipe` beside the GLB.

## Order of work (never reorder)
1. Proportions from the frozen concept, measured, written as numbers.
2. Grey blockout, silhouette only. Fit front + side before any detail.
3. Melted body solid. 4. Hair shell + clumps. 5. Face/eyes.
6. Cloth (tight = grown body, loose = sheets). 7. Hard trim (halo, cuffs).
8. Paint/materials. 9. LOD/collision/anchors. 10. Proof renders + IQC.
A wrong proportion is one number at step 2 and fifty at step 8.

## Proportions (adult anime woman, Elyra concept5; chibi variant below)
- 6.5-7 heads tall (adult, not chibi, not 7.5 realistic). Head = H/6.75.
- Joint heights as fraction of H: shoulder .82, elbow .63, wrist .49,
  fingertips .38, hip .53, knee .29, ankle .04. Legs equal, hip-knee-ankle
  in one front line even when stylized.
- Eyes low: eye line ~52-55% down the head; eye height 18-25% of face
  (seinen-adult, crimson almond half-lidded — not round doll eyes, the
  identity1 defect). Nose/mouth minimal marks, soft pointed chin.
- A-pose arms ~45-60 deg down for modelling; never arms against body
  (weights bleed hand-to-thigh, cape hides arms back-on).
- CHIBI variant (current Elyra direction): 2.5-3 heads, head 33-40% of
  H, wider than tall (~1.0:0.9), neck nearly absent, torso compressed,
  limbs short/thick, hands/feet/hair oversized, eyes 30-40% of face and
  LOW (eye line ~head midpoint), gap ~one eye width. Adult joint
  fractions above do NOT apply — re-measure blockout from concept.
  Cape/scarf/halo scale up with head; thin trim >=2px at 640 or cut.
  Dedupe: eyes-hair (if present) = eye/hair design spec; this skill =
  Marmor body/cloth execution, blender-character = Blender head loop.

## Body: one melted solid, not stacked primitives
- Trunk/limbs/neck as cross-section tables: per height row give half-width,
  front depth, back depth; interpolate smoothly (`loft`/`skin` over a
  skeleton stick figure, two radii per point: half-width, half-depth).
- Join with smooth union / `weld(b, r)` / `sdf_union(..., blend=)`:
  blend radius ~half the thinner limb. Less = crease, more = limb swallowed.
  Start each limb inside the trunk, never on its surface. Vary radii ~10%
  and offset points sideways — straight tapers read as pipes/candles.
- `to_mesh(voxel=...)`: voxel ~1/4 of thinnest radius; `threshold=0` keeps
  size. Then `smooth_verts` to remove voxel steps before any sculpt/paint.
- Sculpt order if needed: broad swellings, then creases, then fine detail,
  gentle smooth last. Brush radius >= 3 edge lengths or strokes sawtooth.

## Hair: shell first, clumps on it (kills shardy fringe / helmet hair)
1. One shell traced from front/side/back, standing >=6mm off the skull,
   crown checked from above. Fluffy bob = shell volume, not strand tubes.
2. Clumps on the shell: curved sheets (`sheet`, small thickness), lens
   cross-section widest near middle, tapering to a point. Fringe = 5-7
   choppy clumps of varied width/length/gap — equal strands read as a comb.
3. Big clumps first, 2-3 thin loose ones last. No single hairs.
4. Side locks lie 5-15mm off the chest/shoulder surface; measure, don't eyeball.
5. Paint: lavender-white base, darker root/underside via crevice/ridge
   paint masks, one soft highlight band. No flat single colour (banding defect).

## Face / eyes
- Eyeball is its own sphere; iris/pupil as material zones on it
  (`mat(..., faces="in_sphere(...)")`), crimson iris, dark pupil, small
  emissive-ish highlight. Lids as rings lying on the ball, upper lid heavy
  for half-lidded look; lid corners pinned.
- Face plane slightly flattened front, cheeks soft; brows thin dark arcs
  above eyes (paint or thin sheet), mouth one small line. At 640 the eyes
  are 2-4px: silhouette + crimson dot must read, detail beyond that is waste.

## Cloth
- Tight (bodysuit, gloves, thigh boots): same body solid grown ~2mm, cut at
  hems, edge rolled for thickness. It fits because it IS the body. Delete or
  sink hidden skin 3mm under cloth — two bending layers always poke through.
  Gloves/boots can be same mesh, different material zone, no second layer.
- Loose (twin flame cape, scarf tail): `sheet` through cross-sections at
  several heights, ~3mm thick, separate inner side (purple lining). Folds =
  few broad waves growing toward hem; flame tips = varied pointed tongues,
  black at top grading to purple at tips via paint mask by height, not
  banded vertex steps. Cape panels angled out so arms/back stay visible.
- Scarf: tube/sweep with flattened elliptical section along a diagonal path,
  tail as sheet; not a collar slab, not a ribbon.
- Hard trim (broken segmented gold halo, cuffs, chevrons, waist gem):
  simple solids, small bevels to catch light, metallic gold material,
  purple gems slightly emissive. Halo segments thick and separated.

## Materials / paint
- Flat stylized zones + soft paint layers: crevices dark, ridges light,
  gradient by height/angle masks. 3-5 soft layers max; stripes/camo = fail.
- Palette from concept5 only: lavender-white hair, crimson eyes, gold halo,
  deep purple scarf/cape lining, black bodysuit + purple V trim, skin warm.
- Draw seams/trim lines in paint; model only silhouette-changing detail.

## Game packaging
- `game_ready(target_tris=..., lods=[1.0,0.5], collision="convex_parts")`
  after clips/pose tests; hero ~6-9k tris is fine for POCO hero, LOD1 ~50%.
- Embed `ANCHOR_*` nodes in the GLB (verified, not external sidecar).
- Weights as function of position (smooth step across joints) or
  `data_transfer` from body to cloth — never compute cloth weights twice.
- Range test: pose each joint to extremes on a copy; `clearance(cloth,skin)>0`
  in every pose. No rig/set work before owner staging accept.

## Proof + QC gate
- Strict eval PASS, WT=ok NM=0, bbox height as ordered, soles z=0.
- Renders: front HQ, back HQ, 3/4, top (crown), 640x360 game-size in street
  context, concept-beside-model. Grey silhouette check before colour check.
- Judge in order: silhouette? proportions? count of features? colours in
  right places? detail? Independent IQC >=75 + style >=75 to lock;
  70-74 usable candidate only; <70 redo. Maker never self-QC. Owner verdict final.
- Known defect checklist (past Elyra failures): helmet/curtain hair, round
  doll eyes, scarf slab, flat cape panels, purple banding, sawtooth flame
  tips, arms hidden by cape, narrow open-back column, stiff bodysuit V,
  shardy fringe, flat face. State which remain; candidate != done.

## Sources (technique, own words)
- Marmor bundled guides listed above (read via CLI, GPL, not copied).
- andrewtdiz/anime-pilot anime-character-in-code body reference (GitHub):
  SDF body tables, hair shell+clumps, tight cloth grown from body.
- Anime proportion references: 6-7 heads adult, eye 18-33% of face by substyle.

## Docs sweep additions (2026-12-30, Marmor 0.8.0 guides, own words)
- Sculpt in Marmor is real: `multires` + Blender-style `sculpt` brushes
  (inflate/crease/clay/pinch/pose/cloth), symmetry, scripted strokes.
  Practice proof `~/workspace/your_files/marmor-learning/sculpt.pipe` PASS;
  displacement per dab is small (strength squared) — verify log numbers.
  Still scripted-blind: render-check every stroke batch, no hand feel.
- Subdivision: `subsurf` + creases for cage-built heads/bodies;
  `remesh(mode="quad", symmetry="x")` retopo after SDF melt so loops
  exist at joints/eyes/mouth before rig/shape keys.
- Faces: shape keys (blink/jaw/smile/brow) + eyelids on eyeball available;
  at 640 only blink + mouth open read — build those two, skip viseme sets.
- Paint: bake required or export is plain colour; height/crevice/ridge
  masks for hair gradient + cape; 0.9 colour fixes pending, verify export
  colours in-engine every time (vertex-colour cape bug precedent).
- Animation: joints/bones/shape-key clips in GLB, `game_ready` keeps
  clips+sockets; extreme-pose clearance test before handover.
- Benchmark: upstream blind test preferred Blender detail 31/36 vs Marmor
  3/36 — Marmor = fast body/cloth/blockout, Blender+MCP/HairMesh =
  head/face/hair refinement. Route by part, not by loyalty.
- Full language/topic map: sculta-marmor-3d skill v2.0.
