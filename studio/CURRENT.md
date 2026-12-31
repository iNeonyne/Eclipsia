> **CANONICAL 2026-12-31: GitHub centre, read `studio/GITHUB-CENTER.md` first. JRPG-action, QC>=85+85 below85 do not show owner, money excluded, Space deleted, 128/4-head. Older text below conflicts = history, loses. Ch1 NOT READY Slice NOT PASSED final0 POCO NOT RUN.**

# CURRENT — 2026-12-30 ~16:18 +03 (Asia/Damascus)

Hourly upload 16:18: skills mirror 37 -> 43 exact (diff clean vs
`~/workspace/custom-skills/`): new chibi-character, cloth-cape,
colour-palette-pixel, mazat-morphora, mesh-editor-env,
multi-agent-orchestration; updated blazium-animation,
blazium-performance, blazium-shaders, independent-qc. Workflow copy
verified identical to local `.github/workflows/` copy (unstaged,
token scope). Included: game3d environment day/night + toon/sky/
water/grass/lamp/godray shaders and env_daynight script (candidate,
in-engine proof owed), lefthook.yml, studio/tools/pack_manifest,
workflow-adapts/visual-regression/agents-lean updates.
Owner direction since 15:18 (supersedes conflicts): do NOT use
Blender (very slow) — Marmor route for models, Blender/HairMesh/MCP
history only unless owner reverses (15:25, supersedes 14:37 Blender
allowance); character making is Mue1 only (15:27); do not start
making characters until a good style is found (15:30); token budget
removed and lane limit removed (15:35/15:47; quality priority, 10M
hard stop+upload rule still stands); goal is engine look — show only
in-engine 640 proofs, no non-engine proofs (15:48); always use map
planner layouts for settlements (15:49). Candidate GLBs held local
(LFS budget exceeded — QC-pass packs only later, never plain-git);
candidate != done. Chapter 1 NOT READY, Slice Proof NOT PASSED,
strictly-final art 0, POCO/playtest NOT RUN, TRUTH unfrozen.

---

## Previous (15:18)

Hourly upload 15:18: skills mirror updated 28 -> 37 exact
(diff clean vs `~/workspace/custom-skills/`): new
3d-character-modelling, 3d-environment-props, blender-character,
eyes-hair, lod-optimization-3d, marmor-character,
rigging-animation-3d, sculpting-voxel-3d, topology-uv-texture;
updated blender-core, low-poly-character-3d, sculta-marmor-3d.
Workflow copy verified identical to local `.github/workflows/`
copy (unstaged, token scope). Owner direction since 14:22:
quality over tokens/caps; Elyra model method Blender allowed
(14:37, head/face); 3D models must fit game pixel art — judge
at 640 pixel pipeline in-engine proportions/silhouette/colours,
uniform scale, HQ render secondary; palette 64 colours.
Elyra chibi/Blender/Marmor candidate iterations since 14:22 held
local under `~/workspace/your_files/` (candidate GLBs excluded,
LFS budget exceeded — QC-pass packs only later, never plain-git);
candidate != done, owner model verdict + IQC >=85 still owed,
no set/rig until then. Chapter 1 NOT READY, Slice Proof NOT
PASSED, strictly-final art 0, POCO/playtest NOT RUN, TRUTH
unfrozen. Included: game3d flexible_toon vertex-colour fix
(Marmor cape/hair gradients in COLOR_0 rendered white in-engine).

---

## Previous (13:18, updated in 14:22 upload)

Hourly upload 13:18 stale-audit: no new repo code since 12:18
(`730093e4`) except the docs/concepts in this upload; skills mirror
verified exact (28 skills, diff clean), workflow copy verified
identical to local `.github/workflows/` copy (unstaged, token scope).
Candidate GLBs held local/gitignored (user 12:11, LFS budget exceeded
403 verified 12:09) — QC-pass packs only later, never plain-git.

User verdicts since 12:18 (Space, ~12:20-12:44): look "Still wrong —
do not freeze, rethink the look" (include higher-quality pics);
Elyra "Not Elyra yet — rethink before any set work"; game lacks
details — raise detail density (micro-props/trim/material variation/
storytelling clutter, all 5 layers) without noise/cramped; big maps
neither empty nor cramped, natural (idea, suggestion only).
Concept art BEFORE character/mob models (12:32): user picks concept
in Space Needs-you, model must match concept. Elyra inspiration sheet
(12:44, held local `~/workspace/your_files/elyra-concept/owner-inspiration.png`,
not in public repo): adapt white bob/crimson eyes/purple scarf/
black-purple palette/flame cape/thigh boots/gems, not 1:1; adult
proportions + broken segmented gold halo kept (petal skirt
then kept, SUPERSEDED 14:10: concept5 frozen sha256 58051871…,
bodysuit + long flame cape, no petal dress; concept4/model2
owner-rejected history). Gate 1A deleted owner 14:15 — Slice
Proof only gate. No 3h report; ping only ready Needs-you.
New concept/detail proofs in `studio/concepts/` (candidate only).
Provisional picks to unblock: cast MIX BY ROLE, Elyra new from owner
reference, resolution 640. QC bar Muse-controlled: PASS >=85 +
style >=85 lock, 70-84 usable integration/device only, <70 redo,
maker never self-QC, user verdict final. Autonomy: keep moving
without user, Needs-you batched genuine locks, ready pics only, no
placeholders; anti-sprawl: lanes serve slice/decisions only.
Space "Eclipsia" (slug eclipsia-roadmap) is hub, hourly refresh.

Chapter 1 NOT READY · Slice Proof NOT PASSED ·
strictly-final art 0 · POCO/playtest NOT RUN · TRUTH unfrozen.

---
## Previous (12:18)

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
pipeline, Mue2 art/environment, no characters, Mue3 research/QC/
acquisition. Hourly GitHub upload (~:18) manages rebuild work.

Since the 11:18 upload (`0c8837bf`): Mue2 Chapter 1 candidate packs
arriving and being integrated under `candidates/` with a ledger
(candidate only — independent QC + user verdict owed, in-engine
proof in progress). Independent QC so far FAILs headline packs
(57-68, style-fit blocker) — Mue2 claimed 75-76.7 is NOT
corroborated; candidate != done. Mue3 specs/validators/evidence
+ trial designs
in `studio/m3/`. Candidate != done.

Chapter 1 NOT READY · Slice Proof NOT PASSED ·
strictly-final art 0 · QC >=85, style-fit failure is a blocker ·
POCO/playtest/CI NOT RUN.

Known candidate defects: castidle/briarquest boxy torsos / simple
faces (castface fix running Mue2-side); daynight1 ground grid
defect (daynight2 fix running, fix-pending, not a clean pass).
Do not promote any of these as-is.

Blockers / decisions owed: user look verdict -> freeze TRUTH;
Elyra keyframe verdict [HISTORY 12:18; now concept5 model verdict];
POCO device proof; Git LFS budget check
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
