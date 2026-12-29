# 136 — Freshness & Single Source of Truth

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: freshness — which file is truth for what, stale checks, sync duty, handoff expiry. Locks/tool status = BOUNDARIES, state = CURRENT, decisions = LEDGER (map §2); this file owns none of their content. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = coordinator/integrator; unblock = `tools/stale_check.py` run + recorded each cycle (§3, §10).

## 1. Purpose — the one gap this file owns

Eclipsia is built by many parallel agents across many cycles. Every
agent that works from a remembered number, a chat summary, or a
header copied last cycle is working from a fork of the truth — and
forks do not announce themselves, they just quietly disagree. This
file owns the discipline that prevents that: **one named owner file
per fact (§2), a stale check every cycle (§3), re-reading before
work (§4), and a sync duty with a named owner (§5).** It decides no
lock, state, decision, or canon itself; it points at the owner and
says what to do when pointers disagree (§8).

Core rule: **if a fact matters, it lives in exactly one file, and
every other mention is a pointer to that file — never a copy of the
value.** A copied value is a stale value waiting for its first edit.
Second rule: **up-to-date means re-read/recomputed from disk in
this task, at a named data-as-of — never recalled.** Context,
compaction summaries, prior turns/reports, and memory are stale
by default (§4). Standing stale-check triggers (2026-12-28):
any text locking **12/floating idle crystals** (LEDGER D24: idle
0), **Sword/Scythe as scheduled/live** (D26: paused, Dual daggers
only), **ear units / chest or side core / 3-segment spine**
(D25 locked refs), a **hard RAM cap / 256 MiB max-safe gate**
(D27: guides only), or **borders / wall rings / story-flag load
gates** (D28: open soft gating), **Elyra final/integrated/
MC-ready or look-PASS** without CURRENT + Neonyne verdict
(cycle 20: candidate, look NOT RUN, final 0; cast integrated
cycle 19 ≠ Elyra integrated), **cycle-18 residency FAIL**
(duplicate 12.54 / static 731.23 — superseded cycle 20:
15/15 hard PASS, duplicate 1.29, static 947.98 WARN, G6 still
NOT PASS), or **30-minute live updates / STALE-over-45-minutes** (superseded:
live cadence is hourly, on the hour, pretty card, 132 §4; hourly
card STALE over 75 minutes) is stale wherever it appears —
fix it in the owner file or qualify it paused/historical in the
same change; never copy it into a brief, handoff, or summary.

## 2. Single-source-of-truth map

| Fact | Single source | Everyone else |
|---|---|---|
| Playbook locks PB-D1–PB-D15; tool status (installed/banned/allowed); playbook ownership | `workflows/BOUNDARIES.md` | Link/point; never restate a lock value or tool list |
| Current state (1 page, overwritten each cycle): headline, gate state, what is/isn't done | `studio/CURRENT.md` | Quote with date+cycle, or point; never keep a parallel summary |
| Status pointer + headline snapshot | `studio/STATUS.md` | Pointer only; CURRENT wins on conflict; no history appended here |
| Decisions (studio D<n> queue) + metrics per cycle | `studio/LEDGER.md` | Cite `LEDGER D<n>`; append-only, corrections are new rows |
| Roadmap / milestones / gate plan | `studio/03-ROADMAP-P0-P1.md` (+ `studio/GATE-MAP.md` for gate mapping) | Point; dates/ETA method owned by 125, not restated |
| Canon / creative direction | `story/gdd-canon.md`, `studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md` | Cite; state files report state, they never silently amend canon |
| Process authority / precedence | `studio/OPERATING-CONTRACT.md` (§1 order, §8 below) | Exact pointer; a variant wording is a defect |
| Playbook index + topic/role/tool counts | `workflows/README.md` (counts line) + BOUNDARIES ownership | Counts are derived from files on disk (§7), never from memory |
| History | `studio/CHANGELOG.md` (append-only) | Historical text stays labelled historical; never edited into "current" |
| Handoffs between agents/cycles | `studio/handoffs/` + its index | Freshness/expiry rules §6; a handoff is evidence, not truth |

Namespace reminder (BOUNDARIES): **PB-D<n>** = playbook locks;
bare **D<n>** = studio LEDGER queue. Citing one as the other is a
freshness defect, not a typo — it points at the wrong truth.

What is *not* a source of truth, ever: chat history, agent memory,
a subagent report, a digest, a screenshot, a file header copied from
another file, or this playbook. Those are pointers or evidence;
the owner file above is the fact.

## 3. Stale check — every cycle, before work and before digest

Run at cycle start (orient) and again before the digest/integrate
step, and record the output (or its PASS/WARN/FAIL summary) in the
cycle evidence:

```
python3 tools/stale_check.py            # exit nonzero only on FAIL
python3 tools/test_stale_check.py       # script's own tests, when changed
```

It checks (stdlib only, read-only): topic count in
`workflows/README.md` vs actual numbered `workflows/[0-9]*.md`
files; topic-count mentions in BOUNDARIES vs actual; mtime age of
CURRENT / STATUS / LEDGER / BOUNDARIES (age or skew = WARN,
missing = FAIL; `--max-age-hours`, default 48); `studio/handoffs/`
index vs handoff files (unindexed = WARN, indexed-but-missing =
FAIL). Handoff "indexed" is exact, not substring: an exact filename
token, backticked path, or link resolving to the file, inside the
index's Index section when it has one (prose mentions above it and
fenced-code examples do not count; a longer name containing the
filename does not count). Index links resolve exactly as written
relative to `studio/handoffs/` — no basename fallback, so
`sub/<name>.md` is dead even if `<name>.md` exists — and dead local
links (including reference-style and non-`.md` targets, and
backticked paths listed in the Index section whose file is gone)
FAIL even when no handoff files remain; external/anchor links are
ignored. Multiple index files, nested `.md` under `handoffs/`, and
an empty index WARN; dotfiles/non-`.md` files are not handoffs.

Reading the result honestly:

- **FAIL** = a named source contradicts disk reality (wrong count,
  missing state file, dead handoff link). Fix the source or record
  a BLOCKED with owner+unblock before building on it. Never edit
  the script to make a FAIL go away.
- **WARN** = probably stale (old mtime, historical count mention,
  unindexed handoff). WARN is a question, not noise: either sync,
  date/qualify the historical mention, or write one line saying why
  it is still true. A WARN carried silently across cycles is how
  FAILs are born.
- **PASS** = counts and ages agree *mechanically*. It proves
  nothing about whether the content is right — that is still the
  owners' and QC's job. Never report stale-check PASS as a gate PASS.

The script is a floor, not the whole check: it cannot see a wrong
lock value restated in prose, a superseded decision still quoted
as live, or a header date nobody updated (§9). The §9 checklist
covers what the script cannot.

## 4. Agents re-read before work — never chat, never memory

1. Before substantive work, re-read from disk: OPERATING-CONTRACT
   (at least §1), `studio/CURRENT.md`, the LEDGER rows/decisions
   your ticket touches, BOUNDARIES ownership + locks for your
   subject, and the owning playbook. "I read it last cycle" is
   exactly the failure this file exists to prevent — parallel
   lanes change truth between cycles.
2. Briefs and tickets cite owner files by path; a brief that
   restates a lock/count/decision value must also name its source
   and date, and the receiving agent verifies it against the
   source before acting. Unverifiable = treat as assumption (§8
   step 7), say so in the report.
3. Chat/memory may tell you *where to look*; they never settle
   *what is true*. If chat and disk disagree, disk owner file wins
   unless Neonyne's latest explicit direction supersedes it — and
   then the supersession gets recorded in the owner file the same
   cycle (§5), not left living only in chat.
4. Subagent reports are evidence with a date, not state. The
   integrator verifies load-bearing claims (counts, PASS/FAIL,
   file lists) against disk before writing them into CURRENT/
   LEDGER. Maker-reported ≠ verified; independent QC stays
   independent (PB-D14 for code; art verdicts are Neonyne's).
5. **No stale cached numbers.** Any count, metric, date, commit,
   status, or % used in work or cited in a report must be freshly
   read from its owner file or recomputed from disk/evidence in
   this task (§7) — never carried from context, a summary, an
   earlier cycle, or a previous agent's figure, however recent.
   If it cannot be re-derived now, label it quoted-with-source+
   date, NOT RECORDED, or NOT RUN; never present it as current.
6. **Re-read again before citing.** Parallel lanes move truth
   during a task: before a digest/report/integrate, re-check the
   owner files (and mtimes) behind every load-bearing claim; if
   one changed since orient, re-read it and update the claim or
   flag the conflict (§8). Orient-time truth is not report-time
   truth.
7. **Every brief names its data-as-of.** A brief/ticket is
   incomplete without, verbatim in substance:
   `Data-as-of: <YYYY-MM-DD HH:MM tz, cycle>; re-read: <owner
   paths>; HEAD/origin: <§7 result or NOT CHECKED>; counts/
   metrics: <recomputed by <method> | NOT RECORDED>.`
   The receiver still re-reads (§4.1) — the line tells them what
   to verify, not what to trust — and the report repeats it,
   updated if anything changed during the work. A brief with
   numbers but no data-as-of/files-re-read gets sent back or
   treated as assumption (§8 step 7).

## 5. Sync duty per cycle — CURRENT / STATUS / LEDGER / BOUNDARIES / roadmap / handoffs

Owner: **coordinator/integrator** (the lane that integrates the
cycle). Makers owe the integrator accurate inputs; only the
integrator writes the state files, so they cannot fork by lane.
No cycle is done until all six are synced to the same data-as-of
(same date/cycle/headline) or explicitly recorded as
unchanged-with-reason, then cross-checked against each other and
disk (§3, §7) — syncing one and leaving five stale is a fork:

| File | Per-cycle duty | Owner |
|---|---|---|
| `studio/CURRENT.md` | Overwrite to this cycle's truth: headline, gate state, landed/blocked/NOT RUN, dated + cycle-numbered. Delete superseded claims, don't layer on top. | Integrator |
| `studio/STATUS.md` | Refresh pointer headline to match CURRENT (same date/cycle). Pointer only — no new history, no second summary. | Integrator |
| `studio/LEDGER.md` | Append one metrics row for the cycle (blank = NOT RECORDED, never back-estimated); record new/changed D<n> decisions with date + decider. Never rewrite old rows. | Integrator |
| `workflows/BOUNDARIES.md` | Only when locks, tool status, or ownership actually changed: update the lock/tool row + counts, same change as README index/ROUTER/finder. No change = no touch (mtime age WARN then gets a "still true" line in evidence). | Coordinator |
| `studio/03-ROADMAP-P0-P1.md` (+ `studio/GATE-MAP.md`) | When milestone/gate state, scope, or sequence changed: update status/%/next gate to match CURRENT+LEDGER in the same change; recompute any %/count (§7), never nudge it. No change = unchanged-with-reason; a roadmap still showing last cycle's gate state is stale data, not a plan. | Integrator |
| `studio/handoffs/` + index | Index every new handoff (date/cycle, receiver, status); mark superseded/expired ones (§6) in the same change that supersedes them. No live handoff may contradict synced CURRENT/LEDGER. | Integrator |

Sync triggers outside the cycle rhythm — same change, not "later":
adding/merging/retiring a playbook (README counts+index, ROUTER/
finder, BOUNDARIES ownership, studio pointers); a Neonyne decision
that supersedes text (LEDGER row + every file that restated the old
value, or a dated conflict flag where reconciliation is owed); a
tool install/ban (BOUNDARIES tool status only — nowhere else).
"Sync owed" written in a file is a debt with an owner and a cycle
deadline, not a decoration; carry it in CURRENT until paid.

## 6. Handoff freshness and expiry

A handoff (`studio/handoffs/`, format owned by 129) is a dated
snapshot for a named receiver — it starts expiring immediately.

- Every handoff states: date+cycle written, author lane, receiver,
  the owner files it summarises (paths), and what would invalidate
  it (e.g. "void if LEDGER D<n> changes").
- **Expiry:** a handoff is stale after the next cycle sync, after
  any decision/lock change it touches, or after 48h — whichever
  comes first. Stale ≠ deleted: mark it superseded/expired in the
  index, keep the file as evidence, never silently edit its claims.
- Receivers verify load-bearing facts against the §2 owner files
  before acting (§4); a handoff never outranks CURRENT/LEDGER/
  BOUNDARIES/canon, however recent it feels.
- The index (`studio/handoffs/README.md` or `INDEX.md`) lists every
  handoff with date + status (live / superseded / expired). The
  stale check WARNs on unindexed files and FAILs on dead links
  (§3, exact-token/Index-section semantics); an empty handoffs dir
  with no index is PASS, not a gap to fill with ceremony.

## 7. Count, metric, date, and commit verification

- **Counts are counted, not remembered.** Topic/role/tool/route
  counts come from listing files/routes on disk at write time
  (`ls workflows/[0-9]*.md | wc -l` or the stale check), and the
  counts line carries its date: `Counts (YYYY-MM-DD, reconciled)`.
  A count without a date is assumed stale.
- **Metrics are recomputed, not carried forward.** Test pass/fail
  totals, asset/scene/script counts, sizes, coverage, gate and
  completion %: re-derive from the raw disk/evidence/log in this
  task, and cite numerator, denominator, method/command, and
  data-as-of. Never copy last cycle's LEDGER row, average two
  reports, or estimate a %; not re-derivable now = NOT RECORDED
  (blank in LEDGER), not a plausible number. A maker-reported
  metric the integrator has not re-derived is labelled as such.
- **Verify HEAD vs origin before citing either.** Before naming
  a commit, branch state, or "pushed/up to date/synced", check
  in this task: `git rev-parse --short HEAD`, current branch,
  `git status --porcelain` (dirty tree ⇒ HEAD ≠ working-tree
  truth — say so), the local origin ref
  (`git rev-parse --short origin/<branch>`), and ahead/behind
  (`git rev-list --left-right --count HEAD...origin/<branch>`).
  Cite a commit only after confirming it exists with its date/
  subject (`git log -1 --format='%h %ad %s' --date=short <ref>`).
  Local-first rule stands: do **not** routine-fetch to freshen
  origin — the origin ref is only as fresh as the last authorised
  fetch/milestone mirror, so state it as "origin ref as of last
  fetch, NOT CHECKED live" unless a fetch was authorised. Missing
  origin ref = unverified; never claim synced/pushed from memory.
- When a count changes, every place that mentions it changes in
  the same commit/change: README counts line, BOUNDARIES count
  mentions, index rows, ROUTER/finder. Historical counts stay only
  if explicitly dated/qualified as historical — the stale check
  WARNs on mixed mentions precisely to force that decision.
- **Dates are verified, not vibes:** check the actual system
  date/time+timezone at write time (never infer "today" from
  context); header dates, "updated" lines, data-as-of, and
  decision dates use that verified date; cycle numbers come from
  CURRENT/LEDGER, not from counting digests in chat. Cross-check
  header date vs file mtime vs cited commit date — disagreement
  is a stale flag, not a rounding error. Future-dated mtimes or
  headers = investigate (clock/checkout skew), never quietly trust.
- Numbers with owners (budgets, sizes, speeds, draw calls) are
  cited from their owner file, with the owner named. Two files
  stating the same number independently is a defect even when
  they currently agree (§9) — agreement is temporary, duplication
  is permanent until removed.

## 8. Conflict resolution — OPERATING-CONTRACT §1 precedence

When sources disagree, apply `studio/OPERATING-CONTRACT.md` §1,
highest first — do not invent a local tie-break:

1. System/developer safety and platform constraints.
2. Neonyne's latest explicit direction in the active conversation.
3. Confirmed canon and approved creative-direction records.
4. Current project truth: CURRENT, roadmap, gate evidence, LEDGER
   (reports state; cannot silently amend canon).
5. OPERATING-CONTRACT and root `AGENTS.md`.
6. Subject owner in BOUNDARIES, then its owning playbook/role guide.
7. Supporting process docs, historical reports, research, agent
   assumptions.

Procedure on finding a conflict: name both sources + dates, apply
the order, record the resolution (and any owed reconciliation) in
the losing/winning owner file the same cycle, and flag it in the
digest. A newer Neonyne decision supersedes older project text —
then update affected indexes/pointers in the same change and
preserve the historical evidence as historical. If confirmed user
decisions genuinely conflict with no clear recency/scope winner,
pause only that decision, continue unrelated work, and surface it
— never pick a winner silently, and never average two truths.

## 9. Failure modes (seen or waiting to happen)

- **Stale header:** playbook header locks/owner/gates copied at
  creation and never revisited; header claims a date, owner, or
  NOT RUN that reality has moved past. Fix: headers point at
  BOUNDARIES/owner files instead of restating values; re-date only
  when actually re-verified.
- **Duplicated numbers:** same count/budget/lock value restated in
  README + BOUNDARIES + CURRENT + a playbook; one gets edited,
  three go stale. Fix: one owner (§2), pointers elsewhere, stale
  check for the counts it can see.
- **Chat-as-truth:** a decision made in chat, never landed in
  LEDGER/owner file; next cycle's agents can't find it or find
  three versions. Fix: §4.3 + §5 same-cycle recording.
- **Layered CURRENT:** new cycle text appended over old claims
  instead of overwriting; file argues with itself. Fix: §5
  overwrite duty; history goes to CHANGELOG.
- **Zombie handoff:** expired handoff still treated as live brief.
  Fix: §6 expiry + index status.
- **Historical-as-live:** superseded lock/decision quoted without
  its supersession; bare D<n> cited for a PB-D lock. Fix: date +
  label historical, correct namespace, conflict flag where
  reconciliation is owed (cf. identity flag pattern in 126).
- **Silent WARN carry:** stale-check WARNs acknowledged in chat,
  fixed nowhere. Fix: §3 — sync, qualify, or justify in writing.
- **Count drift by parallel lanes:** two lanes each add a playbook,
  each updates counts for only its own. Fix: integrator recounts
  from disk at integrate time (§7), never sums lane claims.
- **Cached-number citation:** a count/metric/%/date/commit quoted
  from context, summary, or last cycle's report as if current.
  Fix: §4.5–4.7 — recompute/re-read, name data-as-of + files
  re-read, or label NOT RECORDED/quoted-with-date.
- **Phantom sync:** "pushed / up to date with origin" claimed
  without checking HEAD, dirty state, and the (possibly stale)
  local origin ref this task. Fix: §7 commit verification; state
  origin-ref freshness, never routine-fetch to paper over it.
- **Partial cycle sync:** CURRENT updated, roadmap/handoffs/
  STATUS left at last cycle's gate state. Fix: §5 six-file sync
  to one data-as-of, cross-checked before digest.

## 10. Checklist and gates

Per cycle (integrator unless noted):

- [ ] Stale check run at orient + pre-digest; output recorded;
      every FAIL fixed or BLOCKED with owner+unblock; every WARN
      synced, qualified, or justified in one line.
- [ ] Agents re-read latest owner files/data from disk before
      work and again before citing; no cached numbers — counts/
      metrics recomputed with method+denominator, or NOT
      RECORDED (§4.5–4.6, §7). (All lanes.)
- [ ] Every brief/report names data-as-of + files re-read +
      HEAD/origin result (§4.7); dates verified against system
      date/mtime/commit date; HEAD vs origin checked before any
      commit/pushed/synced claim, origin-ref freshness stated (§7).
- [ ] CURRENT overwritten, STATUS headline refreshed, LEDGER row
      + decisions appended, BOUNDARIES touched only on real
      lock/tool/ownership change, roadmap/gate-map and handoffs
      index synced or unchanged-with-reason — all six same
      data-as-of, cross-checked (§5).
- [ ] Counts recounted from disk and dated; README/BOUNDARIES/
      ROUTER/finder agree (§7).
- [ ] Handoffs indexed with live/superseded/expired status;
      expired ones marked, not edited (§6).
- [ ] Conflicts resolved by OPERATING-CONTRACT §1, recorded in
      owner files, flagged in digest (§8).
- [ ] No new duplicated value introduced: new facts got one owner
      and pointers (§2, §9).

Maker stale-check run 2026-12-28 (this lane): **7 PASS / 0 WARN /
0 FAIL** (134 topics, handoffs indexed) — evidence only, gate
below stays NOT RUN.

Gates: **NOT RUN** 2026-12-28 — this playbook's own adoption gate
(stale check wired into the cycle loop and recorded for one full
cycle; independent QC of `tools/stale_check.py`) has not run.
Owner: coordinator/integrator. Unblock: run §3 at next cycle
orient + pre-digest, record output in cycle evidence, independent
code QC (maker ≠ checker, PB-D14) reviews script+tests. Until
then, freshness claims are NOT RUN — a green script run by its
maker is evidence, not a gate PASS.
