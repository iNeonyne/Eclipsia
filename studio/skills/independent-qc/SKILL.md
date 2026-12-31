---
name: independent-qc
description: Independent QC for Eclipsia lanes/assets/code/scenes/story/batches. Use before showing any candidate, at gate reviews, when a maker claims a high score, or when PASS/FAIL/NOT RUN evidence is needed. Maker never self-QC; visual>=85 + style>=85 lock candidate, 70-84 usable, <70 redo; temporal proof; measured defects. Owner verdict final; candidate never done on QC alone.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# Independent QC (re-based 2026-12-31)
Method owner. Domain skills own craft axes: `art-qc` (art),
`fresh-player-playtest`, `android-device-proof`, `colour-palette-pixel`,
`3d-pixel-world-building` (HD-2D env), `dialogue-systems`.
## Current lock (2026-12-31, wins over history in this file)
- Blazium 0.9.149 + GDScript, Android, POCO X6 Pro 5G (12 GB) class first.
  Chapter 1 NOT READY, Slice Proof NOT PASSED (only gate), final art 0.
  POCO/FPS/touch/thermal + fresh-player playtest NOT RUN until run.
- Character: 128px hair-to-feet, 4 heads (head 32px), 160x160 cell,
  anchor (80,144), 8 directions ALL DRAWN (no mirror/flip), walk 8,
  full MC set 40/dir=320 (named NPC 144, background 96, same 128px),
  24fps timeline holds, 64-colour GAME palette (~34/hero, ~24-34 NPC),
  1px dark outline, normal map (+spec where needed), ellipse runtime
  shadow, 1080p (1920x1080) internal/judging. Concept = reference only,
  redraw simplified; never trace/convert the concept image as sprite.
- QC: visual >=85 AND style >=85 = lock candidate; 70-84 usable for
  integration/device only; <70 redo. Maker never self-QC. Owner look
  verdict final both ways. Candidate != done (validator PASS + IQC
  PASS + integration + owner verdict). Temporal proof for motion.
  Specific measured defects + concrete fixes. Breaker max 3 rounds.
- Concept gate (owner 2026-12-31): per character, concept art shown +
  owner verdict recorded BEFORE character build; no verdict = STOP,
  build without it = QC FAIL (Blocker). Elyra exception (concept
  already shown/existing); every new NPC/enemy stops at the gate.
- Roles: Mue1 orchestrator/code/pipeline/characters only; Mue2
  art/environment, no characters; Mue3 research/QC/acquisition.
- Money excluded (owner 2026-12-31): free/open/our-built only. Any
  step needing money = parked, free alternative or NOT RUN
  (blocked-money-excluded). No spend/publish/delete without owner.
- Superseded, do not judge by: 75+75 lock bar (raised to 85+85,
  owner 2026-12-31), Cainos/iso 64x32/48px, >=90 sendable,
  iso >=80, 640x360 judging, pixel filter, selout, mirrored dirs,
  150px/720p cast, Unity. History/variants kept, not authority.
  Authority: Eclipsia/studio/CHARACTER-SPRITE-STANDARD.md,
  CHARACTER-PIPELINES.md, STUDIO-PIPELINES.md.

## Rule zero: independence
1. Maker never self-QCs (not made/edited/prompted it). Same Muse,
   different agent OK; same agent re-reading own work is not QC.
2. QC gets claim + spec/locks + files, NOT maker history/excuses/score.
3. QC read-only on candidate: defects + owner lane; maker fixes,
   re-QC changed + regression axes. Never fix-then-pass own fix.
4. Spec compliance first, quality second. Praise never rescues spec fail.
5. QC PASS = "ready for owner verdict", never done.
## Evidence contract (every report)
- Claim restated so it can fail (metric, threshold, scope, version/SHA).
- Verdict per axis PASS/FAIL/NOT RUN, never blended. Hiding NOT RUN
  (device/playtest/in-engine/verdict) inside PASS = QC FAIL.
- Two scores separately: visual /100 and style /100, each from
  measurements (px, %, hex, counts, ms, FPS). No numbers = FAIL QC.
- Denominator always (9/320 frames, 38/38 tests). Count PASS lines,
  not only absence of FAIL (early exit prints no failures).
- Defects Blocker/Major/Minor/Note, each: file/piece, measured size
  of defect, concrete fix, owner lane. Vague = returned.
- Regression statement + baseline; test/baseline edited to pass =
  Blocker until justified. What was NOT checked, named.
## Scoring / disposition
- >=85 visual AND >=85 style, no Blocker, no axis FAIL: lock candidate
  (owner 2026-12-31, supersedes 75+75 everywhere: character/env/UI/
  audio/style; no score inflation to reach 85)
  -> owner verdict. 70-84 either score: usable integration/device
  only, defects recorded, not final, not mass-produce. <70: redo
  failing axes. Any Blocker: FAIL at any score.
- Unmeasured axis = NOT RUN and caps disposition at usable at best;
  never average a FAIL/NOT RUN axis into a passing score.
- Owner reject at 85 = FAIL; owner accept below bar = move on,
  defects recorded. Never inflate toward 85.
## Intake (refuse/ NOT RUN without)
Claim+version; spec anchor (standard/pipelines/canon, owner-picked
concept); proof at judging size (1080p in-engine still; character
native 1x + nearest x4/x8 + in-context beside cast/buildings;
temporal sequence if moving); mechanical evidence (validator JSON,
tests, draw calls/tris); provenance/licence. Raw store art never in
public repo / never redistributed.
## Axes by domain (score each, PASS/FAIL/NOT RUN)
- Character: 128/4-head/160/anchor(80,144) drift<=4px, 8 drawn dirs
  asymmetry correct (exact-flip pair = FAIL), frame counts per tier,
  limbs move, palette subset of locked 64, binary alpha, dark outline,
  normal aligned + moving-light check, ellipse shadow, identity/canon
  (broken segmented halo, purple scarf, no idle crystals, A-114 one
  blade Ch1 shards attack-only, RED telegraphs only).
- Env: map-planner layout adapted (never grid/arena), height/terraces,
  5 detail layers without noise/cramped, texel density vs sprite,
  palette/value, occlusion/fade, collision=visible, day/night read.
- Code/scene: spec, tests that can fail (zero tests = FAIL), live
  wiring (input/physics/signals), save/dialogue flags read+write,
  perf guardrails, log clean, no secrets/raw store, diff hygiene.
  Headless PASS = logic only, never playable.
- Story/dialogue: canon, continuity, every flag writer has reader,
  reachability/softlock/retry, counts planned vs built.
- Build: version/package/signing, size/hash, updater checks, install;
  POCO FPS/touch/thermal NOT RUN until on device. QC never publishes.
## Temporal proof + breaker
Moving/shimmering (anim, cape/scarf/halo lag, water/grass/lamp,
day/night, camera, LOD, Slice Proof): in-engine sequence >=1s,
>=30 frames at 24fps timeline + clip + contact sheet >=6 + first/last
stills + frame-diff mean/max %. Check flicker (static region change),
z-fight, popping, loop seam (last-vs-first), foot slide, anchor drift.
One still for motion = temporal NOT RUN. Desktop/Xvfb != POCO perf.
Fix loops max 3 rounds, score/round tracked; same defect 2 rounds or
gain <=2 pts or 3 rounds under bar -> stop, fresh root-cause, change
approach or owner call, park as variant. No identical 3rd redo.
## Visual regression
Baseline = owner-approved proof, fixed camera/light/seed/size, dated;
never overwrite to hide diff. Same conditions, report regions+meaning
not only %. Declare dynamic masks first or INCONCLUSIVE. 1x first.
## Calibration
`Eclipsia/studio/QC-CALIBRATION.md`: blind run on frozen failures,
>=18/20 FAIL-with-defect before >=85 trusted; agreement log per owner
verdict; false-pass >25% or owner-catches-first 3/10 -> recalibrate,
freeze lock promotions. A non-blind desk run does NOT certify this.
## Anti-patterns (auto-fail QC)
Self-QC; citing maker score; >=85 unmeasured; beside-context missing;
tests reading source only; NOT RUN omitted; candidate called done;
old-rule basis (75+75/Cainos/iso/640/>=90/>=80/mirror) used as judging rule.
## Report format
Claim · maker · QC (non-maker) · round · visual/style scores ·
axis table PASS/FAIL/NOT RUN + measured evidence · Blockers ·
defects (fix+owner) · regression · NOT checked/NOT RUN · disposition
(lock candidate / usable / redo) · proof paths. Candidate only.
