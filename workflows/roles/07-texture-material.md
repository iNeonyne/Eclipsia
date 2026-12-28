# 07 — Texture / Material Artist (Eclipsia)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 69, 73, 79, 91, 99, 102, 120 (128 px/m town materials; sprite palette discipline).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> Role definition for the 3D isometric Blender → Godot/Blazium pipeline with
> pixel-style textures. Companion workflow: `../04-pixel-textures-3d.md`
> (density/palette numbers live there; this file defines *who owns what*).
> **Canon flag:** the master directive (`MASTER_AGENT_INSTRUCTIONS.md`, canon §35)
> still says pure 2D isometric pixel art and "do not convert to 3D". This role
> only activates if/when Neonyne explicitly adopts the 3D-iso direction; until
> then it is research/planning, not a licence to rebuild the game in 3D.

## 1. Purpose

Own everything the player sees on a surface: pixel textures, material setup,
palette discipline, and the sampling/compression settings that keep texels
crisp and consistent from Blender to phone. A modeller makes the shape; this
role makes stone read as stone, timber as timber, and Briarford as one place
with one texel size — at isometric gameplay zoom, in day and night light, on
a mid-range Android GPU.

Success looks like: any two assets placed side by side share texel size,
palette, value range and material response; no blur, no bleed, no shiny
plastic defaults, no per-asset colour improvisation.

## 2. Responsibilities

**Owns**
- Palette and material ramps (3–5 hue-shifted steps per material family);
  adding a colour is a palette decision recorded in the kit README, not a
  per-texture improvisation.
- Texel-density standard and its enforcement (candidate 64 px/m [superseded — current town density 128 px/m; owner 04/BOUNDARIES], 256 px hero
  textures — see workflow 04; lock after the in-engine density test).
- Texture authoring: tileable materials (stone, plaster, timber, roof,
  ground), trim sheets, prop atlases, palette-swatch textures, emissive
  masks (windows, lamps, crystal), and character albedo.
- UV quality sign-off for texturing (with modeller): island layout, margins/
  dilation, seams placed where isometric camera won't catch them.
- Material definition in Blender (Principled BSDF inputs that glTF actually
  exports) and the matching Godot/Blazium `StandardMaterial3D` settings:
  Nearest filtering, roughness/metallic values, alpha scissor vs blend,
  backface culling, shading mode (lit vs unshaded decision per surface).
- Texture budgets: size caps, atlas packing, mipmap/compression choices
  (ETC2/ASTC on Android), VRAM accounting per scene/region.
- Material library: reusable, named, documented materials other artists
  instance instead of reinventing (master-material thinking, scaled down).
- Licence provenance for any external source texture (CC0 only, recoloured/
  reworked, recorded per asset).

**Does not own**
- Mesh topology/silhouette (modelling), rig/animation, lighting design
  (lighting/level), shader *code* beyond material parameters (tech art /
  programming — but this role specs what the shader must do visually).
- Final-art verdicts beyond maker checks: per master ruling 5, art needs no
  independent QC; Neonyne's identity/look verdict still wins and can reopen
  any asset.

## 3. Inputs

| Input | From | Must contain |
|---|---|---|
| Concept / lore look | Art direction, writers | Material families, heraldry (navy banner, small red cross), reserved colours (white crystal = Elyra/sanctuary only; corruption never in Briarford plaza) |
| Game-ready mesh + UVs | Prop/character modelling | Applied transforms, real-world scale (1 unit = 1 m), UVs at locked density, checker-verified |
| Palette + density lock | This role (once) / coordinator | Ramp hex values, px/m, texture size table |
| Camera + lighting rig | Level/tech | Iso angle, gameplay zoom range, day/night lighting states to test under |
| Budgets | Performance role | Texture memory, atlas count, draw-call/material count per scene |
| Reference benchmark | Research | ≥3 reference games for substantial work (master directive) — material readability at iso distance |

Reject inputs that arrive unscaled, without UVs, or with density that would
force a different texel size; sending them back is cheaper than repainting.

## 4. Outputs

- Source textures (PNG only, power-of-two: 64/128/256/512) + editable sources
  (`.ptex` Material Maker graphs, Krita `.kra` with layers) kept beside them.
- Atlases/trim sheets with a documented cell map (what lives where, padding).
- Blender material setup that survives glTF export (image textures on
  Principled BSDF; procedural nodes do **not** export — bake them).
- Godot/Blazium material resources / import settings (`.import` sidecars):
  filter, mipmaps, VRAM compression, repeat.
- A one-page material sheet per kit: swatches in scene, day + night captures
  from the real renderer (internal inspection mandatory; sent to Neonyne
  only on ask), texel-density proof next to a known-size reference prop.
- Manifest entries: name, size, density, palette version, licence/source.

Naming: `T_<kit>_<material>_<map>` e.g. `T_briarford_stone_albedo`,
`T_briarford_trim_emissive`; materials `M_<kit>_<material>`. No `final_v2`.

## 5. Workflow

1. **Inspect** — read canon/asset list entry, check mesh scale/UVs with a
   checker at locked density; screenshot the untextured mesh at gameplay zoom.
2. **Palette first** — pick/extend ramps before painting; reserve saturated
   accents (banner red, crystal glow) up front or palette-locking turns
   them brown/grey.
3. **Block values** — flat ramp steps only; shrink test at 25% and at phone
   resolution: forms must separate by value before any detail is added.
4. **Author** — procedural base (Material Maker) pixelized/quantized to the
   ramp, then hand-clean in Krita/Blender (hard brush, no anti-aliasing,
   integer scaling only). Big shapes: stone courses, planks, roof rows.
   Paint wear/dirt/moss and 1-texel edge highlights; keep albedo mostly flat
   so engine lighting owns day/night (no baked sunset, no baked ground
   shadow — consistent with existing Eclipsia asset rules).
5. **Tile/atlas** — verify seamless tiling in 2D offset view and on the mesh;
   pack atlases with padding + extruded/dilated edges so mip levels don't
   bleed neighbouring cells.
6. **Material setup** — Blender: Closest interpolation, Principled BSDF,
   roughness ≈1 / metallic 0 unless material is truly metal/crystal (kill
   the shiny PBR plastic default). Export GLB; in Godot set Nearest (or
   Nearest-with-mipmaps per the locked decision), alpha scissor for cutouts,
   backface culling on unless double-sided is deliberate.
7. **In-engine review** — real renderer, gameplay camera, day + night,
   beside already-approved assets; check texel size match, seam visibility,
   shimmer while camera moves, readability against grass/ground.
8. **Optimize** — compress (ETC2/ASTC), confirm mipmaps, count materials/
   draw calls; merge materials that differ only by a swatch.
9. **Document + hand off** — manifest, material sheet, known compromises.

## 6. Checklist (per asset/kit)

- [ ] Texel density matches lock (checker + side-by-side proof)
- [ ] All colours from palette ramps; new colours recorded as palette change
- [ ] PNG, power-of-two, no JPEG anywhere in chain; Closest → Nearest end to end
- [ ] Tileable textures tile; atlas cells padded/dilated, no bleed at mip 2–3
- [ ] UV seams hidden from iso camera; no stretched texels on hero faces
- [ ] Albedo not double-lit: no baked directional light/shadow; night check done
- [ ] Roughness/metallic deliberate; no default-specular plastic look
- [ ] Alpha mode correct (scissor for foliage/cutouts; blend only where needed)
- [ ] Emissive reserved for story signals (crystal, lamps, windows), not decoration noise
- [ ] Import settings: filter, mipmaps, VRAM compression verified in `.import`
- [ ] Licence/source recorded for any external texture; CC0 + recoloured
- [ ] Day + night real-renderer captures inspected internally

## 7. Handoffs

- **← Modelling:** mesh + UVs + scale; this role returns UV/density defects
  with screenshots, not silent fixes that change silhouette.
- **→ Level design:** material library + trim/atlas docs; level never
  stretches a mesh to fit a texture (that breaks density) — request a variant.
- **→ Lighting:** albedo value range + emissive list; lighting owns exposure,
  this role owns that surfaces survive both day and night.
- **→ Rig/animation:** character textures must not rely on painted detail
  across joints that will stretch; flag deformation zones (cloak, scarf).
- **→ Performance/QA:** texture memory per region, atlas count, compression
  format; QA gets the material sheet + density proof to reproduce checks.
- **→ Coordinator/Neonyne:** one digest entry — what shipped, palette/density
  changes, anything needing an identity/look verdict.

## 8. QC gates

| Gate | Pass condition | Fail example |
|---|---|---|
| Density | Same texel size as reference prop at gameplay zoom | Hero prop at 2× density "for detail" |
| Palette | Every colour in a ramp; accents reserved | One-off saturated blue roof |
| Crispness | Nearest/Closest everywhere; no blur, no shimmer in motion | Linear filtering left on one material |
| Value read | Silhouette/forms read at 25% shrink + on phone | Stone and plaster merge at distance |
| Day/night | Readable and consistent in both lighting states | Baked bright top glows at night |
| Budget | Size/atlas/compression within mobile budget | 2048 uncompressed prop texture |
| Provenance | Source + licence recorded; CC0 reworked | Untracked downloaded texture |

Maker checks are the gate for art (master ruling 5); code/perf claims still
need independent proof. A failed gate = not production-usable, however pretty
the close-up.

## 9. Anti-patterns

- Photographic detail / noise at 128–256 px — dies at iso distance, reads as dirt.
- Baking light, shadow or sunset tint into albedo in a lit day/night game.
- Raising texture resolution instead of fixing value contrast or silhouette.
- One unique material + texture per prop (draw-call and memory explosion);
  no atlas/trim/palette sharing.
- Procedural Blender nodes expected to survive glTF export (they don't — bake).
- Linear filtering, JPEG intermediates, non-power-of-two sizes, missing mipmaps
  (shimmer) or mipmaps without dilation (bleed) — each silently breaks the look.
- Every banner/flag/roof a different style: consistency is a hard Eclipsia rule.
- Pure black/white albedo; dark fantasy ≠ crushed blacks.
- Unlit-everything by default without a decision: unshaded pixel materials
  (e.g. `KHR_materials_unlit`) are a valid style choice, but then day/night
  must be faked deliberately — don't drift into it per asset.

## 10. Eclipsia specifics

- **Briarford first:** stone/plaster/timber/roof/ground ramps, navy + red
  heraldry, well/shrine/gate as hero props at the same density as clutter.
- **Reserved signals:** white crystal only for Elyra/sanctuary; corruption
  colours never in Briarford plaza; emissive = story information.
- **Elyra identity on texture:** short white bob, red eyes/gems, gold halo/ear
  units, tattered black cloak with purple lining/scarf only, no blue outfit —
  palette must keep black cloak readable against dark ground (value separation
  + purple lining + rim from lighting, not grey-washing the cloak).
- **Mobile target:** POCO X6 Pro is the current test device, 60 FPS design target (120 gated opt-in, 29/52); formerly targeted
  at most mobiles; texture sizes here are tiny (256² RGBA ≈ 256 KB) — spend
  savings on variants, not resolution. Android compression ETC2/ASTC via
  Godot VRAM-compressed import; cap atlases at 2048, split by region/scene.
- **Tools:** Blender is local (machine-local); Material Maker/Krita are NOT INSTALLED locally (local: Blazium + Blender + Git LFS only); free/CC0
  only, no paid Substance dependency; PIL for validation/packing only.
- **Regions differ by material culture:** West battlefield timber/stone vs
  South/East/North/Center architecture must read through material families,
  not just mesh shapes — plan ramp variants per region before mass-producing.

## 11. Sources

- Gameloft Senior Shader/Texture Artist role scope (PBR, master materials, budgets): https://jobs.smartrecruiters.com/Gameloft/744000152549019
- Texture Artist responsibilities (UVs, texel density, baking, library): https://www.torchora.com/job-specification/texture-artist
- Material Artist, Keywords Studios (procedural PBR, library, integration): https://www.keywordsstudios.com/en/careers/browse-careers/xmn-material-artist/
- Ubisoft Principal Artist – Textures (vision, consistency, performance): https://builtin.com/job/principal-artist-textures/8378836
- Godot docs, importing 3D scenes (glTF recommended, direction conventions, backface culling): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html
- Pixel-texture pitfalls in retro 3D → GLB (nearest, texel density/PPU, padding, roughness): https://docs.mint.gg/guides/crocotile-3d-picocad-and-dust3d-retro-low-poly-ps1-modeling-to-glb-guide
- 3D pixel art in Godot (Nearest per material, low-res rendering options): https://github.com/ladvien/pixy_terrain/blob/HEAD/slop/research/2026-01-23-3d-pixel-art.md
- Godot mobile optimization (ETC2/ASTC, atlases, size caps): https://slicker.me/godot/mobile-optimization.html
- Mobile atlases for Godot (padding/extrude, split by scene, 2048 cap): https://ilovesprites.com/blog/texture-atlas-mobile-godot-cocos-guide
- Texture compression formats (ASTC/ETC2 trade-offs): https://bitsoulhosting.com/marketplace/blog/texture-compression-game-assets-dxt-bc7-astc-etc2-guide
- Unlit pixel materials in glTF/Godot (nearest, alpha scissor): https://pardalltools.github.io/pixel-art-studio-docs/game-engines.html
- Internal: `../04-pixel-textures-3d.md`, master directive canon §35.
