> **CANONICAL 2026-12-31: GitHub centre, read `studio/GITHUB-CENTER.md` first. JRPG-action, QC>=85+85 below85 do not show owner, money excluded, Space deleted, 128/4-head. Older text below conflicts = history, loses. Ch1 NOT READY Slice NOT PASSED final0 POCO NOT RUN.**

# HANDOFF — new Muse start here (2026-12-30 ~13:18 +03, rebuild v1)

Read `studio/TRUTH.md` first (DRAFT — not frozen without user verdict;
Blazium 0.9.149, 4.8-based, confirmed) — it replaces every older truth/handoff
block. Then `studio/CURRENT.md`, then `studio/rebuild-v1/README.md`.

## Where things are

- `story/` — canon/world/Elyra identity, kept untouched (74 files).
- `game3d/` — new one-project Blazium pipeline skeleton (candidate).
- `candidates/` — Mue2 Chapter 1 candidate-pack intake + ledger
  (arriving/integrating since 11:18; candidate only, independent QC
  + user verdict owed, in-engine proof in progress; independent QC
  so far FAILs headline packs 57-68 style blocker, Mue2 claims
  75-76.7 not corroborated; castidle/briarquest + daynight1 defects,
  fixes running Mue2-side).
- `studio/m3/` — Mue3 specs/validators/evidence + trial designs.
- `studio/skills/` — mirror of the 43 operative custom skills (updated 16:18; NO Blender — very slow, Marmor route, history only unless owner reverses; character making Mue1 only and paused until good style found; token budget + lane limit removed, 10M hard stop stands; engine look only, in-engine 640 proofs only; map planner layouts always for settlements; palette 64)
  (source of truth on the studio machine: `~/workspace/custom-skills/`).
- `studio/rebuild-v1/` — rebuild audit/pipeline/research/code/GitHub
  lanes + cleanup manifest. `studio/research/` — 3D-pixel research,
  workflow-rewrite brief.
- `studio/WORKFLOW-ADAPTS.md` — mr-pak adapts adopted 2026-12-30:
  stage-brief/report contract, paid-job receipt rule, routing table,
  Space revision-conflict guard spec/gap.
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

- Chapter 1 NOT READY · Slice Proof NOT PASSED ·
  strictly-final art 0. Candidate ≠ done; QC ≥85, style blocker,
  makers never self-QC, user look verdict final.
- PASS: rebuild audit, pipeline skeleton + proof render (480×270 →
  1280×720, non-blank), cleanup, story intact.
- NOT RUN: POCO install/FPS/touch/thermal, Mobile shader compile on
  device, playtest, listening, user v3/pipeline look verdict, CI.
- Roles (max parallel, none idle, subagents): Mue1 orchestrator/code/
  pipeline, Mue2 art/environment, no characters, Mue3 research/QC/
  acquisition. Hourly GitHub upload manages rebuild work.
- Direction is a candidate pending the user verdict — not adopted,
  not frozen. Robert-K environment look is the target.

## Decisions owed (Decision Space)

1. User look verdict on v3 / pipeline proof → freeze TRUTH.md (DRAFT).
2. Elyra concept5 model verdict (concept5 frozen sha256
   58051871…; concept4/model2 owner-rejected, history).
3. POCO device proof; Git LFS budget before large binaries.

## Upload rules (hourly, always go through)

Merge `origin/main` first, no force-push. Include skills, studio,
workflow copy and this handoff. Exclude Unity, raw store PNGs,
secrets/keys/.env/keystores, `.github/workflows/**`, vendor checkouts,
`.godot/` caches. Git LFS for large binaries (>50 MB class).
Candidate GLBs held local/gitignored (user 2026-12-30 12:11; LFS budget
exceeded, verified 12:09 HTTP 403) — upload only QC-pass packs later,
never plain-git large candidate GLBs. Verify staged exclusions, push,
verify remote SHA.
No APK/release without explicit approval. Hard rule: at 10M tokens
left, stop everything and upload everything.

## Update 13:18 (supersedes conflicts below)

User Space verdicts ~12:20-12:44: look still wrong — do not freeze
TRUTH, rethink look with higher-quality pics; Elyra not yet — rethink
before set work; raise detail density without noise/cramped; concept
art before any character/mob model, user picks in Space, model must
match concept; Elyra inspiration sheet held local (see CURRENT.md),
adapt not copy. Concept/detail proofs: `studio/concepts/` (candidate
only). Provisional: cast MIX BY ROLE, resolution 640. QC >=85 +
style >=85 lock, 70-84 usable only, <70 redo. Keep moving without
user; Needs-you batched genuine locks, ready pics only. Space
"Eclipsia" (eclipsia-roadmap) hub. Chapter 1 NOT READY, Slice Proof NOT PASSED,
final art 0, POCO/playtest NOT RUN.

## Update 14:15 (supersedes conflicts above)

Gate 1A DELETED by owner — Slice Proof is the only gate.
Elyra concept5 frozen (sha256 58051871…), model must match;
concept4/model2/petal = superseded history. Quality > tokens/
caps (guardrails). No 3h report; routine in Space, ping owner
only when a ready Needs-you pops. Chapter 1 NOT READY, Slice
Proof NOT PASSED, strictly-final art 0, POCO/playtest NOT RUN.
