# Cainos Basic — measured style-sheet numbers (for M2)

Source sampled locally: `assets-library/cainos-pixel-art-top-down-basic/Texture/*.png`
(Plant, Player, Props, Shadow, Shadow Plant, Struct, Tileset Grass,
Tileset Stone Ground, Tileset Wall, Extra with-shadow variants).
**Numbers/text only — no raw PNGs copied or redistributed.**

Method: opaque-pixel colour census per sheet; material subsets split by
hue/saturation/luminance; ramps are weighted clusters snapped to the nearest
exact hex actually present, ordered dark → light. Share = % of that material
subset. L = Rec.709 luminance (0–255). Hue in degrees, S = HSV saturation.

## The fit in one paragraph

Cainos Basic is **olive + warm grey + dark brown**, mid-value, no pure black,
no pure white, no saturated red roof. Grounds are near-flat single colours
(grass base = 95% of green pixels; stone base = 87% of neutral stone pixels)
with sparse speckle variants. Plants/props are the opposite: thousands of
near-neighbour micro-variants (Plant 4,189 unique / 26,396 opaque px; Props
8,402 / 46,173) — painterly detail density, not flat vector shapes. Outlines
are dark warm brown, not black. Most environment luminance sits L47–L145;
highlights above L150 are rare accents only.

## Material ramps (dark → light, exact hex)

### Grass (Tileset Grass, green subset; median hue 62°, S 0.80, L p5–p95 = 110–110)
Flat field + speckle. Base dominates; do not gradient the field.
- Speckle dark: `#636917` · `#656C17` · `#686F16`
- **Base (95.1% of green): `#72751B` L110**
- Speckle light: `#787B21` · `#7F8124` · `#7F8226`
- Rare warm accent in sheet: `#C6A740` (0.08%)

### Path / dirt-neutral inside grass sheet (median L126, S 0.10)
`#7C7B6E` (15%) → `#807F72` (49%) → `#878679` (24%) → `#8D8B83` → `#939189`

### Stone ground (Tileset Stone Ground, neutral subset; median hue 51°, S 0.10, L p5–p95 = 119–140)
Flat field + speckle, same construction as grass.
- Speckle dark: `#645E52` · `#747065` · `#7B766E`
- **Base (86.6% of neutral): `#878579` L133**
- Speckle light: `#8E8C81` · `#98968E` · `#A2A09A`
- Brown edge/crack subset (median hue 22°, S 0.60, L p5–p95 = 57–75):
  `#57331E` → `#57341F` → `#593723` → `#5E3C28` → `#62402C` → `#664633`

### Wall (Tileset Wall, neutral subset; median hue 37°, S 0.10, L p5–p95 = 96–138)
Warm grey, darker and browner than stone ground. This is the wall/roof body
colour family in Basic — there is **no saturated red/orange roof ramp** in the
sampled sheets; do not invent one.
`#5F554C` (3%) → `#665F58` (25%) → `#676159` (23%) → `#6C675F` (18%) →
`#767469` (8%) → `#868579` (18%) → `#94928B` (5%)
Top exact: `#665F58` 18.3% · `#868579` 15.5% · `#676159` 14.8% · `#767469` 6.3%

### Struct neutral (buildings/props body; median L115, S 0.10, L p5–p95 = 95–136)
`#635B53` (12%) → `#68625A` (17%) → `#6E6A5E` (15%) → `#767468` (20%) →
`#7E7C6E` (17%) → `#868579` (16%) → `#918F88` (4%)
Struct green is the grass family again: `#656517` → `#6D6E19` → `#72751B`
(75%) → `#74771E`.

### Wood — structural trim/beams (Wall + Struct brown; median hue 23°, S 0.60, L p5–p95 = 48–80)
Dark, low-value; this doubles as the outline family.
`#482413` → `#4F2913` → `#56321C` → `#5A3B27` → `#5B4435` → `#5D4E42`
Struct variant: `#4F2913` (19%) → `#53301A` → `#593621` (24%) → `#5A3B27` →
`#5A3E2B` (23%) → `#5E4635` → `#645342`

### Wood — props (median hue 25°, S 0.50, L p5–p95 = 47–120)
Wider ramp than structural wood; lit faces reach L110–128.
`#4F2913` (24%) → `#5B3923` (18%) → `#644630` (19%) → `#605040` (8%) →
`#765B3C` (15%) → `#836A4D` (11%) → `#957D5D` (6%)
Props neutral (stone/cloth): `#645E54` → `#6C665D` → `#767166` → `#7F7B6F` →
`#878579` → `#939186` → `#AAA79D` (rare highlight, L167)
Props cyan accent (tiny, 205 px): `#53CEE7` / `#6CCFE3`, L182–187 — the only
bright saturated accent in the set; use sparingly or not at all.

### Plant leaf (median hue 60°, S 0.80, L p5–p95 = 76–128)
Olive, same hue family as grass but darker and value-modelled. No blue-green.
`#575112` (20%) → `#606215` (16%) → `#6B6D17` (20%) → `#76761E` (16%) →
`#807F23` (14%) → `#888431` (13%)
Darkest leaf exacts: `#4B5012` · `#494E11` · `#4C4F10`. Lightest common:
`#8B8632` · `#888930` · `#8C8733` (L128–130). Leaf highlights stop ~L133
(p99); nothing leafy is brighter than the stone base by much.

### Plant trunk / dark warm (median hue 39°, S 0.80, L p5–p95 = 58–81)
`#563915` (20%) → `#593F16` (18%) → `#5D4616` (23%) → `#624B1A` (18%) →
`#67511B` (9%)

### Shadow
- Separate shadow sheets (opaque): `#311512` (58%) · `#311A12` (26%) ·
  `#331611` (15%) · `#351817` (1%). L27–30, warm near-black brown.
- Baked with-shadow variants (Extra): `#39160A` at alpha 77/255 ≈ **30%**.
- Wall/Struct contact shadow: `#38170D` at alpha 51/255 = **20%**.
Rule: shadow is warm brown at 20–30% alpha when baked; never neutral grey,
never pure black.

### Outline / edge colours (opaque pixels touching transparency)
- Props: `#4F2913` = 14.8% of all edge px (next colours are its neighbours
  `#4E2812`, `#502A13`)
- Wall: `#4F2913` 32.8% of edge · `#5A3B27` 19.9% · `#5B3C29` 9.2%
- Struct: `#593621` 10.2% · `#4F2913` 8.1% · `#5C3D2A`/`#5B3C29`/`#5A3B27` ~5% each
  (plus grass `#72751B` edges where green meets transparency)
- Plant: `#563915` 9.5% of edge · leaf edge `#787B21`
- Stone ground: brown edge `#57341F`/`#57331E`/`#63412E`
- Player (reference): darkest `#311512` 19.7% of sprite; edge browns
  `#6A4D39` 21.8% · `#311512` 20.0% · `#5A3A27` 11.1%
Rule: outline = `#4F2913` family (dark warm brown, L48), softened with
`#5A3B27`-family neighbours; plant outline `#563915`. No black outlines.

## Value / saturation guardrails

| Material | L p5 | L median | L p95 | Median hue | Median S |
|---|---:|---:|---:|---:|---:|
| Grass green | 110 | 110 | 110 | 62° | 0.80 |
| Stone ground | 119 | 133 | 140 | 51° | 0.10 |
| Wall neutral | 96 | 100 | 138 | 37° | 0.10 |
| Struct neutral | 95 | 115 | 136 | 46° | 0.10 |
| Wood trim | 48 | 58–61 | 80 | 23° | 0.60 |
| Wood props | 47 | 74 | 120 | 25° | 0.50 |
| Plant leaf | 76 | 103 | 128 | 60° | 0.80 |
| Plant trunk | 58 | 70 | 81 | 39° | 0.80 |
| Shadow (opaque) | 27 | 27 | 30 | 6° | 0.60 |

- Whole environment lives between L47 (wood/outline) and ~L146 (wall
  highlight); L150+ is accent-only (cyan, pale cloth `#AAA79D`–`#C6C4BB`).
- Greens are olive: hue 57–62°, high saturation, value carried by lightness
  steps of ~8–10 L, not hue shifts.
- Neutrals are warm: hue 37–51° at S ~0.10 — grey with a brown/yellow cast,
  never blue-grey.
- Contrast is gentle: adjacent ramp steps differ by ~6–12 L. Hard value jumps
  only at outline (`#4F2913` L48 against L100–133 bodies).

## Detail-density numbers (why flat shapes clash)

- Grass sheet: 60 unique colours / 65,516 opaque px — flat.
- Stone ground: 254 / 51,110 — flat.
- Wall: 912 / 41,671. Struct: 2,044 / 66,217.
- Plant: 4,189 / 26,396. Props: 8,402 / 46,173 — dense micro-variation;
  top single colour is only 1.0% (Plant) / 2.6% (Props) of opaque pixels.
Match: flat grounds, busy modelled props/plants with many near-neighbour
variants inside the ramps above. A prop filled with 3 flat colours will read
as a different game next to Cainos.
