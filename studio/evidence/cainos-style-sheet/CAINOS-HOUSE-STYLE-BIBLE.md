# Cainos House Style Bible — for generated houses fitting exactly

Date: 2026-12-30. Sources studied: owned **Pixel Art Top Down – Basic v1.2.3**
(11 texture PNGs + Scene Overview), owned **Pixel Art Icon Pack – RPG**
(107 PNGs, all 32×32), owned **Epic RPG World – Free House Interiors V1.3**
(869 PNGs, RafaelMatos — NOT Cainos), and public previews of paid
**Pixel Art Top Down – Village** (itch.io page + Unity Asset Store key images,
viewed for study only). **Numbers/text only — no raw art copied, fed to a
model, or redistributed.** Village hexes below are JPEG-preview samples,
labelled *inferred*; Basic hexes are exact-pixel measurements.

## 0. The one-paragraph truth

Cainos has **two value tiers**. Basic (owned, free) is muted: olive grass,
warm-grey stone, dark-brown wood, luminance mostly L47–L146, no cream, no
bright tan. Village (paid, preview only) houses are **brighter and warmer**:
cream plaster, tan timber, grey-slate shingle roofs that dominate the
silhouette, on brighter grass/dirt. A generated house that must sit on
**Basic terrain** (Briarford today) must use the Basic tier, borrowing only
Village *geometry* (roof/gable/facade structure). Copying Village brightness
onto Basic grass is exactly why generated houses look pasted-on. Author
states: no fixed palette (colours picked as he goes), buildings are single
sprites (not modular wall/roof tiles), average building ~320×320 px,
terrain is tile palette, buildings/props are normal sprites, pixel-aligned
placement on 1/32 grid.

## 1. Inventory — what we actually have

| Pack | Owned | Houses? | Contents relevant to houses |
|---|---|---|---|
| Basic v1.2.3 | Yes, free | **No houses, no roofs, no NPCs** | Grass 256², stone ground 256², wall 512², struct 512², props 512², plant 512², player 128², shadow sheets + with-shadow variants. 48 props, 15 grasses, 3 trees (store text) |
| Icon Pack RPG | Yes, free | No | 107 icons 32×32, object bbox median 26×28 px, white background in file, painterly gradients (37,903 unique colours across pack) — UI only, never environment |
| Village | **No — $29.99 sale / $39.99 list** | 20 buildings, 203 props, 55 plants, terrain, PSDs (store text) | The real Cainos houses. Preview geometry in §4 |
| Epic Interiors | Yes, free, RafaelMatos | Interiors only | 869 PNGs; sizes mostly 32×32 (301), 64×64 (217), 32×64 (83), 64×96 (62). Relation in §7 |

## 2. Perspective — measured from Basic

High top-down, **south-face dominant**, no isometric diamond, no visible
east/west wall planes of any size:

- Wall sheet components: south wall fronts 64×64 to 128×64 (2–4 tiles wide,
  2 tiles tall); one 96×128 and one 114×104 courtyard/wall-top assembly.
- **Top cap / wall-top thickness: 8 px** (0.25 tile) horizontal strip;
  **side wall strips: 8–10 px** wide × 96 tall. That is the whole side
  depth cue. A house side wall wider than ~10 px at native scale breaks
  the perspective.
- Struct sheet: cliff/stair fronts 64–65×96 (2×3 tiles), arch gates
  80×64 and 64×64, diagonal stairs 88–90×96. Front faces are flat,
  vertical, axis-aligned; diagonals only on stairs/roof eaves.
- Props sit upright facing camera with a shallow top face (barrel, crate,
  bench, sarcophagus all show top ellipse/plane ≈ 20–30% of object height).
- Player reference sprite: **21×48 px** (0.66×1.5 tiles). Cainos native
  human scale is 48 px. Any 150 px character is ~3.1× Cainos scale — doors
  and houses must then scale ×3.1 too, or characters shrink. There is no
  third option; this is the unresolved scale-tier decision.
- Trees: 79–113 wide × 120–139 tall (2.5–3.5 × 3.75–4.3 tiles), canopy
  ~75% of height, thin pale trunk. Bushes 22–47×19–45. A house shorter
  than a tree reads wrong; Village houses tower over fences/props and
  roughly match/exceed tree height.

## 3. Palette — exact Basic measurements

Full ramps in `CAINOS-STYLE-SHEET.md` (same folder). House-critical subset:

- Grass base `#72751B` (95% of green px), speckle `#636917`–`#7F8226`.
- Stone ground base `#878579`; path neutrals `#7C7B6E → #939189`.
- Wall body `#5F554C → #665F58 → #676159 → #767469 → #868579 → #94928B`
  (warm grey, hue ~37°, S~0.10, L96–138). **This is the roof/wall body
  family in Basic — there is no red/orange/blue roof ramp. Do not invent one
  for Basic-tier houses.**
- Struct neutral `#635B53 → #868579 → #918F88`.
- Wood trim/outline `#482413 → #4F2913 → #56321C → #5A3B27 → #5B4435`
  (hue ~23°, L48–80). Props wood wider: up to `#765B3C → #836A4D → #957D5D`.
- Leaf `#575112 → #888431`, trunk `#563915 → #67511B`.
- Shadow: opaque sheets `#311512/#311A12/#331611`; baked with-shadow
  `#39160A` at alpha 77/255 = **30%**; wall/struct contact `#38170D` at
  alpha 51/255 = **20%**. Warm brown, never grey/black.
- Outline: `#4F2913` family (14.8% of props edge px, 32.8% of wall edge px),
  softened by `#5A3B27` neighbours; plant outline `#563915`. **No black
  outline anywhere in Basic.**
- Value guardrails: environment L47–L146; L150+ accent-only (cyan
  `#53CEE7` tiny, pale cloth `#AAA79D`). Adjacent ramp steps 6–12 L.
  Greens olive hue 57–62°; neutrals warm hue 37–51°, never blue-grey.
- Detail density: grounds flat (grass 60 unique colours/65,516 px; stone
  254/51,110) vs props/plant painterly (Props 8,402 unique/46,173 px, top
  colour only 2.6%; Plant 4,189/26,396). **Flat grounds, busy modelled
  objects.** A house filled with 3 flat colours will clash; a house with
  photographic noise will also clash — micro-variation must stay inside
  the ramps above, in clusters, not per-pixel static.

### Village preview palette (*inferred*, JPEG samples, do not palette-lock to these)

Roof slate ~`#877A70` light / `#978E84` mid / `#705E49` shade; upper wood
~`#926A3F`; plaster ~`#CCC0B0`; timber ~`#B4996D`; grass ~`#A1A525`;
dirt ~`#C5B36F`. I.e. Village is roughly **+20–35 L brighter and warmer**
than Basic, with cream plaster Basic does not have. Use Village values
only if the whole town (terrain included) moves to Village tier.

## 4. House geometry — from Village previews (the part Basic cannot teach)

Observed in both public key images (two-storey house, barn):

- **Roof dominates: ~55–65% of total visible house height.** This is
  correct Cainos, not a defect — the earlier generated house failed on
  *rounded pillow silhouette*, not roof share.
- **Ridge runs north–south; gable faces south** (camera). Two large roof
  planes (east/west) meet at a straight vertical-in-image ridge line;
  eaves are straight diagonals from ridge-top corners down to gable
  corners. No curves, no hip roof, no dormers in previews.
- Roof overhang: modest, ~0.25–0.5 tile beyond wall on eaves and gable;
  eave edge has a darker trim/shadow line under it.
- **Shingles are large**: individual slate tiles roughly 0.75–1 tile wide
  and ~0.75–1 tile tall in image space, staggered courses, each shingle a
  flat-ish cluster with 1 darker bottom edge and slight per-shingle value
  jitter (±6–10 L). Not small gravel/brick noise — if shingles read as
  texture instead of countable tiles at 1×, they are too small.
- Facade (south) is **two stacked bands + gable triangle**:
  ground storey stone (grey block courses), upper storey timber-frame or
  vertical wood planks, gable triangle wood/plaster with small vent/window.
  Horizontal timber beam lines separate every band; vertical posts at
  corners and beside door/windows; diagonal braces on timber-frame variant.
- Side (west) wall visible as a **narrower stone band** under the west roof
  plane — much less than facade width, consistent with Basic's 8–10 px
  side strips scaled up. East side mostly hidden by roof/awning.
- Door: south facade, ground storey, ~1 tile wide × ~1.5–2 tiles tall at
  native scale (Basic door prop measures 37×50 px ≈ 1.16×1.56 tiles;
  player 48 px tall, so door ≈ player height + lintel). Wood planks,
  darker frame, ring handle. Barn variant: double doors open, dark interior.
- Windows: **small**. Basic wall window ≈ 16×16 px (0.5 tile) four-pane,
  wood frame. Village: small square four-pane upstairs, narrow arched/
  diamond-lattice windows in stone ground storey. Window glass muted
  blue-grey or warm dark, never bright cyan/white.
- Chimney: stone, rises through roof plane near ridge, cap slab wider than
  shaft, small smoke in Village (VFX). Flush patch-like chimneys fail.
- Extras seen: striped awning (muted cream/teal-grey) on side lean-to,
  balcony with planter, hay bales, barrels, fence, dirt path to door,
  flower planter under window. Props use Basic prop scale (§2).

### Native size spec for generated houses (Basic tier, 32 px tiles)

Pick one; anchor bottom-centre; footprint = collision, sprite may overhang
north (roof) only.

| House | Sprite canvas | Footprint | Roof height | Facade height | Door |
|---|---|---|---|---|---|
| Cottage 1-storey | 160×192 (5×6) | 128×96 (4×3) | ~96–112 | ~64–80 | 32×48 |
| House 2-storey | 192×256 (6×8) | 160×128 (5×4) | ~128–160 | ~96–112 | 32×48–64 |
| Inn/smithy | 256×288 (8×9) | 224×160 (7×5) | ~144–176 | ~112–128 | 32–64×64 |

If Elyra stays 150 px (3.1× Cainos), multiply every number by ~3.1
(house ≈ 600×800) — or accept Cainos 48 px characters. Mixing tiers is
the current town failure; the bible cannot fix an unmade scale decision.

## 5. Construction rules (generation + cleanup)

1. Generate **geometry first**: straight ridge, straight diagonal eaves,
   flat roof planes, rectangular facade bands, gable triangle. Reject any
   rounded/pillow silhouette before colour work.
2. Palette-lock to §3 Basic ramps (Unfaker fixed palette). Zero colours
   outside ramps except tiny accents; max body L ≤146, no pure black/white.
3. Outline `#4F2913` family, 1 px at native scale, softened neighbours on
   interior edges; no black, no uniform vector outline.
4. Shingles: countable large tiles, staggered, darker bottom edge per
   shingle, value jitter inside wall ramp. Brick/stone courses: Basic wall
   courses measure ~9–18 px tall with a dark mortar row; stagger joints.
5. Wood: vertical planks on upper storey/gable, horizontal beams between
   bands, posts at corners/openings. Grain = sparse darker streaks, not noise.
6. Light: soft top light, gentle modelling, 6–12 L steps; roof planes
   differ slightly in value (one plane ~8 L darker); eave casts a soft
   shadow band on facade top; **contact shadow** `#39160A` 30% (or
   `#38170D` 20%) blob/offset under house, wider on east/south, feathered
   edge — never a hard black rectangle.
7. Windows/door per §4 sizes; door bottom sits on ground line; path meets door.
8. Cleanup: Pixel Snapper (free CLI) → Unfaker palette-lock → manual
   cluster cleanup → binary alpha, bottom-centre anchor, integer tile
   alignment. Proof beside real Basic wall/props/tree at 1× game size.
9. Variants by small edits only: roof value shift within ramp, awning,
   sign, planter, chimney side, window count. No magenta/olive off-palette roofs.

## 6. QC checklist (measurable, fail = not sendable)

- [ ] Silhouette: straight ridge/eaves, roof 55–65% of height, gable south
- [ ] Perspective: side wall ≤ ~0.3 tile native equivalent; no iso diamond
- [ ] Palette: 100% colours inside §3 ramps; L47–L146 body; warm neutrals
- [ ] Outline `#4F2913` family ≥90% of edge px; zero black outline
- [ ] Shingles countable at 1×; courses staggered; no gravel noise
- [ ] Door 32×48–64 native, on ground line; windows ≤0.5–1 tile, muted glass
- [ ] Facade bands: stone ground / wood upper / gable, beam lines present
- [ ] Contact shadow warm brown 20–30% alpha, soft edge
- [ ] Beside-Basic proof at game size: same value tier as grass/wall/props
- [ ] Scale tier declared (48 px Cainos vs 150 px Elyra) and consistent

## 7. Epic Interiors relation

Epic (RafaelMatos) is **not Cainos and clashes by default**: dominant
red-brown floor (`#83493E`, `#8C4F42`), near-black `#212121/#212529`
outlines/backgrounds, saturated accents — all outside Cainos guardrails.
Use interiors only after recolour: desaturate/warm-shift floors toward
props-wood ramp, replace near-black with `#311512/#4F2913`, keep its
32 px grid and south-wall interior perspective (wall band at north,
furniture upright facing camera — that part is compatible). Exterior
house generation must not sample Epic colours.

## 8. Generation prompt template (text only, no raw art fed to model)

> Single top-down 2D pixel-art medieval house sprite, high top-down view,
> south gable facade, steep straight grey-slate shingle roof occupying
> 60% of height, north–south ridge, two flat roof planes, large countable
> staggered shingles, stone ground storey, vertical wood-plank upper
> storey with horizontal timber beams, small four-pane windows, wooden
> plank door 1 tile wide, stone chimney with cap near ridge, muted
> warm-grey and dark-brown palette, olive surroundings implied, dark warm
> brown outlines, soft contact shadow, flat colour clusters with subtle
> painterly micro-variation, no red roof, no curves, no isometric view,
> transparent background, pixel art, game sprite.

Negative: rounded roof, pillow shading, saturated colours, black outline,
photorealistic, 3D render, side view, isometric diamond, tiny shingle noise.

## 9. Honest limits

- Village geometry is preview-observed, not measured from owned files;
  exact Village palette/proportions need the paid pack or author samples
  (author offers sample files by email per store comments).
- Basic alone cannot make a roofed town — confirmed by Cainos-only town
  QC54. Options remain: buy Village ($29.99), generate houses to this
  bible (user exception), or accept stone-front style.
- Nothing here makes a house final: candidate → QC §6 → integration →
  user look verdict.
