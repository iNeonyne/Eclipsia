# Town capture + placement visual check — cycle2

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


**Capture PASS / Visual FAIL.** Real Blazium 0.9.149 renderer, Xvfb +
Mesa llvmpipe (OpenGL Compatibility), 1280x720, UI hidden, camera
rot (-35.264, 45, 0) verified in log. Stock `tools/capture_town.gd`
has no shrine view, so `capture_town3.gd` here = its copy + shrine
street (size 16 @ (-8,0,-6)); no project code/scene touched.
Attempt 1 (1920x1080, stock frame waits) timed out 240 s under load
(load ~11.6, Blender+perf lanes; hung after `BRIARFORD_MODELS
placed=127`). One retry, leaner waits/720p: PASS in 35 s, all 3 shots.
Logs: `capture.log`, `capture-retry.log`.

Pics: `town_whole.png` (ortho 52), `town_plaza.png` (12),
`town_shrine_street.png` (16), `town_whole_centre_crop.png`
(inspection crop of whole, not a separate render).

## What reads well
Core cluster is organic: varied yaw/scale cottages ring plaza, well
focal, stalls/banners/lamps ring without blocking lanes. Route02
moves hold visually: shrine lane between flanking cottages is clear,
stall/lamp/crates/banner show no visible interpenetration in any
view; named clipping pairs not seen. Shrine is the clear landmark
from plaza/whole.

## Defects ranked
1. **Ground flat/sparse (worst):** one uniform green slab, featureless
   grey plaza disc/street ribbons fading into grass; no paving, wear,
   transitions, elevation or contact grounding. Outskirts empty:
   isolated houses/stalls/lamps, two grey-green vista slabs W/E,
   purple capsules E/S stranded in fields. Slab edge+void visible at
   ortho 52 (framing artifact, but ground extent is too small).
2. **Shrine approach unreadable:** white untextured ramp/terrace stark
   against town, ramp foot lands in grass — no paved lane plaza→ramp,
   so sightline works but route doesn't read. Shrine scale/style
   (blue roof, white marble) clashes with red-tile cottages.
3. **Canopy/vegetation saturation clash:** W tree cluster = merged
   dark-green flat-shaded blobs overhanging cottage roofs; neon-lime
   grass tufts/bushes scattered on plaza/streets vs pastel pixel-
   textured houses — three green families, none matching.
4. **Repetition/style mix:** near-identical red-tile cottages; S stall
   row (yellow/blue/teal awnings) lines up on grass with no street;
   SE blue pond patch abrupt, road crosses it; NPC nameplates still
   visible with UI hidden; one NPC head occluded behind stall awning.

## Next town ticket
TOWN-GROUND-01: ground/plaza/street material pass (paving pattern,
edge transitions, wear, shrine lane paved plaza→ramp foot, ramp/
terrace stone texture) + pull in or dress outlier props/houses and
vista slabs; then re-capture same 3 views. Canopy recolour after.
