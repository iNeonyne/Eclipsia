# AGENTS.md — Eclipsia

## Overview
- Dark-fantasy isometric pixel action RPG, Unity 6000.3.31f1 C#, Android-first, 120 FPS render / 60 Hz sim.
- Story-driven 12-chapter working outline (not a hard limit): open world (canon §30, superseding §29 linear-with-branches); ordered main-quest chain, diegetic gating, streaming is a core design system. Targets most mobiles; Neonyne's current phone is only the optimisation/test target. Start: README.md, then docs/, story/, skills/.

## Authority
- User explicit instruction > skills > defaults. Canon: docs/gdd-canon.md; roadmap: docs/06_ROADMAP_AND_ACCEPTANCE.md.
- Neonyne directs the game and retains only owner gates: subjective verdict/locked canon or scope changes, paid spend, destructive deletion, releases/publication/APK send, and stop/resume.
- Coordinator owns routine plans, tasks, team composition, delegation, parallelism, reviews, fixes, integration and local checkpoints. No ticket-by-ticket approval for work already within the approved roadmap/canon/budget. The local Eclipsia working copy is authoritative.

## Autonomous agent runtime
- Muse Code is the primary agent runtime. Load .agents/skills/eclipsia-autonomous-studio/SKILL.md for substantial work.
- Run tools/muse/run-studio.sh for full headless delivery; see docs/MUSE_AUTONOMOUS_STUDIO.md and tools/muse/README.md.
- Named roles and default Muse subagents live in tools/muse/agents.json. Do not spawn every role by habit; dispatch based on dependencies.
- Muse direct-agent capacity is 1–64 total including the lead and shared by all descendants; Eclipsia's default request is 16, escalated per task up to the 64 pool maximum only when the dependency graph justifies it, never by habit.
- Safe run defaults: capacity 16, 60 model steps, reasoning effort high, sandbox network proxy-only, approval ON (`--disable-approval` explicit per-run opt-in only via `MUSE_DISABLE_APPROVAL=1`, never a default/autopilot setting). Autopilot is opt-in only: stop-flag check, lockfile shared with interactive runs, no `Persistent=true` catch-up, one short daily digest; do not install it until Neonyne explicitly asks. Muse Workflows are separate: up to 1,000 child-task calls per workflow lifetime, active concurrency CPU-derived and capped at 16. Workflow availability varies by build/rollout.
- Use isolated worktrees for parallel writers. Makers never review/test their own work; QA never fixes its own findings. One integrator verifies the frozen integrated revision.
- Current Muse builds include background observers for skill/memory recall, goal tracking and verification; avoid duplicate always-on observers.

## Automatic delivery
- Execute dependency-ready work derived from approved roadmap, canon, budget and technical constraints without per-ticket approval.
- Complete the full cycle: discover → plan → challenge → build → test → independent review → repair/retest → integrate → improve → report.
- Automatically scan for whole-game improvements every substantial cycle: ground/terrain, natural transitions, watersheds, roads, city/settlement morphology, districts, landmarks, verticality, vegetation, POIs, traversal, encounter flow, pixel art, gameplay, UX, performance, audio, story, tools and skills.
- Ordinary development never fetches/pushes GitHub or opens PRs. After a major milestone completes and Neonyne gives the owner-go at the mirror prompt (typing the exact milestone id; anything else aborts), run tools/muse/mirror-milestone.sh to validate (NOT RUN is never PASS), Gitleaks-scan and mirror the local source snapshot/tag; the APK is optional (`--no-apk` for source/docs milestones), an included APK's signing certificate must match the pinned release-cert SHA-256 with debug certificates rejected before its SHA-256 + draft-release upload, and a partial mirror must be resumable. Never force-push or publish the draft without a separate explicit owner go.

## Skills and apps
- Process skill first: game_making_workflow. Domain skills: eclipsia_game_dev, level_design, unity_android_game_builds. Read only the routed references needed.
- Auto-merge clearly useful missing skills only after licence/fit/capability review; merge gaps in original wording, not whole overlapping skills. Preserve one canonical rule owner.
- Tool inventory and installation recipes: tools/APPS.md. Muse Code is the local development runtime. GitHub CLI and Gitleaks are used only by the explicit milestone mirror workflow; do not place credentials in the repository.

## Visual-art invariant
- Eclipsia production art is pure 2D isometric pixel art, authored directly on the approved pixel grid. No 3D runtime assets, 3D renders, bakes, or 3D-to-sprite workflows. Blender is reference-only and optional.
- Before art work, read docs/PIXEL_ART_PRODUCTION_BIBLE.md; before Unity asset integration, read game/Docs/PIXEL-ART-UNITY-PIPELINE.md. The 512×256@256 PPU ground-tile standard is the production target; 256 PPU is the sole new authoring density. Treat 48/128 PPU content as legacy pending controlled migration, and never blindly upscale.
- Do not produce visibly repetitive scenery by stamping the same distinctive assets around the map. Follow game/Docs/WALL-CONNECTIVITY-AND-VARIATION.md; wall topology, connector coverage, collision, sorting, and streamed-boundary joins must be validated before wall art is accepted. A disconnected wall is a blocking defect, not polish.

## Workflow and proof
- Greybox before art; pilot before batch; placeholder labelled, never final.
- Keep Docs Space + canonical roadmap/progress updated after changes. One status digest, no per-agent spam.
- Exact commands only in docs; verify before claiming done. File-scoped tests before full builds.
- Greybox validators: from game/, python3 Tools/run_validators.py and bash Tools/run_self_tests.sh.
- Unity: EditMode tests + compile + internal evidence captures (real Unity captures at the exact revision, stored locally for QC; progress screenshots to Neonyne stay off unless he asks); real-device proof for perf/touch claims (most mobiles are the target, current phone is only the optimisation/test target). Mark unavailable checks NOT RUN — NOT RUN is never PASS and downgrades the overall verdict; never pass by implication.

## Security
- Never commit secrets, credentials, Unity Library/Logs, Asset Store/DOTween, APKs, signing keys or deleted assets.
- Redacted Gitleaks scan is required before every feature-branch push. Never expose secret values in reports.
- Free assets/packages/tools only unless explicit owner approval.

## Conventions
- Consistent art per character + one cast style family; strong contrast; white+dark+battlefield checks.
- Never mirror Elyra. Follow the latest approved identity in docs/gdd-canon.md and the production art bible, not stale summaries in older notes. White crystal shards remain visually distinct from corruption purple.
- Stable IDs never reused; removed items tombstoned.
