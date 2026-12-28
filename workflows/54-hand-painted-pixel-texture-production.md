# 54 — Hand-Painted Pixel-Texture Production Craft (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. Decision question and research method; 2. Reference games — take / adapt / reject; 3. Before painting: inputs, form check, texture plan; 4. UV layout for painting; 5. The making workflow, end to end; 6. Palette discipline while painting; 7. Pixel-cluster craft at candidate density; 8. Bakes: AO and curvature as painting masks (PAWS Bakery); 9. Painting the stack: wear, grime, story. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.

> **Boundary header — read first.**
> **Owns:** the practical *making* workflow for hand-painted pixel-style
> textures on 3D models: UV layout *for painting*, seam/texel-consistency
> execution at the bench, the Ucupaint layered-paint recipe, the PAWS
> Bakery AO/curvature bake recipe (incl. its Xvfb trap), Krita touch-up,
> edge-wear/grime/story-wear painting, palette discipline *while painting*,
> pixel-cluster craft at the candidate density, tiling-vs-unique decisions
> in production, trim-sheet/atlas sharing for the town kit, normal/emissive
> *authoring* for day/night, the kit-wide consistency system + style proof
> sheet, phone-zoom proof, and the house worked-example plan.
> **Does not own:** texel-density *numbers*/theory and sampling/compression
> decisions (**04** — this file links, never re-tables them); art direction,
> pillars, palette law and material families (**30**); deep Blender
> technique (**12**); pipeline, budgets, naming contract, import validation
> (**41** — §16 here is only the interface to it); shader/lighting look and
> day/night states (**24**); rendering cost (**52**); prop modelling craft
> (**03**); character modelling craft (**02**) and character design (**31**);
> icon craft (**51**); vegetation (**45**); environment storytelling (**32**).
> If this file and an owner disagree, the owner wins (`BOUNDARIES.md`).
> **Supersedes:** nothing. It is the delta 04/30/41 leave open: *how a maker
> actually produces the texture, stroke by stroke, repeatably, in a kit
> where every banner must look like the same banner.*
>
> **Project lock [Canon]:** Eclipsia — dark-fantasy story action RPG,
> **3D isometric, mobile-only Android (no desktop)**, Blazium **0.9.149** +
> GDScript, Blender **5.2.4** models, pixel-style textures (Neonyne's pixel
> concept choice), quality-first models, unlimited time/agents for 3D
> models. Chapter 1 / Briarford first. The house model test is currently
> **texture-less**; texturing it and the town kit is the next job this file
> serves. Canon + master directive + Neonyne's latest direction win over
> everything here. Publish/spend/identity/device/listening gates need
> Neonyne's explicit go.
>
> **Labels:** `[Sourced]` = external source in §20. `[Canon]` = Neonyne /
> canon / master-directive lock given in the brief. `[Proposal]` = Eclipsia
> starting rule, unproven until a real Blazium capture at gameplay zoom on a
> phone-sized frame (and device proof where stated). `[Verify]` = open
> check, status `NOT RUN` until run. A number with no label is a defect.
> Local tool facts from the brief (historical installed-version claims — NOT INSTALLED locally except Blazium/Blender/Git LFS; PASS/NOT RUN states)
> are marked `[Canon]`-adjacent as **[local]** in prose where needed; they
> are brief-given, not re-measured by this file.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns paint craft; cluster/brush scale and painted-town medium follow 04 EF1/EF2/EF5 (128 px/m proposal, larger quieter marks than Elyra's), numbers not re-tabled here.


## 0. Verdict in one page
1. **Paint flat, light in engine, occlude gently.** Albedo carries local colour, material pattern, wear and story
marks — never a painted sun. The old 2D rule "no baked light/shadow/ground shadow/base, neutral midday upper-left
intent" reconciles for 3D as: runtime directional light owns direction and day/night (24); a *weak, directionless* AO
bake (crevices, under-eaves, contact) is allowed because it does not encode a sun angle and survives rotation/night;
baked directional shading and baked ground-shadow blobs are still banned `[Proposal, consistent with 04/30]`. §8 gives
the strength cap and the test.
2. **One kit, one sheet family, one proof sheet.** Town-kit consistency is not achieved by care; it is achieved by
*sharing*: shared trim sheet + shared prop atlas + shared palette file + a style proof sheet every new texture is
photographed next to (§12–§13). The historical failure — every banner different `[Canon]` — is what per-asset unique
textures with per-agent palettes produce by default.
3. **Layers are the recipe, flattening is the export.** Ucupaint layer stack (base → pattern → AO-grime → edge wear →
story marks → emissive) is the source of truth inside the `.blend`; the shipped PNG is a baked flatten. Never paint
the shipped PNG directly and call it source `[Proposal]`. Krita is touch-up/cluster surgery on exported cells, with
the `.kra` kept, then re-imported — not a parallel source of truth.
4. **Clusters, not confetti.** At the candidate density (04: **64 px/m [superseded → 128 px/m town]** candidate, 32/128 in test `[Proposal via
04/BOUNDARIES]`), one texel is ~1.6 cm of world. Detail smaller than a 2–3 texel cluster does not read on a phone; it
reads as dirt and shimmers. Every mark is designed as a cluster with a shape, or deleted `[Sourced §20.6]`.
5. **Bakes are masks, not finishes.** PAWS AO/curvature outputs drive *where* grime and edge wear go; a human/agent
still decides *how much* and paints the story marks. Raw AO multiplied over albedo at full strength is the fastest
route to the flat/muddy look Neonyne rejected `[Canon failure history]`.
6. **Nothing is final from the paint viewport.** Final = phone-zoom proof in Blazium, day + night, moving camera,
beside the proof-sheet references, independent QC (makers never self-QC proof claims) `[Canon process]`. Blender
close-ups are work-in-progress evidence only.

## 1. Decision question and research method
**Decision question (per 44):** *Given a texture-less quality-first house model and a town kit to follow, what
repeatable hand-painting workflow — UVs, layers, bakes, palette discipline, sharing, proof — produces pixel-style
textures that (a) read at phone isometric zoom, (b) stay consistent across dozens of assets made by parallel agents,
(c) survive day/night runtime lighting, and (d) respect canon colour law — using only locally present tools (Blazium + Blender + Git LFS)?*

Method `[Sourced method: 44]`: primary tool documentation first (Ucupaint wiki, PAWS Bakery extension page/repo,
TexTools/Mio3 UV docs, Krita manual, Godot material docs), then ≥3 reference games with explicit take/adapt/reject
(§2), then hand-painted/trim-sheet craft guides as calibration, then Eclipsia proposals labelled as such. Numbers from
painted/PBR workflows (512–2048 px, 512–1024 px/m) are *contrast*, never targets: Eclipsia's density/atlas numbers
live in 04/BOUNDARIES and are only linked here. Where a source is a secondary summary (reviews, wiki mirrors), the
claim taken from it is limited to what that source can support and flagged in §20.

**Failure cases this file is built against [Canon history]:** inconsistent assets (every banner different);
flat/blending art (value planes merging, elements not separating); the orchard tree judged weird/very-2D (a
texture/silhouette that read as a flat cut-out instead of a volume). Each maps to a gate in §17: banner = §12
consistency system; flat/blending = §7 value structure + §14 phone-zoom greyscale proof; 2D-tree = §3.4 volume rule
(texture must not fight the form; three value planes come from light + form first, texture second).

## 2. Reference games — take / adapt / reject
Benchmark rule: ≥3 reference games for substantial work `[Canon process]`. Seven are used; none is copied wholesale —
Eclipsia is real 3D isometric on a phone, which none of these exactly is.

### 2.1 Alabaster Dawn / CrossCode (Radical Fish) — closest neighbour
Radical Fish describe Alabaster Dawn as "a unique 2.5D art style combining pixelart with a subtle 3D perspective,"
built on CrossCode's foundation, now with WebGL 3D `[Sourced §20.1]`.
- **Take:** pixel read + real 3D depth can coexist without either apologising; readability in busy combat is a stated
  achievement of strong silhouettes `[Sourced §20.1]`. Eclipsia's version: silhouette and value grouping pass before
  texture detail is allowed (§3.4, §7).
- **Adapt:** their characters are sprites; Eclipsia's are 3D models with pixel textures. The transferable lesson is
  *texel-size agreement* between actor and environment, not sprite technique.
- **Reject:** any assumption that a pixel *filter* over 3D is the route. Eclipsia textures are authored at final texel
  size (04); a post filter would fight Nearest sampling and canon palette control `[Proposal]`.

### 2.2 Eastward (Pixpil) — pixel surface, 3D light
Pixpil: assets are divided by natural structure (roof vs wall), rebuilt in a 3D environment, and given hand-painted
bump maps one by one so lighting performs correctly; shader textures/lighting convey atmosphere, weather and time
`[Sourced §20.2]`.
- **Take:** the core reconciliation of §0.1 — crisp pixel albedo + modern dynamic light is a proven combination, and
  the light-facing data (their bump maps) is *authored*, not automatic. Eclipsia analogue: authored AO/emissive masks
  (§8, §11), runtime light (24).
- **Adapt:** Eastward is 2D-perspective; its per-asset bump painting is labour Eclipsia should spend only where a
  capture proves flatness (hero props, Elyra), not on every crate `[Proposal]`.
- **Reject:** bespoke-engine assumptions. Everything here must survive Blazium `StandardMaterial3D` + GLB export (41).

### 2.3 Octopath Traveler HD-2D (Square Enix/Acquire) — separation lesson
HD-2D fuses 2D pixel characters with 3D environments; the team struggled to make flat-sheet characters sit naturally
in 3D backgrounds and used point lights so characters cast shadows into the environment `[Sourced §20.3]`.
- **Take:** contact grounding is what stops pixel art floating over 3D. Eclipsia: contact shadow/AO at ground contact
  + real cast shadows (24/52 own cost), never a painted ground blob under a movable prop (§8.3).
- **Adapt:** their depth-of-field/tilt-shift diorama grade is a *look* option for 24/30 to judge, not a texture rule.
- **Reject:** billboard-sprite actors and photographic-feeling 3D backgrounds. Eclipsia is one medium: 3D forms, pixel
  textures, both sides of the actor/environment line `[Canon lock]`.

### 2.4 Hyper Light Drifter / Unsighted — value and reserved colour
Hyper Light Drifter builds flat colour blocks on a dim base where small saturated accents do the eye-guiding work and
brightness is relative `[Sourced §20.4]`; Unsighted is top-down pixel action-RPG praised for palette and detailed
animation readability `[Sourced §20.4]`.
- **Take:** scarcity makes accents mean something — the same mechanism as canon colour law (§6.1). If everything is
  saturated, red/purple/white stop signalling.
- **Adapt:** HLD's perpetual-dusk register is *not* Briarford's neutral midday `[Canon]`; borrow the value discipline,
  not the palette.
- **Reject:** pure-2D flatness as a target. Eclipsia props must show volume (§3.4); the orchard-tree failure is the
  warning.

### 2.5 Dead Cells (Motion Twin) — the contrast case
Dead Cells renders low-detail 3D models at ~50 px tall with no anti-aliasing into 2D sprites, exporting a normal map
per frame for toon lighting; backgrounds are hand-painted with hand-redrawn normal maps `[Sourced §20.5]`.
- **Take:** detail below display size is cost-inefficient — author at the size the phone shows (§14), and normal data
  can be hand-authored where automatic data reads wrong (§11.2).
- **Adapt:** their greyscale-then-gradient-map environment colouring is a *variant* technique: a trim/atlas cell
  painted in value steps can be re-ramped per region without repainting pattern `[Proposal]` (§12.4).
- **Reject:** 3D-to-sprite as Eclipsia's pipeline. Models stay 3D `[Canon]`; importing Dead Cells' sprite logic would
  re-open the retired 2D route.

### 2.6 Valheim (Iron Gate) — low-res texture, modern light, small team
Iron Gate: "stylised graphical look that blends low-resolution textures and sparse polygonal detail with modern
materials, lighting and post effects," inspired by PS1/DOS-era 3D `[Sourced §20.7]`; art direction quotes downscaling
textures to very small sizes for scope/production reasons `[Sourced §20.7]`.
- **Take:** low texel count is a *production system*, not a compromise: small textures + consistent density + strong
  light = coherent world from a tiny team. That is exactly Eclipsia's parallel-agent situation.
- **Adapt:** Valheim is first/third-person and painterly-filtered; Eclipsia is isometric Nearest pixel read. Borrow
  scope discipline and biome/region colour identity (30 owns region palettes), not filtering.
- **Reject:** "good enough" as a quality bar. Neonyne locked quality-first models with unlimited time/agents
  `[Canon]`; Valheim's scope argument justifies *sharing and small textures*, never sloppy clusters or inconsistent
  kits.

## 3. Before painting: inputs, form check, texture plan
### 3.1 Required inputs (no input, no paint)
- [ ] Model passed its craft owner (03 props / 02 characters / 12 deep
Blender) with silhouette readable untextured at gameplay zoom.
- [ ] Brief states: material families (30 §5), wear level (30 §5.3 scale
0–3), reserved-colour usage (§6.1), tiling/unique/trim class (§10), atlas/trim sheet it belongs to (§12), emissive
yes/no (§11).
- [ ] Palette file version named (04/30 own the palette; §6 is how to
*use* it without drift).
- [ ] Density class confirmed from 04 (candidate 64 px/m [superseded → 128 px/m town]; hero atlas
256², 512 only on proof `[Proposal via BOUNDARIES]`). This file does not re-decide density; it paints correctly at
whatever 04 locks.
- [ ] Proof-sheet reference set open (§13.2): well/stairs/house corner/
banner/Elyra-height reference at the same density.

### 3.2 Texture plan (one paragraph per asset, written before UVs)
State: which surfaces tile, which are trim strips, which are unique; where seams may hide; where the story marks go;
what must *not* repeat (signs, heraldry, damage). A plan that says "unwrap and paint" is how banners diverge.
`[Proposal]`

### 3.3 Scale anchors while painting
Judge every mark against Elyra-height and door-height references in the scene (30 §7 owns anchors). A crack cluster
that reads at 8× zoom in Krita but is 2 cm tall in world is noise; delete or grow it to a readable cluster (§7.3).
`[Proposal]`

### 3.4 Volume rule (the orchard-tree gate)
Texture never rescues a flat form, and must not flatten a good one:
- Form + runtime light must already give ≥2, preferably 3, value planes (lit top / mid side / darker front) on the
  untextured model under the neutral midday key `[Proposal, after 30 §3.1]`.
- Albedo pattern contrast stays *below* plane-to-plane value contrast, or pattern eats volume and the asset reads 2D
  `[Proposal]`.
- Foliage/organic masses: cluster shapes follow the volume (lighter clusters on top/outer shell, darker in
  interior/underside *as material variation*, kept weak so night light still works); a uniform speckle over a blob is
  the tree failure repeating `[Proposal]`. Vegetation system itself is 45's.
- Gate: greyscale capture, texture on vs off. If texture-on reads *flatter*, repaint pattern contrast down before
  adding detail. `[Verify]`

## 4. UV layout for painting
Deep UV technique is 12; density numbers are 04; pipeline contract (padding, validator tolerance, UV2 policy) is 41
§4.3. This section is the painter's delta: laying out UVs so painting is fast, seams are invisible, and the kit shares
sheets.

### 4.1 Seam placement for the isometric camera
- Seams on hard edges, undersides, backs, and real construction joins (plank ends, stone courses, roof ridge) — never
  across the most-viewed face, never through heraldry/signage/faces `[Proposal, after 41]`.
- The camera sees top + two sides most; spend seam budget on the unseen side. If the asset rotates in gameplay (doors,
  crates, enemies), there is no unseen side — seams go on construction joins only `[Proposal]`.
- Sharp shading edge = UV seam (41); painting across a non-seam hard edge smears clusters around the corner. Decide
  edges in the model, then UV.

### 4.2 Island orientation and grain
- Islands upright relative to world up wherever the surface has gravity (walls, doors, banners, characters): grime
  streaks, wood grain and cloth weave then paint in one consistent direction across the kit `[Proposal]`.
- Wood/stone course direction consistent per material family; a beam whose grain runs across its length fails even if
  colours match.
- Rectify/align rectangular islands to the texel grid (TexTools Align/ Rectify, Mio3 UV align tools `[Sourced
  §20.8]`): axis-aligned islands keep pixel rows crisp under Nearest; slightly-rotated islands shimmer.

### 4.3 Texel consistency at the bench
- Set density with TexTools Get/Apply Density or Mio3 UV texel-density tools, checker map on, before painting
  `[Sourced §20.8]`. Checker squares must be square and same-size across the asset *and* beside the proof-sheet
  references.
- Stretch is a painting defect, not just a UV defect: stretched texels turn clusters into smears. Fix UVs; never
  compensate by painting counter-stretched detail `[Proposal]`.
- Deliberate exceptions (face/hands/hero detail) are documented in the brief and visible in the line-up capture;
  undocumented density jumps fail QC (§17) `[Proposal, after 41]`.

### 4.4 Padding, dilation, mip safety (painter's part)
41 owns the numbers (≥4 px at 256² atlas `[Proposal via 41]`). Painter's duties: paint edge colours *beyond* island
borders into the padding (dilation) on every layer that reaches an edge; keep critical clusters ≥2 texels inside
island borders; test at distance/minified, not only close-up, because mip bleed appears far away `[Sourced via 04]`.

### 4.5 Stacking, mirroring, reuse
- Stack identical parts (steps, pickets, crate sides, roof tiles) onto one painted region: one painting, perfect
  consistency, smaller atlas `[Proposal, after 04/41]`.
- Mirror only symmetric, text-free, heraldry-free surfaces. Mirrored wear is visible on hero assets — break it with a
  unique story-mark layer or a second variant (§9.4) `[Proposal]`.
- Overlapping UVs are banned on surfaces receiving unique AO/story marks (they would stamp the mark everywhere);
  overlap is for pattern-only regions `[Proposal]`.

### 4.6 UV2 / bake UVs
If AO is baked per-asset (§8), bake UVs must be non-overlapping in the bake channel. Decide at layout time: pattern
UVs may overlap/stack, bake UVs may not. Retrofitting after painting is rework (41 §4.3). Whether Eclipsia adopts
lightmap UV2 generally is 41/24's open decision; this file only requires the *bake* channel decision per asset class
`[Verify]`.


## 5. The making workflow, end to end
One asset, start to proof. Steps name the tool and the exit check; §6–§11 give the craft inside each step.

1. **Plan** (§3.2) + class decision: tiling / trim / unique / atlas cell (§10). Exit: plan paragraph in ticket.
2. **UV for painting** (§4): seams, orientation, density set + checker proof, padding, stacking. Exit: checker capture
beside reference.
3. **Bake masks** (§8): PAWS AO (+ curvature where edge wear is planned) under Xvfb GUI route. Exit: mask PNGs
inspected; no LFS-pointer files, no black/empty bakes (§8.4 traps).
4. **Ucupaint stack** (§6.3/§9): Quick Setup Principled, layers in recipe order, Closest interpolation on image
layers. Exit: stack screenshot + layer list matches recipe names.
5. **Block-in**: base ramp mid-tones only, flat clusters, value grouping. Exit: greyscale read at phone zoom (§7.1)
before any detail.
6. **Pattern**: courses/planks/shingles/weave as clusters (§7.3). Exit: pattern contrast below plane contrast (§3.4).
7. **Wear**: AO-masked grime, curvature-masked edge wear, story marks (§9). Exit: wear level matches brief (30 scale).
8. **Emissive/normal** only if briefed (§11). Exit: night capture.
9. **Krita touch-up** (§9.5): cluster surgery, tiling seams, palette enforcement on exported cells. Exit: colour count
= palette only.
10. **Flatten/export** (§16 interface to 41): bake stack to PNG(s), dilation check, naming/manifest. Exit: 41
validator layers pass.
11. **Proof** (§13–§14): Blazium capture day/night/moving, phone zoom, beside proof sheet; independent QC. Exit:
PASS/FAIL/NOT RUN recorded; candidate vs final labelled honestly.

Skipping 3 (bake masks) is allowed only for flat pattern-only assets (small clutter on shared atlas); skipping 5
(value block-in) is never allowed — detail-first painting is the flat/blending failure's cause `[Proposal]`.

## 6. Palette discipline while painting
30 owns palette law and ramps; 04 owns palette size/method. This is bench discipline: how a maker with a brush open
does not drift.

### 6.1 Canon colour law at the brush [Canon]
- **White crystal = Elyra/sanctuary only.** No white stone masses, white cloth, white roofs competing with it; tiny
  specular texels only.
- **Purple = corruption + Elyra scarf/lining.** Saturated purple nowhere else; shadow ramps may lean desaturated
  violet-grey, never saturated. **Corruption never in Briarford plaza** — no purple accents, creep, or "decorative"
  violet in plaza assets, full stop.
- **Red = eyes/gems/danger + small heraldic cross.** No red roofs, red banner fields, red doors. **Navy banners, max
  one small red cross per prop.** A second cross, a red border, or a crimson variant is a canon fail, not a style
  choice.
- Reserved accents are in the palette file *before* painting starts (04's documented failure: palette-locking without
  reserved accents turns them brown/grey) `[Sourced via 04]`.

### 6.2 Ramp discipline
- Paint only ramp steps (3–5 per material `[Proposal via 04/30]`), hue-shifted: shadows toward cool/desaturated
  violet-blue, highlights toward warm yellow; never shade by sliding toward pure black/white `[Sourced §20.6]`.
- Colour picker is locked to the palette file (Krita palette docker / Ucupaint colour picking from palette swatch
  layer, §6.3). Eyedropping from a reference photo or another asset imports off-palette colours — banned `[Proposal]`.
- New colour = palette decision (30/04), recorded with version bump (§16.3), never a per-asset improvisation. If the
  ramp cannot express the material, stop and escalate; do not invent a sixth step quietly.
- Opacity/blend modes invent colours: a 50%-opacity layer over another ramp step creates an off-palette intermediate.
  Allowed only where the flattened result is then palettized/quantized back to ramp steps and colour-counted (§9.5)
  `[Proposal]`. Default: paint opaque ramp steps.

### 6.3 Ucupaint setup for palette-safe painting
Ucupaint provides Photoshop-style layers/masks inside Blender for Eevee/ Cycles, channels managed in one panel, bake
of the stack to flat maps `[Sourced §20.9]`. Local state: **Ucupaint 3.0.2, layered paint, headless PASS, GUI strokes
NOT RUN** [local, brief]. Recipe `[Proposal]`:

1. Object UVs done (§4). Sidebar (N) → Ucupaint → Quick Setup → Principled. (Emission setup is for unlit preview only;
shipping materials are Principled so runtime light works — §0.1.)
2. Channels: Color (+ Emission only if briefed, §11). Roughness/metallic stay material-family constants (30 §5) unless
a briefed exception; do not paint roughness variation into pixel albedo work by default.
3. New image layers at final texture size, **Interpolation: Closest** (Ucupaint docs: choose Closest for pixel-art
textures `[Sourced §20.9]`). Linear/Cubic anywhere = blurred texels (04's crisp chain).
4. Add a locked reference layer (palette swatches + proof-sheet crop) at the bottom, visibility toggled for picking;
never exported.
5. Brush: hard edge, constant falloff, strength 1, radius 1–2 texels at final size (04 §D). Soft falloff = off-palette
edge colours.
6. Save `.blend` — Ucupaint saves/packs its images with the blend `[Sourced §20.9]` — *and* verify images on disk
after first save; unsaved-image loss is the classic Blender paint pitfall (04).
7. **GUI-stroke gate [Verify]:** headless PASS proves operators load, not that painting strokes land correctly under
Xvfb on this machine. First house session must record stroke test (paint, save, reopen, pixels persist, Closest
preview) before batch painting. Until then Ucupaint GUI painting is `NOT RUN`, and Krita-first painting (§9.5) is the
fallback route, not a failure.

### 6.4 Value structure (paint values, then hues)
30 §4.2 owns the value budget (quiet ground band, actors own extremes). Bench translation `[Proposal]`:
- Block-in in greyscale-checkable steps: base mid, shadow shapes, light shapes, 1-texel edge highlight, 1-texel
  crevice line (04's edge rule).
- Squint/shrink test at 25% (04): forms must separate. If two adjacent materials merge in greyscale, fix value steps,
  not hue.
- Albedo value range stays inside headroom: no pure black/white albedo (except canon white crystal), so day light can
  brighten and night can darken without clipping `[Sourced §20.10]`.

## 7. Pixel-cluster craft at candidate density
Density numbers: 04. At the 64 px/m [superseded → 128 px/m town] candidate `[Proposal via 04]`, a 1 m wall is 64 texels; a door (~1.2 m clear, 41)
is ~77 texels wide; a stone course of 0.25 m is 16 texels. If 04 locks 32 or 128 instead, every cluster size below
scales ×0.5 / ×2 — the *rules* do not change.

### 7.1 Design clusters, not pixels
A cluster is touching texels of one colour; design few, large, clean clusters; orphan single texels read as dirt/noise
and are deleted, merged, or grown into a 2–3 texel shape; allowed orphans (specular glint, eye, spark) are budgeted,
roughly ≤1 per small object `[Sourced §20.6]`.
- Minimum readable mark `[Proposal]`: 2×2 or 3-texel L/bar at 64 px/m [superseded → 128 px/m town]. Nails, rivets, keyholes below that size are
  omitted or enlarged into deliberate punctuation — never sprinkled.
- Diagonal-only contact is weak: clusters joined only at corners break up under minification. Overlap by one texel
  `[Sourced §20.6]`.
- Banding (parallel 1-texel bands hugging outlines) shows the grid; stagger breaks by 1 texel, compress transitions,
  split long gradients into clumps `[Sourced §20.6]`. Pillow shading (rings following the outline) ignores light
  direction — banned; shade by plane (§3.4).

### 7.2 Pattern recipes (starting cluster sizes) [Proposal]
| Surface | Course/unit | Cluster language |
|---|---|---|
| Stone wall | course ~12–16 texels tall | large blocks, 1-texel mortar shadow line, 1-texel top edge light, occasional chip cluster (2–3 texels, darker) |
| Plaster | field, no course | calm mid field, large soft-edged value patches (≥6 texels), crack = 2–3 texel dashes, never hairline webs |
| Timber/planks | plank ~10–14 texels wide | grain = long 2-texel dashes along length, knots = 2×2 dark + light crescent, end grain on cut faces |
| Roof shingle/thatch | row ~8–12 texels | overlapping row shadow line, vertical breaks staggered per row, moss only in AO/low rows |
| Cloth/banner | field | navy field calm, weave invisible at density (do not paint weave noise), one small red cross, edge hem 2-texel darker band, fold shading by plane not stripes |
| Ground/path | tile field | quiet band values (30), busy/quiet variant tiles, clusters ≥2 texels, no unique feature inside repeating tile (§10) |
| Metal | field | dark value separated from black cloak (30), edge highlight clusters on rims, rust only as story wear, never orange speckle |

These are starting sizes to prove on the house (§15), not locks. Record what the proof capture actually supports and
update this table via coordinator.

### 7.3 Noise budget
Per-texel random detail + Nearest + moving camera = crawling/shimmer (04). Rules `[Proposal]`: large fields stay calm
(≥70% one ramp step is a useful starting budget, after stylised-texture 70/30 practice `[Sourced §20.10]`); breakup
clusters are placed, not scattered by noise filters; generated/noise layers in Ucupaint must be masked, quantized to
ramp steps, and cluster-cleaned in Krita before export — raw noise layers never ship.

### 7.4 Edges and outlines in texture
30 §3.3 owns the outline decision (open). Texture-side rules either way `[Proposal]`: 1-texel lightest-step highlight
on top/outer edges and 1-texel darkest-step line under overhangs fake bevel light where geometry bevel is sub-texel
(04); do not paint full black outlines around every island (visible-grid/flat look); separation comes from value +
contact shadow first.

## 8. Bakes: AO and curvature as painting masks (PAWS Bakery)
### 8.1 What bakes are for here
AO = where ambient light is occluded (crevices, joins, under-eaves): drives grime placement and gentle contact
darkening. Curvature = convex edges vs concave seams: drives edge wear. Position/height = base-up dirt gradient. This
mask-driven layering (base → breakup → AO grime → curvature edge wear → hand story marks) is the standard stylised
stack `[Sourced §20.10]`. PAWS Bakery provides automatic bake material setup, batch atlas/per-object baking, and
Color/Roughness/Metalness/Normal/AO/ AORM/ID maps with optional supersampling AA `[Sourced §20.11]`.

### 8.2 AO strength reconciliation (old 2D rule → 3D)
- Allowed: directionless AO at **capped strength** — starting cap: multiply albedo by no less than ~0.75 in deepest
  crevice, most areas ≥0.9 `[Proposal — prove on house day/night]`. AO darkens *ambient* response in engine terms
  (Godot AO map affects ambient, not direct light by default `[Sourced §20.12]`); if AO is instead multiplied into
  albedo, the cap is what keeps night from double-darkening.
- Preferred where material setup allows: ship AO as its own map/channel (41/24 decide material contract) rather than
  baked into albedo, so strength stays tunable without repainting `[Proposal]`.
- Banned: directional baked shading (painted sun side), baked cast shadows, baked ground-shadow/base blobs, sunset-
  tinted albedo. Neutral midday upper-left is the *runtime key* intent (30 §6.1, 24 owns), not an albedo painting
  instruction `[Canon intent, Proposal mechanism]`.
- Test: rotate asset 180° and switch day→night. AO that still looks correct both ways passes; anything that reveals a
  painted sun fails.

### 8.3 Contact grounding without blobs
Ground contact read comes from runtime shadow + weak AO at the contact ring + value separation from ground band (30).
Movable/rotatable props never carry painted ground shadows. Static kit pieces may carry slightly stronger base AO
(dirt splash zone, §9.3) because they never move `[Proposal]`.

### 8.4 PAWS recipe and traps [local + Proposal]
Local state: **PAWS Bakery 0.5.1; bake PASS only under Xvfb GUI, FAIL in background `-b` by design; LFS pointer trap**
[local, brief]. Recipe:

1. Run Blender GUI under Xvfb; do not script PAWS bakes with `blender -b` and do not report background failure as a
bug — it is by design [local]. Batch tickets must budget GUI-session time.
2. Texture Set mode: add objects, set output (single/atlas/per-object per §12 class), maps = AO (+ Curvature/ID only
if the layer plan uses them). Supersampling AA **off** for pixel masks `[Proposal]`: AA invents intermediate grey
values that become off-ramp colours when thresholded; masks are quantized to ramp steps in §9 anyway, so bake crisp
and quantize deliberately.
3. Bake at final texture size (not 4× downscale): downscaling smooths clusters into mush (04). If bake resolution must
exceed paint size for mask quality, threshold/quantize in Krita and cluster-clean — record the exception `[Proposal]`.
4. **LFS pointer trap [local]:** verify every output file is a real PNG (magic bytes/size/dimensions), never a Git-LFS
pointer text file with a `.png` name. A pointer file imported as texture = silent magenta/black or import failure
downstream. Check before painting on top of a bake.
5. Inspect masks: AO not uniformly black (normals/cage wrong), not blank white (nothing baked), seams not glowing. Fix
bake setup; never paint over a broken mask and hope.
6. Keep bake settings (distance, samples, output path) in the ticket/ manifest so the bake is reproducible by another
agent (§16).

### 8.5 Curvature without a curvature bake
If PAWS curvature is unavailable in a session, edge wear is painted by hand along modelled bevels/edges (§9.2) —
slower, same result. Do not substitute Material Maker for masks by default: it is demoted, headless `NOT RUN` [local,
brief]. Procedural tiling generation generally is 04's route; this file's default is hand-painted with bake masks.


## 9. Painting the stack: wear, grime, story
### 9.1 Layer recipe (Ucupaint, bottom → top) [Proposal]
Names are part of consistency — same names every asset, so any agent can open any file and know the stack:

```text
00_ref_palette_proof   (locked, never exported)
10_base_<family>       flat ramp mid per material region (ID-mask separated)
20_pattern_<family>    courses/planks/shingles/weave clusters
30_value_planes        weak plane variation only where form needs help (§3.4)
40_grime_ao            AO-masked dirt, quantized to ramp shadow steps
50_edge_wear           curvature-masked or hand edge clusters, light step
60_story_marks         hand-painted: patch, scorch, repair, heraldry, sign
70_emissive_mask       only if briefed (§11), separate channel
```

Material-ID masks (PAWS ID map `[Sourced §20.11]`, TexTools Color ID `[Sourced §20.8]`) separate families on multi-
material assets so stone grime never bleeds onto timber. Each layer paints opaque ramp steps (§6.2); masks do the
blending, then flatten is quantized/colour-counted.

### 9.2 Edge wear
- Where: convex edges hands/feet/weather actually touch — step nosings, door frames at hand height, crate corners,
  well rim, counter edges. Curvature mask proposes, painter disposes `[Sourced §20.10]`.
- How: lightest ramp step (or exposed-underlayer colour: pale wood under paint, bright metal under rust) in broken
  clusters along the edge, chunkier than realism so it reads at phone zoom; continuous unbroken edge lines read as
  outline, not wear `[Proposal]`.
- Amount by wear level (30): maintained Briarford = scuffs; battlefield/ ruin = chips + repairs. Pristine
  sanctuary/crystal = none.

### 9.3 Grime and dirt
- Where: AO crevices, base splash zone (bottom ~0.3 m `[Proposal]`), under sills/eaves, drip streaks below joints —
  downward, gravity-led, clustered dashes, not uniform darkening `[Sourced §20.10]`.
- Colour: ramp shadow step of the *same* material, hue-shifted cool; moss green only where moisture story exists and
  never saturated enough to fight reserved accents (§6.1).
- Interior vs exterior: interiors get dust/ash near hearth, polished wear on thresholds; no rain streaks indoors.
  Story logic is 32's; painting execution is here.

### 9.4 Story wear (the hand marks)
Two or three specific marks per hero asset beat uniform weathering: patched banner cloth (same navy, one shade step
off, stitch dashes), repaired plank (different timber step), scorch cluster, chalk mark, worn-smooth step centre.
Marks are unique-layer work — never in tiling/ trim regions where they would repeat (§10) `[Proposal, after §20.10]`.
Heraldry is story + canon: navy field, **one** small red cross, same cross geometry from the shared atlas cell (§12.3)
— hand-redrawing the cross per banner is precisely the historical failure.

### 9.5 Krita touch-up route
Krita role: cluster surgery, tiling-seam repair, palettize enforcement, atlas-cell painting. Not a second source of
truth: export cell/layer → touch up → re-import to Ucupaint stack or replace flattened PNG with `.kra` kept beside it
(§16) `[Proposal]`.

- Canvas at final pixel size; pixel grid on; `u) Pixel Art` brush 1–2 px, anti-aliasing off everywhere
  (brush/fill/selection/transform Nearest Neighbour) `[Sourced §20.13]`. Soft tools invent off-palette colours.
- Wrap Around Mode for tiling textures: paint across edges, check joins live `[Sourced §20.13]`; test 2×2/3×3 (04).
- Palettize filter forces stray colours to nearest palette colour (04); hand-clean any dither it introduces — dither
  is a deliberate texture choice (dirt transition), never a default `[Proposal]`.
- Colour count the export: unique colours ⊆ palette (+ emissive set if separate). Count > palette = FAIL, find the
  soft brush/blend layer.
- Local Krita traps [local, tools/krita.md]: xcb-only AppImage — Xvfb required, workspace TMPDIR/HOME, absolute paths,
  one process per `.tmp`/`.home`, sRGB export, `--export` overwrites silently (versioned filenames). Note:
  tools/krita.md still contains a stale "final pixel work is LibreSprite" line — LibreSprite is **deleted, never
  route** `[Canon]`; coordinator to fix that file (not this file's edit).

### 9.6 What not to paint
Photographic grain, per-texel noise, smooth gradients, baked sun/shadow, white/purple/red outside canon, text smaller
than readable clusters (symbols instead, 04), weave/thread detail below cluster size, and any detail whose only
justification is "looks good at 8× zoom" `[Proposal]`.

## 10. Tiling vs trim vs unique — production decision
04/41 own sizes and the atlas-tiling prohibition (repeat wrap repeats the whole atlas). Painter's decision table
`[Proposal]`:

| Class | Use for | Painting consequence |
|---|---|---|
| Tiling texture (own PNG, repeat) | large calm fields: ground, plaster wall field, roof field | seamless in Krita wrap mode; busy+quiet variants; no unique marks inside |
| Trim strip (shared sheet, tiles along U) | beams, frames, eaves, stone base course, stair nosing, fence rails | paint once, map many meshes; strip heights snap to texel grid (§12) |
| Atlas cell (shared sheet, clamp) | clutter, signs, heraldry, lamp, crate faces, door furniture | unique painting per cell, padding+dilation, no tiling |
| Unique texture (own PNG, clamp) | hero prop/character, sanctuary, boss-scale pieces | full layer stack, story marks, 256² hero atlas rule (04) |

Decision order: can it share a trim strip? → trim. Is it a large calm field? → tiling. Is it small/repeated? → atlas
cell. Is it hero/story? → unique. Unique-by-default is the inconsistency and draw-call failure (41 budgets: ≤120 draw
calls worst view `[Proposal via BOUNDARIES]`); sharing is the default, uniqueness must be justified in the brief.

Repetition control `[Proposal]`: 2–3 variants per tiling surface, vertex-colour tint variation where 41 allows,
rotation/mirroring of pattern-only UVs, dressing/clutter over seams (32). Obvious repetition at phone zoom = add
variant or break with trim/story layer, never raise texture size first.

## 11. Normal and emissive authoring for day/night
24 owns lighting look/states; 30 §5.2 leaves normal-map adoption open; 41 defaults to no normal/ORM in the pixel look.
This section is *how to author them if briefed*, and the default remains **albedo (+ emissive where reserved) only**
`[Proposal via 41]`.

### 11.1 Emissive
- Reserved signals only: white crystal/sanctuary, purple corruption, lamp/window warmth, danger telegraph (30).
  Emissive is a separate mask/map painted as flat clusters (window panes, lamp core, crystal facets), same texel grid
  as albedo, no soft glow painted in — glow is runtime/post (24/52) `[Proposal]`.
- Godot emission is added to the image and unaffected by scene light; it does not light surroundings without GI
  `[Sourced §20.12]` — so night readability needs emissive *plus* real lights (24), and emissive strength is judged in
  night capture, not in the paint view.
- Day check: emissive surfaces must still read correctly unlit at noon (window glass value, lamp metal). Night-only
  beauty that looks broken by day fails `[Proposal]`.
- Canon: nothing out-glows white crystal; corruption purple emissive never in Briarford plaza `[Canon]`.

### 11.2 Normal maps (exception route)
- Only with recorded reason + before/after capture (41): e.g. hero stone relief, Elyra armour, crystal facets — where
  form+albedo provably reads flat at phone zoom.
- Authoring: bake from high-poly/bevel geometry via PAWS Normal `[Sourced §20.11]` or hand-paint facet clusters
  (Eastward/Dead Cells precedent for hand-authored light data `[Sourced §20.2/§20.5]`); OpenGL Y+ convention for
  Godot, RG channels used `[Sourced §20.12]`.
- Pixel discipline: normal detail at sub-cluster scale fights the texel grid and shimmers; keep normal features ≥
  cluster size, strength low, and re-check Nearest/minification behaviour in engine `[Proposal]`.
- Never route normal generation through deleted tools (spritefusion, Laigter — deleted `[Canon]`). Data textures never
  go through colour-managed paint/export (tools/krita.md [local]).

### 11.3 Roughness/metallic
Material-family constants (30 §5) by default; painted roughness variation is a PBR-workflow habit that mostly fights
the flat pixel read at this density. Exception: wet corruption, polished threshold, metal wear — briefed, captured,
recorded `[Proposal]`.

## 12. Trim sheets and atlas sharing for the town kit
Trim-sheet method `[Sourced §20.14]`: one sheet of horizontal strips, each tiling along U, divided into proportional
bands; meshes UV onto strips; texturing becomes UV placement; one material across many meshes cuts texture memory and
draw calls; plan strips from the blockout's recurring details before painting; lock density before laying out strips;
snap strip heights to powers of two; pad between strips.

### 12.1 Briarford town-kit sheet plan [Proposal — prove on house]
One **trim sheet** 256² (04 kit size) + one **prop atlas** 256² + tiling fields as needed. Starting strip layout at 64
px/m candidate (256 px = 4 m; strip height in texels = world height × 64):

```text
TRIM tex_briar_trim_256 (tiles along U)
 64px  stone base course        (1.00 m band: plinth/foundation)
 48px  plaster field w/ timber  (0.75 m: wall band between beams)
 32px  roof edge / eave shadow  (0.50 m)
 32px  beam / lintel timber     (0.50 m, grain along U)
 32px  shingle row band         (0.50 m)
 16px  trim moulding / sill     (0.25 m)
 16px  step nosing / worn edge  (0.25 m)
 16px  neutral / repair patch   (spare band, late fixes)
ATLAS tex_briar_props_256 (clamp, cells + padding)
  heraldry cell (navy + ONE small red cross — the only cross source)
  sign faces, door furniture, lamp, crate/barrel faces, window unit
```

Strip heights are proposals to validate against the actual house model dimensions; if the house proves different
bands, change the sheet once, for the whole kit, before mass mapping — re-laying UVs later is the expensive rework
trim sheets exist to avoid `[Sourced §20.14]`.

### 12.2 Mapping rules
- Snap island V to strip boundaries; slide/scale along U freely (tiling hides repetition); never stretch V across a
  strip boundary `[Sourced §20.14]`.
- Same strip layout across regional variants (West/South/East/North/ Center families, 30 §4.3) so materials swap
  without UV changes; region identity changes ramp/pattern inside identical bands `[Proposal, after §20.14]`.
- Padding between strips + dilation (§4.4); critical clusters off strip edges. Atlas cells grouped by family,
  consistent orientation for grain.
- One shared material per sheet (41 shared master materials); per-asset material copies are future inconsistency with
  a delay (30 §5.2).

### 12.3 The banner rule (consistency made physical)
Every Briarford banner/flag/heraldic cloth maps to the **same atlas heraldry cell** (or a recorded variant cell: plain
navy, navy+cross, weathered navy+cross). No agent paints a new cross. Variants differ by cell choice + wear layer +
cloth geometry, never by redrawn heraldry. QC: line-up capture of all banner props together (§13) — any cross that
differs in size/position/colour fails the batch `[Proposal, Canon law]`.

### 12.4 Regional re-ramp variants
Paint pattern in value steps; produce regional variants by re-ramping (palette swap) the same sheet, then hand-adjust
story marks. Dead Cells' greyscale→gradient-map precedent `[Sourced §20.5]`, adapted: Eclipsia variants must still
pass colour law + proof sheet per region, and silhouette/architecture must differ too (30 §4.3 — recolour alone reads
as reskin).

## 13. Consistency system across the whole kit
### 13.1 The five shared artefacts [Proposal]
1. **Palette file** (versioned, 04/30) — only colour source.
2. **Trim sheet + prop atlas** (§12) — only pattern/heraldry source.
3. **Layer recipe + names** (§9.1) — same stack every asset.
4. **Style proof sheet** (§13.2) — the visual reference every capture is judged beside.
5. **Material families** (30 §5) — shared materials, no copies.

An asset made without all five is not "in style by talent"; it is unverifiable. Parallel agents stay consistent by
sharing artefacts, not by reading each other's minds.

### 13.2 Style proof sheet
A single Blazium test scene + captured sheet containing: well, stairs, house corner (wall/roof/beam/window), banner
prop, crate, lamp, ground tile, Elyra-height reference, each labelled with density/palette version. Every new texture
is captured *in this scene* before it is captured in the town. Proof sheet updates only by recorded decision (new
palette version, density lock, sheet revision) with before/after captures `[Proposal, after 30 §9.3 line-up]`.

### 13.3 Unification pass (when drift is found)
Cheapest first (30 §9.4 mechanism): shared light check → palette remap → trim/atlas remap → repaint layer → remodel.
Fix the shared artefact, not each asset: if three banners drifted, the heraldry cell or its mapping rule is wrong.
Record the ruling where the next agent will find it (ticket + manifest + this file via coordinator) `[Proposal]`.

### 13.4 Batch discipline for parallel agents
- One agent owns a sheet revision at a time; others map to the frozen revision. Sheet changes mid-batch invalidate
  mappings — version the sheet (§16.3) and announce in the digest.
- New material family/strip/cell = proposal with proof capture, not a silent addition. Kit grows by decision, not
  accretion.

## 14. Phone-zoom proof
The only zoom that matters is gameplay zoom on a phone-sized frame, mobile-only Android `[Canon]`. Blender/Krita
close-ups are not proof.

Proof set per asset/batch `[Proposal]`:
1. Blazium capture in proof scene (§13.2), gameplay camera, phone resolution/aspect, neutral midday state.
2. Same, night/interior state (24 states): emissive, value separation, no double-darkened AO.
3. Moving-camera pass: shimmer/crawl check on ground, roofs, trim strips (Nearest vs Nearest-with-mipmaps behaviour is
04's decision; this file reports shimmer evidence to 04, does not re-decide).
4. Greyscale version: ground/wall/actor separation, volume planes (§3.4), pattern-vs-plane contrast.
5. 25% shrink: silhouette + accent read; heraldry cross still small and single; reserved colours still scarce.
6. Line-up: asset beside proof-sheet references + same-family assets (all banners together, all crates together).
7. Device proof where the gate requires it (08/29/52 own device tiers and performance; texture proof on device is `NOT
RUN` until run on the POCO X6 Pro test target or successor [local]).

Fail examples that must be caught here, not by Neonyne: texels visibly larger/smaller than neighbours; pattern merging
into ground; purple/red/ white outside canon; cross duplicated/mirrored; AO blob under prop; emissive blowing out at
night; shimmering roof field.

## 15. House worked-example plan (next job)
The texture-less house model test is the proving asset for this whole file. Plan `[Proposal]`; each step records
PASS/FAIL/NOT RUN:

1. **Inspect model**: dimensions, material regions, seam/edge state, silhouette at gameplay zoom untextured (§3.4
volume check). Record wall height/storey vs Elyra anchor.
2. **Density test contribution**: house wall is a 04 density-test surface (32/64/128 equivalents) — paint *one* wall
band at candidate 64 first, capture, and only then commit the kit. Do not paint the whole house three times; paint the
test band, decide with 04, then produce.
3. **Sheet draft**: derive trim strips from actual house bands (§12.1 starting layout adjusted to measured heights);
paint trim sheet + heraldry/atlas cells needed by house (window, door furniture).
4. **UV house to sheet**: walls→plaster/stone strips, beams→timber strip, roof→shingle band + tiling field if needed,
foundation→stone course. Checker proof beside well/stairs.
5. **PAWS bake** AO (+curvature if eaves/steps need edge wear) under Xvfb; verify real PNGs (LFS trap, §8.4).
6. **Ucupaint stack** per §9.1 on house + sheet; GUI-stroke gate (§6.3.7) recorded on first session. Krita touch-up
for clusters/seams.
7. **Wear**: maintained-village level 1 (30): base splash, threshold polish, one story mark (repair/patch), no
corruption, no purple, roof desaturated slate/thatch (never red/white) `[Canon/30]`.
8. **Emissive**: window warm mask; day+night captures (§11.1).
9. **Proof set** (§14) in proof scene + street context; independent QC; Neonyne look verdict gate for identity/style
(process `[Canon]`).
10. **Record**: what density/cluster sizes/strip heights the capture actually supports; update §7.2/§12.1 proposals
via coordinator; freeze sheet v1 for town kit or iterate house before kit mass production. House PASS does not auto-
pass the kit; kit line-up (§13) is its own gate.

Exit criteria: house reads as volume (not cut-out), texels match references, palette colour-count clean, canon law
clean, night readable, no shimmer in moving pass, sources (`.blend` stack + `.kra` + bakes + palette version) in
manifest (§16).

## 16. File naming, versioning, interface to 41
41 owns naming contract, folders, manifest, budgets, import validation. Interface duties for texture makers
`[Proposal, after 41]`:

### 16.1 Names (41 §3.1 form)
```text
tex_briar_trim_256.png        tex_briar_props_256.png
tex_briar_plaster_tile_256.png tex_briar_house_a_256.png (unique only if justified)
tex_briar_trim_256_emissive.png / _ao.png / _normal.png (only if briefed)
mat_briar_trim / mat_briar_props (shared materials, Blender name = Godot name)
```

Lowercase snake_case, no version numbers in asset names (version in git/manifest), no `.001` suffixes (41). Layer
names per §9.1; `.kra` source shares the PNG basename.

### 16.2 Sources kept
`.blend` with Ucupaint stack, `.kra` touch-up sources, PAWS bake settings + mask PNGs, palette file version, proof
captures. Flattened PNG/GLB are regenerated outputs, never the only copy (41 §0). CC0-derived material (if any)
follows 04 §E licence log — hand-painted default needs no CC0.

### 16.3 Versioning
Palette, trim sheet, atlas, and proof sheet carry versions in manifest (`briarford_palette_v1`, `tex_briar_trim_256`
rev in manifest). Changing a shared artefact = new version + line-up recapture + digest note; assets mapped to old
revision are listed, not silently assumed compatible. Export overwrites use versioned filenames first, hash
before/after when replacing approved work (Krita trap, §9.5) `[Proposal]`.

### 16.4 Budgets interface (link only)
Draw calls ≤120 worst view, tris ≤250k, hero atlas 256² (512 only on proof), lossless small pixel atlases / ASTC large
tiling, gltfpack only `-noq -kn -km`, no Draco/meshopt/quant/KTX2 `[Proposal via BOUNDARIES/41]`. Texture makers
contribute by sharing sheets/materials (§12) and not inventing per-asset textures; budget tables live in 41/52.

## 17. QC gates — PASS / FAIL / NOT RUN / BLOCKED
Independent QC for proof claims; makers never self-QC `[Canon process]`. Neonyne look/identity verdict remains
Neonyne's gate.

| Gate | Check | Status at writing |
|---|---|---|
| G1 Inputs | brief, families, wear level, class, palette version (§3.1) | per ticket |
| G2 UV/checker | density set, square checker, seams hidden, padding (§4) | NOT RUN (house) |
| G3 Bake masks | PAWS Xvfb bake, real PNGs, masks sane (§8.4) | PASS route [local]; house NOT RUN |
| G4 Ucupaint GUI | stroke/save/reopen/Closest test (§6.3.7) | NOT RUN [local] |
| G5 Value/volume | greyscale planes, 25% shrink, pattern<plane (§3.4/§7) | NOT RUN |
| G6 Palette/canon | colour count ⊆ palette; white/purple/red/navy law; one cross (§6.1) | NOT RUN |
| G7 Clusters | no orphan confetti, no banding/pillow, noise budget (§7) | NOT RUN |
| G8 Day/night | emissive + AO strength, rotate test (§8.2/§11) | NOT RUN |
| G9 Phone proof | §14 full set incl. moving shimmer + line-up | NOT RUN |
| G10 Pipeline | 41 validator layers, naming, manifest, sources (§16) | NOT RUN |
| G11 Device | on-device texture/perf proof (08/29/52) | NOT RUN |

A texture is **candidate** until G1–G10 pass; **production** only with maker conformance checks + proof captures + Neonyne look verdict (no independent art-QC gate, Neonyne 2026-12-27; 58 §11A). Deterministic validator/proof re-runs may be independent. Placeholder/greybox
presented as progress is banned `[Canon]`.

## 18. Character vs prop differences (summary only)
02 owns character modelling, 31 character design, 30 cast family. Texture deltas `[Proposal]`:
- Characters are unique textures (no trim sharing for body/face); density tier question (shared world tier vs hero
  tier) is 04/30/41's open decision — do not mass-produce cast textures before the Elyra line-up capture decides it
  `[Verify via 41]`.
- Face/hands may carry documented density exceptions; seams hide at hairline, jaw underside, garment joins; mirrored
  face painting banned where asymmetry/identity lives (Elyra red eyes/gems, gold halo/ear units, purple scarf/lining,
  black armour dress/cloak, white bob/shards `[Canon identity]` — shards are separate geometry/material, never painted
  onto the body texture).
- Wear on characters is story (damage, corruption creep) with canon colour law at maximum strictness; NPCs never
  borrow Elyra's white+purple+red+black/gold combination (30 §4.1).
- Animation deformation stretches clusters at joints: paint joint regions calmer, test in pose/animation captures, not
  only T-pose `[Proposal]`.
- Props/kit share sheets; characters share palette + ramp method + proof line-up. Consistency mechanism differs,
  standard does not.

## 19. Anti-patterns and open decisions
### 19.1 Anti-patterns (instant review flags)
- Painting detail before value block-in; judging at 8× zoom only.
- Per-asset unique texture + invented palette for ordinary kit pieces.
- Hand-redrawing heraldry; second red cross; red roof/door; purple decoration in plaza; white stone masses.
- Soft brushes, AA selections, opacity-blend colour invention, JPEG, Linear interpolation anywhere in the chain (04
  crisp chain).
- Raw noise/generated layers shipped; orphan-texel confetti; pillow shading; banding; uniform speckle foliage (tree
  failure).
- Full-strength AO multiplied into albedo; baked sun/cast shadow/ground blob; sunset albedo.
- PAWS bake via `blender -b` reported as failure/bug; LFS pointer PNGs painted over; bake at 4× then smooth-downscale.
- Material Maker as default route (demoted, headless NOT RUN [local]); any deleted tool (LibreSprite, pixfix,
  spritefusion, Pixelorama, Laigter, Tiled…) proposed as route `[Canon]`.
- Normal/roughness maps added by habit without capture proof (41).
- Flattened PNG edited as source; `.blend` stack discarded; sources only on scratch paths.
- Claiming final from Blender viewport; maker self-QC; NOT RUN gates reported as PASS.

### 19.2 Open decisions [Verify]
1. Density lock 32/64/128 and character tier (04/30/41) — house test band (§15.2) is evidence, not the decision alone.
2. Nearest vs Nearest-with-mipmaps (04) — shimmer evidence from §14.3.
3. AO shipped as map vs capped albedo multiply; material contract (24/41) — house day/night/rotate test (§8.2).
4. Normal maps adoption scope (30/41) — exception captures (§11.2).
5. Outline option A/B/C (30 §3.3) — texture edge rules adapt (§7.4).
6. Ucupaint GUI strokes under Xvfb (G4) — first house session.
7. Trim strip heights vs real house dimensions (§12.1) — measure, then freeze sheet v1.
8. Camera pitch −30° vs −35.264° (50/01 via BOUNDARIES) — proof captures must state pitch used; texture read may
differ between them.
9. tools/krita.md stale LibreSprite line — coordinator fix (flagged §9.5, not edited here).

## 20. Sources (verbatim URLs only)
URLs copied verbatim from search results during research (2026-12-27). Secondary summaries are labelled; claims taken
are limited accordingly.

### 20.1 Alabaster Dawn / CrossCode
- https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- https://www.gamespot.com/articles/one-of-the-most-stunning-looking-games-of-the-year-launches-in-may/1100-6539305/
- https://powerupgaming.co.uk/2026/05/12/alabaster-dawn-early-access-review/

### 20.2 Eastward
- https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures
- https://www.gamedeveloper.com/business/road-to-the-igf-pixpil-s-i-eastward-i-

### 20.3 Octopath / HD-2D
- https://www.unrealengine.com/spotlights/octopath-traveler-s-hd-2d-art-style-and-story-make-for-a-jrpg-dream-come-
  true
- https://www.unrealengine.com/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-
  hd-2d-style

### 20.4 Hyper Light Drifter / Unsighted (secondary analyses/reviews)
- https://designbycurio.com/learn/hyper-light-drifter-2016
- https://www.rpgsite.net/review/11806-unsighted-review

### 20.5 Dead Cells
- https://80.lv/articles/interview-with-the-developers-of-dead-cells?amp=1
- https://teemo.dev/game-design/dead-cells/systems/art-direction-and-visual-language/

### 20.6 Pixel clusters / palette craft
- https://pixeli.pebbly.space/knowledge/rules/11-clusters-and-noise
- https://antsee.art/blog/clusters-not-confetti
- https://pixeli.pebbly.space/knowledge/rules/65-ground-rocks-grass

### 20.7 Valheim
- https://www.valheim.com/faq/
- https://hindi3.sportskeeda.com/esports/news-the-story-deathsquitoes-rule-cool-valheim-s-journey-robin-eyre-art-
  director-creative-lead-sportskeeda-exclusive

### 20.8 TexTools / Mio3 UV
- https://www.renderhjs.net/textools/blender/
- https://github.com/franMarz/TexTools-Blender
- https://extensions.Blender.org/add-ons/mio3-uv/

### 20.9 Ucupaint
- https://ucupumar.github.io/ucupaint-wiki/layer/
- https://www.creative3dart.com/post/ucupaint-blender-texture-painting-addon

### 20.10 Hand-painted / stylised texture stack (calibration, not targets)
- https://docs.mint.gg/guides/stylized-hand-painted-3d-textures-and-pbr-material-workflow-guide
- https://seemerce.com/en/learn/motion-video/three-d-and-blender/texturing/painting-textures/
- https://trify3d.com/blog/how-to-make-textures-for-3d-models

### 20.11 PAWS Bakery
- https://extensions.blender.org/add-ons/paws-bakery/
- https://github.com/pawsgineer/b3d_paws_bakery
- https://pawsgineer.itch.io/paws-bakery

### 20.12 Godot material (AO/emission/normal behaviour)
- https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html

### 20.13 Krita pixel / wrap-around
- https://playermotion.games/lessons/ztgc-11-pixel-art-sprites/08-make-a-seamless-ground-tile
- https://docs.krita.org/en/reference_manual/brushes/brush_engines/pixel_brush_engine.html
- https://skillmd.com/skills/kevinzhow/rungic-krita-pixel-art

### 20.14 Trim sheets / atlases
- https://3dtexel.com/trim-sheets-texture-atlases-the-game-environment-workflow/
- https://thedevloot.com/blog/trim-sheets-explained-texture-game-environments
- https://docs.mint.gg/guides/game-art-trim-sheets-modular-environments-uv-mapping-and-glb-workflow-guide

### 20.15 Local playbooks (owners linked, not duplicated)
- `BOUNDARIES.md`, `04-pixel-textures-3d.md`, `30-art-direction-bible.md`, `41-asset-pipeline-import-validation.md`,
  `44-how-to-research-game-dev.md`, `tools/krita.md`, `tools/blender-addons.md` (same folder).

## 21. Checklists (copy into tickets)
### 21.1 Maker — per texture
- [ ] Plan + class (tiling/trim/atlas/unique) + wear level + palette version
- [ ] UV seams/orientation/density checker beside reference; padding plan
- [ ] PAWS masks baked Xvfb, real PNGs verified, settings recorded
- [ ] Ucupaint stack named per §9.1, Closest layers, hard brush, ramp only
- [ ] Value block-in greyscale pass before detail; volume rule §3.4
- [ ] Clusters ≥2–3 texels, no orphans/banding/pillow/noise confetti
- [ ] Grime AO-led, edge wear touch-led, ≤3 story marks, heraldry from cell
- [ ] Canon law: white/purple/red/navy, one cross, no plaza corruption
- [ ] Emissive/normal only if briefed; day + night + rotate checks
- [ ] Krita touch-up `.kra` kept; colour count ⊆ palette; tiling 2×2/3×3
- [ ] Flatten/export per 41 naming/manifest; sources kept; candidate label

### 21.2 Maker conformance check — per asset/batch (no art-QC gate; 58 §11A)
- [ ] Proof set §14 complete (day/night/moving/greyscale/shrink/line-up)
- [ ] Texel size matches proof sheet; no density drift; seams invisible
- [ ] Banner/heraldry line-up identical cross; reserved colours scarce
- [ ] AO capped, no baked sun/blob; emissive night-balanced, day-sane
- [ ] 41 validator + manifest + sources verified; gates G1–G11 recorded
PASS/FAIL/NOT RUN honestly; production only on maker PASS + Neonyne look verdict
