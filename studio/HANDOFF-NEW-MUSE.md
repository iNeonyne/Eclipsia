# HANDOFF — new Muse start here (2026-12-30 11:18 +03, rebuild v1)

Read `studio/TRUTH.md` first — it replaces every older truth/handoff
block. Then `studio/CURRENT.md`, then `studio/rebuild-v1/README.md`.

## Where things are

- `story/` — canon/world/Elyra identity, kept untouched (74 files).
- `game3d/` — new one-project Blazium pipeline skeleton (candidate).
- `studio/skills/` — mirror of the 28 operative custom skills
  (source of truth on the studio machine: `~/workspace/custom-skills/`).
- `studio/rebuild-v1/` — rebuild audit/pipeline/research/code/GitHub
  lanes + cleanup manifest. `studio/research/` — 3D-pixel research,
  workflow-rewrite brief.
- `studio/github-workflows/studio-workflow.yml` — workflow copy.
  **Never stage `.github/workflows/**`** (token lacks workflow scope;
  GitHub rejects the whole push). Activate via web UI / scoped token.
- Everything removed in the rebuild (old iso/Unity/art/studio/game,
  97 retired skills, candidate folders; 121,918 files, ~9.25 GiB,
  zero permanent deletes) is in the local recoverable archive
  `~/workspace/archive-pre-rebuild-2026-12-30/` with `manifest.csv`,
  and in GitHub history before this commit. Do not restore it as
  active direction without a user decision.

## State (honest)

- Chapter 1 NOT READY · Gate 1A 0/18 · Slice Proof NOT PASSED ·
  strictly-final art 0. Candidate ≠ done; QC ≥75, style blocker,
  makers never self-QC, user look verdict final.
- PASS: rebuild audit, pipeline skeleton + proof render (480×270 →
  1280×720, non-blank), cleanup, story intact.
- NOT RUN: POCO install/FPS/touch/thermal, Mobile shader compile on
  device, playtest, listening, user v3/pipeline look verdict, CI.
- Direction is a candidate pending the user verdict — not adopted,
  not frozen. Robert-K environment look is the target.

## Decisions owed (Decision Space)

1. User look verdict on v3 / pipeline proof → freeze TRUTH.md.
2. Remaining local candidate/tool sweep: archive or keep?
3. Mue2 art-lane assignment; Mue3 start.

## Upload rules (hourly, always go through)

Merge `origin/main` first, no force-push. Include skills, studio,
workflow copy and this handoff. Exclude Unity, raw store PNGs,
secrets/keys/.env/keystores, `.github/workflows/**`, vendor checkouts,
`.godot/` caches. Git LFS for large binaries (>50 MB class); small
GLBs plain. Verify staged exclusions, push, verify remote SHA.
No APK/release without explicit approval. Hard rule: at 10M tokens
left, stop everything and upload everything.
