# DOCS cycle4 — workflows/studio validate (2026-12-28)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Scope: `workflows/` + `studio/` docs only.
No game code/art/canon touched. Gate 1A 0/2, Chapter 1 NOT READY —
nothing below upgrades a gate.

## PASS
- Counts: 120 topic Playbooks 01–120, no gaps/dupes; 18 roles
  (+README); 31 tool files (+README); 120 finder routes
  (`find_playbook.py --list` = 120 lines, exit 0).
- Every route primary/also/role file exists (0 bad refs); every topic
  is primary in ≥1 route; ROUTER.md has all 120 route rows, none
  missing vs ROUTES.
- Markdown relative links across workflows/ + studio/ (recursive):
  0 broken.
- Index completeness: all 120 topics in workflows/README, all roles
  in roles/README, all tool files in tools/README; BOUNDARIES
  ownership table has an owner row for every topic 01–120.
- No stale 119/118/117/104 topic/route counts in current docs
  (CHANGELOG history excluded, labelled as history).
- Tool banners agree with BOUNDARIES rule 7: LibreSprite/Laigter
  REVIVED; Tiled/pixfix/spright/spritefusion-normals/SpriteTerrain
  DELETED; pngquant deleted/oxipng kept; PixelLight zip deleted.
- Finder smoke (top route): save/corrupt→104, quest flags→114,
  NPC staging→47, environment fit→04, sprite cleanup→120,
  house model→03, boss telegraphs→18.

## Fixed
- Finder scorer: 90 keywords contain non-alphanumerics (81 hyphenated,
  e.g. `eight-direction-sheet`, `damage-state`, `anti-clone`) and
  could never match, because the query normaliser turns hyphens into
  spaces but keywords were compared raw. `eight-direction-sheet
  anti-clone` misrouted to 30 (art direction). Fix in
  `find_playbook.py score()`: normalise keywords the same way, match
  as phrases. After: that query → 02/31 character route; smoke set
  above unchanged. ROUTER.md unchanged (labels/files unchanged).
- Studio README file table omitted the current-state machinery:
  added CURRENT.md (read first), CHANGELOG.md, GATE-MAP.md,
  LEDGER.md; STATUS.md relabelled as pointer (was "honest current
  state", stale since the lane-5 split).

## Cycle4 maker reports on disk (recorded, not re-QC'd here)
- `quest01.md` lint PASS + 2 budget FAILs reported; `quest02.md`
  budget/seen-backfill fixes, full suite NOT claimed PASS
  (356 tests, 15 failing asserts in parallel integrator tests).
- `save01.md` slots/recovery subset PASS 74/631; `save02.md` main
  death hook subset PASS 62/464. Full suite + device NOT RUN.
- `npc01/npc01.md` 8 candidate staging bodies, lean capture only,
  full-town capture timed out; candidate, not final art.
- All: independent code QC owed (maker ≠ QC), device/touch/
  playtest/listening/Neonyne verdict NOT RUN.

## NOT RUN / owed
- Independent QC of the finder fix + cycle4 code lanes; frozen-tree
  full Autowork; device/APK/playtest/listening/Neonyne verdicts.
- Thin Playbooks 80–120 remain short owner records with NOT RUN
  gates (labelled, per BOUNDARIES thin-file rule) — expansion is
  Scout backlog, not a validation failure.
