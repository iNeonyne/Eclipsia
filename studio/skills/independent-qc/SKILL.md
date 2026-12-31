---
name: independent-qc
description: Independent quality control for Eclipsia lanes, assets, code, scenes, story and batches. Use before sending/showing any candidate, at cycle/gate reviews, when a maker claims QC 90-100, or when PASS/FAIL/NOT RUN evidence is needed. Enforces maker-never-self-QC, scored rubrics per domain, visual regression baselines, asset validation, and honest evidence. User look verdict is final; candidate is never done on QC alone.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.1"
  type: quality-control
  domain: studio-workflow
---

> STALE MIRROR — SUPERSEDED (2026-12-31): operative skill is
> `~/workspace/custom-skills/independent-qc/SKILL.md`. QC lock bar is now
> independent QC >=85 visual AND >=85 style (70-84 usable only,
> <70 redo; owner verdict final; maker never self-QC), superseding
> any 75/80/90 bar below. Kept as history, not authority.

# Independent QC

Created 2026-12-29 after repeated QC-100 claims on candidates the user then
rejected ("These don't fit at all", M2 Cainos C1/C2). The failure was not
effort: makers scored their own work, rubrics were unmeasured, and proof
judged the batch alone instead of against the anchor/game/device. This
skill owns the QC method; domain skills own their craft checks
(`blazium-verify`, `blazium-visual-proof`, `tileset-style-matching`,
`consistency-check`, `content-audit`, `systematic-debugging`, `pixel-art`).

## Rule zero: independence

1. Maker never self-QCs. QC agent/lane must not have made, edited, or
   prompted the candidate. Same Muse, different agent is acceptable;
   same agent re-reading its own work is not QC.
2. QC gets the claim, the spec/locks, and the files — not the maker's
   session history, excuses, or score. Fresh context finds what makers miss.
3. QC is read-only on the candidate: report defects with owner; do not
   quietly fix and then pass your own fix. Fixes go back to maker, then
   re-QC the changed axes plus regression axes.
4. Two-stage order: **spec compliance first** (does it do/match what was
   asked, locks, canon), **quality second** (craft, performance, polish).
   Quality praise never rescues a spec fail.
5. User verdict is final for look/feel. QC PASS means "sendable for
   verdict", never "done". Done = validator PASS + independent QC PASS +
   integration + user verdict.

## Evidence contract (every QC report)

Report exactly, no adjectives without numbers:

- **Claim restated so it can fail** (metric, threshold, scope).
- **Verdict per axis: PASS / FAIL / NOT RUN** — never blend. NOT RUN is a
  success state when a surface was not exercised (device, listening,
  playtest, beside-anchor); hiding NOT RUN inside PASS is a QC fail.
- **Evidence quoted**: command + raw output/counts, file paths, image
  paths at game size, measurements cited (hexes, px, ms, FPS, counts).
  "Looks good / QC 100" without cited measurements = FAIL the QC itself.
- **Count PASS lines, not only absence of FAIL.** A run that exits early
  prints no failures. State denominator: e.g. 38/38, 0/18 gate, 8 pieces.
- **Defects graded**: Blocker (spec/canon/licence/crash/softlock) /
  Major (axis fail, redo before send) / Minor (fix in integration) /
  Note. Each with file:line or piece number and owner lane.
- **Regression statement**: what previously passing thing was re-checked,
  baseline used, and whether old tests/bots were changed to make new work
  pass (changing the test to pass = Blocker until justified).
- **What was NOT checked**, named. Absence of evidence is not evidence.

## Scoring rubric (sendable threshold)

Score each axis 0-100 from measurements, not vibes. Sendable only if
overall >=90 AND no axis FAIL AND no Blocker. Any single axis fail =
redo before send, not send-and-hope. QC 100 requires every axis measured;
unmeasured axis caps overall at 89 and verdict is NOT RUN for that axis.

### Art / asset batch axes
Palette exactness (off-palette count, exact hex ramps) · outline (1px at
game size, colour family, no black unless locked) · detail density vs
anchor (clusters per 32x32, cluster size) · view angle (front-face ratio)
· scale (tile footprints, character-relative) · shadow (shape/colour/
alpha/offset, contact) · value/saturation zoning (greyscale separation) ·
silhouette readability at game size · identity/canon locks · licence/
provenance (source, raw store files out of public repo) · manifest
completeness (sizes, pivot, collision, variants). Proof required:
numbered side-by-side vs anchor, scene mock at game size with character
scale, greyscale, repeat check for tiles. See `tileset-style-matching`.

#### Style-quantify: score the 9 elements (2026-12-30)

Art QC reports one scored row per element from the 9-elements checklist
in `tileset-style-matching`, re-measured from files/proof, never copied
from the maker's sheet: **1 perspective** (high top-down, front-face
px/tile vs anchor) · **2 resolution** (32px tile, Elyra ~150px at 720p,
nearest/integer scale) · **3 colour** (exact Cainos hex ramps, e.g.
grass `#72751B`, stone `#878579`, wall `#5F554C`→`#94928B`, off-palette
count, RED telegraphs only) · **4 proportions** (Elyra ~3.5 heads, cast/
prop character-relative) · **5 light/shadow** (one light story, warm
`#311512`/`#39160A` ~30%, contact `#38170D` ~20%, never grey/black) ·
**6 texture** (flat ground + speckle vs dense prop micro-variation,
clusters/32x32 within ±30%) · **7 line** (1px at game size, `#4F2913`
family, no black) · **8 post-processing** (nearest/no-filter, grade/
vignette keeps value bands + RED telegraph readable, device NOT RUN
until POCO) · **9 review** (numbered beside-real-Cainos same scale,
scene mock 1x game size, greyscale, 4x4 repeat). Each row: PASS/FAIL/
NOT RUN + measured number + score. Any element FAIL or unmeasured =
not sendable (unmeasured caps overall at 89); averaging a failed
element into ≥90 is an auto-fail of the QC itself.

### Code / scene axes
Spec compliance · correctness (tests that would catch regression; flip a
condition mentally or actually and confirm test fails) · live wiring
(physics/signals/input actually connected, not logic-only) · viewport/
resolution independence · performance (draws, allocations, FPS budget) ·
error/warning log clean · save/updater safety where touched · no secrets,
no raw store assets committed · diff hygiene (no unrelated churn, no
test weakened). Headless logic PASS + playable surface FAIL is a normal,
honest split verdict — report both.

### Story / content axes
Canon locks · continuity (names, places, timeline, who knows what) ·
choice/flag readers exist for every writer · quest reachability and
softlock/retry paths · counts planned vs built (`content-audit`) ·
cross-doc conflicts (`consistency-check`) · tone/voice. Contradictions
found are reported, never silently harmonised.

### Build / release axes
Version/package/signing identity · permissions minimal · size/hash
recorded · updater manifest/hash/host checks · install + first launch ·
device FPS/touch/thermal (NOT RUN until on POCO) · rollback path.
Publishing needs explicit user approval for that release; QC never
publishes.

## Visual regression (baselines, not memory)

1. Baseline = approved proof image at fixed camera/zoom/resolution,
   named with date + claim. Store beside evidence, never overwrite a
   baseline to make a diff disappear; new baseline needs verdict.
2. Compare same camera, same size, same scene state. Report diff as
   regions + meaning (intended vs unintended), not only pixel %.
   Pixel-identical is required only where claim says so (palette,
   outline, identity outside edited region).
3. Mask/declare dynamic elements (animation frame, particles, clock)
   before comparing; undeclared dynamics = INCONCLUSIVE, not PASS.
4. Judge at 1x game size first, zoomed second. Number every comparison.
5. Aspect set for UI/HUD: 16:9, 19.5:9, 4:3 where layout can break.

## Asset validator checklist (batch intake)

Files exist and open · dimensions/pivot/frame counts exact · alpha clean
(no keying holes, no fringe) · palette within locked ramps (count
off-palette) · naming/manifest matches disk · collision/footprint stated ·
licence + source recorded, redistribution limits respected · no duplicate
or stale variant silently replacing approved · integration path named
(scene, import settings nearest/no-filter for pixel art) · candidate
labelled candidate until user verdict.

## Anti-patterns (auto-fail the QC)

- Maker scoring own work; QC citing maker's score as evidence.
- QC 90-100 with "palette approximated", unmeasured density, or no
  beside-anchor/game-size proof.
- Tests that only read source code; green suite with unplayable surface
  reported as playable PASS.
- Baseline/test edited in same change without flagging.
- NOT RUN surfaces (device/FPS/touch/listening/playtest/verdict) omitted.
- Candidate called done/final/ready before integration + user verdict.
- Averaging a FAIL axis into a passing overall score.

## Fix loop

Blocker/Major -> back to maker with defect list -> maker fixes -> QC
re-checks failed axes + one regression axis -> max 2 fix/re-QC cycles,
then escalate: method/skill gap audit (`skill-gap-audit`) or user
decision, not a third identical redo. Track cycle count in report.

## Eclipsia override (authoritative)

- Chapter 1 / Gate 1A first; Blazium/GDScript Android; 2D whole-sprite
  chibi cast, 1px outline, Cainos anchor for Briarford, RED telegraphs
  only, A-114 one crystal blade Ch.1 shards on attack only.
- M2 env only, QC >=90 before send, numbered, beside real Cainos at game
  size; raw store PNGs out of public repo, no redistribution.
- No Pixel Snapper ever. No credit spend without exact cost + explicit
  approval; configured key is not consent. No publish/push/delete on QC.
- Hourly studio cards show only 100% done assets; QC reports summarise,
  do not dump useless files on the user.

<!-- eclipsia-2026-12-30-video-lessons -->
## Eclipsia video-lessons addendum (2026-12-30, authoritative)

**9-element style quantify:** every art batch fills/scores all 9
(perspective, resolution, colour, proportions, light/shadow,
texture, line, post-processing, review) with measured numbers vs
the Cainos anchor before drawing and again in independent QC;
any element FAIL or unmeasured caps the batch below sendable
(<90), user look verdict final. "Looks Cainos-ish" is not a claim.

**Scope + hook (locked):** Chapter 1 playable slice only until Gate 1A
re-proof + POCO device proof; park (never delete) non-serving work.
Hook = first 5 minutes on phone: fluid Elyra, one crystal blade from
shards on attack (A-114), RED telegraph dodge, one personhood/
ordinary-life beat, clear objective. No scale-up/"playable" claim
before device proof; headless PASS = logic only.
**Weapons later, data-driven:** Ch.1 one crystal blade only, shards
attack-only, no idle crystals, no form-switching/UI. Later chapters
Elyra makes different weapons (Dual/Sword/Scythe parked, list open);
build then as data (assembly/animation, combo, hitbox, skills/ult,
cost/cooldown/tags, unlock beat), never Ch.1 scope creep.
**Tool record:** yt-dlp in venv `~/workspace/tools/yt-dlp-venv`
(binary `~/workspace/tools/yt-dlp-venv/bin/yt-dlp`, verified
2026.12.12 on 2026-12-30) for user-sent video research
(metadata/transcripts/frames); Muse handles it, user does not.

QC also checks: vignettes/landmarks/loops walked at game size, story beats change play with visible consequences, core vs peripheral separation, authored-quest reason/prerequisite/reward, hit-formula tiers + tween rest values, shape-language greyscale read. Unmeasured axis caps score <90; makers never self-QC.


## Temporal proof + stuck-loop breaker (owner adopted 2026-12-30)

**Temporal axis:** any candidate with motion/shimmer (animation,
cape/halo springs, water, grass wind, lamp/godray, day/night
transition, camera move, LOD swap, Slice Proof) is QC'd on an
in-engine 640×360 sequence (≥30 frames / 1 s, clip + contact sheet
≥6 frames + first/last stills), not a single still. QC report adds
a temporal verdict PASS/FAIL/NOT RUN covering flicker, z-fighting,
popping/LOD swap, loop seam (last-vs-first frame diff), and motion
readability at 640, with consecutive-frame diff% mean/max quoted.
Static-region frame-to-frame change = flicker finding. No sequence
supplied for a moving candidate = temporal axis NOT RUN, which caps
the verdict like any unmeasured axis. Xvfb sequence ≠ POCO perf.

**Stuck-loop breaker:** fix/re-QC loops max 3 rounds, round count +
independent score per round tracked in the report. Stop and escalate
(fresh-agent root-cause → changed approach or owner decision) when
the same defect survives 2 rounds, score gain ≤2 points round-over-
round, or 3 rounds pass without reaching the bar. A 3rd round needs
a changed approach or measured gain — never a third identical redo,
never score inflation toward a target (90/100 or any other).
Full contract: `studio/WORKFLOW-ADAPTS.md` §5–§6,
`studio/VISUAL-REGRESSION.md` temporal section.
