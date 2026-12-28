# Eclipsia Cycle 6 — Side quest + NPC dialogue writer pack (Chapter 1)

**Status: candidate text only. Not integrated, not final.**
Independent continuity QC, ink/string-table patch, dialogue validator,
early-arrival matrix, recompile and phone-box are all NOT RUN and owed
to the integrator / a separate checker. Maker ≠ checker
(`game_making_workflow`); this pack does not self-promote.

Skills used: `eclipsia_game_dev` (canon, §24.10 speaking cast, scope
caps) + `game_making_workflow` (story team: canon check → writer →
continuity → integrator → playtest). Text only, no voice acting.
Chapter 1 dialogue is authorised; no later-chapter dialogue is drafted
here.

## Sources (canon wins on conflict)

- `~/workspace/ruinlight-design/gdd-canon.md` §31 (Second Bowl opens
  Ch.1, speaking ledger 2/2, `play_window: ch1` ageing, journal
  knowledge rule), §32 (shard-assembled weapons identity law),
  §30 (open world), §26/§27 (white shards, Dual Blades Ch.1).
- Cycle 4 writer pack (`cycle4-writer/03-side-quest-second-bowl.md`
  base text, `01` lore gates, `04` Tomas quarantine).
- Cycle 5 writer pack (`cycle5-writer/02-ch1-polish-deltas.md` — its
  two Second Bowl deltas are applied in this pack, not re-proposed).

## Contents

1. `01-second-bowl-polished.md` — the one Ch.1 side quest, full
   polished dialogue / barks / journal, with the Cycle 6 delta table.
2. `02-gates-rewards-checks.md` — quest gates, order/early-arrival/
   abandon/late-ageing matrix, reward rules, continuity checks.
3. `validate_cycle6_side.py` — scripted checks over this pack.

## Scope rulings held (no canon change proposed)

- **One Ch.1 side quest only:** `sq_west_second_bowl`, opening after
  `flag_first_meal_done` + `flag_region_west_open` (§31.1, ≤1 newly
  unlocked/chapter cap). No second Ch.1 side quest is added or implied.
- **Tomas excluded from Ch.1:** Tomas Reed does not speak, appear, or
  get named in any player-facing Ch.1 string in this pack.
  `sq_west_names_tomas_sold` stays Ch.2+ paper, quarantined until C2
  dialogue authorisation. Captain Vey likewise silent in Ch.1.
- **Speaking ledger 2/2, full (§31.2):** Elyra, Nia, Maren, Sister
  Alba (§24.10 cast) + Millow Repairer (new #1) + ford Trader
  (new #2), unnamed, quest-scene only, no repeat-bark arc, no
  separate art batch, zero ambient speakers. This pack adds no
  speaker; Nia/Maren do not speak in this quest.
- **Play-window ageing (§31.3):** every dialogue, bark, journal and
  reward string here carries `play_window: ch1` and retires at
  Chapter 1 close — on late completion and late revisit alike.
  Quest state, shared table and cart persist; completing an
  incomplete Second Bowl in Ch.2+ waits for that chapter's
  authorised aged pass (not drafted here).
- **Journal knowledge rule (§31.4):** journal/codex text records only
  what Elyra has witnessed by its write/unlock moment. The §31
  completion line is carried verbatim.
- **Shard weapons (§32):** no string describes Elyra holding,
  gripping, sheathing or owning a solid weapon. Ch.1 form is Dual
  Blades only — two arrangements of separated white shards floating
  at her hands. While she carries the pot her hands are on the pot;
  the shards orbit her (staging note in 01 §1, for combat/integrator
  confirmation — no gameplay number is changed by this text pack).
- **Reward:** knowledge + world change only. No gear, currency,
  crystal material, stat change, element change or fourth skill.

## What Cycle 6 changed (summary; detail in 01 §2)

Nine polish deltas on the Cycle 4 base + Cycle 5 deltas: two
order-dependent Millow lines made order-neutral (they went stale if
the ford delivery was done first), one Alba line that presupposed a
mended wheel she had not seen, one "tomorrow" bark that aged past
the play window, two unwitnessed generalisations ("always",
"feeds everyone"), one omniscient superlative, and one Cycle 5 bark that left banned
"home" in Alba's mouth, and one Elyra line tightened to her literal register. No ID, speaker, gate, flag,
objective or reward changed; changed IDs re-flag translations.
