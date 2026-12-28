# Cycle 6 side pack — gates, rewards, continuity checks

Candidate only. Nothing here integrates, promotes or finalises text;
independent continuity QC + integrator patch/validator/matrix/
phone-box remain owed (NOT RUN).

## 1. Gate matrix (every string `play_window: ch1`)

| Gate | Strings | Must never play when |
|---|---|---|
| Prerequisites `flag_first_meal_done` + `flag_region_west_open` | §4.1 offer | Before first meal (no "child"/eaten language pre-naming/meal) or before West opens |
| `state=offered` | reoffer, choice pair | After accept (progress talks instead) |
| `state=active` + objective/delivery flags | prog_*, delivery scenes, cart lines, active barks | Before accept; delivery scene for a door already delivered; cart lines before both deliveries |
| `state=abandoned` | abandon_*, return bark | While active/complete; abandon line for the wrong delivery count |
| `state=complete`, Ch.1 play only | post barks, free sit interact | On any Ch.2+ revisit, however early completion was (§31.3 play-time gate) |
| Event-written | journal lines, codex, toast | Before their event; toast/codex before §4.6 scene end |

Boards/notices/signs never offer or advance this quest (Cycle 4 lore
pack owns env text; its `env_ch1_notice_07` Cycle 5 wording "SOUP
POT SCRUBBED. SECONDS ARE NOT A DEBT." stays after-meal gated and
unwired to the quest). No bark offers the quest.

## 2. Order, early arrival, interruption

- **Either delivery order:** Millow-first and ford-first both play
  true lines (Cycle 6 deltas 1–2 fixed the ford-first staleness);
  journal delivery lines assume nothing about each other; objective
  3 unlocks only after both, objective 4 only after `cart_home`.
- **Early arrival:** reaching Millow/ford, seeing the stuck cart, or
  clearing the remnant pocket before accepting banks no credit,
  starts nothing, unlocks no codex; Alba still asks once
  prerequisites are met, offer lines unchanged.
- **Pot:** dropping/leaving it anywhere returns it to the kitchen
  (`pot=kitchen`), never deletes it, never fails an objective.
  Combat while carrying never spills/destroys it (carry-state shard
  staging in 01 §1; integrator/combat to confirm, no number here).
- **Cart push:** stop/leave/fight pauses; cart waits, never
  destroyed, never blocks the road; resume from where it stopped.
- **Defer/abandon/re-accept:** state and delivered flags persist,
  fresh pot on re-accept, resume at last completed objective,
  neighbours feed both doors meanwhile — no hunger guilt lines, no
  expiry within Ch.1, downstream Ch.2+ unlock path never removed.
- **Reload/rest/re-entry:** completion state persists table, cart
  parking, family placement; request/errand/reward never resurrect.
- **Late ageing:** incomplete at Ch.1 close → state persists, all
  Ch.1 lines retire, completion waits for that chapter's authorised
  aged pass (finishable-later intent kept, not drafted). Complete
  in Ch.1, revisited later → table/cart/placements persist, no
  Ch.1 bark/dialogue plays, unlocked codex readable as history.

## 3. Reward rules

Knowledge (`codex_west_alba_soup`) + world change (set shared table,
cart parking, family placement) only, granted once at §4.6 scene
end. Explicitly not granted: gear, currency, crystal material,
consumable/buff, crafting, stats, element change, fourth skill,
form unlock, or the spine `item_ch1_soup_recipe`. No reward text
appears before completion; the toast names only what the player can
already see (the set table).

## 4. Continuity checks (maker pass — not independent QC)

- **Tomas/Vey:** zero player-facing mentions; Tomas quest stays
  Ch.2+ quarantined paper, no dialogue drafted, no stall patter,
  no name-drop, no map/grave-row hint planted in Ch.1 text.
- **Speaking ledger:** Alba + Repairer (#1) + Trader (#2) + Elyra
  only in this quest; ledger stays 2/2; no ambient speaker, no
  second repairer voice, no Repairer/Trader barks, no Nia/Maren
  lines added.
- **Future knowledge:** title withheld until completion; objectives
  staged; second bowl/table/sitting unmentioned until witnessed
  (`prog_03a`/`cart_03` at Briarford, `done_*` at the table);
  journal written on-event, §31.4 line verbatim, naming-before-meal
  order respected; no "tomorrow/always/everyone" generalisations
  left in journal, codex or barks (character-belief lines flagged
  in 01 §4.3 are voice, not record).
- **Guarded reveals:** nothing about who made Elyra or why, no
  god's plan or secret protection, no accusation as fact, no
  later-chapter loss, no death-return wording, no nickname. Alba
  deflects by feeding; repairer family/trader are ordinary
  neighbours, nature never explained or remarked on.
- **Forms/shards (§26/§27/§32):** Dual Blades is the only form
  referenced, as separated white shards; no Sword/Scythe/Cinder
  Halo/ultimate mention, no solid-weapon verb (grip/draw/sheathe/
  forge/loot), corruption never mentioned as an element and never
  coloured onto Elyra's crystals (quest text does not mention
  corruption at all — the road is "rough past the stones").
- **Unsaid sentence:** Alba lines contain none of belong/home/
  family/stay after deltas 3 and 9 (checked by validator over Alba rows);
  the meaning stays in behaviour: second bowl set, no comment.
- **Localisation:** stable IDs under the `sq_west_second_bowl`
  slug, never reused; 9 changed IDs re-flag translations; whole
  sentences only, no fragments/placeholders/plural-gender
  variables; speaker labels are UI metadata; "child" is one
  consistent warmth term; Alba/Elyra/Briarford/Millow untranslated;
  role speakers stay role labels — no locale invents them names.
  Dialogue/bark lines ≤ ~52 chars, inside the ≤100 budget; journal
  completion (118) and codex body are panel text, flagged not cut.

## 5. Assumptions (staging only, not canon)

1. Trader mends the wheel while/after eating, hence push follows
   both deliveries. 2. Repairer family walks to Briarford for the
   completion meal. 3. Deliveries either order. 4. Shards orbit
   while carrying (hands on pot) — §32-consistent staging for
   combat/integrator confirmation. Any of these can change in
   implementation without touching canon, flags or rewards.

## 6. Owed / NOT RUN

Independent-agent continuity QC; ink/string-table patch applying
Cycle 4 base + Cycle 5 deltas + these 9; dialogue validator;
early-arrival/order matrix in engine; recompile; phone-box read at
device size; voice-card blind-attribution bar for Repairer/Trader
before any line is called final; C2 authorisation before any Tomas
or aged-pass drafting; Docs Space refresh by integrator/coordinator.
