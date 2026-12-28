# Eclipsia Blazium Cycle 1 — LORE audit: Chapter 1 consistency

Role: LORE writer (audit only). Skills read first:
`~/workspace/custom-skills/eclipsia_game_dev/SKILL.md`,
`~/workspace/custom-skills/eclipsia-autonomous-studio/SKILL.md`.
Sources: `~/workspace/ruinlight-design/gdd-canon.md` (§30 open world,
§31 Second Bowl, §32 shard weapons, §34 Blazium; §23–§28 as cited),
handoff `docs/01_LORE_WORLD_BIBLE.md`, `docs/02_STORY_BIBLE.md`,
and, for the Second Bowl/Alba check only,
`~/workspace/ruinlight-design/content/side-quests-and-environment.md`.
No canon edits applied. Text only, no voice acting anywhere below.

## Verdict: FAIL (documentation consistency) — core Ch.1 canon PASS

Chapter 1's lore itself is coherent: gods, regions, church, Elyra
identity secrecy, and the Second Bowl all fit canon. The FAIL is
stale/superseded wording still standing unlabelled in the handoff
bibles (and one quest-content file) that a maker could author from
and thereby break §30/§31/§32. No defect requires a canon change;
all fixes are handoff/content wording, proposed below, not applied.

## What passes (evidence)

### Elyra identity secrecy
- Creator/motive/concealment are private canon, finale-only reveal
  told by Aevon; hints only before (`gdd-canon.md:3065-3067`,
  `01:35`, `02:37`). Knowledge tiers agree in both bibles
  (`01:426-442`, `02:46-62`): Maren suspects only, Vey's Ch.3 line
  is accusation not confirmation, Selene/Corvin bounded, Alba/public
  tier knows local life only.
- Ch.1 beats respect the cap: wake → sanctuary/Dawnbrand by
  resonance (not protection, not a god granting power) → naming →
  remnant boss → Alba meal (`02:219-223`, `02:667-672`;
  naming staging `gdd-canon.md:2614-2622`). Entity first notices
  Elyra only at Nia's death, end of Ch.3 (`01:384`, `02:42`), so
  nothing in Ch.1 may imply it is watching/hunting her yet.
- Death-to-sanctuary is gameplay-only, never referenced in story
  (`01:402`, `02:31`). Dawnbrand Ch.1 / Cinder Halo Ch.2 as first
  protection choice for Nia (`01:61`) — Ch.1 must not stage a
  protection-unlock.

### Gods / regions / church in Ch.1
- Eight lesser gods under Aevon in one Threnos order, scattered
  individually; Protector/Purist are philosophies, not blocs;
  stances individual (`01:314-377`, `02:103-133`). Seraphine
  protects secretly, never openly, never confirms creator/motive;
  Ch.1 clue is only sanctuary light staying lit, player-noticeable,
  Elyra recognises the pattern in Ch.9 (`gdd-canon.md:2640-2645`).
- Church worships all gods as a pantheon, split protect/hunt/use
  over Elyra, never monolithic (`01:396-398`, `02:95-101`). In
  Ch.1 that split must not surface: Captain Vey and Tomas Reed do
  not speak in Ch.1 (`gdd-canon.md:3136-3138`); Veywatch Post may
  exist as a place, not as an early hunt. Sister Alba is a warm,
  non-political village priestess (`gdd-canon.md:939`, `01:230`) —
  she must not preach pantheon politics or any god's plan.
- Regions: Exodus ring, concentrations real never exclusive,
  minorities everywhere, dragons-East the exception (`01:291-312`,
  `02:135-145`). West = human-concentrated, never humans-only
  (`01:287`); Briarford/Millow/Veywatch/Aldenmere vista is the
  first open region, Aldenmere gate a diegetic story lock, not a
  chapter wall (`gdd-canon.md:3112-3118`).
- Artificial beings built by ancient humans, free people, not
  Elyra's siblings/predecessors (`01:306`, `02:313` region row) —
  relevant to the Second Bowl repairer family (below).

### Second Bowl lore fit (§31)
- `sq_west_second_bowl` is the one Ch.1 side quest, opening after
  `flag_first_meal_done` + `flag_region_west_open`; Tomas quest
  stays Ch.2+ quarantined paper (`gdd-canon.md:3127-3131`,
  `02:670-677`). Speaking ledger full at 2/2 (unnamed Millow
  Repairer + ford Trader, quest-scene only, no ambient-speaker
  exception) (`gdd-canon.md:3132-3138`, `01:639-644`).
- Thematically exact: Alba's first meal → Elyra carries food to
  two doors (artificial-being repairer family at Millow, beastfolk
  trader at the ford) → shared table stays set. That enacts
  ordinary-life/personhood, proves West minorities in play rather
  than in a lore dump, and seeds the soup/table want without
  touching creator/entity/church secrets. Alba's giver voice
  (notices hunger first, never preaches, never explains any god's
  plans) is recorded at
  `content/side-quests-and-environment.md:138-139`.
- Play-window ageing is canon: all Ch.1 text carries
  `play_window: ch1` and retires at chapter close; late completion
  waits for an authorised aged pass (`gdd-canon.md:3139-3148`).

### Alba leak — prior defect: NOT present in live canon/content
The prior defect was the Second Bowl completion journal line
"Alba gave me food before she knew my name…" — false, because
naming precedes the meal (§25.7 staging: sanctuary → naming →
Briarford meal, `gdd-canon.md:2614-2622`), and it also aged
falsely ("today"). It is fixed and superseded in canon
(`gdd-canon.md:3150-3156`) and in the quest content
(`content/side-quests-and-environment.md:142-145`, journal now
"Alba fed me before she knew whether I would stay…"). The old
wording survives only as a quoted supersession note in those two
places, and in the historical Cycle 3 pack
(`your_files/cycle3-writer/03-side-quest-second-bowl.md:289`),
which must never be authored from. No Alba knowledge leak found:
Alba is public-tier (`01:438`), knows hunger/cold hands/table,
never labels Elyra, never knows creator/motive/entity.

## Defects (proposed fixes only — none applied)

### D1 — Stale pre-§30 travel/gating wording in both bibles [major]
- `01_LORE_WORLD_BIBLE.md:270` "regions unlock gradually through
  the main story"; `01:272` route presented as travel order
  "West Ch.1–3 → South Ch.4–5 → … return leg through unlocked
  lands"; `02_STORY_BIBLE.md:313` "regions unlock through story".
- Conflicts §30: one connected continent, free exploration,
  ordered main-quest chain, soft diegetic gating, most of the
  continent reachable early if survivable, Center/god seats
  story-locked (`gdd-canon.md:3058-3093`). `02:25` already states
  §30 correctly, so `02` contradicts itself.
- Fix: rewrite those three spots as "main-quest chain order" (not
  travel unlocks) + soft-gating sentence citing §30.3; keep the
  chapter route as quest-spine order only.

### D2 — Pre-§32 shard-weapon wording still labelled Confirmed [major]
- `01:55` shards "reshape into swords, spears, bows, shields, and
  other forms"; same list unlabelled at `gdd-canon.md:232`.
  §32 supersedes spear/bow/solid-weapon readings: three
  shard-assembled arrangements only, discrete gapped segments,
  visibly forming/scattering, never solid/conventional, hands
  guide never grip (`gdd-canon.md:3169-3207`, esp. 3200-3203).
- `02:65` "auto-transform per skill; no manual switching"
  conflicts the Form-button cycle (`gdd-canon.md:241`, §27 morph
  `gdd-canon.md:2792`).
- Fix: in `01:55` replace the weapon list with the §32 reading
  (Dual Blades/Sword/Scythe arrangements of separated white
  shards); in `02:65` delete "no manual switching", state form
  button + visible assembly. Canon `gdd-canon.md:232`: propose
  adding a "(read under §32)" pointer — proposal only, not applied.

### D3 — Second Bowl chapter-window text contradicts §31.3 [major]
- `content/side-quests-and-environment.md:132` "intended Ch.1–2
  ordinary life, finishable on the Ch.9 West return (Alba's barks
  then carry grief…)" vs §31.3: Ch.1 lines retire at chapter
  close, late completion waits for that chapter's authorised
  aged pass, not drafted (`gdd-canon.md:3139-3148`). The same
  file's own play-window note (`:146-149`) already says the §31
  version, so the file contradicts itself; the Ch.9 grief-bark
  staging is unauthorised later-chapter dialogue by implication.
- Fix: replace `:132` window with the §31.3 wording; move the
  Ch.9 grief-table idea to a clearly-labelled proposal for the
  aged pass, no bark text implied as written.

### D4 — Elyra appearance label in Story Bible is superseded [minor, identity-adjacent]
- `02:73` "Appearance (latest approved production v3, gdd §26)"
  — v3 was rejected; approved identity is C Battlefield Wanderer,
  hood off/down (`01:51`, `gdd-canon.md:2739`). The description
  that follows matches C, so this is a label defect, but identity
  labels are exactly what makers copy.
- Fix: relabel "C Battlefield Wanderer, hood off/down (§26);
  v3 rejected".

### D5 — "gods as shrine/voice beats" wording vs text-only rule [minor]
- `01:42`, `02:79`, `02:454`, `gdd-canon.md:2477` "(+ gods as
  shrine/voice beats)". Dialogue is text only, no voice acting
  (skill invariant; `02:535` in fix-all history states it).
  "Voice beats" here means character-voice, but standing
  unqualified it invites a VO reading.
- Fix: gloss once per bible: "shrine/text beats (character voice;
  no voice acting)".

### D6 — Alba "priestess of Seraphine" is bible-only detail [minor/watch]
- `01:42` and `02:79` call Alba "village priestess of Seraphine";
  canon says only "warm, non-political village priestess"
  (`gdd-canon.md:939`). Not a contradiction (Seraphine is the
  West-associated god, `01:340-345`), but if authored as open
  Seraphine devotion plus her feeding Elyra, it can read as
  Seraphine acting openly through Alba, weakening the secret-
  protection rule (`01:324`). 
- Fix: keep Alba pantheon-village priestess in Ch.1 text; any
  Seraphine association stays environmental/deniable (sanctuary
  light), never Alba explaining or implying a god's interest.

### Watch (not defects)
- `content/side-quests-and-environment.md:120` "Elyra is the only
  one who can cross the remnant pocket before dark" — acceptable
  only as observed capability (she crossed the battlefield), never
  as Alba knowing what Elyra is. Keep Alba's lines at hunger/
  road level.
- Open-world wandering before Ch.3 must not fire reveals early or
  let exploration grant story flags (`gdd-canon.md:3063-3068`);
  Ch.1 side content is capped at the Second Bowl (§31.1) — no
  extra Ch.1 side quest, speaker, or codex unlock may be added
  without breaking the 2/2 ledger.

## Proposed canon change
None. D2's one-line "(read under §32)" pointer at
`gdd-canon.md:232` is the only canon-touching suggestion and is
optional, since §32.5 already declares loose wording superseded
(`gdd-canon.md:3200-3203`).

## Summary for coordinator
Core Ch.1 lore PASS; pack FAIL on stale handoff wording
(D1 §30 travel, D2 §32 shards, D3 §31.3 Second Bowl window,
D4 v3 label, D5 voice-beats gloss, D6 Alba/Seraphine watch).
Alba prior leak defect is fixed in canon + content and absent
from live text. Fixes are wording-only in docs 01/02 and
`side-quests-and-environment.md`; route to a docs maker, then
independent continuity QC. No dialogue drafted, no canon edited.
