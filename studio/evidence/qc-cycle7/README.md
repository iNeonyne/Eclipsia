# Cycle7 independent QC — scout placement + boss damage tiers

Date: 2026-12-28. QC made none of this. Repo read-only except
this evidence file; no git add/commit/push, no code/asset/
workflow edits (probe + test copies ran from temp `--aw-dir`s
in `/tmp`, removed after). Maker evidence:
`studio/evidence/cycle7-fixes/README.md`; prior verdicts
`studio/evidence/qc-cycle6/README.md` (scout FAIL, CAST8-03
D1/P2 boss 66/33). Multi-lane dirty tree; only these two
fixes judged.

## Verdicts

- **Scout home/route placement: PASS (headless collision).**
  qc-cycle6 FAIL is fixed: new home (9.6,6.2), all 4 scout
  legs 0/41 hits, and all 25 detailed-NPC legs 0 hits in an
  independently replicated physics probe with a positive
  control (below). Visual look of the new junction-verge
  post: **NOT RUN** (Neonyne look verdict still owed).
- **Boss damage tiers 66/33: PASS (headless logic).**
  qc-cycle6 D1 is fixed: boss syncs D1/D2 at the 66/33 phase
  enters, generic/Elyra stay 50/25, +5% heal hysteresis
  holds at both boss edges, and a test pins boss enters
  equal to `PHASE_THRESHOLDS` so they cannot drift silently.
  Boss damage *visuals*: still absent (no overlay art,
  maker-honest `d1/d2:fallback_base:idle`) — unchanged,
  not a regression.
- Look/device/playtest/listening/capture: **NOT RUN**.
  Full suite NOT RUN by QC (targeted + related re-runs
  below, both exact vs maker numbers).

## Scout placement — PASS

- Data as claimed: `DETAILED_STAGED` scout (9.6,0,6.2)
  (`npc_staging.gd:92`), route (9.6,6.2)/7 → (12.2,5.8)/4 →
  (13.2,8.4)/6 → (11.4,7.0)/5 (`:134-137`), first POI = home,
  home dwell longest, dwell pattern kept. `home_target`
  (9.5,8) signpost unchanged (`npc_sprite_layer.gd:200`);
  home is 1.80 m north of it, 1.72 m from guard_captain's
  post (11.0,5.2) — pair kept as claimed.
- QC recomputed geometry: period **33.37 s** (maker 33.4),
  legs 2.63/2.79/2.28/1.97 m (min 1.97), max POI-from-home
  4.22 m, max POI-from-plaza (0,2) 14.67 m (inside 16 m
  lazy-bind), home-to-hearth prompt (6.2,4.6) 3.76 m (no
  prompt claim), cottage_a centre (10.2,9.6) distances per
  POI 3.45/4.29/3.23/**2.86** m (maker "≥2.86" exact).
  Header invariants still hold (≤4.3 m home / ≤15.2 m plaza,
  `npc_staging.gd:101-103`). Leg recount 3+3+5+4+5+5 =
  **25**, maker recount correct (cycle6 "24" was the slip).
- **Physics probe independently replicated** (temp autowork
  probe, `briarford_models.tscn` + `AuthoredDressing.build()`,
  sphere r0.30 at y0.9, 41 samples/leg inclusive,
  `intersect_shape` mask all, 3 physics frames settle):
  - Positive control first: OLD scout legs reproduce
    qc-cycle6 exactly — exit (10.8,7.8)→(12.2,5.8) **8/41**,
    return (12.4,10.4)→(10.8,7.8) **16/41**, sole collider
    `cottage_a_LOD0_7/cottage_a_LOD0/cottage_main_collision`.
    Probe is sensitive; the zero below is meaningful.
  - Current data: **25/25 legs, 0 hit samples** (scout 4/4
    legs 0/41). Exact maker claim.
  - Margin (print-only, QC extra): scout legs stay clear at
    r0.40; leg 3 (11.4,7.0)→(9.6,6.2) first hits cottage
    collision at r0.45 (5/41), leg 0 at r0.55 (4/41). So
    min leg-to-wall clearance ≈0.40–0.45 m, i.e. ~0.10–0.15 m
    spare over the r0.30 body probe. Finding F1 below.
- Drift guard: `test_scout_home_clear_of_cottage` pins home
  coords, ≤2.0 m signpost, ≥3.0 m home / ≥2.5 m every POI
  from cottage centre, period 33.4±0.1 — stronger than the
  1.4 m centre table that missed the yawed rect in cycle6,
  and the curated obstacle table gains the S dressing
  banner (7.5,11) r0.5. Sound as a guard; it is still
  centre-distance, so a future POI move needs a re-probe,
  not just this test (test comment says so).

## Boss damage tiers — PASS

- Plumbing as claimed, no other callers: `BOSS_TIER1_ENTER
  =0.66`, `BOSS_TIER2_ENTER=0.33` (`damage_variant.gd:48-49`),
  `tier_for_boss` delegates to `tier_for` with boss enters
  (`:98-101`), generic `tier_for` 50/25 untouched (`:65-89`).
  `EnemySpriteLayer.set_hp_fraction(frac, visual, is_boss=
  false)` selects boss enters only when flagged
  (`enemy_sprite_layer.gd:450-456`); sole production caller
  is `RemnantDummy._sync_damage_tier()` passing `is_boss`
  (`remnant_dummy.gd:299-305`), reached on HP loss
  (`_apply_hp_loss`), revive, and rebind. Elyra still calls
  generic `tier_for` (`elyra_hd2d_controller.gd:566-567`).
  Grep confirms no other `tier_for_boss`/`set_hp_fraction`
  enemy route exists to miss.
- **Phase-sync assert verified**: test asserts
  `BOSS_TIER1/2_ENTER == PHASE_THRESHOLDS[0/1]`
  (`test_cast8_03_damage_variant.gd:81-86`), and
  `_check_boss_phase` uses the same `<=` comparison
  (`remnant_dummy.gd:511`), so tier and phase flip on the
  same hit. QC extra exact-boundary dummy probe (600 HP):
  66.17% tier0/phase1 → exactly 66% (396 HP) tier1/phase2 →
  33.17% tier1/phase2 → exactly 33% (198 HP) tier2/phase3.
  Generic exact boundaries also probed: bruiser 50% tier1,
  25% tier2; ex-boss reconfigured to bruiser clears
  `is_boss` and stays base at 60%.
- Hysteresis: same +5% band, strict clear — 71% holds D1 /
  72% clears, 38% holds D2 / 39% steps to D1 (maker test
  `:99-102`, QC-replicated in the tier table). Multi-tier
  heal jumps probed by QC: D2→72% = base, D2→50% = D1,
  D2→71% = D1. NaN keeps tier. Note: no enemy heal path
  exists in the dummy/arena today, so in-game hysteresis is
  exercised only via revive (full HP → tier 0, phase 1,
  verified) and the layer seam; the band matters when/if a
  heal mechanic lands. Phase never regresses while tier
  can step down on heal — maker-disclosed, by design;
  if boss healing is ever added, phase3 + D1/base is a
  possible state to rule on then (F2).
- Fallback honesty unchanged: boss at 60%/30% records
  `d1:fallback_base:idle` / `d2:fallback_base:idle`
  (played-state status; boss set idle+walk only). No art
  claimed. When boss overlay art lands it switches at
  66/33 by construction.

## Test re-runs (QC, headless, temp `--aw-dir` copies)

- Targeted: `test_npc_routes_cycle6` (6) +
  `test_cast8_03_damage_variant` (9) = **15 tests, 1,214
  asserts, 0 failing, exit 0** — exact maker numbers.
  (First QC run also contained a QC probe file with a parse
  error that failed to load and did not run; the 15/1,214
  are the two maker files. Probe was fixed and re-run
  separately, below — disclosed so the count is auditable.)
- QC probe (physics + exact-boundary boss edges):
  **2 tests, 47 asserts, 0 failing, exit 0**.
- Related lanes: lazybind cycle4 + CAST8-04 + npc cycle9 +
  combat enemy lane = **21 tests, 3,599 asserts, 0 failing,
  exit 0** — exact maker numbers, no regression in the
  touched seams.
- Full suite NOT RUN (multi-lane dirty tree).

## Findings (none blocking)

- **F1 (P3) Scout leg clearance is thin vs sidestep.**
  Min leg-to-cottage-collision clearance ≈0.40–0.45 m
  (leg 3), while the visual sidestep offset can reach
  0.55 m (`SIDESTEP_MAX`). Worst-case geometry (Elyra
  north of a walking scout) could offset the sprite into
  the cottage wall visually; the sprite has no body
  collision, so this is a look clip, not a physics fail.
  Not scout-unique: at r0.55 innkeeper (28 hit samples)
  and messenger_boy (5) also clip their surroundings.
  Judge at the owed look pass; no data change demanded.
- **F2 (P3) Phase/tier heal divergence is latent.** Phase
  is monotonic, damage tier is not; harmless today (no
  enemy heal), needs a design ruling before boss healing
  ships. Maker disclosed the mechanism.
- qc-cycle6 D2 (dummy status mirror staleness) and D3
  (streamed-release overlay loss) unchanged, not re-judged
  here; CAST8-03 art absence unchanged.

## NOT RUN / owed

- Visual look: scout at new home vs signpost/guard, walk
  legs along cottage wall, sidestep clip (F1) — NOT RUN,
  Neonyne look verdict owed. Device/playtest/listening/
  capture NOT RUN. Full suite NOT RUN by QC.
- CAST8-03 boss overlay/phase art still absent (art
  ticket); thresholds now correct for when it lands.
