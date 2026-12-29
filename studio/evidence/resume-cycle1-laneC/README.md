# Lane C — Chapter 1 story/quest candidate (resume cycle 1)

**Candidate only: not canon, not integrated, not done. User verdict owed,
independent QC owed.** Nothing outside this folder was edited; no
publish/push/spend/delete.

## Files

- `BEAT-SHEET.md` — spine, branches, cast, fake-choice check, consistency
  scan, content-audit vs Gate 1A, PASS/FAIL/NOT RUN.
- `dialogue_ch1_branches.candidate.json` — 5 new runner-format sequences
  (resonance gate, Banner Shrine, graves, corruption pocket, flag readers),
  31 lines, existing speakers only.
- `chapter1_story_wiring.candidate.json` — quest/beat/flag/objective wiring
  for the whole chapter (existing + new), choice effects + readers,
  integrator changes required.
- `validate_candidate.py` + `validate.log` — structural maker self-check
  (PASS; not independent QC).

## How it wires into the Blazium dialogue runner (as tasked)

Existing contract, verified in code (not assumed):

- `game/scripts/dialogue.gd` (`DialogueBox`): index-driven loader —
  `game/data/dialogue_index.json` `files[]` lists dialogue docs (paths
  relative to `res://data/`); adding a file there wires it with no loader
  code edit. Sequence = `{id, trigger, lines[]}`; line =
  `{id, speaker, text, next?}` (`__end__` ends); choice line =
  `{id, type:"choice", options:[{id, speaker, text, next, sets}]}`.
  The box only displays; it emits `dialogue_finished(sequence_id, skipped)`
  and `choice_made(choice_id, option_id, sets)`. **Flags/quest state stay
  with the integrator** (`main_3d.gd` → `SecondBowlQuest.on_dialogue_finished`
  / `apply_choice_sets`, then persist).
- Trigger gating: `game/data/dialogue/triggers_ch1.json`
  (requires/forbids/sets_on_finish per sequence), enforced by
  `SecondBowlQuest.can_start_main_sequence()`; early-arrival variants never
  set main-chain flags; conditional bundles are `start_line(id)` only.
- Validation: `DialogueBox.validate_data()` — speaker ledger 2/2
  (elyra/nia/maren/alba/repairer/trader/stage), unique ids, choice targets,
  reachability, forbidden Ch1 terms. Candidate passes the same checks
  offline (`validate_candidate.py`).

### Integrator steps to land this candidate (NOT done here — outside claim)

1. Copy `dialogue_ch1_branches.candidate.json` → `game/data/` (drop
   `.candidate`), add filename to `dialogue_index.json` `files[]`.
   **Keep it sequences-only:** `quest_id`/`barks`/`objectives` keys would
   overwrite `DialogueBox._side` (Second Bowl extras).
2. Add trigger rules for the 4 new scene sequences to
   `data/dialogue/triggers_ch1.json` (requires/forbids in wiring JSON) and
   their ids to `SecondBowlQuest.MAIN_SEQUENCES` — today unknown ids are
   refused (`not_main_sequence`), by design.
3. Extend `apply_choice_sets`: today only `quest_state`/`objective_index`
   pass; candidate `flag_*` boolean sets return `unknown_choice_set`.
   Proposed: allow boolean `flag_*` keys declared in the wiring JSON,
   applied once on the choice transition (revisit-safe), then persist.
4. Add `ch1_branch_readers` to both `CONDITIONAL_SEQUENCES` guards;
   integrator selects one reader line by flag via `start_line(id)` at
   meal/close/boss staging — never play the bundle whole.
5. World state swaps + boss alerted/quiet staging + pocket states;
   seeded test saves per beat; then independent QC + fresh-player run.

### Engine-direction flag

Repo truth 2026-12-29 (`AGENTS.md`, `studio/GATE-MAP.md`) supersedes
Blazium-first with Unity + style direction (Yarn Spinner in stack). This
candidate is engine-neutral JSON (ids, flags, sets, readers) so it ports:
sequences → Yarn nodes, `sets` → `<<set>>`, readers → conditional lines,
line ids kept for localisation. Which engine consumes it is a
user/integrator decision — flagged in BEAT-SHEET consistency scan #1.

## Verdict block

- Maker structural check: **PASS** (`validate.log`).
- Independent QC: **NOT RUN**. Integration: **NOT RUN**.
- Playtest/device/listening: **NOT RUN**. Gate 1A stays **0/18**.
- Story/canon verdict on new beats: **owed by user**.
