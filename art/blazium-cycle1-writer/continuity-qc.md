# Continuity QC — Blazium Cycle 1 (independent, maker of none)

Scope read: skill `eclipsia_game_dev`; `ruinlight-design/gdd-canon.md` §30–§34
(lines 3046–3380); handoff doc 06 + `ruinlight-design/roadmap.md` mirror;
project `~/workspace/Eclipsia-Godot` dialogue (`data/*.json`,
`scripts/dialogue.gd`, `scripts/shard_forms.gd`). No files edited except
this report. Defect IDs D1/D7/D8/D14 traced to the Cycle 7 writer pack
(`your_files/cycle7-writer/validate_cycle7_writer.py` + `logs/validate.txt`),
whose patched copies live under `cycle7-writer/maker/patched/` — **not** in
the live docs (live hashes match neither the manifest before- nor
after-SHA; later edits, e.g. canon §34, landed on top). All verdicts below
are against the **live** files.

## Verdict summary

| # | Check | Verdict |
|---|-------|---------|
| 1 | Second Bowl is Ch.1, one side quest, correct gates + journal | **PASS** |
| 2 | Tomas scope (Ch.2+ quarantine, silent/absent in Ch.1) | **PASS** (stale pre-§31 wording noted) |
| 3 | Speaking ledger 2/2 in project data/code | **PASS** |
| 4 | Alba leak (no creator/entity/church-political knowledge) | **PASS** |
| 5 | Shard-count wording / 12-pool | **FAIL — flagged** (player text clean; code hardcodes an uncited 12) |
| 6 | D1 doc alignment (ledger in doc 06) | **FAIL** |
| 7 | D7 doc alignment (doc 05 forms/Form button/Ch.8 ult) | **FAIL** |
| 8 | D8 doc alignment (no swords/spears/bows/shields forms) | **FAIL** |
| 9 | D14 doc alignment (§32.6 acceptance in doc 06) | **FAIL** |
| 10 | Roadmap mirror == doc 06 | **PASS** (byte-identical; both stale together) |

Overall: **dialogue continuity PASS; doc alignment FAIL.** Nothing here
upgrades any asset/gate; dialogue remains candidate per its own status field.

## 1. Second Bowl Ch.1 — PASS
- Canon §31.1 (gdd-canon.md:3126–3131): opens Ch.1 after
  `flag_first_meal_done` + `flag_region_west_open`, the one Ch.1 side quest;
  Tomas quest stays Ch.2+.
- Doc 06 agrees: header note (06:39–41), scope ledger (06:733, West 2/2,
  inside ≤1 newly-unlocked/chapter cap), changelog (06:1310).
- Data agrees: `data/dialogue_sq_west_second_bowl.json` — `chapter: 1`,
  `play_window: ch1`, `opens_after_flags` exactly the two flags above.
- Journal line matches §31.4 verbatim: "Alba fed me before she knew whether
  I would stay. I carried food to two doors. The pot was heavy. That seemed
  correct." (`jrnl_sq_west_second_bowl_complete`); no "before she knew my
  name" wording anywhere in player text.

## 2. Tomas scope — PASS
- Canon §31.1–31.2: Tomas quest Ch.2+ quarantined as paper; "Captain Vey and
  Tomas Reed do not speak in Ch.1."
- Project: zero occurrences of Tomas (speaker, name, or player text) in
  `data/*.json`, `scripts/`, `scenes/`; only Veywatch-the-place appears
  (early-arrival sequences), never Captain Vey. `docs/ASSETS.md:45–49`
  quarantines Tomas/Vey HD art out of Ch.1.
- Note (not a fail): pre-§31 canon wording still places Tomas trading in
  Millow (gdd-canon.md:928, :1537) with no inline superseded marker; §31's
  blanket "supersedes any older wording that conflicts" covers it legally,
  but a reader landing on :928 first will be misled. Same class as D5 in
  the Cycle 7 pack, which is also not live.

## 3. Speaking ledger — PASS (project) / see D1 (docs)
- Canon §31.2: Elyra/Nia/Maren/Alba + Millow Repairer (#1) + ford Trader
  (#2), unnamed, quest-scene only, no ambient exception, cap 2/2 full.
- Measured speaker sets: main = {elyra, nia, maren, alba, stage};
  Second Bowl = {elyra, alba, repairer, trader}. Union = exactly the ledger.
  Repairer/Trader appear only inside Second Bowl sequences, no barks.
- `data/dialogue_index.json` and `scripts/dialogue.gd:26–32`
  (`SPEAKER_NAMES` allowlist, "any other speaker id fails validation")
  state the same ledger. Both files carry `play_window: ch1` (§31.3).

## 4. Alba leak — PASS
- All 38 Alba lines audited (7 main + 31 Second Bowl): food, register,
  table, soup, sleep only. No Aevon/creator/entity/divine-weapon/
  abomination/church-politics content in any player-facing string in either
  file; Alba stays the warm non-political priestess of canon :934–939.
- Knowledge order holds: sequence order is `ch1_naming` before
  `ch1_briarford`, so Alba using "Elyra, then" at the meal does not leak a
  name she could not know (§31.4 naming-precedes-meal).

## 5. Shard-count wording / 12-pool — FAIL (flagged, as briefed)
- Player text: **clean** — no numeral/word shard count in either dialogue
  file (regex over all `text` fields, incl. journal/codex strings).
- Canon §32 (gdd-canon.md:3160–3219) contains items 1–6 only: **no 12-pool,
  no total shard count, no §32.7**. §32.4 bounds Dual Blades at 3–4 segments
  per hand and leaves Sword/Scythe counts open.
- Code nevertheless hardcodes the count and attributes it to §32:
  `scripts/shard_forms.gd:8` "12 discrete, countable white shard segments",
  `:42 const SHARD_COUNT := 12`, `:357` "12 discrete shards … (§32)".
  That attribution is false as canon stands — §32 mandates countable,
  gapped shards, not twelve of them.
- The 12-pool exists only in the unapplied Cycle 7 patched canon
  (`cycle7-writer/maker/patched/ruinlight-design/gdd-canon.md:3225–3226`,
  proposed §32.7: 12 = 4L/5M/3S, allocations 8+4 / 9+3 / 10+2). Even that
  proposal does not match the code: `shard_forms.gd` allocates Dual 8+4
  orbiting, Sword 12+0 (8 blade + 2 crossguard + 2 grip), Scythe 12+0
  (6 shaft + 6 crescent). So three sources, three stories: canon silent,
  patched proposal 8/9/10-in-arrangement, code 8/12/12.
- Fix owed (coordinator/writer, not done here): either record the pool in
  canon §32 as a numbered item with allocations matching the code, or
  strip "12 … (§32)" from code comments and treat 12 as a candidate tuning
  constant. Until then no doc/code may cite §32 for the number.

## 6. D1 — FAIL (live doc 06)
Cycle 7 definition: doc 06 states ledger 2/2 with Repairer (#1)/Trader (#2)
and drops the ambient exception + C2 repayment. Live doc 06:730 still says
the opposite: "Over by 1. GRANDFATHER … repayment: C2 ≤1 … Ambient exception
(D-L2/D-S5): unnamed one-line ambient role speakers … 38 barks / ~15 roles,
do not count against the named speaking-production cast cap" — directly
contradicting canon §31.2 ("there is no ambient-speaker exception (Cycle 3
exception withdrawn)"). "2/2 full" and "Repairer (#1)" are absent from doc 06.

## 7. D7 — FAIL (live doc 05 / doc 02)
Live doc 05 still carries the pre-§27 model: "automatic crystal form; no
manual switching" (05:290), "Eclipse Requiem ultimate Ch.9" (05:294; canon
§27/skill: form ultimates Ch.8), "activation auto-transforms the crystal
weapon form" (05:355). No "Form button cycles" in doc 05. Doc 02:65 repeats
"auto-transform per skill; no manual switching". Canon §27 + §32.2 (Form
button cycles, 0.35 s morph travel) govern; docs 02/05 contradict them.

## 8. D8 — FAIL (live canon early section, doc 00, doc 01)
"swords, spears, bows, shields" as shard forms still present at
gdd-canon.md:232, doc 00:138, doc 01:55 — the latter two labelled
"Confirmed". Canon §32.5 partially mitigates inside canon itself (spear/bow
forms in superseded sections are history), but docs 00/01 present the list
as current confirmed design with no §32 pointer, contradicting the
three-form identity law (§27/§32.4).

## 9. D14 — FAIL (live doc 06)
Doc 06 contains zero occurrences of "§32.6" and no freeze-frame acceptance
wording; the §32.6 still-frame test (countable gapped shards or fail) is not
in the roadmap/acceptance doc where QC would look for it.

## 10. Mirror — PASS
`diff` doc 06 vs `ruinlight-design/roadmap.md`: identical (same SHA-256
`f2b0abb0…`). The mirror discipline holds; the content both carry is stale
per D1/D14 above.

## Mutation / negative checks (in-memory, nothing written)
- Speaker allowlist: live union ⊆ ledger set; mutating one `nia` line to
  speaker `tomas` is caught (set no longer ⊆ allowed). ✔ red-capable
- Journal rule: live text has no "before she knew my name"; mutated string
  is detected by the same substring check. ✔
- Shard count: live player text regex-clean; mutating "Her white shards
  rise" → "Her twelve white shards rise" is caught. ✔
- D-checks are substring counts on live files (D1/D7/D8/D14 above); each
  FAIL is a present forbidden string or absent required string, re-runnable
  with grep — not a judgement call.

## Recommended routing
Writer/coordinator: apply or re-derive the Cycle 7 doc-alignment pack
against current live docs (it predates §34; do not apply blind), decide the
12-pool canon question in §5, and re-run this QC. Dialogue data itself
needs no continuity change.
