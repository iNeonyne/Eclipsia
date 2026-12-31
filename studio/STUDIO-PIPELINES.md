# Eclipsia Studio Pipelines — Master (2026-12-31)

Owner order: studio split into pipelines, full research every pipeline for tools to make/build and skills to get/build, research similar games first, **all tool bans lifted** (Pixel Snapper etc. evaluated on merit). Money excluded entirely. Publish/delete explicit owner only.

Status honesty: Chapter 1 NOT READY, Slice Proof NOT PASSED (only gate), strictly-final art 0, POCO/FPS/touch/thermal + fresh-player playtest NOT RUN, owner look/style verdict owed. Candidate docs only.

Roles: Mue1 orchestrator/code/pipeline/characters only; Mue2 art/environment, no characters; Mue3 research/QC/acquisition. Max parallel, anti-sprawl: lane serves slice/decisions or it does not run. Current QC bar 85 visual + 85 style (owner may change), 70–84 usable, <70 redo, maker never self-QC, owner verdict final, temporal proof for motion, breaker max 3 rounds.

Pipelines are tools agents use; **8 active, no redundant pipelines**
(Coding, Environment incl. Props/Level, Character, Design, Audio, UI/UX,
QC/Playtest, Tools/GitHub with reporting inside; Art Direction is a gate).
The table below is the detailed stage map feeding those 8. Owner env feel
vision: Sunset Steps-like voxel/pixel diorama, warm lamp pools, fog/DOF,
tiny sprites, dense detail — feel reference, own implementation only.

**Learning loop (owner 2026-12-31):** pipelines grow to fix mistakes.
Every FAIL → measured defect → root cause → fix step → validator/QC check
→ doc/skill/tool update in GitHub (`studio/PIPELINE-LEARNING-LOG.md`).
Always update GitHub; do not leave decisions/lessons only in chat/memory.
Current bar/decisions may change by owner update.

Character standard: 128px, 4 heads, 160×160 cell, 8-dir all drawn, full MC anim walk8, 24fps timeline, 64-colour game palette, dark outline, normal map, ellipse shadow, 1080p, NPC same 128 tiered. Concept = reference, redraw.

**Concept gate (owner 2026-12-31):** per character, concept art must
be shown to the owner and the owner verdict recorded BEFORE any
character build (sprite/model/animation production). No verdict =
STOP at the gate — concept work/showing only, do not build. Elyra
is the exception: her concept is already shown/existing, gate
satisfied for Elyra only. Every new NPC/enemy stops at this gate.

## Pipelines
| # | Pipeline | Owner | Input → Output | Proof gate | Research |
|---|---|---|---|---|---|
|1|Coding/Gameplay|Mue1|design spec → Blazium GDScript slice systems|headless tests>0, Mue3 QC, POCO, Slice Proof|research-coding-build.md|
|2|Environment|Mue2 maker, Mue1 gate|map-planner layout → Briarford diorama kit, day/night|layout gate, 1080p in-engine + sprite, IQC85+85, POCO|research-env-art.md|
|3|Character MC+NPC|Mue1 only|concept shown → owner verdict (GATE; Elyra exempt, new NPC/enemy stop) → concept anchors → 128px 8-dir sheets+normals|concept gate verdict recorded, prove S+walk first, IQC85+85, owner, in-engine, POCO|research-character-design.md|
|4|Game Design|Mue1+Mue3 research|story/canon → JRPG-with-action beat sheet, party/companion, 2 verb-rewards, town hub/quests, boss tells|fresh-player 5-min hook, owner direction, POCO touch combat|JRPG-ACTION-DESIGN.md + research-character-design.md|
|5|Art Direction/Style|Mue1 accountable, Mue2 executes|refs → style bible v1 palette/value/texel|same Briarford proof stills, style≥85, owner|research-env-art.md|
|6|Audio|Mue1 runtime, owner listening|motif/stems → wired buses/SFX|limiter/ducking, loudness/loop QC, owner listen|research-audio-ui.md|
|7|UI/UX|Mue1 runtime, Mue2 skin|greybox → Theme/HUD/touch/dialogue|POCO touch, readability, owner look|research-audio-ui.md|
|8|QC/Playtest|Mue3|build/assets → PASS/FAIL/NOT RUN evidence|calibration, smoke, POCO, 5 fresh players|research-qc-space.md|
|9|Pipeline/Tools/Build|Mue1|tools/skills → one-command CI, updater, upload|local CI, signed updater POCO drill, verified push|research-coding-build.md|
|10|Reporting (Space deleted)|Mue1|lane results → GitHub PR/issues, chat text|below85 text only, >=85 pics, Mue1 merge|GITHUB-CENTER.md|

## Headline findings
- Tool-rich, integration-poor: bottleneck is unmerged addons/tests/device proof, not missing tools. Ch1 recommended spend $0.
- Coding: integrate gdUnit4 + Dialogue Manager (MIT, staged); Phantom Camera/LimboAI only on measured failure. Exactly 1 test exists, no game3d/addons yet. CI designed, Actions NOT RUN (workflow scope) — owner decision.
- Env/Art: Octopath tiered diorama recipe, Eastward split pieces, Live A Live fake pools; avoid Sea of Stars 5yr lighting and Eastward 6yr hand bump. Build layout-to-greybox importer; style bible first; update stale 640/Cainos skills, build only art-direction-style new.
- Character/Design: Octopath Ikushima→Morimoto exaggerate signature; CrossCode/Sea of Stars/Hyper Light (verb rewards). MC 320 frames core, named NPC 144, background 96/base. Hand-redraw recommended, Marmor underlay, money tools excluded.
- JRPG-with-action (owner-approved 2026-12-31, `studio/JRPG-ACTION-DESIGN.md`): JRPG heart + action body. Ch1 slice only: Nia companion follower mid-Ch1 (provisional), CrossCode-medium speed (provisional), combo/dodge/parry/shard-burst, Remnant tells/stagger/phases, Briarford hearth/shop/Ask/quests/NPC schedules, crystal slot, light weakness/status, portrait dialogue/banter, story-beat progression no grind. Provisional Reward1 Shard Dash-Strike, Reward2 Halo Parry-Counter — owner override. Party-of-3/element wheel/crafting/world-map parked. Space deleted, rebuild later — no Space updates.
- Audio/UI: candidate sets exist (111 audio files, 113 UI sprites, re-QC PASS conditional 2026-12-26) but unwired — wire, don't remake. No audio skill, no general UI skill: build eclipsia-audio, rewrite 3d-pixel-ui→eclipsia-ui-ux. FMOD/Wwise not Ch1.
- QC/Space: layered QA exists on paper, execution gaps POCO/playtest/CI. Stale studio/skills mirrors (independent-qc ≥90/Cainos, art-qc iso≥80, fresh-player Cainos, device-proof 640) labelled STALE MIRROR/SUPERSEDED 2026-12-31; operative custom-skills carry the 85+85 lock bar. Build smoke harness, proof preset, perf logger, Space revision guard. Play 12 testers×14d clock flagged.

## Skills: get/build (cherry-pick, checked coverage)
Build: blazium-testing, art-direction-style, eclipsia-audio, eclipsia-ui-ux (rewrite), space-reporting (after revision guard). Update/re-base: independent-qc, art-qc, fresh-player-playtest, android-device-proof, colour-palette-pixel, 3d-pixel-world-building→hd2d-environment, dialogue-systems. Fold gaps into sprite-workflow (8-dir consistency, talk, palette swaps). Dangling refs flagged: quest-mission-design/worldbuilding/consistency-check referenced not installed. No paid skill packs.

## Tools: make/build/buy
Make: layout-to-greybox importer, smoke/input-replay harness, proof capture preset, perf logger, QC report lint, Space revision guard + Needs-you readiness checker.
Existing spine: Blazium, Marmor, Pixelorama, Krita, LibreSprite, LDtk/Tiled, Laigter, SpriteFusion normals, Unfaker, Pixel Snapper (ban lifted), rd_mimic/sprite_tool/sprite_pipeline, LMMS/Audacity/rfxgen, odiff, Perfetto/scrcpy, Lefthook/gitleaks.
Buy candidates researched only: Aseprite $19.99 (only human daily drawing), REAPER $60 if LMMS blocks, Retro Diffusion $0.05–0.18/img, Play $25 + tester clock, Sentry $29/mo post-testers. All owner-gated.

## Build order (slice-first)
1 Fix stale QC skills + calibration blind run. 2 gdUnit4+Dialogue Manager merge, smoke harness, local CI. 3 Style bible + Briarford proof street with Elyra S+walk. 4 Wire audio/UI candidate sets. 5 GitHub PR workflow ready (GITHUB-CENTER). 6 POCO proof + fresh-player round + owner verdicts. Then multiply character/env content.

Open owner decisions batched in research docs: CI activation route, Reward1/2 identity, DOF in/out, Aseprite buy, EN vs EN+AR, listening verdict, UI family keep/re-skin, Play path timing.
