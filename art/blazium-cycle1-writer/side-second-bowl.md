# Second Bowl — Ch.1 Side-Quest Audit (Blazium Cycle 1, SIDE-QUEST writer)

**Verdict: FAIL (implementation) / PASS (spec + dialogue data).** The quest as
written obeys canon §31; the quest as built cannot be started, played, or
completed in the current project. No canon edits made or proposed.

Sources audited: skill `eclipsia_game_dev/SKILL.md`; canon
`ruinlight-design/gdd-canon.md` §30 (open world) + §31 (lines 3123–3160);
handoff `docs/02_STORY_BIBLE.md` (Cycle 4/5 note, ~line 670) and
`docs/06_ROADMAP_AND_ACCEPTANCE.md` (lines 39–41, 730, 733, 1310);
project `~/workspace/Eclipsia-Godot` — `data/dialogue_sq_west_second_bowl.json`,
`data/dialogue_ch1_main.json`, `data/dialogue_index.json`, `data/README.md`,
`scripts/main.gd`, `scripts/dialogue.gd`, `scripts/save_game.gd`,
`scripts/autotest.gd`, `tests/gdscript/test_save_game.gd`.

## What passes

- **Opening gate (spec):** data `opens_after_flags` =
  `flag_first_meal_done` + `flag_region_west_open`
  (`dialogue_sq_west_second_bowl.json:12-15`), exactly canon §31.1
  (gdd-canon.md:3127-3131) and doc 06:733. It is the one Ch.1 side quest
  (≤1 newly unlocked/chapter), West 2/2 with Tomas Ch.2+ (doc 06:733).
- **Speaking ledger 2/2:** speakers are only Elyra, Sister Alba, Millow
  Repairer (#1), ford Trader (#2), unnamed, quest-scene only, no bark arc
  (data lines 16–22; `dialogue.gd:26-32` speaker allow-list;
  `validate_data()` rejects any speaker outside the ledger,
  `dialogue.gd:120-160`). Repairer/Trader have zero barks — all 8 barks are
  Alba/Elyra. Tomas Reed and Captain Vey do not speak or appear in any
  player-facing string in `data/` (grep: no Tomas; "Veywatch" appears only
  as a place name in main-dialogue early-arrival stage lines, no Vey).
- **Later-chapter quarantine:** `data/` holds only the two Ch.1 files, both
  `chapter: 1, play_window: ch1, text_only: true`; no Ch.2+ dialogue,
  no `sq_west_names_tomas_sold` data — Tomas stays quarantined paper per
  §31.1. Nothing beyond outline exists to leak.
- **Beats:** offer (accept/defer, no branching outcome — fixed story held)
  → take pot → Millow + ford deliveries → cart push → sit/eat complete,
  plus progress, abandon/re-accept lines (7 sequences, 45 line entries +
  1 choice node with 2 options; index/README claim "46 dialogue lines",
  counting the choice options as lines — see D8). Voice is consistent:
  Alba warm/directive, Elyra short/literal, both new speakers functional
  and unnamed. No creator/entity/respawn reference; naming precedes meal.
- **Journal knowledge rule:** completion journal line is verbatim §31.4
  ("Alba fed me before she knew whether I would stay…", data line ~490);
  no "before she knew my name" wording anywhere. Other journal lines only
  record witnessed events, written at their beats.
- **Reward design:** knowledge + world change only — codex
  `codex_west_alba_soup` + shared-table-stays-set toast, granted once on
  complete-scene end (`reward_rule`, data:42). No gear, XP, currency,
  form/skill unlock, or story flag — correct for §27 no-gear and §30.2
  (no exploration reward grants a required story flag early).
- **Save shape:** quest state machine (`not_offered/offered/active/
  abandoned/complete`), `delivered_millow/ford`, `cart_home`,
  `pot: kitchen/carried/returned` persisted and validated with cross-field
  sanity (complete ⇒ both deliveries + cart home) in `save_game.gd:24-48`
  and `_validate_quest`. Choice `sets` are applied by the integrator, not
  the dialogue UI (`main.gd:251-279`) — correct separation.
- **Diegetic gating (design):** quest opens from Alba in person after the
  meal, objectives are place+person ("repairers at Millow", "trader at the
  ford"), no timer/fail, cart not targeted, pot returns to kitchen rather
  than deleting — all §30.3/§30.4-conformant on paper.

## Defects

### D1 — BLOCKER: quest is unreachable in play (no wiring)
`main.gd` starts exactly one dialogue sequence in the whole game:
`ch1_wake` (`main.gd:190`). No caller anywhere starts any
`sq_second_bowl_*` sequence or line; there is no Alba NPC/interactable, no
Millow, no ford, no pot, cart, or shared-table object in `main.gd` or
`scenes/main.tscn` (grep: Millow/ford/Alba absent from scene code). The
world is still the linear battlefield → banner road → boss → Briarford
greybox (`main.gd:3,11-19`), so the §30.7 open West region the quest
routes through does not exist yet. Data + save + choice-sets plumbing are
integrated; the quest itself is not.
**Fix:** integrator ticket — Alba interactable gated on both flags, pot
pickup (dash off while carried, per objective 0), Millow door + ford camp
interactables, cart-push escort, set-place sit interact; each fires its
sequence and writes its state fields. Until then status is "data
candidate, not in game" — do not quote as implemented.

### D2 — BLOCKER: `flag_first_meal_done` is never set
The only flag set in live code is `flag_region_west_open` on boss cleanse
(`main.gd:670`). `flag_first_meal_done` appears only in a doc-comment
example and the save self-test (`save_game.gd:14,271`). The main-dialogue
meal sequence (`ch1_briarford`) carries no `sets`, and
`_on_dialogue_finished` (`main.gd:236-244`) only records seen-dialogue.
So even with D1 fixed, the §31.1 two-flag gate can never open; worse,
`flag_region_west_open` alone currently means "boss dead", i.e. the region
"opens" before the meal/naming beats it is supposed to follow.
**Fix:** set `flag_first_meal_done` on `ch1_briarford` finish (not on
skip-before-viewing — see D5), and confirm the intended semantics/order of
`flag_region_west_open` vs the meal in the integrator ticket; the quest
offer check must require both flags AND `state == not_offered/offered`.

### D3 — MAJOR: play-window retirement (§31.3) is unenforced
`play_window: ch1` exists only at file level (data:5). No objective, bark,
journal, or reward item carries its own `play_window` field (0/5, 0/8,
0/8, 0/3), contradicting `data/README.md:5` ("Every string carries
`play_window: ch1`"). Nothing in `dialogue.gd`/`main.gd` checks chapter
before starting a sequence/line, and the save has no journal/codex fields
at all — so "unlocked codex stays readable, locked codex cannot unlock
late, incomplete quest waits for an aged pass" (§31.3) is currently
unrepresentable, and Ch.1 lines would happily play in Ch.2+.
**Fix:** add per-item `play_window` (or a validator rule inheriting the
file value, with README corrected); gate `start_sequence/start_line` on
`save.state.chapter`; add persisted `journal_unlocked`/`codex_unlocked`
ID lists to the save schema (migration-safe) so reward/journal survive
chapter close as historical text.

### D4 — MAJOR: conditional sequences play wrong if started as sequences
`sq_second_bowl_progress` (7 lines) and `sq_second_bowl_abandon_reaccept`
(7 lines) are bundles of mutually exclusive `when:`-gated lines. They are
only correct via `start_line(id)` one at a time (README notes this), but
nothing enforces it: `start_sequence("sq_second_bowl_progress")` plays all
seven contradictory Alba lines back-to-back, and `validate_data()` does
not flag it. There is also no selector code mapping quest state → line id,
and no abandon trigger/UI at all (state `abandoned` is unreachable).
**Fix:** mark these sequences `"conditional": true` in data, reject them
in `start_sequence` (or in the validator), and ship the state→line
selector + an abandon affordance (e.g. returning the pot / journal action)
in the D1 integrator ticket.

### D5 — MAJOR: skip semantics break quest state
`allow_skip` is unconditionally true (`dialogue.gd:35,235`) and
`_on_dialogue_finished` ignores `skipped` (`main.gd:236`). Skipping the
offer at the choice node finishes the sequence with no `sets` applied —
quest stuck at `not_offered` with the sequence marked seen. Objective 4
says the complete scene is "skippable after first viewing", but first
viewing is skippable too, and the reward rule ("granted once on complete
scene end") has no grant code and no once-only guard (the data's
`completion_flag: state_sq_west_second_bowl_complete`, data:40, is never
written anywhere; save uses `state == complete` instead — pick one).
**Fix:** disable skip on the offer choice (or treat skip-as-defer);
grant reward + journal + codex in the finish handler for
`sq_second_bowl_complete` guarded by `state != complete`, including on
skip-after-first-viewing; reconcile `completion_flag` vs quest `state`.

### D6 — MINOR: objective_index cannot express either-order deliveries
Objectives are indexed 1 = Millow, 2 = ford, but deliveries are specified
"in either order" (README:11,20-21). A single `objective_index` 0–4
cannot show both pending objectives or ford-done-first; HUD would point at
Millow after a ford-first delivery. The two `delivered_*` bools already
carry the truth.
**Fix:** derive displayed objectives from `delivered_millow/ford` (both
shown until done, §30.4 place+person, no pin-chase); keep
`objective_index` only as coarse phase (0 pot, 1 deliveries, 2 cart,
3 sit) or drop it from HUD logic.

### D7 — MINOR: doc 06 speaking ledger contradicts §31
Doc 06:730 still carries the withdrawn ambient exception ("38 barks /
~15 roles do not count") and a grandfather/repayment framing, while
canon §31.2 (gdd-canon.md:3132-3141) withdrew that exception and fixes
the ledger at 2/2 full with Repairer + Trader. Canon wins, but doc 06 is
the canonical roadmap and will mislead the next ticket.
**Fix:** docs ticket (not canon): replace the doc 06:730 disposition with
the §31.2 ledger; keep the side-quest row (733), which is already correct.
Doc 02's Cycle 4/5 note (~670) is consistent with §31.

### D8 — MINOR: counts and small text/spec nits
- "46 dialogue lines" (README/index) = 44 spoken lines + 2 choice options;
  state the counting rule or correct to 44+choice.
- Codex body ("Names fill the margins", data ~503) describes a kitchen
  note Elyra never sees handed over in the complete scene — journal
  knowledge rule (§31.4) is about journal/codex recording only witnessed
  things. **Fix:** add a handover beat (Alba gives/shows the note) or
  reword to what Elyra witnessed at the table.
- Ford journal ("made room on the log") and Millow journal ("opened the
  door as I reached it") add staging not in the dialogue (trader says
  "Sit", repairer speaks first at the door). Harmless, but staging must
  match when D1 builds the scenes — note for integrator, or trim.
- Complete scene has Repairer + Trader already at Alba's table with no
  arrival beat; acceptable ellipsis, flag for staging so they are not
  visibly teleported in view.

## Proposed fix order (tickets, no canon change)

1. **Integrator (D1+D2+D4+D5):** Alba/pot/Millow/ford/cart/table
   interactables in the open West greybox, both-flag offer gate,
   `flag_first_meal_done` on meal finish, conditional-line selector,
   abandon affordance, skip/reward-once rules. Acceptance: full quest
   playable both delivery orders, defer/abandon/re-accept, save/reload
   mid-quest, autotest extended beyond the current choice-sets check
   (`autotest.gd:95-102` only proves data validity + one `sets` apply).
2. **Data/save (D3+D6+D8):** per-item `play_window` or validator
   inheritance + README correction, chapter gate in dialogue start,
   journal/codex persistence, objective display from delivery bools,
   codex handover beat, line-count rule.
3. **Docs (D7):** doc 06:730 ledger row aligned to §31.2; mirror second.

**Status honesty:** Second Bowl text/data = candidate, spec-conformant;
in-game = not implemented (unreachable). Gate 1A unchanged by this audit.
