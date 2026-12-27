# Eclipsia workflow, evidence and architecture detail

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

> Moved verbatim from `eclipsia_game_dev/SKILL.md` in the 2026-12-26 skills refactor (selective loading). Content preserved; this file is the canonical detail, SKILL.md keeps the stub.

## Workflow, evidence and architecture invariants
- Parallel subagents, disjoint files, one integrator, reviewer + playtester; coordinator decides
  count/roles/tickets (Neonyne does not control agents); one status digest, no per-agent spam;
  art batches run the seven-role art team (Neonyne, 2026-12-26): Descriptor → Concept
  (Consistency/QC sign-off before batching; Neonyne only for new canon/identity) → Makers → Consistency → QC → Integrator → Playtest,
  makers never checking their own batch (`game_making_workflow` SKILL.md §7);
  review code up front, no whack-a-mole fix cycles. Small approved tickets: goal in player
  terms, acceptance checks, files in/out of scope, canon/performance constraints,
  build/test/screenshot commands, risk flags
  (save/updater/permissions/network/licences/secrets). Process, review freeze and release gate:
  `game_making_workflow`.
- App pipeline (one app per job; versions/paths/licences in `~/workspace/tools/APPS.md`):
  LibreSprite/Aseprite-compatible direct 2D sprite authoring, Blazium TileMapLayer maps (Tiled greybox/reference only), Inkscape
  icons, LMMS music, Audacity clean, ffmpeg capture, PIL validator/packer only, oxipng PNG
  shrink, Git LFS large binaries. Pin tool versions; production artwork is direct 2D pixel art only;
  vendor its code. Ticket evidence names the app gate run or why it was skipped.
- Roadmap order after Gate 1A and its device verdict: open-world region foundation (gdd §30), Phase 3
  progression, Phases 4–6 Arcs I–III, Phase 7 art/audio/UI, Phase 8 release plumbing, Phase 9
  post-launch. Planning detail: `game_making_workflow/planning-roadmap-merge.md`; planning never
  invents features or canon, and there is no Phase 0 restart.
- Evidence before "done": headless parse/import clean, Autowork pass,
  in-game capture at phone size, current test device FPS/thermal
  numbers for feel/perf claims (truth ladder in
  `../blazium_android_game_builds/SKILL.md`). Prove Android packaging
  early with a throwaway APK at milestone start and after engine/
  template/preset/import changes, same environment/caches as the
  final export. Headless/desktop runs never prove APK packaging. Freeze the project during packaging/screenshots/autotests, record
  the state built from, label packages built while fix agents were editing as stale, and audit
  partial untested edits after a stopped fix pass before resuming. Internal checks alone never
  make a demo "ready". Prove a smaller playable slice on device before scaling content when
  feel/readability/performance is the open question.
- Data-driven everything with stable string IDs; validation fails the build on missing
  refs/canon violations; story content separate from world/system
  data. Blazium architecture: separate story/world data, gameplay
  rules and presentation; small nodes/scenes, no giant manager;
  Resources (`.tres`)/validated JSON → typed GDScript; no story text
  in combat code or chapter logic in generic systems; semantic
  InputMap actions only; signals at module boundaries; versioned
  saves resilient to added/missing fields (atomic writes + backup,
  refuse-newer/migrate-older, plain-data stable IDs validated before
  applying, autosave separate file at safe boundaries); centralised
  pixel import policy (256 PPU new art, nearest, lossless);
  reproducible Autowork tests for cooldown independence, resource
  separation, save/load and sanctuary behaviour. No DI container/
  router/renderer migration, second dialogue system, FMOD/Wwise or
  behaviour-tree adoption without a tool-evaluation decision.
- Gate 1A acceptance: fresh-save playthrough start→boss→sanctuary, no soft-locks; skill elements
  immutable at runtime; cooldowns independent, repair/ultimate separate; ultimate never below 1
  HP; bestiary closed in combat; rare variants unmarked (no sting); known issues documented.

