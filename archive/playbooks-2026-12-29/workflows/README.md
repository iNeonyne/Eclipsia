# Eclipsia Studio Playbooks

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: coordinator — index only; locks/tool status/ownership: [BOUNDARIES.md](BOUNDARIES.md). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.

## How to use

1. Find first: [ROUTER.md](ROUTER.md) or
   `python3 workflows/find_playbook.py "<task>"`; search inside with
   `--grep "<term>"` (banned/excluded/dead-scope terms return a fence).
2. Read the owner Playbook (BOUNDARIES says who owns what); name it in
   the ticket/brief; turn its checklist into ticket items. Files over
   800 lines open with a `> Summary:` card (section map) after the
   header — skim that first, then read the sections your ticket needs.
3. Current locks: BOUNDARIES PB-D1–PB-D15 amended 2026-12-29 (3D detailed anime, Unity proof, grey Chapter 1, placeholders, idle 0 floating crystals, no weapon now, 3 blue spine cores, no hard RAM cap, no borders, M2 meshes only, MC hourly only) — text
   contradicting them unqualified is a defect to fix, not follow.
   Record PASS / FAIL / NOT RUN / BLOCKED honestly (NOT RUN needs owner
   + unblock condition). Independent code QC; no independent art-QC
   gate — the user's look verdict decides art and is final
   (BOUNDARIES PB-D14). Art candidate → **126 + `skills/art-review/`**
   packet (role 05) → Neonyne verdict; MC identity = 30/31 + 147/138/142/143/144/145/146 (candidate ≠ final; strictly-final art 0). Historical sprite conformance: `python3 tools/studio/sprite_validator.py <png-or-dir> --tier elyra` (121, reference only).
4. Header spec (single source): BOUNDARIES.md "Playbook header spec"
   — point there, do not restate a variant here.
5. Standing rule: adding/merging/retiring a Playbook syncs, in the same
   change, this index, ROUTER/finder, BOUNDARIES ownership, and studio
   counts/headers. Not synced = not done. Playbook Scout
   (`roles/17-playbook-scout.md`) guards gaps and this index.
6. Excluded: localization, marketing, monetization. Accessibility is
   in scope (baseline, role 09). Desktop/WASD/gamepad = dead scope.

## Index

Counts (2026-12-29, reconciled): **152 topics** (01–154 excl. cut
11/36; 122–128 added 2026-12-28 gap audit; 129–136 added 2026-12-28
mr-mak adoption; 137 two-Muse studio added 2026-12-28; 138 image-to-3D mesh + 139 Marmor workflow + 140 parallel 3D modelling + 141 texture making + 142 anime hair mesh + 143 anime face mesh + 144 character rigs & bones  + 145 3D animation + 146 Unity/Unity 7  + 147 concept art + 148 world planning + 149 rigged sprite character + 150 pretty 2D environment depth + 151 fluid combat VFX  + 152 camera/sorting/performance/proof + 153 rig sprite part making + 154 chibi pixel character added 2026-12-29), **16 roles** (07→06, 15→14 merged, stubs deleted),
**28 tool files** (+ tools/README; pixelorama added),
**166 finder routes** (find_playbook.py ROUTES = ROUTER.md rows),
**8 skill packs** (skills/*/SKILL.md).
Audit record:
[AUDIT-2026-12-27.md](AUDIT-2026-12-27.md) (historical).

| # | Topic Playbook | Title (from file H1) |
|---|---|---|
| 01 | [01-godot-3d-isometric.md](01-godot-3d-isometric.md) | 3D Isometric Game in Godot / Blazium |
| 02 | [02-blender-character.md](02-blender-character.md) | Sprite-Cast Production: Detailed 2D Cast for the 3D Iso Town |
| 03 | [03-prop-modeling.md](03-prop-modeling.md) | Prop Modelling Craft & Reuse Library System |
| 04 | [04-pixel-textures-3d.md](04-pixel-textures-3d.md) | Pixel-Art Style for 3D + Pixel Textures |
| 05 | [05-rig-animation.md](05-rig-animation.md) | 2D Rig + Animation Craft: HD-2D Sprite Cast |
| 06 | [06-level-town-design.md](06-level-town-design.md) | Game Maps & Map Making: Level + Town Design & Production |
| 07 | [07-combat-design.md](07-combat-design.md) | Action Combat Design + Implementation Workflow (Telegraphs, Dash, Combos) |
| 08 | [08-mobile-performance-godot.md](08-mobile-performance-godot.md) | Mobile Performance for Godot / Blazium 3D |
| 09 | [09-game-design-studio-process.md](09-game-design-studio-process.md) | Game Design Studio Process: GDD + Preproduction |
| 10 | [10-roadmap-studio-process.md](10-roadmap-studio-process.md) | How Big Studios Build Game Roadmaps & Milestones |
| 12 | [12-blender-3d-modeling-deep.md](12-blender-3d-modeling-deep.md) | Blender 3D Modeling Deep Reference |
| 13 | [13-game-writing-story-dialogue-lore-quests.md](13-game-writing-story-dialogue-lore-quests.md) | Game Writing: Story, Dialogue, Lore, Quests |
| 14 | [14-audio-music.md](14-audio-music.md) | Audio & Music: Design and Implementation |
| 15 | [15-vfx.md](15-vfx.md) | VFX Workflow (Particles, Shaders, Trails, Telegraphs, Weather) |
| 16 | [16-ui-ux.md](16-ui-ux.md) | UI/UX Workflow: HUD, Touch, Dialogue, Journal & Menus |
| 17 | [17-enemy-ai.md](17-enemy-ai.md) | Enemy AI Workflow (Perception, Brains, Steering, Tokens) |
| 18 | [18-boss-design.md](18-boss-design.md) | Boss Design Workflow (Phases, Telegraphs, Arena, Tuning) |
| 19 | [19-economy-progression.md](19-economy-progression.md) | Economy & Progression Workflow (Levels, Crystals, Forms, Sanctuaries) |
| 20 | [20-save-streaming.md](20-save-streaming.md) | Save System + World Streaming (in depth) |
| 21 | [21-world-design-open-world.md](21-world-design-open-world.md) | World Design: Open World, Regions, Routes, Gating, Density |
| 22 | [22-tools-needed-3d-iso.md](22-tools-needed-3d-iso.md) | Tools Needed: HD-2D Cast + 3D Isometric Town (free stack) |
| 23 | [23-analytics-telemetry.md](23-analytics-telemetry.md) | Analytics, Telemetry, Privacy & Playtest Metrics |
| 24 | [24-shader-lighting-3d-iso.md](24-shader-lighting-3d-iso.md) | Shader & Lighting: HD-2D Cast in 3D Isometric Town |
| 25 | [25-animation-combat-feel.md](25-animation-combat-feel.md) | Animation + Combat Feel / Game-Feel Juice |
| 26 | [26-procedural-generation.md](26-procedural-generation.md) | Procedural Generation (PCG): Authored World, Generated Dressing |
| 27 | [27-qa-playtest.md](27-qa-playtest.md) | QA + Playtest |
| 28 | [28-engine-blazium-godot-deep.md](28-engine-blazium-godot-deep.md) | Engine Deep Dive: Blazium / Godot for HD-2D Mobile |
| 29 | [29-mobile-only-android.md](29-mobile-only-android.md) | Mobile-Only Android: Touch, Performance, Play Store |
| 30 | [30-art-direction-bible.md](30-art-direction-bible.md) | Art Direction Bible: Pillars, HD-2D Style Lock, Palette |
| 31 | [31-character-design.md](31-character-design.md) | Character Design: HD-2D Sprite Cast, Silhouette, Mobile Iso Read |
| 32 | [32-environment-storytelling.md](32-environment-storytelling.md) | Environment Storytelling: Props, Ruin, Lived-In Detail, Lore Tiers |
| 33 | [33-tutorial-onboarding.md](33-tutorial-onboarding.md) | Tutorial & Onboarding Playbook (First 5 / 15 / 60 Minutes) |
| 34 | [34-difficulty-balancing.md](34-difficulty-balancing.md) | Difficulty & Balancing Playbook (Assists, Tuning, Death Loop) |
| 35 | [35-release-google-play.md](35-release-google-play.md) | Release & Google Play Playbook (AAB, Tracks, Signing, Rollout) |
| 37 | [37-version-control-backup.md](37-version-control-backup.md) | Version Control & Backup Playbook |
| 38 | [38-security-privacy.md](38-security-privacy.md) | Security & Privacy Playbook |
| 39 | [39-agents-parallel-work.md](39-agents-parallel-work.md) | Agents Working in Parallel: Decomposition, Coordination, Integration |
| 40 | [40-coding-gdscript-architecture-testing-optimization.md](40-coding-gdscript-architecture-testing-optimization.md) | Coding: GDScript, Godot Architecture, Testing, Code Optimization |
| 41 | [41-asset-pipeline-import-validation.md](41-asset-pipeline-import-validation.md) | Asset Production Pipeline + Import Validation |
| 42 | [42-interaction-system-interactables.md](42-interaction-system-interactables.md) | Interaction System & Interactables: Talk, Doors, Pickups, Sanctuary, Quest Objects |
| 43 | [43-interiors-roof-occlusion-transitions.md](43-interiors-roof-occlusion-transitions.md) | Interiors, Roof/Wall Occlusion & Transitions |
| 44 | [44-how-to-research-game-dev.md](44-how-to-research-game-dev.md) | How to Research Game Dev (in depth) |
| 45 | [45-vegetation-nature-foliage-performance.md](45-vegetation-nature-foliage-performance.md) | Vegetation / Nature Art + Foliage Performance |
| 46 | [46-map-navigation-fast-travel-quest-tracking.md](46-map-navigation-fast-travel-quest-tracking.md) | Map / Navigation UX, Fast Travel & Quest Tracking |
| 47 | [47-ambient-npc-town-life-companion.md](47-ambient-npc-town-life-companion.md) | Ambient NPC / Town Life + Companion Follower |
| 48 | [48-game-balance.md](48-game-balance.md) | Game Balance (Whole-Game Coherence: Forms, Encounters, Progression, Rewards) |
| 49 | [49-skills-and-skill-trees.md](49-skills-and-skill-trees.md) | Skills & Skill Trees (Active Verbs, Builds, Respec) |
| 50 | [50-isometric-game-design.md](50-isometric-game-design.md) | Isometric Game Design |
| 51 | [51-icon-making-game-ui.md](51-icon-making-game-ui.md) | Icon Making: Game UI Glyphs, Skill/Status/Item Icons, Launcher Identity |
| 52 | [52-rendering-godot-mobile.md](52-rendering-godot-mobile.md) | Rendering: Godot/Blazium on Mobile (Android) |
| 53 | [53-terrain-ground-roads-water.md](53-terrain-ground-roads-water.md) | Terrain, Ground, Roads & Water Production |
| 54 | [54-hand-painted-pixel-texture-production.md](54-hand-painted-pixel-texture-production.md) | Hand-Painted Pixel-Texture Production Craft |
| 55 | [55-cutscene-dialogue-staging.md](55-cutscene-dialogue-staging.md) | Cutscene & Dialogue Staging (in-engine cinematics) |
| 56 | [56-content-authoring-tools-data-design.md](56-content-authoring-tools-data-design.md) | Content Authoring Tools & Data Design |
| 57 | [57-ci-headless-build-test-automation.md](57-ci-headless-build-test-automation.md) | CI / Headless Build & Test Automation (local-first) |
| 58 | [58-qc-quality-control.md](58-qc-quality-control.md) | QC: Quality Control (Independent Inspection + Acceptance Gates) |
| 59 | [59-lore-worldbuilding-canon-continuity.md](59-lore-worldbuilding-canon-continuity.md) | Lore & Worldbuilding: Canon System, Cultures, Naming, Continuity |
| 60 | [60-character-controller-physics-collision.md](60-character-controller-physics-collision.md) | Character Controller, Physics & Collision (3D Movement System) |
| 61 | [61-enemy-creature-roster-design.md](61-enemy-creature-roster-design.md) | Enemy & Creature Roster Design |
| 62 | [62-chapter-arc-structure-pacing.md](62-chapter-arc-structure-pacing.md) | Chapter & Arc Structure: Pacing, Hooks, Load Balance |
| 63 | [63-character-arcs-antagonist-design.md](63-character-arcs-antagonist-design.md) | Character Arcs & Antagonist Design: Earning Change in Playable Scenes |
| 64 | [64-scene-writing-craft-dialogue.md](64-scene-writing-craft-dialogue.md) | Scene-Writing Craft: Beats, Subtext, Silence, Phone Dialogue |
| 65 | [65-branching-consequence-endings.md](65-branching-consequence-endings.md) | Branching, Consequence & Endings: Choice Architecture for a Fixed Story |
| 66 | [66-narrative-systems-integration.md](66-narrative-systems-integration.md) | Narrative Systems Integration: Flags, Order Protection, Reachability |
| 67 | [67-dialogue-portraits-expression-art.md](67-dialogue-portraits-expression-art.md) | Dialogue Portraits & Expression Art (2D portraits LOCKED) |
| 68 | [68-post-launch-chapter-content-update-pipeline.md](68-post-launch-chapter-content-update-pipeline.md) | Post-Launch Chapter Content Update Pipeline |
| 69 | [69-modular-architecture-building-kit.md](69-modular-architecture-building-kit.md) | Modular Architecture & Building Kit |
| 70 | [70-elyra-shard-forms-production.md](70-elyra-shard-forms-production.md) | Elyra Weapon Forms (Dual Daggers Live; 12-Shard System Paused) |
| 71 | [71-inventory-items-consumables-key-items.md](71-inventory-items-consumables-key-items.md) | Inventory, Items, Consumables & Key Items |
| 72 | [72-weather-day-night-gameplay.md](72-weather-day-night-gameplay.md) | Weather + Day/Night as a Gameplay System (conditional) |
| 73 | [73-corruption-system-design-production.md](73-corruption-system-design-production.md) | Corruption System: Design, Production, and Chapter 1 Scope |
| 74 | [74-token-economy-lean-briefs.md](74-token-economy-lean-briefs.md) | Token Economy & Lean Briefs (agent cost without quality loss) |
| 75 | [75-puzzle-design-shard-environment.md](75-puzzle-design-shard-environment.md) | Puzzle Design (Dual-dagger & environmental puzzles) |
| 76 | [76-status-effects-elements-poise.md](76-status-effects-elements-poise.md) | Status Effects, Elements & Poise/Stagger |
| 77 | [77-targeting-soft-lock-aim.md](77-targeting-soft-lock-aim.md) | Targeting, Soft Lock & Aim Assist (touch iso) |
| 78 | [78-cooking-food-rest.md](78-cooking-food-rest.md) | Cooking, Food & Rest (Elyra learns to enjoy eating) |
| 79 | [79-town-restoration-rebuilding.md](79-town-restoration-rebuilding.md) | Town Restoration & Rebuilding Progression |
| 80 | [80-secrets-collectibles-discovery.md](80-secrets-collectibles-discovery.md) | Secrets, Collectibles & Discovery Rewards |
| 81 | [81-factions-reputation-standing.md](81-factions-reputation-standing.md) | Factions, Reputation & Standing (memory, not meters) |
| 82 | [82-vendors-shops-services.md](82-vendors-shops-services.md) | Vendors, Shops & Services |
| 83 | [83-front-end-game-flow-screens.md](83-front-end-game-flow-screens.md) | Front-End & Game-Flow Screens (title/pause/settings) |
| 84 | [84-dev-tools-debug-gyms.md](84-dev-tools-debug-gyms.md) | Dev Tools, Debug Menus & Test Gyms |
| 85 | [85-traversal-movement-verbs.md](85-traversal-movement-verbs.md) | Traversal & Movement Verbs |
| 86 | [86-wildlife-ambient-animals.md](86-wildlife-ambient-animals.md) | Wildlife & Ambient Animals |
| 87 | [87-dynamic-world-events.md](87-dynamic-world-events.md) | Dynamic World Events & Ambushes |
| 88 | [88-minigames-challenge-trials.md](88-minigames-challenge-trials.md) | Minigames & Challenge Trials |
| 89 | [89-festivals-calendar-events.md](89-festivals-calendar-events.md) | Festivals & Calendar Events |
| 90 | [90-traps-hazards-environmental-dangers.md](90-traps-hazards-environmental-dangers.md) | Traps, Hazards & Environmental Dangers |
| 91 | [91-breakables-destruction-physics-props.md](91-breakables-destruction-physics-props.md) | Breakables, Destruction & Physics Props |
| 92 | [92-death-respawn-failure-recovery.md](92-death-respawn-failure-recovery.md) | Death, Respawn & Failure Recovery |
| 93 | [93-crafting-alchemy-repair.md](93-crafting-alchemy-repair.md) | Crafting, Alchemy & Repair |
| 94 | [94-replay-new-game-plus-chapter-select.md](94-replay-new-game-plus-chapter-select.md) | Replay, New Game+ & Chapter Select |
| 95 | [95-sanctuary-system-services.md](95-sanctuary-system-services.md) | Sanctuary System & Services |
| 96 | [96-healing-recovery-loop.md](96-healing-recovery-loop.md) | Healing & Recovery Loop |
| 97 | [97-locks-keys-doors-shortcuts.md](97-locks-keys-doors-shortcuts.md) | Locks, Keys, Doors & Shortcuts |
| 98 | [98-quest-objective-types-failure.md](98-quest-objective-types-failure.md) | Quest Objective Types & Objective Failure |
| 99 | [99-surface-material-response.md](99-surface-material-response.md) | Surface & Material Response |
| 100 | [100-projectiles-area-attacks.md](100-projectiles-area-attacks.md) | Projectiles & Area Attacks |
| 101 | [101-drops-pickups-reward-delivery.md](101-drops-pickups-reward-delivery.md) | Drops, Pickups & Reward Delivery |
| 102 | [102-sky-horizon-atmosphere.md](102-sky-horizon-atmosphere.md) | Sky, Horizon & Atmosphere |
| 103 | [103-encounter-spawning-aggro-reset.md](103-encounter-spawning-aggro-reset.md) | Encounter Spawning, Aggro & Reset |
| 104 | [104-fault-recovery-safe-fallback.md](104-fault-recovery-safe-fallback.md) | Fault Recovery & Safe Fallback |
| 105 | [105-screen-transitions-loading-presentation.md](105-screen-transitions-loading-presentation.md) | Screen Transitions & Loading Presentation |
| 106 | [106-floating-combat-feedback.md](106-floating-combat-feedback.md) | Floating Combat Feedback |
| 107 | [107-map-discovery-fog-of-war.md](107-map-discovery-fog-of-war.md) | Map Discovery & Fog of War |
| 108 | [108-celestial-cycle-eclipse-moon-stars.md](108-celestial-cycle-eclipse-moon-stars.md) | Celestial Cycle: Eclipse, Moon & Stars |
| 109 | [109-audio-spaces-reverb-occlusion.md](109-audio-spaces-reverb-occlusion.md) | Audio Spaces: Reverb, Occlusion & Ambience Layers |
| 110 | [110-enemy-variants-elite-modifiers.md](110-enemy-variants-elite-modifiers.md) | Enemy Variants & Elite Modifiers |
| 111 | [111-navmesh-pathfinding-authoring.md](111-navmesh-pathfinding-authoring.md) | Navmesh & Pathfinding Authoring |
| 112 | [112-visual-regression-golden-captures.md](112-visual-regression-golden-captures.md) | Visual Regression & Golden Captures |
| 113 | [113-memory-shader-compile-stutter.md](113-memory-shader-compile-stutter.md) | Memory & Shader-Compile Stutter |
| 114 | [114-content-lint-data-validation.md](114-content-lint-data-validation.md) | Content Lint & Data Validation |
| 115 | [115-update-staggering-tick-budgets.md](115-update-staggering-tick-budgets.md) | Update Staggering & Tick Budgets |
| 116 | [116-event-bus-decoupled-messaging.md](116-event-bus-decoupled-messaging.md) | Event Bus & Decoupled Messaging |
| 117 | [117-spatial-partitioning-query-layer.md](117-spatial-partitioning-query-layer.md) | Spatial Partitioning & Query Layer |
| 118 | [118-pooling-allocation-discipline.md](118-pooling-allocation-discipline.md) | Pooling & Allocation Discipline |
| 119 | [119-deterministic-fixed-tick-replay.md](119-deterministic-fixed-tick-replay.md) | Deterministic Fixed-Tick Simulation & Input Replay |
| 120 | [120-ai-2d-sprite-cleanup-consistency.md](120-ai-2d-sprite-cleanup-consistency.md) | AI 2D Sprite Cleanup & Consistency |
| 121 | [121-hd2d-sprite-cast-contract.md](121-hd2d-sprite-cast-contract.md) | HD-2D Sprite Cast Contract |
| 122 | [122-portrait-dialogue-expression-production.md](122-portrait-dialogue-expression-production.md) | Portrait & Dialogue Expression Production |
| 123 | [123-weapon-shard-layer-production.md](123-weapon-shard-layer-production.md) | Weapon Layer Production (Short Dual Crystal Daggers; 12-Shard Route Paused) |
| 124 | [124-total-size-budget-12gb.md](124-total-size-budget-12gb.md) | Total Size Budget: 12 GB Optimize Target, No Hard Cap (Allocation, Play Packs, Growth Gates) |
| 125 | [125-chapter-estimation-eta.md](125-chapter-estimation-eta.md) | Chapter Estimation & ETA |
| 126 | [126-art-agent-review-protocol.md](126-art-agent-review-protocol.md) | Art Agent Review Protocol |
| 127 | [127-sprite-sheet-making-pixelorama.md](127-sprite-sheet-making-pixelorama.md) | Sprite-Sheet Making with Pixelorama |
| 128 | [128-hd2d-fit-integration-proof.md](128-hd2d-fit-integration-proof.md) | HD-2D Fit Integration Proof (Sprite-in-Town) |
| 129 | [129-studio-knowledge-handoffs-portable-skills.md](129-studio-knowledge-handoffs-portable-skills.md) | Studio Knowledge, Handoffs & Portable Skills |
| 130 | [130-video-watch.md](130-video-watch.md) | Video Watch: Frame Sampling & Motion Review |
| 131 | [131-image-reference-ledger.md](131-image-reference-ledger.md) | Image-Reference Ledger |
| 132 | [132-workspace-authoring.md](132-workspace-authoring.md) | Workspace Authoring (roadmap cards, hourly on-the-hour pretty-card updates, reports) |
| 133 | [133-hd2d-production-routing.md](133-hd2d-production-routing.md) | HD-2D Production Routing |
| 134 | [134-materials-bake-checklist.md](134-materials-bake-checklist.md) | Materials-to-Game Bake Checklist (3D Town Props) |
| 135 | [135-motion-take-ledger.md](135-motion-take-ledger.md) | Motion Take Ledger (Light) |
| 136 | [136-freshness-single-source-truth.md](136-freshness-single-source-truth.md) | Freshness & Single Source of Truth |
| 137 | [137-two-muse-studio.md](137-two-muse-studio.md) | Two-Muse Studio: Lane Split, Claim Board & Cross-Muse QC |
| 138 | [138-image-to-3d-mesh.md](138-image-to-3d-mesh.md) | Image-to-3D Mesh: Refs, Routes, Costs, Cleanup, Rig & QC |
| 139 | [139-marmor-workflow.md](139-marmor-workflow.md) | Marmor Workflow: Fast Props, Textures, LODs & Collision |
| 140 | [140-parallel-3d-modelling.md](140-parallel-3d-modelling.md) | Parallel 3D Modelling: When to Split, When to Keep One Mesh |
| 141 | [141-texture-making.md](141-texture-making.md) | Texture Making: UV, Paint, Bake, Atlas, Emissive & QC |
| 142 | [142-anime-hair-mesh.md](142-anime-hair-mesh.md) | Anime Hair Mesh: Sculpted Clumps, Cards, Curves & QC |
| 143 | [143-anime-face-mesh.md](143-anime-face-mesh.md) | Anime Face Mesh: Proportions, Loops, Eyes, Expressions & QC |
| 144 | [144-character-rigs-bones.md](144-character-rigs-bones.md) | Character Rigs & Bones: Skeleton, Weights, Cloth/Hair Chains, Retarget & QC |
| 145 | [145-3d-animation.md](145-3d-animation.md) | 3D Animation: Clips, Locomotion, Combat, Secondary & QC |
| 146 | [146-unity-unity7.md](146-unity-unity7.md) | Unity & Unity 7: Evaluation, URP Mobile Iso, Humanoid, Addressables, Android, MCP & Godot Migration |
| 147 | [147-concept-art.md](147-concept-art.md) | Concept Art: Detailed Anime & World Keyframes, Variants, Consistency & 3D Handoff |
| 148 | [148-world-planning.md](148-world-planning.md) | World Planning: Open Isometric, Chapter 1 Spine, Soft Gating, Streaming & Unity Grey Rebuild |
| 149 | [149-rigged-sprite-character.md](149-rigged-sprite-character.md) | Rigged Sprite Character: Fluid Pixel Top-Down, Paper-Doll Parts & Elyra Locks |
| 150 | [150-pretty-2d-environment-depth.md](150-pretty-2d-environment-depth.md) | Pretty 2D Environment & Depth: Painted Ground, Scatter, Layered Town, No 3D Buildings |
| 151 | [151-fluid-combat-vfx.md](151-fluid-combat-vfx.md) | Fluid Combat VFX: Slash Arcs, Ground Rings, Dash Afterimages & Hit Feel |
| 152 | [152-camera-sorting-performance-proof.md](152-camera-sorting-performance-proof.md) | Camera, Sorting, Performance & Proof Gate: Route B 2.5D, Route A Fallback, POCO Arena Slice |
| 153 | [153-rig-sprite-part-making.md](153-rig-sprite-part-making.md) | Rig Sprite Part Making: Reference vs Source, Selection, Alpha, Pivots, Painted-Under & QC |
| 154 | [154-chibi-pixel-character.md](154-chibi-pixel-character.md) | Chibi Pixel Character: Sprite Sheet, Directions, Animation, Consistency & Game Size |
| — | [skills/README.md](skills/README.md) | Portable skills (8 candidate packs): sprite-cast, art-review, weapon-layer, sprite-sheet, residency, handoff, video-watch, image-ledger |
| — | [BOUNDARIES.md](BOUNDARIES.md) | Locks PB-D1–PB-D15, tool status, ownership, header spec (single source) |
| — | [ROUTER.md](ROUTER.md) | Task → playbooks (generated from find_playbook.py ROUTES; edit there) |
| tools/ | [tools/README.md](tools/README.md) | Per-tool files; installed truth in BOUNDARIES Tool Status |
| roles/ | [roles/README.md](roles/README.md) | RACI/handoffs + coverage matrix 61–137; topics own rules/numbers |
| — | [eclipsia-roadmap-draft.md](eclipsia-roadmap-draft.md) | HISTORICAL; working roadmap `studio/03-ROADMAP-P0-P1.md` |

## Suggested order for Chapter 1

09 pillars/GDD → 10 roadmap gates → 01 camera/pipeline → 121+120+31
Elyra sprite cast → 03+04 town kit → 06 Briarford greybox → 07 combat
prototype → vertical slice verdict → 52/08 device proof early.
