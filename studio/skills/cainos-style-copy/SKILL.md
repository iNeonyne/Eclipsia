---
name: cainos-style-copy
description: Copy Cainos Pixel Art Top Down style exactly for Eclipsia custom-fit art — houses, people/cast/mobs, tiles and tile transitions, props. Use for any new/redone Chapter 1 art that must sit beside Cainos Basic, when art is rejected as not pixel-art enough / out of place / too empty / wrong scale, or when teaching M2 the art workflow. Owns the measured bible: Basic palette ramps, Village house geometry, 48px native scale, outline, shadow, detail density, generation+cleanup workflow, and QC. Not general tileset method (tileset-style-matching), not pixel craft alone (pixel-art), not town layout (settlement-design).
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

## Source rule (user, 2026-12-30)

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

## Perspective

High top-down, **south-face dominant**, no isometric diamond, no side
view, no true overhead. Wall top cap **8px**, side wall strips **8–10px**
native — that is the whole side-depth cue; wider side = broken view.
Front faces flat/vertical/axis-aligned; diagonals only stairs/roof
eaves. Props upright facing camera, shallow top face ≈20–30% of height.
Elliptical rings/telegraphs. Depth: Y-sort walk-behind, warm contact
shadows, value bands ground < props < characters, foreground occluders.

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
  contact `#38170D` ~20%, soft/feathered edge, ellipse/blob wider
  east/south, under every grounded thing. No shadow = floating = FAIL.
  Sprite body binary alpha; shadow is sole alpha exception, separate
  layer/sprite, no collision effect.
- **Detail: flat grounds, busy objects.** Grass 60 colours/65k px (base
  95%), stone flat+speckle; props/plant painterly micro-variation
  (Props 8,402 colours, top colour 2.6%). House/prop in 3 flat colours
  clashes; photographic noise clashes. Micro-variation **inside ramps,
  in clusters**, cluster size matched to anchor, count ±30% per tile.
  Detail that vanishes at 48px native is cut, not shrunk.

## Houses (Village geometry, Basic palette)

- **Roof 55–65% of house height — correct Cainos, not a defect.**
  Ridge north–south, **gable faces south**, two flat roof planes,
  straight diagonal eaves, overhang 0.25–0.5 tile, dark trim/shadow line
  under eave. No curves/pillow/hip/dormers. Reject rounded silhouette
  before any colour work.
- **Shingles large + countable** (~0.75–1 tile each), staggered courses,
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

Independent QC **≥90, no FAIL**, all 9 elements measured (perspective,
resolution, colour, proportions, light/shadow, texture, line,
post-processing, review — see `tileset-style-matching`/`independent-qc`;
unmeasured element caps <90). Checklist per piece:

- [ ] Tier declared; Basic palette 100% in ramps (+ approved accents);
      body L47–L146; warm neutrals; zero black outline/white/red roof
- [ ] Outline `#4F2913` family ≥90% edge px, 1px native, hard clusters,
      no mixels/blur/semi-alpha fringe, binary alpha (+ shadow exception)
- [ ] Perspective south-face, side ≤8–10px native equiv., no iso/side
- [ ] Scale native 48px family / whole-tile footprint / door 32×48–64;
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
shadow/front-face; smooth/painterly → Snapper+palette-lock+manual
clusters at native; too big/small → redraw on grid, never rescale;
empty town → density/vignettes/clutter; clone row → small-edit variants.

## Teach M2 (send verbatim, keep updated)

> M2 art workflow — copy Cainos style: Basic palette muted + Village
> geometry (roof 55–65%, south gable, straight eaves, countable
> shingles, stone ground + wood upper + gable, door 1×1.5–2 tiles,
> windows 0.5 tile). Author native 48px human / 32px tiles, display
> integer 2×/3×, never mix 150px tier. Palette exact: grass `#72751B`,
> path `#7C7B6E→#939189`, stone `#878579`, wall/roof `#5F554C→#94928B`
> (no red roof), wood/outline `#482413→#5B4435`, leaf `#575112→#888431`;
> body L47–L146, warm neutrals, olive greens. Outline 1px `#4F2913`
> never black; shadow `#39160A` 30% / contact `#38170D` 20% warm brown
> soft. Flat grounds + busy clustered objects, hard pixel clusters, no
> painterly smooth. Downloaded assets default + small-edit variants;
> custom generation only houses/Elyra-cast keyframes/gate-shrine/
> transitions. House method: image-gen from bible text, no raw Cainos
> fed, magenta bg remove, Pixel Snapper free CLI 32 colours, Unfaker
> Cainos palette-lock, manual cleanup binary alpha/outline/anchor/value.
> People one family 3.2–3.6 heads width 20–26, Elyra petal skirt, no
> idle weapon/crystals, RED telegraph only. Tiles: flat base+speckle,
> organic edge transitions, 4×4 + 3×3 proof, no empty ground. Proof
> numbered game-size beside scale, independent QC ≥90 no FAIL before
> show, candidate only, user verdict final. No raw Cainos sent/committed.
