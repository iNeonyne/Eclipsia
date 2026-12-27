# 04 — Pixel-Art Style for 3D + Pixel Textures (Eclipsia)

## Purpose

A repeatable workflow for making **pixel-style textures for 3D props/environment** in **Eclipsia** — 3D isometric dark-fantasy action RPG, Briarford village, Godot/Blazium GLB, mobile. It covers palette/ramps, texel density, procedural generation (Material Maker 1.8), hand-painting (Krita / Blender), licence-checked CC0 recolouring, and the sampling settings that keep texels crisp (**Closest** in Blender, **Nearest** in engine) without shimmering.

Companion file: `03-prop-modeling.md` (prop/environment modeling, modular kit, budgets). Texture resolution is meaningless without the model's UVs and texel density — the two files share one locked standard.

**Starting point already in hand:** existing Sculta/Blender well + stairs with procedural **256 px** pixel textures, Closest interpolation; Material Maker 1.8 + Krita available; free CC0 textures allowed if licence-checked and recoloured. This workflow standardises around that starting point instead of replacing it.

> **Working locks (P0 Batch 1, 2026-12-27):** **64 px/m + Nearest-with-mipmaps**; lossless atlases/hero/character/UI/alpha, ASTC HQ only large tiling; camera ortho 12 m, pitch −35.264°/yaw 45°. Final lock still needs device proof — proposals below that say "test then lock" are read against these locks, not reopened per asset.
>
> Numbers are labelled **Sourced** (from guides/docs in *Sources*) or **Eclipsia starting proposal** (validate in-engine at gameplay zoom, on device, then lock).

---

## Tools

| Tool | Role | Key settings |
|---|---|---|
| Material Maker 1.8 | Procedural tileable materials (stone, wood, roof, plaster, ground); node graphs (`.ptex`), exports baked PNG maps | Export at final pixel size (256 px standard); use pixelize/quantize-style steps + palette ramps, not photographic detail. |
| Krita | Hand-painting/cleaning pixel textures, palette management, palettize, tiling checks | Pixel-art brush preset, anti-aliasing off, hard edges; scale only by integer multiples with Nearest Neighbour. |
| Blender | Preview on model, texture paint across seams, UV/checker work | Image Texture **Interpolation: Closest** (Blender manual: "No interpolation (nearest neighbor). Useful for rendering pixel art."). |
| Godot/Blazium | Final sampling, mipmaps, compression, day/night check | Material `texture_filter` = Nearest or Nearest-with-mipmaps (decision below); verify names in installed Blazium build. |
| CC0 libraries (e.g. Poly Haven, ambientCG) | Optional source textures to recolour/pixelize | Both publish assets as CC0 per their licence pages (commercial use, no credit required) — still record per-asset source/licence and re-check before shipping. |

---

## Core principles

1. **Texel density is the style.** Pixel look in 3D comes from *same-size texels on every surface* + limited palette + Nearest sampling. A 256 px texture on a well and a 256 px texture on a house must show the same texel size in world space, or they look like different games.
2. **Palette before painting.** Colours are chosen first as material ramps; every texture is locked to them. New colour = palette decision, not a per-texture improvisation.
3. **Shapes and value contrast, not noise.** At 64–256 px, photographic grain dies; big shapes, plank/stone courses, and light-vs-dark value steps are what read at isometric distance. Check every texture shrunk to 25% — if forms merge, values are wrong.
4. **Albedo stays mostly flat in a lit game.** Paint dirt, wear, moss, and 1-texel edge highlights; let engine lighting do day/night. Fully painted light (bright tops, dark crevices baked in) double-darkens and stays wrong at night. Choose per surface and be consistent.
5. **Crisp sampling everywhere in the chain.** Closest (Blender) → PNG (never JPEG — compression invents in-between colours and breaks the palette) → Nearest (engine). One Linear/bilinear step anywhere blurs the whole look.
6. **Power-of-two sizes.** 64 / 128 / 256 / 512 so mipmaps halve cleanly and GPU block compression behaves. Rectangular power-of-two (256×128) is fine for trim strips.

---

## Numbers: density, size, palette

### Sourced calibration

- Pixel-look project example: **32 px/m** texel density, **16-colour** palette, Nearest filtering; textures dropped 2048 → 128 px, base colour palette-locked. Painted counterpart: 256 px/m, linear filtering. Lesson: density + palette + filter together define the style; changing one changes the game look.
- Low-poly course: PS1-era textures **64–128 texels** across; worked example at **128 texels/m** ("blocky but clear"); palette of **~32 colours** for a whole game; material **ramps of 3–5 steps**, hue-shifted (shadows toward red/purple/blue, highlights toward yellow); 128×128 RGBA8 = 64 KB (85 KB with mipmaps).
- Mobile/lightweight painted density 64–128 px/m; standard props 256–512 px/m (painted look — not the pixel target, listed so the difference is explicit).
- UV margins: 1–2 texels can suffice with Nearest and no mipmaps; mip levels blend 2^k × 2^k blocks, so islands closer than that bleed at distance — margin + painting colour beyond island edges (dilation) prevents wrong-colour bleed. 4–8 px padding is a common rule at 2048 px painted textures.

### Eclipsia starting proposal (test, then lock one density)

Existing textures are 256 px. What they cover depends on density:

| Locked density | 256 px texture covers | 128 px covers | Feel (to verify at gameplay zoom) |
|---:|---:|---:|---|
| 32 px/m | 8 m | 4 m | Very chunky retro; stone course ≈ few texels. |
| **64 px/m (primary candidate)** | **4 m** | **2 m** | Chunky but detailed enough for stone/wood courses on a house wall / well. |
| 128 px/m | 2 m | 1 m | Finer pixel detail; more texture memory, texels may vanish on phone at isometric zoom. |

**Decision test (do once, record result):** apply the existing well/stairs textures at 32 / 64 / 128 px/m equivalents, screenshot in Blazium at gameplay camera on phone resolution, day + night. Pick the density where stone courses/planks read clearly, texels look deliberate (not noisy, not mushy), and Elyra/props/ground share texel size. Then lock it in both workflow files and the kit README. Hero props do **not** get higher density — they get stronger silhouette/value contrast.

**Texture size by use (proposal, at locked density):**

| Use | Size | Notes |
|---|---|---|
| Unique hero prop (well, shrine, gate) | 256×256 | Or atlas cell of equivalent texel area. |
| Standard prop / clutter | Atlas cell (64–128 px worth) | Shared 256×256 prop atlas. |
| Modular kit trim sheet | 256×256 (or 256×128 strips) | Horizontal strips: stone, plaster, timber, roof edge, trim. |
| Tiling wall/ground material | 256×256 tileable | Repeat by world size at locked density (e.g. 4 m tile at 64 px/m). |
| Palette texture (flat-colour props) | 16×16–64×64 swatches | Faces' UVs collapsed onto swatches; whole kit can share one. |
| Emissive (window, lamp, crystal) | Same size as albedo cell | Separate small emissive atlas; keep accents rare/saturated. |

Memory is tiny at these sizes (256×256 RGBA8 = 256 KB, ~341 KB with mipmaps, before compression) — spend the savings on more variants, not bigger textures.

**Palette (proposal):** ~32 colours total for Briarford, organised as ramps. Each material gets 3–5 steps (shadow → base → light → highlight), hue-shifted, e.g.:

- Stone (cool grey → warm highlight), plaster (warm off-white ramp), timber/wood (dark red-brown → yellow-brown), roof (dark desaturated red/brown or slate), ground/grass (muted green ramp), dirt/path, metal (dark grey → pale edge), cloth/banner (navy + red accent family), crystal/corruption accents (saturated, reserved for story signals), skin/cloth for characters later (same ramp method).
- Keep 1–2 saturated accents in the palette *before* locking (banner red, crystal glow) or palette-locking will turn them brown/grey — a documented failure mode.
- Avoid pure black/white in albedo; leave headroom for engine light/shadow. Dark fantasy ≠ crushed blacks: night readability comes from value separation + warm light accents.

---

## Step-by-step

### A. Set up the style standard (once)

1. Extract palette from approved reference (existing well/stairs + Briarford concept): sample, reduce to ~32 colours, organise into named ramps. Save as Krita palette + a palette PNG swatch sheet; version it (`briarford_palette_v1`).
2. Lock texel density via the decision test above; write it here/in kit README.
3. Decide sampling: **Nearest** vs **Nearest-with-mipmaps** (see §Sampling decision). Decide compression: lossless vs VRAM-compressed (see §Import). Record both.
4. Build a test strip scene: well, stairs, wall segment, house corner, ground tile, character-height reference — every new texture is judged there first.

### B. Procedural route — Material Maker 1.8 (tileable materials)

Best for: stone wall, plaster, roof shingles, wood planks, ground, path — surfaces that tile or fill trim strips.

1. Start from a shipped example graph (bricks/wood/etc.) rather than blank; Material Maker graphs are resolution-independent node networks, with filter nodes including pixelize, make-tileable, colorize, blend, normal-map generation.
2. Build the pattern at large scale logic (courses/planks/shingles sized in *world metres*: e.g. stone course height = texels ÷ density — at 64 px/m a 0.25 m course = 16 texels), then **pixelize/quantize down to final size** so texels are deliberate squares, not downscaled mush.
3. Colour only from palette ramps: map pattern value bands to ramp steps (colorize/gradient-map style), hue-shifted shadows/highlights. No continuous photographic gradients in final albedo.
4. Add breakup sparingly: 1-texel cracks, edge chips, moss/dirt patches in crevices — clustered shapes, not per-texel random noise (noise shimmers under Nearest + camera movement).
5. Make tileable; test 2×2 / 3×3 tiling for seams and obvious repetition. Vary with a second variant + vertex tint in-engine rather than one huge texture.
6. Export albedo PNG at final size (256). Export normal/roughness/ORM **only** if a recorded decision says this surface needs them — default pixel look is albedo-only (+ emissive where relevant); strip unused maps so they don't embed in GLBs.
7. Save the `.ptex` graph as source alongside the PNG; name `tex_briarford_stone_wall_256.png` etc.

### C. Hand-painted route — Krita (unique props, atlas cells, cleanup)

Best for: well/shrine details, signs, banners, atlas cells, fixing procedural output.

1. Canvas at final pixel size (e.g. 256×256 atlas, or the cell size). Pixel grid on; zoom with Nearest Neighbour display scaling so pixels stay square.
2. Brush: pixel-art preset (hard, 1–2 px), anti-aliasing **off** everywhere (brush, fill, selection, shapes); fill threshold tight, feather 0. Soft brushes/AA create off-palette edge colours.
3. Paint in value order: base ramp mid-tone fill → shadow shapes → light shapes → 1-texel edge highlights → details (nails, cracks, moss). Think in clusters of texels; single stray texels read as noise at distance.
4. Palette discipline: pick only from the saved palette; use Krita's **Palettize** filter (maps colours to nearest palette colour, optional dithering) to force stray colours back — then hand-clean dither if it looks noisy. Dithering is a deliberate texture (e.g. dirt transition), not a default.
5. Tiling check: offset/wrap preview (or duplicate 2×2 on a scratch layer) and fix seams by painting across the wrap.
6. Atlas work: respect cell margins (proposal ≥4 px at 256) and **dilate** edge colours outward into the margin so mip bleeding pulls the right colour.
7. Export PNG, no scaling; if a preview upscale is needed, integer multiple (2×/4×) with Nearest Neighbour only. Keep `.kra` source with layers.

### D. Blender texture paint (across seams, on-model fixes)

1. Image Texture node: texture + **Interpolation: Closest** → Base Color. Roughness ~0.8–1.0, metallic 0 (except metal).
2. Brush radius 1–2 px, strength 1, falloff constant (hard edge). Paint exact texels in the 2D image editor; paint on the 3D model to fix seam continuity.
3. **Save the image itself** (Image > Save) — saving the `.blend` alone does not write painted images unless packed. Classic lost-evening pitfall.
4. Alternatively paint in Krita and reload in Blender after each save to preview on-model.

### E. CC0 recolour route (licence-checked)

1. Choose source (Poly Haven / ambientCG publish CC0 assets; commercial use allowed, credit not required per their licence pages). **Verify the individual asset's licence on its page at download time** — "free" sites mix licences, and site logos/renders/text are not necessarily CC0.
2. Record in the asset log: asset name, source URL, licence, date checked, modifications. No log entry = not shippable.
3. Transform to Eclipsia style — never ship raw photo texture: crop/resize to tile, reduce to final pixel size, palettize to Briarford ramps (Krita Palettize / Material Maker colorize), repaint details, check tiling. The result must match texel density + palette of procedural/hand-painted pieces.
4. If it still looks photographic next to the well/stairs, reject it. Style match beats convenience.

### F. Apply, import, verify (Blazium)

1. UVs at locked texel density (file 03 §5): checker test, seams hidden, margins + dilation, stacked/mirrored identical parts.
2. Export GLB with textures; confirm no unused normal/ORM maps embedded.
3. In Blazium, set every pixel material's sampling per the locked decision; confirm imported materials didn't default to Linear. Canvas/UI default filter settings do not substitute for 3D material sampling — check the material itself.
4. Test in the strip scene + a Briarford street: gameplay zoom, phone resolution, day/night, camera moving (shimmer check), beside well/stairs/character reference.
5. Maker conformance + Neonyne look verdict (no art-QC gate, 58 §11A): palette compliance (count colours), texel-size match, tiling seams, value read at 25% shrink, night readability.

---

## Sampling decision: Nearest vs Nearest-with-mipmaps

Godot's BaseMaterial3D documentation describes the options plainly:

- **Nearest** (`TEXTURE_FILTER_NEAREST`): reads nearest pixel only — pixelated up close, **grainy from a distance** (mipmaps not sampled).
- **Nearest with mipmaps** (`TEXTURE_FILTER_NEAREST_WITH_MIPMAPS`): nearest pixel + blends between nearest mipmaps — **pixelated up close, smooth from a distance**.
- Linear variants blend neighbouring texels — soft/blurry; not for this look.

**Eclipsia proposal:** start with **Nearest-with-mipmaps + mipmaps generated on import**, because isometric scenes still contain a range of distances (near foreground vs far street end) and plain Nearest shimmers/grain on ground/walls when the camera moves. Compare against plain Nearest in the test strip (still + moving camera, phone resolution). Whichever wins becomes the single standard for all pixel materials — mixing filters per prop breaks texel consistency. Record the decision; verify the equivalent setting name/behaviour in Blazium.

Related import decisions:

- **Mipmaps:** generate for 3D textures (distance shimmer control). Atlas margins/dilation (above) are what make mipmaps safe for pixel atlases.
- **Compression:** VRAM compression (ASTC/ETC2 on mobile) saves memory but block artifacts can shift palette colours and dirty flat texel areas. At 256 px, textures are already tiny — proposal: test **lossless** first for palette/atlas textures, compressed for large tiling ground/wall if memory demands; compare side-by-side for colour shift. Lock per texture class, not per whim.
- **Repeat wrapping:** tiling materials repeat; atlas/unique textures clamp. Wrong wrap = whole-atlas repeat bug or smeared edges. Set deliberately per texture.
- **Alpha:** cutout (alpha scissor/test) for foliage/signs with hard pixel edges; avoid alpha-blended pixel textures (sorting + soft edges + instancing limits).

---

## Palette & painting rules (quick reference)

- Ramps: 3–5 steps/material, hue-shifted; value contrast carries readability, hue is decoration.
- Edge highlight: 1 texel of lightest ramp step on top/outer edges; shadow line: 1 texel darkest step under overhangs/in crevices. This fakes bevel light when geometry bevel is sub-pixel.
- Clusters over noise: details in 2–4 texel clusters with clear shapes; avoid single-texel speckle and high-frequency checker dither on large surfaces (shimmer).
- Repetition breakers: 2–3 variants per tiling surface, vertex-colour tint variation, decal/clutter dressing, rotation/mirroring where UVs allow.
- Signs/text: unique UVs (never mirrored), painted at final texel size, checked readable at gameplay zoom — if text needs more texels than density allows, use symbols/shapes instead.
- Emissive accents (windows, lamps, crystal): saturated warm/cool accents against muted albedo; emissive is a separate map/material decision, tested at night so Briarford glows without blowing out palette.

---

## Checklists

### Per-texture done checklist

- [ ] Final size power-of-two; texel density = locked standard; world coverage recorded (e.g. 256 px = 4 m at 64 px/m)
- [ ] Palette-locked (~32-colour Briarford palette, ramp steps only); colour count checked
- [ ] Value read passes at 25% shrink and at gameplay zoom on phone resolution
- [ ] Tiling tested 2×2/3×3 (if tileable); atlas margins ≥4 px + dilation (if atlas)
- [ ] Closest in Blender preview; PNG export (no JPEG); source saved (.ptex / .kra / .blend image saved)
- [ ] No unused normal/ORM maps; emissive only where intended
- [ ] CC0 log entry complete (if CC0-derived) with licence + date + modifications
- [ ] In-engine: sampling = locked standard, wrap correct, day + night + moving-camera shimmer check
- [ ] Side-by-side with well/stairs reference: texel size, palette, value family match
- [ ] Maker conformance evidenced; Neonyne look verdict for identity/hero (no art-QC gate)

### Style-standard lock checklist (once)

- [ ] Density decision test done (32/64/128) and locked value recorded
- [ ] Palette v1 saved (Krita palette + swatch PNG), accents included
- [ ] Sampling decision (Nearest vs Nearest+mipmaps) + compression per class recorded
- [ ] Test strip scene built; well/stairs conform to the locked standard (or updated to it)

---

## Pitfalls

- **One Linear step ruins crispness.** Blender Closest but engine Linear (or Krita bilinear scale, or JPEG export) = blurry texels. Audit the whole chain.
- **Density drift.** Unique 256 on a small prop + 256 stretched over a house = mismatched texels. Density is locked; texture *size* follows surface area.
- **Downscale mush.** Shrinking a detailed/photo texture with smooth filtering, then calling it pixel art. Pixelize/quantize to palette + hand-clean clusters.
- **Off-palette colours.** Soft brushes, AA selections, gradient tools, JPEG, and compression artifacts all invent colours. Hard tools + Palettize + colour-count check.
- **Atlas bleeding.** Tight islands + mipmaps = neighbour colours fringing at distance. Margins + dilation; test at distance, not just close-up.
- **Tiling inside atlas.** Repeat wrap repeats the whole atlas image. Tiling surfaces get own texture or cut geometry (file 03).
- **Painted light + dynamic lighting.** Baked top-light/shadows fight day/night. Flat albedo + dirt/wear/edge lines; engine does light.
- **Noise shimmer.** Per-texel random detail + Nearest + moving camera = crawling surfaces. Cluster detail, keep large areas calm.
- **Palette lock killing accents.** Saturated red/crystal not in palette → brown/grey output. Reserve accents first.
- **Unsaved Blender paint.** `.blend` saved, image not saved/packed, work lost. Save image explicitly.
- **CC0 assumption.** "Free download" ≠ CC0; licences differ per asset/site and can change. Log + re-check; transform to style regardless.
- **Normal/ORM bloat.** Disconnected-but-embedded maps inflate GLB and fight the flat look. Remove nodes, verify GLB contents.

---

## Eclipsia notes

- **Briarford palette identity (proposal):** cool stone + warm plaster/timber + dark roofs, muted greens, navy/red banner accents, warm window/lamp emissive at night. Corruption/crystal colours stay saturated and rare — story signal, not decoration. Later regions get new ramp families under the same method/density.
- **Well + stairs are the texture reference** (256 px procedural, Closest). Every new material is approved next to them; if the locked density/palette changes, update them too — no legacy exceptions.
- **Day/night is a texture test, not just lighting:** check albedo value separation under both; emissive windows/lamps carry night readability; avoid albedo so dark that night turns Briarford into silhouettes, or so bright that day washes out.
- **Mobile:** tiny textures are a performance gift — keep them tiny, share atlases/materials, instance repeats (file 03). Spend budget on variants and dressing, not resolution.
- **Blazium verification:** Godot docs (BaseMaterial3D filter modes, glTF import) are the reference; confirm equivalent names/defaults in the installed Blazium build and record differences in the kit README.
- **Status honesty:** label textures blockout/candidate/final; production = palette + density + in-engine day/night maker conformance + Neonyne look verdict (58 §11A; art "final" retired).

---

## Pixel-art style for 3D — deep dive (2026-12-27)

Ownership: **04 owns the pixel-3D look execution** (texel/screen maths, sampling,
style pillars, reference verdicts). 30 owns palette/colour law + concept process,
54 paint craft, 24 lighting placement, 52 renderer cost, 58 §11A verdict system.
Labels: [Sourced] / [Proposal] / [Verify in Blazium/device].

### Verdict

Pixel 3D is not "low-res textures on normal models." It is one system:
**chunky silhouette-first geometry + one texel density + limited hue-shifted
palette + hard sampling + simple modern lighting + restrained post**, judged
at phone size in motion. Silhouette, palette and lighting carry the image;
texture gives chunky surface identity, not fine detail. Any one part done in a
different style (smooth VFX, glossy PBR, soft shadows, DOF) breaks the whole.

### Reference games — adopt / adapt / reject

| Reference | Take | Reject for Eclipsia |
|---|---|---|
| Valheim [Sourced] | Core formula: low-res textures + sparse polys + modern light/fog/post; biome colour identity | First-person close-up tolerance — at iso distance noisy texels become mush |
| Eastward [Sourced] | Hue-shifted shadows, warm/cool light pools, selective bloom | Per-asset hand-painted bump layers — too costly for open world; use geometry/vertex AO/simple normals |
| HD-2D / Octopath [Sourced] | Miniature-diorama staging, focal lighting | Sprite-in-3D technique, heavy DOF/tilt-shift — blurs telegraphs/enemies, fill-rate cost on mobile |
| Alabaster Dawn [Sourced] | Closest genre ref: pixel + subtle 3D perspective, silhouette + combat readability in dense effects | — (CrossCode is 2D: animation/telegraph ref only, not a 3D-texture ref) |
| Prodeus / DUSK [Sourced] | Hard value contrast, emissive accents | Sprite billboards, FPS darkness — iso needs stable ground contact/direction read |
| Pseudoregalia / Corn Kidz 64 | Proof chunky geometry charms | PS1/N64 smear, vertex wobble, posterised animation — fights crisp 64 px/m + fast combat |
| A Short Hike [Sourced] | Flat cohesive shading, soft selective outlines, no AA | Full-screen low-res pixelation — Eclipsia pixelates via textures; a second pass double-pixelates and shimmers |

### Style pillars

1. **Geometry first, texture second.** Exaggerated proportions, chamfered
   edges, thick roofs/branches/shards, clear negative space. Texture features
   span **2–4 texels** [Proposal]; isolated 1-texel noise/thin lines/photographic
   detail = moiré at iso zoom. Detail invisible at phone size is cut (30 §8B).
2. **One texel density everywhere** — characters, props, terrain (64 px/m
   working lock); exceptions documented, never per-agent taste. Hero assets get
   stronger silhouette/value, not denser texels.
3. **Limited palette, strong values** (30 owns law): 3–5-step hue-shifted
   ramps, muted ground, saturation reserved for Elyra/crystal/corruption/
   interactable/danger. Shadows shift hue (blue/plum/teal), never just to black.
   Colour law holds: white crystal/sanctuary only, purple corruption + Elyra
   scarf/lining, red danger/gems, navy heraldry; no corruption in Briarford plaza.
4. **Modern but simple lighting** (24 owns placement): one shadowed directional,
   coloured ambient/hemisphere, baked/vertex AO + contact shadow under actors,
   few dynamic points. No glossy PBR, fine normal maps, or soft shadow blur
   erasing texel structure. Emissive reads without bloom.
5. **Selective outlines only:** Elyra/enemies/NPCs/interactables (texture-edge
   or shader); terrain/buildings normally none. Universal outlines = noise +
   extra geometry/draw cost.
6. **Post restraint:** grade/vignette/very light bloom only. No DOF, chromatic
   aberration, grain, or screen pixelation. MSAA for geometry edges only if
   device cost allows [Verify]; FXAA/TAA off (they smear the grid).
7. **Animation/VFX coherence** (05/15 own craft): smooth skeletal motion,
   strong poses, no low-fps posterisation; VFX = hard-alpha pixel clusters,
   chunky shard trails, flat telegraphs at texture scale. Smooth gradients/
   soft smoke/realistic particles read as a different game.

### Screen maths — texel vs render pixel [Sourced/derived]

Ortho size 12 m ⇒ render px/m = viewport_height / 12. A 64 px/m texel is
exactly 1 render pixel only at **768 px render height**; at 1080p it is
≈1.41 px (crisp, not texel-perfect); at 540p ≈0.70 px (minification shimmer).
Ground/wall/roof texels cannot all be 1:1 at once at −35.264°/45° — do not
chase perfect texel alignment per plane.

- **A/B test, then lock** [Proposal]: (a) native res + camera snapping vs
  (b) fixed-height SubViewport (≈768p) + Nearest/integer presentation, UI
  outside the low-res viewport. Never stack a pixelation shader over native
  rendering — double quantisation crawls.
- **Camera snapping:** smooth-follow a virtual focus, project onto camera
  right/up, round to whole render pixels, slide the image by the fractional
  remainder (1–2 px padding). Snap visual transforms, never physics.
  Skeletal sub-texel motion can still swim — judge in motion, not stills.
- **Scaling settings** [Verify names in Blazium 0.9.149]:
  `rendering/scaling_3d/mode` + `scale` / `Viewport.scaling_3d_mode`,
  `scaling_3d_scale`; FSR is Forward+-only (unavailable Mobile/Compatibility);
  nearest scaling wants integer-divisor scales (0.5/0.333/0.25) if present.
  Dynamic `scaling_3d_scale` = thermal fallback, not the style.

### Sampling, shimmer, alpha

- Per material `texture_filter = TEXTURE_FILTER_NEAREST_WITH_MIPMAPS`
  (shaders: `filter_nearest_mipmap`); project default filter is mainly
  Canvas/2D — set 3D materials explicitly; import must generate mipmaps.
  Import preset must state mipmaps/compression explicitly (Blazium defaults trap).
- `Viewport.texture_mipmap_bias`: start 0, try +0.25 if shimmer [Proposal];
  negative = sharper/grainier. Oblique ground may benefit from anisotropic
  variant at level 4, but drivers can soften Nearest [Verify on device].
  Hard mip steps (`use_nearest_mipmap_filter`) trade shimmer for distance popping.
- **Foliage/alpha:** alpha-scissor (`TRANSPARENCY_ALPHA_SCISSOR`, threshold
  ≈0.5, usually cull disabled) — no sorting problems, casts shadows. Failure
  mode is mip alpha erosion (leaves thin/vanish): dilate colour+alpha into
  transparent texels, coverage-preserving mips, or lower threshold on far LODs.
  Alpha-to-coverage + MSAA softens edges — weakens pixel hardness, A/B only.
- **Vertex snapping (PS1 wobble): rejected.** Ortho gains nothing; it adds
  jitter, breaks thin geometry, can mismatch shadow passes.

### Lighting/post in pixel style

- Start `diffuse_mode = DIFFUSE_TOON`, `specular_mode = SPECULAR_TOON`
  [Proposal/Verify]; or custom `light()` quantising
  `dot(NORMAL, LIGHT) * ATTENUATION` into 2–4 bands so cast shadows band too.
  Coloured ambient, never black shadows. Hard/low directional shadow filter;
  tune `shadow_bias`/`shadow_normal_bias`; Bayer dither only at band transitions.
- **Posterize/palette-snap post is optional and last:** after fog/lighting,
  before UI. It can enforce palette but also band skin/sky and crawl in motion —
  adopt only if A/B capture proves it; texture palette discipline is primary.
- **Fog/day-night:** depth/height fog only (no volumetric on Mobile/
  Compatibility); `TONE_MAPPER_LINEAR` preserves palette [Proposal]; sun,
  ambient and fog colour animate from one time-of-day gradient (24/72 own).
  Smooth fog creates off-palette gradients — quantise/dither or keep density low.
  Sparse hard-edged emissive/glow; half-res glow can flicker as camera steps.
- **Outlines:** inverted hull (`next_pass`, grow) robust on both renderers but
  doubles outlined draw/vertex cost, width varies — heroes/characters only.
  Depth-edge post = uniform 1 px, no geometry, but renderer/depth handling +
  foliage noise [Verify]. Texture-painted edge lines are the default.

### Per-surface rules

- **Characters:** same 64 px/m; face/eyes painted for iso read, not portrait
  detail; Elyra human body + skin hands undamaged, robotic internals revealed
  damaged — damage read by silhouette/value/emissive cracks, not texture noise.
  Shards separate layer, white crystal, chunky facets, never solid weapon.
- **Buildings/kit:** geometry carries roof/wall planes; texture carries courses/
  planks/shingles at 2–4 texel features; 1-texel edge highlight + shadow line
  fake sub-pixel bevel light. House lesson: tiles/stones as geometry = 63k tris
  hero-only — decide geometry-vs-texture-vs-cut before modelling (30 §8B, 69).
- **Ground:** calm large areas, clustered breakup, variants + vertex tint;
  per-texel noise crawls under moving camera. Diagonal-pan capture mandatory
  (ground anisotropy, 41 §16).
- **Enemies/telegraphs:** value separation from ground at every time of day;
  purple corruption emissive seams; telegraph floor readable in shadow/night —
  hiding state is wrong, not the telegraph (24).

### Failure modes

Mixed texel density; stretched UVs; 1-texel detail moiré; mip-bleed seams;
actors matching ground value; muddy brown/grey palette; plastic specular;
bloom/DOF hiding attacks; outlines on everything; VFX smoother than world;
retro wobble/blur mistaken for pixel art; double pixelation; posterize crawl.

### Gates PX1–PX6 — all NOT RUN

- **PX1** Density/screen A/B: native+snapping vs 768p SubViewport, phone-size
  moving capture, day/night — lock one presentation.
- **PX2** Shimmer walk: diagonal pan + street traversal, ground/roof/fence
  texel stability, mip-bias/anisotropy verdict recorded.
- **PX3** Line-up: Elyra/NPC/enemy/house/tree/well at true scale, greyscale +
  colour + phone thumbnail — one texel size, value separation.
- **PX4** Lighting bands: toon vs custom quantised light(), shadow-band +
  night plaza capture, telegraph readability floor.
- **PX5** Alpha/foliage distance: scissor erosion at gameplay + far zoom,
  dilation/coverage fix proven.
- **PX6** Device: Mobile + Compatibility captures on POCO-class phone,
  FPS/thermal with chosen scaling/MSAA — desktop/Xvfb is not device proof.


## Sources

Full URLs as returned by web search/open during research (2026-12-27). General guides are calibration references; Eclipsia proposals require in-engine/device validation.

- Small pixel textures, ramps/palette (~32 colours), atlases, Closest, painted vs engine light: https://learn.sharebox.app/3d-modelling/2-2/
- Texel density math, checker test, margins/mip bleeding, stacking, trim vs tiling: https://learn.sharebox.app/3d-modelling/2-1/
- Pixel style bible (32 px/m, 16 colours, Nearest, palette lock, PNG not JPEG, strip normal/ORM): https://sprixen.com/blog/how-to-make-3d-game-assets-with-ai
- Blender Image Texture Interpolation — Closest = nearest neighbour for pixel art: https://docs.blender.org/manual/en/4.2/render/shader_nodes/textures/image.html
- Godot BaseMaterial3D texture filter modes (Nearest vs Nearest-with-mipmaps behaviour): https://docs.godotengine.org/en/4.1/classes/class_basematerial3d.html
- Godot StandardMaterial3D / ORM material parameters: https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- Godot importing 3D scenes (glTF recommended): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html
- Material Maker 1.8 overview (node graphs, pixelize/make-tileable filters, export maps): https://www.claudepluginhub.com/skills/jasonmello-pixelstrata/material-maker
- Krita pixel-art settings (hard brush, AA off, palette size, Nearest Neighbour upscale): https://skillmd.com/skills/kevinzhow/rungic-krita-pixel-art
- Krita Palettize filter (nearest palette colour, optional dithering): https://docs.krita.org/it/_sources/reference_manual/filters/map.rst.txt
- CC0 sources for Godot (Poly Haven / ambientCG CC0, commercial use): https://godotlearning.com/blog/free-godot-assets-cc0
- Stylized/hand-painted texture layers, value ranges, roughness separation: https://docs.mint.gg/guides/stylized-hand-painted-3d-textures-and-pbr-material-workflow-guide
- Texel-density targets by asset tier (painted/mobile calibration): https://github.com/roble3/cc-blender-skill/blob/HEAD/knowledge/06-uv-texturing/00-overview.md

- Valheim low-res textures + modern lighting/post: https://www.valheim.com/faq/
- Eastward layered pixel assets, hand-painted bump, light wrap: https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures
- HD-2D definition (pixel sprites, 3D env, dynamic light/DOF): https://en.wikipedia.org/wiki/HD-2D
- Alabaster Dawn pixel art + subtle 3D perspective: https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Prodeus sprites + 3D env, modern shading: https://www.nme.com/features/prodeus-is-a-hyper-violent-fps-heavily-inspired-by-doom-3163762
- A Short Hike flat shading, soft outlines, low-res readability: https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/
- Texture sampling Nearest/mipmaps: https://dshinteractive.com/en/tutorials/texture-sampling
- Godot 3D pixel art: camera snapping, posterize/palette post: https://pixelpawproductions.com/devlog/3d-pixel-art-godot/
- Godot resolution scaling (FSR Forward+-only): https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html
- Godot StandardMaterial3D alpha scissor: https://docs.godotengine.org/en/4.2/tutorials/3d/standard_material_3d.html
- Godot toon shader band quantisation: https://zyreaninteractive.com/devlog/godot-4-toon-shader
- PS1 vertex snapping/affine in Godot (rejected route): https://mlh.forem.wtf/tommy91dev/how-to-get-the-ps1-look-in-godot-4-vertex-snapping-and-affine-warping-41cb
- Godot renderers (Mobile/Compatibility fog/glow limits): https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html
