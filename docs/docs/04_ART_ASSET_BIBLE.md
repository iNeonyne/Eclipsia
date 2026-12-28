# Eclipsia — Art & Asset Bible

> **Master directive pointer (2026-12-27):** the canonical primary
> directive is `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript). Read it
> before Eclipsia work. Priorities (master §16): Foundation > Core
> gameplay > World construction > Chapter 1 > Polish. Validation is
> reported honestly as `PASS` / `FAIL` / `NOT RUN` / `BLOCKED`.
> Improvement system (master §10): `IMPROVEMENT_BACKLOG.md`,
> `IMPROVEMENT_LOG.md`, `RESEARCH_LIBRARY.md`, `TECHNICAL_DEBT.md`,
> `KNOWN_ISSUES.md` in `~/workspace/Eclipsia-Godot/docs/`.
> `~/workspace/ruinlight-design/gdd-canon.md` remains story/design
> truth and wins on story/design conflict (incl. canon §32
> shard-identity law over master §7 generalities).
>
> **Superseded where they conflict with the master directive**
> (labelled, not rewritten — lore/story content below is unchanged):
> Unity / stock-Godot as production engine or build route (history
> only; the `05_TECHNICAL_DESIGN_UNITY.md` filename is legacy);
> hourly/routine GitHub upload and any standing pre-approval to push
> (now: local source of truth, GitHub `iNeonyne/Eclipsia` milestone
> mirror only, explicit Neonyne approval for **every**
> push/PR/merge/release/APK upload/distribution, never force-push);
> screenshot cadence to Neonyne (now: internal capture/inspection in
> the real Blazium renderer is mandatory for visual work, screenshots
> sent to Neonyne **only when Neonyne asks**, never mock/PIL/concept
> substitutes); archive-instead-of-delete for non-needed material
> (now: delete non-needed, hash/reference-verified and reported;
> licence-provenance/canon-history records kept labelled historical;
> canon/unique source never deleted unless Neonyne names it);
> 256 PPU as a literal Unity setting (now: visual-density intent
> translated into Blazium texture resolution/sprite scale/camera
> zoom/pixel density); linear-with-branches structure (open world,
> canon §30). Standing gates unchanged: publish/send/spend,
> canon/identity, listening/device verdicts and resume-after-stop
> need Neonyne's explicit go; asset-final = independent QC, makers
> never self-QC; Chapter 1 fully made before later chapters.
> Master §4 lore-doc names are mapped to existing canon/handoff docs
> in the pointer table in the handoff `README.md` — do not create
> duplicate LORE/WORLD_HISTORY/etc. files.


> **Authority:** Neonyne's latest decisions, then
> `~/workspace/ruinlight-design/gdd-canon.md` (§26 Elyra identity, §27
> crystal forms), then this doc. Canon wins on any conflict; this doc
> never changes identity or canon. Labels: **Confirmed** = canon /
> Neonyne decision; **Working-canon proposal** = authorised, revisable;
> **Unresolved** = do not invent. Live asset status is recorded in
> `~/workspace/ruinlight-design/PROGRESS.md` and the Chapter 1 QC docs
> (`~/workspace/ruinlight-design/chapter1-assets/`); §9 below is a
> snapshot pointing there, not a second ledger.
>
> **Production context:** Blazium Engine 0.9.149 + GDScript (canon §34, 2026-12-27;
> MIT Godot fork, Godot 4.8 line; supersedes same-day Godot 4.8 §33
> and Unity + C#), project `~/workspace/Eclipsia-Godot` (legacy folder
> name; `project.godot` opens unchanged, `project.blazium` conversion
> is a toolchain step)
> (repo `iNeonyne/Eclipsia`), isometric dimetric camera for now
> (side camera parked: no side/profile art or transitions in current
> scope). Unity/Godot material and proof are reference/history only;
> Blazium proof is re-earned, not inherited (Gate 1A 0/2, Chapter 1
> not ready, device NOT RUN).
> Building is authorised under coordinator tickets;
> publishing/sending an APK needs Neonyne's explicit go each time.
> Gate 1A is split: **1A-Greybox** (playable proof) then
> **1A-Production** (production art/audio, placeholder inventory zero,
> POCO verdict). Gate 1A is **not passed**.

## 1. Status words — candidate vs final honesty

Never blur these, in docs, filenames, screenshots, or chat:

- **Placeholder:** test-only, labelled wherever shown, inventory-tracked.
  **No new placeholders** (Neonyne, 2026-12-26) except explicitly
  authorised greybox/form tests. Placeholders never ship in or define
  1A-Production and never enter the Final Assets Space.
- **Candidate / production candidate / final-candidate:** integrated or
  QC-passed at asset level, but independent-QC promotion (below) not
  yet complete. A candidate is not final, however good it looks.
- **Production:** approved direction, integrated.
- **Final (strictly-final):** independent QC pass — checker ≠ maker —
  covering Consistency side-by-side + measured QC rubric + in-engine
  Playtest (sorting/collision/readability in context), plus device
  proof **where applicable** (touch/HUD, audio mix/speaker, VFX/combat
  perf/telegraphs, animation feel, streaming/thermal). Static
  props/tiles with editor playtest at phone resolution + sorting
  walk-test owe no per-asset device proof; POCO remains the
  scene/Gate 1A-Production gate. **No Neonyne verdict is awaited**
  (gate removed 2026-12-26); Neonyne is informed and may reject/reopen.
  Publish/APK, spend, delete, canon/identity remain Neonyne gates.
  Only strictly-final assets enter the Eclipsia Final Assets Space
  (`ruinlight-final-assets`, dark theme); placeholders, replaced sets,
  and source/tool files stay out.
  **Strictly-final count is currently 10** (2026-12-26 regrade, §9:
  the HD-10 props); the old
  pre-restart Final Assets catalog is frozen history, not current.
  All pre-restart asset collections were deleted by Neonyne
  (recoverable trash) — never restore, reuse, or present them as
  current.
- Every image shown to Neonyne is labelled concept / mock / contact
  sheet / in-game screenshot, placeholder or candidate/production,
  local or published (builds).

## 2. Art direction — detailed HD-2D environments and pixel-art characters

**Approved visual target (Neonyne, 2026-12-28):** Eclipsia uses an isometric HD-2D presentation: richly detailed 3D environments with pixel-art-aware materials, lighting and surface treatment, combined with traditional, highly detailed 2D pixel-art character sprites. Elyra and the character cast are not to be silently converted into 3D character models. The supplied manor/courtyard and timber-framed building references continue to define the desired craft, density, architectural complexity, material rendering, lighting and environmental composition; they are visual references, not assets to copy.

The previous simplified/chunky interpretation is not the target. New work must not look like basic low-detail sprites enlarged to fit a high-resolution canvas, nor like generic smooth 3D assets with a pixel filter applied. Eclipsia should feel like a cohesive, richly illustrated HD-2D world: detailed at native asset scale, readable at gameplay scale, and consistent across 3D architecture/terrain, 2D characters, vegetation, props, effects and UI. The approved target is a direction, not evidence that the final renderer, animation pipeline or Android budget has passed.

### 2.1 Core visual principles

- **High-detail pixel craft:** deliberate pixel clusters, controlled ramps, clean edges, purposeful highlights, material-specific texture, and carefully shaped silhouettes. Detail must be authored, not produced by noise, random speckles, blur, or automatic upscaling.
- **Dimensional pixel-art construction:** use authored top/front/side planes, thickness, stepped shading, deliberate pixel clusters, occlusion and carefully placed highlights for 2D sprites and pixel-art assets. For 3D environment geometry, preserve crisp pixel-art material treatment, deliberate texel density, stable lighting and controlled shading; do not rely on a post-process filter to manufacture the style.
- **Architectural richness:** buildings have believable structure, varied silhouettes, layered roof forms, visible support systems, deep-set openings, foundations, balconies, stairs, chimneys, drainage, and purposeful ornament. Complexity must remain structurally plausible.
- **Material readability:** stone, timber, plaster, roof tile, metal, glass, soil, foliage, cloth, and water each need distinct value structure, edge treatment, texture scale, and highlight behavior.
- **Layered composition:** foreground, playable midground, architecture, and background create depth. Every layer must support navigation and focal hierarchy rather than compete for attention.
- **Natural density:** environments feel inhabited and ecologically coherent through clusters, growth patterns, paths, wear, and purposeful clutter. Avoid evenly distributed decoration and random prop scatter.
- **Atmospheric light:** warm interior illumination, consistent directional light, contact shadows, ambient shading, and restrained atmospheric effects give spaces depth. Lighting must not destroy pixel clarity or gameplay contrast.
- **Gameplay readability:** detail is subordinate to silhouettes, routes, interactables, enemy telegraphs, and player readability at the actual phone gameplay scale.

### 2.2 Architecture and buildings

Buildings are designed as complete architectural objects, not flat facades with decorative details pasted on.

- Establish a distinctive silhouette before adding surface detail. Use varied heights, roof pitches, gables, dormers, chimneys, towers, extensions, and roof intersections where appropriate to the building's purpose and culture.
- Roofs need coherent construction: clear ridge and eave lines, believable thickness, tile or shingle direction that follows each roof plane, controlled variation, edge caps, flashing or trim where appropriate, and consistent light/shadow logic. Avoid noisy repeated marks and random bright pixels.
- Walls need readable construction systems: timber framing that appears load-bearing, stone foundations and piers, plaster or masonry infill, corner treatment, lintels, sills, braces, and believable transitions between materials.
- Windows and doors must have depth: recesses, frames, sills, shutters or glazing, interior darkness or warm light, thresholds, hinges/handles where visible, and clear opening geometry.
- Add balconies, stairs, railings, porches, awnings, gutters, downpipes, signs, lamps, benches, barrels, and other details only where they make architectural or narrative sense.
- Give each building a clear use, local identity, construction logic, and relationship to its street or landscape. A home, workshop, inn, shrine, storehouse, and civic building should not be the same shell with different props.
- Build modular components where reuse helps production, but avoid obvious copy-paste repetition. Vary rooflines, footprint, height, materials, openings, wear, and attached structures.
- Inspect the complete building from the intended isometric camera. Ensure roof, walls, entrances, foundation, and ground contact read as one coherent object.

### 2.3 Terrain, gardens, and natural environments

Environment art must reach the same craft standard as architecture. The first supplied reference is especially important because the building, courtyard, paths, plants, rocks, fences, and lighting read as one designed place.

- Construct ground from material regions and natural transitions, not a single flat fill or a repeated tile carpet.
- Use deliberate paths, paving, worn edges, soil variation, grass clumps, moss, roots, stones, drainage, and ground-cover transitions to explain how a place formed and is used.
- Vegetation needs identifiable structure and varied silhouettes: trunks, branches, leaf masses, shrubs, vines, grasses, flowers, and ground cover should have species-appropriate growth patterns and controlled cluster shapes.
- Plants should grow from plausible locations, follow surfaces, respond to light and moisture, and interact with walls, roofs, fences, and paths. Vines attach and climb; they do not appear as disconnected green blobs.
- Use layered foliage and occlusion to create depth, but preserve entrances, paths, interactables, and important architectural features.
- Design gardens, courtyards, forests, ruins, and roads as compositions with focal points, secondary details, negative space, and navigable routes.
- Rocks, roots, debris, flowers, and props must be grounded with contact shadows and consistent scale. Avoid floating objects and decoration that hides weak terrain construction.
- Cities and settlements need street hierarchy, districts, public spaces, service routes, water/drainage logic, entrances, and culturally coherent building patterns. Avoid repetitive grids and random building placement.

### 2.4 Lighting, depth, and presentation

- Establish one coherent world-light direction and lighting model for each scene. Apply it consistently to 3D roofs, walls, foliage, props and ground, and ensure 2D character sprites receive compatible pixel-art-aware highlights and shadows.
- Use strong but controlled contact shadows beneath buildings, objects, foliage clusters, balconies, roof overhangs and characters; avoid sprite grounding that makes the 2D cast appear flat or detached.
- Warm window and doorway light should imply occupied interiors and create focal points without washing out nearby materials.
- Separate materials through value grouping, hue shifts, texture, edge highlights, and shadow color—not outlines alone.
- Use ambient shading, 2D lights, particles, fog, weather, and shaders only where they reinforce the scene. Test performance and pixel stability on Android.
- Compose against an appropriate environment background. Black transparency previews alone are not sufficient for judging an asset.
- Keep foreground detail subordinate to the playable route and focal architecture. Avoid equal contrast and detail everywhere.

### 2.5 Pixel-density and detail discipline

The existing 256 PPU world-space standard in §6 remains binding for newly authored 2D world-space pixel art, including character sprites and applicable 2D assets. It does not define 3D mesh scale or texture resolution, and it does not automatically create high-quality art.

- Author directly at the intended 256 PPU pixel grid and declared world dimensions. Do not upscale low-resolution artwork and call it high detail.
- Use deliberate pixel clusters and controlled palette ramps. Avoid pseudo-pixel artwork with blended edges, off-grid texture, noisy dithering, or inconsistent cluster scale.
- Keep texture frequency appropriate to the material and viewing distance. Roof tiles, stone blocks, timber grain, leaves, and grass need different cluster sizes and rhythms.
- Preserve crisp edges and point filtering. No accidental smoothing, mipmaps, lossy compression, alpha fringe, or resampling.
- Detail must survive at native asset resolution but remain legible at gameplay scale. Remove detail that becomes noise or merges into critical silhouettes.
- Do not increase pixel density or file dimensions as a substitute for design, construction, or material definition.

### 2.6 Style consistency across the whole game

This is a game-wide art direction, not a building-only treatment. Apply the same craft principles to Elyra, NPCs, enemies, bosses, weapons, crystal shards, VFX, interiors, cities, forests, ruins, props, and world landmarks.

- Maintain the existing locked Elyra identity and all canon-specific character rules in §3 and §5.
- Maintain palette semantics in §4. The new references do not authorize navy roofs, decorative red masses, purple crystal colors, or other violations of gameplay color language. Region-specific material palettes must remain compatible with canon.
- Characters and interactive objects must remain readable against the richer environments. Use value separation, controlled detail, silhouette clarity, and selective contrast.
- Effects must share the same pixel craft and lighting logic while retaining their established gameplay color meanings.
- UI may have its own screen-space scale and rendering rules, but must feel like part of the same visual world.
- Avoid a mismatch where buildings are richly detailed but terrain, vegetation, characters, or props remain simplistic. Establish quality benchmarks for all major asset families before mass production.

### 2.7 Visual benchmark and production gate

Before mass-producing new buildings or environment assets, create and review three benchmark pieces:

1. **Architecture benchmark:** one exceptional, complete rural/town building with complex but believable roof geometry, detailed walls, deep openings, foundation, and coherent ground contact.
2. **Environment benchmark:** one complete courtyard, garden, or forest-edge scene containing terrain transitions, paths, vegetation, rocks, props, architecture, lighting, and foreground/background layers.
3. **Character benchmark:** Elyra or an already approved character asset rendered in the same visual family, preserving the locked identity and required animation/consistency rules.

Review each benchmark at native asset resolution, actual gameplay camera scale, and in a representative scene with HUD/touch controls where relevant. Compare silhouettes, detail density, palette, materials, lighting, pixel clusters, sorting, and readability side by side.

Do not approve production batches until the independent reviewer confirms that all three benchmarks belong to one coherent Eclipsia style family. Reject assets that are merely detailed but poorly constructed, noisy, inconsistent, or unreadable.

### 2.8 Reference use and originality

The two user-supplied images are the primary visual-quality references for this direction: (1) the lush stone manor/courtyard with dense garden composition and warm windows; (2) the intricate multi-storey timber-framed building with complex roof sections, balconies, and detailed masonry.

Study their transferable techniques: architectural construction, material rendering, layered foliage, pixel-cluster discipline, lighting, depth, and composition. Do not trace, copy, reproduce, or use their proprietary assets. Create original Eclipsia architecture, motifs, silhouettes, and environments.

### 2.9 Production workflow

1. Inspect the relevant canon, region identity, existing assets, and approved references.
2. Produce a composition and silhouette plan before detailing.
3. Define material palette ramps, light direction, pixel scale, world dimensions, and anchors.
4. Build structural forms and large value groups first.
5. Add material definition and architectural/natural detail in deliberate passes.
6. Integrate the asset into a representative Blazium scene early; do not judge only on a transparent canvas.
7. Capture actual renderer output at native and gameplay scales.
8. Run technical validation and the measured QC rubric.
9. Obtain independent consistency review against the benchmark pieces.
10. Revise until accepted; only then expand into a batch.

Concept images, generated images, mockups, and contact sheets are not production assets. All existing candidate/final status, provenance, independent-QC, playtest, and device-proof rules in this bible remain in force.

### 2.10 HD-2D asset construction rule

The production split is intentional:
- **Environments:** use real 3D geometry for the isometric world, including buildings, terrain, major structures and depth/occlusion where appropriate. Apply authored pixel-art-aware materials, controlled texture density, coherent 3D lighting and crisp presentation. Blender is a production authoring tool for these environment kits; runtime assets must be validated in Blazium.
- **Characters:** Elyra and the character cast use traditional, detailed 2D pixel-art sprites. Do not replace the approved character presentation with 3D character models. The sprite pipeline may use rig-assisted animation, authored frame redraws or a hybrid of both, provided the final result reads as crafted pixel animation rather than filtered 3D.
- **Props and effects:** choose 2D pixel art or 3D geometry according to gameplay readability, depth, interaction and performance. Maintain one coherent style family; do not impose a blanket 2D-only or 3D-only rule.
- **Pixel density:** the 256 PPU standard applies to newly authored world-space 2D pixel art, not to 3D mesh dimensions. Define 3D texture/texel density separately and validate it at the gameplay camera scale.

Follow `docs/PIXEL_ART_PRODUCTION_BIBLE.md` for pixel craft and 2D asset acceptance; follow the Blazium/Blender environment pipeline for 3D geometry, materials, sorting and rendering. Unity/Godot-specific proof is reference/history only; Blazium proof must be earned in the current engine. Sculta is not part of the art pipeline.

Follow **docs/docs/ASSET_FILE_FORMATS_AND_EXPORT.md** for source/export formats, PNG and audio rules, sprite-sheet metadata, manifest fields, and pre-integration validation. It supplements this bible; it does not override the art, palette, 256 PPU, or final-asset gates.

Silhouettes must read at actual gameplay scale on the POCO X6 Pro 5G with HUD and touch controls present. Strong contrast; elements must not blend together. Backgrounds sit in a narrower value/saturation range than characters. Colour never carries critical information alone (pair shape/icon/motion/label); gameplay-critical shapes keep ≥3:1 local value contrast.

Concept picture/example first, then consistency/QC approval, then batch. Greybox first for maps: assets fit the proven greybox (layout, collision, sorting, camera), never before it; no random prop scatter.

## 3. Elyra — visual identity (Confirmed; C Battlefield Wanderer, hood off — do not redesign)

**C Battlefield Wanderer with hood off (Neonyne, 2026-12-26: rejected
the v3 sprite — "Yeah no" — chose C with hood off, then "Yes";
gdd-canon §26). This supersedes production v3 colder/less-gold as the
visual identity. This is the single identity definition; other docs
point here and to §26, they do not restate variants.**

- **Hood-down tattered black cloak** — hood rests down/off her head,
  never covering head, face, hair, halo or ear units.
- **Purple scarf/lining only** — purple on Elyra is limited to the
  scarf and cloak/dress lining; never crystals or effects.
- Short white bob; **red eyes/gems** (red reserved for eyes and gems,
  never the crystal/core colour). Same face and hair silhouette in
  every direction, expression, animation, concept, sprite, portrait.
  No blue/teal on Elyra herself.
- **Thin gold halo; round gold ear units.** Halo/ear units **are**
  part of this design; no gold trails.
- **Halo arc (Neonyne, 2026-12-28, LEDGER D17):** the halo starts FULL and gets more damaged/cracked as Elyra becomes more human, breaking completely at the end. Stages H0 full → H1 hairline crack → H2 cracked → H3 fractured/missing segment → H4 broken/absent (finale/epilogue); chapter mapping proposal (evidence state table), endpoints/permanence canon. Halo damage = humanity progress, story-permanent, never repaired by healing/rest — distinct from the D16 HP-based left-chassis reveal below, with which it composes orthogonally. **Halo is authored as a separate layer like the shards** (per-stage H0–H3 overlay sets synced to body dirs/actions; H4 = no halo layer), never baked per-stage into body frames; same stage = same crack pattern across directions/actions/portraits (per-character consistency holds within a stage; the stage change itself is the authored exception). Ch.1 art is H0. No halo-stage art integrated/final; look verdict Neonyne's (D3).
- **Armoured legs / thigh boots KEPT (Neonyne, 2026-12-28, LEDGER D18);** soft cloth-leg variant NOT chosen. Less arm armour + black cloth gloves with gold trim stay (D15).
- **Fighting outfit variant C direction (2026-12-28): combat gown,
  high-slit layered skirt, thigh boots, light armour, less arm
  armour; black cloth gloves with gold trim KEPT** (replaces
  skin-hands lock), consistent proportions, readable joints at
  gameplay scale. Candidate reference only: `~/workspace/imagine_media/media-generation-edit-the-first-image-keep-elyr-0-b92ef05b-18de-4000-846a-a60d31ce266f.webp` — not
  integrated, not approved as final sprite; earlier pixel sprite
  candidate rejected.
- **Pixel-sprite direction APPROVED (Neonyne, 2026-12-28, LEDGER
  D19):** `~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp` — true black, purple <15%, white hair/crystals, crimson eyes, antique gold sparse, contained silhouette, dark background; black cloth gloves gold trim, armoured legs/thigh boots, variant C combat gown. Direction approved, not final-sprite
  approval: the verdict is on the authored 256×384 true-pixel master
  (candidate in `studio/evidence/elyra-pixel-master-cycle10/`, maker
  only, QC owed, not integrated into shipping game assets). Previous
  detailed candidate FAIL by 2 artist reviews — do not use it.
- **Idle poses + black hems APPROVED (Neonyne, 2026-12-28, LEDGER
  D20):** idle poses **A regal still / B ready stance / C gentle human ALL approved** as context idles (A exploration, B combat, C dialogue) with humanity progression A→C alongside D17 halo damage; **black hems lock** (no white/grey lining). B ready stance authored first (cycle-10 pixel
  master); A regal still (exploration) and C gentle human (dialogue)
  owed to the same cell/layer/black-hems spec. Context selects the
  pose; humanity progression shifts weighting A→C as the D17 halo
  cracks (early regal/exploration → late gentle/dialogue), combat
  stays B at every halo stage. Pose×halo variant matrix:
  `studio/evidence/elyra-pixel-master-cycle10/README.md`.
- **Android cues (Neonyne, 2026-12-28, LEDGER D16; options 1+2
  combined):** at full health subtle seams, gold ear units, ring
  irises, sternum port; when hurt, left chassis damage reveal.
  **Ceramic doll option 3 NOT chosen.** Sits with variant C above,
  black cloth gloves with gold trim, white crystals never purple.
- **White floating crystal shards, separate layer** — never red,
  coral, or purple; never baked into body frames, never covering
  face or core.
- Superseded/rejected history, never for new art: production v3
  colder/less-gold, A3 Cloak Wanderer, porcelain-mourner/twin-tail,
  v2 (more gold), and the original red-core design. Existing assets
  that do not match C hood-off are replaced sets, not final assets.
- **Damage-state reveal (decided D16, art not integrated/final):**
  CAST8-03 mapping: tier 0 / full health = subtle seams, gold ear units, ring irises, sternum port; D1 (≤50% HP) = left chassis reveal begins; D2 (≤25% HP) = left chassis reveal progressed / further exposed. No D1/D2 art exists yet; selection falls back to base honestly. Look verdict remains Neonyne's (LEDGER D3).
- Any future refinement still requires concept + identity-sheet
  review (§5) before a production batch; the identity itself is locked.

**Status:** the C hood-off production sheet is a **production
candidate pending independent QC, in-engine playtest and device
proof — not final** (§1 promotion rule; not Final Assets-eligible
until it passes). New 2D sprite artwork is authored at **256 PPU** (§6); 3D environment geometry follows its separately validated scale and texel-density budgets.
The legacy v3 base (48 frames, 8 directions × idle 2 + walk 4,
96×128 cell, 48 PPU, in
`~/workspace/Eclipsia/Assets/Presentation/Production/Elyra/`) is a
replaced set under the rejected v3 identity, not current.
**Deferred completion target
(109-frame plan):** 16-direction authored idle/turnaround, run, dash,
melee/finisher, Dawnbrand charge/release/recovery, hit/heavy hit,
low-health/damage, death, interaction, remaining portraits/actions.
The 109-frame target is planned scope, not delivered content; do not
call the complete character set production/final until those frames,
identity/turnaround checks, crystal rig, and cast-wide QA pass.

**Crystal forms (gdd §27, Neonyne 2026-12-26) — placeholder art only
for now** (labelled placeholder, never Final Assets/production;
production form art follows the §5 gate like Elyra herself). Shards
visibly assemble into the weapon; morph 0.35 s (shards break apart,
orbit Elyra, reassemble); shards stay a separate rig/VFX element.
**Identity law (gdd §32, Neonyne 2026-12-27):** every form/skill/ult
shape is discrete separated white shards with visible gaps, floating
and telekinetically held — never a solid conventional blade, forged
hilt/grip or pole shaft; a still frame must show countable shards,
and forming/scattering travel must be visible, or the asset fails.

- **Dual Blades** (Radiance, Ch.1): two short white blades of 3–4
  separated shard segments with gaps at her hands, warm white-gold
  Radiance edge.
- **Sword** (Ember, Ch.2): one long white segmented blade, shard
  crossguard, floating telekinetic grip (never a physical hilt);
  Ember-orange edge glow on skills/ult only, idle blade white.
- **Scythe** (Void, Ch.4): crescent of overlapping white shard
  segments on a segmented shard shaft, Void indigo-black edge with
  white rim — never corruption purple.

## 4. Palette semantics (hard rules across all art)

Colour meaning is gameplay information. No new colour for one pose,
skill, or enemy without palette approval. Quantified HD-prop limits
(measured percentages, HSV definitions) live in
`chapter1-assets/QC-RUBRIC.md` §3/§3.1 and are binding there.

| Colour | Allowed meaning | Forbidden |
|---|---|---|
| **White** (pale lavender/grey shade steps) | All crystals: Elyra's core, floating shards, crystal weapons/effects, sanctuary crystal, crystal clusters. White is the only crystal colour. | Red/coral/purple/gold crystal masses anywhere, incl. enemy chest diamonds that read as crystals. A thin gold *edge* is tolerable only if the shard still reads white on light and dark. |
| **Purple** | (a) Corruption: black-violet, near-black core, cracks, pools, glow — visibly wrong, never cloth-flat. (b) Elyra's scarf/lining only: flat, deep, matte cloth, no glow/cracks. | Purple crystals, purple telegraphs, purple as general accent/curtain/cape/roof colour (reads as corruption); lining so large it becomes the garment's main colour. HD props (no Elyra lining): vivid purple only as corruption, otherwise ≤0.1% of opaque pixels. |
| **Red** | Elyra's eyes and gems; enemy telegraphs (coral/red fill + bright pulsing edge + shape redundancy); heraldic red cross on ink-black banners. Muted brick/terracotta roof material only, within QC-RUBRIC §3.1 limits (roof plane only, ≤35% opaque, never coral/telegraph red). | Red crystals/cores, red lining on Elyra, red capes/cloth/walls/awnings as decoration (dilutes telegraph meaning). Bright saturated red on an HD prop only as heraldic cross, ≤2% opaque. |
| **Gold** | Elyra's thin halo/round ear units (§3); sanctuary/shrine fittings; Radiance warm white-gold edge; heal/repair/sanctuary soft gold motes. | Gold outline replacing the dark-plum outline; gold crystal shards; gold trails on Elyra. |
| **Black / dark plum** | Elyra's tattered hood-down cloak and combat gown, selective outlines, corruption cores. | Pure-black masses with no value step against dark backgrounds (enemies keep a rim/value step). |
| **Warm ink-black (D14, 2026-12-28)** | Heraldic banner field + route/church signage, with red cross/accents and gold trim, within QC-RUBRIC §3.1 limits (ink field ≤10% opaque per HD prop, ≤1 ink-black banner per village prop/scene rule). Base `#262018`, cloth ramp `#211C15`–`#31291E`. | **Navy anywhere (colour-law violation)**; blue/teal on Elyra; ink roofs/awnings/walls or other decorative masses that spend the guidance signal. |

Corruption is **not an element** and stays visually distinct from
Elyra's white crystals and from Void. Enemy "cores" are corruption,
not crystals: non-crystal silhouette (cracked, organic, black-violet).
Fixed VFX colour language, never reassign: enemy telegraph coral/red;
player shards white; Radiance gold/white; Ember orange/red; Void
violet/black with white-violet core; ultimate white crystal flare
over black/dark-red dress tones; corruption black/violet rifts.
Basic attacks never outshine the ultimate; replace weak effects,
don't layer them.

## 5. Consistency — per-character and cast-wide (hard gates)

- **Per character:** same face, hair, outfit, colours, proportions
  across directions, expressions, animations, concept, sprite, and UI
  portrait. A character is one construction, not a new drawing per
  pose — reuse parts/cels; never generate poses independently and hope
  identity survives. Expressions are face-module swaps only.
- **Cast-wide:** Elyra, Nia, Maren, enemies, boss, props, and
  environment share one sprite style family — scale system, outline
  treatment, light direction, palette discipline, pixel density
  *within tier* (§6) — so nothing looks imported from another game.
  Before any cast set is called production, integrated as production,
  or added to Final Assets, compare the whole cast side by side at the
  same scale (proportions, head size, pixel density, outline, face/eye
  language, palette, light) on white, light marble, dark, and
  battlefield backgrounds, at actual size and enlarged. Sprites must
  present well on white/light screens, not only the battlefield.
- **Identity sheet before any batch:** per major character (compact
  sheet per enemy family), five exact anchors — silhouette dimensions,
  grid/cell/foot row, palette hex ramps, face-module coordinates,
  1–3 signature details + side/mirror policy — plus do-not-change vs
  allowed-variation lists. Approve the cardinal turnaround
  (S/E/N/W: height, shoulders, head, feet row, palette, handedness)
  before diagonals. Back view has no face.
- Elyra and major bosses are drawn in all 16 directions and never
  mirrored (asymmetry); mirror 9→16 only after an asymmetry audit.
  Minor enemies/NPCs may use 8 directions; the data format still
  supports 16. Painted light must not flip on mirror.
- **Maren Holt is a man (he/him)** (Neonyne correction, 2026-12-26);
  any Maren art must read male. A future post-corruption Maren variant
  (corrupted arm/hand, lost healing magic, plant/herbal healing) will
  be needed — flagged, scheduled by ticket, not silently assumed done.

## 6. Pixel density and migration (current production standard)

**New world-space production art: 256 PPU.** This applies to characters,
terrain, architecture, props, vegetation, enemies, crystal shards and
world-space VFX. A standard 2×1 world-unit ground diamond is 512×256 px.
UI layout, icons and HUD composition use independent screen-space scaling;
do not force UI canvases or screen-space atlases to 256 PPU.

| Asset class | Current rule |
|---|---|
| New world-space pixel art | 256 PPU, point filtering, no compression, no mipmaps |
| Standard 2×1 ground diamond | 512×256 px at 256 PPU |
| UI / HUD / screen-space graphics | Independent reference resolution, canvas scaling and safe-area rules; sprite PPU is not a universal UI scale |
| Existing 48 PPU assets | Legacy; preserve approved world dimensions, pivots, identity and status until controlled replacement passes review |
| Existing 128 PPU assets | Legacy; same migration requirements; no new HD exception |

- **No new 48/128 PPU production tiers or exceptions.** Existing files remain
  usable only while explicitly tracked in the asset inventory with source PPU,
  world dimensions, pivot, status, target replacement and verification.
- Re-author from source at 256 PPU. Never merely upscale a low-resolution
  export and label it high-detail. Preserve world-space size, foot-centre
  pivot, silhouette, palette semantics and animation timing.
- For each asset, calculate target source dimensions from declared world
  dimensions × 256. Where this yields non-integer frame/cell dimensions,
  resolve the shared animation-cell grid explicitly in the asset spec; do
  not silently round pivots or alter world size.
- Camera pixel mapping, orthographic size, snapping, sprite import, atlases,
  sorting, overdraw and texture memory require a coordinated Blazium migration
  and representative Android profiling. The 256 PPU decision alone is not
  proof of acceptable or unacceptable performance.
- All new pixel sprites use point filtering, no compression and no mipmaps
  unless a documented, measured exception is approved. UI may use a separate
  rendering/scaling policy appropriate to screen-space assets.

The former 48 PPU character/tile/UI/VFX tier and 128 PPU detailed-prop tier
are historical policy. They describe some existing integrated assets only;
they do not authorize new production work.
## 7. Presentation and readability gates

Every character/asset batch passes these before approval — not just on
a transparent checkerboard:

- **White, light (warm marble/off-white), and dark backgrounds, plus
  in the battlefield** at real gameplay scale with HUD and touch
  controls, actual size and enlarged. An asset that only reads on one
  background is not done. Never bare #FFFFFF behind sprites/portraits
  in game UI (white hair/crystals/cream wash out); best light
  presentation is warm marble, best overall dark ink panel + thin
  gold border. On dark, ink/teal subjects need a faint warm rim/
  backing glow (stronger for boss).
- **Binary alpha** for sprites: hard pixel edges, no semi-transparent
  fringe halos; transparency is reserved for deliberate VFX/telegraph
  fills within their budgets. Source sprites passing binary-alpha QA
  means any in-engine halo is a filter/compression/mipmap import issue.
- Silhouette test, 50%/25% shrink, grayscale, busy background, 0.7 s
  glance, colour-vision simulation, low/bright light, 16-direction
  turn check (no bob, no face on back view, no side-swap, no light
  flip).
- Telegraphs: coral/red fill with bright pulsing edge plus
  shape/pattern redundancy, drawn radius equal to true hit radius,
  never hidden under player VFX or touch zones.
- Sorting/occlusion acceptance (doc 05): behind/in-front/crossing a
  tall prop's footprint, multi-part actor grouping, foreground
  occluder fade, telegraph/VFX banding, foot-row tie stability —
  checked at gameplay scale on the POCO. An asset that sorts correctly
  only in a flat sheet is not done.

## 8. Manifest, provenance, and hygiene

Every production batch carries a manifest (one record per asset or
coherent sheet) beside its metadata; the Final Assets showcase does
not replace it. (Adapted in original wording from
`gamedev-skills-review/repo` commit `2edd54a`, Apache-2.0.)

| Field group | Fields |
|---|---|
| Identity | Stable asset ID, role/gameplay use, path, status (`planned` / `in production` / `candidate` / `production` / `final` / `replaced`), placeholder-vs-candidate-vs-final label |
| Technical | Dimensions/cell, frame/direction count, anchor (foot-centre pivot), declared PPU (256 for new world-space art, §6; legacy tier + declared world height where applicable), alpha mode (binary for sprites), filtering/compression/mipmap policy, palette/style-reference version, sorting role, collision footprint if any |
| Visual locks | Identity-sheet reference, silhouette/proportions, palette hex ramps, light direction, outline treatment, mirror policy, do-not-change list |
| Source/provenance | Kind (authored / generated / licensed / CC0-reworked), creator or tool+version, source URL/order where applicable, date, licence name/version + terms location, attribution text/placement, restrictions, edits/derivatives and by whom, prompt/reference record for generated work |
| Verification | Technical checks passed (exact size/frames, alpha present and not fully opaque, colour count within palette — HD props informational only per §6, no fake checkerboard/fringe), native-scale review, in-engine review, white/light/dark/battlefield presentation, contact-sheet review, approved by + date |

- **No manifest record, no production status.** Unknown origin,
  licence, or checks = not shippable however good it looks; "free" or
  "generated" is not a licence. Attribution/provenance survive atlas
  packing, renaming, and derivative edits; proof-of-purchase/account
  data stays out of the public repo.
- **QA is measured, not eyeballed:** repeatable size/alpha/colour
  report over the batch, plus nearest-neighbour contact sheet beside a
  native-size in-game capture. Generated "pixel art" is normalized to
  the true grid/palette first — blended pseudo-pixels and off-grid
  clusters are defects. Tile families pass a 3×3 repeat at game scale;
  UI art carries no baked functional text (runtime font); interactive
  states are separate manifest entries.
- **Drift returns to the seed:** if height/head ratio, outline,
  palette, light, ground contact, or camera angle drifts, re-derive
  from the approved identity seed; never edit a drifted derivative
  into the new reference.
- **Free assets only.** CC0 only if it fits the theme, recoloured/
  reworked; anything off-style is not used however convenient. Asset
  Store restricted files stay out of the repo (local/gitignored,
  provenance recorded). No package owns art direction, identity, or
  canon. App pipeline (one job each; paths/versions/licences in
  `tools/APPS.md`): LibreSprite for directly authored 2D sprites,
  Blazium `TileMapLayer`/`TileSet` for 2D maps (Tiled greybox/
  reference only, no importer plugin without a tool ticket),
  Inkscape icons, LMMS music, Audacity clean,
  ffmpeg capture, PIL validator/packer only. Blender is optional
  spatial reference only and must not render production assets; Sculta
  is not part of the art pipeline.
- **Preserve `.uid`/`.import` metadata**, resource paths and signal
  connections (move/rename together; never hand-edit `.godot/`
  import caches — Blazium reuses that cache name). Review scene/
  resource diffs for unrelated churn. Generated import caches and
  build outputs are never committed. Source art (identity sheets,
  layered/part sources, palette/metadata) lives apart from exported
  runtime PNGs/atlases; exports are regenerated from source, not
  hand-edited. Reusable objects are Blazium scenes/resources, not
  copy-pasted scene objects (Unity-era wording: prefabs/`.meta`/
  GUIDs). No resource/scene-streaming or tooling change without
  demonstrated need and approval.

## 9. Current asset status snapshot (2026-12-26 — verify in PROGRESS/QC docs)

Honest state; detail and newer entries win over this snapshot
(`PROGRESS.md`, `chapter1-assets/QC-*.md`, `~/workspace/Eclipsia/Docs/CH1-*.md`).
**Strictly-final = 10 (HD-10 props, regraded 2026-12-26 under the
independent-QC promotion rule, §1; QC-RUBRIC §13). Gate 1A not
passed (POCO scene gate still owed — no device proof is claimed).
Only the HD-10 below are Final Assets-eligible; adding them to the
Space is a coordinator action, not yet done in that ticket.**

| Set | Status |
|---|---|
| Elyra C Battlefield Wanderer hood-off production sheet (§3) | Production candidate, **not final**: pending independent QC + in-engine playtest + device proof; 2D pixel-art sprite, 256 PPU. Legacy v3 48-frame sheet is a replaced set (rejected identity), not current/final |
| HD props (10, incl. sanctuary shrine HD 354×512 @128 idle/resonance/secured) | **FINAL (10 kinds)**: 10/10 measured re-QC PASS (§6 HD amendment, §3.1 palette), consistency contact/in-game side-by-side, playtest sorting walk-test + Unity screenshots (historical; Blazium re-proof owed, canon §34); device not per-asset applicable (static props), POCO scene gate still owed for Gate 1A |
| HD environment/tiles/cast/enemies/boss/forms (no-placeholders + art-sweep passes) | Candidates, **FAIL final**: independent re-QC still owed, placement/wiring + variant tails open; cast/enemies/boss single south-facing pose sets (idle breath + attack lean), no 8-direction sheets or cast walk cycles; missing candidate = loud magenta + LogError, no placeholder fallback |
| PPU-48 environment set | Rejected-but-retained replaced set where unreachable; never present as final |
| UI (113 sprites) + audio | Production candidates, **FAIL final**: device-applicable proof owed (POCO touch/readability screenshot; audio speaker/headphone mix playtest) — not faked |
| VFX (all 4 sets: crystal/Dual Blades, combat/telegraphs, sanctuary/corruption, ambient) | **FAIL final grading** (re-QC #2); fix list + whole-set independent re-QC, in-engine telegraph measurement, cast side-by-side, POCO FPS/thermal owed before any set is final |
| Crystal forms | Placeholder art only (§3); HD form candidates above do not change the placeholder-only production rule until the §5 gate passes |
| Elyra android cues (LEDGER D16, options 1+2) | Decided direction 2026-12-28 (full-health subtle seams/gold ear units/ring irises/sternum port; hurt left chassis reveal; ceramic doll option 3 NOT chosen), art not integrated/final; look verdict Neonyne's (D3) |
| Elyra halo arc (LEDGER D17, H0–H4) + armoured legs (D18) | Decided 2026-12-28: FULL halo → cracks with humanity → broken/absent at end (story-permanent, never heal-repaired; separate layer like shards, H0–H3 overlay sets owed, H4 = none; beat mapping proposal); armoured legs/thigh boots kept, soft cloth-leg NOT chosen. Art not integrated/final; look verdict Neonyne's (D3) |
| Elyra pixel-sprite direction (LEDGER D19) | **Direction APPROVED 2026-12-28** (true black, purple <15%, white hair/crystals, crimson eyes, antique gold sparse, contained silhouette, dark background); authored 256×384 true-pixel master = cycle-10 evidence candidate only, QC + Neonyne verdict on authored pixel owed, not integrated/final; previous detailed candidate FAIL by 2 artist reviews, do not use |
| Elyra idle poses + black hems (LEDGER D20) | **APPROVED 2026-12-28**: A regal still (exploration) / B ready stance (combat) / C gentle human (dialogue), humanity progression A→C with D17 halo damage; black hems, no white/grey lining. B authored first (cycle-10 evidence candidate), A/C owed; not integrated/final, verdict Neonyne's (D3) |

Known remaining art gaps are open decisions in
`07_DECISIONS_NEEDED.md` (roots, rooftops, weather) — do not silently
invent final designs for those.

## 10. World visual rules — Exodus ring and scattered gods (Confirmed)

Canon in docs 00/01/02 and doc 07 (Settled); this section is only how
it must read visually. No new art is authorised by this section alone;
future batches stay concept-first with Consistency/QC approval (Neonyne for new canon/identity).

- **One shared root, then divergence:** Threnos/Center is the common
  origin — shared marble/gold/pantheon-shrine motifs and common road,
  bridge, and sanctuary forms recur across all regions, then each ring
  capital diverges: **Aldenmere** (West) classical echo of Threnos,
  now corruption-ruined, no king; **Kharum Gathering** (South)
  seasonal gathering of communal pots, story fires, hunt-law — **no
  throne, no permanent capital architecture**; **Karadun** (East)
  terraced forge-city of guilds and lifts, dragons on hidden peaks
  negotiated with at the high gate, never ruled from the city;
  **Lirathen** (North) frozen-lake archive-city of memory-keepers;
  **Threnos** (Center) unclaimed ruin whose ending state is memorial
  and garden (Garden Rows), never a restored divine empire. Region
  biome/palette/culture detail is the settled table in docs 00/07 —
  author from it, do not re-derive palettes per batch.
- **Mixed populations, always:** concentrations (West humans, South
  beastfolk, East dwarves, North elves, Center mixed) are Exodus
  settlement patterns, never exclusive homelands. Crowds, settlements,
  and background figures in every region include rooted minorities and
  mixed families — never a species-uniform region, never visual coding
  of a blame myth as a species trait (myths are believed, never true).
  Artificial beings read as ordinary free people/families, visually
  distinct from Elyra (not her siblings/predecessors). Dragons' hidden
  Eastern mountain concentration is the confirmed exception.
- **Gods: shared order, individual divergence:** one recognisable
  divine design language from the order under Aevon, each god then
  diverging by domain/philosophy/association. **No Protector-vs-Purist
  team colours, uniforms, or bloc iconography** — philosophies, not
  armies; region/species association is never ownership. Seraphine
  protects Elyra secretly: clues only, no open-presence design locked
  (form/motive/reveal open, Q31). Exact duties under Aevon and
  departure order/timing are open — do not depict as settled history.
- **Church and sanctuaries:** pantheon iconography covers all gods;
  sanctuary/waystation forms are the shared road-keeper forms; the
  protect/hunt/use split (Q30) is not drawn as three uniformed armies
  or as pantheon doctrine.
- **Western slice:** the battlefield set fits this frame (marble
  ruins, golden shrine, banners, corruption pools). Do not read or
  extend it as an original humans-only homeland, and do not add
  Aldenmere/ring content to the first slice.

## 11. Western battlefield asset categories

- **Terrain:** cracked earth, trampled dirt, mud, dead grass, weeds,
  stones, gravel, rubble, shallow puddles, craters, battlefield edges,
  reclaimed grassland transitions.
- **War remains:** broken swords/spears, rusted fragments, damaged
  shields, faded banners, wagon pieces, armour, helmets, buried
  weapons, battlefield stakes/markers.
- **Soldier remains:** reusable skeleton/body/armour poses, partially
  buried remains, small bone/armour clusters, distant silhouette
  clusters. Reuse, palette variation, and placement imply thousands;
  avoid graphic detail.
- **Ruined kingdom:** broken castle towers, ruined walls, collapsed
  rooftops, marble columns, damaged gates/arches, overgrown stonework,
  distant village silhouettes. Most distant structures stay background
  for the first slice; do not build the entire capital. (Rooftop
  treatment is a known gap — doc 07.)
- **Nature reclaiming ruins:** grass tufts, shrubs, roots, vines, moss,
  small/dead trees, sparse flowers. (Root treatment is a known gap.)
- **Corruption:** darkened ground, unnatural growth/distortion, subtle
  particles, corrupted props, purple corruption pools, stronger
  boss-area corruption — §4 semantics, distinct from white crystals
  and Void.
- **Landmarks:** awakening spot, first sanctuary (golden shrine),
  route marker, optional relic/skill-unlock focal point, boss arena
  landmark. Exact sanctuary flow/placement and unlock presentation
  remain open decisions.
- **Characters and enemies:** Elyra, Nia, Maren, basic enemy,
  corrupted battlefield remnant boss (§§3, 5, 9 for identity/status).
  Boss phases/attacks remain an open decision; do not lock them from
  the sprite alone.
- **VFX:** crystal, Dawnbrand, hits, dodge, sanctuary, corruption,
  boss telegraphs/impact, dust/leaves/debris — §4 colour language,
  §9 status (all sets FAIL final grading until re-QC passes).
- **Background layers:** distant atmosphere/sky, ruined castle
  silhouette, battlefield silhouettes, midground walls/banners,
  foreground grass/debris. Weather/particles are a known gap
  (doc 07), not yet locked.

## 12. What is not open

Engine (Blazium Engine 0.9.149 + GDScript, canon §34; Godot 4.8 §33 and Unity superseded), approved HD-2D presentation (3D isometric environments + detailed 2D pixel-art character sprites), camera for now, Elyra C Battlefield Wanderer hood-off identity (§3),
256 PPU for new world-space 2D pixel art (§6),
point filtering with no compression, palette semantics (§4),
per-character + cast-wide consistency gates (§5), no new placeholders
and candidate-vs-final honesty (§1), and the Exodus-ring /
scattered-gods visual rules (§10) are settled. Genuinely open art
items are only those in `07_DECISIONS_NEEDED.md` plus the §6
Elyra-vs-HD density decision. Build sequencing, apps, and gates live
in doc 06 (canonical roadmap) and `~/workspace/tools/APPS.md` — this
doc does not duplicate them.
