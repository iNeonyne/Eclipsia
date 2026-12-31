---
name: space-reporting
description: Eclipsia Space (slug eclipsia-roadmap) hub operations - guarded hourly refresh, Needs-you readiness gate, reporting contract, ping rules, mobile-calm constraints, recovery. Use when updating the Space, popping a Needs-you, or reporting lane results. Free/open/our-built only; money excluded.
---
# Space Reporting (Eclipsia)

Hub: Space slug `eclipsia-roadmap` — board, roadmap, Needs-you pics,
gallery, ideas inbox, tokens per agent, log. Chat is quiet: no 3-hour
report (cancelled), no art/token spam in chat, ping owner only when a
ready Needs-you pops or a blocker needs them. Art verdicts and token
usage (estimate labelled) live in the Space only.
Tool: `~/workspace/tools/space-reporting/space_guard.py` (stdlib only).
Spec: `~/workspace/your_files/rebuild-space-guard/README.md`;
research: `~/workspace/your_files/studio-pipelines/research-qc-space.md` §2.
Money excluded entirely — free/open/our-built only; paid anything is
parked-excluded, never a recommendation, unless owner reopens spend.

## Owners
- Mue1: Space upkeep, hourly refresh, Needs-you readiness gate, accuracy.
- Mue2/Mue3: supply lane reports in contract format; never edit owner
  verdict/idea fields; route Space writes through the coordinator.
- Owner: verdicts, ideas (suggestions only, studio triages
  adopt/park/reject with reason), direction locks.
- Subagents cannot edit the Space artifact: deliver validated payload +
  exact parent update, flag the Space edit NOT RUN.

## Revision-conflict guard (hard rule, not discipline)
- Board `revision` int counter, bumped on every mutation; keep ≥5
  history snapshots; audit log append-only including refusals.
- Refresh/snapshot writes carry `expectedRevision` = revision read.
  Missing/mismatched → refused, re-read, never write, never force.
- Owner answer/verdict/idea writes always win: refresh never overwrites
  a non-empty owner field and never drops an answered row, even on a
  revision match.
- Verify after any builder pass: stale-revision refresh refused, owner
  answer intact, audit records refusal; backup export restores cleanly.

## Hourly refresh procedure
1. Read Space immediately before writing; note revision R.
2. Build payload from lane reports; never write owner answer/idea fields.
3. Validate: `python3 ~/workspace/tools/space-reporting/space_guard.py check payload.json` must PASS.
4. Write with `expectedRevision=R`. On conflict: re-read, rebuild, retry
   once; log the refusal.
5. One Log line per refresh: what changed, gate state, NOT RUN list.
6. Ping chat only for a newly ready Needs-you or a blocker.

## Needs-you readiness gate (ready pics only)
No pic = not ready to judge = do not pop, do not ping. Before `ready`:
pics at native 1280×720 (640×360 only `comparison_only`), model+engine
pics for characters, clip+contact sheet+frame-diff if moving, ≥2
options each label+consequence, maker named, QC visual + style scored
separately by a reviewer who is not the maker, defects list present
(`[]` explicit), verdict field present and empty (studio never
pre-fills owner verdict), `lock_type` a genuine lock (look/style/
direction/concept/layout/publish/spend/delete/device/gate — routine
work never pops), no placeholder text, `claim:"lock"` only at QC
≥85 visual AND ≥85 style, never `claim:"done"` pre-verdict
(candidate ≠ done). Check: `space_guard.py needs-you item.json`.

## Reporting contract
Headline PASS/FAIL/NOT RUN + gate state first; candidate never reported
as done; activity (cycles/skills/candidates) never reported as progress
— gate movement, playable slice, device proof are progress. Evidence
linked at judging size; NOT RUN named explicitly (POCO, playtest, CI,
verdict owed); maker named, known defects up front; token estimates
labelled per agent; 10M-tokens-left hard rule (stop + upload) tracked.
Gate honesty: Slice Proof reads PASSED only when POCO device proof +
fresh-player playtest + owner verdict all PASS — the checker rejects
any other combination.

## Mobile calm
No auto-refresh/timed reload while owner views or answers; scroll and
focus preserved across updates; answering never loses text or jumps;
pics inline without horizontal scroll; tap targets ≥44px; text ≥14px;
gate state + NOT RUN + running lanes + next update visible without
opening every tab. Pre-check `space_guard.py mobile space.html`
(heuristics); owner phone confirmation is the real PASS and is NOT RUN
until the owner does it — agents never self-certify feel.

## Recovery
History snapshot-before-change + restore is the safety net, the
revision guard is prevention — both stay. On a bad refresh: restore
last good snapshot, audit what was lost, re-apply owner writes from
audit/backup, report honestly in Log. Never silently rewrite history.
