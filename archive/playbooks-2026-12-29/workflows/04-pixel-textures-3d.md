# 04 — Pixel-Art Style for 3D + Pixel Textures (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 04 — pixel style/textures, texel density, environment↔cast cohesion. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D28 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. **No hard RAM cap (D27):** ~512 MiB resident-sprite / ~1.5–2 GB game are guides, 12 GB class first, leave headroom, over = WARN debt. **D28 checked:** texture/palette rules restate no gating rule; region access stays open soft gating (06/21). State/look verdicts: `studio/CURRENT.md`.

> Summary: Purpose; Tools; Core principles; Numbers: density, size, palette; Step-by-step; Sampling decision: Nearest vs Nearest-with-mipmaps; Palette & painting rules (quick reference); Checklists; Pitfalls; Eclipsia notes; Pixel-art style for 3D — deep dive (2026-12-27); Pixel design for bigger HD-2D characters (2026-12-28); Making the 3D environment fit the detailed 2D cast (2026-12-28); 2D sprite lighting maps — anti-flat production (2026-12-28); Sources.

## Purpose

A repeatable workflow for making **pixel-style textures for 3D props/environment** in **Eclipsia** — HD-2D dark-fantasy action RPG (detailed 2D cast in a 3D isometric town, PB-D1), Briarford village, Godot/Blazium GLB, mobile. It covers palette/ramps, texel density, procedural generation (Blender nodes + Python/Pillow), hand-painting (Blender texture paint); Material Maker/Krita NOT INSTALLED locally, licence-checked CC0 recolouring, and the sampling settings that keep texels crisp (**Closest** in Blender, **Nearest** in engine) without shimmering.

Companion file: `03-prop-modeling.md` (prop/environment modeling, modular kit, budgets). Texture resolution is meaningless without the model's UVs and texel density — the two files share one locked standard.

**Starting point:** existing well + stairs candidate assets with procedural **256 px** pixel textures, Closest interpolation (Sculta NOT INSTALLED — historical origin only, never a route); Installed route: Blender + Python/Pillow + ImageMagick + Unfaker (Material Maker/Krita NOT INSTALLED); free CC0 textures allowed if licence-checked and recoloured. This workflow standardises around that starting point instead of replacing it.

> **Working locks (updated 2026-12-28):** **128 px/m town + Nearest-with-mipmaps** (64 px/m superseded); lossless atlases/hero/character/UI/alpha, ASTC only large tiling via engine import (astcenc NOT installed); camera **ortho ~9 m** (ortho 12 m superseded), pitch −35.264°/yaw 45°. Elyra/NPC sprite **256×384** (128×160 superseded), 8 directions guaranteed / 16 stretch. Track B fake-pixel cleanup = **Unfaker only; Pixel Snapper banned — do not use.**
>
> Numbers are labelled **Sourced** (from guides/docs in *Sources*) or **Eclipsia starting proposal** (validate in-engine at gameplay zoom, on device, then lock).

---

## Tools

| Tool | Role | Key settings |
|---|---|---|
| Blender nodes + Python/Pillow | Procedural tileable materials (stone, wood, roof, plaster, ground), baked/exported PNG maps. Material Maker NOT INSTALLED — historical mention only. | Export at final pixel size (256 px standard); pixelize/quantize + palette ramps, not photographic detail. |
| Blender texture paint + Pillow scripts | Hand-painting/cleaning, palette management, palettize, tiling checks. Krita NOT INSTALLED — historical mention only. | Anti-aliasing off, hard edges; scale only by integer multiples with Nearest Neighbour. |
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
- Low-poly course: PS1-era textures **64–128 texels** across; worked example at **128 texels/m** ("blocky but clear"); palette of **~32 colours** for a whole game; material **ramps of 3–5 steps**, hue-shifted (shadows toward red/purple/plum, highlights toward yellow); 128×128 RGBA8 = 64 KB (85 KB with mipmaps).
- Mobile/lightweight painted density 64–128 px/m; standard props 256–512 px/m (painted look — not the pixel target, listed so the difference is explicit).
- UV margins: 1–2 texels can suffice with Nearest and no mipmaps; mip levels blend 2^k × 2^k blocks, so islands closer than that bleed at distance — margin + painting colour beyond island edges (dilation) prevents wrong-colour bleed. 4–8 px padding is a common rule at 2048 px painted textures.

### Eclipsia density — LOCKED 128 px/m town (BOUNDARIES; test below is historical)

Existing textures are 256 px. What they cover depends on density:

| Locked density | 256 px texture covers | 128 px covers | Feel (to verify at gameplay zoom) |
|---:|---:|---:|---|
| 32 px/m | 8 m | 4 m | Very chunky retro; stone course ≈ few texels. |
| 64 px/m [superseded] | 4 m | 2 m | Historical candidate; maths in older drafts at this density are superseded — do not author to it. |
| **128 px/m town LOCKED** | **2 m** | **1 m** | Locked density (BOUNDARIES texel row; EF1 band §Density). All cluster/course maths in 54 §7 is at this density. |

**Historical decision test (superseded by the 128 px/m lock):** the
32/64/128 comparison is no longer an open pick — author at 128 px/m
town and judge captures against EF1–EF9. Reopening density is a
coordinator/BOUNDARIES change, not a per-asset test. Hero props do
**not** get higher density — they get stronger silhouette/value contrast.

**Texture size by use (proposal, at locked density):**

| Use | Size | Notes |
|---|---|---|
| Unique hero prop (well, shrine, gate) | 256×256 | Or atlas cell of equivalent texel area. |
| Standard prop / clutter | Atlas cell (64–128 px worth) | Shared 256×256 prop atlas. |
| Modular kit trim sheet | 256×256 (or 256×128 strips) | Horizontal strips: stone, plaster, timber, roof edge, trim. |
| Tiling wall/ground material | 256×256 tileable | Repeat by world size at locked density (256 px tile = 2 m at 128 px/m town). |
| Palette texture (flat-colour props) | 16×16–64×64 swatches | Faces' UVs collapsed onto swatches; whole kit can share one. |
| Emissive (window, lamp, crystal) | Same size as albedo cell | Separate small emissive atlas; keep accents rare/saturated. |

Memory is tiny at these sizes (256×256 RGBA8 = 256 KB, ~341 KB with mipmaps, before compression) — spend the savings on more variants, not bigger textures. Resident totals are judged against the D27 guides (~512 MiB sprite / ~1.5–2 GB game, no hard RAM cap; over = WARN debt), never as a hard texture-memory gate.

**Palette (proposal):** ~32 colours total for Briarford, organised as ramps. Each material gets 3–5 steps (shadow → base → light → highlight), hue-shifted, e.g.:

- Stone (cool grey → warm highlight), plaster (warm off-white ramp), timber/wood (dark red-brown → yellow-brown), roof (dark desaturated red/brown or slate), ground/grass (muted green ramp), dirt/path, metal (dark grey → pale edge), cloth/banner (purple-black + red accent family), crystal/corruption accents (saturated, reserved for story signals), skin/cloth for characters later (same ramp method).
- Keep 1–2 saturated accents in the palette *before* locking (banner red, crystal glow) or palette-locking will turn them brown/grey — a documented failure mode.
- Avoid pure black/white in albedo; leave headroom for engine light/shadow. Dark fantasy ≠ crushed blacks: night readability comes from value separation + warm light accents.

---

## Step-by-step

### A. Set up the style standard (once)

1. Extract palette from approved reference (existing well/stairs + Briarford concept): sample, reduce to ~32 colours, organise into named ramps. Save as a palette PNG swatch sheet + palette JSON; version it (`briarford_palette_v1`).
2. Texel density is LOCKED at 128 px/m town (above/BOUNDARIES) —
   do not re-run a density pick per asset; record conformance.
3. Sampling is locked **Nearest-with-mipmaps** (working locks above);
   compression per class (lossless atlases/hero/UI/alpha, ASTC only
   large tiling). Record both in the kit README.
4. Build a test strip scene: well, stairs, wall segment, house corner, ground tile, character-height reference — every new texture is judged there first.

### B. Procedural route — Blender nodes + Python/Pillow (tileable materials; Material Maker NOT INSTALLED)

Best for: stone wall, plaster, roof shingles, wood planks, ground, path — surfaces that tile or fill trim strips.

1. Start from a parameterised Pillow/Blender-node generator (bricks/wood/etc.) rather than blank; keep the generator script + seed as source.
2. Build the pattern at large scale logic (courses/planks/shingles sized in *world metres*: e.g. stone course height = texels ÷ density — at locked 128 px/m a 0.25 m course = 32 texels), then **pixelize/quantize down to final size** so texels are deliberate squares, not downscaled mush.
3. Colour only from palette ramps: map pattern value bands to ramp steps (colorize/gradient-map style), hue-shifted shadows/highlights. No continuous photographic gradients in final albedo.
4. Add breakup sparingly: 1-texel cracks, edge chips, moss/dirt patches in crevices — clustered shapes, not per-texel random noise (noise shimmers under Nearest + camera movement).
5. Make tileable; test 2×2 / 3×3 tiling for seams and obvious repetition. Vary with a second variant + vertex tint in-engine rather than one huge texture.
6. Export albedo PNG at final size (256). Export normal/roughness/ORM **only** if a recorded decision says this surface needs them — default pixel look is albedo-only (+ emissive where relevant); strip unused maps so they don't embed in GLBs.
7. Save the generator script + seed as source alongside the PNG; name `tex_briarford_stone_wall_256.png` etc.

### C. Hand-painted route — Blender texture paint + Pillow (unique props, atlas cells, cleanup; Krita NOT INSTALLED)

Best for: well/shrine details, signs, banners, atlas cells, fixing procedural output.

1. Canvas at final pixel size (e.g. 256×256 atlas, or the cell size). Pixel grid on; zoom with Nearest Neighbour display scaling so pixels stay square.
2. Brush: pixel-art preset (hard, 1–2 px), anti-aliasing **off** everywhere (brush, fill, selection, shapes); fill threshold tight, feather 0. Soft brushes/AA create off-palette edge colours.
3. Paint in value order: base ramp mid-tone fill → shadow shapes → light shapes → 1-texel edge highlights → details (nails, cracks, moss). Think in clusters of texels; single stray texels read as noise at distance.
4. Palette discipline: pick only from the saved palette; use a Pillow palette-quantize script (maps colours to nearest palette colour, optional dithering) to force stray colours back — then hand-clean dither if it looks noisy. Dithering is a deliberate texture (e.g. dirt transition), not a default.
5. Tiling check: offset/wrap preview (or duplicate 2×2 on a scratch layer) and fix seams by painting across the wrap.
6. Atlas work: respect cell margins (proposal ≥4 px at 256) and **dilate** edge colours outward into the margin so mip bleeding pulls the right colour.
7. Export PNG, no scaling; if a preview upscale is needed, integer multiple (2×/4×) with Nearest Neighbour only. Keep layered source + export script.

### D. Blender texture paint (across seams, on-model fixes)

1. Image Texture node: texture + **Interpolation: Closest** → Base Color. Roughness ~0.8–1.0, metallic 0 (except metal).
2. Brush radius 1–2 px, strength 1, falloff constant (hard edge). Paint exact texels in the 2D image editor; paint on the 3D model to fix seam continuity.
3. **Save the image itself** (Image > Save) — saving the `.blend` alone does not write painted images unless packed. Classic lost-evening pitfall.
4. Alternatively edit the PNG with Pillow/ImageMagick and reload in Blender to preview on-model.

### E. CC0 recolour route (licence-checked)

1. Choose source (Poly Haven / ambientCG publish CC0 assets; commercial use allowed, credit not required per their licence pages). **Verify the individual asset's licence on its page at download time** — "free" sites mix licences, and site logos/renders/text are not necessarily CC0.
2. Record in the asset log: asset name, source URL, licence, date checked, modifications. No log entry = not shippable.
3. Transform to Eclipsia style — never ship raw photo texture: crop/resize to tile, reduce to final pixel size, palettize to Briarford ramps (Pillow quantize script), repaint details, check tiling. The result must match texel density + palette of procedural/hand-painted pieces.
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

**Eclipsia lock (working locks above): Nearest-with-mipmaps + mipmaps generated on import** for all pixel materials, because isometric scenes contain a range of distances (near foreground vs far street end) and plain Nearest shimmers/grain on ground/walls when the camera moves. Plain Nearest is a historical comparison control in the test strip only, never a per-prop choice — mixing filters per prop breaks texel consistency. Reopening the lock is a BOUNDARIES/coordinator change; verify the equivalent setting name/behaviour in Blazium.

Related import decisions:

- **Mipmaps:** generate for 3D textures (distance shimmer control). Atlas margins/dilation (above) are what make mipmaps safe for pixel atlases.
- **Compression (per class, locked above):** lossless for atlases/hero/character/UI/alpha; ASTC only for large tiling via engine import (astcenc NOT installed). VRAM block artifacts can shift palette colours and dirty flat texel areas, so no per-asset compression choice — a class change is recorded with side-by-side colour-shift evidence.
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

- [ ] Final size power-of-two; texel density = locked standard; world coverage recorded (256 px = 2 m at locked 128 px/m town)
- [ ] Palette-locked (~32-colour Briarford palette, ramp steps only); colour count checked
- [ ] Value read passes at 25% shrink and at gameplay zoom on phone resolution
- [ ] Tiling tested 2×2/3×3 (if tileable); atlas margins ≥4 px + dilation (if atlas)
- [ ] Closest in Blender preview; PNG export (no JPEG); source saved (generator script/seed / .blend image saved; Krita NOT INSTALLED, no .kra route)
- [ ] No unused normal/ORM maps; emissive only where intended
- [ ] CC0 log entry complete (if CC0-derived) with licence + date + modifications
- [ ] In-engine: sampling = locked standard, wrap correct, day + night + moving-camera shimmer check
- [ ] Side-by-side with well/stairs reference: texel size, palette, value family match
- [ ] Maker conformance evidenced; Neonyne look verdict for identity/hero (no art-QC gate)

### Style-standard lock checklist (once)

- [ ] Locked 128 px/m town density conformance recorded (32/64 historical only)
- [ ] Palette v1 saved (palette JSON + swatch PNG), accents included
- [ ] Locked Nearest-with-mipmaps sampling + compression per class recorded
- [ ] Test strip scene built; well/stairs conform to the locked standard (or updated to it)

---

## Pitfalls

- **One Linear step ruins crispness.** Blender Closest but engine Linear (or bilinear scale, or JPEG export) = blurry texels. Audit the whole chain.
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

- **Briarford palette identity (proposal):** cool stone + warm plaster/timber + dark roofs, muted greens, #14101C+red-cross banner accents, warm window/lamp emissive at night. Corruption/crystal colours stay saturated and rare — story signal, not decoration. Later regions get new ramp families under the same method/density.
- **Well + stairs are the texture reference** (256 px procedural, Closest). Every new material is approved next to them; if the locked density/palette changes, update them too — no legacy exceptions.
- **Day/night is a texture test, not just lighting:** check albedo value separation under both; emissive windows/lamps carry night readability; avoid albedo so dark that night turns Briarford into silhouettes, or so bright that day washes out.
- **Mobile:** tiny textures are a performance gift — keep them tiny, share atlases/materials, instance repeats (file 03). Spend budget on variants and dressing, not resolution; device proof on the 12 GB class first (D27 guides/WARN debt, not hard caps).
- **Blazium verification:** Godot docs (BaseMaterial3D filter modes, glTF import) are the reference; confirm equivalent names/defaults in the installed Blazium build and record differences in the kit README.
- **Status honesty:** label textures `blockout / candidate / production` only (58 §11A.1); `production` = palette + density + in-engine day/night maker conformance + technical validation, placeable — not Neonyne-look-approved; Neonyne's look verdict is separate and can reopen (PB-D14, no independent art-QC gate).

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
| Pseudoregalia / Corn Kidz 64 | Proof chunky geometry charms | PS1/N64 smear, vertex wobble, posterised animation — fights crisp locked 128 px/m town + fast combat |
| A Short Hike [Sourced] | Flat cohesive shading, soft selective outlines, no AA | Full-screen low-res pixelation — Eclipsia pixelates via textures; a second pass double-pixelates and shimmers |

### Style pillars

1. **Geometry first, texture second.** Exaggerated proportions, chamfered
   edges, thick roofs/branches/shards, clear negative space. Texture features
   span **2–4 texels** [Proposal]; isolated 1-texel noise/thin lines/photographic
   detail = moiré at iso zoom. Detail invisible at phone size is cut (30 §8B).
2. **One town texel density** — props/terrain/kit at locked 128 px/m
   town (cast authored finer, EF1 ratio); exceptions documented, never per-agent taste. Hero assets get
   stronger silhouette/value, not denser texels.
3. **Limited palette, strong values** (30 owns law): 3–5-step hue-shifted
   ramps, muted ground, saturation reserved for Elyra/crystal/corruption/
   interactable/danger. Shadows shift hue (plum/purple-black), never just to black; blue/navy allowed (PB-D4), shadow family stays plum/purple-black by palette choice.
   Colour law holds: white crystal/sanctuary only, purple corruption + Elyra
   scarf/lining, red danger/gems, #14101C+red-cross heraldry; no corruption in Briarford plaza.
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
7. **Animation/VFX coherence** (05/15 own craft): smooth 2D rig/frame motion for the cast (05 §16D/§16E),
   strong poses, no low-fps posterisation; VFX = hard-alpha pixel clusters,
   chunky dagger trails, flat telegraphs at texture scale. Smooth gradients/
   soft smoke/realistic particles read as a different game.

### Screen maths — texel vs render pixel [Sourced/derived]

Ortho size ~9 m (PB-D7) ⇒ render px/m = viewport_height / 9. A locked
128 px/m town texel is exactly 1 render pixel only at **1152 px render
height**; at 1080p it is ≈0.94 px; at 540p ≈0.47 px (minification
shimmer — mipmaps + cluster size, 54 §7, carry the read).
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
- **Outlines:** inverted hull (`next_pass`, grow) robust under `gl_compatibility` but
  doubles outlined draw/vertex cost, width varies — 3D hero props only, never the 2D cast (cast outline = selout, EF5).
  Depth-edge post = uniform 1 px, no geometry, but renderer/depth handling +
  foliage noise [Verify]. Texture-painted edge lines are the default.

### Per-surface rules

- **Characters:** 256×384 sprite cast authored finer than town (EF1 ratio 1.25–1.75:1); face/eyes painted for iso read, not portrait
  detail; Elyra in light-armour fighting outfit (less arm armour) +
  black cloth gloves with gold trim undamaged, robotic internals revealed
  through glove tears when damaged — damage read by silhouette/value/emissive
  cracks, not texture noise. Shards separate layer, white crystal (never
  purple), chunky facets, never solid weapon.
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

### Failure modes (pixel-3D style)

Mixed texel density; stretched UVs; 1-texel detail moiré; mip-bleed seams;
actors matching ground value; muddy brown/grey palette; plastic specular;
bloom/DOF hiding attacks; outlines on everything; VFX smoother than world;
retro wobble/blur mistaken for pixel art; double pixelation; posterize crawl.

### Gates PX1–PX6 — all NOT RUN
> Gate status 2026-12-28: NOT RUN until run; owner: 04 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

- **PX1** Density/screen A/B: native+snapping vs 768p SubViewport, phone-size
  moving capture, day/night — lock one presentation. PASS: one route locked in writing; texel size variance ≤1 px across capture; 0 unreadable telegraphs.
- **PX2** Shimmer walk: diagonal pan + street traversal, ground/roof/fence
  texel stability, mip-bias/anisotropy verdict recorded. PASS: 0 crawling edges in 10 s pan at phone size; settings recorded.
- **PX3** Line-up: Elyra/NPC/enemy/house/tree/well at true scale, greyscale +
  colour + phone thumbnail — town texel size uniform, cast finer by the EF1 ratio, value separation. PASS: town authored 128 px/m (capture measurement variance ±10%); cast:env ratio 1.25–1.75:1; actor-vs-ground value Δ ≥0.15 (0–1) greyscale.
- **PX4** Lighting bands: toon vs custom quantised light(), shadow-band +
  night plaza capture, telegraph readability floor. PASS: RED telegraph edge contrast ≥3:1 vs ground in all captures; ≥0.45 s floor intact.
- **PX5** Alpha/foliage distance: scissor erosion at gameplay + far zoom,
  dilation/coverage fix proven. PASS: alpha coverage loss ≤10% gameplay→far zoom; 0 halo/fringe pixels at phone size.
- **PX6** Device: **gl_compatibility only** (single locked renderer, PB-D6 — no Mobile/Forward+ capture pair) on POCO-class phone, FPS/thermal with chosen scaling/MSAA — editor/Xvfb is not device proof. PASS: p95 frame ≤16.7 ms sustained (BOUNDARIES), 0 renderer flips in log.


## Pixel design for bigger HD-2D characters (2026-12-28)

Ownership: **04 owns pixel-character design execution** (canvas/grid, cluster,
outline, palette-ramp application, sprite-vs-environment texel match).
01 owns HD-2D presentation in the 3D scene (§11), 05 §16D the 2D rig,
30 palette/colour law + concept process, 31 cast identity, 54 paint craft,
24 lighting. Neonyne direction 2026-12-28: HD-2D style liked, **but with
better and bigger 2D characters**; MC is 2D, crystals are 2D, start with
**8 directions** (more can be added later), 3D MC model work stopped.
This supersedes the "reject sprite-in-3D" cell in the reference table
above for characters; heavy DOF/tilt-shift rejection stands (telegraphs).
Labels: [Sourced] / [Proposal] / [Verify in Blazium/device]. No canon or
style lock is changed by this section — sizes below are proposals for the
in-engine A/B and Neonyne look verdict.

### What "bigger and better" means — two separate axes

1. **Bigger on screen** is a camera/scale decision, not a canvas decision.
   At ortho 12 m [superseded → ortho ~9 m] a 1.7 m Elyra is ~14% of screen height (Octopath-like
   ~15–20% [Sourced/prototype measure]); the 2D-rig prototype at ortho
   3.7 m (~50%) is a close-up, not gameplay. [Proposal] target Elyra
   **18–22% of screen height** via ortho **8.5–9.5 m** A/B, checking
   combat/telegraph visibility and town readability at each step — do
   not just scale the sprite up in a 12 m world (doors, stalls, shrine
   and collision all lie about her height).
2. **Better** is canvas + craft: more art pixels per character, spent on
   silhouette, hair/cloak masses, face read and material separation —
   not on noise. Every doubling of canvas is ~4× the pixels to decide
   and animate [Sourced]; 128-class hero sprites cost roughly 4× the
   hand-animation of 64-class [Sourced]. Bigger canvas without cluster
   discipline reads empty/soft, not better.

### Canvas and grid [Proposal, A/B then lock]

Cast and environment grids differ deliberately (EF1): town texel =
1/128 m; a 1.7 m figure at town density would be ≈218 px, while the
256×384 cast cell draws the body ≈300–364 px (121 §1 owner band; ratio 1.25–1.75:1).
Authoring far above
that (e.g. the 877×1446 concept-led 2D MC, ~6× oversampled) is a look
target only; downscale-quantize-handfix to the locked grid, never ship
the oversampled image as the sprite.

| Tier | Cell (px) | Body height | Use |
|---|---:|---:|---|
| Elyra / named hero | 256×384 LOCKED | drawn height per 31 | 8-dir guaranteed / 16 stretch, rig + frame accents |
| Named NPC / enemy | 256×384 LOCKED (same canvas family) | drawn height per 31/61 | 8-dir guaranteed / 16 stretch |
| Background NPC | 256×384 canvas, drawn smaller inside it | per 31 | 8-dir; fewer states, baked atlas |
| Child | 256×384 canvas, child proportions drawn inside it | per 31 | proper child proportions, never shrunk adult |
| Small enemy | 192×288 (121 §8) | drawn height per 61 | 8-dir, fewer states |
| Boss / large enemy | 384×512, huge 512×640 exception (121 §8) | drawn height per 61/18 | silhouette-led |
| Dialogue bust | separate 2D portrait | — | 2D portrait system (67), not gameplay grid |

- Head share [Proposal]: Elyra 4.3–5.0 heads (31 §7.12 owner band; authored head ≈60–85 px in the 256×384 cell at 300–364 px body) — concept proportions compressed for face/hair read;
  dialogue bust carries true concept proportions. Judge at phone size,
  greyscale + colour, in motion — not zoomed in the editor.
- Pivot/baseline: feet-centre, same cell + baseline every direction and
  clip so swaps never jump [Sourced]; cloak/scarf overhang lives
  inside the cell padding; Dual daggers are a separate combat-only 2D layer
  (idle hidden, 0 floating crystals, D24/D26), never baked into the body.

### Design craft rules

- **Order:** spec (cell, view, palette, light) → silhouette in one flat
  colour → value masses → flat material colours → shade → outline/AA →
  detail last [Sourced]. If the black silhouette does not read as Elyra
  (bob, halo, scarf, cloak triangle) at gameplay size, no
  shading saves it.
- **Clusters, not confetti:** meaningful shapes of one ramp step;
  detail features 2–4 art px; isolated 1-px noise = shimmer/moiré in
  motion [Sourced]. A colour that cannot own a ~4-px cluster does not
  earn a palette slot [Sourced].
- **Palette:** shared cast palette under 30's colour law (white crystal/
  sanctuary, purple scarf/lining + corruption, red eyes/gems/danger,
  #14101C+red-cross heraldry); per-character 24–40 colours incl. outline for Track B / true
  pixel-grid work only [Proposal, scaled from sourced 16@64²
  guidance] — detailed Track A cast uses 120's soft lock / colour
  band, never this hard count; 3–5-step hue-shifted ramps per
  material, saturation peaking mid-ramp, shadows toward violet/plum,
  highlights toward warm key light; step lightness perceptually, not
  by HSB brightness [Sourced]. Elyra ramps: hair (lavender-grey shadow →
  white highlight, broken band), skin, void-black cloak (lifted blacks,
  violet shadow bands), deep-violet scarf/lining, bone ceramic, gold,
  red gem/eyes, white crystal, blue segmented spine core on the back (no chest core)
  (blue/navy allowed, PB-D4).
- **Outline:** one rule for the whole cast — [Proposal] **selout**
  (coloured outline, darkest ramp step of the neighbouring material,
  2–3 authored px per EF5, material-darkened);
  full black outline flattens dark-fantasy values and fights the 3D
  town; lineless risks merging with ground value. Pick in the A/B,
  then never mix rules per character [Sourced: one outline rule].
- **AA + dithering:** hand AA interior curves only, max 1 px, never
  against transparent edge (alpha-scissor + mip erosion, §Sampling);
  controlled soft edge on the detailed (Track A) body per 120 §8 /
  121 (semi-transparent share ≤3% PASS, alpha-scissor in engine;
  binary alpha is Track B only), glow/aura on a separate blended layer.
  Dithering sparse and deliberate (cloak/scarf large gradients) or
  none; checker dither on moving cloth crawls [Sourced].
- **Light:** one baked light direction for all cast (top, slightly
  camera-side), value-first; engine adds tint/shadow/contact grounding
  (01 §11). Normal/specular sprite maps are a spike only — HD-2D
  references used them [Sourced], but cost/look in Blazium is unproven
  and old normal/emissive sheets were a residency problem; emissive
  accents (eyes, gems, crystal) as a small separate layer first.
- **Failure tells:** pillow shading, banding (parallel ramp stripes
  following outline), jaggies/double pixels on diagonals, uniform
  detail density, gradient mush, off-palette AA colours, face detail
  that only reads zoomed [Sourced]. AI/concept-derived sprites must be
  downscaled, palette-quantized and hand-fixed cluster by cluster —
  raw generation is never the shipped sprite.

### Directions and animation economy

- **8 directions first** (Neonyne): S/SE/E/NE/N authored; SW/W/NW by
  mirror only where asymmetry allows — Elyra's scarf tail, star clip
  and halo break flip under mirroring, so hero mirroring is a Neonyne
  look verdict, else author all 8. NPCs mirror freely. 16-dir later
  reuses the same grid/palette/rig; direction count is art cost, not
  a new style.
- Rig (05 §16D) carries locomotion/secondary motion (cloak, scarf,
  hair); frame accents for attacks/ultimates where poses must snap.
  Frame economy [Sourced ranges]: idle 4–6, walk 8, run 8, dash 4–6,
  attack 4–8 at 8–15 fps feel; fewer well-timed keys beat many weak
  in-betweens. Onion-skin/tags via Pillow preview scripts (LibreSprite NOT INSTALLED locally), palette-indexed files, atlas via `~/workspace/tools/bin/godot_universal_spritepacker`
  pipeline (22) — lossless, Nearest, alpha-scissor in engine.
- Turn read: sector hysteresis + lean/cloak lag hide direction pops
  (05 §16D); held crossfades ghost — rejected.

### Gates PX7–PX11 — all NOT RUN
> Gate status 2026-12-28: NOT RUN until run; owner: 04 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

- **PX7** Size proof at LOCKED ortho ~9 m in Briarford plaza + combat pocket, phone-size capture, RED telegraph/town read — screen-height % recorded, user verdict. PASS: Elyra 256×384 cell at ortho ~9 m; screen-height % recorded; Neonyne verdict recorded.
- **PX8** Line-up: Elyra/Nia/Maren/Alba/enemy/boss cells at true scale
  vs house/well/tree — one grid, value separation, greyscale pass. PASS: all cast 8-dir (bg NPCs included); feet pivot variance ≤2 px; value Δ ≥0.15.
- **PX9** Direction turn: 8-dir walk loop in-engine, mirror-asymmetry
  verdict, sector-pop check. PASS: 8/8 directions, 0 sector pops in 360° turn, asymmetry log signed.
- **PX10** Palette/cluster audit: colour count per sprite, off-palette
  scan, 1-px noise count, alpha binary check — scripted, repeatable. PASS: blue/navy allowed (PB-D4), 0 off-palette > tolerance, Track A
  semi-transparent share ≤3% (121/120; binary alpha Track B only).
- **PX11** Device: POCO capture/FPS/thermal with cast + town at locked
  size, gl_compatibility only; editor/Xvfb is not device proof. PASS: p95 ≤16.7 ms, PSS within 29 tier ceiling.


## Making the 3D environment fit the detailed 2D cast (2026-12-28)

Ownership: **04 owns environment↔cast cohesion numbers** (density ratio,
detail/value/saturation hierarchy, edge language, A/B gates below).
01 §11 owns engine presentation, 24 lighting rig/placement, 30 palette
law/style lock, 54 paint craft, 06 town layout, 31 cast identity.
Neonyne direction 2026-12-28: iso kept, detailed art liked, gameplay
Elyra **256×384 cell**, detailed v3 for portrait, crystals 2D, and
"she looks very flat" in Briarford. This supersedes the 128×160 [superseded → 256×384] hero
cell proposal above for Elyra gameplay (NPC tiers remain proposals);
no style lock is claimed — every number is [Proposal] until the A/B
gates pass in the real Blazium renderer + Neonyne look verdict.

### Diagnosis — why she looks flat/pasted

HD-2D's own makers name this exact failure: 2D characters "resemble
flat sheets of paper" against 3D backgrounds, solved by lighting/
shadow integration, not by resolution alone [Sourced]. Briarford
proof capture shows all five causes at once: (1) unshaded sprite in a
lit town (uniform tint, no shadow received), (2) weak/absent contact
grounding, (3) environment grain much coarser than her detail,
(4) flat pale plaza disc + saturated flat green + smooth low-poly
trees competing in value/saturation while carrying no detail,
(5) scale drift (Elyra oversized vs NPCs/doors in the 3.05 m proof).
Fix order is cheapest-first (30 §9.4): light/grade → palette/value →
density/detail → geometry deformation. Remodelling first is the
expensive anti-pattern.

### The recipe (adopt / adapt / reject)

**Adopt [Sourced]:** deform the environment toward the sprite before
adding realistic effects (Triangle Strategy "accurate HD-2D": deformed
image first, realistic effects built up after; photoreal downscaled =
lowered image quality). Pixel/painted textures on 3D forms + gradient
tint to break repetition + world-space UV so pixels never rotate on
rotated objects (Octopath). Houses/props scaled to the character,
tiered maps with raised backs, narrow/ortho framing. Sprite as a
physical object: receives light/shadow, casts a real shadow, effect
point lights throw character shadows (Octopath). Density layer —
dust/leaves/embers, torch flicker, cloud-shadow drift — so sprites
don't look "placed and just left there" (DQ miniature-garden).
Per-map tuning presets are the real HD-2D cost; budget for them.

**Adapt:** Elyra is already hand-shaded in detail, so full
normal/specular relighting risks double-shading/mud. Use clamped
lighting: wrap diffuse + emissive/readability floor (Live A Live
emissive-to-lit ratio, per-map sprite brightness, blob shadows where
no directional light) + normal/mask response at reduced depth.
DOF/tilt-shift → far-background whisper only, never inside combat
radius or on actors/telegraphs (Live A Live weakened DOF for
traversal; DQIII blur was cut after "far too intense" feedback).
Fog → light aerial-perspective cue, colour-matched per map; watch
saturation loss (DQ lesson), compensate palette instead of adding fog.

**Reject:** strong tilt-shift band/heavy vignette/chromatic
aberration in gameplay, photoreal town textures, unlit sprite + lit
town, realistic water/reflections competing with Elyra, any post
that blurs/desaturates telegraphs, crystals or Elyra.

### Density + detail hierarchy [Proposal gates EF1–EF2]

Sprite density = visible body px ÷ world height H. Detailed cell
256×384, visible body ≈300–364 px (121 §1) depending pose/halo/cloak. At
H=1.7–1.8 m that is ≈167–214 px/m authored. Against locked 128 px/m
town that is a **1.3–1.7× ratio** — inside the EF1 band below; one
town texel is ≈0.94 screen px at 1080p/ortho 9, so town edges must
stay low-frequency or they compete with her selout. Exact 1:1
equality is wrong (cast stays highest detail); the target band:

- **EF1 density:** ordinary town architecture/ground authored at the locked **128 px/m** (±12.5% is capture-measurement tolerance only, never an authoring band); large/distant surfaces ≥96 px/m in the same frame as a documented exception; hero
  doors/shrine/interactables stay at locked 128 px/m (stronger
  silhouette/value, not denser texels — §Numbers). Cast:env authored-density
  ratio **1.25–1.75:1, hard cap 2:1**. No adjacent gameplay surfaces
  differ >1.5× without a focal reason. Changing ortho size does not
  fix the ratio — it magnifies/hides both sides together.
- The old 64 px/m branch (H≥2.34 m dollhouse rescale, or simplifying
  Elyra to ≈90–128 px/m clusters) is superseded by the 128 lock —
  do not reopen it per asset.
- **EF2 detail:** Elyra edge density 1.5–2.5× immediate background,
  2–3× average town; interactables/enemies 1.2–1.8× town. Median
  meaningful cluster: Elyra secondary forms 3–8 screen px, town
  4–12 screen px (ratio 0.7–1.4). Clusters <2 screen px carry no
  identity (sparkle/eyes only). ≥60–70% of a façade/ground area is
  quiet low-frequency surface; 3–5 focal detail clusters per façade,
  never uniform detail. Ground in the play lane quieter than borders.

### Medium match — painted town for a detailed heroine [Proposal]

Detailed 256×384 Elyra is painterly illustration, not chunky pixel
art (Asano: higher resolution + realistic proportions stop reading
as pixel art and become illustration — choose deliberately). Two
coherent routes, never mixed by accident:

- **A. Hand-painted town (recommended):** 128 px/m, low-frequency
  painted textures, 3 value bands per ordinary material (4th only
  focal), brush/cluster marks ≈6–15 cm vs Elyra costume clusters
  ≈3–8 cm — larger and quieter, same medium. Stroke direction
  follows form; painted AO tinted, never grey-black; no photographic
  noise, no 1-texel speckle, no high-frequency normal detail. Paint
  craft in 54; density numbers here.
- **B. Literal pixel town:** only if Elyra's clusters/alpha/selout
  are visibly pixel-grid based, shared 3–5-step ramps cast+town,
  town at locked 128 px/m. Soft detailed heroine + hard pixel town
  will not unify by palette alone at any density.
- DQIII counter-example proves a non-pixel 3D background can fit —
  but only when palette/saturation/effects are re-stylised to the
  cast, not left neutral. Star Ocean R lesson: sharp sprites over
  realistic 3D "stood out too much" until shading/lighting/shadows
  falling *on* characters balanced them.

### Value, saturation, edge, scale [Proposal gates EF3–EF6]

Elyra occupies both value extremes (white hair/crystals, black
cloak), so the town behind her needs a controlled **mid-value band**,
not simply "darker background".

- **EF3 value:** ordinary town 5th–95th percentile L* ≈25–70; <2%
  of town pixels below L* 15 or above L* 85 (extremes reserved for
  cast/enemies/interactables/emissives). Cloak (L*≈12–28) sits
  against local L*≈38–60; hair/crystals (L*≈80–95) against ≤65.
  ≥70% of her perimeter ΔL*≥15 vs adjacent background, median ≥18,
  head/torso/weapon ≥20 where practical. Greyscale: Elyra first or
  second read after active threat.
- **EF4 saturation:** town median 15–35%, 90th percentile ≤55%;
  large surfaces ≥15 points below Elyra's focal accents. Her
  red/purple/crystal accents 55–85% on <15% of her area; reserved
  red/vivid purple <1–2% of town frame (canon colour law, 30).
  Same hue-shift direction cast+town: shadows cool, highlights warm.
- **EF5 edge:** Elyra selout 2–3 authored px (≈1.4–2.0 screen px at
  H=1.7/1080p), material-darkened, lit side lighter/rim, bottom
  darkest; pure black rare. Town: **no uniform black outline** —
  bevel + AO + material change + painted edge light, edge step
  ΔL*≈8–15, about half her outline step. Actors outlined, scenery
  not: that asymmetry is the separation system.
- **EF6 scale:** lock H first (1.7–1.8 m cleanest for detailed
  cast), derive town from H: door 1.15–1.35H high, 0.45–0.60H wide,
  ceiling 1.4–1.8H, step 0.08–0.12H, table 0.40–0.45H, barrel
  0.45–0.60H, fence 0.45–0.65H, lamp 1.4–1.8H. Halo clears door top
  by ≈0.15–0.35H visually. Never enlarge Elyra for density without
  rescaling town ratios. Shape language: town square masses/broad
  roof triangles/stable horizontals; Elyra cloak triangle + halo
  circle + dagger triangles in combat only (absent in idle); enemies broken diagonals. Echo motifs,
  don't duplicate her dagger/halo silhouette on every roof/fence.

### Grounding + shared light [Proposal gates EF7–EF8; mechanics 01/24]
> Gate status 2026-12-28: NOT RUN until run; owner: 04 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

- **EF7 grounding:** contact ellipse always (even with real shadow):
  width 1.1–1.4× foot span (≈0.55–0.75× body width if cloak hides
  feet), iso height 0.28–0.38× width, core ΔL* 18–30, halo ΔL* 8–14,
  no gap >1 screen px, shadow tinted to scene shadow hue. Plus
  alpha-scissor cast shadow agreeing in direction/length with
  building shadows. Same AO/contact language at building/prop bases,
  lower contrast than Elyra. Blob+real is the HD-2D indoor solution
  made permanent; grounding survives soft/long sun and telegraphs.
- **EF8 shared light:** painted key direction matches town sun
  within ≈15° screen terms; she receives zone tint/ambient (never
  full daylight in shade/night) with readability floor per the per-area preset table below
  (shader `light_floor` 0.18–0.45 by zone); normal/mask light response in 3–5
  bands, posterize the *light*, never her painted albedo. Rim from
  actual key/sky direction, weaker than crystal/eye accents.
  Implementation stack (01/24 own mechanics): QuadMesh + custom
  spatial shader (albedo+normal+mask atlas) for frame cast;
  SubViewport Skeleton2D hero/named only; shaded-flat alone = uniform
  tint, rejected as final; full billboard rejected for grounded
  characters (head depth/sorting), lean-back 10–15° A/B only;
  alpha-scissor casts, alpha-blend cannot; crystals are 12 separate `Sprite3D` sprites (PB-D2/70, never MultiMesh/merged),
  no per-crystal light; DOF/glow post off by default on mobile.
- **Per-map preset** (named, versioned): exposure, ambient colour,
  fog colour/density, glow threshold, shadow opacity, Elyra
  brightness/floor, zone tint. Briarford day/dusk, interior, cave,
  arena. Colour script per state records dominant/secondary/reserved
  hues, L* band, saturation ceiling, shadow/highlight hue, and how
  **both** white hair and black cloak separate.

### Briarford fix list (from proof capture, in order)

1. Light/grade: warm key + cool ambient, shadow opacity floor,
   Elyra clamped-lit + contact blob + cast shadow (EF7/EF8).
2. Ground: kill flat pale disc + saturated flat green — painted
   cobble/dirt/grass patches at 128 px/m, large quiet masses, worn
   path edges, AO at every base, value into EF3 band.
3. Trees/props: replace smooth low-poly blobs with clustered
   painted canopy masses, bevelled chunky props, oversized readable
   doors/signs (≈1.3H), tiered raised back street, low foreground
   framing. Density layer: dust/leaves, lamp pools, window glints.
4. Scale pass: Elyra H locked, NPCs same head-ratio family, doors/
   stalls/well checked as H ratios (EF6).
5. Only then geometry deformation of silhouettes that still break
   the language.

### A/B proof — gates EF1–EF9, all NOT RUN
> Gate status 2026-12-28: NOT RUN until run; owner: 04 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

Same real-renderer camera/pose/frame at pale plaza, dark wall/roof,
busy market, shaded street/interior (+dusk if lighting changes):
density **128 locked** vs 64/96 historical controls only (repainted
clusters, never upscaled 64; controls never authoring targets); Elyra detail original vs cluster-merged; outline none/1px
black/**2–3px selout**/3px black; grounding none/blob/blob+cast/
+shared light; palette current vs EF3/EF4 compressed; scale
H=1.7/2.0/2.2 with town rescaled (+ one wrong control). Score:
time-to-locate, 50%-scale + silhouette ID, "pasted on" vs "belongs
in town" 1–5, perimeter ΔL*, edge-density ratio, cluster median,
L*/saturation percentiles, motion shimmer/outline breakup/foot
contact. **EF9 pass:** located immediately in all backgrounds,
greyscale+silhouette pass, EF3/EF7 metrics met, blind preference
for cohesive variant without losing town identity, device FPS/
thermal on POCO X6 Pro 5G. Desktop/Xvfb is not device proof.

Sources for this section are appended at the end of Sources below.


## 2D sprite lighting maps — anti-flat production (2026-12-28)

Ownership: **04 owns sprite lighting-map authoring** (height/normal/spec/
emissive/rim/AO maps, channel packing, clamped response numbers, map
gates). 24 owns the lighting rig, light placement, shadow rig and the
lighting *look*; 15 owns glow/VFX emissive tiers and crystal effects;
52 owns renderer/perf budgets; 01 §11 owns scene presentation. This
section is the map+shader contract those files consume — it does not
re-decide rig, glow or budget numbers. Context: detailed Elyra
256×384 cell judged "very flat" in Briarford, painted town at
128 px/m (section above), iso ortho ≈9 m, crystals 2D. Labels:
[Sourced] / [Proposal] / [Verify in Blazium/device]. All gates NOT RUN.

### Why maps, and why clamped

HD-2D's makers name the failure directly: 2D characters "resemble flat
sheets of paper" against 3D backgrounds [Sourced]. Their fix from the
prototype on was normal + specular maps on the pixel art so shadows on
sprites change dynamically, sprites cast real shadows, and effect
point lights throw character shadows [Sourced]. Eastward hand-paints a
bump map per asset so lamps/sun know which edge juts forward
[Sourced] — proof the map is authored shape knowledge, not a filter
afterthought. Live A Live adds the clamp: a shared emissive-to-lit
ratio and per-map sprite brightness so sprites stay readable in dark
areas, blob shadows where there is no directional light [Sourced].

Elyra differs from Octopath chibi in one decisive way: her albedo is
already fully hand-shaded detailed illustration. Full-strength
relighting double-shades her (painted shadow × engine shadow = mud,
painted highlight + specular = blowout). So Eclipsia lighting maps are
**clamped response, not relighting** [Proposal]:

- Painted albedo carries form, identity and value design (EF3/EF4).
- Maps only modulate: zone tint, sun/lamp direction, cast-shadow
  reception, material glints, rim separation, emissive accents.
- Total light multiplier on albedo is clamped to a floor and ceiling
  per area preset (below); the light is posterised into 3–5 bands,
  her albedo never is (EF8).
- A/B must include a *de-lit albedo variant* (painted shading
  contrast reduced ~30–40%, highlights/shadows pulled toward mid) —
  if maps win only on de-lit albedo, that is an art-pipeline decision
  for Neonyne, not a silent repaint.

### Map set and channel packing [Proposal]

Three textures per hero cell, same cell/pivot/baseline as albedo,
alpha silhouette identical across all three:

| Map | Channels | Content | Filter / colour space |
|---|---|---|---|
| Albedo | RGBA | Painted sprite, controlled soft edge (120 §8/121), selout (EF5) | Locked sampling; `source_color` (sRGB) |
| Normal | RGB (A unused) | Tangent-space, OpenGL Y+ (Godot convention [Sourced]); neutral = (128,128,255) | `hint_normal`; linear data, never sRGB; import Compress>Normal Map detect/RGTC [Sourced] |
| Mask | R=specular, G=emissive, B=AO, A=rim | One packed data map; emissive colour = albedo × G (eyes/gems keep their painted hue) | Linear data, no `source_color`; lossless hero, ASTC only if A/B shows no channel bleed |

Packing rules:

- **Never pack data into normal-map alpha** if RGTC/ETC2 normal
  compression is used — only R/G survive, B is reconstructed
  [Sourced]. Mask is its own texture for exactly this reason.
- Specular is a *material* map, not a brightness copy: cloak/hair/
  skin near-zero, ceramic/gold/gem/crystal high (table below).
  Brightness-derived spec makes white hair shine like metal.
- Emissive G is sparse by design: eyes, gems, halo core, blue spine
  core (back only, no chest core), Dual-dagger facets, corruption veins. Scarf/lining/cloak stay matte
  non-emissive (15 §16.5). Emissive strength is a preset uniform,
  scaled by night factor (24 §8), never baked per area.
- AO B is painted occlusion (under hair/chin, cloak fold roots,
  boot/ground contact, scarf over chest), tinted by preset shadow
  colour in shader — grey-black AO reads as dirt on detailed art.
  AO modulates ambient/floor term mainly; `AO_LIGHT_AFFECT` low
  (0–0.3) so lamps still model her [Verify].
- Rim A marks *where rim may appear* (hair mass edge, shoulder,
  cloak hem, halo), not rim itself. Rim is computed from light
  direction (below), so it moves correctly at dusk/interior.
- Crystals (2D, separate layer): no normal map. Painted facets +
  emissive G + rim A + one shared material for the Dual daggers (paused 12-shard route: 70); spec
  sparkle from mask R only. Per-crystal lights/maps are banned
  (15/24); live form = 2 Dual dagger sprites sharing one atlas/material,
  idle hidden (D24/D26 — never MultiMesh/merged into the body sheet);
  the 12-separate-`Sprite3D` route is paused/spec-ready only (70).

Tiering by cast importance (memory is the constraint, below):

| Tier | Maps | Resolution vs albedo |
|---|---|---|
| Elyra / boss | Albedo + normal + mask | Full 256×384-class cell |
| Named NPC / enemy | Albedo + normal + mask | Normal full, mask half (128×192) — spec/AO are low-frequency; emissive eyes checked at half res |
| Townsfolk / background | Albedo + mask only, or albedo + zone tint | No normal; blob + cast shadow + tint carry grounding |
| Crystals / pickups | Albedo + mask | Small cell, shared material |

### Memory and fill maths [Sourced/derived]

256×384 = 98,304 px. RGBA8 = 384 KiB, ≈512 KiB with mipmaps
(+33% [Sourced]). Three maps ≈1.5 MiB per unique cell uncompressed.
That is fine for one Elyra pose and ruinous multiplied by
8 directions × walk frames × cast — the earlier normal/emissive
sheet residency problem. Rules:

- **Rig parts share maps.** Elyra's body/cloak/scarf/hair parts
  (05 §16D) each carry one map set reused across poses; frame-accent
  poses get maps only for the accent frames actually shipped.
- **Atlas by character**, albedo/normal/mask atlases with identical
  layout + ≥8 px gutter + dilation of edge colour *and* neutral
  normal into transparent texels, or mip bleed fringes her with
  neighbour normals at ortho 9.
- Normal map VRAM-compressed (RGTC/ASTC-normal [Verify in Blazium
  Mobile vs Compatibility]); mask lossless for hero (channel bleed
  in ASTC moves emissive into spec), compressed for NPC tiers after
  A/B. Albedo lossless (existing lock).
- Fill: 3 texture samples + `light()` per light per covered pixel
  [Sourced]. Trim quad to silhouette bounds (transparent quad area
  still costs fill), alpha-scissor (depth-write on, sorting sane,
  casts shadow), cap lights affecting cast per 24 §3.3. One shader
  with uniforms, no per-character `#define` variants (52 §8.2
  variant discipline).
- Phone proof is part of the gate, not an afterthought: POCO X6
  Pro 5G frame time with full cast + town, `gl_compatibility` only
  (52 §10 protocol owns thresholds).

### Authoring pipeline — free tools only

Order matters: **height first, normal derived, masks painted from
material ID.** Auto-generating normals from albedo brightness is the
known failure: white highlights become spikes, dark cloak folds
become pits, selout becomes a cliff [Sourced: brightness-guess
generators vs hand-authored shape]. Laigter is **NOT INSTALLED** (BOUNDARIES) — historical/research
mention only, never a route or control input. Godot docs mention it
for normal/specular/occlusion generation [Sourced]; Eclipsia route is
the studio Sobel/height script + hand correction, never an
uninstalled generator's output as shipped map.
SpriteIlluminator is paid — excluded by the free-tools rule.

Pipeline [Proposal]:

1. **Material ID pass** (Python/Pillow layer scripts — Krita/LibreSprite NOT INSTALLED — palette-
   indexed): flat ID colours per material — hair, skin, cloak,
   scarf, ceramic, gold, gem, crystal, boot. Every mask channel is
   derived from ID + hand paint, so spec/emissive stay consistent
   across directions/frames.
2. **Height pass** (scripted layers, greyscale): three summed layers —
   (a) *body volume*: silhouette distance-transform bevel (scripted,
   PIL only — NumPy is not a BOUNDARIES-listed dependency) capped so cloak interior stays near-flat, hair mass
   and torso round over; (b) *material relief*: hair strand bands,
   cloak fold ridges, ceramic plate steps, scarf wrap — painted
   broad (≥4 px features at 256 cell), never 1-px detail;
   (c) *edge falloff*: height → 0 at silhouette so normals return
   to neutral at the selout instead of a hard rim cliff.
3. **Height → normal**: studio's own Sobel script only
   (deterministic, batchable, versioned). Krita/GIMP/Laigter are
   NOT INSTALLED — historical/research mentions, no commands.
   OpenGL Y+ out; if a tool emits DirectX Y−, flip green once at
   import (`process/normal_map_invert_y` [Sourced]) — never twice.
4. **Facet-quantise the normal** [Proposal]: snap normal directions
   to a small set (≈9–17 directions: neutral, 8 compass tilts at
   1–2 depths) so light moves in painterly bands matching her
   clusters, not smooth CG gradients across detailed paint.
   Smooth normals on detailed albedo = plastic wrap look.
5. **Masks from ID**: spec/AO/rim/emissive painted per material
   table below, then hand-cleaned (emissive only where intended,
   rim only on silhouette-adjacent masses, AO only in true
   occlusions). ID table decides; no uninstalled-generator seed.
6. **Temporal coherence check**: flip through direction/frame set;
   normals must not swim or flicker between frames. Per-frame
   auto-generation fails this — height is authored per rig part /
   pose family, reused, not regenerated per frame.
7. **Mirror rule**: mirrored directions flip normal R
   (R′ = 255 − R) and mirror masks with albedo; scarf-tail/star-clip
   asymmetry verdict (PX9) applies to maps exactly as to albedo.
8. Export PNG, no scaling; sources kept (layered height/ID sources via Pillow/Blender — Krita NOT INSTALLED, no `.kra` route +
   generator settings/script version) beside shipped maps. Naming:
   `elyra_s_albedo.png`, `elyra_s_normal.png`, `elyra_s_mask.png`
   per direction/part, atlas manifest records cell layout.

Material response table [Proposal starting values, 0–1 mask paint]:

| Material | Spec R | Emissive G | AO B behaviour | Rim A |
|---|---:|---:|---|---:|
| Hair (white bob) | 0.05–0.15 | 0 | Under-mass shadow | 0.6–1.0 edge |
| Skin (face/neck) / black cloth gloves | 0.05 | 0 | Chin/neck; glove gold trim takes gold row | 0.2 |
| Cloak (void-black) | 0.0–0.05 | 0 | Fold roots, hem | 0.5–0.8 hem/shoulder |
| Scarf/lining (purple) | 0.05 | 0 | Wrap shadow | 0.3 |
| Bone ceramic armour | 0.35–0.55 | 0 | Plate seams | 0.4 |
| Gold (halo; no ear units) | 0.7–0.9 | 0.1–0.3 halo core only | Recesses | 0.6 |
| Red gem / eyes | 0.6 | 0.7–1.0 | — | 0 |
| Blue spine core, back only (PB-D4) | 0.4 | 0.7–1.0 | — | 0 |
| Dual dagger crystal (combat only) | 0.8 | 0.5–0.9 facet-dependent | — | 0.8 |
| Boots/leather | 0.1–0.2 | 0 | Ground contact | 0.2 |

### Blazium shader contract [Proposal, Verify names in 0.9.149]

`Sprite3D shaded` alone is insufficient: `SpriteBase3D.shaded`
lets environment lights affect the sprite [Sourced] but exposes no
normal/specular slots — uniform tint, already rejected as final
(EF8). `CanvasTexture` normal/specular serves 2D lights
(PointLight2D/DirectionalLight2D [Sourced]), not the 3D town rig —
do not build Elyra on 2D lights inside a 3D scene. Production path:
**QuadMesh (lean-back 10–15° A/B, EF8) + custom spatial shader**,
alpha-scissor, cast shadow on. Tangent frame must align quad UV
right/up with sprite right/up or every normal tilts wrong; verify
with a test sphere-normal sprite under a moving lamp before art.

Shader sketch (contract, not shipped code):

```glsl
shader_type spatial;
render_mode cull_disabled, depth_draw_opaque;
uniform sampler2D albedo_tex : source_color, filter_nearest_mipmap;
uniform sampler2D normal_tex : hint_normal, filter_linear_mipmap;
uniform sampler2D mask_tex : filter_linear_mipmap;
uniform float normal_depth = 0.35;
uniform float light_floor = 0.35;
uniform float light_ceiling = 1.15;
uniform float wrap = 0.5;
uniform vec3 shadow_tint : source_color;
uniform float spec_scale = 1.0;
uniform float rim_strength = 0.35;
uniform float emissive_scale = 1.0;
uniform vec3 zone_tint : source_color = vec3(1.0);

void fragment() {
    vec4 alb = texture(albedo_tex, UV);
    if (alb.a < 0.5) discard;
    vec4 mask = texture(mask_tex, UV);
    ALBEDO = alb.rgb * zone_tint;
    NORMAL_MAP = texture(normal_tex, UV).rgb;
    NORMAL_MAP_DEPTH = normal_depth;
    ROUGHNESS = 1.0 - mask.r * 0.7;
    SPECULAR = mask.r * spec_scale;
    AO = mask.b;
    AO_LIGHT_AFFECT = 0.2;
    EMISSION = alb.rgb * mask.g * emissive_scale
             + alb.rgb * light_floor;
    RIM = mask.a * rim_strength;
}
void light() {
    float ndl = dot(NORMAL, LIGHT);
    float wrapped = clamp((ndl + wrap) / (1.0 + wrap), 0.0, 1.0);
    float band = floor(wrapped * 4.0) / 4.0;
    vec3 col = mix(shadow_tint, vec3(light_ceiling), band); // ceiling must actually clamp — an unused uniform is a defect
    DIFFUSE_LIGHT += col * LIGHT_COLOR * ATTENUATION / PI;


}
```

Notes that decide correctness:

- `NORMAL_MAP`/`NORMAL_MAP_DEPTH` are the spatial-shader built-ins
  for texture normals; depth scales strength without regenerating
  the map [Sourced] — depth is the clamp knob, A/B 0 / 0.25 / 0.4 /
  0.7 / 1.0 and expect 1.0 to look wrong on painted albedo.
- **Rim on a quad:** view direction is near-constant across a
  camera-facing sprite, so classic fresnel `pow(1−dot(N,V))` is
  near-uniform — rim must come from normal-map tilt + rim mask +
  key-light direction (back/edge light term in `light()`), or
  Godot's `RIM` output fed by mask A. A/B both; uniform fresnel
  glow over the whole sprite is a failure tell.
- **Shadow response:** cast shadows arrive through `ATTENUATION`
  in `light()`; floor term keeps her readable inside building
  shadow (never full daylight in shade, never silhouette-black —
  EF8 preset floor, table below). Contact blob + cast
  shadow both stay (EF7); maps do not replace grounding.
- Specular uses half-vector glint scaled by mask R; on detailed
  paint keep spec *tight and rare* (gold/gem/crystal/ceramic) —
  broad spec over cloak/hair is the plastic failure.
- Hit-flash / damage state (robotic internals reveal) drives
  emissive scale + mask swap by uniform, not new materials
  (15/70 own the effect design).

### Per-area presets [Proposal]

Preset = sprite-response multipliers only; sun/ambient/fog values
live in 24's rig and the per-map preset (EF8). Same preset name in
both files, versioned together.

| Preset | Floor | Ceiling | Normal depth | Wrap | Spec | Rim | Emissive | Shadow tint |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Briarford day | 0.35 | 1.10 | 0.35 | 0.5 | 0.7 | 0.30 warm | 0.4 | Cool plum |
| Briarford dusk | 0.30 | 1.15 | 0.40 | 0.6 | 0.9 | 0.55 amber | 0.8 | Violet |
| Interior / lamp | 0.22 | 1.20 | 0.45 | 0.4 | 1.0 | 0.40 warm | 0.7 | Warm brown-plum |
| Cave / dark | 0.18 | 1.10 | 0.45 | 0.35 | 1.0 | 0.35 cool | 1.0 | purple-black, lifted |
| Sanctuary | 0.45 | 1.05 | 0.25 | 0.7 | 0.6 | 0.45 white-gold | 0.9 | Pale gold-grey |
| Corruption arena | 0.25 | 1.15 | 0.40 | 0.45 | 0.9 | 0.50 pale (never purple on Elyra) | 1.0 | Deep plum |
| Night street | 0.20 | 1.10 | 0.40 | 0.5 | 1.0 | 0.45 moon-cool + lamp warm | 1.0 | Plum-plum |

Transition rule: presets lerp with zone/time (24 owns clock);
sprite multipliers never snap at a doorway — doorway A/B capture is
in the gates. Interior has no directional key: lamp point lights +
blob shadow carry her (Live A Live indoor solution [Sourced]);
normal depth rises slightly because lamp direction is the only
modelling cue.

### Failure modes (lighting maps)

Double-shading mud (painted × engine shadow); brightness-derived
normal spikes on highlights/selout cliff; smooth CG normals over
painterly clusters (plastic wrap); spec on hair/cloak; emissive
scarf or purple rim on Elyra (colour law); AO as grey dirt;
uniform fresnel glow; normal Y-flip (light from below reads as
dents); mirrored direction without R-flip; per-frame normal swim;
atlas mip bleed of neighbour normals; mask channel bleed under
ASTC; floor too high (glows in cave, ignores shadow) or too low
(silhouette in shade); maps authored at full depth then "fixed" by
dimming albedo (identity loss — clamp depth/floor instead).

### Per-sprite checklist

- [ ] ID + height sources saved; normal facet-quantised, Y+ verified
      under lamp above/below/side in test scene
- [ ] Mask channels match material table; emissive sparse, scarf/
      cloak matte; rim mask edge-only
- [ ] Alpha silhouette identical albedo/normal/mask; gutter +
      dilation incl. neutral normal; mirror R-flip applied
- [ ] Import: albedo lossless sRGB, normal RGTC/detect linear,
      mask lossless (hero) linear, mipmaps on, wrap clamp
- [ ] In-engine: day/dusk/interior/cave presets, cast+blob shadow,
      doorway transition, direction/frame flip coherence
- [ ] Phone-size capture vs EF3/EF5 (value separation, selout) —
      maps must not eat the outline or the value design

### Gates SL1–SL8 — all NOT RUN
> Gate status 2026-12-28: NOT RUN until run; owner: 04 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

Same real-Blazium-renderer frame/pose/camera (ortho ≈9, Briarford
plaza + shaded street + interior + dusk), variants: unshaded /
shaded-flat / normal-only depth 0.25·0.4·0.7 / full stack /
full stack on de-lit albedo / brightness-guess auto-normal control (scripted, labelled failure control).

- **SL1** Anti-flat verdict: blind "pasted on vs belongs" 1–5 +
  Neonyne look verdict; full stack must beat shaded-flat without
  losing identity/detail at phone size. PASS: blind mean ≥4/5 and ≥+1 vs shaded-flat.
- **SL2** Depth clamp: chosen normal_depth recorded; 1.0 control
  shown to prove clamp necessity (or depth raised with evidence). PASS: chosen depth ≤0.7 unless capture proves higher; value recorded.
- **SL3** Shadow/floor: building-shadow + interior-lamp captures;
  readable, tinted, never daylight-in-shade or silhouette-black. PASS: shadowed Elyra value Δ ≥0.12 vs floor; 0 silhouette-black frames.
- **SL4** Material read: gold/gem/crystal glint, cloak/hair matte,
  emissive sparse; greyscale + colour, day + night. PASS: emissive area ≤5% of sprite; material named correctly in blind sort ≥4/5.
- **SL5** Rim: edge separation vs dark wall + pale plaza (EF3/EF5
  metrics), no uniform glow, rim colour follows key/preset. PASS: rim Δ ≥0.15 vs both backgrounds; rim width ≤3 px, non-uniform.
- **SL6** Coherence: 8-dir turn + walk cycle flip test, mirror
  R-flip, no normal swim/flicker, doorway preset lerp. PASS: 8/8 dirs, 0 swim/flicker frames in turn+walk loop.
- **SL7** Cast tiers: named NPC half-mask + townsfolk no-normal
  beside Elyra — one light language, no tier looks pasted. PASS: all tiers blind "belongs" ≥4/5 (SL1 method).
- **SL8** Device: POCO X6 Pro 5G FPS/thermal/memory with map set +
  town at ortho 9, gl_compatibility only; editor/Xvfb is not
  device proof. PASS: p95 ≤16.7 ms sustained, no thermal step-down in 30-min soak (08/52).


## Sources

Full URLs as returned by web search/open during research (2026-12-27). General guides are calibration references; Eclipsia proposals require in-engine/device validation.

- Small pixel textures, ramps/palette (~32 colours), atlases, Closest, painted vs engine light: https://learn.sharebox.app/3d-modelling/2-2/
- Texel density math, checker test, margins/mip bleeding, stacking, trim vs tiling: https://learn.sharebox.app/3d-modelling/2-1/
- Pixel style bible (32 px/m, 16 colours, Nearest, palette lock, PNG not JPEG, strip normal/ORM): https://sprixen.com/blog/how-to-make-3d-game-assets-with-ai
- Blender Image Texture Interpolation — Closest = nearest neighbour for pixel art: https://docs.blender.org/manual/en/4.2/render/shader_nodes/textures/image.html
- Godot BaseMaterial3D texture filter modes (Nearest vs Nearest-with-mipmaps behaviour): https://docs.godotengine.org/en/4.1/classes/class_basematerial3d.html
- Godot StandardMaterial3D / ORM material parameters: https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- Godot importing 3D scenes (glTF recommended): https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html
- Material Maker 1.8 overview (node graphs, pixelize/make-tileable filters, export maps): https://www.claudepluginhub.com/skills/jasonmello-pixelstrata/material-maker (NOT INSTALLED locally — historical/research mention only)
- Krita pixel-art settings (hard brush, AA off, palette size, Nearest Neighbour upscale): https://skillmd.com/skills/kevinzhow/rungic-krita-pixel-art (NOT INSTALLED locally — historical/research mention only)
- Krita Palettize filter (nearest palette colour, optional dithering): https://docs.krita.org/it/_sources/reference_manual/filters/map.rst.txt (NOT INSTALLED locally — historical/research mention only)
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

- Pixel character craft (spec→silhouette→clusters, ramp/colour budgets by canvas, perceptual lightness, hue-shift by light): https://github.com/ez8801/aseprite-mcp/blob/HEAD/.claude/skills/pixel-art/SKILL.md
- Style-bible constraints (one grid/palette/outline/light, clusters, hand AA, dithering discipline, AI tells): https://github.com/tunahantuna/ingenium-plugin/blob/HEAD/plugins/ingenium/skills/pixel-art-assets/SKILL.md
- Canvas-size economics (64 vs 128 hero cost, consistent texel density): https://gridsprite.com/blog/pixel-art-canvas-sizes
- HD-2D look research (sprite normal/specular lighting, cast shadows, chibi scale, per-map tuning): https://forge.solivan.dev/nightconcept/starways/src/commit/1aed48ceeb65a51b06a06dcfdd00b1044c07b8bb/docs/research/hd2d-look.md
- Godot HD-2D billboard numbers (Fixed-Y, alpha discard, pivot, PPU): https://www.spritecook.ai/blog/hd-2d-2-5d-pixel-art-billboard-sprites
- Sprite animation frame economy (keys/onion-skin/timing ranges): https://quicksprite.com/guides/how-to-make-sprite-animations

- Environment-fit research 2026-12-28 (HD-2D cohesion): Octopath II bigger world/resolution+proportion together https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style · Triangle Strategy accurate/deformed HD-2D https://nintendoeverything.com/triangle-strategy-devs-on-how-the-game-uses-accurate-hd-2d/ · Octopath pixel textures/world UV/tiers (4Gamer tech talk) https://business.4gamer.net/article/1810/18101801/ · Live A Live pixel-wrapped 3D + emissive ratio/blob https://www.polygon.com/23278977/live-a-live-hd-2d-remake-square-enix-jrpg and https://gamemakers.jp/article/2023_02_21_30973/ · DQIII non-pixel background + miniature garden density https://www.siliconera.com/interview-preparing-a-hd-and-2d-dragon-quest-iii-remake/ and https://www.cnet.com/tech/gaming/dragon-quest-1-2-hd-2d-remake-a-miniature-garden-style-for-a-classic-rpg/ · Star Ocean R sprites standing out/shadow balance https://www.pockettactics.com/star-ocean-the-second-story-r/interview · Eastward layered assets + hand-painted bump https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures · texel-density ratio guidance https://appliedmanifold.com/learn/texel-density/ · Godot SpriteBase3D shaded/billboard-shadow https://docs.godotengine.org/en/stable/classes/class_spritebase3d.html · Godot renderer fog/DOF/decals https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html

- Sprite lighting maps 2026-12-28: HD-2D normal/specular on sprites, cast shadows, per-map tuning https://forge.solivan.dev/nightconcept/starways/raw/commit/1aed48ceeb65a51b06a06dcfdd00b1044c07b8bb/docs/research/hd2d-look.md · flat-sheets-of-paper problem https://pcnmobile.com/hd-2d-explained-pixel-sprites-in-cinematic-3d-worlds/ · Eastward hand-painted bump per asset https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures · Godot 2D normal/specular maps, CanvasTexture, Laigter tip https://docs.godotengine.org/en/4.6/tutorials/2d/2d_lights_and_shadows.html · GDQuest 2D normal-map lighting https://www.gdquest.com/tutorial/godot/2d/lighting-with-normal-maps/ · SpriteBase3D shaded/alpha-cut/billboard-shadow note https://docs.godotengine.org/en/stable/classes/class_spritebase3d.html · spatial shader NORMAL_MAP/NORMAL_MAP_DEPTH/RIM/AO built-ins, diffuse_lambert_wrap https://docs.godotengine.org/en/4.1/tutorials/shaders/shader_reference/spatial_shader.html · import normal RGTC, invert-Y, mipmaps +33%, ASTC/ETC2 https://docs.godotengine.org/en/4.2/tutorials/assets_pipeline/importing_images.html and https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html · Laigter GPL-3.0, normal/specular/occlusion, paid builds vs free source https://www.linuxlinks.com/laigter-generate-lighting-maps-2d-game-artwork/ and https://gridwright.dev/blog/best-2d-normal-map-generators/ · brightness-guess generator failure on drawn sprites https://www.sprite-ai.art/blog/normal-map-generators-compared · GIMP height-to-normal filter https://docs.gimp.org/nl/gimp-filter-normal-map.html (NOT INSTALLED locally — historical/research mention only)
