# Eclipsia — Chapter 1 West lore pack: barks, signs/graves/notices, codex (Cycle 3 resume, corrected candidate)

Writer-lore maker, Studio Cycle 3, Chapter 1 only. Text only; nothing
here is integrated, and no existing file is edited by this pack.
Companion to `content/dialogue/chapter1-world-text.md` (existing IDs
there stay authoritative until an integrator deliberately adopts a
polish line below, which re-flags that ID's translations).

**Canon changes: NONE.** No new named characters (roles only), no new
settlements, factions, species facts, or story beats. Ambient props
(ford rope, herb racks, warning stakes) are cuttable small-detail
flavour inside delegated scope, not canon: cutting any of them changes
nothing in the story. If QC reads any line as implying a canon fact
beyond the sources, cut the line rather than canonising it.

**Guardrails applied to every player-facing string below**

- Hint tier only. No guarded reveal: nothing about who made Elyra or
  why, nothing about the nature of what lies outside the world,
  nothing about secret protection, nothing about future deaths or
  future accusations, and Maren is never written as knowing more than
  a suspicion (he does not speak in this pack at all).
- No return-from-death references, in any wording. Sanctuaries are
  places to rest; that is all any string here says.
- Elyra's crystals are white; corruption is purple and distinct from
  them. Corruption is described only as villagers observe it.
- No gear, rarity, loot, or rewards of any kind. Barks grant nothing.
  Notices activate nothing. Codex entries are knowledge
  only.
- Grave names stay partial. Nothing explains the battlefield's true
  history or the soldier ring. Blame, where villagers voice it at all,
  stays contradictory and partial.
- The journal/codex knows no more than Elyra does at its unlock gate.

## Phase gates (out-of-order safety)

Open-world arrival order is not assumed. Every string carries one
gate; integrators must not show a string before its gate, and a bark
pool must never mix pre- and post-boss lines for the same role in one
visit.

| Gate | Meaning |
|---|---|
| `any` | Safe on any first arrival, including before the meet with Nia and Maren. Names no person Elyra has not met, assumes no boss, meal, or naming beat. |
| `pre-boss` | `remnant_broken` is false. The causeway remnant still holds the road; villagers speak accordingly. |
| `post-boss` | `remnant_broken` is true. Says nothing about the meal or chapter close, which are separate beats. |
| `after-meet` | `meet_nia_maren` done. May name Nia, Maren, or Alba. |
| `after-meal` | First meal done. May refer to Elyra by name and to having eaten. |

Two standing cautions: (1) post-boss is not post-meal — a player may
break the remnant and wander before eating, so post-boss lines never
mention the meal; (2) Veywatch lines are spoken at the road/gate and
must never read as permission to enter the post in Chapter 1.

Voice separation, per the dialogue-detail blind test: Briarford speaks
in food, ford, and weather; Millow in grain, herbs, and prices;
Veywatch in short formal orders; the graves in quiet work-talk; the
corruption front in wary observation. If a line could move between
settlements unnoticed, it failed and should be rewritten.

---

## 1. NPC barks (38)

Ambient one-liners, roles only. None is a quest offer and none requires a reply. (Per D-X1 the one
Chapter 1 side quest, `sq_west_second_bowl`, is offered by Alba in
dialogue after the first meal — never by a bark or notice.) Rotate within a
gate pool; do not repeat the same bark twice in one visit.

### Briarford (10) — warm, practical; grief held alongside supper

| ID | Role | Gate | Player-facing text |
|---|---|---|---|
| `bark_ch1_briar_01` | ford-keeper | any | Mind the middle stones. The ford lies about its depth. |
| `bark_ch1_briar_02` | orchard hand | any | Take windfalls if you're hungry. Leave the branches be. |
| `bark_ch1_briar_03` | repairer (artificial being) | any | Cart, kettle, gate hinge — if it squeaks, I can mend it. |
| `bark_ch1_briar_04` | trader (beastfolk, passing through) | any | Briarford soup, Millow grain, road dust. A fair trade all round. |
| `bark_ch1_briar_05` | ford-keeper | pre-boss | Causeway's shut while that banner-thing stands on it. Ford's your road. |
| `bark_ch1_briar_06` | soup-server | pre-boss | Travellers come round by the ford now. More bowls, same pot. |
| `bark_ch1_briar_07` | orchard hand | pre-boss | Hear that clanking past the field? We work louder. It helps. |
| `bark_ch1_briar_08` | ford-keeper | post-boss | Causeway's open. First cart over gets my good rope, not the frayed one. |
| `bark_ch1_briar_09` | soup-server | post-boss | Road's open and the pot's still on. Some days that's the whole sermon. |
| `bark_ch1_briar_10` | orchard hand | post-boss | Quiet from the field today. The trees noticed before we did. |

### Millow (8) — grain, herbs, mending; blunt about prices

| ID | Role | Gate | Player-facing text |
|---|---|---|---|
| `bark_ch1_millow_01` | grain-weigher | any | Grain's honest weight here. Maps and promises weigh nothing. |
| `bark_ch1_millow_02` | herb-dryer | any | Bitter leaves on the racks, sweet ones in the pot. Don't swap them. |
| `bark_ch1_millow_03` | mender | any | I mend cloth, not armour. Cloth stays mended. |
| `bark_ch1_millow_04` | cart-driver | any | Briarford eats what we grow. We eat what Briarford cooks. Fair. |
| `bark_ch1_millow_05` | grain-weigher | pre-boss | Causeway shut means the long lane and double harness. Grain still moves. |
| `bark_ch1_millow_06` | herb-dryer | pre-boss | Herb run goes by the ford now. Longer walk, same basket. |
| `bark_ch1_millow_07` | cart-driver | post-boss | Causeway open? Then my axle owes the ford an apology. |
| `bark_ch1_millow_08` | mender | post-boss | Road's open, hems still torn. Some work never runs out. |

### Veywatch Post (8) — orders and doubt, spoken at the road/gate

The post is a church scout waystation, not evil. Lines are formal and
short; doubt shows as procedure followed a little too carefully, never
as a speech. No line hints at any future hunt or accusation.

| ID | Role | Gate | Player-facing text |
|---|---|---|---|
| `bark_ch1_vey_01` | gate scout | any | Travellers report at the gate. Name, road, business. |
| `bark_ch1_vey_02` | gate scout | any | The post is closed to visitors. The road is open. Keep to it. |
| `bark_ch1_vey_03` | road scout | any | Pools past the stakes are not our watch. We mark them. That's all. |
| `bark_ch1_vey_04` | road scout | any | Orders say log every traveller. So. Logged. Move along kindly. |
| `bark_ch1_vey_05` | gate scout | pre-boss | Causeway remnant holds the stones. Our report says so. Twice. |
| `bark_ch1_vey_06` | road scout | pre-boss | We do not engage the banner-thing. We watch it. Watching is the order. |
| `bark_ch1_vey_07` | gate scout | post-boss | Causeway reported clear. Report amended. The road is yours. |
| `bark_ch1_vey_08` | road scout | post-boss | Someone broke the remnant. The log has a line for that now. |

### Grave rows (6) — quiet work-talk; names stay partial

| ID | Role | Gate | Player-facing text |
|---|---|---|---|
| `bark_ch1_grave_01` | grave-tender | any | We cut the grass, not the stones. The stones say enough. |
| `bark_ch1_grave_02` | grave-tender | any | Flowers on one row means someone still walks here. Good. |
| `bark_ch1_grave_03` | visitor | any | I read the half-names aloud. It feels less like leaving. |
| `bark_ch1_grave_04` | grave-tender | pre-boss | Clanking from the causeway again. The rows don't flinch. We do. |
| `bark_ch1_grave_05` | visitor | post-boss | Quieter today. I brought flowers for the row with none. |
| `bark_ch1_grave_06` | grave-tender | post-boss | Road's open, rows stay. Some things we keep either way. |

### Corruption front (6) — wary observation at the safe edge

Spoken from the road/stakes, never from inside a pool. Villagers
describe only what they see; nobody explains what corruption is.

| ID | Role | Gate | Player-facing text |
|---|---|---|---|
| `bark_ch1_front_01` | road warden | any | Stakes mark where the purple stops. This season, anyway. |
| `bark_ch1_front_02` | scavenger | any | Nothing worth taking past the stakes. I checked. Once. |
| `bark_ch1_front_03` | road warden | any | Stakes moved twice this year. The purple did not ask. |
| `bark_ch1_front_04` | scavenger | pre-boss | Remnant on the causeway, pools on the lane. The West keeps its doors. |
| `bark_ch1_front_05` | road warden | post-boss | Causeway clear, pools still here. One door open is not spring. |
| `bark_ch1_front_06` | scavenger | post-boss | Banner-thing's broken and the purple didn't blink. Noted. |

---

## 2. Signs, graves, notices — polish and new (19)

### Polish proposals for existing IDs (4; adopt or keep original)

Most existing world text needs no change and is deliberately left
alone. These four are clarity/voice only; adopting one re-flags that
ID's translations, so an integrator may reasonably keep the original.

| ID | Current | Proposed | Why |
|---|---|---|---|
| `env_ch1_sign_causeway` | SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD CLOSED. | SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD: NO PASSAGE. | Matches the Aldenmere gate sign's wording, so the diegetic gate reads as one consistent rule. |
| `env_ch1_sign_veywatch` | VEYWATCH POST. TRAVELLERS REPORT AT THE GATE. | VEYWATCH POST. TRAVELLERS REPORT AT THE GATE. NO ENTRY WITHOUT ORDERS. | Closes the early-arrival ambiguity: reporting is not entering. |
| `env_ch1_notice_01` | HERB RUN TO MILLOW: TWO HANDS, ONE BASKET, HOME BY DARK. | Keep as is. | Already phase-gated after the meet in world text; voice is right. Listed so QC knows it was reviewed, not missed. |
| `env_ch1_grave_03` | THE REST OF THIS NAME IS UNDER THE MOSS. | Keep as is. | Partial-name rule at its cleanest; do not polish into explanation. |

### New signs (5, all `any`-gate)

| ID | Where | Player-facing text |
|---|---|---|
| `env_ch1_sign_ford_depth` | Briarford ford, depth post | FORD: KNEE-DEEP IS A LIE AFTER RAIN. USE THE ROPE. |
| `env_ch1_sign_orchard` | Briarford orchard rows | ORCHARD. WINDFALLS FREE. BRANCHES ARE NOT. |
| `env_ch1_sign_millow_racks` | Millow herb racks | HERB RACKS. BITTER LEAVES DRY HERE. DO NOT TASTE. |
| `env_ch1_sign_front_stakes` | Corruption-front stake line | STAKES MARK THE POOLS. BEYOND THEM, NO ROAD. |
| `env_ch1_sign_grave_rows` | Grave rows entry | GRAVE ROWS. WALK SOFTLY. LEAVE NAMES AS FOUND. |

### New grave stones (3, all `any`-gate; names partial, roles remembered)

| ID | Where | Player-facing text |
|---|---|---|
| `env_ch1_grave_04` | grave row · legible stone | — WHO KEPT THE FORD ROPE, AND NEVER LET GO FIRST. |
| `env_ch1_grave_05` | grave row · legible stone | — WHO COOKED FOR THE WHOLE ROW, AND ATE LAST. |
| `env_ch1_grave_06` | grave row · weathered stone | THIS STONE WAS READ OFTEN. THE LETTERS WORE KIND. |

### New notices (7; none activates anything in Chapter 1)

| ID | Where / gate | Player-facing text |
|---|---|---|
| `env_ch1_notice_05` | Briarford board · any | FORD ROPE REPLACED. THANK WHOEVER. USE IT. |
| `env_ch1_notice_06` | Briarford board · any | ORCHARD LADDER MISSING ONE RUNG. CLIMB LIKE IT. |
| `env_ch1_notice_07` | Briarford board · after-meal | SOUP POT SCRUBBED. SECOND HELPINGS ARE NOT A DEBT. |
| `env_ch1_notice_08` | Millow board · any | GRAIN WEIGHED FAIR. ARGUE WITH THE SCALES, NOT THE WEIGHER. |
| `env_ch1_notice_09` | Millow board · any | MENDING LEFT OVERNIGHT IS MENDING DONE. PAY IN BREAD. |
| `env_ch1_notice_10` | Veywatch road board · any | ROAD REPORTS AT THE GATE. POOLS MARKED, NOT CROSSED. |
| `env_ch1_notice_11` | Veywatch road board · post-boss | CAUSEWAY CLEAR. REPORTS STILL REQUIRED. — THE POST |

Note on `env_ch1_notice_07` (gate fixed D-L1, Cycle 3 resume): gated
`after-meal`, never `after-meet` — it must not show before Elyra has
eaten. "Second helpings" is flavour at Alba's table, not a quest hook;
it is not wired to `sq_west_second_bowl` (which, per studio decision
D-X1, does open in Chapter 1 after the first meal — see pack README).
The notice stays true whether that quest is unoffered, active, or done.

---

## 3. Codex entries (6)

Knowledge only, in Elyra's plain journal register: what she saw, then
what she is learning it means. Unlock gates follow world text's rule
that entering a place early unlocks nothing by itself.

| ID | Title | Unlock gate | Player-facing text |
|---|---|---|---|
| `codex_ch1_west_road` | The West Road | Reaching the causeway sign | Marble ruins, navy banners, grass through cracked stone. People still live among the remains, and cook, and mend, and bury. The road remembers a war. The villages remember supper. |
| `codex_ch1_briarford` | Briarford | after-meal | A village by a shallow ford. Bread, herb soup, a register of ordinary names. People here ask before taking, and feed travellers before asking. |
| `codex_ch1_millow` | Millow | Entering Millow after-meet | Grain, herbs, mending. Millow feeds Briarford; Briarford cooks for Millow. Prices are plain and maps are not trusted. |
| `codex_ch1_veywatch` | Veywatch Post | Seeing the post from the road | A small scout waystation. Travellers report at the gate and do not enter. The scouts log the road, mark the pools, and follow their orders carefully. |
| `codex_ch1_pools` | The Purple Pools | First pool-edge interact | Purple, still, and wrong. They do not reflect the sky. Villagers stake where the pools stop and do not cross. Nobody here explains them. |
| `codex_ch1_grave_rows` | The Grave Rows | First grave interact | Rows of stones with half-names. Banner-menders, water-carriers, cooks. Someone still leaves flowers. The rest of the names is under the moss. |

Deliberately not written: a sanctuary codex entry. Rest is already
taught by the shrine plaque and the meal beat, and a codex entry
invites explaining what sanctuaries *do*, which is exactly the
explanation Chapter 1 must not give. Add one only with a canon/QC
decision, not as flavour.

---

## Counts and integration notes

- Barks: 38 (Briarford 10, Millow 8, Veywatch 8, grave rows 6,
  corruption front 6). Gates: 18 `any`, 9 `pre-boss`, 11 `post-boss`.
- Signs/graves/notices: 19 rows (4 polish reviews of existing IDs,
  of which 2 propose a change and 2 recommend keeping; 5 new signs,
  3 new grave stones, 7 new notices).
- Codex: 6 entries.
- All bark/sign/notice strings are single lines under 100 characters;
  codex entries are two-to-three short sentences. No concatenated
  fragments, no placeholders, so no plural/placeholder localisation
  surface. IDs follow the existing `bark_/env_/codex_ch1_` scheme and
  do not reuse any ID in `chapter1-world-text.md`.

Risks for QC/integrator:

1. **Early arrival naming.** `any`-gate lines name no person; the
   `after-meal` notice (`env_ch1_notice_07`) and codex entry must keep
   their gates or they leak the meal beat early.
2. **Post-boss ≠ post-meal.** Post-boss pools must not be merged with
   meal/close staging; a player who breaks the remnant and leaves
   should still hear a village that has not fed Elyra yet.
3. **Veywatch entry.** Gate barks, the polished sign, and notices all
   say report-don't-enter; staging must match, or text and collision
   will contradict each other.
4. **Notice-board quest implication.** Notices are ordinary life, not
   offers. If UI styling makes them look like quest markers, the text
   will be blamed for a promise it never made.
5. **Bark fatigue.** 38 lines across five pools is enough for Chapter
   1 revisits only if rotation avoids same-visit repeats; a single
   repeated line will read as a bug, not as character.
