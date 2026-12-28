# TESTFIX-01 — legacy combat asserts (maker, not QC)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Chapter 1 NOT READY; device/feel/listening/playtest **NOT RUN**.

## Oracle verdict: production correct, legacy test wrong
- Playbook 17: Recovery exits on timer → Chase/Orbit, "the punish
  window is visible"; per-attack/per-enemy cooldowns start at/after
  Recovery end and prevent instant re-grant; recovery 0.5–1.0 s so
  dash-out → punish is real.
- Playbook 25: recovery is the non-actionable price before the
  actionable frame; cancels open only in (late) recovery.
- combat01/enemy01: telegraph ≥0.45 s, caps/tokens hold; ENEMY-01
  defect 3 — `can_windup()` including RECOVERY let enemies re-windup
  / chase-move through the 0.8 s punish window. Production now
  `can_windup()` = IDLE/CHASE only, `begin_recovery()` = 0.8 s.
  No production code touched or weakened.

## Change (only `tests/gdscript/test_combat3d.gd`)
`test_arena_telegraph_strike_and_dodge`: isolate dummy 0 (others'
cooldowns held, else they add telegraphs during tick-out); after the
dodged strike, zero arena cooldown and assert no re-windup +
`can_windup()` false during recovery (new punish-window pin); tick
out recovery (60×0.016 s, cooldown held), assert `can_windup()`
true; original no-i-frames strike assert unchanged.

## Proof (headless Blazium 0.9.149, per-file `--aw-file`)
- Pre-fix `test_combat3d`: 17 tests, 181 passing / **2 failing**.
- Post-fix `test_combat3d`: 17 tests, **186 passing / 0 failing**
  (+2 fixed, +3 new asserts).
- Combat+enemy subset (enemy01, combat01, combat3d, enemy_lane,
  combat_kit, combat_lead, combat_telegraph_vfx, combat_vfx,
  shard_forms): **107 tests / 10,249 asserts PASS, 0 failing**
  (was 10,244 passing + 2 failing).
- Main parse error (`_on_dialogue_line_shown`): **no longer
  present** — `test_main_integration` 8 tests / 95 asserts PASS;
  main not edited (audio02 lane).

## Owed
Independent code QC (maker ≠ QC); full Autowork on frozen tree;
device touch/feel/FPS, listening, Neonyne verdict — NOT RUN.
Rollback: revert the one test function.

CHANGELOG: TESTFIX-01 legacy test ticks out 0.8 s recovery punish
window + pins no-re-windup; subset 107/10249 PASS, main parse clear.
