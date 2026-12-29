# Unity studio review — 2026-12-29

Docs-only review. No push, no commit, no migration execution, no APK.

## Verdict
- **Chapter 1 NOT READY, Gate 1A 0/18 (0/11 G + 0/7 P, sub-gates 0/2), strictly-final art 0.**
- **Ready for Unity proof slice only after G0 editor verified. NOT ready for full migration.**
- Unity editor install/login/headless/Android module: **NOT RUN / pending** at review (download lane running; `~/workspace/tools/unity7/` empty at check, beta tarball parts present in downloads). Do not claim a working editor.
- Device/FPS/touch/listening/fresh-player playtest/user look: **NOT RUN**.

## PASS
- Unity truth block present at top of CURRENT, roadmap, GATE-MAP, claim board, STATUS, studio README, OPERATING-CONTRACT, AGENTS; supersedes HD-2D/Blazium-first history.
- Playbook 146 + finder route; validator PASS (144 topics, 16 roles, 28 tools, 158 routes, 0 missing) before this review's edits.
- Assets kept; map deleted no archive recorded; placeholders only; no mob/character models until user says; MC hourly-only; M2 meshes-only/no textures/90% recorded.
- Addressables-before-first-build, glTFast-for-GLB, Humanoid, bridge/guard/process-cap, Unity 7 feature only if proven better: recorded.

## FAIL / stale fixed or flagged
- `UNITY-MIGRATION-PLAN.md` still said Blazium frozen/not deleted, connected layout to copy, decision pending, inventory incl. deleted west-route files. Fixed in this review: map deleted, rebuild fresh, workflow move decided, proof gate remains.
- `studio/README.md` playbook counts stale (142 topics / 120 routes vs validator 144 / 158). Fixed.
- Claim-board freshness stamp stale (1,526 entries at creation). Updated stamp below; regenerate before citing.
- CURRENT is 841 lines with stacked historical truth blocks (tokens/M2 counts differ by timestamp). Latest Unity truth block at top wins; older blocks are history, not current state. Recommend next cycle archive-trim CURRENT to 1 page.
- STATUS headline/body contains HD-2D/Blazium history under Unity truth block; pointer still valid only if truth block read first.
- M2 Unity update pack prepared (`studio/handoffs/2026-12-29-unity-workflow-m2-update.md`) but **delivery NOT RUN** — parent/coordinator must send docs-only via connection, never model files.
- Hourly card cron body does not yet mention Unity proof/G0, MC-inside-hourly-only, map deleted, M2 lane, Addressables/glTFast. Proposal below; schedule/body change needs user agreement, not edited by this lane.

## Dirty tree / checkpoint options (measured at review, moving tree)
- Branch `main`, HEAD `1feeca80`, **0 ahead / 38 behind origin/main**, **1,798 porcelain entries** (1,590 modified, 13 deleted, 195 untracked; untracked approx 1.68 GiB). Top: studio 1,427, game 164, workflows 159, art 34.
- `.github/workflows/studio-workflow.yml` modified locally; token lacks workflow scope — exclude from any push.
- **Do not plain pull/rebase/push over this tree. No force-push.**
Options:
1. **Recommended:** local snapshot branch (no push) after secret scan, curated include docs/code/assets, exclude workflow file + build outputs + huge evidence binaries listed explicitly; then compare vs origin/main merge-tree. Needs user approval before any asset push.
2. Patch + untracked-manifest archive outside repo: safer/no history change, but restore is manual and 1.68 GiB untracked must be checksummed.
3. `git stash -u`: **not recommended** — huge, opaque, easy to lose track, mixes lanes.
4. Do nothing until G0/proof: acceptable short-term, risk grows with parallel lanes; freeze claims stay NOT RUN.
Checkpoint decision is a user/parent decision; this lane made none.

## M2 lane
M2 = Chapter 1 environment meshes only, mesh only, no textures, no mobs/characters, max parallel, manifest required, do not send/show below 90% QC/reviews, old different = variant keep. Current order: fix 8 weak meshes + building variety. Lane A QC numbered grey-wire/game-size on arrival. Keep M2 updated docs-only; never send 3D model files to M2.

## Hourly card proposal (needs agreement to edit cron)
Add to card body: Unity G0/proof status, Gate 1A 0/18 until re-proof, MC section inside hourly only (no separate MC updates), M2 lane status, map deleted/assets kept, dirty-tree/checkpoint status, tokens + 10M hard rule, assets only when 100% done, honest PASS/FAIL/NOT RUN, no push/APK without approval.
