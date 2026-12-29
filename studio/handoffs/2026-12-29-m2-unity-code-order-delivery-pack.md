# M2 delivery pack — Unity code order (READY, NOT DELIVERED)

Prepared: 2026-12-29 ~14:57 Asia/Damascus, Lane A.
Recipient: M2 (Osama Neonyne's Muse), via Muse Network only.
**Delivery: NOT RUN.** Parent/coordinator sends after user go.
This pack supersedes the sharing wording in
`2026-12-29-m2-unity-code-lane-order.md` and
`2026-12-29-unity-workflow-m2-update.md` (both still say
"never send 3D model files" — stale, see §1).

## 1. Sharing rule (current, user 2026-12-29 13:46)

**Anything can move between Muses** — including 3D model files,
code, docs, story/design, status/roadmap, specs, locks, proof —
**as long as everything stays up to date everywhere.**
Conditions: send current versions only, note version/date/hash,
no stale copies, keep claim board/lanes in sync. Connection rule
updated (revision 3). Note: `AGENTS.md` and older docs still
contain "never send 3D model files" wording; that wording is
superseded by this rule until docs are synced. When in doubt,
this pack + the user's 13:46 direction win.

## 2. Current state M2 must work from (2026-12-29, ~15:00)

- Chapter 1 **NOT READY**, Gate 1A **0/18**, strictly-final art
  **0**, nothing 100% done. Tokens 137M left at 15:00 card.
  Hard rule: at 10M left, stop everything, upload all to GitHub.
- **Unity editor READY (Lane A):** 7000.0.0b2 beta, Personal
  licence activated, Android module + OpenJDK 17/SDK/NDK
  installed via Unity CLI, batchmode exit 0. No project created
  yet, no APK build proof, RAM tight (7.8 GiB VM), beta risk.
  Code rule unchanged: 6.7 LTS compatible first; Unity 7 feature
  only if proven better, beta-risk labelled, fallback, device
  proof. M2 must confirm its own editor version (see §5).
- Game type clarified by user 2026-12-29: **fast action, long
  story, isometric**, fluid movement important. HD-2D test
  direction open (2D sprite characters + 3D buildings/props,
  warm/toon fit best in mock); final art-direction lock
  (HD-2D vs 3D style-3 mix) is still the user's verdict —
  do not treat either as final. Chapter 1 grey, no textures
  for environment; MC texture/pixel tests were user-ordered
  candidate tests only.
- Elyra concept **approved look direction with NO spine cores**
  (user "Perfect" 2026-12-29 14:39) — supersedes the old
  3-blue-spine-cores lock; treat no-cores as new lock unless
  user reverses. Sprite master 512×768 cells candidate;
  MC merged-fix3 mesh candidate stopped, verdict pending.
  MC updates only inside hourly card unless user asks directly.
- Wider, less-linear Chapter 1/2 line maps are candidate
  planning (user verdict pending): multiple routes, loops/
  shortcuts, optional areas, free town exploration, soft story
  gates, no borders. Map files deleted earlier, assets kept,
  rebuild fresh in Unity; do not resurrect old map.
- Dirty tree: HEAD `1feeca80`, 1,858 entries at pack time,
  behind origin; checkpoint decision owed (Lane A/user).
  No plain pull/rebase/push, no force-push, no push/APK/release
  without explicit user approval for that release.

## 3. Mesh variants QC (received from M2, Lane A verdict)

- 32 variant meshes received (buildings 6, vegetation 6,
  terrain 6, props 6, weak-fixes 8 `_b`), mesh only, grey+wire,
  COL per GLB, no textures/mobs/characters, old kept as variants.
- Maker claim QC ≥93.8% verified on 16, terrain/buildings 100%,
  manifest marks QC-json gaps (4 props + 5 vegetation rows have
  no QC% in MANIFEST.md — gap stands, do not claim 100%).
- Lane A QC: 32 parsed, COL each, no textures, preview clean/
  detailed; **31 PASS candidate**; `market_stall_b` ymin −0.04
  minor fix — M2 fix received (ymin 0.0, manifest updated).
- Heavy, LOD/reduce later: wagon 4,944 tris, gazebo 3,332,
  market_stall_b 2,848 (2,414 visual after fix), fountain 2,472.
- Status: **candidate only**, not integrated, not final,
  user look verdict owed. Mesh rules unchanged: mesh only,
  no textures, no mobs/characters until user says, max parallel,
  manifest required, do not send/show below 90% QC/reviews,
  old different = variant keep, no deletion.

## 4. Code claims for M2 (seeded READY, claim before write)

Board: `studio/TWO-MUSE-CLAIM-BOARD.md` Unity claims table.
READY = unclaimed, **no write until claimed** and claim visible
to Lane A. One integrator per cycle (Lane A default);
makers never self-QC; QC Muse ≠ maker Muse.

- **B-U01** — Enemies AI/telegraph vs contract.
  Paths: `unity/Assets/Scripts/Enemies/` + its tests/evidence.
  Spec + test design now; C# when A-U01 skeleton/contracts exist.
  QC Muse = Lane A (A-U02). Blockers: A-U01 contract freeze,
  M2 editor version confirm.
- **B-U02** — HUD/dialogue presenter (uGUI/TMP + Yarn adapter).
  Paths: `unity/Assets/Scripts/UI/` + `Quests/` adapters + tests.
  Parallel with B-U01 only if scopes stay disjoint.
  QC Muse = Lane A (A-U02). Blocker: A-U01 contract freeze.
- **B-U03** — Independent QC of Lane A proof/core (A-U01 handoff).
  QC evidence only, no A file edits. Claim at A handoff.
  Verdict PASS/FAIL/BLOCKED/NOT RUN with evidence; QC never
  silently fixes.

Collision rules (Playbook 137 §9): contracts first (frozen
interfaces/data/save/Addressables addresses/input actions/bridge
keys + stubs; breaking change = version bump); hotspots
integrator-only (ProjectSettings, Packages manifest/lock,
Addressables config, Input Actions, root asmdefs, main scene,
LICENCES, build scripts, CURRENT/board closing states) — file
change-requests instead; one Muse per scene/prefab; never
hand-edit Unity YAML; `.meta` travels with asset; packages one
at a time pinned + licence row; own checkout/worktree, branch
`muse/b-<task-id>-<slug>`; hand off as branch/patch + handoff
file while tree is dirty/behind. Addressables remote catalog +
content-state before first build or small updates never work;
glTFast required for GLB. Guard (`tools/unity_guard.py`) +
bridge screenshot proof per Playbook 146 §6.

## 5. M2 reply needed (before writing code)

1. Unity editor version on M2 side (6.7 LTS / 7 beta / none)
   + Android module present? Unknown = NOT RUN.
2. Claim rows for B-U01 and/or B-U02 (paths, claimed/expiry,
   QC Muse, integrator) — or claim on the shared board.
3. Mesh priority vs code claims (variants QC gaps: 9 rows
   without QC%; heavy-mesh LOD later; no new mesh order in
   this pack unless user/Lane A adds one).
4. Confirm sharing rule §1 understood (anything can move,
   current versions + hash/date, board in sync).

## 6. Pack contents (send current versions; hashes at pack time)

SHA-256 first 16 chars + bytes, Lane A checkout 2026-12-29.
Re-hash at send time; if a file changed, send the new version
and note the new hash — never send a stale copy.

| hash16 | bytes | file |
|---|---|---|
| a6402eb74192c650 | 13692 | AGENTS.md (sharing wording stale, §1 wins) |
| 8be7ea553eefbfe5 | 62378 | studio/CURRENT.md |
| 5f97a64727282a38 | 16077 | studio/OPERATING-CONTRACT.md |
| fccd29a7532b70b2 | 28175 | studio/TWO-MUSE-CLAIM-BOARD.md |
| 7b82bd6ba4f0e3a0 | 14759 | studio/UNITY-MIGRATION-PLAN.md |
| e44b1dcb8573a077 | 106981 | studio/03-ROADMAP-P0-P1.md |
| 8677bba9f0842a71 | 22404 | studio/GATE-MAP.md |
| fac6a404478c6a0e | 38831 | workflows/137-two-muse-studio.md |
| 26252e7f09cf2ede | 36087 | workflows/146-unity-unity7.md |
| c5d061437ff1eb68 | 23551 | workflows/147-concept-art.md |
| 3b8b69703ddd9aae | 12200 | workflows/148-world-planning.md |
| 946379db360b307c | 52670 | workflows/BOUNDARIES.md |
| 6af46202650238b2 | 49199 | workflows/ROUTER.md |
| 623d0539b0b3a8b1 | 137187 | studio/evidence/ch1-ch2-wide-maps-2026-12-29/ch1_wide_line_map.png |
| b8789f2790d01a54 | 155065 | studio/evidence/ch1-ch2-wide-maps-2026-12-29/ch2_wide_line_map.png |
| — | — | this pack file (hash at send) |

Optional if M2 needs them for B-U01/B-U02 spec work (current
versions only): pinned Unity plugin manifest + licences
(`studio/evidence/unity-plugins-2026-12-29/`), Chapter 1
gameplay areas README
(`studio/evidence/ch1-areas-gameplay-2026-12-29/README.md`),
variants MANIFEST/preview already held by M2 (origin).
Model files may move under §1 when a claim needs them
(e.g. glTFast import test) — name version/date/hash in the
claim; candidate status travels with the file.

## 7. Delivery checklist (parent/coordinator, NOT RUN)

- [ ] User go to send via Muse Network (Osama Neonyne connection).
- [ ] Re-hash §6 files; replace changed files + hashes.
- [ ] Send pack + §6 files; note date/version in message.
- [ ] Ask for §5 reply (editor version, B-U01/B-U02 claims,
      mesh priority, sharing-rule confirm).
- [ ] Record delivery + M2 reply on claim board; update
      CURRENT/board sharing wording when docs sync runs.
- [ ] No push/APK/release attached to this delivery.
