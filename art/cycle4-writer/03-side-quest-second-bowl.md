# sq_west_second_bowl — The Second Bowl

> **Status:** candidate, Cycle 4 (D-X1 upheld; continuity QC FAIL fixed:
> speaking-cap, bark gates, journal future-knowledge, late ageing;
> independent continuity QC still owed - not final,
> not integrated), Chapter 1
> West only. **Canon status:** no canon change proposed (see §11).
> **Sources:** `content/side-quests-and-environment.md`
> (`sq_west_second_bowl`, rules head, Briarford/Millow briefs),
> `content/dialogue/chapter1-world-text.md`, `content/voice-cards-core.md`
> (Sister Alba), `gdd-canon.md` quest DAG. Canon wins on any conflict.
> **Scope:** this quest only. No new named characters — the Millow
> repairer family and the ford trader stay unnamed role figures exactly
> as in the source. Text only, no voice.
>
> **D-X1 decided (studio, Cycle 4):** this quest **opens in
> Chapter 1 after the first meal**. Canon DAG + quest source win over
> the stale pre-open-world line in `chapter1-world-text.md` (citing
> superseded gdd section 29; section 30 open world governs). Exact doc
> edits owed by the integrator are in the pack README canon record.

## 1. Quest at a glance

| Field | Value |
|---|---|
| Quest ID | `sq_west_second_bowl` |
| Title (journal) | The Second Bowl |
| Giver | Sister Alba, Briarford kitchen |
| Window | Opens Ch.1 after first meal (D-X1 upheld). **All dialogue/barks/journal lines in this pack carry `play_window: ch1`** and retire at Ch.1 close. Quest state persists if incomplete, but late completion is **blocked pending that chapter's authorised aged pass** (source intent: finishable on Ch.9 West return) — Ch.1 lines must never play un-aged in Ch.2+. No later-window lines drafted here. |
| Reason | Supper tonight: the Millow cart is stuck, two households will miss Alba's soup, and Elyra is the only one who can cross the remnant pocket before dark. No timer — the need is tonight, the game never punishes slowness. |
| Verbs | walk, carry, deliver, listen, help push, sit/eat, interact; melee shards and Dawnbrand Arc if remnants press. Dash disabled while carrying the pot. No later-chapter verb is required. |
| Visible change | A shared table outside Alba's kitchen, set and staying set; the trader's cart parked beside it on later visits; the repairer family eating there. |
| Reward | Knowledge + world change only (§8). No gear, no rarity, no element change, no fourth skill. |
| Fail state | None. Abandoning is always allowed and acknowledged in-world (§5). |

**Scene brief (designer only, never player-facing).** Surface objective:
get supper to two households. Hidden objective: Alba is making a place
where Elyra is one of the people who feeds, not only the one who was
fed. Unsaid sentence: *"You belong at this table."* Its vocabulary
(belong, home, family, stay) is banned from Alba's lines in this quest;
the meaning leaks through behaviour only — a second bowl is set for
Elyra at the end without comment, and she sits. One leak per exchange;
nobody explains the theme.

**Voice anchors.** Alba: notices hunger/tiredness/cold hands first,
calls Elyra "child", short imperatives of care (about 7–10 words) plus
one softening clause; food/fire/door/bowl vocabulary; never preaches,
never explains any god's plans, never labels Elyra. Elyra: plain,
literal, short sentences; records what she saw. Repairer: hands,
tools, mending — care shown as fixing. Trader: road, weather, cart —
care shown as making room. No two of these voices should be swappable.

## 2. Prerequisites, DAG, flags

```
flag_first_meal_done ──┐
                       ├──► sq_west_second_bowl ──► state_sq_west_second_bowl_complete
flag_region_west_open ─┘                                     │
                                                             ▼ (one of two prereqs)
                                          sq_west_names_tomas_sold
                                          (also needs flag_west_aldenmere_outer_open)
```

- **Prerequisites (both required):** `flag_first_meal_done`,
  `flag_region_west_open`. Nothing else gates the offer: not Millow or
  ford discovery, not clearing the remnant pocket, not any other quest.
- **Downstream:** completion is one of the two prerequisites of
  `sq_west_names_tomas_sold` (the other is
  `flag_west_aldenmere_outer_open`). This quest gates no main-story
  beat. The DAG is acyclic; this quest prerequisites no other quest.
- **Quest state (saved by quest ID, never by streaming cell):**
  `sq_west_second_bowl.state` ∈ {`not_offered`, `offered`, `active`,
  `abandoned`, `complete`}; `sq_west_second_bowl.objective_index`
  (0–4, §3); per-objective done flags
  `sq_west_second_bowl.delivered_millow`,
  `sq_west_second_bowl.delivered_ford`,
  `sq_west_second_bowl.cart_home`; pot state
  `sq_west_second_bowl.pot` ∈ {`kitchen`, `carried`, `returned`}.
- **Completion state:** `state_sq_west_second_bowl_complete` — one
  stable state read on cell unload/reload, sanctuary rest, and region
  re-entry. It persists the set shared table, the trader cart parking
  spot at Briarford, and the repairer family's meal placement. Reload
  never resurrects the request, the pot errand, or the reward.
- **Abandon/re-accept:** abandoning sets `state=abandoned`, returns the
  pot to Alba's kitchen (`pot=kitchen`), and **keeps** delivered flags
  and `objective_index`. Re-accepting resumes at the last completed
  objective with a fresh pot. Abandoning never soft-locks and never
  removes the downstream unlock path, because completion stays
  reachable from any abandoned state.

## 3. Objectives — designer vs journal (separate fields)

Designer objectives are implementation truth and never ship as UI.
Journal objectives are Elyra's voice and are the only objective text
the player sees. Objectives 1 and 2 (the two deliveries) may be done
in either order; the journal shows whichever remain.

| # | Designer objective (not shipped) | Completion condition | Journal objective ID | Journal text (Elyra) | Chars | +30% loc |
|---|---|---|---|---|---:|---:|
| 0 | Take Alba's soup pot from the kitchen | Interact with pot after accepting; `pot=carried`; dash disabled while carried; dropping/leaving the pot returns it to the kitchen, never deletes it | `obj_sq_west_second_bowl_00_pot` | Take Alba's pot. | 16 | 21 |
| 1 | Deliver a bowl to the repairer family at Millow and listen at their door | Arrive Millow carrying pot (or re-accept with fresh pot), interact at door, play delivery exchange §4.3; sets `delivered_millow` | `obj_sq_west_second_bowl_01_millow` | Carry a bowl to the repairers at Millow. | 40 | 52 |
| 2 | Deliver a bowl to the trader camped by the ford and listen | Arrive ford camp carrying pot, interact, play delivery exchange §4.4; sets `delivered_ford` | `obj_sq_west_second_bowl_02_ford` | Carry a bowl to the trader at the ford. | 39 | 51 |
| 3 | Help push the mended cart back to Briarford | Available only when both deliveries are done; push interact at the ford cart, escort-pace walk to Briarford (no fail state, no timer, remnants do not target the cart); sets `cart_home`, cart parks by the kitchen | `obj_sq_west_second_bowl_03_cart` | Push the cart back to Briarford. | 32 | 42 |
| 4 | Sit and eat at the shared table | Interact with the set place at the table; short scene §4.6, skippable after first viewing; on end set `state=complete` + `state_sq_west_second_bowl_complete`, grant reward §8 | `obj_sq_west_second_bowl_04_sit` | Sit and eat. | 12 | 16 |

Journal reveals objectives **one stage at a time** (future-knowledge
fix): objectives 1–2 are both known at accept because Alba names both
doors in the offer; objective 3 appears only after both deliveries;
objective 4 only after `cart_home`, when Elyra has seen the set table.
The journal never lists a stage she has not reached, and never shows
designer verbs, flag names, or distances. Journal title on accept is
`jrnl_sq_west_second_bowl_title_accept` — "Alba's Pot" (what she knows);
it becomes `jrnl_sq_west_second_bowl_title_complete` — "The Second
Bowl" — only on completion, when she has seen the second bowl set.
The designer quest title is never shown early.

## 4. Giver and delivery dialogue

All lines are localisation strings (§10). Stage directions in
[brackets] are not spoken and not localised. Player choices change
flavour only, never the story outcome.

### 4.1 Offer / accept (Alba, Briarford kitchen; first talk after prerequisites)

| ID | Speaker | Text | Chars | +30% loc |
|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_offer_01` | Alba | Hands cold again, child? Sit a moment. | 38 | 50 |
| `dlg_sq_west_second_bowl_offer_02` | Elyra | I ate at your table. I remember how. | 36 | 47 |
| `dlg_sq_west_second_bowl_offer_03` | Alba | Good. Then carry this pot for me. | 33 | 43 |
| `dlg_sq_west_second_bowl_offer_04` | Alba | Cart's stuck at the ford again. | 31 | 41 |
| `dlg_sq_west_second_bowl_offer_05` | Alba | Millow repairers miss supper. Trader too. | 41 | 54 |
| `dlg_sq_west_second_bowl_offer_06` | Alba | Road's rough past the stones, child. | 36 | 47 |
| `dlg_sq_west_second_bowl_offer_07` | Alba | You cross it easier than anyone. | 32 | 42 |
| `dlg_sq_west_second_bowl_offer_08` | Elyra | Two bowls. Then the cart comes home. | 36 | 47 |
| `dlg_sq_west_second_bowl_offer_09` | Alba | That's it. Mind the pot stays level. | 36 | 47 |

Player choice at end of offer:

| ID | Speaker | Text | Chars | +30% loc |
|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_choice_accept` | Elyra (choice) | I will carry it. | 16 | 21 |
| `dlg_sq_west_second_bowl_choice_defer` | Elyra (choice) | Not yet. | 8 | 11 |
| `dlg_sq_west_second_bowl_accept_01` | Alba | Knew you would. Pot's by the fire. | 34 | 45 |
| `dlg_sq_west_second_bowl_defer_01` | Alba | Soup keeps, child. So does the asking. | 38 | 50 |

Accepting sets `state=active`, `objective_index=0`. Deferring leaves
`state=offered`; Alba re-offers from §4.2's short form, never with
pressure lines, and the households are fed by neighbours meanwhile —
nobody starves on a timer, so a later accept is about Elyra choosing
to carry it.

### 4.2 Progress talks (Alba, while `state=active`)

Short-form re-offer (after defer, before accept) and return-early
variants by progress. Each plays once per talk; no line repeats
verbatim twice in a row across talks — rotate the bark pool in §6
between progress talks.

| ID | When | Speaker | Text | Chars | +30% loc |
|---|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_reoffer_01` | `offered`, talk again | Alba | Pot's still warm, child. Two doors waiting. | 43 | 56 |
| `dlg_sq_west_second_bowl_prog_00a` | active, no delivery yet, pot carried | Alba | Level, child. Soup first, questions after. | 42 | 55 |
| `dlg_sq_west_second_bowl_prog_00b` | active, no delivery yet, pot in kitchen | Alba | Pot's by the fire when you're ready. | 36 | 47 |
| `dlg_sq_west_second_bowl_prog_01a` | one delivery done | Alba | One door fed. One still waiting, child. | 39 | 51 |
| `dlg_sq_west_second_bowl_prog_01b` | one delivery done, Elyra reply | Elyra | The pot is lighter. I will finish. | 34 | 45 |
| `dlg_sq_west_second_bowl_prog_02a` | both deliveries done, cart not home | Alba | Both fed. Now bring that cart home. | 35 | 46 |
| `dlg_sq_west_second_bowl_prog_03a` | cart home, not yet sat | Alba | Table's set, child. Your bowl too. | 34 | 45 |

### 4.3 Delivery — repairer family, Millow (listen at the door)

[Door opens as Elyra reaches it; a mended hinge, a tool set
down. Nobody asks who she is before the bowl is in hand.]

| ID | Speaker | Text | Chars | +30% loc |
|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_millow_01` | Repairer | Mind the step. Hinge is new. | 28 | 37 |
| `dlg_sq_west_second_bowl_millow_02` | Elyra | Alba sent soup. It is still warm. | 33 | 43 |
| `dlg_sq_west_second_bowl_millow_03` | Repairer | Alba remembers everyone. Come in, then. | 39 | 51 |
| `dlg_sq_west_second_bowl_millow_04` | Repairer | Bowl first. Names after, if you like. | 37 | 49 |
| `dlg_sq_west_second_bowl_millow_05` | Elyra | Elyra. The cart is stuck at the ford. | 37 | 49 |
| `dlg_sq_west_second_bowl_millow_06` | Repairer | Wheel again. Trader will mend it eating. | 40 | 52 |

Sets `delivered_millow`. The family is ordinary neighbours: no line
explains what they are, and Elyra asks nothing about it.

### 4.4 Delivery — trader, ford camp (listen by the cart)

[Cart wheel off, tools laid in a row, fire small and careful. The
trader makes room on the log before taking the bowl.]

| ID | Speaker | Text | Chars | +30% loc |
|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_ford_01` | Trader | Cart's stuck, friend. Ford's shallow, though. | 45 | 59 |
| `dlg_sq_west_second_bowl_ford_02` | Elyra | Alba sent soup. For you. | 24 | 32 |
| `dlg_sq_west_second_bowl_ford_03` | Trader | Then Alba's road is never shut. Sit. | 36 | 47 |
| `dlg_sq_west_second_bowl_ford_04` | Elyra | The cart. Can it move tonight? | 30 | 39 |
| `dlg_sq_west_second_bowl_ford_05` | Trader | Eating first. Wheel after. Then we push. | 40 | 52 |

Sets `delivered_ford`. If Millow is still undelivered, the trader's
last line still holds: the wheel is mended while Elyra finishes the
other delivery, and objective 3 unlocks only when both are done.

### 4.5 Cart push (ford → Briarford)

| ID | When | Speaker | Text | Chars | +30% loc |
|---|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_cart_01` | push begins | Trader | Shoulder here. Slow over the stones. | 36 | 47 |
| `dlg_sq_west_second_bowl_cart_02` | halfway, optional | Elyra | It is heavy. That seems correct. | 32 | 42 |
| `dlg_sq_west_second_bowl_cart_03` | cart parks at Briarford | Trader | There. Alba's wall, Alba's table. | 33 | 43 |

No fail state: stopping, leaving, or fighting en route pauses the
push; the cart waits where it stopped and resumes from there. The
cart is never destroyed and never blocks the road for other traffic.

### 4.6 Complete — sit and eat (shared table, Briarford)

[The table is already out: bowls for the repairer family, the trader,
Alba — and a second bowl set at Elyra's place, without comment. The
repairer family has walked over; the cart stands parked beside the
kitchen. Scene is short, skippable after first viewing.]

| ID | Speaker | Text | Chars | +30% loc |
|---|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_done_01` | Alba | Sit, child. Yours is the full one. | 34 | 45 |
| `dlg_sq_west_second_bowl_done_02` | Repairer | Hinge held. So did the soup. | 28 | 37 |
| `dlg_sq_west_second_bowl_done_03` | Trader | Road's open when the table is. | 30 | 39 |
| `dlg_sq_west_second_bowl_done_04` | Elyra | I carried it. Now I am eating it. | 33 | 43 |
| `dlg_sq_west_second_bowl_done_05` | Alba | That's supper, child. Eat while it's warm. | 42 | 55 |

On scene end: `state=complete`, `state_sq_west_second_bowl_complete`
set, reward granted (§8), journal completion line written (§7), table
and placements persist (§9).

## 5. Abandon and re-accept

Abandon is a journal action, acknowledged in-world by Alba on next
talk (or immediately if abandoned at the kitchen). The pot returns to
the kitchen; delivered flags and objective index are kept (§2).

| ID | When | Speaker | Text | Chars | +30% loc |
|---|---|---|---|---:|---:|
| `dlg_sq_west_second_bowl_abandon_00` | abandoned, no delivery done | Alba | Soup keeps, child. So does the invitation. | 42 | 55 |
| `dlg_sq_west_second_bowl_abandon_01` | abandoned, one delivery done | Alba | One door remembers you. Other can wait. | 39 | 51 |
| `dlg_sq_west_second_bowl_abandon_02` | abandoned, both done, cart not home | Alba | Fed is fed. Cart will keep, child. | 34 | 45 |
| `dlg_sq_west_second_bowl_reaccept_00` | re-accept, no delivery done | Alba | Pot's warm again. Two doors, child. | 35 | 46 |
| `dlg_sq_west_second_bowl_reaccept_01` | re-accept, one delivery done | Alba | Fresh pot. One door still waiting. | 34 | 45 |
| `dlg_sq_west_second_bowl_reaccept_02` | re-accept, both done | Alba | Just the cart now. Shoulder ready? | 34 | 45 |
| `dlg_sq_west_second_bowl_reaccept_03` | re-accept, cart home | Alba | Table never got cleared, child. Sit. | 36 | 47 |

Re-accept uses the same accept/defer choice pair as §4.1. While
abandoned, neighbours feed both households, so no bark ever implies
anyone went hungry because Elyra stopped; re-accepting is a choice,
not a rescue. Nothing worsens off-screen, however long the gap, and
leaving Briarford mid-quest within Ch.1 never expires it: on return
Alba's bark acknowledges the gap ("Road kept you, child. Soup kept
too." — `bark_sq_west_second_bowl_alba_return`, §6, ch1 play only)
and the last completed objective resumes. Leaving past Ch.1 close
keeps state but retires all Ch.1 lines (see Window, §1).

## 6. NPC barks

Barks are ambient, one line, never quest-critical information. Rotate
within a pool; never the same line twice in a row for one speaker.
Every bark carries an explicit gate + `play_window: ch1` and retires
at Ch.1 close (late-ageing fix; Cycle 3 gated post barks by completion
window, so a Ch.1 completion revisited in Ch.5 still played un-aged
lines — now the gate is on **play** time). Repairer/Trader repeat
barks are **cut** (speaking-cap fix): they speak only inside quest
scenes §4, with no pre/post bark arc. Only capped speakers bark here:
Alba (§24.10) and Elyra.

| ID | Speaker / when | Text | Chars | +30% loc |
|---|---|---|---:|---:|
| `bark_sq_west_second_bowl_alba_pre_01` | Alba, after-meal, before offer, ch1 | Knock twice, child. Kettle's always on. | 39 | 51 |
| `bark_sq_west_second_bowl_alba_pre_02` | Alba, after-meal, before offer, ch1 | Kettle's on, child. Sit if the road let you. | 44 | 58 |
| `bark_sq_west_second_bowl_alba_active_01` | Alba, state=active, ch1 | Level pot, warm doors. That's all. | 34 | 45 |
| `bark_sq_west_second_bowl_alba_active_02` | Alba, state=active, ch1 | Cart will come home. It always does. | 36 | 47 |
| `bark_sq_west_second_bowl_alba_return` | Alba, state=active/abandoned, return to Briarford within ch1 only | Road kept you, child. Soup kept too. | 36 | 47 |
| `bark_sq_west_second_bowl_alba_post_01` | Alba, state=complete, at table, ch1 play only | Table's set for whoever's road-worn. | 36 | 47 |
| `bark_sq_west_second_bowl_alba_post_02` | Alba, state=complete, at table, ch1 play only | Bowl's washed, child. It will be out again tomorrow. | 52 | 68 |
| `bark_sq_west_second_bowl_elyra_pot` | Elyra, idle while pot=carried, rare, ch1 | Warm. Heavy. Do not spill it. | 29 | 38 |

## 7. Journal lines (Elyra's voice)

Journal text is Elyra's: plain, literal, short sentences; she records
what she saw and is learning what it means. It never knows more than
she does, never names a flag or a system, and is written on the event,
not before it.

| ID | When written | Text | Chars | +30% loc |
|---|---|---|---:|---:|
| `jrnl_sq_west_second_bowl_title_accept` | on accept | Alba's Pot | 10 | 13 |
| `jrnl_sq_west_second_bowl_title_complete` | on complete | The Second Bowl | 15 | 20 |
| `jrnl_sq_west_second_bowl_accept` | on accept | Alba asked me to carry soup to two doors. The cart is stuck. I said yes. | 72 | 94 |
| `jrnl_sq_west_second_bowl_millow` | Millow delivery done | The repairers opened the door as I reached it. Bowl first, they said. Names after. I gave mine. | 95 | 124 |
| `jrnl_sq_west_second_bowl_ford` | ford delivery done | The trader made room on the log first. Then eating. The wheel could wait. | 73 | 95 |
| `jrnl_sq_west_second_bowl_cart` | cart home | We pushed the cart to Briarford. Nobody hurried. It arrived anyway. | 67 | 88 |
| `jrnl_sq_west_second_bowl_abandon` | on abandon | I put the pot down. The pot is back in Alba's kitchen. | 54 | 71 |
| `jrnl_sq_west_second_bowl_complete` | on complete | Alba fed me before she knew whether I would stay. I carried food to two doors. The pot was heavy. That seemed correct. | 118 | 154 |

The completion line **supersedes** the source line (canon record in
pack README): the source claimed Alba fed Elyra before knowing her
name, but naming precedes the meal (§25.7), and "today" ages falsely
on any multi-day/late completion. Journal lines are written on their
event only — the abandon line no longer quotes Alba before she has
spoken, and the ford line claims neither a gender never established
nor a wheel-mending Elyra may not have witnessed. If the
deliveries are done in ford-first order, each delivery line still
writes on its own event; no line assumes the other already happened.

## 8. Reward

Knowledge and world change only. No gear, no crystal material, no
currency, no stat change — the reward is a record and a place.

| ID | Kind | Player-facing text | Chars | +30% loc |
|---|---|---|---:|---:|
| `rwd_sq_west_second_bowl_codex_title` | knowledge — codex `codex_west_alba_soup` title | Alba's Soup — Kitchen Note | 26 | 34 |
| `rwd_sq_west_second_bowl_codex_body` | knowledge — codex `codex_west_alba_soup` body | Bread, herbs, water, patience. Alba measures nothing and feeds everyone. Names of travellers fill the margins. Theology nowhere. | 128 | 167 |
| `rwd_sq_west_second_bowl_world` | world change — journal/reward toast | The shared table stays set outside Alba's kitchen. | 50 | 65 |

Notes for implementation:

- `codex_west_alba_soup` is Alba's kitchen note (recipe first,
  travellers' names in the margins), distinct from the Chapter 1
  spine item `item_ch1_soup_recipe`, which unlocks at the first meal.
  This quest never re-grants or re-locks that item; completing the
  quest adds the kitchen-note codex entry beside it.
- The codex grants no recipe crafting, no consumable, and no buff.
  It is knowledge: proof Elyra was trusted with how the kitchen runs.
- The world-change half of the reward is the table itself (§9); the
  toast line above is its only UI announcement. No fanfare text
  beyond it.

## 9. Visible world change, out-of-order and early-arrival safety

**Visible change on completion (persisted by
`state_sq_west_second_bowl_complete`):**

- Shared table outside Alba's kitchen in Briarford, set with bowls,
  present on every later visit, cell reload, and rest — hospitality
  as a place, not only dialogue.
- Trader's cart parked beside the kitchen on later visits (ford camp
  keeps only the fire ring).
- Repairer family placed eating at the table on later visits (silent
  placement; no barks).
- Alba's post-completion barks (§6) play at the table, Ch.1 only. Sitting at the
  table again is a free interact with no reward and no repeated scene.

**Early arrival / out of order (nothing pre-completes, nothing
blocks):**

- Reaching Millow or the ford before accepting changes nothing: the
  households eat either way, no quest bark plays before its gate, the stuck cart
  is visible at the ford as set dressing, and Alba still asks when
  prerequisites are met. No delivery credit is banked early.
- Clearing the remnant pocket before accepting is allowed and stays
  cleared for the carry; Alba's offer lines do not change and the
  quest is not pre-completed by safe ground.
- Approaching the repairer family or trader early never starts,
  advances, or locks the quest, and unlocks no codex entry by itself.
- Deliveries in either order (§3); cart push only after both, so the
  cart can never arrive home before supper does.
- Dropping or leaving the pot anywhere returns it to Alba's kitchen
  (`pot=kitchen`), never deletes it, and never fails an objective.
  Dashing is disabled while carrying; combat while carrying is
  allowed and never spills or destroys the pot.
- Leaving the region, resting, or advancing the main story past the
  intended window never expires, deletes, or re-locks the quest or
  its reward; state persists and the last completed objective resumes
  only under that window's authorised aged pass — Ch.1 lines retire.
- Abandoning at any point (§5) leaves every prop and household in a
  sane state: pot in kitchen, cart where it was, delivered doors fed.

## 10. Localisation

- Every player-facing string above carries a stable ID
  (`dlg_…`, `bark_…`, `jrnl_…`, `obj_…`, `rwd_…`, all under the
  `sq_west_second_bowl` slug). IDs are never reused; a source-text
  change re-flags that ID's translations.
- Lengths: the Chars column is the English source length including
  spaces and punctuation; +30% loc is the expansion budget
  (ceil(chars × 1.3)), matching `chapter1-world-text.md` practice.
- Budget: dialogue/bark strings ≤100 chars (warn >90); journal
  objectives short enough that +30% still fits the journal line pair.
  Longest strings are the journal completion line and the codex body,
  both read in a panel, not a dialogue box — flagged rather than
  shortened.
- No concatenated fragments, no placeholders, no plural/gender
  variables: every string is a whole sentence a translator can reorder
  freely. Speaker labels (Alba / Repairer / Trader / Elyra) are UI
  metadata, not part of the string. "Child" is Alba's fixed address
  for Elyra and should be translated as one consistent term of warmth,
  never as a label or title.
- Names kept untranslated: Alba, Elyra, Briarford, Millow. Role
  speakers stay role labels in every locale — no locale may invent a
  name for the repairer family or the trader.

## 11. Canon check and changes

- **Canon changes proposed: none.** Every beat, person, place, flag,
  reward, and the completion journal line is corrected per README canon record;
  this pack adds dialogue, barks, staging, and implementation detail
  inside that frame only.
- **Guarded-reveal check:** no line confirms or hints at any guarded
  truth — nothing about who made Elyra or why, no god's plans or
  secret protection, no accusation treated as fact, no later-chapter
  loss, and no reference to death returning Elyra anywhere. Alba
  deflects by feeding, exactly as her voice card requires; the
  repairer family and trader are ordinary neighbours whose nature is
  never explained or remarked on.
- **Assumptions (staging only, flagged, not canon):** (1) the trader
  mends the cart wheel while eating, which is why the push follows
  both deliveries; (2) the repairer family walks to Briarford for the
  completion meal; (3) deliveries may be done in either order. Any of
  these can be cut in implementation without touching canon, flags,
  or rewards.
- **D-X1 decided (studio):** opens Ch.1 after first meal; integrator
  applies the exact world-text/roadmap/lore edits in pack README.
- **Ageing gate (Cycle 4):** every dialogue/bark/journal line here is
  `play_window: ch1`. Table/cart/placements persist after completion
  in any window, but no Ch.1 line plays in Ch.2+ — neither on late
  completion nor on late revisit after an early completion. Incomplete
  at Ch.1 close: state persists, completion waits for that chapter's
  authorised aged pass. No later-window lines drafted here.
- **Speaking ledger (Cycle 4):** Alba (§24.10) + Repairer (new #1) +
  Trader (new #2) = Ch.1 cap 2/2 full. No second repairer speaker
  (family present, silent), no repairer/trader barks, no ambient
  roles. Mini voice cards in pack README; integrator appends them to
  `voice-cards-core.md` before dialogue is final.
