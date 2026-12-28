# Eclipsia Cycle 3 resume — Writer/Story pack (Chapter 1 only)

Lead: Writer/Story lead. Structure per Neonyne: one lore writer, one
main story+dialogue writer, side-quest writers, continuity QC separate.
This pack is the lead's audit + fixes of the Cycle 3 partial work.
**Status: candidate text only. Nothing here is integrated or final.
No self-QC verdict is given — coordinator spawns independent
continuity QC.** Text only, no voice. No later-chapter dialogue is
drafted anywhere in this pack.

## Contents — three sections

1. **Lore** — `01-lore-west-barks-codex.md` (38 barks, 19
   signs/graves/notices, 6 codex; corrected copy)
2. **Main story + dialogue** — `02-main-dialogue-polish.md` (122 lines,
   30 changed IDs, 9 spine triggers + OW-7 guards; corrected copy)
3. **Side quests** — `03-side-quest-second-bowl.md` (corrected copy)
   and `04-side-quest-tomas-quarantine.md` (outline only, no dialogue)

Sources audited: `studio-prep/cycle3-writer/` four packs +
`continuity-qc.md` (independent QC: main PASS candidate, lore FAIL
minor, Second Bowl FAIL/BLOCKED on D-X1, Tomas FAIL authorisation),
`gdd-canon.md` quest DAG + §24.10, `roadmap.md` §2.7 + side-quest
ledger, `chapter1-world-text.md`, skills `eclipsia_game_dev` +
`game_making_workflow`.

## Decision D-X1 — Second Bowl opens in Chapter 1 (studio chooses)

**Decision: `sq_west_second_bowl` opens in Chapter 1, after
`flag_first_meal_done` (+ `flag_region_west_open`). It is the one
Chapter 1 side quest. Tomas stays Ch.2+.**

Rationale, in hierarchy order:

1. Canon wins: the gdd quest DAG gives Second Bowl only those two
   prerequisites, no chapter bar, and the quest source says "Opens
   Ch.1 after first meal; intended Ch.1–2". The contrary line ("No
   side quest opens in Chapter 1") sits in world text citing gdd §29,
   which §30 (open world, 2026-12-27) superseded without restating a
   Ch.1 side-quest bar. A stale citation does not outrank the DAG.
2. Cap fits exactly: roadmap allows ≤1 newly unlocked side quest per
   chapter. Second Bowl in Ch.1 is that one — not an overrun. The
   ledger's "C1 newly unlocked 0" and its stale West pair "(Tomas,
   Veywatch register)" are the documents that are wrong (Veywatch
   register is retired; West 2 = Second Bowl + Tomas).
3. Story shape: the meal is Elyra being fed before she is named-known;
   carrying soup back is the same beat reversed, and it must land
   while Alba's table is new. Pushing it to Ch.2 also compresses the
   chain — Tomas needs Second Bowl complete plus Aldenmere outer, so
   deferring Second Bowl defers the whole West pair for no gain.
4. Authorisation: Ch.1 dialogue is authorised now, Ch.2 is not.
   Opening in Ch.1 keeps all drafted lines inside the authorised
   chapter; the alternative strands finished, legal text behind a
   gate that canon never set.

Cost accepted: one Ch.1 quest to integrate/test inside Gate 1A, and
the doc edits in the canon-change record below. Branches still grant
no spine flag, never `remnant_broken`, never meal/close early, never
Aldenmere — Second Bowl's prerequisites already guarantee that.

## Fixes applied in this pack (vs Cycle 3 partial)

**Lore (was FAIL minor):**
- D-L1: `env_ch1_notice_07` gate `after-meet` → `after-meal` (it
  referenced second helpings before Elyra could have eaten).
- D-L3: `bark_ch1_front_03` "It spreads like forgetting" (explained
  corruption's nature) → "Stakes moved twice this year. The purple
  did not ask." Observation only.
- D-X1 contradiction removed: lore no longer asserts Second Bowl is
  not a Ch.1 opener; barks/notices still never offer it (Alba does,
  in dialogue).
- D-L2 speaking scope: decided as a bounded exception, recorded
  below (canon-change record #4) with pool voice cards in this README.

**Main dialogue (was PASS candidate):**
- D-M1: "child bookends first and last" claim corrected — Alba says
  "child" once, in `ch1_meal_002` only.
- D-M2: `ch1_name_008` Maren "Nothing. Your hands stopped shaking.
  Good." → "Your hands stopped shaking. Good." Removes the deflection
  that sat on the suspects-only / does-not-lie line; symptom report
  alone carries the displacement. Same ID, still 30 changed IDs.
- Everything QC verified stands: 122 lines, ID order/speakers/
  triggers unchanged, max 78 chars, Dawnbrand by sanctuary resonance,
  naming after resonance, no "El", Elyra keeps "Maren Holt", OW-7
  guards phase-true. Validator / early-arrival matrix / phone-box:
  **NOT RUN** — owed after the integrator patches `chapter1.ink`.

**Second Bowl (was FAIL/BLOCKED):**
- D-X1 decided above; pack header and §11 updated.
- D-S1: offer_02 "I ate yesterday. I remember how." (false same
  evening) → "I ate at your table. I remember how." (36 chars)
- D-S2: journal Millow line claimed the family gave Elyra a name;
  actually Elyra gave hers → "…Bowl first, they said. Names after.
  I gave mine." (102 chars)
- D-S3: trader "Road's shut, friend." (causeway is open by then) →
  "Cart's stuck, friend. Ford's shallow, though." (45 chars)
- D-S4: post bark "Second bowl's yours, child. Always was." stated
  the unsaid sentence → "Bowl's washed, child. It will be out again
  tomorrow." Behaviour, not statement. (52 chars)
- D-S5: repairer/trader covered by mini voice cards below; post
  barks gated to Ch.1–2 completion, silent on late completion until
  that chapter's authorised pass writes aged variants.

**Names/Tomas (was FAIL authorisation):** quarantined. Drafted
Ch.2–3 dialogue is **not** reproduced, integrated, or counted as
production. `04-…` keeps outline + defect list only. Ask for C2
authorisation in the C1 gate-pass digest (roadmap §2.7).

## Speaking-scope exception + pool voice cards (D-L2 / D-S5)

Studio decision, bounded: **unnamed ambient role speakers do not
count against the named speaking-production cast cap and need no
individual card, provided** each is one-line ambient only, carries no
quest/story information, has no name, no recurring arc, and speaks
from a settlement pool card below. Any speaker who gives a quest,
recurs, or is named still needs a card and counts. Ch.1 ambient
ledger is frozen at the current 38 barks / ~15 roles — growth needs a
cut elsewhere. Quest role speakers (repairer family, trader) get
mini cards here because they hold multi-line exchanges; they remain
unnamed, no art batch beyond role-sprite reuse.

- **Briarford pool:** food, ford, weather; warm, practical; grief
  beside supper. Never explains faith or Elyra.
- **Millow pool:** grain, herbs, prices, mending; blunt, fair-weight
  vocabulary. Never trusts maps.
- **Veywatch pool:** short formal orders; doubt as procedure followed
  too carefully. Never hints at any future hunt/accusation; report at
  gate, never enter.
- **Grave rows / corruption front pool:** quiet work-talk / wary
  observation from the safe edge. Names partial; corruption described
  only as seen, never explained.
- **Repairer (mini card):** hands, tools, mending; care shown as
  fixing; bowl before names; never remarks on what the family is.
- **Trader (mini card):** road, weather, cart; care shown as making
  room; eating before wheel; never a lore source.

## Canon-change record (exact; integrator applies, lead does not edit canon in parallel)

Writers may change canon/story within dark fantasy, recorded and
reported. This pack makes **one** canon-facing decision (D-X1) and
**one** scope rule (ambient exception). No new named characters,
places, factions, species facts, reveals, or story beats. Exact edits
owed, none applied yet by this lead:

1. `ruinlight-design/content/dialogue/chapter1-world-text.md` §0:
   replace "No side quest opens in Chapter 1 — branches are optional
   places that loop back to the spine (gdd §29) and grant no story
   flag, never `remnant_broken`, never the meal/close beats early,
   never Aldenmere." with "One side quest opens in Chapter 1:
   `sq_west_second_bowl`, offered by Alba after the first meal
   (prereqs `flag_first_meal_done` + `flag_region_west_open`, canon
   DAG; studio decision D-X1, Cycle 3 resume). Branches otherwise
   grant no spine flag, never `remnant_broken`, never the meal/close
   beats early, never Aldenmere. No other side quest opens in Ch.1."
2. `ruinlight-design/roadmap.md` side-quest ledger row: "C1 newly
   unlocked 0; West planned 2/2 (Tomas, Veywatch register)" →
   "C1 newly unlocked 1 (`sq_west_second_bowl`, D-X1); West planned
   2/2 (Second Bowl Ch.1, Tomas Ch.2+; Veywatch register retired)".
   Then mirror to handoff doc 06 per roadmap ownership (doc 06
   canonical — coordinator confirms which copy leads before editing).
3. `gdd-canon.md`: **no text change needed** — DAG already says what
   D-X1 decided. Add a dated decision note only if the canon owner
   wants the ruling traceable from canon itself.
4. Speaking scope: record the ambient-role exception above in the
   roadmap/canon scope ledger (§24.10 area) verbatim in substance:
   unnamed one-line ambient roles, pool-carded, frozen Ch.1 count,
   named/quest/recurring speakers still carded and capped.
5. Tomas pack (`studio-prep/cycle3-writer/sq-west-names-tomas-sold.md`):
   mark quarantined/paper until C2 authorisation; do not delete
   (recoverable, and its outline is the C2 starting point).

## Benchmark lessons applied (≥3 narrative references)

- **Eastward** — towns feel alive through food, errands and small
  domestic rituals between dark beats. Applied: Alba's soup/table as
  Ch.1's emotional engine; Second Bowl is an errand whose reward is a
  place at a table, not loot. Lesson kept: warmth must be playable,
  not just spoken.
- **CrossCode** — dense NPC barks and a journal with personality make
  side content feel authored; quests teach systems through character.
  Applied: settlement-voiced bark pools with phase gates, Elyra-voice
  journal objectives, either-order deliveries with abandon/re-accept
  acknowledged in-world.
- **Tunic** — restraint: signs, ruins and partial text carry mystery;
  the game trusts the player to infer. Applied: half-names under
  moss, notices that activate nothing, no sanctuary codex explaining
  what sanctuaries do, corruption observed never explained.
- **Hyper Light Drifter** — environmental storytelling over exposition;
  a ruined world read through placement. Applied: grave rows, stake
  lines, ford rope and herb racks tell the West's history in props
  and one-liners; no lore dumps, no battlefield true-history reveal.

No proprietary expression copied; lessons are structural only.

## Continuity self-check checklist (for independent QC — NOT a verdict)

Maker self-check only. Coordinator spawns continuity QC separate
from all makers; nothing below is a PASS/FAIL claim.

- [ ] D-X1 applied consistently: lore, Second Bowl, world-text §0,
      roadmap ledger all say Second Bowl opens Ch.1 after meal, and
      nothing else opens in Ch.1; Tomas Ch.2+ silent in C1.
- [ ] No guarded reveal in any player-facing string: creator/purpose,
      entity nature, secret protection, future deaths/accusations,
      Maren confirmation (suspicion only), respawn/death-return.
- [ ] Dawnbrand by sanctuary resonance; naming after resonance, before
      meal; no "El"; Cinder Halo not in Ch.1.
- [ ] Crystals white; corruption purple and distinct; corruption
      never explained, only observed.
- [ ] Gates phase-true out of order: any/pre-boss/post-boss/
      after-meet/after-meal; post-boss ≠ post-meal; notice_07 after-meal.
- [ ] Journal knows no more than Elyra at write time (Millow line
      fixed); objectives are Elyra-voice, designer fields unshipped.
- [ ] Voices non-swappable (blind test): Elyra/Nia/Maren/Alba +
      settlement pools + repairer/trader mini cards; Alba "child" once.
- [ ] Unsaid sentences never stated (Second Bowl post bark fixed).
- [ ] Rewards: knowledge/world only (Second Bowl); no gear, rarity,
      element change, fourth skill, currency anywhere.
- [ ] No new named characters; ambient exception bounds respected;
      Veywatch register retired, not revived in any form.
- [ ] IDs stable, no reuse/collision; changed main IDs = 30 re-flag
      list; lengths ≤100 chars dialogue/bark, +30% loc budgets exact.
- [ ] Authorisation: all drafted dialogue is Ch.1; Tomas quarantined,
      later-window variants not drafted, post barks age-gated.
- [ ] NOT RUN, owed by integrator/QC: dialogue validator,
      early-arrival matrix, ink recompile, in-game/phone-box check.

## Board activity (coordinator to post — no board tool in this subagent)

`addactivity` actor `Writer/Story lead`: "Cycle 3 resume writer pack
ready (candidate, Ch.1 only): lore fixed (notice gate, corruption
line, speaking-scope exception), main dialogue PASS-candidate with
D-M1/D-M2 fixed, D-X1 decided — Second Bowl opens Ch.1 after first
meal, D-S1–D-S5 fixed; Tomas quarantined (Ch.2–3 dialogue not
authorised). Pack: your_files/cycle3-writer/. Independent continuity
QC owed; validator/matrix NOT RUN."

## Blockers

- Independent continuity QC not yet run on corrected pack (by design).
- Canon/doc edits #1, #2, #4, #5 above not applied — integrator owns.
- Validator / early-arrival matrix / in-game proof NOT RUN.
- C2 dialogue authorisation still owed at C1 gate-pass digest (Tomas).
