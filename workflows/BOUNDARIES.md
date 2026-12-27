# Playbook Boundaries — who owns what (anti-redundancy / anti-conflict)

Created 2026-12-27 audit. **This file is the tie-breaker when two
Playbooks say different things.** Canon (`gdd-canon.md`) + master
directive + Neonyne's latest direction still win over everything here.

## Precedence rules (in order)

1. **Neonyne latest direction** — 3D isometric, **mobile-only Android,
   no desktop**, pixel-texture style, quality-first models.
   Any "Android + desktop", pure-2D, WASD/keyboard/gamepad/ultrawide,
   or Forward+ instruction anywhere is **dead scope**, even if a
   checklist still lists it.
2. **Canon locks** — shards assemble Dual Blades/Sword/Scythe (never
   solid/hilt); ultimate damages Elyra, floor 1 HP; telegraph ≥0.45 s;
   ≤6 enemies / ≤3 telegraphs; boss phases 66/33; **input buffer
   200 ms**; no conventional gear; white crystal = Elyra/sanctuary
   only; purple = corruption + Elyra scarf; corruption never in
   Briarford plaza; fast travel sanctuary→sanctuary until Neonyne
   signs a change.
3. **The owner Playbook in the table below** owns the rule/number.
   Every other file may keep a ≤5-line summary + link, never a second
   table. If you find a second table, the owner's wins and the copy
   is a defect to report to Playbook Scout (role 17).
4. **Newer dedicated Playbook beats older general one** (e.g. 43 beats
   01/20 on interiors; 46 beats 16/29 on minimap; 52 beats 08/24 on
   renderer cost; 48 beats 19 on ultimate cost; 49 beats 19 on tree;
   53 beats 06/26 on ground production; 54 beats 04 on making craft;
   55 beats 13/42 on staging; 62–66 beat 13/59 on chapter structure/arcs/scene craft/branching/narrative state; 75–84 own their scout-gap subjects (puzzle/status/targeting/cooking/restoration/secrets/factions/vendors/front-end/dev tools); 85–89 own theirs (traversal/wildlife/dynamic events/minigames-trials/festivals); 56 beats 40 on content data;
   57 beats 40/27 on automation pipeline; 60 beats 01/40/53 on
   controller/physics/collision; 61 beats 17/31 on roster composition;
   21 (expanded) beats 46 on sanctuary spacing metres/minutes, 46 keeps
   fast-travel UX).
5. **Stricter budget wins interim** until device proof replaces the
   provisional table below. Numbers are proposals, not facts.
6. **Roles own RACI/handoffs, topics own rules/numbers.** A number in
   `roles/` that differs from its topic is wrong by definition.
7. **Deleted tools are not routes.** Tiled, LibreSprite, pixfix,
   spritefusion-normals, Laigter, SpriteTerrain, spright, pngquant,
   PixelLight zip, Rust toolchain, Pixelorama, OpenCode, cosprite,
   sprite-gen, rembg: deleted 2026-12-27 (or earlier). Their tool
   files are historical records with a DELETED banner — never run,
   never re-download without Neonyne go.
8. Excluded, never re-propose: localization, accessibility,
   marketing, monetization. Sections mentioning them are historical.

## Ownership table (one owner per subject)

| Subject | Owner | Others may only summarise + link |
|---|---|---|
| Iso design contract, pitch vocabulary, arena readability | **50** | 01 (engine recipe), 06, 43 |
| Camera rig implementation in Blazium | **01** | 50, 28 |
| Renderer choice, frame cost, presets, resolution scale, MSAA | **52** | 24 (look), 08 (device-proof gate), 28, 29 |
| Shader/lighting look, day/night, emissive, occlusion fade + lighting placement/meaning §16 (value/focal, practicals, region cards) | **24** (expanded 2026-12-27) | 52 (cost), 30 (palette), 72 (weather/clock), 15 (VFX), 06 (layout) |
| Device tiers, touch layout, safe areas, 60 FPS design target | **29** | 08, 16, 52 |
| Mobile performance proof / profiling gate checklist | **08** | 52, 29, 40 |
| Google Play release, AAB, tracks, Data safety steps | **35** | 29 (implications only), 38 |
| Combat rules, encounters, telegraph timing floor | **07** | 25, 15, 18, 50 |
| Combat feel, frame data, hitstop, buffer implementation | **25** | 07, 29 |
| Numeric balance coherence, ultimate cost, dominance math | **48** | 19, 34, 49 |
| Difficulty presets, assists, death loop, TTK bands | **34** | 19, 48 |
| Economy, XP/crystal curves, progression | **19** | 48, 49 |
| Skills, skill tree, builds, respec | **49** | 19, 07, 48 |
| Enemy AI, perception, attack tokens, shared nav/LOD substrate | **17** | 47, 18, 61 |
| Enemy & creature roster: which types exist, combat jobs, composition, corruption stages, per-enemy production cost | **61** | 17 (behaviour), 18 (boss), 31 (look), 48 (numbers), 21 (regional presence) |
| Character controller, physics & collision: bodies, layers/masks law, stairs/slopes, dash collision, hitbox/hurtbox mechanics | **60** | 01, 07 (rules), 17, 25 (feel), 40 (code craft), 53 (terrain artefacts) |
| Boss design | **18** | 07, 17 |
| Ambient NPC behaviour, town life, companion follower | **47** | 17, 42, 31 (NPC identity/look/kit) |
| Interaction system, prompts, interactables | **42** | 16, 13 |
| Map/navigation UX, markers, fast-travel UX | **46** | 16, 21, 20 |
| Single-map design + production: map types/topologies, town/level/dungeon/arena layout, greybox→final pipeline, map validation | **06** (expanded 2026-12-27) | 21 (macro/spacing), 46 (map UX), 53 (ground), 50 (iso/arena readability), 60 (collision), 69 (kit grid), 43, 47, 20, 61 |
| Macro world, regions, routes, gating, continent scale, POI/sanctuary spacing | **21** (expanded 2026-12-27) | 06, 20, 26, 46 (map/fast-travel UX), 59, 61 |
| Environment storytelling, dressing, clutter | **32** | 06, 13, 30, 59 |
| Interiors, roof/occlusion transitions | **43** | 01, 20, 50 |
| Vegetation/foliage incl. grass production (§17) | **45** | 26, 04, 53 |
| Terrain, ground, roads, water production | **53** | 06, 21, 26, 45, 50 |
| Procedural generation/scatter | **26** | 21, 45 |
| Character design (look, silhouette, cast family) + NPC identity/kit/registry (§7.4–7.11) | **31** (expanded 2026-12-27) | 30 (palette), 02 (modelling), 47 (behaviour/schedules), 13 (dialogue/quests), 67 (portraits) |
| Character modelling craft | **02** | 12, 41 |
| Prop modelling craft + reuse/parts library | **03** (expanded 2026-12-27) | 12, 41, 69 (buildings) |
| Deep Blender technique | **12** | 02, 03 |
| Rig/animation craft + animation content/procedural layer | **05** (§16A animation + §16B rig deep dives 2026-12-27) | 25 (feel/timing), 02, 70 (shard assembly), 47 (NPC behaviour), 61 (enemy jobs) |
| Pixel-art style for 3D execution (pillars, references, texel/screen maths, snapping, sampling/shimmer) + pixel textures/texel density | **04** (expanded 2026-12-27) | 30 (palette law/concept), 54 (paint craft), 24 (lighting), 52 (renderer cost), 41, 58 §11A (verdicts) |
| Hand-painted pixel-texture making craft (paint/bake/trim/atlas/clusters) | **54** | 04 (density numbers), 30, 41 |
| Art direction, style lock, colour law + palette construction/governance/testing (§4.6–4.10) + **concept art production process §8A** (stages/variants/selection/handoff/AI governance) + **concept art for 3D models §8B** (model-ready sheet spec: ortho turnaround/alignment, construction/parts, material + geometry-vs-texture callouts, AI view audit) | **30** (expanded 2026-12-27) | 04 (texel execution), 24 (lighting), 31 (cast look), 54 (paint craft), 72 (phases), 06/03/61/69/70 (subject sheets), 58 (verdict system), 74 (cost) |
| Asset pipeline, import validation, per-asset budgets, **model QC defect catalogue/detection/evidence (§16)** | **41** | 01, 02, 03, 12, 22, 54, 58 (verdict system), 60 |
| VFX construction | **15** | 24, 25 |
| Audio/music/SFX | **14** (+ tools/audacity for tool limits) | 15 |
| UI/HUD system, touch controls | **16** | 29, 42, 46, 51 |
| Icon craft/production | **51** | 16 |
| Writing, dialogue system/mechanics (§3.11 conversation state, agency verbs, knowledge/beliefs, lying), quests, naming conventions, journal/codex surfaces, lore registers, foreshadowing plant craft (§10A) | **13** (expanded 2026-12-27) | 32, 33, 42, 46, 47, 55 (staging), 56, 59, 64 (line craft), 65 (branching), 66 (reachability) |
| Lore & worldbuilding system: cultures/factions/religion/history generation, truth tiers, reveal rationing, canon/continuity governance | **59** | 13, 21, 32, 30 |
| Cutscene/dialogue staging, scene director, skip/replay | **55** | 13 (words), 42, 16, 47 |
| Chapter/arc structure, hooks, chapter load balance, recap/re-entry shape | **62** | 13 (word budgets), 59 (reveal rationing), 10 (milestones), 55 |
| Character arcs over chapters, antagonist dramaturgy, arc quotas/ledgers | **63** | 13 (voice/no-meter), 59 (truth), 31 (look), 18 (boss mechanics), 47 |
| Scene-level writing craft: subtext, beats, silence, phone dialogue economy | **64** | 13 (system/quests), 55 (staging), 59 (truth) |
| Branching strategy, long-range payoff ledger, endings/epilogue design | **65** | 13 (choice classes/T0–T3), 59, 20 (save), 56 (data) |
| Narrative state correctness: flags, order protection, reachability proof, witness rule | **66** | 13, 42, 46, 56 (schemas/validation), 20, 40 |
| Tutorial/onboarding | **33** | 16, 13 |
| Save/streaming/transitions implementation | **20** (expanded 2026-12-27) | 21, 28, 46 (UX), 68 (chapter compat) |
| Engine facts/limits (Blazium) | **28** | 11 (decision record), 01 |
| Engine choice decision record | **11** (historical, decided) | 28 |
| Tool stack index / install policy | **22** (index only) | tools/ per-tool files |
| Per-tool commands/gotchas | **tools/<name>.md** | 22 |
| Game design process, pillars, GDD, slice content, genre position ARPG/JRPG (§13A) | **09** (expanded 2026-12-27) | 10, 13 (storytelling/foreshadowing) |
| Roadmap/milestones/gates/cut order | **10** + `studio/03-ROADMAP-P0-P1.md` (working roadmap) | 09; `eclipsia-roadmap-draft.md` is HISTORICAL |
| Parallel agents method | **39** | roles 14–16 (RACI only), 74 (cost caps) |
| Token/context economy: brief size, context inheritance/fork tax, step/tool-output/render-pass budgets, fan-out cost decision, effort tiers, cost per accepted ticket | **74** | 39 (topology/brief contract), 44 (research cost-per-claim), 58 (QC verdicts) |
| Research method | **44** | 39, 17-scout |
| Coding/GDScript architecture/testing craft | **40** | 27, 28 |
| Content authoring, data schemas/IDs/validation, addon integration verdicts | **56** | 40, 48, 41, 13 |
| CI/headless build+test automation pipeline | **57** | 40, 27, 41, 58 |
| QA/playtest method, proof ladder | **27** | 40, 36 |
| QC decision system: independent inspection, acceptance gates, verdicts, defect triage/escapes; **art-QC decision system §11A** (no art-QC gate — maker conformance/proof-claim QC/Neonyne look verdict, evidence pack, art defects/escapes) | **58** | 27 (test/playtest method), 40, 41 (model-QC catalogue §16), 57, 30 (look rules), 54, 51 |
| Analytics/telemetry | **23** | 38 |
| Security/privacy policy | **38** | 23, 35 |
| Version control/backup | **37** | 38 |
| Community/feedback | **36** | 27, 35 |
| Modular architecture / building-kit system, grid/sockets/recipes, culture kit parameters | **69** | 03 (prop craft), 06, 43, 41, 54 |
| Elyra shard-forms presentation/production, 12-shard count/allocations/choreography | **70** | 07 (rules), 48 (numbers), 49, 15, 25, 31 |
| Inventory, items, consumables, key/quest/lore items (no gear) | **71** | 19 (curves/prices), 48 (healing numbers), 42, 16, 51, 56 |
| Weather + day/night as system (clock/phases/couplings) | **72** | 24 (look), 15 (construction), 47 (routines), 52 (cost) |
| Corruption system: stage ladder, spread/cleanse/sever/absorb rules | **73** | 59 (truth/reveal), 45/61 (local execution), 30 (colour law), 07 |
| Dialogue portraits & expression art (decision-blocked) | **67** | 31 (look), 13 (words), 55 (staging), 16 (UI), 51 |
| Post-launch chapter/content-update pipeline, save-compat across chapters | **68** | 35 (Play steps), 20, 57, 36, 10 |
| Puzzle grammar, teach/test/twist, hint ladder, puzzle state/reset | **75** | 06, 33, 70, 42, 80 |
| Status effects, elemental application/reactions, poise/stagger/interrupt | **76** | 07, 48 (numbers), 49, 61, 15, 51 |
| Target selection/priority, soft lock, magnetism, manual aim, haptics | **77** | 07, 42, 29, 60, 25 |
| Cooking/food/rest mechanics, meal buffs, recipes, rest loop | **78** | 71, 19, 13/63, 72, 20 |
| Town restoration projects, town-state tiers, before/after deltas | **79** | 47, 32, 69, 13, 19, 66 |
| Secrets, collectible sets, discovery signalling/rewards | **80** | 06, 21, 46, 71, 13, 75 |
| Faction standing/reputation memory, splits, hostility rules | **81** | 59 (truth), 13, 31, 65, 82 |
| Vendors/shops/services, stock rules, buy/sell flow | **82** | 19 (prices), 71, 16, 47, 81 |
| Front-end/game-flow screens: title/pause/settings/credits/slots | **83** | 16, 20, 52, 29, 35 |
| Dev/debug tools, cheat flags, test gyms, tester builds | **84** | 57, 40, 27, 38, 56 |
| Traversal/movement verbs: allowed set, heights, wading, marked crossings | **85** | 60 (mechanics), 06, 21, 49, 70 |
| Wildlife/ambient animals, ecology tells, animal reactions | **86** | 61, 17, 47, 45, 78 |
| Dynamic world events, ambush triggers, event director | **87** | 07, 61, 47, 21, 66, 72 |
| Minigames, challenge trials, boss-rush verdict | **88** | 07, 18, 13, 78, 80, 34 |
| Festivals, market days, in-world calendar rhythm | **89** | 72, 47, 79, 81, 59 |
| Balance designer job/RACI | **roles/18** | 48 (numbers) |
| Playbook gaps/index guard | **roles/17** | 44 |

## Single-source provisional numbers (validate on device; stricter wins)

| Knob | Canonical provisional | Source owner |
|---|---|---|
| Design FPS | **60** (90 optional, 120 gated opt-in, never design around 120) | 29/52 |
| Renderer | Mobile (Vulkan) primary; project still `gl_compatibility` — flip + re-capture owed; Forward+ never; Compatibility fallback flavour only if low tier fails (29) — 52's "equally-tested" is an OPEN decision, interim do not build/test two flavours | 52/29 |
| Draw calls, worst view | **≤120 design target, >150 review, >300 ship-block** (28's ≤350 and 52's "few hundred" superseded for authoring) | 29/41 via this file |
| Visible tris, worst view | **≤250k pre-shadow** (41; 28/29 higher caps superseded) | 41 |
| Elyra tris | **8–12k**; enemy 5–10k (41 §5.1 table is the only per-asset table) | 41 |
| Skinned on screen | ≤12 at 60 FPS design (NPC crowds need LOD proof to exceed) | 41/28 |
| Shadow-casting lights | 1 directional + ≤2 dynamic | 41/52 |
| Render scale Medium @60 | **0.67** preset (52); design range 0.67–0.85 | 52 |
| Texel density | **64 px/m candidate** (32/128 in test), hero atlas 256² (512 only on proof); painted 1024 px/m / 2048² superseded; lock via well/stairs/house test | 04 |
| Texture compression | Per-class: lossless small pixel atlases/UI/hero; ASTC large tiling/environment; never blanket VRAM on pixel atlases | 41/52/04 |
| GLB optimisation | **Only `gltfpack -noq -kn -km`** may touch engine GLBs. No Draco, no meshopt, no quantization (`KHR_mesh_quantization` refused), no KTX2/WebP until Blazium smoke proof. Never join rigged characters | 41 |
| Camera pitch | **UNDECIDED**: −30°/45° (2:1 dimetric) vs −35.264°/45° (true iso), phone A/B owed. **−26.57° is screen slope, never a camera pitch** | 50/01 |
| Input buffer | **200 ms canon** (07's 150/100 superseded) | canon/25 |
| Ultimate cost | 48 governs: 10–15% max HP test range, HP-actually-paid scaling or healing debt, cadence 45–75 s; 19's ~26% + kill-refund superseded (reopens 1 HP exploit) | 48 |
| Minimap | No live minimap in Ch1 (proposal, 46): objective chip + compass ticks + full map | 46 |
| Interiors Ch1 | 3 hero in-place interiors, shrine open, other houses honest facades, one-storey enterable | 43 |
| Audacity | 4.0.2 has **no macros/scripting/batch**; batch = SoX/ffmpeg | tools/audacity |

## How we keep it clean (the answer to "how make sure")

1. **Before writing a Playbook:** Scout checks this table + ROUTER;
   if an owner exists, extend the owner or write only the delta and
   link. New subject → new row here + route in `find_playbook.py`
   in the same change.
2. **One table per number.** Copies are defects; grep the number
   before publishing (`find_playbook.py --grep`).
3. **Boundary header** in every Playbook: owns / does-not-own /
   supersedes. Retrofitted to early files via this file until each
   is next edited.
4. **Audit cadence:** Scout re-runs this audit (overlap Jaccard,
   duplicate-line scan, conflict grep list in
   `AUDIT-2026-12-27.md`, index/router/count check) at each
   milestone and after any batch of ≥3 new Playbooks.
5. **Thin-file rule:** a Playbook under ~150 lines / 8 KB with no
   checklist or gates is either a labelled decision record/index
   (11, 22) or a gap to expand (13 and 21 expanded 2026-12-27) — never silently "done".
6. **Standing rule (Neonyne, 2026-12-27): always update the studio as
   we add Playbooks.** Same change syncs index, ROUTER/finder, this
   file's ownership, `~/workspace/studio/` README counts/newest line,
   studio `00`/`01`/`02` headers, lead ownership/RACI, `STATUS.md`,
   and affected roadmap/tickets. Scout owns, Lead E checks; not
   synced = not done.
