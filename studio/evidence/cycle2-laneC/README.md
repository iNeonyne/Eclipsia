# Lane C cycle 2 — story runner guards, corruption retry, flag readers

Candidate data integrated into the runner; **not canon-final, user
story verdict owed, independent QC owed (maker ≠ QC)**. No canon text
changed (cycle1 31 lines verbatim), no publish/push/spend/delete.

## What changed (ownership: story/quest/dialogue data+runner + this folder)

Data:
- `game/data/dialogue_ch1_branches.json` (new, sequences-only):
  resonance gate, Banner Shrine, graves, corruption pocket, branch
  readers. Fixes vs cycle1 candidate: readers bundle declares
  `conditional:true`; exclusive choice options clear the sibling flag
  (gate method, banner, graves, corruption engaged/marked).
- `game/data/dialogue_index.json`: branches file added, branch counts.
- `game/data/dialogue/triggers_ch1.json`: 5 new rules with
  `kind` (main/branch/conditional), `choice_sets`,
  `choice_required_flags_any`, `flag_readers`, `objective`,
  `resolution_sets` (corruption); boss_intro gains gate-method
  `flag_readers` + `pending_gate_enforcement` note.

Runner (guards now data-driven, fail-closed):
- `SecondBowlQuest.story_sequences()` = MAIN + rules kind main/branch;
  `conditional_sequences()` = legacy + rules conditional:true;
  `declared_choice_flags()` from rules. New sequences wire by data
  alone; no rule = refused.
- `apply_choice_sets`: boolean `flag_*` sets allowed only when
  declared in a rule's `choice_sets`; all validated before applying,
  quest transition before flag writes (atomic, no half-landing).
- Choice beats: finish without the choice landing (skip past choice)
  returns `choice_not_landed_retry`, never marks seen; seen-without-
  choice legacy saves re-offer. Finish gate no longer refuses a beat
  for its own just-landed choice flags (simulation caught this).
- `DialogueBox.is_conditional_sequence()` data-driven
  (conditional:true or >1 start_lines); `validate_data()` adds choice
  sets grammar, fake-choice lint, conditional/start_lines checks.
- `DialogueTriggerRegistry`: index-driven file loading, story-kind
  gating in `can_fire`, validate() writer/reader matrix includes
  choice/resolution writers + named flag readers, declared-vs-authored
  choice_sets cross-check, objective contract, conditional consistency.
- Tests: count updates 22→27 sequences / 3 index files / side 7→12,
  walk test conditional check data-driven, quest01 matrix mirror.

## Conflict / risk fixes

- **Shrine/graves staging conflict**: Nia/Maren speak in both, but
  cycle1 required only wake — solo pre-found play would teleport
  companions Elyra hasn't met. Both now require `flag_ch1_found_done`.
  Exclusive-pair both-set corrupt saves read one deterministic side.
- **Corruption retry-lock**: only `flag_corruption_pocket_cleansed`
  forbids; `repeat: repeat_until_resolved` (seen never blocks);
  mark/cleanse clear each other; `corruption_pocket_state()` +
  `resolve_corruption_pocket(state, cleansed)` — loss clears engaged
  only, pocket retryable, no timer/penalty; stray resolution refused.
  Single authored Ch1 pocket; per-pocket ids owed before adding more.
- **Flag readers** (code, not just wiring): `branch_reader_lines(state,
  context)` ordered graves(Alba)/banner(Maren)/gate(Nia) for meal,
  banner/gate also road; `boss_entry_variant()` alerted/quiet/
  gate_not_opened; corruption state API. Every new flag has a named
  reader in its trigger rule; validator enforces the matrix.
- **Gate enforcement honesty**: boss_intro does NOT yet hard-require
  `flag_resonance_gate_open` — no world trigger fires the gate
  dialogue in the current build, so requiring it would soft-lock the
  Remnant/meal chain. Declared in both rules; flip is a one-line data
  change after the world lane wires `resonance_gate_interact`.

## Proof (maker self-checks)

- `validate_story.py` → PASS (27 seqs/rules, writers 28, readers 26;
  spine order, staging, corruption rules, exclusive clears, forbidden
  terms, purple-scarf/no-spine-cores/A-114 branch-text scan).
- `simulate_playthrough.gd` headless → **120 checks, 0 fails**: two
  full crater→sanctuary/Dawnbrand→gate→Remnant→meal→close runs
  (resonate/raise/tend and crank/leave/witness), corruption
  mark→cleanse→lose→retry→win, gate/meal skip retry, readers ordered,
  negatives (pre-naming gate, pre-found shrine/graves, pre-Dawnbrand
  corruption, unknown sequence/flag, atomic refusal, conditional
  bundle whole-play refusal, both-set corrupt save).
- Full autotest: 746 tests, 46,146 passing asserts, 55 failing —
  remaining failures are world/cast/integrator tests referencing
  deleted greybox/briarford scene files (parallel-lane tree state);
  **zero dialogue/story/quest failures**. Not a clean suite: FAIL
  overall, unrelated to this lane, integrator to confirm baseline.
- gdlint on changed files: pre-existing style classes only
  (definition order / max-returns); quest file now >1000 lines.

## NOT RUN / owed

- Independent QC, fresh-player playtest, device/FPS/touch, listening.
- World/integrator wiring: gate/shrine/graves/corruption interact
  triggers + staging, banner/graves/pocket world state swaps, boss
  alerted/quiet staging, reader-line playback at meal/road, pocket
  fight start + `resolve_corruption_pocket` call on outcome, objective
  text for gate/branches in HUD (`main_3d.gd` not in this lane).
- User story verdict on gate/shrine/graves/corruption beats.
- Gate 1A unchanged by this lane (still 0/18 per studio truth).

Note: during the run, most Lane C files were staged by a concurrent
process; `quest_second_bowl.gd` and `test_dialogue_walk_ch1.gd` have
further unstaged edits after that staging (const move, conditional
test fix) — integrator should re-stage before committing.
