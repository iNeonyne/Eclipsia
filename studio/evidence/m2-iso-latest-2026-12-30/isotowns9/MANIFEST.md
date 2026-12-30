# isotowns9 - candidate only, do not integrate
Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (same score as towns8: walk +
woodcutter fix gained, manual leg construction lost it back).
Look verdict Neonyne's, independent QC owed, beside-real Cainos NOT RUN,
in-engine NOT RUN. No raw Cainos/store PNGs, no spend/push/publish.

## Method (honest): MANUAL PIXEL EDIT, disclosed, not image-gen
Pillow surgery via clean_isotowns9.py on isotowns8 clean sprites.
Walk: legs below apron hem (y>=49) redrawn as trouser/boot polygons in colours
sampled per role/dir from towns8 legs; upper body/apron/tools unchanged except
1px bob on frame B. Frame A = right leg forward (baseline foot down-diagonal,
left trailing lifted); frame B = LEFT leg forward crossing to the baseline
foot, right trailing lifted back = opposite-leg stride. SW leg layer is the
mirrored SE leg geometry (disclosed; SW upper bodies remain towns8's own).
Farmer hoe shaft below hem restored from towns8. No arm swing (roles carry
tools/trays). No Pixel Snapper/Unfaker claim. Shadows reused towns8
(#39160A alpha77 separated).
Woodcutter second axe: low-saturation grey blade cluster at apron hem
recoloured to brown apron tones, value preserved - SE 35px,
SW 33px; NE/NW back views had no such cluster (0px, main
axe only). One axe per woodcutter now.

## Walk measurement (alpha IoU a vs b, lower = more opposite)
Leg region (y>=49) IoU mean **0.469**
(range 0.456-0.52); below-hem (y>=51) IoU mean
0.412;
full-sprite IoU mean 0.802 (upper static by design).
Forward/trailing boot design spans per role/dir in walk_stats.json (alpha
components merge at frame-B leg crossing); forward foot stays on baseline
y=59 both frames, trailing foot lifted (max y 54-57).

## Pack
48 sprites = 6 roles x (idle SE/SW/NE/NW + walk_a/walk_b SE + walk_a/walk_b SW),
64x64 baseline y=60, 46-48px adult muted identity kept, + 48 separated shadows,
anchors.json, walk_stats.json, numbered 1x proof, preview 2x,
walk_cycle_se.gif + walk_cycle_sw.gif (2-frame, 280ms, 3x proof),
in-situ 1280x720 day + night still-light on isolayout8 dense town
(12 walk-frame townsfolk 1x Y-sorted, composite-only brighten x1.15, proof only).

## QC 46/60 (towns8 was 46/60)
+ walk cycle SE/SW all roles, opposite leg measured; + woodcutter one axe.
- redrawn polygon legs / straight apron-hem join visible at zoom.
## Honest fails
Manual-edit construction visible at zoom (polygon legs, boot shapes, hem join);
upper body static except bob, no arm swing, tools rigid; SW legs mirrored
geometry, not independent; no NE/NW walk frames; 2-frame cycle only, no
pass/contact in-betweens, in-engine timing/stride-vs-speed NOT RUN;
true dimetric diagonal still NOT proven (front/back 3/4, towns8 flip stands);
mirror IoU ~0.879 differentiated not independent poses (towns8);
painterly-soft 1x, detail above Cainos Basic exact; scale vs door in-engine
NOT RUN; in-situ town composite not engine scene, layout8 fails stand.
