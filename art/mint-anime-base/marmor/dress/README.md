# Elyra dress mesh — candidate only

Grey mesh only, no colour/texture. User look verdict pending; nothing integrated.

## Built
- Sleeveless fitted bodice with shoulder straps, bare upper arms, diagonal wrap seam,
  princess seams, waist trim + flush clasp.
- Open back (spine area unobstructed for the 3 short blue cores, back view rendered).
- High-cut hips with pointed hip flaps and chain strands; no centre front panel.
- Long tattered skirt as separate parts: left/right side panels + split left/right
  back panels with centre slit, each with a darker inner-lining shell
  (purple lining later; grey here).
- Parts stay separate for rig/cloth work: bodice, straps, hip flaps, 4 skirt
  panels, 4 linings, trim, clasp (15 dress parts).

## Review / fix loop
1. v1: bust clipped through bodice, rectangular front apron, stiff wide skirt cone,
   chevron folds. Independent review: FAIL, fix list applied.
2. v2: wider bust/hips, narrower waist, raised front hem, narrower/shorter panels,
   smoother folds, shoulder straps added. Bust still poked at apexes.
3. v3: flattened front profile (superellipse), bust covered; waist tapered.
4. v4: side-panel front edges moved behind thigh, back panel split with centre
   slit, diagonal seam replaces underbust ring, flush clasp, hip flaps + chains,
   higher side cut. Back view rendered and checked: open back clear.

## Proof
- Marmor `--scene --strict` PASS: dress 15 parts, assembly 21 parts, all
  watertight NM=0.
- Dress GLB inspect: 13,884 verts / 27,688 tris, 0.50 x 0.39 x 1.23 m.
  Dense sheet grids; decimate/retopo owed before game use.
- Renders: quad (F/R/T/ISO) + back, grey + wire, dress-only and assembly.

## NOT RUN / owed
- User look verdict, colour/texture, UVs, rig/weights, cloth sim, in-engine,
  device. Hip cutout is a high side cut + flap/chain, not a true oval hole.
- Scarf mass in assembly is the pre-existing scarf part, not part of the dress.

## v5 bodice/skirt fix (2026-12-29)
- Corset bodice: sharper waist profile + concave cinch, stronger bust lobes,
  less-flat front, vertical fold undulation, double waist bands, 8 boning
  seams, front waist lacing crosses, stronger underbust seam. Pass 1 cinch
  clipped base at waist sides (skin gaps in render); pass 2 widened waist
  profile / softened cinch / pulled lacing onto surface.
- Skirt: stronger travelling folds, more flare, curled front/back edges,
  deeper tattered hem points, back-panel folds/sway; lining offset widened.
  First fold amplitudes self-intersected in Marmor strict; reduced until PASS.
- Marmor `--scene --strict` PASS 15 parts WT NM=0; dress 39,186 tris
  (denser grids/trim — decimate/retopo still owed). Candidate only.
