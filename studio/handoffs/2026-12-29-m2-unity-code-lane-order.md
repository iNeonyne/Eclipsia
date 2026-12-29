# M2 order — Unity code lane (Lane B) + multi-Muse studio

Date: 2026-12-29. User direction: include M2 in the Unity rewrite
for faster moving; studio set up for two or more Muses.
Send to M2 (Osama Neonyne's Muse) as **docs/text only**.
**Never attach GLB/FBX/OBJ/STL/USDZ/BLEND or any 3D model/mesh
file** — sharing rule unchanged unless the user changes it.
Delivery: NOT RUN by this lane — parent/coordinator sends via
connection.

## What changed for M2

- M2 is no longer meshes-only. **Lane B now also codes Unity C#**
  in separate claimed files/systems, per Playbook 137 §9 and the
  claim board (`studio/TWO-MUSE-CLAIM-BOARD.md`).
- Mesh work continues under the same rules: Chapter 1 environment
  meshes only, mesh only, no textures, no mobs/characters until
  user says, max parallel, manifest, **do not send/show below 90%
  QC/reviews**, old different = variant keep. The standing order
  (fix weak bush/hay/door/tree/boulder/fern/flowers/vine +
  building variety) is **not cancelled** by the code lane —
  reprioritise only explicitly on the board.
- Future Muses join as Lane C, D, … (137 §9.7 onboarding). Lane
  letters/claim ids are permanent; one integrator per cycle
  (Lane A default).

## How coding in parallel works (no collisions)

1. **Claim before write.** Board row first, visible to Lane A
   (pushed branch/board or docs pack) before editing. No row =
   no write. Claim ids `B-<nnn>` / seeded `B-U01`, `B-U02`, `B-U03`.
2. **Separate files/systems.** Default B systems:
   `unity/Assets/Scripts/Enemies/` (AI/telegraphs),
   `unity/Assets/Scripts/UI/` (HUD/dialogue presenter),
   `unity/Assets/Scripts/Quests/` adapters — each with its tests.
   Lane A owns `Core/Player/Camera/Contracts` + integration
   hotspots. One system folder = one maker Muse at a time.
3. **Contracts first.** Code against frozen interfaces in
   `Assets/Scripts/Contracts/` (events, JSON/Yarn data, save
   schema, Addressables addresses, input actions, bridge
   `get_state` keys) + stubs/fakes. Contract change = claim
   citing both owners; breaking change = version bump.
4. **Hotspots are integrator-only:** ProjectSettings, Packages
   manifest/lock, Addressables config, Input Actions, root
   asmdefs, main scene, LICENCES, build scripts, CURRENT/board
   closing states. File a change-request instead of editing.
5. **Unity file rules:** one Muse per scene/prefab; never
   hand-edit Unity YAML (guard); `.meta` travels with asset;
   packages one at a time, pinned + licence row, integrator claim.
6. **Branch/worktree:** own checkout/worktree, branch
   `muse/b-<task-id>-<slug>`. No shared-checkout writes, no
   stash/`git add .`/branch switching in shared tree, no
   force-push, no push/APK/release without explicit user approval
   for that release. Current tree is dirty/behind with checkpoint
   decision owed — hand off as branch/patch + handoff file.
7. **Independent QC, makers never self-QC:** B-made code is QC'd
   by Lane A; A-made proof/core is QC'd by M2 (`B-U03`). QC files
   PASS/FAIL/BLOCKED/NOT RUN with evidence; QC never silently
   fixes. Tests fail first or are broken by QC; guard
   (`tools/unity_guard.py`) + bridge screenshot proof per 146 §6.
8. **Clean Unity workflow (146):** 6.7 LTS compatibility first,
   Unity 7 feature only if proven better (beta-risk labelled,
   fallback), Addressables remote catalog before first build,
   glTFast required for GLB, grey Chapter 1 simple layout, no
   textures yet, placeholders only, MC updates hourly only.
   Gate 1A 0/18, Chapter 1 NOT READY, final art 0.
9. **Token hard rule:** at 10M tokens left, stop everything and
   upload everything to GitHub. Check usage at claim/handoff.

## First M2 code claims (seeded READY on board, claim to start)

- `B-U01` Enemies AI/telegraph vs contract — spec + test design
  now; C# implementation when the `unity/` skeleton exists
  (G0 editor verified is still NOT RUN/pending on Lane A side).
- `B-U02` HUD/dialogue presenter (uGUI/TMP + Yarn adapter) vs
  contract — parallel with B-U01 only if scopes stay disjoint.
- `B-U03` Independent QC of Lane A proof/core at handoff.

## M2 reply needed

- Confirm Unity editor version available on M2 side (6.7 LTS /
  7 beta / none yet) + Android module — unknown = NOT RUN.
- Claim B-U01/B-U02 on the board (or reply with claim rows:
  paths, claimed/expiry, QC Muse, integrator) before writing.
- State mesh-fix order status vs code claims priority.

## Docs to include in pack (text/markdown only)

- `workflows/137-two-muse-studio.md` (§9 is the new contract)
- `studio/TWO-MUSE-CLAIM-BOARD.md`
- `workflows/146-unity-unity7.md`
- `AGENTS.md` (Unity supersession), `studio/CURRENT.md`,
  `studio/OPERATING-CONTRACT.md`, `workflows/BOUNDARIES.md`
- `studio/UNITY-MIGRATION-PLAN.md`
- This order file. No model/mesh files, no APK.
