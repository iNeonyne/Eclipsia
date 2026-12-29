# Elyra — Colours (sampled from turnaround reference)

Source: `~/workspace/user/files/1000536375_7_lp0r.jpg` (1344×756 JPEG,
front / right / left / back orthographic A-pose sheet).

Method: pixel sampling with Python PIL. For each element a region was
sampled across the views where it appears, filtered to that element's hue
range (to exclude background, skin, and neighbouring parts), and the
median / percentile values recorded. "Base" below is the recommended
albedo / material colour; shadow and highlight are the painted shading
range in the reference, useful for checking a lit render against the
sheet rather than baking into the texture. Values are exact-ish: JPEG
compression and painted gradients mean ± a few units per channel.

## Main palette

| Element | Base (use this) | Shadow | Highlight | Notes |
|---|---|---|---|---|
| Hair | `#E1DFDF` | `#A59FA5` | `#EEEEF0` | Silver-white, near-neutral with a faint cool/lavender cast in shadow. Front median `#DFDEDF`, back `#E1DFDF`; mid-shadow `#C9C9CB`, brightest strands approach `#FFFFFF`. Do not use pure white as albedo or it will blow out under lighting. |
| Skin | `#F7E0D0` | `#EACAB3` | `#FDE7DA` | Pale warm peach. Face median `#F8E0D0`, arms `#F7E0D0`, thighs `#F7DFCE`. Deeper occlusion/shadow under chin and between thighs reaches ~`#CAA696`. |
| Eyes (iris) | `#8C3C33` | `#471E1C` | `#B45657` | Dark muted red. Tight iris-box medians were `#6C3C39` (left) / `#7A3D3A` (right) including upper-iris shading; saturated mid-iris samples `#8C3C33`, `#873333`. Lower-iris bright reflection ~`#EA9290`. Pupil/outline near-black red `#2E0600`. |
| Scarf (purple) | `#623D75` | `#3D264E` | `#774B8A` | Deep violet. Front neck-wrap median `#623D75`, side/back tails `#653F77` / `#623E74`; bright folds up to `#784F8B`, shadowed tail undersides `#402851`. Clearly blue-leaning purple (B > R > G), not magenta. |
| Dress (black) | `#322E33` | `#211C22` | `#3F383F` | Soft black with a slight purple-grey cast — not pure black. Torso median `#322E33`, skirt/back `#332F35` / `#322F34`; deepest folds `#1D1A21`. Keep albedo at base value; let lighting create the darker folds. |
| Gold trim | `#BEA580` | `#9F8467` | `#CFB793` | Pale antique / champagne gold piping on dress, skirt, gloves and boots (strict gold-filter median, front garment). Darker bronze edge pixels ~`#775E3F`. Much paler and less saturated than a saturated yellow-gold; metallic material with this as base colour. |
| Boots | `#2F2C31` | `#211F26` | `#3E4346` | Near-black, very slightly cooler than the dress. Leg medians `#312E34` / `#2F2D33`, dark core `#2F2C31`; heeled shoes `#2B292F`. Highlight is a cool grey sheen, so a lower-roughness finish than the dress fabric. |
| Spine core (blue) | `#6BADE2` | `#4871A1` | `#B0FEFF` | Glowing cyan-blue segmented core down the back (x≈1137–1160, y≈231–326 in source). Centre-column median `#6BADE2`, emissive centre samples `#B0FEFF`–`#B6FFFF`, outer glow/edge `#4871A1`, deepest edge `#24437C`. Use base as albedo + strong emission toward the highlight colour. |
| Halo | `#D9C399` | `#8C7855` | `#FFF1CD` | Pale warm gold ring, brighter than the dress trim. Front-ring median `#D9C399`, bright core `#FFF1CD` (peak `#FFF3CB`), anti-aliased/shadow edge `#8C7855`. Emissive material recommended. |
| Background | `#2C3033` | `#212528` | `#404549` | Vertical gradient, cool dark grey. Stops sampled in empty areas: top `#212528`, upper `#222629`, mid `#2C3033`, lower `#383B40`, floor `#404549`. Use `#2C3033` if a single backdrop colour is needed. |

## Secondary / detail colours

| Element | Base | Notes |
|---|---|---|
| Gloves | `#302D32` | Same soft-black family as dress/boots; median of front gloves, shadow `#221F26`, highlight `#373A3F`. |
| Boot diamond inlay (back) | `#583865` | Purple diamond on rear of each boot; a darker, muted version of the scarf purple. Highlight `#68486F`, shadow `#402548`. |
| Skirt inner lining | `#402851`–`#583865` | Purple lining visible inside the skirt split matches the scarf shadow range. |

## Quick copy list (base colours)

```
hair        #E1DFDF
skin        #F7E0D0
eyes        #8C3C33
scarf       #623D75
dress       #322E33
gold trim   #BEA580
boots       #2F2C31
spine core  #6BADE2  (emissive centre #B0FEFF)
halo        #D9C399  (emissive centre #FFF1CD)
background  #2C3033  (gradient #212528 -> #404549)
```
