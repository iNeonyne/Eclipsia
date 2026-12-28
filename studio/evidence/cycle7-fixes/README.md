# Cycle7 maker fixes — scout home placement + boss damage tiers

Date: 2026-12-28. **Maker only — independent QC owed; no
self-QC verdict claimed. Look/device/playtest/listening
NOT RUN.** No git add/commit/push, no `workflows/` touched,
no asset created or edited — data/code/tests only. Fixes the
two qc-cycle6 findings: NPC routes scout FAIL (home inside
cottage_a collision) and CAST8-03 D1/P2 (boss damage tiers
synced at generic 50/25 instead of 121 §4 phases 66/33).

## Fix 1 — scout_cartographer home/route (npc_staging data)

Old: home (10.8,7.8) inside cottage_a (10.2,9.6)
`cottage_main_collision`; loop (10.8,7.8)/7 → (12.2,5.8)/4 →
(13.6,8.8)/6 → (12.4,10.4)/5, period 34.7 s; home legs
8/41 + 16/41 probe hits (replicated exactly before moving).

New (`DETAILED_STAGED` + `ROUTES` in
`game/scripts/world/npc_staging.gd`, dwell pattern kept):
home **(9.6,6.2)/7** SE junction north verge (1.8 m north of
the (9.5,8) signpost his `home_target` faces, 1.7 m west of
guard_captain's post — pair w/ guard kept) → (12.2,5.8)/4 →
(13.2,8.4)/6 → (11.4,7.0)/5. Period **33.4 s** at 0.85 m/s.
Bounds: max POI-from-home 4.22 m, max POI-from-plaza (0,2)
14.67 m (inside 16 m lazy-bind), min leg 1.97 m, nearest
service prompt hearth (6.2,4.6) 3.76 m from home (no prompt
claim), every POI ≥2.86 m from cottage_a centre.

Placement search note: west/south loops around the cottage
were probed and rejected — the yawed cottage footprint
reaches x≈7.7 at z 9–10 and the S dressing banner (7.5,11)
blocks the south-west legs; the north/east verge is the
clear ground near the junction. No cottage/dressing moved.

### Physics probe (maker-run, temp probe deleted after)

Instantiated `briarford_models.tscn` + `AuthoredDressing`,
sphere **r0.30 at y0.9, 41 samples/leg**, `intersect_shape`
against live collision, every detailed-NPC leg:
**25 legs, 0 hits** (scout 4/4 legs 0/41). Leg count note:
cycle6 maker/QC said 24 legs; recount is 25 (3+3+5+4+5+5),
all 25 probed here. Probe log ephemeral
(`/tmp/cycle7_probe.log`).

### Tests

`test_npc_routes_cycle6.gd`: new
`test_scout_home_clear_of_cottage` pins home (9.6,6.2),
≤2.0 m to signpost, ≥3.0 m home / ≥2.5 m every POI from
cottage_a centre (stronger than the 1.4 m centre table that
missed the rect footprint), period 33.4 s. Curated obstacle
table gains the S dressing banner (7.5,11) r0.5.

## Fix 2 — boss damage-variant tiers 66/33 (121 §4)

- `game/scripts/hd2d/damage_variant.gd`:
  `BOSS_TIER1_ENTER=0.66`, `BOSS_TIER2_ENTER=0.33`, new
  `tier_for_boss(frac, current)` delegating to `tier_for`
  with boss enters (same +5% heal hysteresis: step down only
  past 0.71/0.38). Generic `tier_for` 50/25 unchanged;
  Elyra unchanged.
- `game/scripts/combat3d/enemy_sprite_layer.gd`:
  `set_hp_fraction(frac, visual="", is_boss=false)` selects
  boss enters only when flagged (default generic, existing
  callers unaffected).
- `game/scripts/combat3d/remnant_dummy.gd`:
  `_sync_damage_tier()` passes `is_boss`, so boss syncs
  damage tier at phase thresholds on HP loss/revive/rebind;
  every other archetype stays 50/25. Phase behaviour itself
  unchanged (`PHASE_THRESHOLDS` [0.66,0.33]; test asserts
  boss damage enters equal phase thresholds so they cannot
  drift apart silently). Note: phase never regresses, but
  damage tier can step down on a heal past the hysteresis
  band — same rule as generic tiers.
- No art change: boss overlay art still absent, status stays
  honest `d1/d2:fallback_base:idle` (boss set idle+walk
  only, hurt plays idle — played-state status).

### Tests

`test_cast8_03_damage_variant.gd`: new
`test_boss_thresholds_66_33_generic_stays_50_25` (exact
66/33 enters, 60% boss D1 vs generic base, 30% boss D2 vs
generic D1, hysteresis edges 71/72 + 38/39, NaN, phase-
threshold equality) and
`test_boss_dummy_syncs_66_33_generic_dummy_50_25` (boss
600 HP: 60% → tier1+phase2, 30% → tier2+phase3, revive
clears; bruiser at same fractions base→tier1; layer seam
`is_boss` flag + hysteresis).

## Test runs (headless, maker-run)

- Physics probe above: exit 0, 25 legs, 0 hits.
- Targeted (temp `--aw-dir` copy of the two test files,
  removed after): **15 tests, 1,214 asserts, 0 failing,
  exit 0** (`test_npc_routes_cycle6` 6 tests +
  `test_cast8_03_damage_variant` 9 tests). First run had 2
  failing asserts in the new boss test (expected
  `fallback_base:hurt`, actual `fallback_base:idle` —
  played-state status, test expectation fixed, production
  was correct).
- Related lanes (same temp-dir method): lazybind cycle4 +
  CAST8-04 + npc cycle9 + combat enemy lane: **21 tests,
  3,599 asserts, 0 failing, exit 0**.
- Full suite NOT RUN (multi-lane dirty tree); visual look
  (scout at new home vs signpost/guard, walk legs), device,
  playtest, listening: NOT RUN.

## Owed

- Independent code QC of both fixes (maker ≠ checker).
- CAST8-03 boss overlay/phase art still absent (unchanged);
  when it lands it now switches at 66/33 by construction.
- Look verdict on scout's new junction verge placement
  (Neonyne) — headless clearance only is claimed here.
