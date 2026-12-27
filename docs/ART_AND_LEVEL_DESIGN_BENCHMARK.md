# Eclipsia — Art & Level-Design Benchmark and Improvement Plan

**Status:** design guidance for the current 2D isometric pixel-art production direction.  
**Scope:** visual craft, environment composition, spatial design, encounter readability and validation. This is a comparative design synthesis, not a claim that the listed improvements are implemented in Unity.

## 1. Benchmark set and what to learn

These games are references for specific strengths, not templates to copy.

| Reference | Relevant strength | Apply to Eclipsia | Do not copy |
|---|---|---|---|
| **Children of Morta** | Closest isometric pixel-art action-RPG comparison; expressive frame-by-frame animation, rich biome palettes, readable combat, Unity production tooling and lighting | Stronger environment depth, animation quality, modular wall geometry, authored encounter patterns, biome identity and production tooling | Its roguelite room repetition and large frame-by-frame animation burden |
| **Hyper Light Drifter** | Distinctive silhouettes, large colour/value masses, memorable landmarks, enemy-role differentiation and strong hit feedback | A clearer Eclipsia silhouette language; fewer but stronger colour accents; readable attacks against busy scenery and more tactical enemy groups | Its specific palette, character design or visual motifs |
| **CrossCode** | Fast action-RPG combat, movement/physics, ranged/melee interplay, puzzle verbs and progression | Combine a small number of Eclipsia's existing crystal/combat verbs with clear environmental and encounter challenges | Its full puzzle/gear complexity and different visual perspective |
| **Eastward** | Dense environmental storytelling, layered towns/ruins, material identity and small visual discoveries | Give every ruin, camp, shrine and battlefield pocket a history that can be read without dialogue | Uncontrolled background detail that competes with mobile combat |
| **Breath of the Wild** | Highly legible world structure through paths, edges, districts, nodes and landmarks | Use natural boundaries and recognisable route/settlement nodes so players can build a mental map | Its scale and traversal/systemic scope |
| **Elden Ring** | Handcrafted, dense, vertically layered open-world spaces shaped by regional history | Derive terrain, landmarks and discoveries from each region's canon rather than empty map acreage | Its scale and combat assumptions |
| **Unsighted** | Multiple entrances, alternative obstacle solutions, route knowledge and spatial replay value | Build optional loops, shortcuts, alternate approaches and route rewards into authored areas | Metroidvania complexity before the first-area traversal verbs are proven |

Primary research:
- Children of Morta postmortem: https://www.gamedeveloper.com/design/postmortem-children-of-morta
- CrossCode official developer press kit: https://www.radicalfishgames.com/presskit/sheet.php?p=crosscode
- Hyper Light Drifter developer's world/combat breakdown (PlayStation Blog, Mar 14, 2014): https://blog.playstation.com/?p=126359
- Children of Morta level-design challenges: https://www.gamedeveloper.com/design/the-design-challenges-of-quot-children-of-morta-quot-
- Children of Morta family/art production interview: https://www.gamedeveloper.com/design/making-family-matter-in-i-children-of-morta-i-
- Hyper Light Drifter / Eitr / Morta visual comparison: https://wick.works/devlog/pixel-art
- Eastward official media and art overview: https://eastwardgame.com/media/
- Nintendo development interview on Eastward's towns and decay/rebirth theme: https://www.nintendo.com/en-ca/whatsnew/how-the-developers-began-making-then-remaking-eastward/
- Breath of the Wild spatial-legibility analysis: https://www.gamedeveloper.com/design/realism-and-legibility-in-open-world-level-design
- FromSoftware interview on Elden Ring's dense, handcrafted and vertically layered open field: https://www.ungeek.ph/2021/08/full-interview-fromsoftwares-yasuhiro-kitao-shares-big-elden-ring-details/
- Unsighted level-design interview: https://www.gamedeveloper.com/design/exploring-meaningful-consequences-unsighted


## 1.1 The mandatory reference-to-implementation loop

The table above is not a moodboard. Use it as a working design-research set, then prove each adaptation in Eclipsia.

For every substantial environment, art, gameplay, combat, UX or production change:
1. Define the Eclipsia problem and baseline first; do not begin with "make it like X".
2. Select at least three useful titles where the problem warrants comparison: one direct reference, one adjacent reference and one contrasting approach.
3. Research developer postmortems/interviews/devlogs/technical talks and direct gameplay. Record source publication date separately from the game build/version. Label observed facts, interpretation and Eclipsia hypothesis separately.
4. Compare how the pattern works, what player problem it solves, its trade-offs, what does not transfer, and what Eclipsia can adapt without copying.
5. Build the smallest reversible Eclipsia prototype or implementation. Lock acceptance metrics and guardrails before judging it.
6. Have independent QA/review compare the candidate against the same Eclipsia baseline. Adopt, iterate, reject or watch based on evidence.
7. Record the study and its outcome in docs/REFERENCE_GAME_STUDIES.md. A research report without an Eclipsia test is not a completed improvement task when implementation is in scope.

The benchmark must cover the whole game, not only scenery: combat feel and enemy roles, movement, skills and progression, bosses, route/settlement structure, environmental storytelling, pixel-art readability, animation workload, UI/UX, audio identity, mobile performance and production tooling. Do not select games only because their screenshots look similar.

### Initial evidence-backed extraction

- **Children of Morta:** its developer postmortem describes high-detail pixel art, varied background palettes, detailed animation, bespoke Unity editor tools and a custom 2D rendering pipeline. It also documents high animation labour and UX problems found late. Eclipsia should study its strengths and its production warnings: prioritise animation by gameplay value, validate UX early and prototype editor tools only where repeated authoring complexity justifies them. Developer postmortem: https://www.gamedeveloper.com/design/postmortem-children-of-morta
- **Hyper Light Drifter:** its creative director describes fast, fair combat, meaningful control/visual/audio feedback, tactically distinct enemy behaviours, environmental storytelling and area-specific palettes/landmarks. Eclipsia should test better hit-confirm, enemy-role combinations and region identity without copying its exact visual motifs. Developer article: https://blog.playstation.com/?p=126359
- **CrossCode:** the developer's press kit describes a 2D action RPG combining fast combat, physics and puzzle mechanics. Eclipsia should test shared combat/exploration verbs and arena puzzles only where they reinforce existing crystal-shard mechanics. Official press kit: https://www.radicalfishgames.com/presskit/sheet.php?p=crosscode
- **UNSIGHTED:** its official store description highlights a ruined city, shortcuts, multiple map layers and reused tools/weapons; its real-time life-force countdown is not an Eclipsia requirement. Eclipsia should borrow route/shortcut readability, not urgency mechanics. https://store.steampowered.com/app/1062110/UNSIGHTED/
- **Eastward:** Pixpil's co-founder describes dense distinctive towns, urban decay and renewal, lively characters and environment-led world identity. Eclipsia should use local culture, street logic and signs of adaptation/recovery to distinguish settlements, while preserving mobile combat readability. Developer interview: https://www.nintendo.com/en-ca/whatsnew/how-the-developers-began-making-then-remaking-eastward/

Detailed hypotheses, source notes, the implementation ledger and study template live in docs/REFERENCE_GAME_STUDIES.md. The repeatable workflow lives in skills/eclipsia_game_dev/reference-game-benchmarking.md.

## 2. Eclipsia's visual identity: keep, sharpen, avoid

### Keep
- Pure, directly authored 2D isometric pixel art. No 3D production renders or 2D/3D hybrid assets.
- Detailed atmospheric pixel art (detail level C), with painted volume built from pixel clusters.
- The first-area material identity: warm cracked battlefield stone, pale marble ruins, reclaiming green growth, golden sanctuary details, navy/red heraldry and visually distinct violet-black corruption.
- Elyra's current approved C Battlefield Wanderer identity in docs/gdd-canon.md §26 and the white crystal system. Existing canon/palette rules remain authoritative.
- Strong contrast between the readable actor layer and quieter environment layer.

### Sharpen
1. **Shape hierarchy before detail.** Every screen should read in this order: playable ground and route → Elyra/enemies → objective/landmark → large architecture → medium props → micro-texture.
2. **Three value planes.** Background structures stay lower contrast; walkable ground is mid-value and legible; actors, interactables and threat signals own the clearest local contrast. Do not make every layer equally sharp.
3. **Material-specific pixel language.** Stone uses broad chipped planes and stepped cracks; marble uses cleaner edges and restrained veins; vegetation follows growth direction and attachment points; metal uses hard specular clusters; corruption breaks otherwise coherent material patterns. Do not reuse one generic noise texture across materials.
4. **Light has a job.** A scene has one dominant readable light direction and a deliberate focal light. Sanctuary light, corruption glow and enemy telegraphs have separate meanings. Lighting must not erase the authored pixel clusters.
5. **Controlled density.** Put detail at focal landmarks, route edges, interaction points and story evidence. Quiet zones are intentional breathing room, not unfinished space.
6. **Animation economy.** Prioritise idle anticipation, locomotion, attack anticipation/contact/recovery, hit response, dodge and form transitions. Avoid adding expensive frames that do not improve identity, timing or readability.

### Avoid
- Filling empty ground with random rubble/grass/decals.
- Repeating the same distinctive tree, pillar, banner, rubble pile or damage silhouette within one camera composition.
- Solving flatness by adding more tiny texture.
- Using bloom, fog, outlines or lighting to hide weak sprite construction.
- Making every material equally saturated or every landmark equally bright.
- Making 256 PPU a reason to multiply detail without a screen-space readability budget.

## 3. Environment art system

### 3.1 Build locations from authored composition modules
Each area should have a designed composition kit:
- **Primary silhouette:** one unmistakable landmark visible from the main approach.
- **Secondary structure:** a different height/profile that frames the space without competing.
- **Route grammar:** road, broken wall, banner line, light pools, vegetation boundary or terrain edge that guides movement.
- **Story evidence:** 3–5 placed details that explain what happened here (e.g. shield line facing a breach, abandoned medical station, snapped standard, cart caught under fallen masonry).
- **Quiet negative space:** a combat-safe patch where the player and telegraphs remain visible.
- **Foreground frame:** sparse, authored arches/branches/walls with tested occlusion rules.

### 3.2 Use a silhouette family, not a stamp library
For each prop family create distinct authored silhouettes (small/medium/large, intact/damaged, upright/collapsed, isolated/clustered). Variants may share construction logic but must preserve collision and sorting contracts. A variant is not just a hue shift or random rotation.

Set a repetition budget per camera view:
- A distinctive landmark/hero prop: once.
- A major supporting prop silhouette: at most twice, with different orientation/context and clear spacing.
- Small natural clutter: clustered by ecological/material logic, not evenly scattered.
- Structural wall modules: repeat only as required by the wall graph; break long runs with buttresses, height changes, openings, damage patterns or vegetation attachments.

### 3.3 Make damage tell a story
Damage should follow structural logic: impacts at openings, collapse direction, stress lines, exposed foundations, fallen material footprints and vegetation regrowth. Do not place generic rubble decals uniformly. Use paired evidence: the damaged object plus the consequence (blocked route, exposed interior, displaced object, changed path).

### 3.4 Wall and terrain systems
- Walls are connected structures resolved from adjacency/topology, not manually placed isolated images.
- Rendering, walkability, collision and sorting derive from the same authoritative structure.
- Cover straight runs, ends, inner/outer corners, T/cross junctions, gates, height steps, broken ends, pillars, wall-ground joins and streamed-cell boundaries.
- No sprite stretching to fake a length or corner; no foliage/rubble to conceal a missing connector.
- Terrain transitions must be directional and neighbour-aware. A four-sided fringe tile is not a substitute for an edge/corner kit.
- Add debug overlays for logical connections, selected module, collision footprint and sorting order.

See `game/Docs/WALL-CONNECTIVITY-AND-VARIATION.md` and `game/Docs/ISO-TILE-SYSTEM.md`. These documents describe required behavior; they do not prove that the runtime implementation is complete.

## 4. Level-design improvements

### 4.1 Compose each area as a route with memorable beats
Use an authored macro-layout before dressing:
1. **Arrival / orientation:** reveal the area's primary landmark and establish a safe route.
2. **Teach:** demonstrate one traversal/combat rule in a low-risk space.
3. **Develop:** combine the rule with a modest threat or environmental obstacle.
4. **Choice:** offer a visible optional loop, resource detour, lore pocket or alternate approach.
5. **Payoff:** deliver a strong encounter, reveal or environmental story beat.
6. **Breather / reorientation:** reduce stimulus and show the next route pull.

Do not force this exact six-beat formula onto every small pocket. Use it as a pacing vocabulary, not a rigid template.

### 4.2 Build meaningful loops, not decorative branches
Every optional branch must have at least one clear reason to exist: resource, upgrade, lore, shortcut, vantage point, encounter variation or spectacle. Make the reward or visual promise observable before the player commits. Prefer loops that rejoin the main route from a useful position. Avoid branches that only add walking time.

### 4.3 Use verticality carefully in 2D
Create readable height bands using authored ground/terrace shapes, wall caps, stairs, ramps, cast shadows and controlled occlusion. Each elevation change must declare:
- walkable surface and transition;
- foot-space collision and step/ramp rules;
- camera/sorting behavior;
- projectile/attack line-of-sight behavior;
- whether the player can see, target or reach actors on the other band.

Do not fake a climbable terrace with decorative shading. Do not let a sprite's painted side plane imply a collision wall that does not exist.

### 4.4 Design combat spaces for the actual verbs
For every arena, document:
- entry/exit and safe reset position;
- melee approach and flank routes;
- ranged lanes and cover breaks;
- telegraph visibility and dodge clearance;
- hazards and their readable boundaries;
- resource pickup placement and whether it encourages movement;
- boss footprint, arena bounds and camera framing;
- at least one recovery/reposition opportunity.

Test the arena with the real actor footprint, dash distance, attack reach, enemy ranges and HUD/touch layout. A beautiful arena that clips, traps, hides telegraphs or makes camera framing fail is not ready.

### 4.5 Let the world guide without UI noise
Use landmark silhouettes, road direction, banner alignment, light/value contrast and material transitions. Keep one consistent interaction language. If something looks walkable, climbable, dangerous or interactable, its behavior must match the visual cue. Fix confusing geometry before adding arrows or map markers.

### 4.6 Open-world macro design
For later regions, use a hierarchy:
- regional anchor landmark;
- major settlement/dungeon/sanctuary POIs;
- minor route POIs and encounter habitats;
- micro-discoveries that reward close observation.

Measure spacing in travel time and route visibility, not straight-line distance. Ensure optional routes reconnect or provide a meaningful destination. Do not use procedural scatter to author the world; authored sites and route logic come first. Deterministic generation may populate approved masks/sets only, with stable IDs and regeneration-safe outputs.

### 4.7 Region, city and natural-world morphology

A believable open world needs more than POI density. Build landforms, watersheds, biome transitions and natural boundaries first; site settlements for a clear economic, defensive, cultural or story reason; then create district and street networks that express how each place grew. Eclipsia's five regions must retain distinct spatial grammars, and mixed populations must remain possible in every region. Use `skills/level_design/settlement-and-natural-world-design.md` and `skills/level_design/world-region-production-system.md` for the full standard, briefs and acceptance gates.

## 5. Eclipsia first-area pilot: concrete upgrades

Apply these to the Western Awakening Battlefield without expanding Gate 1A scope:

- Create a **strong opening vista**: Elyra's awakening foreground, a readable path through the battlefield, and the sanctuary/primary landmark visible as the route target.
- Divide the field into **three visual chapters**: exposed battlefield approach, more intimate remains/story pocket, and corruption-dominated boss approach. Keep their material and value signatures distinct.
- Place battlefield remains with directional logic: lines of fallen soldiers/equipment, a breach or retreat vector, and one or two abandoned medical/supply details. Avoid uniform scatter.
- Give the sanctuary a unique silhouette and a clear quiet-space boundary; use its gold/white focal light sparingly.
- Make corruption appear to invade the established materials: cracks/pools/rifts should interrupt stone/grass patterns, not become generic purple decoration.
- The boss arena must have readable perimeter, approach lanes, dodge space, a visible entry/exit, and a quiet-enough ground plane for telegraphs.
- Use walls and ruins to frame routes, create controlled occlusion and support sorting; test every wall topology type in a dedicated fixture even if the pilot map does not require every junction.

## 6. Production gates and evidence

### Art review matrix
Capture the same fixed camera views at:
- native gameplay size with the real HUD/touch controls;
- 50% and 25% scale;
- grayscale/value-only;
- bright marble, dark corruption and busy battlefield backdrops;
- combat active with player, enemy, telegraph and VFX visible.

Reject if the player, enemy, route, interaction or threat cannot be identified quickly; if pixel edges shimmer; if detail collapses into noise; or if the scene has multiple competing focal points.

### Level review matrix
- Route graph reachability and return paths pass.
- Optional branches have visible promises and actual payoffs.
- Landmark is visible at meaningful decision points.
- Foot-box collision and foot-Y sorting pass around all tall props/walls.
- Camera follow, clamps, arena bounds and HUD safe areas pass.
- Wall topology/collision overlay reports no unsupported joins.
- Combat telegraphs remain readable at phone resolution.
- Cold playtest records first hesitation, wrong turn, death location, skipped branch and time without a meaningful decision.

### Variation review
Create a contact sheet of all repeated prop families and a fixed-camera repetition audit. Report exact repeated silhouettes in adjacent composition zones. A pass requires authored variation, not random recolour or scatter.

### Performance review
Compare before/after at the same camera and device conditions. Record frame time, draw calls/batches, texture memory, overdraw and scene memory. 256 PPU does not by itself prove a performance failure; profile the real asset set and target Android scene. Do not trade away legibility to hit an unmeasured theoretical budget.

## 7. Priority order

1. **P0 — Consistency:** canonical 256 PPU world-art rule; UI screen-space exception; mark old assets legacy; remove conflicting 48/128 production instructions.
2. **P0 — Spatial correctness:** wall topology, terrain transitions, collision/sorting and camera proof.
3. **P1 — Visual hierarchy:** primary/secondary landmarks, route grammar, quieter backgrounds, distinct material language and controlled focal light.
4. **P1 — Authored variation:** silhouette families, story-driven dressing, repetition audit and no generic scatter.
5. **P1 — Encounter readability:** real movement metrics, dodge clearance, telegraph visibility, cover/lane rhythm and camera bounds.
6. **P1 — World morphology:** authored natural landforms, route hierarchies, settlement founding logic and distinct city/district layouts before large-region production art.
7. **P2 — Exploration depth:** meaningful loops, shortcuts, alternate entrances and POI hierarchy after first-area verbs are proven.
8. **P2 — Polish:** richer animation accents, small environmental motion and lighting refinements only after the above pass.

## 8. Acceptance statement

A location is not improved merely because it contains more detail. It is improved when its silhouette is memorable, route is understandable, materials tell a coherent story, optional exploration has a payoff, combat remains readable, and the scene passes the same fixed-camera and gameplay tests before and after the change.
