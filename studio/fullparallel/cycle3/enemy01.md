# ENEMY-01 — remnant/boss proof (maker, not QC)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Chapter 1 NOT READY; device/feel/listening/playtest **NOT RUN**.
Playbooks 17/18/76 sections via finder; combat01.md read.
Pre-fix probe failed to parse: no RETURN state / home_position
(leash/reset did not exist in dummy/arena).

## Defects fixed
1. **No leash/deaggro.** CHASE never exited; recovery always
   re-chased. Added RETURN (appended enum, ints unchanged),
   home_position (set at configure/spawn), lose/home-leash =
   aggro×1.5 (hysteresis, tuning proposal), return ignores target,
   arrival resets HP/poise/phase/status; damage aggros from
   IDLE/RETURN; no-target tick deaggros to IDLE (main-safe: main
   owns authored leash and ticks without target).
2. **Alive cap broken by respawn.** Spawn counted alive only:
   kill 1 of 6, spawn a 7th, respawn made 7 alive. Spawn now
   counts pending respawns (dead non-boss), rejects unknown
   archetypes; respawn retries if cap full, revives at home post
   with 0.8 s spawn-grace cooldown (was: on corpse, cooldown
   possibly 0 beside player).
3. **Recovery was not a punish window.** `can_windup()` included
   RECOVERY (re-windup / main chase-move during 0.8 s recovery).
   Now IDLE/CHASE only; begin_windup/active/recovery guarded.
4. **Same-frame grant stacking.** Up to 3 windups could start one
   frame. Arena grant spacing 0.3 s (17 §8.1); separation no
   longer shoves WINDUP/ACTIVE bodies off their markers, clamps.
5. **Poise never decayed** (76): gauge refills 25%/s after 3 s
   quiet. **Hyperarmor judged at hit time**: phase-crossing hit
   cancelling boss windup no longer also breaks poise.
6. **Non-finite poisoning**: take_hit/status apply/tick (dummy,
   status, arena) refuse NaN/INF/negative delta.
7. **2D CorruptedRemnant** double-threshold burst emitted only
   [3]; now [2,3] like 3D. Token release on phase/death proven.

## Measured (headless, 1/60 ticks)
Aggro 9 m boundary, chase, windup→14 dmg strike→recovery, death
cancels marker/token once; leash return/reset/re-aggro; poise
decay/break ×1.3 vuln/immunity/re-break, bruiser+boss hyperarmor;
boss exact 396/600→P2, 198/600→P3, signals once, double-cross
[2,3], killing blow no phase, params ≥0.45 s/token 2 all phases,
DoT phase-cross + death; slow ×0.55, icons ≤3 priority
control>vuln>DoT; mixed roster (boss+bruiser cost 2 + 4) 30 s:
alive ≤6, tokens ≤3, telegraphs ≤3, grants ≥0.3 s apart, boss
and bruiser both got tokens (no starvation).

## Proof
New `tests/gdscript/test_enemy01_remnant_boss.gd`: **10 tests /
5808 asserts PASS**. Combat+enemy subset (enemy01, combat01,
combat3d, enemy_lane, combat_kit, combat_lead,
combat_telegraph_vfx, combat_vfx, shard_forms): **107 tests /
10244 passing, 2 failing asserts** — both in legacy
`test_combat3d.test_arena_telegraph_strike_and_dodge`, which
zeroes cooldown and expects re-windup 0.16 s after strike
(defect 3); that file is outside ENEMY-01 touch list, integrator
must tick out recovery there. `test_main_integration` currently
fails on a main parse error (`_on_dialogue_line_shown`), not
touched here.

## Files / rollback
Changed: `scripts/combat3d/remnant_dummy.gd`, `arena.gd`,
`status_effects.gd`, `scripts/corrupted_remnant.gd`; added test
above + this report. Nothing else touched.
Rollback: revert those 4 files to pre-ENEMY-01 state and delete
the new test (no data/save/canon change).

## Owed
Independent code QC (maker ≠ QC); integrator update of the 2
legacy asserts; grant spacing is arena-only — main's own
telegraph cycle needs the same spacing/cap proof (main forbidden
here); full Autowork on frozen tree; device touch/feel/FPS,
listening, Neonyne verdict — NOT RUN. No `.uid` for new test yet.

CHANGELOG: ENEMY-01 leash/return/reset, respawn cap+home+grace,
recovery punish window, 0.3 s grant spacing, poise decay,
hyperarmor-at-hit-time, non-finite guards, 2D phase signals;
+10 tests/5808 asserts PASS, subset 107 tests 2 legacy asserts owed.
