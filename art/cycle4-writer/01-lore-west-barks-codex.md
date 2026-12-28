# Eclipsia — Chapter 1 West lore pack: signs/graves/notices/codex (Cycle 4, corrected candidate)

Writer-lore maker, Studio Cycle 4, Chapter 1 only. Text only; nothing
integrated, no existing file edited. Fixes continuity QC FAIL
(speaking-cap, bark gates, journal future-knowledge, late ageing).
D-X1 upheld: `sq_west_second_bowl` opens Ch.1 after first meal, offered
by Alba in dialogue — never by bark/notice/board.

## Speaking-cap fix (the big cut)

Cycle 3's "unnamed ambient roles don't count" exception is **withdrawn**.
Scope budget: ≤2 newly speaking characters per chapter; splitting a cast
into unnamed roles to evade a cap is prohibited, and §24.10 fixes the
speaking production cast. Cycle 3 had ~15 ambient roles plus quest
repairer/trader — over cap however they are labelled.

**Cycle 4: zero ambient speaking roles in lore.** All 38 Cycle 3 lore
barks are retired as speech (disposition table §4). Their information
mostly already existed as written env text; the rest is cut, not
relabelled. Villages stay alive through notices, signs, graves, codex,
main dialogue, and the Second Bowl quest — not through uncapped voices.

Ch.1 speaking ledger (whole pack): Elyra, Nia, Maren, Sister Alba
(all §24.10 cast) + Repairer (newly speaking #1) + Trader (newly
speaking #2) = **2/2 cap, full**. No further new speaker may be added
in Ch.1. Captain Vey and Tomas Reed do not speak in Ch.1 (Veywatch is
written orders only; Tomas silent until his Ch.2+ quest). Repairer and
Trader are unnamed, quest-scene only, no repeat-bark arc, no separate
art batch (role-sprite reuse); their mini voice cards (pack README)
must be appended to `content/voice-cards-core.md` by the integrator
before any of their dialogue is called final (canon: no dialogue final
without a card).

## Gates + play window (bark-gate and late-ageing fix)

Every string carries a phase gate **and** `play_window: ch1`. At
Chapter 1 close every bark, notice, and board text below retires;
none may play/display in Ch.2+ until that chapter's authorised pass
writes aged variants (not drafted here — later-chapter dialogue is
not authorised). Already-unlocked codex entries may remain readable
as Elyra's historical journal because Cycle 4 rewrites them in
past/observed tense; a codex entry not yet unlocked by Ch.1 close
cannot unlock late with Ch.1 text.

| Gate | Meaning |
|---|---|
| `any` | Safe on any first arrival in Ch.1, incl. before meet/naming/meal. Names no unmet person, assumes no boss/meal. |
| `pre-boss` | `remnant_broken` false. Board/sign variant swapped out when it breaks. |
| `post-boss` | `remnant_broken` true. Says nothing about meal/close. |
| `after-meet` | `meet_nia_maren` done. |
| `after-meal` | First meal done. May refer to Elyra by name / having eaten. |

Post-boss ≠ post-meal. Veywatch text is written orders at road/gate;
nothing grants entry to the post in Ch.1. Temporal notices (rope
replaced, ladder, soup pot, causeway clear) are bounded by the ch1
play window and retire at close — they must never greet a Ch.9 return.

Guardrails unchanged: hint tier only, no guarded reveal, Maren
suspicion only (silent here), no death-return wording, white crystals
vs purple corruption observed never explained, no rewards, grave names
partial, journal/codex knows no more than Elyra at unlock.

---

## 1. Signs, graves, notices (22 rows)

Polish reviews of existing IDs (4; adopt or keep original — adopting
re-flags translations):

| ID | Current | Proposed | Gate/window |
|---|---|---|---|
| `env_ch1_sign_causeway` | SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD CLOSED. | SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD: NO PASSAGE. | any · ch1 |
| `env_ch1_sign_veywatch` | VEYWATCH POST. TRAVELLERS REPORT AT THE GATE. | VEYWATCH POST. TRAVELLERS REPORT AT THE GATE. NO ENTRY WITHOUT ORDERS. | any · ch1 |
| `env_ch1_notice_01` | HERB RUN TO MILLOW: TWO HANDS, ONE BASKET, HOME BY DARK. | Keep as is. | after-meet · ch1 |
| `env_ch1_grave_03` | THE REST OF THIS NAME IS UNDER THE MOSS. | Keep as is. | any · ch1 |

New signs (5, `any · ch1`, timeless within window):

| ID | Where | Text |
|---|---|---|
| `env_ch1_sign_ford_depth` | Briarford ford depth post | FORD: KNEE-DEEP IS A LIE AFTER RAIN. USE THE ROPE. |
| `env_ch1_sign_orchard` | Briarford orchard | ORCHARD. WINDFALLS FREE. BRANCHES ARE NOT. |
| `env_ch1_sign_millow_racks` | Millow herb racks | HERB RACKS. BITTER LEAVES DRY HERE. DO NOT TASTE. |
| `env_ch1_sign_front_stakes` | Corruption-front stakes | STAKES MARK THE POOLS. BEYOND THEM, NO ROAD. |
| `env_ch1_sign_grave_rows` | Grave rows entry | GRAVE ROWS. WALK SOFTLY. LEAVE NAMES AS FOUND. |

New grave stones (3, `any · ch1`, names partial):

| ID | Text |
|---|---|
| `env_ch1_grave_04` | — WHO KEPT THE FORD ROPE, AND NEVER LET GO FIRST. |
| `env_ch1_grave_05` | — WHO COOKED FOR THE WHOLE ROW, AND ATE LAST. |
| `env_ch1_grave_06` | THIS STONE WAS READ OFTEN. THE LETTERS WORE KIND. |

Notices (10; none activates/offers anything; all retire at Ch.1 close):

| ID | Where / gate | Text |
|---|---|---|
| `env_ch1_notice_05` | Briarford board · any | FORD ROPE REPLACED. THANK WHOEVER. USE IT. |
| `env_ch1_notice_06` | Briarford board · any | ORCHARD LADDER MISSING ONE RUNG. CLIMB LIKE IT. |
| `env_ch1_notice_07` | Briarford board · after-meal | SOUP POT SCRUBBED. SECOND HELPINGS ARE NOT A DEBT. |
| `env_ch1_notice_08` | Millow board · any | GRAIN WEIGHED FAIR. ARGUE WITH THE SCALES, NOT THE WEIGHER. |
| `env_ch1_notice_09` | Millow board · any | MENDING LEFT OVERNIGHT IS MENDING DONE. PAY IN BREAD. |
| `env_ch1_notice_10` | Veywatch road board · any | ROAD REPORTS AT THE GATE. POOLS MARKED, NOT CROSSED. |
| `env_ch1_notice_11` | Veywatch road board · post-boss | CAUSEWAY CLEAR. REPORTS STILL REQUIRED. — THE POST |
| `env_ch1_notice_12` | Briarford board · pre-boss (new, salvages bark info as writing) | CAUSEWAY SHUT. FORD IS THE ROAD. BOWLS AT ALBA'S KITCHEN. |
| `env_ch1_notice_13` | Millow board · pre-boss (new) | CAUSEWAY SHUT. GRAIN BY THE LONG LANE. WEIGHED AS USUAL. |
| `env_ch1_notice_14` | Grave rows board · any (new) | FLOWERS LEFT HERE ARE NOT MOVED. |

Notice_07 stays `after-meal`, is not wired to Second Bowl, and stays
true whether the quest is unoffered, active, or done. Notices 12/13
are removed from boards when `remnant_broken` sets (integrator swap);
notice_11 appears only then. No board ever shows pre- and post-boss
causeway text together.

## 2. Codex (6) — knowledge-true at unlock (future-knowledge fix)

Cycle 3 codex generalised beyond what Elyra had seen (Millow prices/
map distrust on entry, Veywatch logging/orders from the road, village
supper before any village, grave roles before reading stones). Cycle 4
records only the observed scene, past tense, so entries also age safely
as historical journal. Unlock gates unchanged in spirit: entering a
place early unlocks nothing by itself beyond what she plainly saw.

| ID | Title | Unlock gate | Text |
|---|---|---|---|
| `codex_ch1_west_road` | The West Road | Reaching causeway sign | Marble ruins. Navy banners. Grass through cracked stone. A sign said Briarford beyond, and no passage to Aldenmere. |
| `codex_ch1_briarford` | Briarford | after-meal | Alba fed me here, by the shallow ford. Bread and herb soup. A register of ordinary names. I ate, and stayed a while. |
| `codex_ch1_millow` | Millow | Entering Millow after-meet | Grain sacks. Herb racks. Mended cloth on lines. The air smelled of bitter leaves and dust. |
| `codex_ch1_veywatch` | Veywatch Post | Seeing post from road | A small scout post behind a shut gate. A sign said travellers report there. I kept to the road. |
| `codex_ch1_pools` | The Purple Pools | First pool-edge interact | Purple, and still. It did not reflect the sky. I stood at the edge and did not cross. |
| `codex_ch1_grave_rows` | The Grave Rows | First grave interact | Stones in rows. Half-names under the moss. I read what I could, and left the rest as found. |

No sanctuary codex (unchanged reasoning: invites explaining what
sanctuaries do, which Ch.1 must not give).

## 3. Counts

Ambient speaking roles: **0** (was ~15). Lore barks: **0** (was 38).
Signs/graves/notices: 22 rows. Codex: 6. All strings single lines
<100 chars, no placeholders/concatenation. IDs `env_/codex_ch1_` scheme,
no reuse of `chapter1-world-text.md` IDs; retired bark IDs (§4) are
never reused for other text.

## 4. Retired bark disposition (38 IDs, never reuse)

- Already duplicated as writing, cut as speech: briar_01/02 (ford/
  orchard signs), briar_05/06 + millow_05 (notices 12/13), millow_02
  (racks sign), millow_03/01 (notices 09/08), vey_01/02/03/04/05/06/07
  (veywatch sign, notices 10/11), grave_01/02/03 (grave sign, notice
  14, grave_03 stone), front_01/03 (stakes sign).
- Cut outright (voice colour with no env equivalent; losing it is the
  accepted cost of the cap): briar_03, briar_04, briar_07, briar_08,
  briar_09, briar_10, millow_04, millow_06, millow_07, millow_08,
  vey_08, grave_04, grave_05, grave_06, front_02, front_04, front_05,
  front_06.
- Note briar_03/briar_04 also created a second, contradictory
  repairer/trader presence in Briarford (quest places them at Millow/
  ford) — cutting resolves identity as well as cap.

Full IDs are `bark_ch1_` + suffix above; integrator must not wire any
of them. If a future chapter wants ambient voices, that chapter's
speaking ledger must count them then — no standing exception.

## Risks for integrator/QC

1. Boards must swap pre/post-boss notices and retire all notices at
   Ch.1 close; a stale board is the late-ageing bug returning.
2. Codex unlocks must fire on the stated interact/arrival, not on
   cell streaming; locked-at-close entries stay locked until aged pass.
3. Silent villagers need staging that reads intentional (work loops,
   written boards), not missing dialogue — level/art staging note,
   not a licence to re-add barks.
