# Playbook Boundaries — who owns what (anti-redundancy / anti-conflict)

> **Precedence (2026-12-28): user's latest direction > canon > `studio/OPERATING-CONTRACT.md` (process authority) > owner Playbook (`workflows/BOUNDARIES.md` = playbook ownership/tie-breaker) > older research-first sections.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Current direction: HD-2D detailed 2D cast, Elyra/NPC 256×384, 8 directions guaranteed / 16 stretch, isometric 3D town (ortho ~9 m, 128 px/m), mobile-only Android, Blazium 0.9.149 + GDScript, 12 shards as separate 2D sprites. Pixel Snapper banned — do not use; Track B = Unfaker only.

Created 2026-12-27 audit. **This file is the tie-breaker when two
Playbooks say different things.** Canon (`gdd-canon.md`) + master
directive + Neonyne's latest direction still win over everything here.

## Precedence rules (in order)

1. **User's latest direction (2026-12-28)** — **HD-2D carve-out:
   detailed 2D sprite cast (Elyra/NPC 256×384, 8 guaranteed / 16 stretch,
   12 white crystal shards as separate 2D sprites) in an isometric 3D
   town** (ortho ~9 m, 128 px/m), **mobile-only Android, no desktop**,
   Blazium 0.9.149 + GDScript. Any "Android + desktop", 3D-Elyra,
   pure-2D-world, WASD/keyboard/gamepad/ultrawide, or Forward+
   instruction anywhere is **dead scope**, even if a checklist still
   lists it. The HD-2D sprite cast is explicitly **not** dead scope.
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
   55 beats 13/42 on staging; 62–66 beat 13/59 on chapter structure/arcs/scene craft/branching/narrative state; 75–84 own their scout-gap subjects (puzzle/status/targeting/cooking/restoration/secrets/factions/vendors/front-end/dev tools); 85–89 own theirs (traversal/wildlife/dynamic events/minigames-trials/festivals); 90–94 own theirs (traps-hazards/breakables/death-respawn/crafting-alchemy/replay-ng+); 56 beats 40 on content data;
   57 beats 40/27 on automation pipeline; 60 beats 01/40/53 on
   controller/physics/collision; 61 beats 17/31 on roster composition;
   21 (expanded) beats 46 on sanctuary spacing metres/minutes, 46 keeps
   fast-travel UX).
   **Enumeration complete to 120:** 61 roster, 62 chapter/arc, 63 arcs,
   64 scene craft, 65 branching, 66 narrative state, 67 portraits,
   68 post-launch, 69 building kit, 70 shard forms, 71 inventory,
   72 weather/clock, 73 corruption, 74 token economy, 75 puzzle,
   76 status/poise, 77 targeting, 78 cooking/rest, 79 restoration,
   80 secrets, 81 factions, 82 vendors, 83 front-end, 84 dev tools,
   85 traversal, 86 wildlife, 87 dynamic events, 88 minigames/trials,
   89 festivals, 90 traps, 91 breakables, 92 death/respawn, 93 crafting,
   94 replay/NG+, 95 sanctuary, 96 healing, 97 doors/keys, 98 quest
   objectives, 99 surface response, 100 projectiles, 101 drops,
   102 sky/horizon, 103 encounters, 104 fault recovery, 105 transitions,
   106 floating feedback, 107 map discovery, 108 celestial, 109 audio
   spaces, 110 enemy variants, 111 navmesh, 112 visual regression,
   113 memory/stutter, 114 content lint, 115 tick budgets, 116 event bus,
   117 spatial queries, 118 pooling, 119 determinism/replay,
   120 AI 2D sprite cleanup — each beats older general files on its
   subject; the ownership table below is the complete 01–120 list.
5. **Stricter budget wins interim** until device proof replaces the
   provisional table below. Numbers are proposals, not facts.
6. **Roles own RACI/handoffs, topics own rules/numbers.** A number in
   `roles/` that differs from its topic is wrong by definition.
7. **Tool-status truth (2026-12-28): local tools present are Blazium +
   Blender + Git LFS only.** Every other tool named in any playbook as
   installed/KEEP/primary/revived (incl. Krita, LibreSprite, Laigter,
   Pixelorama, COA Tools, Importality, rectpack, free-tex-packer-core,
   colorgram.py, Sculta, Material Maker, Inkscape, LMMS/Audacity/SoX,
   gltfpack/glTF Transform, oxipng, astcenc) is **NOT INSTALLED locally**
   — historical/research mention until re-verified and re-installed
   under 22's install policy. Record: `tools/APPS.md` (historical).
   - **Pixel Snapper (spritefusion-pixel-snapper): BANNED by the user —
     do not use/build/run.** Strike any keep/use instruction.
   - **Unfaker: allowed** — Track B fake-pixel cleanup = **Unfaker only**
     (not installed locally by default; install policy in 22 applies).
   - **Still DELETED, never run/re-download without user go:**
     Tiled, pixfix, spritefusion-normals, SpriteTerrain, spright,
     pngquant, PixelLight zip (project addon copy only, verify
     before use), OpenCode, cosprite, sprite-gen, rembg. Their tool
     files are historical records with a DELETED banner.
   - **Rust toolchain anomaly:** deleted 2026-12-27 but present on
     disk again 2026-12-28 (`tools/rust/`, ~1.1 GB, unrecorded in
     APPS.md) — not an approved route; coordinator to confirm
     keep-for-ticket or delete. Do not route work to it meanwhile.
8. Excluded, never re-propose: localization, accessibility,
   marketing, monetization. Sections mentioning them are historical.
9. **NOT-RUN aging (audit order 1):** every NOT RUN is date-stamped with owner +
   unblock condition and ages in each digest (`studio/04-GATES-AND-QC.md` §4).
   Gate/critical-path NOT RUN older than 1 cycle, or any NOT RUN older than
   3 cycles, escalates to coordinator cut/re-scope/Neonyne decision packet —
   it is never silently carried, and dependent Done/gate claims stay blocked.

## Ownership table (one owner per subject)

| Subject | Owner | Others may only summarise + link |
|---|---|---|
| Iso design contract, pitch vocabulary, arena readability | **50** | 01 (engine recipe), 06, 43 |
| Camera rig implementation in Blazium | **01** | 50, 28 |
| 2D sprite characters in 3D iso world / HD-2D presentation (§11) | **01** | 04 (pixel design/HD-2D reference), 30/31 (look/identity), 05/25 (animation), 52 (renderer cost) |
| Renderer choice, frame cost, presets, resolution scale, MSAA, trick stack §17 (LOD/HLOD/impostor/instancing/atlas/vertex-colour/pooling/streaming adoption) | **52** | 24 (look), 08 (device-proof gate), 28, 29 |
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
| Single-map design + production: map types/topologies, town/level/dungeon/arena layout, greybox→final pipeline, map validation, city/town morphology+frontage+level integration §15 | **06** (expanded 2026-12-28) | 21 (macro/spacing), 46 (map UX), 53 (ground), 50 (iso/arena readability), 60 (collision), 69 (kit grid), 43, 47, 20, 61 |
| Macro world, regions, routes, gating, continent scale, POI/sanctuary spacing, variety/natural-looking/verticality contracts, map size/travel-minutes §20 | **21** (expanded 2026-12-28) | 06, 20, 26, 46 (map/fast-travel UX), 59, 61 |
| Environment storytelling, dressing, clutter, worldbuilding + asset placement craft (§13), story→game prop translation (§14 beat→hero/supporting/ambient, state variants, brief=registry) | **32** (expanded 2026-12-27) | 06, 13, 21, 26, 30, 59 |
| Interiors, roof/occlusion transitions | **43** | 01, 20, 50 |
| Vegetation/foliage incl. grass production + community/ecology (§17) | **45** | 26, 04, 53, 86 (wildlife tells), 14 (rustle mix) |
| Terrain, ground, roads, water production + water physics (§9.5–9.10), landform/erosion/slope-aspect §18 | **53** (expanded 2026-12-28) | 06, 21, 26, 45, 50, 85 (verbs), 60 (controller) |
| Procedural generation/scatter | **26** | 21, 45 |
| Character design (look, silhouette, cast family) + NPC identity/kit/registry (§7.4–7.11) + **2D character design for bigger HD-2D cast (§7.12: size/proportions/8-dir sheet/anti-clone/mirroring/design-for-rig)** | **31** (expanded 2026-12-27 + 2026-12-28) | 30 (palette/concept), 01 §11 (HD-2D presentation), 04 (pixel craft), 05 §16D (2D rig), 02 (3D modelling, stopped for MC), 47 (behaviour), 13 (dialogue/quests), 67 (portraits) |
| Character modelling craft incl. human anatomy/proportions, base-mesh variants, outfit layering, image-to-3D intake, prompt making for sheets, semi-realistic anime reference study — general craft only, distinctive copyrighted design never copied, VRoid/VRM template intake + licence law, hair construction/cast hair system/VRoid hair intake, clothing 3D volume/fold geometry (deep dives 2026-12-28) | **02** | 12, 31 (identity), 41 (licence/manifest), 05 (rig) |
| Prop modelling craft + reuse/parts library | **03** (expanded 2026-12-27) | 12, 41, 69 (buildings) |
| Deep Blender technique + **layers in 3D models (construction stack L0–L8, authoring/surface-data/export/render layer namespaces; physics layers stay 60, paint layers stay 54)** | **12** (expanded 2026-12-27; professional workflow/tricks 2026-12-28) | 02, 03, 41, 43, 69 |
| Rig/animation craft + animation content/procedural layer + jiggle/secondary-motion tuning §8A + **playable character contract §16C** (control-return/cancel, deformation extremes, gameplay↔dialogue swap) + **2D skeletal cutout/mesh-deform rigging §16D + 2D animation method/frame maths §16E** (hybrid rigid/deformed parts, native Skeleton2D, live-viewport vs baked atlas, direction sets, rig-vs-redrawn clip split, smear/contact craft, ms uneven holds) | **05** (§16A animation + §16B rig + §16C playable + §16D 2D rigging + §16E 2D animation 2026-12-28, §8A jiggle 2026-12-27) | 25 (feel/timing), 02, 70 (shard assembly), 47 (NPC behaviour), 61 (enemy jobs) |
| Pixel-art style for 3D execution (pillars, references, texel/screen maths, snapping, sampling/shimmer) + pixel textures/texel density + **pixel design for bigger HD-2D characters (canvas/grid, clusters, selout, cast palette ramps, 8-dir economy) + environment↔detailed-2D-cast cohesion (density ratio 128px/m town, detail/value/saturation hierarchy, selout vs town edges, H-ratio scale, grounding/shared-light gates EF1–EF9) + sprite lighting-map authoring/clamped response (SL1–SL8)** | **04** (expanded 2026-12-27 + 2026-12-28) | 01 (presentation/mechanics), 03/53/69 (density/H-scale consumers), 06 (layout), 24 (lighting rig), 30 (palette law), 31 (identity), 41 (validation), 43/45, 52 (renderer cost), 54 (paint craft), 58 (EF9 verdict method), 120 (cleanup targets) |
| Hand-painted pixel-texture making craft (paint/bake/trim/atlas/clusters) | **54** | 04 (density numbers), 30, 41 |
| Art direction, style lock, colour law + palette construction/governance/testing (§4.6–4.10) + **concept art production process §8A** (stages/variants/selection/handoff/AI governance) + **concept art for 3D models §8B** (model-ready sheet spec: ortho turnaround/alignment, construction/parts, material + geometry-vs-texture callouts, AI view audit) | **30** (expanded 2026-12-27) | 04 (texel execution), 24 (lighting), 31 (cast look), 54 (paint craft), 72 (phases), 06/03/61/69/70 (subject sheets), 58 (verdict system), 74 (cost) |
| Asset pipeline, import validation, per-asset budgets, **tris allocation/counting, external-model wireframe triage, six-sign wireframe review, polygon distribution (§5.3–5.7)**, **model QC defect catalogue/detection/evidence (§16)** | **41** | 01, 02, 03, 12, 22, 54, 58 (verdict system), 60 |
| VFX construction + glow construction §16 (24 owns glow on/off look decision) | **15** (expanded 2026-12-27) | 24, 25, 70 (emissive tiers) |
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
| Behavioural touch/don't-touch map, CHANGELOG + playable-turnaround discipline | **`studio/07-BEHAVIOUR-TOUCH-MAP.md`** | 39 §19, 05 ticket template, 09 (design doc) |
| Parallel agents method + autonomous workflow loop (ticket contract, checkpoint/resume, budget/reserve gates, golden regression, simulated play) + **vibe-coding B pilot lanes/promotion/WIP/frozen-tree/isolation/senses/metrics (§19, one-cycle pilot)** | **39** (§18–§19) | 09 §13B–§13C (design verdict/slice intent), roles 14–16 (RACI only), 74 §10.1 (cost/fresh-context/research-stop) |
| Token/context economy: brief size, context inheritance/fork tax, step/tool-output/render-pass budgets, fan-out cost decision, effort tiers, cost per accepted ticket | **74** | 39 (topology/brief contract), 44 (research cost-per-claim), 58 (QC verdicts) |
| Research method + playbook making/lifecycle (§21A: template, freedom tag, fresh-executor test, prune/retire) | **44** | 39, 74 (token length), roles/17 (gap scoring/backlog) |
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
| Elyra shard-forms presentation/production, 12-shard count/allocations/choreography + transformation staging §10A | **70** (expanded 2026-12-27) | 07 (rules), 48 (numbers), 49, 15, 25, 31 |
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
| Traps, hazards, environmental dangers | **90** | 07, 06, 60, 53, 73 |
| Breakables, destruction, physics props | **91** | 03, 60, 41, 71, 79 |
| Death, respawn, failure recovery loop | **92** | 34, 20, 46, 62 |
| Crafting, alchemy, repair | **93** | 78, 71, 19, 82, 79 |
| Replay, New Game+, chapter select, completion marks | **94** | 65, 62, 20, 83, 88 |
| Sanctuary system: activation, closed service list, safety radius, cleanse ledger, shrine≠sanctuary | **95** | 21 (spacing), 06 (layout), 92 (respawn), 46 (travel UX), 78 (rest), 73 (cleanse) |
| Healing sources/cadence, recovery loop, anti-softlock (consumable model open) | **96** | 48 (numbers), 71 (items), 78 (rest), 82 (healer), 92, 95 |
| Door/gate states, keys, sealed gates, shortcut unlocks (no lockpicking) | **97** | 21 (macro gating), 71 (key items), 42, 80, 75, 43, 66 |
| Quest objective-type contracts, protect/defend/survive, objective failure/retry | **98** | 13 (quest writing), 66 (flags), 87, 92, 46 (markers), 17 |
| Ground surface-tag contract: footstep/splash/dust/bend/friction responses | **99** | 53 (ground/water), 14, 15, 45, 60, 85, 56 |
| Projectile/area-attack types, tells, pooling, caps | **100** | 07, 25, 60, 15, 77 |
| Drop tables, pickups, reward delivery, anti-farm | **101** | 19, 71, 82, 80, 91 |
| Sky states, horizon/backdrop layers, fog readability | **102** | 24, 72, 52, 21, 30 |
| Encounter lifecycle: spawn/aggro/leash/reset/waves | **103** | 17, 07, 87, 95, 66 |
| Runtime fault containment, safe fallback, fault injection | **104** | 20, 27, 83, 84, 38 |
| Screen transitions, chapter cards, loading presentation, death-return presentation | **105** | 83, 20, 55, 92, 95 |
| Floating combat text, damage numbers, combo readout caps | **106** | 07, 15, 16, 25, 76, 48 |
| Map discovery, fog of war, revealed areas, marker memory | **107** | 46, 21, 80, 95 |
| Celestial state: eclipse, moon phase, stars, story sky | **108** | 102, 72, 24, 59 |
| Audio spaces: reverb zones, occlusion, ambience layers | **109** | 14, 43, 99, 72 |
| Enemy variants, elite modifiers, rare treatments | **110** | 61, 17, 48, 103, 101 |
| Navmesh bake, clearance, off-mesh links, stuck recovery | **111** | 17, 60, 53, 06, 47 |
| Visual regression, golden captures, re-baseline rules | **112** | 27, 52, 58, 39 |
| Memory residency, shader-compile warm-up, hitch budgets | **113** | 08, 52, 20, 41, 40 |
| Content lint, schema/reference validation, canon locks | **114** | 56, 66, 40, 57 |
| Update staggering, tick rates, per-system ms budgets | **115** | 08, 52, 17, 47, 86, 119 |
| Event bus, cross-system messaging, ordering/lifecycle | **116** | 40, 66, 07, 16, 14 |
| Spatial partitioning, broadphase, proximity query API | **117** | 08, 60, 77, 42, 103 |
| Object pooling, reset contracts, allocation discipline | **118** | 15, 100, 106, 113, 40 |
| Fixed-tick determinism, seeds, input/golden replay | **119** | 40, 27, 57, 115, 116 |
| AI 2D sprite cleanup, batch consistency conformance, rejection codes | **120** | 04, 30, 31, 41, 22 |
| HD-2D depth/sorting/occlusion engine contract (§12) | **01** | 43, 50, 55, 52 |
| 2D sprite lighting maps, clamped anti-flat response | **04** | 24, 15, 52, 01 |
| 256×384 character atlas/memory/streaming packs (§17) | **41** | 52, 113, 20, 04 |
| Elyra damage-state stages/read (§6A) | **31** | 67, 05, 02, 30, 70, 96 |
| Balance designer job/RACI | **roles/18** | 48 (numbers) |
| Playbook gaps/index guard | **roles/17** | 44 |

## Single-source provisional numbers (validate on device; stricter wins)

**Authoritative perf budget table (audit order 1, 2026-12-28).** This table is the only
scene/perf budget to quote. Owners: **52** frame cost/renderer/presets, **41** per-asset
and scene counts, **29** device tiers, **08** device-proof method; this file tie-breaks
until device proof (08/52 bake-off, NOT RUN) replaces a row. Draw-call tiers are single-source here: **design ≤120 / target ≤150 / ship-block >300**. Superseded for authoring: 150-as-design, **180** (measured count/stale cap, never a budget), 200/350 (28), 500 ship-block (08/41), "few hundred" (52).
Other Playbooks keep ≤5-line summary + link here, never a second table.

| Knob | Canonical provisional | Source owner |
|---|---|---|
| Design FPS | **60** (90 optional, 120 gated opt-in, never design around 120) | 29/52 |
| Renderer | Mobile (Vulkan) primary intent; `gl_compatibility` claims are **verify-current** in `game/project.godot` — do not assert a flip has/hasn't happened without checking; Forward+ never; Compatibility fallback flavour only if low tier fails (29) — 52's "equally-tested" is an OPEN decision, interim do not build/test two flavours | 52/29 | [verify-current in `game/project.godot`; do not assert a renderer flip without checking]
| Draw calls incl. shadow/UI/VFX, worst view | **design ≤120 / target ≤150 / ship-block >300** (single source — other files point here, never restate; 180/200/350/500 mentions superseded, see above) | 52/41/29 via this file |
| Frame time, worst view @60 | **p95 ≤16.7 ms** sustained (soak last-5-min; device NOT RUN) | 52 |
| Rendered primitives/frame, worst view | **≤750k design** (=250k visible × ≤3 shadow/prepass redraw), **>750k review, >1.2M ship-block unproven** (41's old ≤1.2M design superseded) | 41/52 via this file |
| Resident texture VRAM, streamed set | **≤350 MB** | 41/28 |
| Visible tris, worst view | **≤250k pre-shadow** (41; 28/29 higher caps superseded) | 41 |
| Elyra tris | **Superseded for the 2D cast** (Elyra is a 256×384 sprite, no tris; old 8–12k is historical); enemy tris only if a 3D enemy is approved (41 §5.1 table is the only per-asset table) | 41 |
| Skinned on screen | ≤12 at 60 FPS design (≤8 in 120 opt-in; NPC crowds need LOD proof to exceed) | 41/28 |
| Shadow-casting lights | 1 directional + ≤2 dynamic | 41/52 |
| Render scale Medium @60 | **0.67** preset (52); design range 0.67–0.85 | 52 |
| Texel density | **128 px/m town** (64 px/m superseded), Elyra/NPC sprite 256×384 (128×160 superseded), ortho ~9 m (12 m superseded); hero atlas 256² (512 only on proof); painted 1024 px/m / 2048² superseded | 04 |
| Texture compression | Per-class: lossless small pixel atlases/UI/hero; ASTC large tiling/environment; never blanket VRAM on pixel atlases | 41/52/04 |
| GLB optimisation | **Only `gltfpack -noq -kn -km`** may touch engine GLBs. No Draco, no meshopt, no quantization (`KHR_mesh_quantization` refused), no KTX2/WebP until Blazium smoke proof. Never join rigged characters | 41 |
| Camera pitch | **UNDECIDED**: −30°/45° (2:1 dimetric) vs −35.264°/45° (true iso), phone A/B owed. **−26.57° is screen slope, never a camera pitch** | 50/01 |
| Input buffer | **200 ms canon** (07's 150/100 superseded) | canon/25 |
| Ultimate cost | 48 governs: 10–15% max HP test range, HP-actually-paid scaling or healing debt, cadence 45–75 s; 19's ~26% + kill-refund superseded (reopens 1 HP exploit) | 48 |
| Minimap | No live minimap in Ch1 (proposal, 46): objective chip + compass ticks + full map | 46 |
| Interiors Ch1 | 3 hero in-place interiors, shrine open, other houses honest facades, one-storey enterable | 43 |
| Audacity | NOT INSTALLED locally (historical: 4.0.2 has **no macros/scripting/batch**; batch = SoX/ffmpeg, also NOT INSTALLED locally) | tools/audacity (historical) |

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
   file's ownership, `studio/` README counts/newest line,
   studio `00`/`01`/`02` headers, lead ownership/RACI, `STATUS.md`,
   and affected roadmap/tickets. Scout owns, Lead E checks; not
   synced = not done.

## Studio operating contract (2026-12-28)

Lifecycle, authority and approval rules live in `../studio/OPERATING-CONTRACT.md`. This file remains authoritative for specialist subject ownership and playbook overlap, but cannot override canon, the contract or Neonyne's latest explicit direction.
