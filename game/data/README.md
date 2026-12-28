# Eclipsia Godot — data/

Chapter 1 dialogue data, **candidate** text (Cycle 6 writer pack,
independent QC owed), text only, no voice acting. Every sequence/line/objective/bark/journal/reward item carries
`play_window: ch1` and retires at Chapter 1 close, enforced by
`SecondBowlQuest` (`scripts/quest_second_bowl.gd`): ch2+ starts/finishes
are refused, unlocked journal/codex persist readable, locked ones never
unlock late. Conditional progress/abandon bundles are `start_line`-only
(selectors in `SecondBowlQuest`); offer skip = defer; meal
(`ch1_briarford`) skip before first viewing = retry, flag not set;
delivery/cart/complete finishes apply once even if skipped
(`reward_granted` guard). Main integration: call
`SecondBowlQuest.on_dialogue_finished(state, id, skipped)` instead of
unconditionally marking `seen_dialogue`, gate starts with
`can_start_sequence()`.

| File | Contents |
|---|---|
| `dialogue_index.json` | Counts, speaking-ledger note, status |
| `dialogue_ch1_main.json` | 15 sequences / 123 lines: wake, first fight, found, sanctuary (Dawnbrand resonance), naming (one `[Accept the name]` choice), boss intro/outro, Briarford meal, close, 6 early-arrival sequences. IDs/triggers/speakers verbatim from `cycle6-writer/main/01-main-dialogue-text.md` |
| `dialogue_sq_west_second_bowl.json` | Side quest `sq_west_second_bowl`: 7 sequences / 44 spoken lines + 1 choice node (2 options) (offer with accept/defer choice, progress, Millow + ford deliveries in either order, cart push, complete, abandon/re-accept), 5 objectives, 8 barks, 9 journal lines, 3 reward strings, state schema, gates. Verbatim from `cycle6-writer/side/01-second-bowl-polished.md` |

Rules held in the data:

- **Speaking ledger 2/2, full.** Elyra, Nia, Maren Holt, Sister Alba,
  plus the two new unnamed quest-scene speakers (Millow Repairer, ford
  Trader). Zero ambient speakers; Repairer/Trader have no bark arc.
- **Later-chapter quarantine:** no Ch.2+ character speaks, appears or is
  named in any player-facing string here.
- Opens only after `flag_first_meal_done` + `flag_region_west_open`;
  reward is knowledge + world change only, granted once on the complete
  scene; deliveries work in either order; abandon/re-accept always allowed.

## Format

```json
{"id": "ch1_wake", "trigger": "game_start", "lines": [
  {"id": "ch1_wake_001", "speaker": "stage", "text": "...", "trigger": "game_start"},
  {"id": "..._choice", "type": "choice", "options": [
    {"id": "...", "speaker": "elyra", "text": "Accept the name", "next": "ch1_name_006"}]}
]}
```

A line's `next` defaults to the following line; `"__end__"` ends the
sequence (conditional progress/abandon lines are standalone: play them
with `DialogueBox.start_line(id)`). Choice options may carry `sets`
(e.g. Second Bowl accept → `{"quest_state": "active", "objective_index": 0}`)
for the integrator to apply on `choice_made` — dialogue UI never writes
flags itself.

Playback: `scripts/dialogue.gd` (`DialogueBox.start_sequence(id)` /
`start_line(id)`, advance/skip, `dialogue_finished(id, skipped)`).
Save shape for quest flags/state: `scripts/save_game.gd`.
