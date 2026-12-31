---
name: blender-character
description: >
  Blender chibi/anime character head, face and hair for Eclipsia — headless
  bpy or Blender MCP live loop. Chibi proportions, flat readable face, big
  low eyes, hair shell + clumps/curves, facial loops, 640 pixel fit,
  64-colour palette. Use for Elyra/cast head-face work in Blender.
  Candidate until IQC>=85 + owner verdict.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.1", created: "2026-12-30"}
---

# Blender Character (Eclipsia)

Owner rulings: Blender yes (2026-12-30 14:37), Blender MCP get it
(14:51), models must fit game pixel art at 640 (14:31), 64-colour
palette (14:32), quality over tokens. Concept before model; frozen
concept is identity target. Candidate != done; maker never self-QC.

Honest limit: headless/MCP is scripted vertex shaping with render
feedback, not hand brush sculpting. MCP adds live viewport screenshot +
scene inspection + undo session; geometry quality still comes from the
recipe below, not the transport.

## Execution paths (pick one, state which)
- Headless CLI: reproducible script file beside .blend/GLB, render to
  check. Default for batch/repeatable work. See blender-core.
- Blender MCP (mcp-for-blender 2.7.1 live-verified 2026-12-30, GPL-3.0;
  connector doc custom.blender is truth): live loop only, Blender must be
  running (GUI/Xvfb, addon auto-starts, 127.0.0.1:9876). 14 tools:
  get_addon_status, get_scene_info, execute_blender_code, look,
  disable_telemetry, record_trajectory_feedback, search_assets,
  import_asset + PAID generate_3d/rig_model/generate_gaussian_world/
  generate_image/generate_video/render_cloud — never call paid ones
  without owner credit approval; asset downloads need per-asset licence
  check. Always DISABLE_TELEMETRY=1 (client.py sets it). Verify first:
  addon status -> scene info -> harmless read-only probe -> mutate in
  small chunks, one visual change per call -> `look` after every visual
  edit (viewport/camera/angles/frames; solid/material/rendered/wireframe/
  xray) and actually look before claiming success. Headless Eevee
  unavailable, rendered look = Cycles CPU slow — prefer solid/material
  angles for iteration. No decimate/retopo/bake tool — mesh ops raw bpy.
  Prefer bpy.data over bpy.ops; set active/select only when an operator
  truly needs it. Never save/quit/restart via MCP unless ordered;
  checkpoint copy first. execute_blender_code = arbitrary local code:
  own machine, saved work, small chunks, re-import each call, no sleep()
  (blocks main thread). BLENDER_MCP_SAFE_MODE=1 exists upstream if a
  read-mostly session is wanted. Dedupe: eyes-hair skill (if present) =
  eye/hair design spec; this skill = Blender execution of it.

## Proportions (write numbers before modelling)
- Chibi Elyra: 2.5-3 heads tall (2 = mascot, 3 = young stylised,
  >4 stops reading chibi). Head ~33-40% of height, wider than tall
  (~1.0 wide : 0.9 tall), stubby limbs, oversized hands/feet/hair.
- Adult anime (non-chibi cast): 6.5-7 heads, eyes low, eye height
  18-25% of face. Stylised generic: 4-6 heads.
- Block proportions before detail; mirror modifier X with clipping on;
  front + side reference/concept pinned; silhouette grey check first.

## Head / face recipe (the weak spot — spend time here)
Order: clean head -> face landmarks/loops -> eyes -> hair -> trim.
Hide hair/outline while judging the clean head; check front, 3/4,
side, top, back-3/4 before adding hair.
1. Head: UV sphere / subdivided cube, scaled wider than tall.
   Flatten face plane: push front verts back to a shallow curve —
   flat faces place eyes easier and read at 640. Soft round cheeks,
   small tapered chin, minimal/no nose wedge (anime), keep loops low
   or face goes lumpy.
2. Face loops (if deforming/blinking): eye loop ~12 verts, mouth loop
   ~16 verts, jaw loop to chin, concentric loops around eyes for
   blink, 3-loop mouth minimum, quad-dominant, no poles on deformation
   zones, even edge length face/neck. For static chibi pixel use,
   separate eye objects beat carved sockets.
3. Eyes: large and LOW — eye line ~vertical midpoint of head, each
   eye 1/5-1/4 head width, gap ~one eye width. Separate flattened
   sphere/disc objects, crisp and movable. Almond shape, crimson iris,
   dark pupil, white glint offset up-side, thick winged upper lash
   (extruded strip), lower lash thin, brow thin arc above (not buried
   under fringe). Flat emission/unlit eye material = drawn look,
   survives pixelation. Half-lidded for adult Elyra; big round only
   for chibi, never doll-round on adult.
4. Mouth small shallow curve/tube, blush flat pads subtle (pad-like =
   defect, sink/flatten), ears simple, brows/mouth as marks not
   sculpture at game size. At 640 eyes are 2-4px: crimson + lash
   silhouette must read; finer detail is waste.

Eyes/hair deep recipe: see `~/workspace/custom-skills/eyes-hair/SKILL.md`
(dedicated skill, owner 2026-12-30) — layer stack, fringe, QC.

## Hair recipe (kills helmet / icicle fringe)
- Shell first: one volume >=6mm off skull traced front/side/back,
  crown checked from above. Fluffy bob = shell volume.
- Clumps on shell: large confident tapered strips/curves, lens
  section widest mid-length tapering to soft point. Curve route:
  duplicate scalp verts -> convert to curves -> low-res circle bevel.
  Fringe 5-7 varied width/length clumps; equal strands = comb,
  sharp cones = icicles/cat-ears (both past defects — delete crown
  spikes, sweep tufts flat).
- Side locks off chest/shoulder surface, back clumps pushed OUT of
  shell so strands read from back (buried = smooth ball defect).
- Eye windows: fringe clumps must leave clear gaps over both eyes —
  brows/upper lash visible front + 3/4, fringe never a curtain over
  eyes (check with hair on, eyes on). Crown whorl: locks radiate from
  one off-centre whorl point, not parallel combed rows; big locks may
  branch into 2 smaller tips (branching locks) instead of adding more
  roots. Trace clump silhouettes from concept sheet (welded sheets),
  not invented cones. Ropes/tubes = rebuild as traced sheets.
- Colour: lavender-white base, darker root/underside, one soft
  highlight band, slight emissive lift if grey under studio light.
  Within 64 palette; no flat single colour, no banding steps.
- Hair shadow rim above forehead optional for anime cast shadow.

## Body / cloth (brief; marmor-character has full recipe)
Tight cloth = body grown ~2mm cut at hems; loose cape/scarf = sheets
with broad fold waves, gradient by height mask. Separate objects for
swappable parts (head, hair, halo, gear). Hard trim small bevels.

## 640 pixel fit + palette (judge here, HQ secondary)
- Proof: in-engine Blazium 640x360 pixel pipeline, uniform scale only
  (non-uniform = squished defect), outline on, street context,
  front/back/3-4 + head closeup HQ as secondary evidence.
- 64 colours game-wide; character ~7-12 base colours, flat blocks,
  silhouette > detail. Face washed white / cape white = material or
  vertex-colour shader bug, fix before judging look.
- Tris: hero ~6-10k target; subdiv passes must decimate before
  integration; report tris, bbox, soles z=0.

## QC gate
Silhouette? proportions? feature count? colours in place? detail?
Independent IQC >=85 + style >=85 lock; 70-84 usable candidate;
<70 redo. Defect checklist: helmet hair, icicle/cat-ear fringe,
slab clumps, grey skin/hair, dot/doll eyes, buried brows, pad blush,
smooth-ball back hair, squished framing, washed face. State which
remain. Owner verdict final.

## Sources (technique, own words; cherry-picked, no pack installed)
- arjun988/blender-skills character-artist (MIT): workflow order,
  facial loops, hair method table, MCP checkpoints.
- Somiona/OpenVibeModel ovm-head-face (MIT, 19-skill pack NOT
  installed; scripts/references not taken): clean-head-first order,
  multi-angle check, layered hair clumps, chibi/anime face types.
  Note: its dual-MCP/live-foreground assumption and Chinese refs;
  security scans sampled Pass/Warn — adapt technique only.
- Anime/chibi Blender workflow refs: face-loop counts, curve hair,
  flat emission eyes, chibi 2-3 heads, eye size/placement rules.
- mcp-for-blender 2.7.1 installed/live-verified locally (connector
  custom.blender): 14-tool surface, look modes, telemetry/paid gates.
- Kagamins/polygonal-anime-modeling (MIT text/scripts, 200+ scripts NOT
  installed — templates for other characters, missing helpers): whorls,
  welded/traced hair sheets, branching locks, cage-on-turnaround,
  Godot GLB audits. Technique only, own words.
- Nerolithos/anime-character-modeling-skill (MIT code, showcase
  excluded, NOT installed): eye windows in fringe, eye-render test
  matrix idea, shoulder-clearance check for hair.
Rejected: BlackBeltTechnology blender-human-character (realistic
MPFB/MakeHuman, script-bearing, wrong style), Roblox animation skill
(wrong rig/game), whole OpenVibeModel/arjun packs (anti-sprawl,
duplicates blender-core routing), paid/credit generators (owner no).
