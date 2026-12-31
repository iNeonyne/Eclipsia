> **CANONICAL 2026-12-31: GitHub centre, read `studio/GITHUB-CENTER.md` first. JRPG-action, QC>=85+85 below85 do not show owner, money excluded, Space deleted, 128/4-head. Older text below conflicts = history, loses. Ch1 NOT READY Slice NOT PASSED final0 POCO NOT RUN.**

# AGENTS-LEAN — Eclipsia swap-in entry (adopted 2026-12-30)

For a new/swapped-in Muse. Under 150 lines by design; history
lives in root `AGENTS.md` (preserved, mostly superseded) and the
rebuild archive. If this file conflicts with `studio/TRUTH.md`
or the owner's latest word, they win — stop, record, escalate.

## Read first (in order)

1. `studio/GITHUB-CENTER.md` — read-first protocol, roles, PR rules.
2. `studio/TRUTH.md` banner + `studio/STUDIO-PIPELINES.md`.
3. `studio/CURRENT.md` / `studio/HANDOFF-NEW-MUSE.md` — state/history.
4. `studio/WORKFLOW-ADAPTS.md` — brief/report contract, paid-job
   receipts, routing table. Plus `studio/GAME-STUDIO-BLAZIUM.md`
   (studio bootstrap prompt + demo-first loop, owner 2026-12-30),
   `studio/DELEGATION-CONTRACT.md`
   (READ/DECIDE/WRITE), `studio/QC-CALIBRATION.md`,
   `studio/DELTA-SPECS.md`, `studio/PLAYTEST-PROTOCOL.md`.

State: Chapter 1 NOT READY · Slice Proof NOT
PASSED · strictly-final art 0 · POCO/playtest NOT RUN.

## The game (candidate direction)

JRPG-with-action. Blazium 0.9.149 (Godot 4.8 fork) + GDScript,
Android, POCO X6 Pro 5G class first, 1080p. Character sprite
standard: 128px, 4 heads, 160 cell, 8 directions all drawn,
full set, 64-colour palette, dark outline, normal map, ellipse
shadow, NPC same 128 tier. World/env feel: Sunset Steps-like
voxel/pixel diorama (feel reference only, own implementation),
classic iso ortho ~35° elevation, fixed yaw 45° (STUDIO-PIPELINES).
One project is the game: `game3d/` (`project.godot`).
Chapter 1 playable slice only, hook in first 5 minutes; no
scale-up/mass production/later chapters before Slice Proof +
device proof. Story/world/Elyra identity kept (`story/`);
old locks (Cainos, top-down, HD-2D, Unity, 640 pixel filter) = history.
Elyra: adult, short white bob, crimson eyes, broken segmented
gold halo, purple scarf, black gloves gold trim; concept5
identity: bodysuit, long flame cape, NO petal dress,
no idle crystals; A-114 one crystal blade in Ch1, shards on
attack only, RED telegraphs only. Concept gate: concept shown + owner verdict recorded before
any character build (Elyra exempt, already shown; new NPC/enemy stop).

## Build / test

- Engine project: `game3d/project.godot`; scenes in
  `game3d/scenes/`, scripts `game3d/scripts/`.
- Local toolchain (Blazium, export templates, SDK) is documented
  outside the repo on the studio machine (`~/workspace/tools/`);
  do not invent build commands — verify against HANDOFF/tools
  docs and report NOT RUN for anything not actually executed.
- Headless PASS = logic only, never "playable". Playable means
  POCO install + FPS + touch + thermal + game-size proof.
- Tests for code logic (gdUnit4 direction); visual QC + owner
  verdict for art. Zero tests run = FAIL, not PASS.

## Quality bar (one bar)

- QC ≥85/100 + style ≥85 to lock/final; 70–84 usable for
  integration/device proof only; <70 redo.
- Maker never self-QC; independent QC named on every verdict.
- Candidate ≠ done. Done = validator PASS + independent QC PASS
  + integrated in `game3d/` + owner verdict. Owner look final.
- Honest PASS / FAIL / NOT RUN. Models proved in situ at game
  size at 1080p. Detail all 5 layers, no noise/cramped,
  big maps neither empty nor cramped.
- Quality > tokens: caps are guardrails, not walls; exceed with
  coordinator approval when quality needs it. No aimless loops.
- Temporal proof (owner 2026-12-30): moving surfaces (animation,
  water/grass/lamp shaders, day/night, camera, LOD, Slice Proof)
  need in-engine sequence ≥30 frames/1 s + clip + contact
  sheet, not one still (WORKFLOW-ADAPTS §5). Stuck-loop breaker
  (§6): fix loops max 3 rounds; same defect 2 rounds or ≤2-pt
  gain = stop, fresh root-cause / change approach / owner call.
  Never inflate scores to hit a target.

## Roles (max parallel, none idle, disjoint write scopes)

- Mue1: boss/orchestrator, code, pipelines, characters only,
  QC gates, GitHub PR review/merge, hourly upload.
- Mue2: art/environment/props/level/UI skin, **no characters**.
- Mue3: research, independent QC, acquisition.
- Owner: look/feel verdicts, publish/spend/delete/canon locks.
- Tag every lane READ / DECIDE / WRITE; parallelise evidence,
  serialise taste (look/Elyra single owner). Lanes serve the
  slice or a named decision only — anti-sprawl, prune stale.
- Changes to direction/scope go through `studio/changes/<name>/`
  delta specs vs TRUTH; no lane works from a revoked rule.
- Space deleted, rebuild later; chat reporting meanwhile,
  formatted, below-85 text only unless owner asks for that item.
  NO 3h report. Slice Proof is the only gate (Gate 1A deleted
  by owner 2026-12-30 14:15; history only).

## Do not touch / never do

- No publish/send APK or release, no paid spend/credits, no
  destructive delete, no force-push/history rewrite — owner
  approval per item. Keep differing old versions as variants.
- Never in public repo: secrets, keystores, `.env`, raw
  purchased/store art, Unity material, `.godot/` caches.
- Never stage `.github/workflows/**` (token lacks workflow
  scope; mirror copy at `studio/github-workflows/`).
- Candidate GLBs stay local/gitignored (LFS budget exceeded);
  upload only QC-pass packs later, never plain-git large GLBs.
- Paid jobs: cost first, save job-ID receipt before waiting,
  recover never resubmit (WORKFLOW-ADAPTS §2).

## Hourly GitHub upload (standing-approved, must go through)

Merge `origin/main` first, no force-push. Include skills mirror,
studio, workflow copy, handoff — a new Muse must be able to
swap in from GitHub. Lean: docs/manifests/proofs/source;
exclusions above verified before push; verify remote SHA after.
Hard rule: at 10M tokens left, stop everything, upload
everything, then report.
