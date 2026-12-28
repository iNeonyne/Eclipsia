# Eclipsia Cycle 6 — Chapter 1 lore polish (candidate)

Maker: LORE writer subagent, Cycle 6. Skills: `eclipsia_game_dev`
(canon-guardrails, lore-writing) + `game_making_workflow` (story team:
canon check → writer → continuity → integrator → playtest).
**Candidate text only — not final, not integrated, no live files
edited.** Chapter 1 lore only; no later-chapter dialogue drafted;
text only, no voice. Base: Cycle 4 lore pack (22 env rows + 6 codex)
with the Cycle 5 notice delta applied, polished against gdd-canon
§31 (Second Bowl Ch.1 / Tomas Ch.2+, speaking ledger 2/2,
`play_window: ch1` ageing, journal knowledge rule) and §32
(shard-assembled weapons identity law). Machine-readable source:
`strings.json` (integrator patches from that, not by retyping).
Benchmark lessons carried from Cycle 4 (Eastward food-as-warmth,
CrossCode knowledge-true journal, Tunic signs carrying mystery,
Hyper Light Drifter environment over exposition) — structural only.

## What changed (7 deltas; everything else verbatim from Cycle 4/5)

| ID | Before | After | Why |
|---|---|---|---|
| `env_ch1_notice_12` | CAUSEWAY SHUT. FORD IS THE ROAD. BOWLS AT ALBA'S KITCHEN. | CAUSEWAY SHUT. FORD IS THE ROAD. SOUP AT THE KITCHEN BY THE FORD. | **Defect:** pre-boss gate can display before meet/naming/meal, yet named Alba (unmet person) and echoed "bowls" beside the withheld quest title. Now names nobody, offers nothing, still directs the hungry. |
| `env_ch1_sign_front_stakes` | STAKES MARK THE POOLS. BEYOND THEM, NO ROAD. | STAKES MARK THE POOLS. KEEP TO THE MARKED GROUND. | "No road" reads as impassable/invisible-wall and contradicts Elyra crossing the remnant pocket in Second Bowl. A warning to keep to marked ground is true for villagers and crossable by her. (Notice_10 "POOLS MARKED, NOT CROSSED" kept: that is the post's order, not physics.) |
| `codex_ch1_briarford` | Alba fed me here, by the shallow ford. Bread and herb soup. A register of ordinary names. I ate, and stayed a while. | Alba fed me here, by the shallow ford. Bread and herb soup, still warm. I ate, and stayed a while. | **Defect:** no Ch.1 scene shows Elyra witnessing a register (§31.4 journal knowledge rule); the register is a later Seraphine-clue object, so claiming it here also spends that clue early. Warmth is witnessed. |
| `codex_ch1_veywatch` | A small scout post behind a shut gate. A sign said travellers report there. I kept to the road. | A post behind a shut gate. A sign said travellers report there. I kept to the road. | "Scout" is knowledge Elyra does not have from the road (Vey silent in Ch.1, §31.2); codex records only what she saw. |
| `codex_ch1_west_road` | Marble ruins. Navy banners. Grass through cracked stone. A sign said Briarford beyond, and no passage to Aldenmere. | Marble ruins. Navy banners. Grass through cracked stone. The sign said Briarford beyond. No passage to Aldenmere. | Matches the adopted sign wording exactly (`ALDENMERE ROAD: NO PASSAGE`) so codex and sign cannot drift if the integrator adopts one and not the other; plainer Elyra cadence. |
| `codex_ch1_millow` | Grain sacks. Herb racks. Mended cloth on lines. The air smelled of bitter leaves and dust. | Grain sacks. Herb racks. Cloth on lines. The air smelled of bitter leaves and dust. | "Mended" pre-echoes the repairer household before the Second Bowl offer names them; observed-only cloth keeps the discovery in the quest. Notice_09 mending stays — a board may advertise a trade without identifying a household. |
| `codex_ch1_pools` | Purple, and still. It did not reflect the sky. I stood at the edge and did not cross. | Purple, and still. It did not reflect the sky. My shards stayed white, and apart from it. I did not cross. | §26/§32 distinction made player-visible at first pool contact: corruption purple, her shards white and separate — observed, never explained. |

## New entry (1) — §32 made readable

| ID | Title | Unlock | Text |
|---|---|---|---|
| `codex_ch1_shards` | The Shards | first shard-formed strike (silent unlock, readable outside combat) | White shards, apart from me and of me. They do not join. They hold a shape, with gaps, then scatter and return. My hands do not hold them. |

Cycle 4/5 lore never mentioned the shards, so the one identity law
the player watches every fight (§32: discrete separated segments,
visible gaps, forming/scattering travel, hands guide never grip)
had no lore anchor — and any future lore writer could have written
a solid held weapon into the gap. This entry records only what
Elyra has plainly seen by its unlock, names no form as an object,
reveals no creator/purpose, and ages safely as historical journal
under §31.3. Codex count 6 → 7. **Canon record:** no story change;
one new codex entry recording existing §32 law player-facing.
Integrator to note it in handoff 01 pointer + Docs Space refresh
if accepted; nothing applied by this pack.

## Second Bowl consistency (lore side only; quest dialogue untouched)

- Title withheld: no env/codex string says "second bowl"; notice_07
  keeps Cycle 5 "SECONDS ARE NOT A DEBT" (after-meal, not wired to
  the quest, true unoffered/active/done).
- Alba is named in lore only in `codex_ch1_briarford` (after-meal
  unlock); the pre-boss board no longer names her early.
- Grave_05 ("cooked for the whole row, and ate last") echoes the
  quest theme without naming Alba, the quest, or its outcome.
- Notice_09 (mending paid in bread) and the Millow racks/grain
  notices stay consistent with the repairer household and trader
  wheel-mending; none identifies a household or offers the quest.
- Briarford codex unlocks on the meal, not quest state, and claims
  nothing about a second bowl, table, or cart — true whether the
  quest is unoffered, active, abandoned, or complete.
- §31.4 completion journal line unchanged; Tomas absent from all
  Ch.1 lore (Ch.2+ quarantined); speaking ledger untouched (zero
  ambient speakers, 38 retired bark IDs stay retired, never reused).

## Full polished set — signs/graves/notices (22)

All rows `play_window: ch1`, retire at Chapter 1 close (§31.3);
boards swap pre/post-boss causeway notices, never show both.

| ID | Gate/window | Text |
|---|---|---|
| `env_ch1_sign_causeway` | any · ch1 | SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD: NO PASSAGE. |
| `env_ch1_sign_veywatch` | any · ch1 | VEYWATCH POST. TRAVELLERS REPORT AT THE GATE. NO ENTRY WITHOUT ORDERS. |
| `env_ch1_notice_01` | after-meet · ch1 | HERB RUN TO MILLOW: TWO HANDS, ONE BASKET, HOME BY DARK. |
| `env_ch1_grave_03` | any · ch1 | THE REST OF THIS NAME IS UNDER THE MOSS. |
| `env_ch1_sign_ford_depth` | any · ch1 | FORD: KNEE-DEEP IS A LIE AFTER RAIN. USE THE ROPE. |
| `env_ch1_sign_orchard` | any · ch1 | ORCHARD. WINDFALLS FREE. BRANCHES ARE NOT. |
| `env_ch1_sign_millow_racks` | any · ch1 | HERB RACKS. BITTER LEAVES DRY HERE. DO NOT TASTE. |
| `env_ch1_sign_front_stakes` | any · ch1 | STAKES MARK THE POOLS. KEEP TO THE MARKED GROUND. |
| `env_ch1_sign_grave_rows` | any · ch1 | GRAVE ROWS. WALK SOFTLY. LEAVE NAMES AS FOUND. |
| `env_ch1_grave_04` | any · ch1 | — WHO KEPT THE FORD ROPE, AND NEVER LET GO FIRST. |
| `env_ch1_grave_05` | any · ch1 | — WHO COOKED FOR THE WHOLE ROW, AND ATE LAST. |
| `env_ch1_grave_06` | any · ch1 | THIS STONE WAS READ OFTEN. THE LETTERS WORE KIND. |
| `env_ch1_notice_05` | any · ch1 | FORD ROPE REPLACED. THANK WHOEVER. USE IT. |
| `env_ch1_notice_06` | any · ch1 | ORCHARD LADDER MISSING ONE RUNG. CLIMB LIKE IT. |
| `env_ch1_notice_07` | after-meal · ch1 | SOUP POT SCRUBBED. SECONDS ARE NOT A DEBT. |
| `env_ch1_notice_08` | any · ch1 | GRAIN WEIGHED FAIR. ARGUE WITH THE SCALES, NOT THE WEIGHER. |
| `env_ch1_notice_09` | any · ch1 | MENDING LEFT OVERNIGHT IS MENDING DONE. PAY IN BREAD. |
| `env_ch1_notice_10` | any · ch1 | ROAD REPORTS AT THE GATE. POOLS MARKED, NOT CROSSED. |
| `env_ch1_notice_11` | post-boss · ch1 | CAUSEWAY CLEAR. REPORTS STILL REQUIRED. — THE POST |
| `env_ch1_notice_12` | pre-boss · ch1 | CAUSEWAY SHUT. FORD IS THE ROAD. SOUP AT THE KITCHEN BY THE FORD. |
| `env_ch1_notice_13` | pre-boss · ch1 | CAUSEWAY SHUT. GRAIN BY THE LONG LANE. WEIGHED AS USUAL. |
| `env_ch1_notice_14` | any · ch1 | FLOWERS LEFT HERE ARE NOT MOVED. |

## Full polished set — codex (7)

Unlocked entries remain readable after Ch.1 as past-tense
historical journal; locked-at-close entries cannot unlock late
with Ch.1 text (§31.3). No sanctuary codex (unchanged: would
invite explaining sanctuaries in Ch.1).

| ID | Title | Unlock gate | Text |
|---|---|---|---|
| `codex_ch1_west_road` | The West Road | reaching causeway sign | Marble ruins. Navy banners. Grass through cracked stone. The sign said Briarford beyond. No passage to Aldenmere. |
| `codex_ch1_briarford` | Briarford | after-meal | Alba fed me here, by the shallow ford. Bread and herb soup, still warm. I ate, and stayed a while. |
| `codex_ch1_millow` | Millow | entering Millow after-meet | Grain sacks. Herb racks. Cloth on lines. The air smelled of bitter leaves and dust. |
| `codex_ch1_veywatch` | Veywatch Post | seeing post from road | A post behind a shut gate. A sign said travellers report there. I kept to the road. |
| `codex_ch1_pools` | The Purple Pools | first pool-edge interact | Purple, and still. It did not reflect the sky. My shards stayed white, and apart from it. I did not cross. |
| `codex_ch1_grave_rows` | The Grave Rows | first grave interact | Stones in rows. Half-names under the moss. I read what I could, and left the rest as found. |
| `codex_ch1_shards` | The Shards | first shard-formed strike (silent unlock) | White shards, apart from me and of me. They do not join. They hold a shape, with gaps, then scatter and return. My hands do not hold them. |

## Counts

Ambient speaking roles 0; lore barks 0; env rows 22; codex 7
(6 polished/carried + 1 new shard entry). Env strings single-line,
max 70 chars; codex max 138 chars; no placeholders/concatenation.
Changed IDs re-flag translations on adoption.

## Defects found outside this pack (flagged, not edited)

1. Handoff `docs/01_LORE_WORLD_BIBLE.md` tail still says Elyra
   appearance is "§26 porcelain mourner" — superseded by C
   Battlefield Wanderer hood-off (§26, Neonyne 2026-12-26).
   Integrator/coordinator to correct; lore pack must not be read
   against that line.
2. Cycle 5 independent QC finding 3 (cart-home wording presupposes
   trader participation) is quest dialogue, outside lore scope —
   not touched here; remains optional polish for dialogue writer.
3. Dialogue validator / early-arrival matrix / ink recompile /
   in-game phone-box still NOT RUN (integrator, post-patch);
   independent continuity QC of this pack still owed — maker
   self-check is not independent QC, candidate only.
