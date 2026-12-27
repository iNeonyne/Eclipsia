# Reference-game benchmarking and implementation loop

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

## Purpose
Use proven games as research material, not templates. The goal is to improve Eclipsia by identifying a design pattern, understanding why it works, adapting it to Eclipsia's canon/2D pixel-art/Blazium/Android constraints, prototyping it, and measuring whether it actually improves the game.

## Activation
Required for substantial work on:
- world/region/city/settlement/level/terrain/ground/route/POI design;
- combat, enemy behaviours, bosses, movement, skills and progression;
- pixel art, animation, lighting, VFX, camera and environment readability;
- UX, HUD, onboarding, accessibility, audio or narrative delivery;
- performance, production tooling, content pipelines and development workflow.
For minor isolated code fixes, use only when a comparable pattern is genuinely relevant.

## Reference selection
Choose the reference set for the question, not by habit. Use at least three useful titles when the task has enough breadth:
- one close genre/format comparison;
- one adjacent game with a strong solution to the specific design problem;
- one contrasting game that challenges the first idea.
Do not force a title into an area where it is not relevant.

Starting portfolio and canonical first-pass map:
- **Children of Morta** — closest comparison for isometric pixel-art action-RPG visual production, readable encounters, animation, biome identity and production tooling.
- **CrossCode** — action-RPG combat, movement/physics, ranged/melee/elemental puzzle logic, skill growth and dungeon pacing; not a direct isometric art match.
- **Hyper Light Drifter** — sharp combat feedback, enemy role differentiation, environmental storytelling, palette-led regions and landmark composition; top-down rather than Eclipsia's isometric camera.
- **UNSIGHTED** — interconnected ruined-city navigation, shortcuts, alternate routes, ability/tool reuse and consequence design; use route ideas, not its time-pressure mechanic.
- **Eastward** — distinctive towns, layered settlements, quirky local characters, decay/rebirth through place and visual storytelling; visual storytelling reference, not a direct combat or camera match.
- **Breath of the Wild / Elden Ring** — secondary macro-world references only: legibility, landmark networks, regional identity and handcrafted vertical composition. Never use their scale as Eclipsia scope guidance.
The active working reference set is recorded in ~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/REFERENCE_GAME_STUDIES.md and docs/ART_AND_LEVEL_DESIGN_BENCHMARK.md.

## Procedure

### 1. Define the Eclipsia problem before looking outward
Record:
- player-facing problem and current local scene/system/asset;
- the Eclipsia baseline (revision, scene, camera, scale, device if relevant);
- which dimension is being investigated;
- measurable acceptance criteria and guardrails;
- what is explicitly out of scope.
Do not start from "make it like game X". Start from a defect or opportunity in Eclipsia.

### 2. Research independently
For substantial cross-game studies, the coordinator dispatches separate read-only researchers to examine distinct titles or design dimensions. A separate critic challenges the selection and conclusions.
Priority of evidence:
1. developer postmortems, developer interviews, official devlogs, technical talks and official press kits;
2. direct gameplay evidence (recorded playthroughs, frame captures, hands-on observations) with scene/mission/time markers;
3. reputable design analyses with concrete visual or mechanical evidence;
4. store descriptions only for basic facts and advertised feature claims.
Community comments/reviews can generate questions but do not by themselves prove a design principle.

Each claim must be labelled:
- **Observed:** directly visible in gameplay, an official source, or a documented production account;
- **Interpretation:** the researcher's explanation of why it may work;
- **Hypothesis:** an Eclipsia adaptation that still needs testing.
Record source URL, author/organisation, publication date, game version/platform when known, and precise timestamp/scene reference for video evidence. Distinguish the date of a source from the game version it describes.

### 3. Build a comparison matrix
For each reference, capture:
- design problem it solves;
- pattern/mechanic/art-direction choice;
- how it works (not just how it looks);
- strengths and trade-offs;
- evidence and confidence;
- Eclipsia relevance and incompatibilities;
- smallest prototype or implementation candidate;
- metric/playtest question that decides whether to adopt it.

Do not turn taste into fact. A colourful screenshot is not evidence that a palette system works. A large map is not evidence that navigation is good.

### 4. Translate, do not copy
Extract an abstract principle. Then redesign it for Eclipsia:
- preserve the approved GDD, characters, world history, combat rules and chapter authority;
- preserve directly authored 2D isometric pixel art and 256 PPU production;
- retain 120 FPS rendering / 60 Hz combat simulation targets and Android memory/thermal limits;
- preserve touch readability, collision/sorting, wall topology and streaming boundaries;
- use free tools/assets only unless the owner explicitly approves spend.
Never copy code, sprites, textures, animation sheets, level layouts, music, dialogue, distinctive characters, or proprietary visual motifs. Rebuild the underlying principle with original Eclipsia content.

### 5. Prototype and test
Start with the smallest reversible slice. For uncertain or subjective choices, make two controlled variants against the current baseline. Lock the hypothesis, acceptance metrics and guardrails before judging the variants.

Use the relevant evidence:
- level/world: fixed-camera comparison, route graph, player walk-through, landmark visibility, dead-space and branch-payoff checks;
- combat: hit-confirm/telegraph capture, reaction windows, TTK, enemy-role coverage, dodge clearance and controller/touch tests;
- pixel art: native and gameplay-size captures, grayscale, varied backgrounds, sprite/animation consistency and repetition audit;
- UX: unaided first-run or blind playtest, task completion, misclicks, hesitation and comprehension;
- performance: same scene/build/device/thermal state, frame time, allocations, memory, draw calls and thermals;
- narrative/audio: context and emotional function, continuity, motif distinction, readability and player comprehension.
Record what was not testable. Do not equate visual similarity with quality.

### 6. Implement and independently review
If evidence supports the adaptation, the domain team implements it in a bounded ticket. A different reviewer checks the result against the baseline, Eclipsia's design bible and the measured hypothesis. The maker cannot approve their own result.
If evidence is weak or the adaptation does not improve the baseline, reject it or keep it as a clearly labelled experiment.

### 7. Learn permanently
Update ~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/REFERENCE_GAME_STUDIES.md with:
- study date and scope;
- references and source links;
- adopted/rejected/watch decisions;
- what Eclipsia changed;
- proof/revision/results;
- revisit trigger for unresolved ideas.
Update the owning domain skill or production bible only when a lesson is proven and broadly reusable. Do not duplicate the whole study in multiple docs.

## Required output
For every substantial benchmark task:
1. a short source/evidence comparison;
2. an Eclipsia-specific implementation hypothesis;
3. a prototype or implementation ticket;
4. validation results against the previous baseline;
5. a decision: adopt, iterate, reject or watch;
6. a durable note in ~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/REFERENCE_GAME_STUDIES.md.
A research-only report is incomplete when the requested task is to improve the game and a safe in-scope implementation can be made.

## References
- Project benchmark: docs/ART_AND_LEVEL_DESIGN_BENCHMARK.md
- Project lessons ledger: ~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/REFERENCE_GAME_STUDIES.md
- Process / evidence: ../game_making_workflow/agent-decision-protocol.md and ../game_making_workflow/continuous-improvement-merge.md
