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
Camera: classic iso ortho ~35° elevation, fixed yaw 45° (owner go iso
2026-12-31; high 55° top-down not chosen). All env/character proofs
framed at 35/45; no Chapter 1 yaw rotation.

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
|2|Environment incl Props/Level|Mue2 maker, Mue1 gate|map-planner layout → Briarford diorama kit, day/night|layout gate, 1080p in-engine + sprite, IQC85+85, POCO|research-env-art.md|
|3|Character MC+NPC|Mue1 only|concept shown → owner verdict (GATE; Elyra exempt, new NPC/enemy stop) → concept anchors → 128px 8-dir sheets+normals|concept gate verdict recorded, prove S+walk first, IQC85+85, owner, in-engine, POCO|research-character-design.md|
|4|Game Design incl Story/Writing stage|Mue1 writing/canon, Mue3 research/QC|story/canon → chapter beat sheet → scene/quest brief → dialogue/banter/rumours/lore → flags → playable beat; JRPG-with-action, 2 verb-rewards, town hub/quests, boss tells|independent consistency/readability QC, fresh-player 5-min hook + comprehension, owner canon verdict, in-game playable proof|GAME-DESIGN-PIPELINE.md + STORY-WRITING-PIPELINE.md + JRPG-ACTION-DESIGN.md|
|5|Art Direction GATE not pipeline|Mue1 accountable|style bible rules applied env/character/UI|style≥85 owner|PROPS-ENV-PIPELINE.md + PIPELINE-REDUNDANCY-AUDIT.md|
|6|Audio|Mue1 runtime, owner listening|motif/stems → wired buses/SFX|limiter/ducking, loudness/loop QC, owner listen|research-audio-ui.md|
|7|UI/UX|Mue1 runtime, Mue2 skin|greybox → Theme/HUD/touch/dialogue; icons stage (AI→simplify, master palette, consistency validator)|POCO touch, readability, owner look|research-audio-ui.md + ICONS-PIPELINE.md|
|8|QC/Playtest|Mue3|build/assets → PASS/FAIL/NOT RUN evidence|calibration, smoke, POCO, 5 fresh players|research-qc-space.md|
|9|Pipeline/Tools/Build|Mue1|tools/skills → one-command CI, updater, upload|local CI, signed updater POCO drill, verified push|research-coding-build.md|
|10|Reporting PARKED merged Tools/GitHub|Mue1|PR/issues text|below85 text only|GITHUB-CENTER.md|

## Headline findings
- Tool-rich, integration-poor: bottleneck is unmerged addons/tests/device proof, not missing tools. Ch1 recommended spend $0.
- Coding: integrate gdUnit4 + Dialogue Manager (MIT, staged); Phantom Camera/LimboAI only on measured failure. Tests exist (gdUnit/audio-UI logic PASS); bottleneck is in-scene wiring, not test count. CI designed, Actions NOT RUN (workflow scope) — owner decision.
- Env/Art: Octopath tiered diorama recipe, Eastward split pieces, Live A Live fake pools; avoid Sea of Stars 5yr lighting and Eastward 6yr hand bump. Build layout-to-greybox importer; style bible first; update stale 640/Cainos skills, build only art-direction-style new.
- Character/Design: Octopath Ikushima→Morimoto exaggerate signature; CrossCode/Sea of Stars/Hyper Light (verb rewards). MC 320 frames core, named NPC 144, background 96/base. Generated/script concept simplification (no hand-drawn parametric variants), money excluded.
- JRPG-with-action (owner-approved 2026-12-31, `studio/JRPG-ACTION-DESIGN.md`): JRPG heart + action body. Ch1 slice only: Nia companion follower mid-Ch1 (provisional), CrossCode-medium speed (provisional), combo/dodge/parry/shard-burst, Remnant tells/stagger/phases, Briarford hearth/shop/Ask/quests/NPC schedules, crystal slot, light weakness/status, portrait dialogue/banter, story-beat progression no grind. Provisional Reward1 Shard Dash-Strike, Reward2 Halo Parry-Counter — owner override. Party-of-3/element wheel/crafting/world-map parked. Space deleted, rebuild later — no Space updates.
- Audio/UI: candidate sets exist (111 audio files, 113 UI sprites, re-QC PASS conditional 2026-12-26) but unwired — wire, don't remake. No audio skill, no general UI skill: build eclipsia-audio, rewrite 3d-pixel-ui→eclipsia-ui-ux. FMOD/Wwise not Ch1.
- QC/Space: layered QA exists on paper, execution gaps POCO/playtest/CI. Stale studio/skills mirrors (independent-qc ≥90/Cainos, art-qc iso≥80, fresh-player Cainos, device-proof 640) labelled STALE MIRROR/SUPERSEDED 2026-12-31; operative custom-skills carry the 85+85 lock bar. Build smoke harness, proof preset, perf logger, Space revision guard. Play 12 testers×14d clock flagged.

## Skills: get/build (cherry-pick, checked coverage)
Build: blazium-testing, art-direction-style, eclipsia-audio, eclipsia-ui-ux (rewrite), space-reporting (after revision guard). Update/re-base: independent-qc, art-qc, fresh-player-playtest, android-device-proof, colour-palette-pixel, 3d-pixel-world-building→hd2d-environment, dialogue-systems. Fold gaps into sprite-workflow (8-dir consistency, talk, palette swaps). Dangling refs flagged: quest-mission-design/worldbuilding/consistency-check referenced not installed. No paid skill packs.

## Tools: make/build/buy
Make: layout-to-greybox importer, smoke/input-replay harness, proof capture preset, perf logger, QC report lint, Space revision guard + Needs-you readiness checker.
Existing spine: Blazium, Marmor, Pixelorama, Krita, LibreSprite, LDtk/Tiled, Laigter, SpriteFusion normals, Unfaker, Pixel Snapper (ban lifted), rd_mimic/sprite_tool/sprite_pipeline, LMMS/Audacity/rfxgen, odiff, Perfetto/scrcpy, Lefthook/gitleaks.
Buy candidates: NONE — money excluded entirely (owner 2026-12-31); paid tools/credits parked, do not propose.

## Build order (slice-first)
1 Fix stale QC skills + calibration blind run. 2 gdUnit4+Dialogue Manager merge, smoke harness, local CI. 3 Style bible + Briarford proof street with Elyra S+walk. 4 Wire audio/UI candidate sets. 5 GitHub PR workflow ready (GITHUB-CENTER). 6 POCO proof + fresh-player round + owner verdicts. Then multiply character/env content.

Open owner decisions batched in research docs: CI activation route, Reward1/2 identity, DOF in/out, Aseprite buy, EN vs EN+AR, listening verdict, UI family keep/re-skin, Play path timing.

## Pipeline improvements 2026-12-31 (learning loop, PR15 merged e26259c3)
Base SHA recorded per lane; pull latest GitHub centre first, no stale work,
no forks/login sharing (option 2: Mue2/Mue3 send to Mue1, Mue1 PR review/merge).
Money excluded, free/open/ours. QC bar 85+85 to lock/show owner; below-bar
text only unless owner asks. Chapter 1 NOT READY, Slice NOT PASSED, final 0.

- **Concept simplification stage (Character, before sprite build):**
  concept -> measured landmark stack (heads, halo air-gap/breaks, scarf,
  open-V + 3 spine cores, blade hand/view) -> anchor exaggeration for 128px
  (halo breaks, red eye+lash only, irregular flame cape 5-7 tongues, no
  stripes) -> pixel anchor test -> independent QC. Converter alone never
  passes (face/halo/trim collapse measured). Generated/script route only:
  **no hand-drawn parametric variants** — variants are parameter/seed/
  palette/script changes so they repeat and scale.
- **Parametric kits (Environment incl Props/Level):** one kit = parameters
  (seed, palette ramp, scale, tint, rotation, tier tris budget) + validator
  (`studio/tools/env-pipeline/env_pipeline.py`) + atlas/MultiMesh merge.
  Context-first plot/neighbours/elevation/door-path/collision still required;
  kit variation never overrides layout (map-planner, never grid/arena).
  Silhouette first, render tricks second (tree lesson). Sunset style
  (voxel diorama, timber, warm radial lamp pools, fog/fake tilt-shift,
  dense detail, tiny sprite) is part of this pipeline: manifest style
  block + validator gate, own implementation only.
- **Stages, not new pipelines:** Combat (Design spec -> Coding frame data/
  hitbox/tells -> Character/Env art -> QC temporal + fresh-player),
  Story/Writing (Design canon/beat sheet/scene brief/dialogue+flags ->
  independent consistency QC -> Character concept brief / Coding dialogue
  +save flags / Env dressing / UI journal -> in-game playable beat ->
  fresh-player comprehension; doc `studio/STORY-WRITING-PIPELINE.md`),
  Quest (Design beat/flags -> Coding dialogue/save flags -> UI journal ->
  QC walkthrough), Save (Coding schema/version/migration -> UI slots ->
  QC round-trip + corrupt-save), Audio (motif/stems -> buses/ducking/
  limiter -> owner listen), UI (greybox -> Theme/HUD/touch/dialogue skin ->
  readability QC). Each stage: input, owner, validator/test, QC gate.
- **POCO non-blocking:** POCO/FPS/touch/thermal proof gates final lock,
  Slice Proof pass and any release — it does NOT block docs, code, candidate
  art, integration or QC. Label POCO NOT RUN honestly; never claim device
  proof from desktop. Same for fresh-player playtest: gates slice verdict,
  not candidate work.
- **CI fix:** Actions `validate` failed on main/PR15/16/17 because workflow
  calls missing `tools/studio/validate_studio.py`. Added lean validator +
  unit test (centre docs, QC85/status strings, exclusion scan); workflow
  file itself untouched (token has no workflow scope, excluded).

## Playable-results operating rules (2026-12-31 fine-tune)
Owner: dynamic roadmap per chapter, goal playable parts not million
tests/non-results. Progress = LOCKED minutes only (QC85+85 + POCO +
owner). Candidate playable minutes are the working target; tests,
validators, kits, specs never count.

1. **One segment WIP:** one roadmap segment at a time (Hook 5m first),
   one integrator (Mue1). Lane brief must name segment, demo entry,
   player verb, flag produced/consumed, segment exit. No segment =
   lane does not run, unless it removes a named blocker for it.
2. **Done = playable:** no lane done when artifact/test passes; done
   when player can enter, act, change state, save, exit in segment.
   Below-85 candidates/proxies may wire internally, never shown as
   ready art, never final.
3. **Freeze non-blockers:** no new tools/skills/validators/variants/
   specs unless named segment blocker. Mue3 refill = playable-segment
   research/QC/playtest/perf, not spec/test refill.
4. **Concept batch + minimum verbs:** batch Ch1 NPC/enemy/Nia/boss
   concepts for one owner verdict (Elyra exempt); after verdict build
   only segment verbs (idle/talk/walk, telegraph/attack/hit/death),
   full 8-dir sets after segment playable.
5. **Environment = traversable route:** kit deliverable includes
   spawn, collision, door trigger, foreground fade/cut, lamp tint,
   exit at iso 35/45. Isolated kit proof is not a deliverable.
6. **One state-chain contract:** Hook->Town->Field->Boss->Reward flag
   table (producer/consumer/checkpoint/save/exit); wire existing
   dialogue/audio/UI candidates, do not remake.
7. **Proof budget:** one proof per gate/part/SHA, max 3 rounds, then
   change approach/kill. Temporal proof for motion. Maker != QC.

## Game Design fine-tune 2026-12-31
- Defect: canon volume, no playable translation layer; combat/quest
  logic unwired, choice flags consumed by presence, quest no payoff,
  El/meal/reward canon conflicts, mystery overload.
- Fix: `studio/GAME-DESIGN-PIPELINE.md` (story/combat/quest stages,
  segment contract, anti-generic, QC/fresh-player gates) +
  `studio/design/ch1-hook.segment.json` + validator
  `studio/tools/game-design/game_design.py` (tests 7 PASS).
- Next playable: wire combat+quest+HUD+1 enemy+DODGE/GUARD into demo
  iso 35/45, one smoke proof. LOCKED 0/45, POCO NOT RUN.
