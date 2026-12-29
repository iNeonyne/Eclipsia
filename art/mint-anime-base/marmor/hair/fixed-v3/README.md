# Elyra hair fixed-v3 — candidate only, separate clumps
Cut/fix lane from v2 (56 parts / 8,620 tris). Blender CLI grey+wire, no
colour/texture/rig, not attached/integrated/pushed.

Result: 65 separate parts / 5,970 tris (budget <=6,000), bbox
0.278x0.261x0.289 m, z 1.425-1.715. Marmor inspect GLB: WT=ok NM=0 B=0,
2% slivers.

Cut: clump section 8->6 seg (7 kept fringe/sidelocks), profile 8->7 rings,
cap 40x10 -> 24x6, dropped 2 inner bob + 2 top clumps; spent savings on
9 narrower swept fringe clumps + 4 wisps, 9 grooved back-top clumps,
centre crown-back clump, 5 front-top + 3 groove fillers.

Fixes (4 passes):
1. Fringe blocky -> narrower, swept, soft-point profile, wisps seal gaps.
2. Back dome smooth -> narrower staggered back-top clumps (grooves),
   crown-back clump. Root cause found: cap was inside the head
   (back y 0.108 vs head 0.132), dark dome was head poking through;
   cap enlarged outside head, clumps pushed out.
3. Hairline dark patch: still visible in fit renders but proven halo
   cast shadow, not geometry — see fit_front_nohalo_check.png (band
   carries halo glyph pattern; fringe/hairline clean underneath).

FAIL remaining: not 1-to-1 — crown/back upper dome still smoothish,
fringe tips still spiky in wire view, side locks pointed, no strand
grooves, bob wider than v2 (0.278 vs 0.252 m), face untouched.
NOT RUN: user look verdict, colour/texture/UV, rig, attach, in-engine, device.
