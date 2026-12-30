---
name: cainos-style-copy
description: Copy Cainos style adapted isometric 2:1 (ISO LOCK 2026-12-30) for Eclipsia custom-fit art — houses, people/cast/mobs, tiles, props, day/night static lights. Use for any new/redone Chapter 1 art, when art is rejected as not pixel-art enough / out of place / too empty / wrong scale, or when teaching M2 the art workflow. Owns the measured bible: Basic palette ramps, Village house geometry, 48px native scale, outline, shadow, detail density, generation+cleanup workflow, and QC. Not general tileset method (tileset-style-matching), not pixel craft alone (pixel-art), not town layout (settlement-design).
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Cainos Style Copy

User order 2026-12-30: "Make a skill just to copy his style."
Sources measured, numbers/text only: owned Cainos **Pixel Art Top Down –
Basic v1.2.3**, owned **Pixel Art Icon Pack – RPG**, public previews of
paid **Pixel Art Top Down – Village** (study only, not bought), Epic
Interiors (RafaelMatos, NOT Cainos). Full evidence:
`Eclipsia/studio/evidence/cainos-style-sheet/CAINOS-STYLE-SHEET.md` +
`CAINOS-HOUSE-STYLE-BIBLE.md`; people specs:
`studio/evidence/ch1-people-design/CH1-PEOPLE-DESIGN-AND-CUSTOM-ART-SPECS.md`.
**Raw store PNGs: never commit to public repo, never send to M2, never
feed to an image model.** Hexes/measurements derived from them are fine.

Candidate ≠ done: QC PASS + integration + **user look verdict** (final).
Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0 until verdicts land.

## Source rule (user, 2026-12-30; scoped by ISO LOCK)

**ISO LOCK scope:** world art mostly custom (no free iso straight
USE); downloaded+small-edits applies to UI/icons + proven edit-use
candidates (terrain/VFX) only. Below = pre-iso wording, history.

1. **Downloaded assets default + small edits for variants** (recolour
   inside ramps, flip, awning/sign/planter, outfit/accessory swaps, scale
   by integer only). Name base pack + licence per asset.
2. **Custom-fit generation is the exception**, only where no downloaded
   piece exists/fits: houses (Basic has none), Elyra/Nia/Maren/Alba/
   Remnant/husk keyframes, gate/shrine/sanctuary, tile transitions.
3. No generated/redrawn art beyond the exception. No painterly-smooth
   "pixel-ish" art: hard pixel clusters or it is rejected (user:
   cast "don't look pixel art enough", Elyra "way out of place",
   town "way too empty").

## The two value tiers — main clash cause

- **Basic (owned, Briarford terrain today): muted.** Olive grass, warm-grey
  stone, dark-brown wood, body luminance **L47–L146**, no cream, no
  bright tan, no saturated red/blue roof.
- **Village (paid preview): brighter/warmer** (+20–35 L): cream plaster
  ~`#CCC0B0`, tan timber, grey-slate roofs, brighter grass. *Inferred
  JPEG samples — do not palette-lock to them.*
- **Rule: Basic palette + Village geometry.** Copying Village brightness
  onto Basic grass = pasted-on house. Village values only if the whole
  town incl. terrain moves tier. Epic Interiors clash by default
  (red-brown floor, near-black outline): interiors only after recolour
  to Cainos ramps; never sample Epic for exteriors.

## Scale — author native, display integer

> ⚠ Top-down history — superseded by ISO LOCK perspective section
> below + iso bible. Palette/proportion numbers still valid; tile/
> footprint/ridge/door geometry below is NOT iso spec.

- Tile **32×32**. Cainos human **21×48 px**; door prop 37×50; trees
  79–113×120–139; bushes 22–47×19–45; wall fronts 64–128×64.
- **Author at Cainos native (~48px body); display integer 2×/3×**
  (96/144px at 720p, device proof picks). Old ~150px Elyra authoring
  tier is retired — 150px = 3.1× Cainos, houses/doors would need ×3.1.
  Never mix tiers in one scene; declare tier on every proof.
- Whole/half-tile footprints, bottom-centre anchor, feet/door bottom on
  ground line, Y-sort origin at feet, collision = footprint (roof may
  overhang north only). Never scale finished pixel art non-integer;
  redraw at density. Nearest-neighbour, no smoothing filter.

## Perspective — ISO LOCK (2026-12-30, supersedes high top-down)

**Isometric true 2:1, Cainos style adapted iso.** Full bible:
`Eclipsia/studio/evidence/iso-lock-2026-12-30/ISO-CAINOS-STYLE-BIBLE.md`.
Tile native diamond **64×32**, display integer 2× (3× device option),
elevation step ΔE **32px**, edges slope ±2:1 only. Houses: two walls
(SW+SE) + two roof planes, **both ridge orientations**, roof 55–65%,
door 1 tile-edge × 48px, lit-window night variant. Fixed **SE sun**:
SE plane lit, SW plane 1–2 ramp steps darker; shadow cast NW,
diamond-ellipse. Characters 48px family, author S/SE/E/NE/N mirror
(re-shade mirrored light). Telegraphs 2:1 ellipse/wedge. Occlusion
fade for tall walls/roofs; collision = footprint diamond; Y-sort by
(unlifted anchor screen-y, elevation tie-break). Interiors iso cutaway (NW+NE back walls).
**Day/night:** bake day, grade dawn/day/dusk/night, never pure-black
night, RED/Elyra read all grades. **Static lights:** fake additive
2:1 pools `#C6A740` (lanterns, lit windows, hearth, forge flicker,
shrine crystal, ford beacon), on at dusk; ≤8 real lights device-only.
Old top-down art = variant/history, never mixed in-scene.

## Palette — exact Basic ramps (dark → light)

| Material | Ramp |
|---|---|
| Grass | speckle `#636917`–`#686F16`, **base `#72751B`** (95% of green), light `#787B21`–`#7F8226` |
| Path/dirt-neutral | `#7C7B6E → #807F72 → #878679 → #8D8B83 → #939189` |
| Stone ground | `#645E52 → #747065 → #7B766E`, **base `#878579`**, light `#8E8C81 → #98968E → #A2A09A`; crack browns `#57331E → #664633` |
| Wall / roof body | `#5F554C → #665F58 → #676159 → #6C675F → #767469 → #868579 → #94928B` |
| Struct neutral | `#635B53 → #68625A → #6E6A5E → #767468 → #7E7C6E → #868579 → #918F88` |
| Wood trim/outline | `#482413 → #4F2913 → #56321C → #5A3B27 → #5B4435` |
| Wood props (lit) | `#4F2913 → #5B3923 → #644630 → #765B3C → #836A4D → #957D5D` |
| Leaf | `#575112 → #606215 → #6B6D17 → #76761E → #807F23 → #888431` |
| Trunk | `#563915 → #593F16 → #5D4616 → #624B1A → #67511B` |
| Shadow | baked `#39160A` 30% alpha; contact `#38170D` 20%; opaque sheet `#311512` family |

Guardrails: body **L47–L146**; L150+ accent-only (tiny cyan `#53CEE7`,
pale cloth `#AAA79D`, lantern `#C6A740`); adjacent steps **6–12 L**;
greens olive hue **57–62°**; neutrals warm hue **37–51°**, S~0.10, never
blue-grey; **no pure black/white, no invented red/orange/blue roof**.
New hue (corruption purple) = ramp with same step count/value spacing/
saturation ceiling, hue-shifted, not brightness-only. **RED = telegraph
shape+colour only.**
Approved accent exceptions (tiny, exact): Elyra purple scarf `#6B3FA0`,
cape lining `#54307E`, gold trim `#957D5D` + accent `#B08D57`, dress
`#311512`, crimson eyes `#8E2F35`, Remnant purple `#4A2A63`.

## Outline, shadow, detail

- **Outline 1px native, `#4F2913` family** (plant `#563915`), softened
  `#5A3B27` neighbours interior; **never black**, no uniform vector line;
  break at ground contact / lit top edges where anchor breaks.
- **Shadow warm brown, never grey/black:** baked `#39160A` ~30% or
  contact `#38170D` ~20%, soft/feathered edge, diamond-ellipse cast NW (iso; east/south = top-down history), under every grounded thing. No shadow = floating = FAIL.
  Sprite body binary alpha; shadow is sole alpha exception, separate
  layer/sprite, no collision effect.
- **Detail: flat grounds, busy objects.** Grass 60 colours/65k px (base
  95%), stone flat+speckle; props/plant painterly micro-variation
  (Props 8,402 colours, top colour 2.6%). House/prop in 3 flat colours
  clashes; photographic noise clashes. Micro-variation **inside ramps,
  in clusters**, cluster size matched to anchor, count ±30% per tile.
  Detail that vanishes at 48px native is cut, not shrunk.

## Houses (Village geometry, Basic palette)

> ⚠ Top-down history — superseded by ISO LOCK perspective section
> below + iso bible. Palette/proportion numbers still valid; tile/
> footprint/ridge/door geometry below is NOT iso spec.

- **Roof 55–65% of house height — correct Cainos, not a defect.**
  Ridge north–south, **gable faces south**, two flat roof planes,
  straight diagonal eaves, overhang 0.25–0.5 tile, dark trim/shadow line
  under eave. No curves/pillow/hip/dormers. Reject rounded silhouette
  before any colour work.
- **Shingles large + countable** (top-down history size; iso spec 12–20px wide, §ISO style preservation), staggered courses,
  darker bottom edge per shingle, ±6–10 L jitter inside wall ramp.
  Reads as gravel/brick noise at 1× = too small = FAIL.
- Facade = **stone ground storey + wood/timber upper + gable triangle**,
  horizontal beam lines between bands, vertical posts at corners/
  openings, diagonal braces on timber variant. Side wall narrow band.
- **Door ~1 tile wide × 1.5–2 tiles tall** (native 32×48–64), plank,
  dark frame, ring handle, bottom on ground line, path meets door.
  Windows small: ~16×16 (0.5 tile) four-pane, wood frame, muted glass,
  never bright cyan/white. Chimney stone, cap wider than shaft, rises
  through roof near ridge — flush patch chimney FAILs.
- Native sizes: cottage 160×192 (footprint 128×96), house 192×256
  (160×128), inn/smithy 256×288 (224×160). Variants small edits only:
  roof value shift in ramp, awning, sign, planter, chimney side, window
  count. No magenta/olive/blue off-palette roofs, no clone-stamped row
  of identical silhouettes.
- Prompt template + negative prompt: bible §8. Text only, no raw art fed.

## People / cast / mobs (one family)

- Adults **3.2–3.6 heads** (head 13–15px native), body width **20–26px**
  (Elyra slimmest/most elegant, Alba broadest), body ~42–52px tall.
  Elyra must not be out of place beside cast/town: same proportions,
  palette, outline, pixel density. Whole sprite, no parts/layers.
- 8 directions played; author **S/SE/E/NE/N, mirror** W/SW/NW (note
  asymmetric flips). Canvas padding ≥4px for halo/cape/weapon arcs.
  Silhouette + 2 identity colours read at 48px native and 2× phone.
- Elyra locks: white bob (never pure white: `#AAA79D→#94928B→#767469`),
  crimson eyes, thin gold halo + diamond top (symmetric), purple scarf/
  cape lining, black sleeveless dress gold trim, **petal skirt shape
  kept, style restyled to family**, gloves, thigh boots, waist gem.
  No centre panels/triangle/open-gap cloth, no spine cores, **no idle
  weapon/crystals/floating shards**; A-114: one crystal blade Chapter 1,
  shards attack-only, different weapons/forms later chapters.
- Skin/hair inside ramps (hair brown = wood ramp, black-brown
  `#311512→#482413`); saturation exception is Elyra vivid purple only,
  small area. Mobs: shape language corruption = sharp/fractured,
  ash/stone ramp + purple thread, readable at native, RED telegraphs.
- Portraits 96×96 UI-tier exception, same palette/outline, must match
  sprite identity. Icons 32×32 painterly, UI only, never environment.

## Tiles + transitions

> ⚠ Top-down history — superseded by ISO LOCK perspective section
> below + iso bible. Palette/proportion numbers still valid; tile/
> footprint/ridge/door geometry below is NOT iso spec.

- Grounds near-flat: one base colour dominates (grass `#72751B` 95%,
  stone `#878579` 87%) + sparse speckle in ramp; **never gradient the
  field**, never dense noise. Variants differ in detail, not value/
  silhouette; loud detail goes to decal layer (repeat-lock FAIL).
- **Edge motif first**, then interior. Transition families needed:
  grass↔path, grass↔stone, path↔stone, grass↔dirt, ground↔water/ford
  edge, ground↔corruption. Each: base colours exact from ramps above;
  edge = broken/organic cluster boundary (tufts, stones, worn dirt) in
  the *receiving* material's ramp, 4–10px native intrusion, no straight
  graph-paper line, no dark outline stroke around paths, speckle
  density fading across the boundary. Water/corruption are extension
  ramps: same value band/step spacing as anchor, muted, corruption
  purple desaturated toward olive/grey at edge.
- Pick autotile scheme before drawing (47-blob / dual-grid / Wang from
  Blazium TileMapLayer support); deliver full set incl. corners/inner
  corners, not just straights. Test **4×4 repeat + 3×3 transition block**
  before detailing: no seam, no pattern lock, paths connect door-to-door.
- Layer stack: ground / path-transition / decal / collision / Y-sorted
  props. Overhang decals (grass tufts, vines, rubble, roof eaves) break
  grid; collision stays on grid. Town density: picturesque vignettes,
  props/stalls/fences/trees/paths/NPC clutter, **no empty ground bands**
  (user: "way too empty", "add more") — but routes/telegraphs stay clear.

## Context-first super-custom rule (user, 2026-12-30 02:43)

Super-custom pieces (Elyra/cast keyframes, houses/inn/smithy,
gate/shrine/sanctuary, Remnant/boss, bridge/cliff/stairs/
waterfall, landmarks) are made **for a named place, never generic
then placed**. Cainos fit is judged in context, not on a sheet:
the same house can pass isolated and fail beside its neighbours.

Brief before making, in writing: exact location/plot; neighbours;
ground/elevation `E` and levels joined; door/path/bridge
alignment; footprint diamond/occlusion-fade/Y-sort anchor; scale
vs Elyra (~48px native)/house/64×32 tile; surrounding palette/
light/shadow (value band of its terrace, outline `#4F2913`);
camera/game size; states/animation; player action there.
**Greybox the slot first, measure in tiles/px, fit the asset to
the slot** — then run the workflow below. Proof in-situ
1280×720 + isolated numbered; isolated-only = QC blocker.
Variants differ by place/function (inn on Market Green terrace
vs main-street home: plot, door-to-path, sign, job), never random
recolour. Bridge brief = river width + bank heights; stairs =
level diff + mouth alignment; shrine = hilltop + axis + sightline.

## Workflow (house-proven, use for every custom piece)

1. Geometry/silhouette first at native size, readable black at game size.
2. Image-gen from style sheet/bible text only — **no raw Cainos fed** —
   magenta background; or downloaded base + small edits.
3. Remove background → **Pixel Snapper free CLI** (32 colours; ban lifted
   2026-12-30, free CLI only, no paid Desktop, no web upload) →
   **Unfaker palette-lock** to exact ramps above (Snapper palette mode
   collapses/dulls — palette-lock via Unfaker only) → **manual cluster
   cleanup**: binary alpha, isolated px, 1px `#4F2913` outline, anchor,
   value fix into L47–L146. Scripts = palette/QC/proof only; final art
   = generation + hand pixel cleanup. Pillow-procedural drawing = crude
   candidate at best, never sendable final.
4. Proof: numbered, beside real Cainos same scale (Lane A composites;
   raw proof DO-NOT-COMMIT), scene mock 1280×720 game size, native/2×/3×,
   greyscale, repeat/transition block for tiles. Judge 1× first.
5. Independent QC (maker never self-QCs), then user verdict. Keyframe
   first → verdict → full set; no mass production before verdict/device.

## QC — sendable bar

Independent QC **≥80 move on, blockers fail any score**, all 9 elements measured (perspective,
resolution, colour, proportions, light/shadow, texture, line,
post-processing, review — see `tileset-style-matching`/`independent-qc`;
unmeasured element caps <90). Checklist per piece:

- [ ] Tier declared; Basic palette 100% in ramps (+ approved accents);
      body L47–L146; warm neutrals; zero black outline/white/red roof
- [ ] Outline `#4F2913` family ≥90% edge px, 1px native, hard clusters,
      no mixels/blur/semi-alpha fringe, binary alpha (+ shadow exception)
- [ ] Perspective true 2:1 iso, balanced walls/roofs, SE sun/SW shade, day+night read
- [ ] Scale native 48px family / whole-tile footprint / door 1 tile-edge ×48px;
      Elyra/cast/props/house same tier beside each other
- [ ] House: roof 55–65%, straight ridge/eaves, countable shingles,
      stone/wood/gable bands, chimney cap, contact shadow 20–30%
- [ ] People: 3.2–3.6 heads, width 20–26, locks, silhouette reads 48px
- [ ] Tiles: flat base+speckle, edge motif, 4×4/3×3 no seam/lock,
      transitions organic, paths connect, no empty bands in scene
- [ ] Shadow warm brown soft, present under everything grounded
- [ ] Beside-Cainos + scene + greyscale proof numbered at game size
- [ ] Provenance/licence named; raw store art out of repo/M2/model

Failure quick-fix: flat/crude → cluster count/size; pasted-on → tier/
shadow/SE-SW planes; smooth/painterly → Snapper+palette-lock+manual
clusters at native; too big/small → redraw on grid, never rescale;
empty town → density/vignettes/clutter; clone row → place/function variants.


## ISO style preservation — user verdict 2026-12-30 03:07/03:08 (BLOCKER)

User: iso house **"lost the style"**; prior QC 78.6 was inflated.
**QC ≥80/100 move on (supersedes ≥70). Style-fit is scored separately
/100; style-fit <80 = BLOCKER FAIL regardless of total.** Clean generic
iso, correct palette alone, or correct 2:1 geometry alone never passes.
Perspective changed; Cainos density/material/props did not. Every iso
house/building/landmark proof must sit **beside the top-down Cainos
reference house/scene at matched display scale** (private composite,
raw proof DO-NOT-COMMIT, never sent to M2/model) + in-situ day/night.
No beside-top-down proof = style-fit NOT RUN = cannot move on.

### Measured density/texture per plane (native 1×, report numbers)

Normalize counts per 1,000 opaque px of that plane (tile-equivalent
64×32 = 1,024 px). Provisional targets calibrated from measured Cainos flat-ground/
busy-object split (grass base 95%, stone base 87%, props top colour
2.6%) + user style verdict; roof/wall cluster targets provisional
until measured against a reference house in beside-top-down proof; QC reports actuals, not adjectives:

| Plane | Top-colour share | Colours in ramp | Distinct clusters /1k px | Cluster size |
|---|---:|---:|---:|---|
| Roof SE/SW each | ≤35% | 8–16 | ≥18 | median 4–10px, max run ≤18px |
| Timber/plaster wall each | ≤40% | 8–16 | ≥14 | median 3–9px |
| Stone storey/cliff each | ≤45% | 7–14 | ≥12 | median 4–12px |
| Ground tile | base ≥85% | 4–10 | speckle only | no busy noise |
| Character/prop | ≤30% | 8–20 | ≥16 | silhouette first |

- No unbroken flat patch >24×12px native on roof/wall/stone except
  door/window glass; no single-colour plane, no gradient wash.
- Isolated single px <8% of opaque px on buildings (<12% characters);
  binary alpha, hard clusters, no mixels/blur/semi-alpha fringe.
- **Shingles:** countable courses parallel to eave, staggered joints,
  darker bottom edge each; shingle width 12–20px native along eave,
  course height 6–10px projected on plane; ≥3 full courses visible
  per roof plane, jitter ±6–10L inside grey ramp, never tan/red.
- **Stone:** block joints follow wall slope (2:1 top/bottom edges,
  vertical sides), block width 14–24px, height 8–12px, crack browns
  sparse; **timber:** posts/beams/braces on plane, plank seams every
  8–14px, grain clusters inside wood ramp, beam shadow under eave.
- **Material proportions (opaque house area):** roof 38–52% (height
  55–65%), stone 18–28%, timber/plaster 18–30%, trim+outline 8–14%,
  door/windows/accents ≤8%. Palette 100% exact Basic ramps + approved
  accents; body L47–L146; SE plane lit, SW 1–2 steps (6–12L) darker.
- **Outline/shadow:** 1px `#4F2913` family ≥90% edge px, never black;
  interior material edges softened `#5A3B27`, not vector-uniform.
  Contact shadow `#38170D` 20% + cast `#39160A` 30% NW diamond-ellipse
  2:1, separate layer, present day, faded/replaced by pools night.
- **Props density:** house plot frontage 6–10 prop clusters (planter,
  crates, barrels, fence, bush, sign, lantern, laundry anchor, woodpile)
  varied by function; scene no plain ground >4 tiles, routes/telegraphs
  clear; props same density/outline/palette, never flat icons.

Style-fit rubric /100: density/clusters 25, shingle/stone/timber
15, material/palette 15, outline/shadow/SE-SW 15, props/scene 10,
beside-top-down match 10, day/night/static-light 10; met=full,
within 20%=half, else 0, actual vs target reported.

### Geometry, anchors, lights (all iso assets)

True 2:1 only: tile **64×32**, ΔE 32px, slopes ±2:1, balanced SW/SE
walls + roof planes, both ridge orientations, footprint-diamond
collision, Y-sort (unlifted anchor screen-y, elevation tie-break), occlusion fade/cutaway.
**Moving parts parked, anchors reserved now:** manifest per building
`door, sign, smoke, laundry, lamp, window_lit, chimney` anchor px +
layer order + footprint; base sprite leaves those slots clean so
animation later needs no house remake. No baked sign/smoke/laundry.
**Day/night:** bake day once, grade dawn/day/dusk/night, lit-window
variant, static lights fake additive 2:1 pools `#C6A740` default,
≤8 real PointLight2D near camera. **Laigter** (free/GPL tool; output
maps usable, do not redistribute modified tool): generate normal/
specular/occlusion maps for hero houses/Elyra/landmarks, Blazium
CanvasTexture diffuse+normal (check Invert-Y), A/B proof fake-pool
vs normal-lit lamp day/dusk/night. Normal maps never fix lost style,
flat planes, wrong palette or missing density; maps keep same canvas/
anchor/binary alpha, outline must not glow.

## Teach M2 (send verbatim, keep updated)

> M2 ISO LOCK 2026-12-30: isometric true 2:1, Cainos style kept,
> remake all world art, day/night + static lights. Tile 64x32 native
> diamond, display 2x, elevation step 32px, edges slope 2:1 only.
> Palette exact Cainos Basic muted (grass #72751B, stone #878579,
> wall/roof #5F554C-#94928B grey shingles no red/tan roof, wood/
> outline #482413-#5B4435), body L47-146, outline 1px #4F2913 never
> black >=90% edge, hard clusters no painterly. Fixed SE sun: SE
> wall/roof lit, SW 1-2 steps darker, shadow #39160A 30% cast NW
> diamond-ellipse. Houses two walls/two roof planes BOTH ridge
> orientations, roof 55-65% countable shingles, stone ground+timber
> upper, door 1 tile-edge x48px path meets door, lit-window night
> variant, chimney cap+smoke. Characters 48px family 3.2-3.6 heads
> width 20-26, author S/SE/E/NE/N mirror re-shade, Elyra locks petal
> skirt no idle weapon/crystals A-114. Townsfolk custom 48px, Cozy
> AI rejected. Tiles flat base+speckle autotile, cliff/stairs both
> axes/bridge/waterfall custom, RED telegraph 2:1 ellipse day+night.
> Day/night grade dawn/day/dusk/night don't redraw, static light
> fake pools lantern/window/hearth/forge/crystal. Context-first
> Watabou slot, role-check first (free iso mostly custom), proof
> numbered in-situ 1280x720 day+night beside Elyra/door, independent
> QC >=80 AND style-fit >=80 blocker, candidate only, user verdict
> final. No raw Cainos sent. Style measured per plane: top-colour
> share, clusters/1k px, shingle 12-20px/stone/timber counts,
> material proportions, props 6-10/frontage; proof beside top-down
> Cainos matched scale. Anchors reserved door/sign/smoke/laundry/
> lamp/window/chimney, moving parked. Laigter normal maps A/B for
> static lights, never style fix.

## Iso video lessons (2026-12-30)
Footprint/grid-first, layer split base/canopy/roof, invisible grid decals, verticality districts, 2:1 discipline. Bible: Eclipsia/studio/evidence/iso-lock-2026-12-30/ISO-CAINOS-STYLE-BIBLE.md §8.
