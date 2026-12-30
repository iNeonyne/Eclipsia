# CURRENT — 2026-12-30 ~12:18 +03 (Asia/Damascus)

Hourly upload 12:18: no new repo work since the 12:12 lean upload
(`d54427a1`) other than this stale-audit/handoff refresh; skills mirror
verified exact (28 skills), workflow copy verified identical to the
local `.github/workflows/` copy (which stays unstaged, token scope).
Candidate GLBs remain held local/gitignored per user 2026-12-30 12:11 —
upload only QC-pass packs later, never plain-git large candidate GLBs;
LFS budget still exceeded (verified 12:09, HTTP 403).

Mue Studio rebuild v1: story/world/Elyra identity kept, old locks
revoked, 3D-pixel direction candidate pending user look verdict.
`studio/TRUTH.md` is DRAFT (not frozen without user verdict);
`studio/HANDOFF-NEW-MUSE.md` is the swap-in entry point.
Blazium 0.9.149 (4.8-based) confirmed.

Roles (max parallel, none idle, subagents): Mue1 orchestrator/code/
pipeline, Mue2 art/environment incl. Elyra, Mue3 research/QC/
acquisition. Hourly GitHub upload (~:18) manages rebuild work.

Since the 11:18 upload (`0c8837bf`): Mue2 Chapter 1 candidate packs
arriving and being integrated under `candidates/` with a ledger
(candidate only — independent QC + user verdict owed, in-engine
proof in progress). Independent QC so far FAILs headline packs
(57-68, style-fit blocker) — Mue2 claimed 75-76.7 is NOT
corroborated; candidate != done. Mue3 specs/validators/evidence
+ trial designs
in `studio/m3/`. Candidate != done.

Chapter 1 NOT READY · Gate 1A 0/18 · Slice Proof NOT PASSED ·
strictly-final art 0 · QC >=75, style-fit failure is a blocker ·
POCO/playtest/CI NOT RUN.

Known candidate defects: castidle/briarquest boxy torsos / simple
faces (castface fix running Mue2-side); daynight1 ground grid
defect (daynight2 fix running, fix-pending, not a clean pass).
Do not promote any of these as-is.

Blockers / decisions owed: user look verdict -> freeze TRUTH;
Elyra keyframe verdict; POCO device proof; Git LFS budget check
before large binaries. Next: verdicts -> Slice Proof on POCO
before any scale-up.

## LFS decision/result (2026-12-30 12:07 user, checked 12:09)

User: "Use Git LFS for GLBs (check budget first)". Budget check:
**EXCEEDED** — LFS batch API probe returned HTTP 403 "This repository
exceeded its LFS budget." Billing API not readable with current token
scopes (repo/read:org/gist), so exact GB used/remaining NOT VERIFIABLE,
but upload access is blocked. Repo size 4,214,914 KB per API (old history).
Therefore GLBs NOT uploaded (neither LFS nor plain-git): 2,135 candidate
GLBs, 234.4 MB total, 206.7 MB unique by hash (618 duplicate copies,
27.7 MB duplicate bytes) held local under `candidates/` and gitignored
(`candidates/**/*.glb`). `.gitattributes` now routes `*.glb/*.gltf/*.bin`
to LFS for when budget is restored (buying an LFS data pack is spend,
needs user approval; alternatives dedupe + QC-pass-only upload).
Lean hourly upload: docs, ledger, proofs, manifests, source .py.
