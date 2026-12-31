---
name: fresh-player-playtest
description: Fresh-player playtest for Eclipsia Chapter 1 - one question, 5 fresh players, watch-don't-help, first-5-min hook, wayfinding/combat/touch measures, PASS/FAIL/NOT RUN. Use before any playable/ready claim. Protocol owner; independent-qc owns QC, android-device-proof owns POCO numbers.
license: MIT
metadata: {author: Muse for Eclipsia, version: "2.0", updated: "2026-12-31"}
---
# Fresh-Player Playtest (re-based 2026-12-31)
Prove a stranger starts Ch1, hooks in 5 min, finds way, fights,
uses touch on POCO unaided. Agent/bot/headless runs are checks,
never fresh-player evidence. NOT RUN until run - today NOT RUN.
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

## Entry bar
Playable slice build (named id/SHA) that passed mechanical+spec IQC;
art shown to players should be >=70 usable (below = redo first,
playtest would measure defects already known). Known-issue list
attached. No scale-up/content multiply on failed round.
## Who counts fresh
Not seen build/area, not briefed controls/route/solutions; genre
experience recorded. Maker/QC/watchers of the beat excluded.
Gate round: 5 fresh, one written question (e.g. reach objective +
win first RED-telegraph fight unaided?), >=4/5 unaided PASS, no
severity-1 (crash/softlock/can't progress) open. n=1 reported as n=1.
3 rounds of 5 with fixes between beats 15 at once.
## Session (observe, don't help)
1. Fresh install/save, no dev flags/cheats, recording+timer, build/
   device/date logged. POCO X6 Pro named or device NOT RUN.
2. Brief only: "Play as you normally would. Think aloud if you like.
   I can't help or answer questions about the game."
3. Silent observe; timestamp first input/move/objective understood/
   combat/death, stuck >15s, wrong turns, questions asked, quit point.
4. Intervene only crash/softlock/hardware/>3min stuck; intervention
   = FAIL that beat, logged. No mid-session fixing.
5. After, max 5 questions (trying to do? lost where? fun? unfair/
   broken? keep playing why?) verbatim separate from interpretation.
## Measures (each PASS/FAIL/NOT RUN + number)
- Hook: meaningful action <=60s, goal in own words by 5min,
  would-keep-playing verbatim.
- Wayfinding: objective unaided, 0 interventions, <=2 stuck>15s/5min,
  exit findable post-combat; landmark sightlines work.
- Combat: A-114 one blade read correctly, shards attack-only noticed
  not confusing, RED telegraph reacted by 2nd, attack found unaided,
  deaths+cause counted.
- Touch: move/attack/interact via touch, mis-taps/occlusion counted,
  same control >3 mis-taps = FAIL control, none never-found.
- Comprehension: objective paraphrase matches intent, dialogue
  read/skipped noted; exactly-two-rewards progression understood.
- Stability/perf: crash/softlock/save-load/background-resume;
  FPS/thermal from android-device-proof, desktop numbers excluded.
## Workflow
Maker claim -> IQC build identity/known issues -> 5 sessions ->
report same cycle -> fix top 1-3 only -> new build -> NEW fresh
players for changed beats + regression beats. Defects Blocker/
Major/Minor/Note with timestamp+owner. Raw quotes in
studio/playtests/<date>-<question>.md, summary to Space.
## Pitfalls
Helping then PASS; maker as fresh; briefing route; agent run as
playtest; averaging away stuck player; leading questions; FPS from
desktop; testing before slice exists (measures absence, not design).
## Report
Build/SHA+date · device or NOT RUN · question · n+freshness ·
timeline · measures table · interventions · defects+owner ·
verbatim · recording paths · NOT tested named · fix-1-3/retest or
gate recommendation. Slice Proof still needs POCO + owner verdict.
