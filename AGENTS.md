# AGENTS.md — Eclipsia

## Overview
- Dark-fantasy isometric pixel action RPG, Unity 6000.3.31f1 C#, Android-first, 120 FPS render / 60 Hz sim.
- Story-driven 12-chapter working outline (not a hard limit). Start: README.md, then docs/, story/, skills/.

## Authority
- User explicit instruction > skills > defaults. Canon: docs/gdd-canon.md; roadmap: docs/06_ROADMAP_AND_ACCEPTANCE.md.
- Neonyne gates only: verdict, publish, spend, delete. Coordinator owns agents/tickets/parallelism.
- No publish/APK send/spend/delete without explicit go. Agents-only development.

## Agent runtime and autonomous studio
- Muse Code is the primary coding-agent runtime. Start at .agents/skills/eclipsia-autonomous-studio/SKILL.md; runtime setup and launch recipe: tools/muse/README.md; named role definitions: tools/muse/agents.json.
- For substantial tasks, the lead coordinates: discover → plan → challenge plan → implement in isolated worktrees → test → independent review → repair/retest → integrate → improve → report. Use Muse Workflows when available; otherwise delegate bounded subagents.
- Fan out by dependency graph and available runtime capacity. Do not impose a project-level fixed team-size cap or fixed hierarchy depth. Queue independent tasks; isolate every parallel writer. Runtime/account/CPU limits still apply (Muse Workflows currently document up to 1,000 child tasks over a workflow lifetime and CPU-derived active concurrency capped at 16).
- Workers may delegate further only when their task is decomposable, with bounded scope, isolated worktrees, a named owner, and an independent reviewer. No recursive spawning for its own sake.
- No maker reviews, tests, or approves their own work. The integrator verifies the exact frozen revision; QA findings return to the owning team.
- Automatically discover and rank improvements every cycle, including environment ground/terrain, natural transitions, city/settlement morphology, streets, landmarks, verticality, navigation, encounter flow, pixel-art readability, performance, UX/accessibility, story continuity, audio and development tooling. Ground improvements are a model for evidence-led, whole-scene improvement, not a one-off.
- Execute work already inside the approved roadmap, canon, budget and technical constraints without asking for ticket-by-ticket permission. Pause only for owner gates: subjective verdict/canon or scope change, paid spend, destructive deletion, publishing/releasing/sending, or an explicit stop.
- Never claim literal unlimited parallel execution. Maximise useful delegation within the runtime's current limits; prefer useful completed work over agent-count targets.

## Skills
- Always check/read relevant skill first: skills/eclipsia_game_dev, level_design, game_making_workflow, unity_android_game_builds; for Muse execution also load the project skill above.
- Auto-merge missing useful skills: licence-check, gaps only, own wording, no router/install bloat. Continuous improvement: look for better tools/methods, A/B same slice, remember declined.

## Apps
- Unity, LibreSprite for directly authored 2D sprites, Tiled for 2D maps, Inkscape icons, LMMS/Audacity audio, ffmpeg, Git LFS, oxipng. Blender is optional spatial-reference-only; never render production sprites. Sculta is not part of the production art pipeline. See tools/APPS.md.

## Visual-art invariant
- Eclipsia production art is pure 2D isometric pixel art, authored directly on the approved pixel grid. No 3D runtime assets, 3D renders, bakes, or 3D-to-sprite workflows. Blender is reference-only and optional.
- Before art work, read docs/PIXEL_ART_PRODUCTION_BIBLE.md; before Unity asset integration, read game/Docs/PIXEL-ART-UNITY-PIPELINE.md. The 512×256@256 PPU ground-tile standard is the new production target; 256 PPU is the sole new authoring density. Treat 48/128 PPU content as legacy pending controlled migration, and never blindly upscale.
- Do not produce visibly repetitive scenery by stamping the same distinctive assets around the map. Follow game/Docs/WALL-CONNECTIVITY-AND-VARIATION.md; wall topology, connector coverage, collision, sorting, and streamed-boundary joins must be validated before wall art is accepted. A disconnected wall is a blocking defect, not polish.

## Workflow
- Greybox before art; verdict pilot before batch; placeholder labelled, never final.
- Keep Docs Space + roadmap updated after changes. One status digest, no per-agent spam.
- Exact commands only in docs; verify before claiming done. File-scoped tests before full builds.

## Verify
- Greybox/validators: python3 Tools/run_validators.py and bash Tools/run_self_tests.sh (in Unity project game/).
- Unity: EditMode tests + compile + screenshot; POCO proof for perf/touch claims.

## Security
- Never commit secrets, credentials, Unity Library/Logs, Asset Store/DOTween, APKs, deleted assets.
- Audit secrets before push; free assets/packages only unless explicit exception.

## Conventions
- Consistent art per character + one cast style family; strong contrast; white+dark+battlefield checks.
- Never mirror Elyra. Current Elyra identity is production v3 (§26): short white bob, half-lidded red eyes, pale porcelain skin, muted antique-gold halo/ear/belt accents, black segmented armour dress with gunmetal/silver trim, purple lining only; red eyes/gems only; white crystal shards. Corruption purple must remain visually distinct from her white crystals; do not use the superseded porcelain-mourner/twin-tail design as current.
- Stable IDs never reused; removed items tombstoned.
