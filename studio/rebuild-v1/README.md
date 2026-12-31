> SUPERSEDED QC BAR (2026-12-31): any 75/75+75 lock bar in this
> historical document is superseded by independent QC >=85 visual
> AND >=85 style to lock/final; 70-84 usable only, <70 redo.
> Text below preserved as history, not authority.

# Mue Studio Rebuild v1 — Full Report (2026-12-30)

User direction: ground-up rebuild, max parallel, none idle, hourly GitHub
upload, Decision Space only for genuine decisions. Scope decision
11:12: **"Just keep the story"** — old locks revoked. Keep story/world/
Elyra identity + only tools/skills/assets actively required for the new
3D pixel studio (Robert-K environment look target).

**Conflict flagged and resolved:** original prompt said delete
everything non-essential; earlier locks said never delete assets/history.
User revoked old locks and scoped to keep-story. Safety floor retained:
no secrets/keystore or purchased raw store art destruction, no
force-push/history rewrite (GitHub = backup), no publish/spend.
Removals executed as recoverable archive-moves with manifest, zero
permanent deletes.

## Roles (decided)
- **Mue1 (this Muse):** orchestrator, code, integration, pipeline, QC gates.
- **Mue2 (Osama Neonyne's Muse):** art/environment models.
- **Mue3 (Bot Muse):** research/QC/acquisition — acknowledged, NOT
  started, no ETA; lanes covered by subagents, none idle.

## What was done (6 parallel lanes, all complete)
1. **Audit** — repo 118,225 files / ~9.7GB excl .git; unity 48,766f,
   studio 43,095f, art 11,742f, game 12,653f, story 74f; 8 Godot +
   1 Unity projects; 125 skills; 10 contradictions documented
   (4 directions, QC 75/80/90, scale, renderer). TRUTH draft ≤2pp.
   [lane1](lane1-audit/README.md) · [TRUTH](lane1-audit/TRUTH-draft.md)
2. **Pipeline core** — one-project Blazium skeleton, Robert-K texel
   camera (MIT attribution), Flexible Toon, inverted-hull outline
   #4F2913 Mobile-safe, FAKE godrays labelled, stepped animation,
   model pipeline interface, proof/QC ledger, Slice Proof gate.
   Proof render PASS non-blank 480×270→1280×720.
   [lane2](lane2-pipeline/README.md) · proof `lane2-pipeline/proof/proof_480x270_to_1280x720.png`
3. **Research gaps** — Watabou layout law (trace only, GPL/closed),
   modular kit contract (1m grid, vertex-colour zones, roof hideable),
   density = draw calls/overdraw (~100–150 town ceiling, verify POCO),
   ProtonScatter baked+chunked, Dialogue Manager + flags (no quest
   framework), authored day/night grades + fake pools, weather
   particles+heightfield, visual-regression goldens in CI.
   [lane3](lane3-research/README.md)
4. **Code carry-over** — verified: save validation strong, dialogue
   validator uncalled, touch-skills bug root-caused (never refreshed),
   session reset incomplete, updater no signature/rollback, Android
   lifecycle gaps, 759 tests CI runs none, dormant code ~12k lines.
   Fix order P0: one slice project → touch → session → slots →
   updater rollback → Android/version → CI. [lane4](lane4-code/README.md)
5. **GitHub** — readiness FAIL naive / PASS curated; 481 LFS pointers
   + ~925 plain binaries mixed, budget exceeded earlier, git-lfs off
   PATH; ownership domains, hourly checklist, exclusions.
   [lane5](lane5-github/README.md)
6. **Cleanup execution PASS** — 160 archive-moves, 121,918 files,
   ~9.25GiB to `~/workspace/archive-pre-rebuild-2026-12-30/`:
   repo 118,146f (unity/art/arena/studio/game/build/docs/tools/…),
   97 retired skills, 50 candidate folders. Zero permanent deletes.
   Repo now: story/ (74/74 intact), .git/.github, README, AGENTS.
   28 operative skills remain. Proof verify PASS after cleanup.
   Git: 61,684 unstaged deletions, 0 staged, HEAD bfa99fc9 — hourly
   upload is parent's next step (curated, no force-push).
   [cleanup](cleanup/README.md) · [manifest](cleanup/manifest.csv)

## Honest status
- Chapter 1: **NOT READY**. Gate: Slice Proof **NOT PASSED**.
  Strictly-final art: **0**. Candidate ≠ done, QC ≥75, style blocker,
  user verdict final.
- PASS: audit, pipeline skeleton, proof render, cleanup, story intact.
- FAIL: game readiness, naive GitHub upload, updater rollback (legacy).
- NOT RUN: POCO FPS/thermal/touch, Mobile shader compile on device,
  playtest, listening, user v3 look verdict, CI on GitHub, LFS usage.

## Decisions needed (Decision Space)
1. User look verdict on v3/pipeline proof → freeze TRUTH.md.
2. Hourly upload: commit archive-removals + new studio (curated list,
   LFS verify) — parent executes, no force-push.
3. Remaining your_files sweep (elyra-*/ch1-*/td2d-*/weather-* etc.)
   and old-direction tools installs: archive or keep?
4. Mue2 art lane assignment + Mue3 start (Bot Muse idle).

## Next lanes (none idle once parent confirms)
- Mue1: one slice project from lane2 skeleton, port save/dialogue/
  combat logic + tests, CI headless, Briarford Watabou slice blockout.
- Mue2: environment model kit (modular houses/props/trees) to kit contract.
- Mue3/subagents: QC goldens, acquisition gaps, device proof prep.
