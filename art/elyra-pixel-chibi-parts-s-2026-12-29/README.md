# Elyra pixel-chibi canon S parts — candidate

Canon ref (user override 2026-12-29): `workspace/user/files/1000536793_35_sc5o.png`
figure 1 S front. Cape panels black with purple flame lining (NOT chained ribbon),
purple scarf wrap, thin gold halo with purple diamond, arms visible (bare upper
arms + long gloves), one purple waist gem, centre panel, thigh boots.

13 transparent parts in `parts/`, master 512x768, ground pivot (256,744),
pivots/bones/draw order in `manifest.json`. Painted-under bands + rounded joint
discs are nearest-colour fill approximations, not hand-painted cleanup.
Regenerate: `python3 make_parts.py`.

Status: candidate only, not final/rig-ready, Gate 1A 0/18, user look verdict owed.
Flaws: polygon cuts carry neighbour slices (cape/glove/torso edges), upper-arm
skin slivers narrow, scarf wrap small with hair-edge slices, halo thin/fragmented
at master scale, black outfit vs dark bg edges rough, no Unity rig test yet,
proportions ~3 heads (taller/narrower than earlier chibi), at 150px hair/eyes/
scarf/flame lining read, gold/gem/halo small, black body merges on dark bg.

Other directions plan (ref sheet already has SE/E/NE/N figures):
1. Repeat same 13-part cut per direction from figures 2-5, same master/pivots
   adjusted per view (SE scarf tail visible left, E single cape panel + tail,
   NE/N open back + cape panels merge, halo ellipse tilt per view).
2. Mirror SE/E/NE for SW/W/NW = 8 played. Total 65 authored parts.
3. Hand cleanup in Krita/Pixelorama: neighbour slices, painted-under true paint,
   rounded joint discs, halo redraw thicker, simplify gold for 150px.
4. Unity 3D-rig test S first: idle/run/dash/attack, direction swap by angle,
   yaw-lock vs texture swap, then SE/E/NE/N sets. Device proof owed.
