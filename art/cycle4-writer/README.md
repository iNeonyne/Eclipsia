# Eclipsia Cycle 4 — Writer/Story pack (Chapter 1 only)

Lead: Writer/Story lead. Skills: `eclipsia_game_dev` (canon-guardrails,
§24.10 speaking cast, scope-budget) + `game_making_workflow` story team
(canon check → writer → continuity → integrator → playtest).
**Status: candidate text only, not integrated, not final.** Text only,
no voice. Ch.1 dialogue authorised; no later-chapter dialogue drafted.
**D-X1 upheld:** `sq_west_second_bowl` opens Ch.1 after
`flag_first_meal_done` (+ `flag_region_west_open`), the one Ch.1 side
quest (≤1/chapter cap); Tomas stays Ch.2+, quarantined.

## Contents

1. `01-lore-west-barks-codex.md` — lore writer: 0 ambient speakers,
   22 sign/grave/notice rows, 6 knowledge-true codex, 38 retired barks
2. `02-main-dialogue-polish.md` — main story/dialogue writer: carried
   forward unchanged from Cycle 3 PASS candidate (122 lines, 30 IDs)
3. `03-side-quest-second-bowl.md` — side-quest writer: corrected quest
4. `04-side-quest-tomas-quarantine.md` — outline only, no dialogue
5. `05-continuity-qc.md` — separate continuity pass + verdict
6. `validate_cycle4_writer.py` — scripted evidence (run: PASS all)

## Continuity QC FAIL — fixes

**Speaking-cap.** Cycle 3's unnamed-ambient exception withdrawn (cap
evasion by splitting; ≤2 newly speaking/chapter, §24.10 cast fixed).
All 38 lore barks retired as speech — info salvaged as written
notices/signs where it already existed, rest cut (disposition in 01
§4; also removes contradictory Briarford repairer/trader doubles).
Quest: "Another repairer" speaker cut (family present, silent),
repairer/trader repeat barks cut. **Ledger: Elyra/Nia/Maren/Alba
(§24.10) + Repairer new#1 + Trader new#2 = 2/2, full.** Vey/Tomas
silent in Ch.1. No separate art batch for repairer/trader.

**Bark gates.** Every surviving bark (8, Alba/Elyra only) carries
explicit state/phase gate + `play_window: ch1`. Alba pre-offer barks
now `after-meal` (Cycle 3 could play "child/Eat first" before meal/
naming); return bark bounded to within-Ch.1 return; boards swap
pre/post-boss notices, never both.

**Journal future-knowledge.** Title "The Second Bowl" withheld until
completion (accept title "Alba's Pot"); objectives reveal one stage
at a time (cart/sit not listed early); abandon line no longer quotes
Alba before she speaks; ford line drops unestablished gender and
unwitnessed wheel-mending; Millow line matches staging; completion
line corrected — naming precedes meal, so "before she knew my name"
was false, and "today" aged falsely. Codex rewritten to observed-only
past tense (no Millow prices/map distrust on entry, no Veywatch
orders/logging from the road, no supper/grave-role generalisations).

**Late ageing.** Gate moved from completion window to **play window**:
all Ch.1 dialogue/barks/notices retire at Ch.1 close, on late
completion *and* late revisit. Quest state/table/cart persist;
incomplete quest completion in Ch.2+ is blocked pending that
chapter's authorised aged pass (source Ch.9 finishable intent kept,
not drafted). Unlocked codex remains as past-tense historical journal;
locked codex cannot unlock late with Ch.1 text.

## Voice cards (mini, integrator appends before dialogue final)

- **Repairer (new#1):** hands, tools, mending; care as fixing; bowl
  before names; never remarks on what the family is. Quest scenes only.
- **Trader (new#2):** road, weather, cart; care as making room;
  eating before wheel; never a lore source. Quest scenes only.
- Settlement pool cards from Cycle 3 are **retired with the barks** —
  no pool may be used to reintroduce ambient speakers.

## Canon-change record (exact; integrator applies, lead edits no canon)

Writers may change canon/story within dark fantasy, recorded/reported.
No new named characters, places, factions, reveals, or story beats.

1. D-X1 upheld, unchanged from Cycle 3: world-text §0 and roadmap
   ledger edits in `cycle3-writer/README.md` canon record #1/#2 still
   owed verbatim. `gdd-canon.md` DAG already agrees; no text change.
2. Speaking scope: Cycle 3 ambient exception **withdrawn**; record
   instead: Ch.1 newly speaking = Repairer + Trader (2/2), unnamed,
   quest-scene only, mini cards above appended to
   `content/voice-cards-core.md`; ambient roles count against cap.
3. `content/side-quests-and-environment.md` Second Bowl journal line
   superseded by 03 §7 completion line (name-order + ageing fix);
   window line annotated: Ch.1 lines `play_window: ch1`, late
   completion pending authorised aged pass.
4. Tomas pack stays quarantined/paper until C2 authorisation.

## Benchmark lessons (unchanged, ≥3 references)

Eastward (food/errands as warmth), CrossCode (journal personality —
now knowledge-true), Tunic (signs/partial text carry mystery — now
the lore backbone after bark cut), Hyper Light Drifter (environment
over exposition). Structural lessons only, no expression copied.

## Blockers / NOT RUN

- Independent-agent continuity QC still owed (see 05: this run could
  not spawn; separate-pass QC + validator are evidence, not final).
- Canon/doc edits above not applied — integrator owns.
- Dialogue validator / early-arrival matrix / ink recompile / in-game
  phone-box NOT RUN — owed after integrator patches `chapter1.ink`.
- C2 dialogue authorisation owed at C1 gate-pass digest (Tomas, aged
  variants).

Board activity (coordinator to post): "Cycle 4 writer pack ready
(candidate, Ch.1): D-X1 upheld; speaking-cap fixed by cutting 38
ambient barks (ledger 2/2), bark gates + play-window ageing, journal/
codex future-knowledge fixed. Pack your_files/cycle4-writer/.
Independent QC + validator/matrix owed."
