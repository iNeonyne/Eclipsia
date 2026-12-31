# GitHub is centre of dev — canonical protocol (updated 2026-12-31)

Owner decisions (may change by owner update; newest dated owner decision here wins):
GitHub is the centre of dev. No stale info there. Every agent reads for
changes before work. **Always update GitHub — do not leave decisions,
lessons, or state only in chat/memory.** Mue1 is boss of studio execution
and has full GitHub control; owner keeps look/direction and
publish/spend/delete approvals.

## Read-first every session/lane (no stale work)

1. Pull/read latest `main`; record the **base SHA** in your report/patch.
2. Read `README.md`, this file, `studio/TRUTH.md` banner,
   `studio/STUDIO-PIPELINES.md`, and the pipeline doc for your lane.
3. Check open PRs/issues and milestone **Chapter 1 Slice Proof**.
4. If `main` moved during your lane, re-pull/re-check before sending;
   stale-base work is queued/redone, not merged. Chat/memory older than
   the repo loses; fix a stale doc in the same PR that exposes it.

## Current truth

JRPG-with-action, Blazium + GDScript, Android POCO class first.
Character sprite standard: 128px, 4 heads, 160 cell, 8 directions all drawn,
full set, 64-colour game palette, dark outline, normal map, ellipse
shadow, 1080p, NPC same 128 tier. Story → concept → independent QC at
current bar → show owner → owner approval → character build. Concept art
is reference only: redraw simplified, never trace/convert as final.
Current QC bar is **85 visual + 85 style** to lock/show owner; the owner
may change the bar. Below-bar art is not shown to the owner unless the
owner explicitly asks for that item; text scores/defects/fixes are fine.
Money is excluded entirely (free/open/our-built only); tool bans are
lifted and tools are judged on merit. Research similar games and how they
solved the problem before inventing a solution. Space is deleted, rebuild
later; chat reporting meanwhile. Detailed answers when needed.
Reporting format (owner, 2026-12-31): formatted messages -- short
headings, bullets one idea each, bold result/score only, pictures on
separate lines, PASS/FAIL/NOT RUN clear. Use widget graphs/cards
where useful (scores, status, choices); emoji bar is the backup.

**World/env feel vision (owner, 2026-12-31):** Sunset Steps-like feel —
voxel/pixel diorama town, timber houses, clocktower/steps/water, warm
lamp pools, fog/fake tilt-shift, tiny sprites in a dense detailed
scene. Implemented in `studio/PROPS-ENV-PIPELINE.md` + env validator
style gate. Feel reference only: own implementation, no copied
assets/code/geometry/brand. Licence verified at pinned commit
`22120cf5`: content CC BY 4.0, original src/tools code MIT; retain
notices + credit if ever adapted (see research source check).

**Camera (owner, 2026-12-31): classic isometric** — orthographic,
~35° elevation, fixed yaw 45°, Fixed-Y billboard sprites. Owner said
"go with iso" after the in-engine compare; the high ~55° top-down
variant is **not** chosen (roofs/ground dominated, sprite squashed,
faces/doors/windows hid) unless the owner later specifies high.
Low HD-2D perspective is superseded as the judging/play camera.
Every layout/prop/character proof is framed at classic iso 35/45;
yaw does not rotate in Chapter 1 (8 drawn facings stay truthful).

Chapter 1 NOT READY · Slice Proof NOT PASSED · strictly-final art 0 ·
POCO/fresh-player NOT RUN. Candidate ≠ done.

## Roles and pipelines

- **Mue1** — boss/orchestrator, coding, pipelines, characters, QC gate,
  GitHub PR review/merge.
- **Mue2** — art/environment/props/level/UI skin, **no characters**.
- **Mue3** — research, independent QC, acquisition/playtest evidence.
- All agents use subagents, max parallel, disjoint ownership, maker never
  self-QC. Mue2/Mue3 restart only on owner/Mue1 assignment.
- Pipelines are tools agents use to do work: **8 active, no redundant
  pipelines** — Coding, Environment (incl. Props/Level), Character,
  Design, Audio, UI/UX, QC/Playtest, Tools/GitHub (reporting inside).
  Art Direction is a gate, not a production pipeline. Story/Writing
  (canon → beat sheet → dialogue/flags → playable beat, doc
  `studio/STORY-WRITING-PIPELINE.md`), Combat/Quest/Animation/VFX/
  Save/Performance are stages inside pipelines, not new pipelines. Icons
(owner 2026-12-31: stay consistent) are a UI/UX stage:
`studio/ICONS-PIPELINE.md`, skill `eclipsia-icons`, shared master
palette + consistency validator in `studio/tools/icons/`.

## PR workflow — option 2, no forks, no login sharing

Owner chose option 2 (2026-12-31): **Mue2/Mue3 need no GitHub account.**
They pull/read latest GitHub, record base SHA, and send patches/files/
reports to Mue1. Mue1 opens the PR labelled with its source
(`lane/mue1-…` branch, maker named in PR body), reviews, and merges.
No forks. No login/password/token sharing ever — attribution comes from
the PR source label/body, not a shared account. Draft PR first; labels
pipeline + mue + qc85; milestone Chapter 1 Slice Proof. Maker never
self-QC or reviews own work. Mue1 review checks local CI/tests,
exclusions (no candidate GLBs, Unity, raw store art, secrets/keystores,
`.github/workflows/**`, APK/release), QC scores in text, and honest
PASS/FAIL/NOT RUN. Merge sequentially, no force-push. Publish/spend/
delete need explicit owner approval for that action. GitHub Actions
NOT RUN until activated.

## Pipeline learning loop (owner, 2026-12-31)

Pipelines grow to fix mistakes and errors. Every FAIL or owner-caught
defect becomes, in the same PR where practical:
measured defect → root cause → fix step → validator/QC check →
pipeline doc/skill/tool update → agents re-read latest before next lane.
Record entries in `studio/PIPELINE-LEARNING-LOG.md`. These are current
decisions/lessons, not hard rules that block a better way; push back with
evidence and update the doc when a better way wins.

Roadmap: `studio/ROADMAP.md` generated from `studio/roadmap/roadmap.json` by `generate_roadmap.py` — playable parts per chapter, locked minutes only, tests/assets never count.
