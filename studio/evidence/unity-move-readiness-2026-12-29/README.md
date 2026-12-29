# Unity Move Readiness Review — 2026-12-29

Verdict: **NOT READY TO MOVE. Ready to start proof slice once G0 editor verified.**
Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. No migration execution in this review.

## PASS
- Migration plan exists, second revision, gates G0-G5, proof slice criteria, freeze rules: `studio/UNITY-MIGRATION-PLAN.md`
- Playbook 146 Unity/Unity7, validator PASS reported, official sources: `workflows/146-unity-unity7.md`
- Assets kept after map deletion: 59 M2 GLBs in `game/assets/models/m2_ch1/`, 596 GLB in game/, 113 audio, 69 JSON (game+story), Mint bases 4 GLBs CC0 in `art/mint-character-bases/`
- Code inventory measured: 248 GDScript files, 65,589 lines in game/; 29 .tscn after map deletion
- Updater proof (Blazium): APK ~162 MiB GitHub prerelease, 276 KB test patch, hash/base gates, independent QC PASS
- Disk: 125G free. Unity 7 beta download present: `~/workspace/tools/downloads/Unity-7000.0.0b2.tar.xz` 1.2G + Android support pkg 148M (note: .pkg is macOS format, likely wrong for Linux VM — verify)
- Direction locks clear: 3D detailed anime, Ch1 grey no textures, only-3D placeholders, 2D UI/portraits/textures, no mob/character models until user says, layout simple, Unity7 feature allowed if proven better + labelled beta-risk

## FAIL
- Map deleted (user explicit, no archive): 12 files. Breakage: at least 27 files still reference deleted map paths (main_3d.gd, region_models, chunk_streaming, model_streaming, tests, capture tools). Blazium Ch1 will not load map. Fallback/reference gone except screenshots/evidence + older GitHub history. Plan text still says "connected layout copy reference / Blazium frozen not deleted" — STALE vs deletion, must update before move.
- AGENTS.md art lock still says HD-2D 2026-12-28 — stale vs 3D detailed anime 2026-12-29. Playbook146 flags BOUNDARIES PB-D1 sync owed.
- Dirty tree 1,788 entries, source uncommitted, APK tag points at remote main not APK source. No clean checkpoint to migrate from.
- Route gate1a FAIL in Blazium after M2 integration, cause not isolated. Parity target moving/broken.

## NOT RUN
- G0: Unity editor install/extract, activation/login, headless run, Android module on Linux, exact version proof. unity7 dir empty at review. Download lane result pending — do not assume working editor.
- Device install/FPS/touch/listening/playtest/look verdict (both engines)
- Addressables parity, Humanoid retarget, URP profile on POCO, signing/keystore decision
- Independent QC of this readiness review

## Risks
Beta churn weekly, CoreCLR Android not production, Addressables must be planned before first build, signing break vs debug APK, Mint unrigged ~19k all-triangle, merged-fix3 117k candidate, M2 8 weak meshes pending, two-engine drift, 10M token hard rule (147M left at 13:00).

## Checklist to move (in order)
1. G0 editor verified: extract/install, version, headless create project, Android module, login via secure flow if needed. Prefer 6.7 LTS reproducibility; 7 beta labelled.
2. Update plan + AGENTS/BOUNDARIES stale locks (map deleted, 3D detailed).
3. Clean checkpoint decision: commit/push approval or explicit dirty-tree freeze. No force-push.
4. Durable keystore chosen/backed up, package id, Addressables remote catalog URL decided BEFORE first build.
5. Proof slice (brief below), independent QC, user look/feel verdict on POCO.
6. G3 updater parity demo. G4 user migrate/stay decision. Only then full migration.

## Proof slice brief (P0, 2-4 days after working editor)
Separate Unity project folder, do not touch Blazium tree.
- Grey fresh simple layout corner: crater→sanctuary OR town plaza, M2 meshes (subset), one grey material, no textures, iso ortho URP camera, fog simple.
- Placeholder cast capsules MC/NPC/enemy with labels. One Mint base Humanoid rig+retarget idle/walk test OR honest FAIL (rigging owed, may exceed slice — timebox).
- Move/dash/attack, 1 enemy telegraph RED readable, HUD minimal, save/load.
- Addressables remote catalog enabled from first build, content-state archived, small update bundle demo or defer to G3 explicitly.
- Android APK IL2CPP ARM64, install POCO X6 Pro 5G, 10min no crash, FPS/draws/memory reported, screenshot at game size.
- Pass: user look/feel verdict + stable 30 floor/60 aim + no crash. Fail = stay Blazium, sunk cost capped.
- Maker != QC. No publish/spend/delete/force-push without approval. Unity7-only feature only if proven better, labelled beta-risk.
