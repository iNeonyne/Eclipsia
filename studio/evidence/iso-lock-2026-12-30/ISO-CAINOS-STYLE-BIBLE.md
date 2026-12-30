# Eclipsia ISO LOCK — Cainos-style isometric bible (2026-12-30)

User 2026-12-30 02:59: "Lets move to iso. Make sure to keep our art
style. Remake all our art to work. Also we gonna add day and night and
some still light."

**Lock: isometric 2:1, Cainos Pixel Art Top Down – Basic style adapted
iso. Supersedes high top-down lock.** Style = palette/detail/outline/
materials/proportions, NOT perspective: Cainos has no iso art, so every
world sprite is remade custom in Cainos style (see inventory). Old
top-down art = variant/history, never deleted, never mixed in-scene.
Candidate only: Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art
0, device/verdict NOT RUN. QC ≥80 move on, style-fit ≥80 blocker (user 2026-12-30 03:08, supersedes ≥70), blockers fail any score,
maker never self-QC, user verdict final.

Kept unchanged: Always Watabou layouts, height/terraces, context-first
super-custom, asset role-check-first, 48px character family, A-114 one
crystal blade, RED telegraphs only, story/combat/UI logic.

## 1. Grid, tile, scale (locked numbers)

- **Logical tile 1×1, native diamond 64×32 (true 2:1).** Same pixel
  area/detail density as old 32×32 tile. Edges slope ±2:1 (run 2, rise
  1); no other slope anywhere (roof eaves, stairs, cliff lips, paths).
- **Display integer 2× default** (tile 128×64 screen, human ~96px at
  720p); 3× device option. Never non-integer scale, nearest-neighbour.
- **Elevation step ΔE = 32px native vertical** (one tile height).
  Cliff/retaining face per level = 32px tall band following diamond
  edges; stairs climb 32px over ≥2 tiles run.
- Anchor: bottom vertex of footprint diamond = origin; Y-sort by
  (elevation, screen-y of anchor). Collision = footprint diamond(s),
  never sprite bounds/roof. Occlusion: walls/roofs taller than 1 level
  fade/cutaway when player behind (NE/NW side) — art must read with
  roof faded, interior floor/wall-top cap drawn under roof layer.
- Tiled: isometric map, tile 64×32, layers ground_low / cliff_face /
  ground_high / stairs_ramps / props_ysort / foreground / collision /
  light_pools / night_overlay. Autotile terrain only, no hand
  transitions. Watabou plan rotated to iso axes: lanes follow NE–SW /
  NW–SE axes with bends, plots are diamonds/rectangles on axes.

## 2. Palette, outline, shadow, light direction

- **Exact Cainos Basic ramps** (skill `cainos-style-copy`): grass base
  `#72751B`, path `#7C7B6E→#939189`, stone `#878579`, wall/roof
  `#5F554C→#94928B`, wood/outline `#482413→#5B4435`, leaf
  `#575112→#888431`; body L47–L146, warm neutrals, olive greens, no
  black/white/red roof. Accents only: Elyra purple `#6B3FA0`, gold
  `#957D5D`/`#B08D57`, dress `#311512`, eyes `#8E2F35`, lantern
  `#C6A740`.
- **Fixed sun from SE.** SE wall/roof plane = lit ramp step; SW plane
  = 1–2 steps darker (6–12 L per step). Same for cliffs (SE face lit,
  SW face shade), stairs, props, characters' shading. Mirror flips
  must re-shade, not just flip, when light asymmetry reads.
- **Outline 1px native `#4F2913` family, never black**, ≥90% edge px,
  hard clusters, binary alpha (shadow/light pools sole alpha).
- **Shadow warm brown** `#39160A` 30% baked / contact `#38170D` 20%,
  cast to NW (away from SE sun), diamond-ellipse 2:1 under grounded
  things. No shadow = floating = FAIL.
- Flat grounds, busy objects; micro-variation inside ramps in
  clusters; detail vanishing at native size is cut.

## 3. Houses / buildings (two orientations each)

- Footprint whole tiles (cottage 4×3, house 5×3, inn 7×5, smithy
  6×4); corner vertex bottom-centre; **two visible walls (SW+SE),
  two roof planes**, gable ends on ridge axis. Ridge runs NW–SE
  (door on SW wall) or NE–SW (door on SE wall): **every house type
  needs both orientations** or plot must match orientation.
- **Roof 55–65% of total height**, straight eaves parallel to diamond
  edges, overhang 8–16px native, large countable shingles following
  roof plane slope, darker bottom edge per shingle, grey ramp (not
  tan). Stone ground storey + timber upper + gable triangle, beam
  lines along wall slope, corner posts vertical.
- **Door 1 tile-edge wide × 48px tall native** (1.5× human door rule:
  door ≈ Elyra height+), vertical sides, top edge slanted 2:1 with
  wall, bottom on footprint edge, path/steps meet door vertex.
  Windows ~16×24 on wall plane, slanted top/bottom, warm amber,
  **lit-window night variant** (§6). Chimney stone, cap wider than
  shaft, through roof near ridge, smoke animated.
- Variants by place/function (sign, awning, planter, chimney side,
  roof value in ramp), never clone row, never random recolour.

## 4. Characters / cast / townsfolk / mobs

- **48px family kept:** body ~42–52px tall native, 3.2–3.6 heads,
  width 20–26px, Elyra canvas 48×64, feet anchor, ground shadow
  diamond-ellipse ~32×16. Whole sprite, no parts/layers. Door/house/
  tile scale judged beside Elyra in every proof.
- **8 screen directions; author S, SE, E, NE, N, mirror SW, W, NW**
  (re-shade mirrored light; note asymmetric scarf/cape/halo flips —
  halo symmetric by lock). Iso-axis dirs (SE/SW/NE/NW) are the lane
  dirs: walk cycle legs/cape must read on diamond axes, not just
  cardinal. Idle/walk/run/attack/dash/hurt sets per role spec.
- Elyra locks unchanged: white bob (never pure white), crimson eyes,
  thin gold halo+diamond, purple scarf, black sleeveless dress gold
  trim, petal skirt, gloves, thigh boots, waist gem, no idle
  weapon/crystals, A-114 one blade attack-only shards.
- Townsfolk custom 48px (user verdict; 31px sets reference only).
  Mobs: corruption sharp/fractured, ash/stone + purple thread, RED
  telegraph ground shapes are **2:1 ellipses/wedges on diamond
  plane**, readable day+night.

## 5. Tiles, height, props, interiors

- Ground families: grass, dirt/path, cobble/stone, sand/ford, water
  (animated), corruption; each flat base + sparse speckle, edge
  motif first, autotile set incl. corners, 4×4 repeat + transition
  block proof, no seam/pattern-lock, paths connect door-to-door.
- Height: natural cliff face family (lip/corners/SE+SW faces),
  retaining wall, plinth/door-step, stairs (both axes, ΔE=1, ≥2
  wide), ramp, bridge (deck on axis + arch face + rails), waterfall
  (animated, foam), crater rim. Stairs/ramps/bridge = only level
  connectors; collision blocks cliff edges except connectors.
- Props upright iso: trees (canopy overhang, trunk anchor), bushes,
  fences along diamond edges, stall/well/graves/barrels/crates,
  lantern posts (§6). Foreground canopy/occluders separate layer.
- **Interiors iso cutaway:** diamond floor, two back walls (NW+NE),
  no front walls/roof, hearth/table/counter props remade iso.
  Epic Interiors top-down props do not fit; generic clutter only if
  role-check passes after redraw-level edit = custom. Priority P2.
- UI/HUD/icons/portraits: **keep** (not world perspective). Portraits
  refresh only to match locked sprite identity. Icons keep Cainos.

## 6. Day/night cycle + static lights (art rules)

- **Bake neutral day art once; grade, don't redraw.** Four key grades
  dawn / day / dusk / night as palette grade (shader/CanvasModulate
  LUT), smooth cycle; night floor never pure black (silhouettes +
  RED telegraph + Elyra purple/gold must read — proof all 4 grades).
- **Static lights = fake pools by default** (mobile perf): additive
  2:1 ellipse pool, warm `#C6A740` family, alpha falloff, drawn over
  ground under Y-sort props; ≤8 real PointLight2D only if device
  proof allows. Light sources: lantern posts (lanes/square/ford),
  lit windows (night variant sprite), Alba's Hearth hearth+chimney
  glow, smithy forge (subtle flicker), stall lantern, shrine/gate
  crystal (purple, steady), ford beacon, interior hearth/candles.
- Lanterns/windows switch on at dusk, off at dawn; day shadow NW
  fades at night, light pools replace it locally. Flicker only
  fire sources, small amplitude, never telegraph-red.
- Gameplay hooks art must support: NPC routines/shop hours may key
  off cycle later; Chapter 1 scope = visual cycle + lights + window
  states. No night-only art set; every asset proofed day + night.

## 7. Method + QC

Role-check first (free iso search: `ROLE-CHECK-FREE-ISO.md` — mostly
custom), context-first slot brief, greybox footprint on Watabou-iso
layout, image-gen from bible text (no raw Cainos fed) magenta bg →
Pixel Snapper free CLI → Unfaker palette-lock → manual cluster/
outline/anchor cleanup. Proof: numbered native/2×, in-situ 1280×720
day+night, beside Elyra/door scale, greyscale. Independent QC ≥80, style-fit ≥80 blocker:
true 2:1, balanced walls/roofs, palette 100% ramps, outline ≥90%,
roof 55–65%, door scale, shadow, style-fit vs Cainos, night read.
Keyframe → user verdict → set. No mass production before verdict +
device proof (touch diagonal movement, occlusion, FPS).

## 8. YouTube video lessons applied to iso (2026-12-30, user: use iso stuff from videos)

Source honesty: titles/descriptions/chapters via yt-dlp only, not full
watch; transcript fetch 429 rate-limited, not retried. Main iso video:
"How we made our Isometric Game Art! GOLEMBERT Devlog #12"
(youtu.be/UYBzqCldDDI) — previously pushed back under top-down lock,
now APPLIED under iso lock. Chapters used: why iso / what isometry /
creating iso objects / animations+plants / advice for iso objects /
layering / grids / verticality / arranging world. Plus consolidated
lessons §6A WORKFLOW (9-element, vignettes, landmarks/loops, depth).

APPLIED:
1. Why iso = verticality + diorama read: height is gameplay-visible
   (terraces/cliffs/stairs §5), not decoration; every area shows its
   levels in one screen, landmark on high ground visible over roofs.
2. Isometry discipline: one angle everywhere (2:1, §1); objects built
   on footprint diamond first (greybox box on grid), then dressed —
   never draw pretty then fit grid. Advice-for-objects rule: base/
   footprint, two faces, top plane, contact shadow, in that order.
3. Layering: explicit layer stack ground<cliff<props Y-sort<
   foreground occluders; tall things split base/canopy/roof so
   walk-behind + fade works; plants/trees sway as separate canopy
   layer (moving-parts rule: sign/smoke/door/laundry separate).
4. Grids: logical grid invisible in final look — break repeat with
   decal/overhang/off-grid props (within footprint collision),
   autotile edges, plain variants; lanes bend on iso axes (Watabou).
5. Verticality arranging: stack districts by level (ford low, town
   mid, shrine/inn high), stairs/bridge as composed vignettes,
   foreground frame/mid subject/background landmark per area,
   warm light pool at decision points (day) / lantern pool (night).
6. 9-element quantify re-aimed iso: perspective=2:1 diamond+two
   faces measured, resolution 64x32, light/shadow re-aimed SE-lit/SW-shade/NW cast + night pools (§2/§6), rest Cainos numbers;
   QC re-measures, FAIL/unmeasured caps sendable.
7. Depth cues kept from flat-2D video: Y-sort, contact shadows,
   value bands ground<props<characters, slight parallax background
   only (never gameplay layer), foreground fade.
8. Animations in iso: walk legs read on diagonal axes, plants/sign/
   smoke loop small; telegraphs 2:1 ground shapes, never hidden.

PUSHBACK (not applied):
- Golembert painterly/vector cozy style, soft gradients, non-pixel
  rendering: clash Cainos pixel clusters/palette — method only.
- Vector iso (Inkscape video) + HD asset-size workflow: clash
  pixel/integer scale; performance reminder only (atlas, ≤8 lights).
- Any iso pack/clone look: role-check + custom Cainos remake stands.
- Parallax-heavy/3D-iso hybrid: cost/occlusion, parked.


## 9. Style preservation — iso house lost style (user 2026-12-30 03:07)

User verdict: iso house lost Cainos style; QC 78.6 inflated.
**QC ≥80 move on; style-fit scored separately /100, <80 BLOCKER
regardless of total.** Canonical measured density table, material
proportions, shingle/stone/timber cluster counts, outline/shadow,
props density: skill `cainos-style-copy` §ISO style preservation.
Every building proof beside top-down Cainos reference at matched
scale (private, DO-NOT-COMMIT) + in-situ day/night; missing =
style-fit NOT RUN, no move-on. Anchors reserved door/sign/smoke/
laundry/lamp/window/chimney, moving parts parked. Static lights:
fake pools default, ≤8 real; Laigter normal/specular/occlusion
maps for hero assets with CanvasTexture A/B proof, never as style fix.
