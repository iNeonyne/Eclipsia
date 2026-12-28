# Cycle 6 Continuity QC — §31/§32 canon & docs audit (independent)

Checker: independent continuity QC, maker of none of the audited packs.
Skills: `eclipsia_game_dev`. Read: gdd-canon §31 (L3109–3146) and §32
(L3150–3207) in full, §27/§28.1/§24 DAG addendum for cross-check;
Cycle 5 writer pack (`01/02/03/05/README/qc-independent.md`);
`cycle5-shard-weapons/canon.md` + `qc.md`. Audited for stale/contradictory
wording: `ruinlight-design/gdd-canon.md`, handoff README/AGENT + docs
00–07, `ruinlight-design/roadmap.md` (verified byte-identical to doc 06 —
every doc-06 defect below is also a roadmap defect at the same line),
plus `crystal-forms/DESIGN.md` where §32.5 quotes it. No maker pack edited.

## Verdict: FAIL (candidate — docs consistency)

Canon §31 and §32 themselves are internally consistent and consistent
with §27/§28 and the §24 quest DAG. The **docs around them are not**:
one direct contradiction of §31.2 stands in the canonical roadmap, one
direct contradiction of §27/§32 form-switching stands in doc 05, and
pre-§27 "swords, spears, bows, shields" wording still reads as Confirmed
in three places. Cycle 6 writers may work **only** under the precedence
rule in §31/§32.5 (canon §31/§32 win) until the fixes below land; do not
author from the flagged lines. Nothing here needs a Neonyne decision —
all fixes are doc-alignment to already-decided canon, except D-9/D-10
(pool count / smear), which are coordinator spec decisions already
flagged FAIL in `cycle5-shard-weapons/qc.md`.

## What passes (verified, no action)

- §31.1 D-X1 matches the §24 DAG registry exactly
  (gdd-canon L2501–2504): Second Bowl prereqs
  `flag_first_meal_done` + `flag_region_west_open`; Tomas prereqs
  `flag_west_aldenmere_outer_open` + Second Bowl complete. Roadmap/doc 06
  L33–35, L696, L1267 and doc 02 L668–676 agree: Second Bowl is the one
  Ch.1 side quest, Tomas Ch.2+ quarantined, West budget 2/2 full.
- §31.4 journal line is applied in
  `content/side-quests-and-environment.md:142`; the false
  "before she knew my name" survives only as a quoted correction note
  (L145). Repairer/Trader mini voice cards exist
  (`content/voice-cards-core.md:1561,1564`).
- §32 vs §27: no kit/number/unlock conflict. §27.3 already had separated
  segments (Dual, L2816), telekinetic grip/never physical hilt (Sword,
  L2825–2827), segmented shaft (Scythe, L2836); §32.4's per-form reading
  is faithful. §28.1 form beats (assemble at resonance, halo leaves and
  reassembles, Ch.12 forms fail to assemble) read cleanly under §32.
- §32 pointers present and correct: handoff README:115, AGENT:150,
  doc 00:141, doc 03:39, doc 04:134–138, DESIGN.md:8–13.
  §31 pointers present: doc 01:638–647, doc 02:668–676.

## Defects — exact file/line, severity, fix for Cycle 6 writers

### A. §31 contradictions / stale ledger

**D-1 · HIGH · Roadmap/doc 06 speaking ledger directly contradicts §31.2.**
`docs/06_ROADMAP_AND_ACCEPTANCE.md:693` (= `roadmap.md:693`): counts
"Elyra + Nia + Maren + Alba speaking in C1 (3 new besides protagonist)",
disposition "**Over by 1. GRANDFATHER** … repayment: C2 ≤1 newly speaking
character", and keeps the "**Ambient exception (D-L2/D-S5)**: unnamed
one-line ambient role speakers … (38 barks / ~15 roles), do not count
against the cap". §31.2 (gdd-canon L3122–3129) says the opposite on all
three points: ledger is Repairer (#1) + Trader (#2) = **2/2 full**,
ambient speakers **count**, exception **withdrawn**, zero ambient speech
(doc 01:639–640: 38 barks retired). Roadmap row also never mentions
Repairer/Trader. A writer following the roadmap would re-add ambient
barks and under-count C2.
*Fix:* rewrite L693 to the §31.2 ledger (core cast §24.10 exempt as
existing production cast; Repairer+Trader 2/2; no ambient exception;
Tomas/Vey silent in Ch.1); delete or explicitly re-decide the C2 ≤1
repayment — §31 is silent on it, so it currently floats as an orphan
obligation. Then re-mirror roadmap.md from doc 06.

**D-2 · MEDIUM · Two counting bases for "newly speaking" coexist unnamed.**
§31.2 counts only unnamed role figures against ≤2/chapter (Nia/Maren/Alba
are §24.10 cast, not counted); roadmap L693 counts Nia/Maren/Alba as new.
Even after D-1, the basis must be stated once, in §31 or doc 06, or every
future chapter ledger re-litigates it (Tomas in C2: §24.10 one-scene
figure — counts or not? Cycle 5 pack 03 says counts; canon doesn't say).
*Fix:* one sentence in doc 06 ledger header + §31 cross-ref defining who
counts (recommend: anyone not in §24.10 speaking production cast,
including demoted one-scene figures when they speak).

**D-3 · LOW · §31 traceability/attribution drift.**
gdd-canon L3117 "(the quest DAG above already agreed)" — the DAG is the
§24 addendum ~600 lines up, unnamed; §31 header says "Cycle 4 writer
rulings" but roadmap L696 attributes D-X1 to "studio Cycle 3 resume" and
Cycle 5 pack 01 says "Cycle 3/4". *Fix:* name "§24 addendum DAG
(L2494–2504)" and settle D-X1 attribution (Cycle 3 decided, Cycle 4
upheld) in both places.

**D-4 · LOW · play_window scope stated three ways.**
§31.3: all Ch.1 dialogue, barks, notices, board text retire; unlocked
codex stays readable, locked codex cannot unlock late. Doc 01:643–644
mentions only env text; doc 02:671–672 says "dialogue/barks/**journal**
retire" — journal retirement is not in §31.3 and sits awkwardly with the
§31.4 journal line being a permanent record. *Fix:* doc 01/02 pointers
quote §31.3 scope verbatim; decide journal persistence explicitly
(recommend: journal entries persist like unlocked codex).

### B. Tomas / Second Bowl stale wording

**D-5 · MEDIUM · Tomas present-and-trading in Ch.1 vs silent/quarantined.**
gdd-canon L919: "Millow — … Tomas Reed trades relic maps for food here";
L1528: "funny cowardly scavenger and one-scene Millow trader who sells
relic maps"; doc 02:79 / doc 07:281 repeat "sells relics/maps" — while
§24.10 merged his function to "Millow local trade", §31.2 says he does
not speak in Ch.1, and his quest (sold a map marking grave rows) is
Ch.2+ paper. Unresolved for writers/art: is Tomas physically present
(silent) in Millow during Ch.1, and does he still sell relic maps then —
which would pre-stage his Ch.2 offence in front of the player?
Roadmap L441 "Tomas/Vey 256 missing" further implies Ch.1 cast art is
owed for a demoted one-scene figure with "no separate art batch"
(§24.10). *Fix:* one canon/doc sentence: Tomas absent from Ch.1 Millow
(or present-silent, no stall, no map sales until C2), and L441 reworded
so Tomas art is C2 one-scene scope, not a C1 cast gap.

**D-6 · LOW · Second Bowl / §31 missing from master docs.**
No §31 pointer and no Second Bowl mention in handoff README, AGENT,
doc 00 (Master GDD), doc 03, doc 04, doc 05, doc 07, or roadmap beyond
L33–35/696/1267 (grep §31 = 0 in all of these). Doc 00 is the doc a new
writer reads first and it presents Ch.1 without its one side quest or
the 2/2 ledger. *Fix:* one-line §31 pointer in doc 00 story/cast area
and README/AGENT canon list; doc 07 settled-list gains §31/§32.

### C. §32 shard-weapon stale wording

**D-7 · HIGH · Doc 05 still encodes the pre-§27 loadout.**
`docs/05_TECHNICAL_DESIGN_UNITY.md:203–204`: "Exactly 3 normal skills +
1 ultimate; each skill one immutable element and automatic crystal form;
**no manual switching**" — contradicts §27 (3 forms × 3 skills, Form
button) and doc 05's own L269/L398. L208: "Eclipse Requiem ultimate
**Ch.9**" vs §27 Ch.8. L269: "activation **auto-transforms** the crystal
weapon form" — skills do not switch forms; the Form button does, ult
locks. A data-model implementer following L203 builds the wrong game.
*Fix:* rewrite L203–208 to §27 (9 form skills + per-form ult Ch.8, Form
button morph 0.35 s, §32 identity), delete "auto-transforms" at L269.

**D-8 · MEDIUM · "Swords, spears, bows, shields" still Confirmed.**
gdd-canon L223 (§3.1, no local supersession note — the superseded box at
L237 covers §3.3 kit, not §3.1), doc 00:131 (under "**[Confirmed]**"
heading, §32 pointer only at L141), doc 01:55 ("**Confirmed:** … reshape
into swords, spears, bows, shields, and other forms", no §32 pointer
anywhere in doc 01). §27 allows exactly three forms, a 4th needs a
Neonyne decision; §32.5 calls spear/bow history. As written, a writer
can legitimately draft a shield/bow form beat. *Fix:* amend all three
lines to the three §27 forms read under §32, or append "(pre-§27 history;
forms are Dual Blades/Sword/Scythe only, §27/§32)" at the line itself.

**D-9 · MEDIUM · §32 does not settle shard pool / ult shard source.**
§32.4 canonises leftovers ("Umbral Lance … regrows from orbiting
shards", phantom blades/greatblade/wings as "larger shard arrangements")
but no canon line fixes how many shards exist. Already FAILed as a
buildable spec in `cycle5-shard-weapons/qc.md` B1/B3 (combat 6-total vs
cast 12-pool). Writers must not state a shard count in dialogue/codex
until coordinator picks one pool and §32.4 is aligned. *Fix:* coordinator
decision + one §32 addendum line; until then treat count as undecided.

**D-10 · MEDIUM · §32.6 freeze-frame test vs swing smear unresolved.**
§32.6: freeze **any** frame, countable gapped shards. Shard QC B2: an
opaque active-frame smear (needed so drawn shape = hit shape) fails that
still; gapped ghosts fail hit honesty. Canon gives no active-frame
reading. *Fix:* record the joint rule (e.g. segmented translucent smear,
shards countable on top) in §32.6 or doc 04:134–138 before form art/VFX
is authored; writers describing swings in text should avoid "solid arc
of light" phrasing meanwhile.

**D-11 · LOW · §32.3 vs §32.4 wording invites misread.**
§32.3 (L3173): "no forged hilt, grip, crossguard or shaft" then §32.4
(L3184–3186) mandates "shard crossguard cluster", "floating telekinetic
grip", "segmented shard shaft". Resolved by forged-vs-shard, but only on
careful reading; doc 04:137 already phrases it better. *Fix:* §32.3 →
"no forged hilt/grip/crossguard/shaft and no pole — crossguard, grip
and shaft, where a form has them, are themselves gapped shard clusters".

**D-12 · LOW · Loose phrases §32.5 quotes still stand unamended at source.**
DESIGN.md:103 "one long white crystal sword", L118 "Sword plants
point-down" (implies a planted solid blade; §32 reading: segments hover
point-down, never stuck in ground), L122 "sword becomes a greatblade".
DESIGN.md:8–13 §32 header covers them legally, but these are the exact
lines an animator copies. §27.3 L2816–2817 "blades … at her hands" is
§32.5's quoted example, still in canon. *Fix:* inline "(shard
arrangement, §32)" at DESIGN L103/118/122; no canon edit needed if
§32.5 precedence is cited in doc 03/04 (doc 04 already does).

**D-13 · LOW · §32.2 scatter timing undefined; per-skill coverage partial.**
"Scatter back afterwards… never sit permanently in her hand between
fights" — when exactly (combat end? idle seconds? sheathed-in-town?)
is unstated, and §32.4 gives shard readings for Cinder Halo, Umbral
Lance, phantom blades, greatblade, wings only — not Dawnbrand Arc
(the Gate 1A skill), Twinfall, Radiant Waltz, Emberfall, Forgeheart
Aegis, Reaper's Toll, Grave Orbit. *Fix:* Cycle 6 writer/art ticket
adds the missing per-skill one-liners + scatter trigger to doc 03/04
under §32; no new canon needed.

### D. Missing §32 pointers (acceptance surfaces)

**D-14 · MEDIUM · Roadmap acceptance never tests §32.**
Doc 06/roadmap: no §32 reference anywhere (grep = 0). Combat acceptance
L522–530 and CF-1/CF-2 L899–907 check morph timing/cooldowns but not
visible forming/scattering, gapped segments, or the §32.6 freeze-frame
test — so Gate 1A could pass with a solid placeholder blade. Doc 05 and
doc 07 likewise have no §32; doc 01/02 have §31 but no §32.
*Fix:* add §32.6 freeze-frame + forming-travel check to doc 06 L522
combat checklist and CF-1; one-line §32 pointers in docs 01/02/05/07.

## Instructions to Cycle 6 writers until fixes land

1. Precedence: gdd-canon §31/§32 > §27 (kits/numbers) > everything else.
   Roadmap L693 and doc 05 L203–208/269 are **wrong**; do not author
   from them.
2. Ch.1: Second Bowl only side quest; Repairer+Trader are the only new
   speakers (2/2 full); zero ambient speech; Tomas/Vey silent and Tomas
   quest paper-only; all Ch.1 text `play_window: ch1`.
3. Weapons in text: shards visibly assemble/scatter, gapped segments,
   hands guide never grip; no spear/bow/shield/greatblade-as-object, no
   shard counts, no "solid arc" swing descriptions.
4. Fixes D-1, D-5, D-7, D-8, D-14 are doc edits for the integrator/
   writers under existing canon — no Neonyne gate. D-9/D-10 need the
   coordinator spec pick first (shard QC B1/B2).

## Not checked

Dialogue/content files beyond the two §31 spot-checks above; Unity
implementation of forms; Docs Space (refresh still owed per Cycle 5
pack); skill files (note: `eclipsia_game_dev/SKILL.md` and
`canon-guardrails.md` contain no §31/§32 reference — same pointer fix
as D-6/D-14 recommended, outside this audit's file scope).
