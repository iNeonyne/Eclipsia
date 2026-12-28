# Quest/Dialogue/Combat lane — 2026-12-28

Base HEAD `ead539c` + parallel uncommitted lanes (untouched:
main_3d/elyra/save_game/shard_forms/input_buffer/telegraph_marker_3d,
.github). No asset edits, no commit/push/APK. Engine Blazium
0.9.149 headless, `--aw-file=res://tests/gdscript/<t>.gd`.

## Audit verdicts

- Ch.1 chain COMPLETE in data/code: wake → first_fight → found →
  sanctuary (Dawnbrand resonance) → naming → boss_intro →
  boss_outro → briarford meal (+west-open) → optional Second Bowl →
  close (chapter→2). 15 main sequences / 123 spoken lines + 1
  waived single-option choice (naming); 6 early solo/escort
  variants; trigger contract covers all 22 sequences, no orphans,
  no cycles, no forbidden terms, speakers within ledger 2/2
  (Elyra/Nia/Maren Holt/Sister Alba + Millow Repairer + ford
  Trader). Index counts match data exactly.
- Second Bowl COMPLETE: 7 side sequences / 44 spoken lines +
  accept/defer choice, conditional progress (7) and
  abandon/reaccept (7) selector lines, 5 objectives, 8 barks,
  9 journal, 3 codex/world rewards, either-order deliveries,
  once-only reward, ch2+ retirement.
- Sanctuary/fast-travel: closed service list, shrine =
  examine/resonance only (never respawn/fast-travel), discovery
  gated travel/respawn, pure can_fast_travel_to/next target.
  Ledger lives outside scope (world/sanctuary_ledger.gd).
- Combat (corrupted_remnant): drawn polygon = strike polygon,
  0.45 s windup floor, boss phases 66/33%, token cap via Main.
- Ch.2 Cinder Halo: flag machine complete, dialogue MISSING /
  not authorised (sequence_id null per beat, flagged not
  invented) — canon gap, not a code bug. Ch.3: outline-only flag
  chain, no dialogue/canon text, Ashwing survived never defeated.

## Bugs fixed (in scope)

1. `quest_second_bowl.gd` — main-chain once-only enforcement:
   `ch1_boss_intro` sets no flag, so its gate re-opened on every
   arena entry until boss death despite repeat=once.
   `can_start_main_sequence` now refuses `already_seen`.
2. `quest_second_bowl.gd` — delivery/cart scenes repeat=once:
   fed door / cart-home no longer replay (`already_delivered`,
   `cart_already_home`).
3. `quest_second_bowl.gd` — `reaccept()` now requires meal +
   west-open flags (raw abandoned state could activate early);
   `select_reaccept_line()` refuses not-offered/complete;
   `return_pot()` refuses in retired ch2+;
   `apply_choice_sets()` refuses non-zero objective_index instead
   of silently ignoring it.
4. `quest_second_bowl.gd` — story unlock derivation added
   (`story_unlocks/can_use_form/can_use_skill/can_use_ultimate`):
   Dual spawn, Dawnbrand at resonance flag, Sword ch2, Scythe
   ch4, ultimate ch8; S2/S3 locked (milestone source not in save
   state — gap flagged, not invented). Enforcement on the 3D
   path still needs integrator wiring (below).
5. `data/dialogue_sq_west_second_bowl.json` — all 8 barks now
   require both opens-after flags (active/post/pot barks had no
   flag gate; raw active state leaked barks pre-meal).
6. `dialogue.gd` — unknown start_line refuses instead of
   replaying whole sequence; missing authored `next` ends
   instead of falling through into the other choice branch;
   validate: choice option → `__end__` legal, empty choice text
   fails, quest titles forbidden-term linted; opt-in
   first-viewing skip guard (`first_viewing_skip_guard` +
   `set_seen_sequences()`, default off).
7. `sanctuary.gd` — unknown kind grants NO services (was full
   sanctuary list, fail-open); shrine prompt says "examine"
   (was "rest at"); ledger discover only on transition.
8. `corrupted_remnant.gd` — pre-tree boss damage uses boss HP
   (was normal 80); demoted-boss revive resets HP/aggro;
   strike-evade guard tolerates target without `hp`.
9. `quest_ch2_cinder_halo.gd` — wrong-chapter dialogue verdict
   carries reason; dialogue beats type-guarded.
10. New `tests/gdscript/test_quest_dialogue_lane.gd` (9 tests).

`quest_chapter3.gd`: audited, no change (already_set replay in
ch4 is idempotent-harmless; inconsistent with ch2 refusal, noted).

## Tests (logs/ in this dir; *.log gitignored)

PASS: test_quest_dialogue_lane (9/89), test_dialogue_walk_ch1
(6/459), test_second_bowl_quest (11/190), test_quest01_lint
(6/416), test_dialogue_trigger_coverage (8/206),
test_enemy01_remnant_boss (10/5808), test_ch2_greybox (3/39),
test_chapter3_greybox (3/43), test_ch1_playthrough (2/24).

FAIL (environment, not this lane): test_story_chain_main,
test_gameplay_quest_lane — headless `--import` timed out at
300 s / 41% (logs/00-import.log), so main-scene tests drown in
missing `.godot/imported/*.ctex` load errors (816 / 2330 failed
loads) plus a parallel-lane crystal-count assert. Rerun after a
complete import on a quiet tree. Baseline pre-fix
test_dialogue_walk_ch1 also failed only on missing imports.

NOT RUN: full suite, device/APK, visual/QC passes.

## Exact integrator patches still needed (out of scope files)

1. Story unlocks on 3D path (PH-CODE-06): in main_3d, gate
   `_on_form_swap()`/`player.cycle_form()`, skill input
   (`player.try_skill`), `player.try_ultimate()`, HUD next-form,
   and `_apply_loaded_state` form restore on
   `SecondBowlQuest.can_use_form/can_use_skill/can_use_ultimate
   (save.state, …)` (or add the same gates inside
   combat3d/player_proto set_form/cycle_form/try_skill/
   try_ultimate). Today all 3 forms/9 skills/ultimate are usable
   from spawn in ch1.
2. Skip policy: main_3d set `dialogue.first_viewing_skip_guard
   = true` and `dialogue.set_seen_sequences(state.seen_dialogue)`
   on load/after finish; else first-viewing skip remains possible
   (flag layer applies it, meal excepted).
3. Alba routing in main_3d `try_alba_interact`: deferred
   (offered) state replays full offer, reoffer line unreachable;
   abandoned state calls `select_progress_line` (returns "")
   instead of `select_abandon_line` + `reaccept()`, so abandon →
   reaccept is unreachable in game. Decide reoffer-then-offer
   alternation (canon/design call, not changed here).
4. `Sanctuary.restore_discovered()` cannot un-discover in the
   ledger (no undiscover API in world/sanctuary_ledger.gd);
   slot-load must re-import ledger state (main_3d already does)
   or ledger needs `undiscover(id)`.
5. S2/S3 crystal-milestone unlock state has no save source;
   needed before skill slots 1/2 can ever unlock honestly.

## Canon flags (not changed)

Ch.2 dialogue unauthorised/missing; Ch.3 outline-only; naming
choice single waived option; Second Bowl optional before close
(close retires it, Alba routing enforces complete-first in main).
