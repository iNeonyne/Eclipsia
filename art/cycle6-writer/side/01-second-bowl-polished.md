# sq_west_second_bowl — The Second Bowl (Cycle 6 polish, candidate)

> Base: Cycle 4 `03-side-quest-second-bowl.md` with Cycle 5 deltas
> applied, plus the Cycle 6 deltas in §2. All other lines carried
> verbatim. Every string: `play_window: ch1`. Text only, no voice.
> Tomas Reed and Captain Vey do not speak, appear or get named in
> any player-facing string below. No new named characters, places,
> factions, reveals or beats; no canon change proposed.

## 1. Quest at a glance

| Field | Value |
|---|---|
| Quest ID | `sq_west_second_bowl` |
| Giver | Sister Alba, Briarford kitchen |
| Opens | Ch.1, after `flag_first_meal_done` + `flag_region_west_open` (both required; nothing else gates the offer) |
| Reason | Supper tonight: the Millow cart is stuck at the ford, two households will miss Alba's soup. No timer; the game never punishes slowness, nobody starves while deferred/abandoned (neighbours feed both doors). |
| Verbs | walk, carry, deliver, listen, help push, sit/eat, interact. Dash disabled while carrying the pot. |
| Shards (§32 staging) | Elyra's white shards orbit her while her hands carry the pot; no line has her grip, draw or sheathe a weapon. If remnants press on the road, Dual Blades is separated white shards floating at her hands, never a solid blade — combat confirmation of carry-state fighting is integrator-owned, no number set here. |
| Visible change | Shared table outside Alba's kitchen, set and staying set; trader's cart parked beside it; repairer family eating there (silent placement). |
| Reward | Knowledge + world change only (§7). |
| Fail state | None. Abandon/re-accept always allowed (§5). |

**Scene brief (designer only, never player-facing).** Surface: get
supper to two households. Hidden: Alba is making a place where Elyra
is one of the people who feeds, not only the one who was fed. Unsaid
sentence: *"You belong at this table."* Its vocabulary (belong, home,
family, stay) is banned from **Alba's** lines in this quest; meaning
leaks through behaviour — a second bowl set for Elyra without
comment, and she sits. (Cycle 6 removes the last Alba "home" lines;
see deltas 3 and 9. The §31 journal completion line is Elyra's, not Alba's,
and stands verbatim.)

**Voices.** Alba: hunger/cold hands first, "child", short care
imperatives + one softening clause; food/fire/door/bowl words; never
preaches, never explains a god, never labels Elyra. Elyra: plain,
literal, short; records what she saw. Repairer: hands/tools/mending,
care as fixing, bowl before names. Trader: road/weather/cart, care
as making room, eating before wheel. No two voices swappable.

## 2. Cycle 6 deltas (9; IDs/speakers/gates unchanged)

| ID | Before (Cycle 4/5) | Cycle 6 | Why |
|---|---|---|---|
| `dlg_sq_west_second_bowl_millow_05` Elyra | Elyra. The cart is stuck at the ford. | Elyra. Alba sent me to two doors. | Order bug: if ford delivered first, the wheel may already be mended — "is stuck" is stale/false. New line true in both orders. |
| `dlg_sq_west_second_bowl_millow_06` Repairer | Wheel again. Trader will mend it eating. | Wheel again. Eating first, with that one. | Same order bug + future prediction. Character knowledge of a habit, true before or after the ford delivery. |
| `dlg_sq_west_second_bowl_prog_02a` Alba | Both fed. Now bring that cart home. | Both fed. Cart next, if the wheel held. | Alba has not seen the mended wheel; also removes banned unsaid-vocab "home" from an Alba line. |
| `bark_sq_west_second_bowl_alba_post_02` Alba | Bowl's washed, child. It will be out again tomorrow. | Bowl's washed, child. It stays where hands find it. | "Tomorrow" ages past `play_window: ch1` if completed near chapter close; new line is present-tense and window-safe. |
| `bark_sq_west_second_bowl_alba_pre_01` Alba | Knock twice, child. Kettle's always on. | Knock twice, child. Kettle's on. | "Always" generalises beyond anything witnessed in Ch.1. |
| `rwd_sq_west_second_bowl_codex_body` | Bread, herbs, water, patience. Alba measures nothing and feeds everyone. Names of travellers fill the margins. Theology nowhere. | Bread, herbs, water, patience. Alba measures nothing. Names fill the margins. No sermon in it. | "Feeds everyone" is unwitnessed generalisation; the note itself is what Elyra can see at unlock. |
| `dlg_sq_west_second_bowl_offer_07` Alba | You cross it easier than anyone. | You cross it easier than I can. | Superlative over everyone is knowledge Alba cannot have; comparison to herself is hers to make. |
| `dlg_sq_west_second_bowl_offer_02` Elyra | I ate at your table. I remember how. | I ate here. I remember. | "Remember how" (how to eat) is a beat the scene does not need; literal-first-person, same fact. |
| `bark_sq_west_second_bowl_alba_active_02` Alba | Cart comes home when it is fed, child. (Cycle 5) | Cart rolls back when it is fed, child. | Cycle 5 fixed the future-knowledge but left banned unsaid-vocab "home" in an Alba line; food-first meaning kept. |

Cycle 5 delta already applied below and not re-listed as new:
`offer_08` "Two bowls. Then we push the cart home." (plan, not
future knowledge; "home" is Elyra's word here, not Alba's).

## 3. Objectives (designer truth vs journal text)

Journal reveals one stage at a time; objectives 1–2 are both known
at accept because Alba names both doors in the offer; 3 appears only
after both deliveries; 4 only after `cart_home`, when Elyra has
seen the set table. Accept title `jrnl_sq_west_second_bowl_title_accept`
= "Alba's Pot"; it becomes "The Second Bowl" only on completion,
when she has seen the second bowl set. Deliveries in either order.

| # | Designer objective (not shipped) | Done when | Journal ID | Journal text |
|---|---|---|---|---|
| 0 | Take the pot from the kitchen | Interact; `pot=carried`, dash off; dropping/leaving returns pot to kitchen, never deletes it | `obj_sq_west_second_bowl_00_pot` | Take Alba's pot. |
| 1 | Deliver to repairer family, Millow | Door interact carrying pot, play §4.3; `delivered_millow` | `obj_sq_west_second_bowl_01_millow` | Carry a bowl to the repairers at Millow. |
| 2 | Deliver to trader, ford camp | Camp interact carrying pot, play §4.4; `delivered_ford` | `obj_sq_west_second_bowl_02_ford` | Carry a bowl to the trader at the ford. |
| 3 | Push mended cart to Briarford | Both deliveries done; push interact, escort pace, no timer/fail, remnants do not target cart; `cart_home` | `obj_sq_west_second_bowl_03_cart` | Push the cart back to Briarford. |
| 4 | Sit and eat at shared table | Interact with set place, §4.6 scene (skippable after first viewing); `state=complete` + reward | `obj_sq_west_second_bowl_04_sit` | Sit and eat. |

State saved by quest ID, never by streaming cell:
`state ∈ {not_offered, offered, active, abandoned, complete}`,
`objective_index` 0–4, `delivered_millow`, `delivered_ford`,
`cart_home`, `pot ∈ {kitchen, carried, returned}`. Completion sets
`state_sq_west_second_bowl_complete`, persisting table, cart parking
and family placement across cell reload, rest and re-entry; reload
never resurrects the request, errand or reward. Downstream: this
completion is one of two prerequisites of the Ch.2+ Tomas quest
(other: `flag_west_aldenmere_outer_open`) — named here for the DAG
only, never in player-facing Ch.1 text. This quest gates no
main-story beat.

## 4. Dialogue (all `play_window: ch1`)

Stage directions in [brackets] are not spoken/localised. Choices
change flavour only, never outcome.

### 4.1 Offer (Alba, kitchen; first talk after prerequisites)

| ID | Speaker | Text |
|---|---|---|
| `dlg_sq_west_second_bowl_offer_01` | Alba | Hands cold again, child? Sit a moment. |
| `dlg_sq_west_second_bowl_offer_02` | Elyra | I ate here. I remember. |
| `dlg_sq_west_second_bowl_offer_03` | Alba | Good. Then carry this pot for me. |
| `dlg_sq_west_second_bowl_offer_04` | Alba | Cart's stuck at the ford again. |
| `dlg_sq_west_second_bowl_offer_05` | Alba | Millow repairers miss supper. Trader too. |
| `dlg_sq_west_second_bowl_offer_06` | Alba | Road's rough past the stones, child. |
| `dlg_sq_west_second_bowl_offer_07` | Alba | You cross it easier than I can. |
| `dlg_sq_west_second_bowl_offer_08` | Elyra | Two bowls. Then we push the cart home. |
| `dlg_sq_west_second_bowl_offer_09` | Alba | That's it. Mind the pot stays level. |
| `dlg_sq_west_second_bowl_choice_accept` | Elyra (choice) | I will carry it. |
| `dlg_sq_west_second_bowl_choice_defer` | Elyra (choice) | Not yet. |
| `dlg_sq_west_second_bowl_accept_01` | Alba | Knew you would. Pot's by the fire. |
| `dlg_sq_west_second_bowl_defer_01` | Alba | Soup keeps, child. So does the asking. |

Accept → `state=active`, objective 0. Defer → `state=offered`,
re-offered short-form (§4.2), never with pressure.

### 4.2 Progress talks (Alba; once per talk, rotate §6 barks between)

| ID | When | Speaker | Text |
|---|---|---|---|
| `dlg_sq_west_second_bowl_reoffer_01` | offered, talk again | Alba | Pot's still warm, child. Two doors waiting. |
| `dlg_sq_west_second_bowl_prog_00a` | active, no delivery, pot carried | Alba | Level, child. Soup first, questions after. |
| `dlg_sq_west_second_bowl_prog_00b` | active, no delivery, pot in kitchen | Alba | Pot's by the fire when you're ready. |
| `dlg_sq_west_second_bowl_prog_01a` | one delivery done | Alba | One door fed. One still waiting, child. |
| `dlg_sq_west_second_bowl_prog_01b` | one delivery done, reply | Elyra | The pot is lighter. I will finish. |
| `dlg_sq_west_second_bowl_prog_02a` | both done, cart not home | Alba | Both fed. Cart next, if the wheel held. |
| `dlg_sq_west_second_bowl_prog_03a` | cart home, not yet sat | Alba | Table's set, child. Your bowl too. |

`prog_03a` is the first line that may mention Elyra's bowl: by then
she is standing in Briarford and can see the set table — witnessed,
not foretold. No earlier line mentions a second bowl, a shared
table, or sitting to eat.

### 4.3 Delivery — repairer family, Millow

[Door opens as Elyra reaches it; mended hinge, a tool set down.
Nobody asks who she is before the bowl is in hand. Family present,
silent — no second repairer speaker.]

| ID | Speaker | Text |
|---|---|---|
| `dlg_sq_west_second_bowl_millow_01` | Repairer | Mind the step. Hinge is new. |
| `dlg_sq_west_second_bowl_millow_02` | Elyra | Alba sent soup. It is still warm. |
| `dlg_sq_west_second_bowl_millow_03` | Repairer | Alba remembers everyone. Come in, then. |
| `dlg_sq_west_second_bowl_millow_04` | Repairer | Bowl first. Names after, if you like. |
| `dlg_sq_west_second_bowl_millow_05` | Elyra | Elyra. Alba sent me to two doors. |
| `dlg_sq_west_second_bowl_millow_06` | Repairer | Wheel again. Eating first, with that one. |

Sets `delivered_millow`. Ordinary neighbours: no line explains what
the family is, Elyra asks nothing about it. Lines are true in
either delivery order (Cycle 6 deltas 1–2). "Alba remembers
everyone" is the repairer's belief about Alba, spoken as character
voice, not a journal/codex fact — retained deliberately.

### 4.4 Delivery — trader, ford camp

[Wheel off, tools in a row, fire small and careful. The trader
makes room on the log before taking the bowl.]

| ID | Speaker | Text |
|---|---|---|
| `dlg_sq_west_second_bowl_ford_01` | Trader | Cart's stuck, friend. Ford's shallow, though. |
| `dlg_sq_west_second_bowl_ford_02` | Elyra | Alba sent soup. For you. |
| `dlg_sq_west_second_bowl_ford_03` | Trader | Then Alba's road is never shut. Sit. |
| `dlg_sq_west_second_bowl_ford_04` | Elyra | The cart. Can it move tonight? |
| `dlg_sq_west_second_bowl_ford_05` | Trader | Eating first. Wheel after. Then we push. |

Sets `delivered_ford`. True in either order. If Millow is still
undelivered, the wheel is mended while Elyra finishes that delivery;
objective 3 unlocks only when both are done, so the cart can never
arrive before supper does.

### 4.5 Cart push (ford → Briarford)

| ID | When | Speaker | Text |
|---|---|---|---|
| `dlg_sq_west_second_bowl_cart_01` | push begins | Trader | Shoulder here. Slow over the stones. |
| `dlg_sq_west_second_bowl_cart_02` | halfway, optional | Elyra | It is heavy. That seems correct. |
| `dlg_sq_west_second_bowl_cart_03` | cart parks | Trader | There. Alba's wall, Alba's table. |

Stopping, leaving or fighting pauses the push; the cart waits where
it stopped, is never destroyed, never blocks the road. `cart_03`
names the table only once it is in sight at Briarford.

### 4.6 Complete — sit and eat (shared table)

[Table already out: bowls for the family, the trader, Alba — and a
second bowl at Elyra's place, without comment. Family has walked
over; cart parked beside the kitchen. Short, skippable after first
viewing.]

| ID | Speaker | Text |
|---|---|---|
| `dlg_sq_west_second_bowl_done_01` | Alba | Sit, child. Yours is the full one. |
| `dlg_sq_west_second_bowl_done_02` | Repairer | Hinge held. So did the soup. |
| `dlg_sq_west_second_bowl_done_03` | Trader | Road's open when the table is. |
| `dlg_sq_west_second_bowl_done_04` | Elyra | I carried it. Now I am eating it. |
| `dlg_sq_west_second_bowl_done_05` | Alba | That's supper, child. Eat while it's warm. |

On scene end: `state=complete`, completion state set, reward (§7),
journal completion line (§6) written. Sitting again later (Ch.1) is
a free interact: no reward, no repeated scene.

## 5. Abandon and re-accept

Abandon is a journal action, acknowledged by Alba on next talk (or
at once at the kitchen). Pot returns to kitchen; delivered flags and
objective index kept; neighbours feed both doors meanwhile, so no
line implies anyone went hungry because Elyra stopped.

| ID | When | Speaker | Text |
|---|---|---|---|
| `dlg_sq_west_second_bowl_abandon_00` | abandoned, no delivery | Alba | Soup keeps, child. So does the invitation. |
| `dlg_sq_west_second_bowl_abandon_01` | abandoned, one delivery | Alba | One door remembers you. Other can wait. |
| `dlg_sq_west_second_bowl_abandon_02` | abandoned, both done | Alba | Fed is fed. Cart will keep, child. |
| `dlg_sq_west_second_bowl_reaccept_00` | re-accept, no delivery | Alba | Pot's warm again. Two doors, child. |
| `dlg_sq_west_second_bowl_reaccept_01` | re-accept, one delivery | Alba | Fresh pot. One door still waiting. |
| `dlg_sq_west_second_bowl_reaccept_02` | re-accept, both done | Alba | Just the cart now. Shoulder ready? |
| `dlg_sq_west_second_bowl_reaccept_03` | re-accept, cart home | Alba | Table never got cleared, child. Sit. |

Re-accept reuses the §4.1 choice pair and resumes at the last
completed objective with a fresh pot. Leaving Briarford mid-quest
within Ch.1 never expires it; leaving past Ch.1 close keeps state
but retires every line here (§31.3).

## 6. Barks and journal

Barks: ambient, one line, never quest-critical; rotate in pool,
never same line twice in a row per speaker. Only Alba/Elyra bark —
Repairer/Trader speak in quest scenes only, no bark arc. Every bark
gated on state/phase **and** `play_window: ch1` (play time, not
completion time: a Ch.1 completion revisited in Ch.2+ plays none of
these).

| ID | Speaker / gate | Text |
|---|---|---|
| `bark_sq_west_second_bowl_alba_pre_01` | Alba, after-meal, before offer, ch1 | Knock twice, child. Kettle's on. |
| `bark_sq_west_second_bowl_alba_pre_02` | Alba, after-meal, before offer, ch1 | Kettle's on, child. Sit if the road let you. |
| `bark_sq_west_second_bowl_alba_active_01` | Alba, state=active, ch1 | Level pot, warm doors. That's all. |
| `bark_sq_west_second_bowl_alba_active_02` | Alba, state=active, ch1 | Cart rolls back when it is fed, child. |
| `bark_sq_west_second_bowl_alba_return` | Alba, active/abandoned, return within ch1 | Road kept you, child. Soup kept too. |
| `bark_sq_west_second_bowl_alba_post_01` | Alba, complete, at table, ch1 play only | Table's set for whoever's road-worn. |
| `bark_sq_west_second_bowl_alba_post_02` | Alba, complete, at table, ch1 play only | Bowl's washed, child. It stays where hands find it. |
| `bark_sq_west_second_bowl_elyra_pot` | Elyra, idle, pot=carried, rare, ch1 | Warm. Heavy. Do not spill it. |

Pre-offer barks are `after-meal` gated, so "child"/eating language
can never play before naming and the first meal. No bark offers,
activates or advances the quest; the offer is dialogue only.

Journal (Elyra's voice; written on its event, never before; knows
no more than she does at that moment; each delivery line true in
either order):

| ID | Written when | Text |
|---|---|---|
| `jrnl_sq_west_second_bowl_title_accept` | accept | Alba's Pot |
| `jrnl_sq_west_second_bowl_title_complete` | complete | The Second Bowl |
| `jrnl_sq_west_second_bowl_accept` | accept | Alba asked me to carry soup to two doors. The cart is stuck. I said yes. |
| `jrnl_sq_west_second_bowl_millow` | Millow delivery | The repairers opened the door as I reached it. Bowl first, they said. Names after. I gave mine. |
| `jrnl_sq_west_second_bowl_ford` | ford delivery | The trader made room on the log first. Then eating. The wheel could wait. |
| `jrnl_sq_west_second_bowl_cart` | cart home | We pushed the cart to Briarford. Nobody hurried. It arrived anyway. |
| `jrnl_sq_west_second_bowl_abandon` | abandon | I put the pot down. The pot is back in Alba's kitchen. |
| `jrnl_sq_west_second_bowl_complete` | complete | Alba fed me before she knew whether I would stay. I carried food to two doors. The pot was heavy. That seemed correct. |

The completion line is §31.4 verbatim (naming precedes the meal, so
no "before she knew my name" wording anywhere). The accept line's
"cart is stuck" records what Alba told her in the offer she just
heard — attributed by the sentence before it, not witnessed fact
claimed early. The abandon line quotes nobody. The ford line
claims no gender and no wheel-mending Elyra may not have witnessed.

## 7. Reward (knowledge + world only)

| ID | Kind | Player-facing text |
|---|---|---|
| `rwd_sq_west_second_bowl_codex_title` | codex `codex_west_alba_soup` title | Alba's Soup — Kitchen Note |
| `rwd_sq_west_second_bowl_codex_body` | codex body | Bread, herbs, water, patience. Alba measures nothing. Names fill the margins. No sermon in it. |
| `rwd_sq_west_second_bowl_world` | world-change toast | The shared table stays set outside Alba's kitchen. |

Granted once, on §4.6 scene end only — never on accept, delivery or
cart-home. No gear, currency, crystal material, consumable, buff,
crafting recipe, stat or element change. `codex_west_alba_soup` is
distinct from the spine item `item_ch1_soup_recipe` (first meal);
this quest never re-grants or re-locks it. Unlocked codex stays
readable after Ch.1 as past-tense historical journal; if the quest
is incomplete at Ch.1 close the codex cannot unlock late with this
text (§31.3). The toast is the reward's only UI announcement; no
fanfare text beyond it.
