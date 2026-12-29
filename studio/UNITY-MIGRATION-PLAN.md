# Eclipsia Unity Migration Plan (plan only, no execution)

> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.


Updated: 2026-12-29 (studio review). User direction: Unity workflow now, proof slice first, decision gate before full migration. **Chapter 1 map deleted by user choice, no archive; assets kept; rebuild fresh simple grey in Unity.** Blazium code/assets remain reference/fallback where present, but deleted map files are gone and references to them are broken until cleaned/replaced.

## What changed since first revision (2026-12-29)

1. **Unity 7 beta download ordered by user** (2026-12-29 13:18), after recommendation of Unity 6.7 LTS instead. Unity 7 is public beta (7000.0.0b1, opened 2026-12-14), full release planned Q1 2027; CoreCLR/.NET 10/C# 14, no major breaking changes promised from Unity 6. Download/install result, account-login need, and exact size are **NOT RUN / pending** at plan time — do not assume a working editor exists. Plan treats Unity 7 beta as evaluation-only; any proof slice that must produce a trustworthy phone APK should be reproducible on **Unity 6.7 LTS**, or the beta result is labelled beta-risk and re-proven on LTS before a migration decision.
2. **Chapter 1 is now grey and connected in Blazium.** West route (crater → sanctuary → gate → Remnant arena → resonance gate) is 3D, grey, no textures, connected into the real Briarford town in `main.tscn`; walk test crater→town plaza PASS with collision, no teleport. Player still spawns in town; crater start/quest wiring NOT done. Layout kept simple per user. Superseded later same day: user deleted the Chapter 1 map, no archive. Unity rebuilds fresh simple layout; do not copy/restore old map as active. Connected-walk PASS is historical proof only.
3. **M2 Chapter 1 meshes integrated as candidates.** 59 M2 environment meshes (35 + 24) copied to `game/assets/models/m2_ch1/`, matched placements repointed, old different models kept as variants, nothing deleted. Grey/untextured beside old textured variants; route gate1a FAIL after integration (cause not isolated, moving tree), independent QC rerun owed. M2 fixing 8 weak meshes (bush/hay/door/tree/boulder/fern/flowers/vine) + building variety, mesh only, no textures, no mobs/characters, ≥90% QC before sending. These GLBs carry to Unity as-is; their candidate status carries too.
4. **Only-3D placeholders.** MC, NPCs, and enemies/mobs show simple 3D placeholder bodies; sprite layers unbound behind a config seam (`cast_visual_config.gd`, flip restores sprites). 2D kept for UI/portraits/textures per user. No detailed mob/character 3D models until user says. Unity proof slice therefore needs placeholder parity first, not final characters.
5. **Mint CC0 character bases obtained.** Anime Boy, Child, Teen Boy, Girl GLBs in `art/mint-character-bases/` (CC0 1.0, ~19k tris each, static/unrigged, ~1.90 m incl. Child/Girl — scale fix owed, fused tee/shorts, bald). Elyra's Mint Anime Girl base already local; latest MC candidate merged-fix3 (grey-wire, no weapons, no texture/UV/rig, not integrated, user look verdict pending, MC work stopped after 1-hour limit). Mint bases are candidate bases only in either engine; Unity Humanoid retargeting is the pipeline win, not the base quality.
6. **Small-download updater built and published (Blazium).** Base APK + signed/hash-verified patch PCK from GitHub Releases; debug APK ~162 MiB at `v0.1.0-ch1-preview.1`, test patch 276 KB vs ~130 MB full pack, channel `updates`. Device install / in-game download / restart NOT RUN. Unity equivalent is Addressables + content-update bundles (or Play Asset Delivery on Play); it needs addressable planning from day one, it is not a drop-in replacement for PCK path-override. Updater parity is now a migration cost item, not a free win.
7. **Art direction superseded.** 3D detailed anime chosen 2026-12-29 over HD-2D sprite and 3D toon; Chapter 1 built grey with no textures for now; characters/mobs simple 3D placeholders only. Older HD-2D locks in repo docs are stale for this decision — do not plan a Unity sprite pipeline.
8. **Tooling context.** Beckett (Godot-editor MCP, free Lite MIT / $15 Full) and Danm72/ai-gamedev-kit (MIT) ideas adopted 2026-12-29 per user direction, adapted not copied: JSON bridge get_state/input/screenshot, pinned API lookup, guard hooks, proof-before-done, engine process cap (Playbook 146 s6A-6F; tools/bridge_client.py, tools/unity_guard.py, tools/engine_slot.sh); CLI stays backbone, Beckett at most a live-debug extra tested on a copy. Unity MCP options exist (official Unity 6+, IvanMurzak, CoplayDev) — stronger AI tooling, but not a reason alone to migrate.

## Why / honest premise
Unity does not fix character model quality. It helps character *pipeline*: Humanoid rig retargeting, Animator, VRM/VRoid ecosystem, toon shaders (MToon/lilToon), Asset Store animation/VFX, mature Android profiling, Addressables. Cost: full code/scene rewrite, plus re-proving updater, connected-world route, and placeholder cast. Gate 1A stays 0/18 either engine; device/FPS/touch/listening/playtest/look legs NOT RUN. Chapter 1 NOT READY, strictly-final art 0, nothing 100% done.

## Inventory (verified 2026-12-29; counts move with dirty tree)
- Code: ~252 GDScript files in game/ at second-revision check (259 / 66,629 lines at first revision; world/UI/combat3d/systems/vfx/quests/save/audio/characters, plus `scripts/update/updater.gd`, `scripts/characters/cast_visual_config.gd`; west-route/map files deleted 2026-12-29)
- Scenes: 33 .tscn in game/ at check (32 first revision), map scenes deleted 2026-12-29; 261 .tres resources (first revision)
- Tests: 106 test_*.gd (first revision) + west-route / cast-placeholder / updater / G5 tests since
- Models: 537 GLB in game/ (first revision), incl. 59 M2 meshes in `game/assets/models/m2_ch1/`; old variants kept
- Character bases: 4 Mint CC0 GLBs + Elyra Mint base + merged-fix3 candidate GLB (candidate only)
- Audio: 113 files (wav/ogg/mp3, first revision)
- Data: dialogue/quest JSON, model_catalog.json, portraits.json
- Published: debug APK + patch PCK + manifest on GitHub Releases (user-approved); source changes uncommitted in dirty local tree (~1,782 files), tag points at remote main, not APK source
- Docs/story/workflows: Playbooks 141–145 added (texture/hair/face/rigs/animation); 25 design rulings open, combat canon + D4/corpus blocking

## Carry over as-is (no rewrite)
- All GLB models: M2 59 environment meshes, old variant GLBs, buildings/props/terrain/veg via glTF importer (UniGLTF/glTFast); candidate status and grey/no-texture state carry over
- Mint CC0 bases (boy/child/teen/girl + Elyra girl base) and merged-fix3 candidate GLB — bases/candidates only, retopo/rig still owed in either engine
- PNG textures/sprites/portraits/UI art (2D kept for UI/portraits/textures), audio files
- Dialogue/quest/story JSON + story bible, design locks, Playbooks, roadmap, claim board
- Layout direction only: simple open isometric, no borders/soft gating; fresh Unity rebuild (old map deleted, no archive)
- Elyra refs, Tripo H2.5 GLB (candidate, public/non-commercial), placeholder concept
- Test *cases* as spec (assertions ported, harness rewritten), incl. route walk, updater hash/base gates, autosave combat gate

## Rewrite (C#)
- All GDScript systems: player controller, combat/telegraphs, enemy FSM, boss, NPC aggro/leash, quests/dialogue runner, save (JSON schema kept, code new; G5 checksum/combat-gate behaviour re-proven), streaming/residency, UI screens/HUD, touch controls, audio dispatch, VFX pools, settings
- Scenes/prefabs: main, connected west route + Briarford, sanctuary, arena, UI canvases (rebuild, placements scripted from catalog; crater start/quest wiring still owed in both engines)
- Placeholder cast: 3D capsule/kit bodies for MC/NPC/enemies with role labels; sprite-restore seam becomes a Unity prefab swap, not a port
- Shaders: gdshader -> Shader Graph / URP; materials re-authored; grey candidate material parity first, textures later per user
- Build: Android IL2CPP, package id, permissions, signing (new durable keystore; debug-signed Blazium APK cannot upgrade to a differently-signed Unity APK — uninstall/reinstall, save-loss risk), Addressables for streaming + content-update bundles to replace PCK patches; GitHub-Releases hosting retained for test channel, Play build later needs Play In-App Updates + Play Asset Delivery and removal of self-updater
- Tests: Unity Test Framework EditMode/PlayMode port of key suites; independent QC, makers never self-QC

## Character pipeline (the actual win)
1. Source: Mint CC0 bases already local (primary, family-consistent with Elyra); VRoid Studio (free, not CC0) or Broadside2037 CC0 rigged pool as comparison; Tripo/Meshy GLB only with exact-cost approval
2. Import: UniVRM (free, MIT) if VRM route; glTFast for Mint/M2 GLBs; MToon/lilToon toon shader when textures return
3. Rig: Unity Humanoid avatar, retarget free Mixamo animations (idle/walk/run/attack/hurt/death); child/teen proportion retarget proven separately, scale fix first
4. Elyra custom: white bob, detailed broken segmented halo, purple scarf, 3 short blue spine cores upper-back only, no floating crystals, no weapons for now (dual crystal daggers parked/separate), robo subtle
5. LOD + texture atlas 1024, target <=30k tris gameplay, 1-3 draw calls/char; Mint ~19k-tri bases decimated/retopo'd, merged-fix3 117k polys never shipped as-is
6. Same locks/QC: user look verdict final, candidate never done, no mob/character models beyond placeholders until user says

## Free-first assets/packages
- UniVRM + MToon (free), lilToon (free), glTFast (free, Unity)
- Mixamo animations (free), VRoid Studio (free), Mint/Broadside/Quaternius CC0 bases (licence-recorded)
- Unity Starter Assets / Input System / Cinemachine / Addressables / URP (free, Unity)
- Unity MCP: official (Unity 6+) or IvanMurzak/CoplayDev free — evaluate after proof slice, local-only, token mode
- Asset Store free tier: toon VFX, environment kits — licence-check each, no paid without approval
- Paid later only if proof fails: RealToon, anime animation packs, character bases, Beckett Full ($15, Godot-side only)

## Decision gates (in order; each is a stop point)
- **G0 Editor reality:** Unity 7 beta download/install result known (size, login/activation, headless run). If login blocks, user logs in via secure flow, never password in chat. If beta unstable on this VM, fall back to Unity 6.7 LTS for proof. No editor = no slice, plan stays paper.
- **G1 Proof slice pass/fail** (criteria below) on user's POCO X6 Pro 5G. Fail = stay Blazium, sunk cost capped at slice.
- **G2 User look + feel verdict** on slice at game size. Artist/tool claims do not replace it.
- **G3 Updater parity proof:** Addressables content-update bundle downloaded in-game from GitHub, hash-verified, applied, rollback shown; size compared with 276 KB PCK test patch. No parity = migration pauses.
- **G4 Migration go/no-go:** user explicitly chooses migrate / stay / dual-track. Dual-track is discouraged (two-engine drift); if chosen, one engine is frozen except critical fixes, with a named end date.
- **G5 Parity gate:** Chapter 1 route + Gate 1A legs re-proven in Unity; Blazium tree archived (not deleted) only after user approval. No force-push, no asset deletion, publish/spend gates unchanged.

## Phases + ETA (agent-parallel, calendar honest)
- P0 Proof slice: 2-4 days after a working editor exists. Grey connected-route corner (crater→sanctuary or town plaza) with M2 meshes + placeholder cast + one Mint-base humanoid retarget test, iso camera, move/dash/attack, 1 enemy, HUD, Android build on 12 GB phone. Go/no-go gate G1/G2.
- P1 Core: 1-2 weeks. Controller/combat/save/dialogue/quest runner/UI shell/touch; Addressables layout decided here, not retrofitted.
- P2 World: 1-2 weeks. Connected west+Briarford import script, collision, streaming/Addressables, NPC/enemy/boss placeholders, audio; crater start/quest wiring.
- P3 Parity: 1-3 weeks. Chapter 1 route, tests ported, updater parity (G3), perf pass, Gate 1A re-proof.
- Total parity: ~4-7 weeks from working editor. Playable slice in days, not parity. Beta-engine surprises add unbounded time — that is the Unity 7 risk the user accepted by ordering the beta.

## Proof slice pass criteria
- Grey connected Chapter 1 slice in-engine at game size, M2 meshes + placeholders, user look verdict
- One Mint base rigged Humanoid + retargeted idle/walk proven, or honest FAIL recorded
- 60 fps target / stable 30 floor on device, draw calls + memory reported
- Move/dash/attack/telegraph readable, save/load works
- APK installs, no crash 10 min; small content-update bundle path demonstrated or explicitly deferred to G3
- Fail = stay Blazium, sunk cost capped at slice

## Risks
- Unity 7 beta: weekly API/behaviour changes, editor crashes, Android template bugs; proof on beta may not transfer to LTS/GA — re-proof cost
- Account/licence: Unity activation/login, licence terms, build size, IL2CPP build times, URP mobile perf
- Rewrite regressions: systems re-broken (boss/save/streaming/updater defects return); route gate1a already FAIL in Blazium, parity target is moving
- Signing break: new Unity APK cannot upgrade over debug-signed Blazium install; save migration/uninstall friction for testers
- Addressables retrofit pain if content layout not planned in P1; GitHub hosting needs public releases, no token in APK
- Asset Store licence traps; free != commercial; VRoid not CC0; Tripo public/non-commercial candidate
- Character quality unchanged without better source model/artist; Mint bases unrigged/all-triangle, merged-fix3 dense candidate
- Two-engine drift if Blazium work continues in parallel — freeze one; M2 mesh lane is engine-agnostic and may continue only if user keeps it running
- Token/time burn: parity weeks; hard 10M-token stop+upload rule still applies; hourly studio updates continue only if user resumes studio

## Freeze rules during evaluation
- Blazium Chapter 1 tree frozen, not deleted; no new Blazium features while proof slice runs, critical fixes only with user go
- No migration execution, no scene/code porting, beyond the P0 slice in a separate Unity project folder
- No publish/APK release, spend, deletion, or force-push without explicit approval for that action
- MC stopped (merged-fix3, verdict pending); no mob/character models until user says; textures later

## Recommendation
Finish G0 (know whether Unity 7 beta actually installs/runs here), then run P0 proof slice only, Blazium frozen not deleted. Decide on device evidence + look verdict + updater parity, not store promises or beta hype. If the slice cannot beat grey connected Blazium Chapter 1 on the phone, stay and spend the weeks on Gate 1A proof instead.
