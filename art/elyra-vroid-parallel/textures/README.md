# Elyra VRoid textures — CANDIDATE

Procedural texture set for the Elyra VRoid build. Maker checks only;
independent QC and in-VRoid/in-engine proof NOT RUN.

## Licence / provenance
100% self-generated with Python PIL + numpy (`generate_textures.py`, seed
20261228). **No CC0, stock, AI-image or third-party material used** — free/CC0
route was unnecessary because procedural covers it, so there is no licence
obligation and nothing to attribute. Palette taken from the hex labels on
Neonyne's concept sheet `1000536271_2_pbko.png` (Bone White #F2F2E6, Void
Black #121016, Eclipsia Purple #6B2FA6, Scarf Violet #4A1F6E, Halo Gold
#C9A44D, Eye Red #CB1E2E), corrected by colour law:

- White crystal = Elyra/sanctuary only. The sheet's purple crystals (#9B6BFF)
  were **not** used; crystal map is white/cool facets, hair is silver-grey and
  bone ceramic warm/dimmer so neither competes with crystal.
- Purple = scarf/lining only in this set (corruption elsewhere).
- Red = eyes/gems/danger only (red gem map).
- Navy = church only — not applied to Elyra; cloak/armour blacks are lifted
  blue/violet-grey, **no pure black** in any albedo.
- Gold = halo/ear units/trim/filigree.

## Contents (all 1024×1024 PNG, seamless tiling)
| Map | Albedo | Bump | Extra |
|---|---|---|---|
| Cloak weave + stars | `tex_elyra_cloak_weave_stars_1024.png` | `_bump` | gold/pale 4-point stars |
| Scarf / lining purple | `tex_elyra_scarf_lining_purple_1024.png` | `_bump` | fold bands, diamond lattice |
| Armour + gold filigree | `tex_elyra_armour_gold_filigree_1024.png` | `_bump` | eclipse rings, scrolls, empty gem socket |
| Bone ceramic | `tex_elyra_bone_ceramic_1024.png` | `_bump` | hairline crackle |
| Hair silver-white strands | `tex_elyra_hair_silverwhite_strands_1024.png` | `_bump` | V = root→tip, highlight band V≈0.30 |
| Skin | `tex_elyra_skin_1024.png` | `_bump` | featureless; face painted on VRoid face UV |
| Brushed gold + runes | `tex_elyra_brushed_gold_runes_1024.png` | `_bump` | halo/ear/trim |
| White crystal facets | `tex_elyra_crystal_white_facets_1024.png` | `_bump` | `_emissive` mask |
| Red gem facets | `tex_elyra_gem_red_facets_1024.png` | `_bump` | `_emissive` mask |

- `elyra_material_spec.json` — 5 merged material zones (cloth; armour/ceramic;
  body/hair; gold; crystal/gem) with Principled roughness/metallic/sheen and
  VRoid MToon shading/rim values, ramps, colour-law notes.
- `elyra_textures_contact_sheet.png` — 3×3 albedo preview, 2×2 tile-proof
  inset per map.
- `generate_textures.py` — regenerates everything deterministically.

## Use notes
- Albedo/emissive = sRGB; bump = Non-Color/linear height (convert to normal
  in Blender/Godot, OpenGL Y+, if a normal map is needed — Playbook 54 §11.2
  exception route, hero armour/crystal only).
- VRoid Studio: import per item (hair/outfit) as custom texture. These are
  material maps, not VRoid UV-layout paintings: eyes/face features go on the
  VRoid face texture, cloak tatters are outfit geometry/alpha, shards are
  separate geometry (Playbook 02/54 §18), never painted on the body.
- Double-sided material only for cloak/scarf (Playbook 02 §7).
- Emissive only crystal/gem/eyes; nothing out-glows white crystal (54 §11.1).
