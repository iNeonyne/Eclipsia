# QUEST-02 — writer + seen fixes (maker, QC owed)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks 13 §3.3/5.6/7, 64 §10/11/12. Canon §36 close unchanged:
Nia's want stays witnessed, Maren's silence untouched.

## PASS / FAIL
- PASS line budget: `dlg_ch1_close_want_01` 92→84 chars (≤90).
  Before: "Tomorrow I want the Millow herb run. Trust me with it.
  A healer's place is earned, isn't it?"
  After: "Tomorrow I want the Millow herb run. Trust me.
  A healer's place is earned, isn't it?" Same want/voice; all
  main lines now ≤90.
- PASS codex budget: `rwd_sq_west_second_bowl_codex_body`
  15→66 words (40–150). Before: "Bread, herbs, water, patience.
  Alba measures nothing. Names fill the margins. No sermon in it."
  After keeps that spine, adds Alba-register detail only
  (register margins, second helpings not charity/debt, table stays
  set); no shard/Dawnbrand/entity knowledge, nothing load-bearing.
- PASS seen-backfill (`scripts/save_game.gd` validate): early 6/6
  sequences backfill from their `flag_early_*_seen` flags;
  `ch1_boss_intro` backfills from defeated/outro/meal/close flags.
  Pre-defeat: a save with no usable `seen_dialogue` list at all
  (legacy/corrupt) + `flag_elyra_named` is treated as intro-viewed
  so it cannot re-fire; current saves always carry a seen list, so
  first viewing is never skipped. Reserve widened MAX-16→MAX-24.
- TICKET (not done): world-table reader for `flag_shared_table_set`
  needs scene/world staging (main_3d/world owner, forbidden here);
  a SaveGame-only helper would be dead code. Spec: on load/complete,
  world owner reads flag (SaveGame already mirrors it from quest
  completion) and stages shared table outside Alba's kitchen,
  idempotent, persists ch2+. Waiver `future:world_table_staging`
  stays until then.

## Tests
- Probe (headless validate, 5 cases PASS): legacy named/no-seen →
  `[ch1_naming, ch1_boss_intro]`; current named/seen=[] →
  `[ch1_naming]` only; defeated/seen=[] → `[ch1_boss_intro]`;
  early flags → matching early sequences; fresh → `[]`.
- Autowork full run: quest01 lint 6/6, save subset
  (save_game 14, corpus 21, save01 8, save02 3, narrative 6,
  dialogue/second-bowl/story) 0 FAIL. Full suite: 356 tests,
  19,112 passing / 15 failing asserts, all 15 in
  cycle4/5 integrator tests (+cycle8 parse error), outside this
  scope/parallel tree; process hung at exit (timeout 124) after
  summary. Not claimed as full PASS.

## CHANGELOG
`data/dialogue_ch1_main.json` 1 line; `data/dialogue_sq_west_
second_bowl.json` codex body; `scripts/save_game.gd` seen-backfill
+ reserve. No canon outcome, quest semantics, main_3d, Ch2, MC,
GitHub, APK touched.

## Rollback
Pre-edit copies `/tmp/quest02-backup/` (ephemeral; sha256 heads:
main 6d7c5f35, sq 582de23f, save 02e6d0a6). Restore those 3 files.

## QC owed / NOT RUN
Independent writer/continuity + code QC (maker ≠ QC), world-table
reader ticket above, frozen-tree full Autowork, device/touch/
playtest/listening/Neonyne verdict: NOT RUN. Gate 1A 0/2;
Chapter 1 NOT READY.
