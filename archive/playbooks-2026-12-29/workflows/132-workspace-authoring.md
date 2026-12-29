# 132 — Workspace Authoring (roadmap cards, hourly on-the-hour pretty-card updates, reports)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: workspace authoring standard — roadmap Space cards, hourly on-the-hour pretty-card updates, progress reports, wording, stamps, refresh safety. Roadmap/milestones = 10, token economy = 74, estimation/ETA = 125, handoffs/knowledge = 129. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence (§11).

A card is a window, not the work. This file owns how progress is shown
to Neonyne in the workspace: roadmap cards, hourly on-the-hour
pretty-card updates, and
written reports. It owns no milestone (10), estimate method (125),
token rule (74), or handoff format (129); it only requires that what
those owners decide is displayed completely, plainly, age visible.

## 1. Rules for every card and report

1. **Date stamp, always.** Every card and report carries
   `Updated: YYYY-MM-DD HH:MM TZ` and `Data as of: YYYY-MM-DD
   HH:MM TZ` at the top, before any progress claim. No stamp, no
   publish. Screenshots, exports, and copies keep their stamp.
2. **Stale-data warning.** If data is older than the interval it
   claims (hourly card: over 75 minutes old; roadmap card: older
   than the last roadmap change in 10's source), the first line
   reads `STALE — last updated <stamp>; do not treat as current.`
   Stale numbers are never presented as live, nor quietly
   refreshed (§6) to hide the gap.
3. **Plain language.** Short sentences: what changed, what it
   means, what happens next. No jargon without a plain gloss, no
   lane codes without the work named, no percentage without its
   denominator.
4. **No emojis in updates.** Cards, hourly updates, and reports
   use words and plain status labels only. Status is carried by
   PASS / FAIL / NOT RUN (§8), never by a symbol or colour alone.
5. **Honest verdicts.** PASS, FAIL, NOT RUN mean exactly §8.
   Unchecked work is NOT RUN, not "mostly done" or a blank.
6. **Assets only when 100% done** (§9) — never candidate,
   placeholder, or in-progress work shown as finished.

## 2. Where truth lives

- Repo files are the truth: roadmap/milestones in 10's sources,
  estimates by 125's method, token figures under 74, handoffs
  under 129. A card displays that truth; it is never a second,
  competing copy of it.
- If card and source disagree, the source wins, the card is
  marked STALE (§1.2), and the card is corrected from the source
  — never the other way round.
- Every card names its source (file path or ticket/gate id) so
  any number can be checked in one step. No source, no number.

## 3. Roadmap Space: editable cards

The roadmap lives as editable cards in the workspace Space, one
card per milestone or gate from 10 — not one card per task.
Fields, in this order:

| Field | Content |
|---|---|
| Title | Milestone/gate name exactly as in 10 |
| Updated / Data as of | Stamps (§1.1), plus STALE line if due (§1.2) |
| State | What is true of the game at this milestone, in plain words (10's state + evidence + decision) |
| Status | PASS / FAIL / NOT RUN (§8), one verdict per gate |
| Evidence | Pointer to build, capture, test report, or verdict packet proving the status |
| Progress | Counted units done / counted units total (§5.1) |
| ETA | Range + confidence + basis from 125 (§5.5), or NOT RUN |
| Next step | The single next action and its owner |
| Source | Repo path this card mirrors (§2) |

Editing rules:

- Cards are editable so wording can be fixed fast, but a card
  edit is a display fix only. Changing a milestone, gate,
  verdict, or ETA means changing the source first (10 / 125),
  then updating the card to match.
- Never edit a card to look better than its evidence. Missing
  evidence means NOT RUN.
- Card order equals roadmap order in 10; do not reorder, merge,
  or split cards without the same change in 10.
- Finished milestones stay visible with PASS stamp and date.

## 4. Update cadence + hourly update card

**Live updates hourly, on the hour, as a pretty card while
loops run** (Neonyne, latest cadence instruction 2026-12-28 —
supersedes the earlier same-day 30-minute cadence; do not revive
it), roadmap updated every cycle. An hourly card over 75 minutes
old is STALE (§1.2). BOUNDARIES/README/ROUTER wording says the
same hourly cadence; this file owns the card format.

One hourly pretty card per reporting hour, posted on the hour
while work runs. It replaces
the previous hour as "current"; old cards are kept, stamped, and
never edited after their hour closes. Fields, in this order:

| Field | Content |
|---|---|
| Updated / Data as of | Stamps (§1.1); STALE line if over 75 minutes old |
| Headline | One plain sentence: the biggest change this hour |
| Progress | Counted units done / total, and change since last hour (§5.1) |
| Lanes | One line per active lane (§5.2) |
| Cycles | Cycles completed this hour and in total (§5.3) |
| Tokens | Used this hour, used in total, remaining (§5.4) |
| ETA | Range + confidence + basis, or NOT RUN (§5.5) |
| Gates | Each gate touched: PASS / FAIL / NOT RUN + evidence pointer |
| Blockers | What is stopped, why, who can unblock; "none" if none |
| Next hour | What will be attempted next, by lane |

- Nothing changed? The card still posts and says so. Silence is
  not an update; a missing hour is marked a gap, not backfilled.
- Numbers are copied from sources at stamp time (§2), never
  carried forward unchecked from the previous card.

## 5. Field definitions

### 5.1 Progress
Counted units only (125 §3): `done / total`, unit named (scenes,
sprites, tickets, gates). A bare percentage is a defect. "Done"
means accepted — integrated, independently checked for code,
Neonyne's look verdict for art — not started or maker-claimed.
MC wording: Elyra is "candidate, look NOT RUN, not integrated,
final art 0" until CURRENT says otherwise (cycle 20); never
"MC-ready/final" from validator PASS, and cast integration
must not be worded as Elyra integration.

### 5.2 Lanes
One line per lane: letter, work in plain words, status (running
/ waiting / stopped), latest verdict or output pointer. A lane
with no output this hour says so; it is not omitted.

### 5.3 Cycles
A cycle is one full loop of work plus its check (studio cycle,
review/fix pass), counted when it finishes, not when it starts.
Report cycles this hour and in total, and name the loop.

### 5.4 Tokens
Tokens used this hour, in total, and remaining, read at stamp
time. The 10M-token reserve is 74's rule: as remaining nears it,
the card says so in the headline, not a footnote. Never estimate
token figures from elapsed time.

### 5.5 ETA
Per 125: a range, a confidence level, and its basis (counted
units, measured velocity), or NOT RUN without that evidence. A
single date appears only as a Neonyne commitment, with the
forecast range beside it. A moved ETA says why, in one sentence.

## 6. Manual refresh overwrites — warning

Manually refreshing a card (re-generating it from source, or
re-posting an hourly card) **overwrites the card as displayed,
including hand edits made directly on it.** No merge, no assumed
undo.

- Before refreshing, check for hand edits. Keepers move into the
  source first (§2), or are copied out and re-applied on purpose.
- Never refresh only to remove a STALE warning (§1.2). Refresh
  because new source data exists; the new stamp reflects when
  that data was true, not when the button was pressed.
- After refreshing, re-read the card against its source before
  calling it current. Wrong-but-fresh is worse than honest-stale.
- The next hourly card notes any manual refresh and what it
  overwrote, if anything.

## 7. Report structure

Written reports (cycle, gate, digest) use this order; empty
sections say "none" or NOT RUN instead of disappearing:

1. Title, Updated / Data as of stamps, STALE line if due.
2. Headline: what changed and what it means, plain language.
3. Progress, lanes, cycles, tokens, ETA — §5 definitions, so
   card and report never disagree.
4. Gates: PASS / FAIL / NOT RUN each, with evidence pointer.
5. Assets: only 100%-done assets (§9), or "none finished".
6. Blockers and decisions needed from Neonyne, each with owner.
7. Next steps by lane, with next update time.

Reports point at handoffs (129) for detail instead of copying
them, and stay lean under 74.

## 8. PASS / FAIL / NOT RUN

- **PASS** — check ran on the stated build/version and met its
  bar. Evidence pointer required.
- **FAIL** — check ran and missed its bar; report says what
  failed, in plain words, and what happens next.
- **NOT RUN** — check has not run, could not run, or evidence
  does not exist yet. Default for device, playtest, and
  listening verdicts until actually run, and for §11 gates.

No softer fourth verdict. "Blocked" is a blocker note (§4), not
a verdict: the gate stays FAIL or NOT RUN with blocker named.
Makers never mark their own code PASS; independent QC does. Art
has no independent QC gate: maker checks plus Neonyne's look
verdict decide, and the card says which has actually happened.

## 9. Assets: only when 100% done

- An asset appears in a card, report, or final-assets space only
  at 100% done: finished, checked, and for art carrying
  Neonyne's look verdict on that exact version.
- Candidates, placeholders, work in progress, and replaced sets
  are never listed as assets; at most they are lane work (§5.2),
  clearly labelled not final.
- Each listed asset names what it is, where it lives, and the
  date it reached 100%. A later change removes it from the
  finished list until the new version is again 100% and
  re-verdicted.
- Listing is not approval to push or publish; that is separate
  and explicit.

## 10. Cross-references

- `10-roadmap-studio-process.md` — roadmap, milestones, gates,
  cut order; source of every roadmap card (§3).
- `74-token-economy-lean-briefs.md` — token economy, lean
  reports, 10M-token reserve (§5.4).
- `125-chapter-estimation-eta.md` — unit counting, velocity,
  ETA ranges and confidence (§5.1, §5.5).
- `129-studio-knowledge-handoffs-portable-skills.md` — handoff
  files and knowledge index; reports point there (§7).

## 11. Gates for this standard — NOT RUN

| Gate | Check | Status |
|---|---|---|
| WA1 | Roadmap card built to §3, checked field by field against its 10 source | NOT RUN |
| WA2 | Hourly card posted to §4, all §5 fields sourced, re-read after manual refresh (§6) | NOT RUN |
| WA3 | Report written to §7: plain, emoji-free, stamped, honest §8 verdicts | NOT RUN |
| WA4 | Deliberately stale card carries §1.2 warning; not-final asset absent per §9 | NOT RUN |

Until WA1–WA4 run with evidence, this is a standard to follow, not a
proven one. Unblock: run each gate on a real card/report and record
the evidence pointer beside its verdict.
