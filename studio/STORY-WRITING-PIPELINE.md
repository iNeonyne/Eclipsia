# Story / Writing pipeline stage (2026-12-31)

Owner: include story writing. This is a **stage inside Game Design**
(pipeline 4 of 8), not a ninth pipeline — no redundant pipelines.
Mue1 owns writing/canon integration; Mue3 research + independent QC;
Mue2 receives only approved briefs for environment dressing (no canon
changes). Owner keeps story direction/canon verdicts.

## Flow (playable parts first)

```text
Canon extract (story/, TRUTH.md)
  → chapter beat sheet (playable minutes, roadmap part IDs)
  → scene/quest brief (goal, conflict, choice, reward, flags)
  → dialogue draft (portrait lines, banter, rumours/Ask, lore)
  → consistency + readability QC (independent, maker ≠ QC)
  → owner direction check (canon/identity changes only)
  → handoff: Character concept brief / Coding dialogue+flags /
    Environment dressing brief / Audio motif cue / UI journal text
  → in-game playable proof (walk the beat, choices set flags, save)
  → fresh-player comprehension check → locked minutes on roadmap
```

Progress counts only when the beat is playable and locked
(`studio/ROADMAP.md`); pages written / tests alone never count.

## Inputs / outputs per chapter

| Item | Rule |
|---|---|
| Beat sheet | One row per playable part: minutes, place, cast, verb taught/used, reward |
| Main quests | String-of-pearls; exactly 2 authored rewards in Chapter 1, no skill tree/grind |
| Side quests | 3–5 authored, each with story payoff; cap 5 (QA paths cost) |
| Dialogue | Portrait lines + choices → flags; banter for companion; Ask/rumours at hub |
| Lore | Stones/props/hearth talk; optional, never blocks the hook |
| Names/terms | One glossary; canon spelling wins; EN first, AR localisation parked decision |
| Flags | Named `ch<N>_<beat>_<state>`; every flag has setter, reader, save field |

## Writing rules

- Hook in first 5 minutes: playable verb + mystery, not exposition dump.
- Show through play: teach by doing, tell only what play cannot.
- Each scene: goal, obstacle, turn, exit hook. Cut scenes with no turn.
- Character voice sheets: want, wound, speech habit, never-says list.
  Elyra canon identity from `studio/TRUTH.md`; concept briefs feed
  `studio/STORY-CONCEPT-PIPELINE.md` (concept → QC 85+85 → owner gate
  → character build).
- Dialogue budget per beat recorded in brief; mobile readability:
  short lines, one idea per box, no wall-of-text tutorials.
- Choices must change a flag, line, reward, or route — fake choices cut.
- Research similar games before inventing structure (CrossCode banter,
  Octopath town quests, Sea of Stars side stories — see
  `studio/JRPG-ACTION-DESIGN.md` adopt/reject).

## QC gate (independent, text)

PASS requires all: canon consistency, beat playable as written,
flags complete (setter/reader/save), voice distinct per character,
hook timing, no fake choices, glossary terms, dialogue budget.
FAIL → measured defect → fix → learning-log entry
(`studio/PIPELINE-LEARNING-LOG.md`). Owner verdict final on canon.

## Handoffs

- Character: cast registry entry + concept brief (story → concept).
- Coding: dialogue files + flag list + quest state machine spec.
- Environment: place brief (who lives/works, dressing, signs, lore props).
- Audio/UI: motif cue per beat; journal/quest text, rumour list.
- QC/Playtest: walkthrough script + comprehension questions.

Chapter 1 NOT READY · Slice Proof NOT PASSED · final art 0 ·
POCO/fresh-player NOT RUN. Candidate writing ≠ locked minutes.
