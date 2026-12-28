# Cycle6 independent QC — CAST8-03 + CAST8-07 + NPC routes

Date: 2026-12-28. QC made none of this. Repo read-only except
this evidence file; no git add/commit/push, no code/asset/
workflow edits (targeted tests + collision probe ran from a
temp `--aw-dir` copy, removed after). Maker evidence:
`cast8-03-cycle6`, `cast8-07-cycle6`, `npc-routes-cycle6`
READMEs; contracts `workflows/121` §1–§5/§8/§9 and
`workflows/120` M6/M8 read-only. Multi-lane dirty tree; only
these three lanes judged.

## Verdicts

- **CAST8-03 damage plumbing: PASS (headless logic).**
  Resolver thresholds/hysteresis/fallback honesty and the
  shard invariant all verify. Damage *visuals*: **FAIL/absent**
  (no art, maker-honest) — clean base fallback, status strings
  say so. Boss 66/33 divergence is finding D1 (P2).
- **CAST8-07 validator code + census: PASS.** Definition calls
  (palette alpha, opaque baseline, death downgrade, navy G>R)
  are sound and census spot-checks reproduce exactly. **Cast
  sets vs gate: FAIL** (every set, maker-honest; semi share is
  the universal blocker). **Gate wiring: FAIL/NOT RUN** — CI
  not wired and the documented `tools/studio/` gate path still
  runs the divergent staged copy (finding V1, P1).
- **NPC ambient routes: FAIL (scout only); other 5 PASS.**
  Routes, talk-freeze, lazy-bind by live pose and 22/24 leg
  collision claims all reproduce independently. Scout home
  inside cottage_a collision is confirmed (8/41 + 16/41 leg
  samples) and now traversed twice per period — placement fix
  owed before this lane is clean PASS.
- Look/device/playtest/listening/capture: **NOT RUN** all
  lanes; no visual PASS claimed. Full suite NOT RUN by QC
  (targeted re-runs below; maker full-suite claim for NPC
  routes not re-verified).

## CAST8-03 — PASS

- Thresholds/hysteresis: `damage_variant.gd:43-45`
  (D1 ≤0.50, D2 ≤0.25, hysteresis 0.05), `tier_for` `:60-89`.
  Damage direction enters exactly at threshold; heal must
  strictly clear threshold+0.05 (55%/30% edges hold, 56%/31%
  step down); multi-tier jumps both ways in one call; NaN
  keeps current tier; `frac_of` invalid HP/max reads full so
  bad numbers never claim damage art. All edge asserts in
  `test_cast8_03_damage_variant.gd:45-73` are the right shape.
- Fallback honesty: variant counts present only with all 8
  dirs ≥1 frame (`has_variant_state` `:105-114`); resolution
  falls back tier-by-tier D2→D1→base (`resolve_state_anim`
  `:135-147`); status strings distinguish
  `variant`/`fallback_d1`/`fallback_base` (`status_for`
  `:152-164`) — no silent D1/D2 claim anywhere. Merge copies
  only complete `*_d1/*_d2`, never overwrites, preserves
  speed/loop/durations (`merge_variant_anims` `:173-210`).
  No-art premise asserted against the real tree (test
  `:111-123`); QC confirmed no `elyra_*_body_d1|d2.png` page
  and no `cast_ch1/*_damage_spriteframes.tres` exists.
- Elyra: `health_changed` hook + initial hp/max sync +
  disconnect on unbind (`elyra_hd2d_controller.gd:462-502`);
  body resolves variant, **shard layer always base anim**
  (`_refresh_anim` `:758-786`, shards `:783-785`), so the
  12-crystal invariant holds by construction (`crystal_count`
  `:681-686` returns 12 iff shard idle exists — pre-existing
  frozen interface, not a per-frame count; manifest count is
  CAST8-07's PASS). Tier change preserves `_anim_t` phase
  (`set_damage_state` `:555-560` never touches the clock).
  D1/D2 pages load on demand, absent pages cached
  (`_ensure_damage_page` `:603-636`).
- Enemy: resolution on the *played* state (caster windup →
  `idle_d1`), `anim_for_damage`
  (`enemy_sprite_layer.gd:292-306`); overlay merge duplicates
  the bound set first, shared resource never mutated
  (`bind` `:351-366`); frame+progress preserved on tier/sector
  switch (`_play_preserving` `:484-494`); existing
  `bound:<id>` status format unchanged, `:damage_anims=N`
  appended only when an overlay actually merged. Dummy syncs
  on HP loss/revive/rebind (`remnant_dummy.gd:296-302`),
  capsule-fallback enemies record tier + honest status.
- Re-run (QC): `test_cast8_03_damage_variant` alone
  **7 tests, 114 asserts, 0 failing, exit 0** — exact maker
  numbers.

Findings (none blocking plumbing PASS):

- **D1 (P2) Boss thresholds.** 121 §4 locks boss damage
  variants to phases 66/33; the dummy syncs every archetype
  incl. boss through the generic ≤50/≤25 tiers
  (`remnant_dummy.gd:296-302`), while phase behaviour stays
  recorded-only. No art exists so nothing visual is wrong
  today, but when boss overlay art lands it would switch at
  50/25, not 66/33, unless the boss route is special-cased.
  Maker disclosed phase set unwired; the threshold mismatch
  itself is not called out.
- **D2 (P3) Dummy status mirror staleness.** After
  `merge_damage_variant_frames` the layer status updates but
  `dummy.damage_status` stays stale until the next HP sync
  (documented in test `:227-228`). Mirror is not always live.
- **D3 (P3) Streamed-release overlay loss.** Release drops
  variant anims (`elyra_hd2d_controller.gd:353-375`); page-route
  variants re-ensure on next play, overlay-merged variants do
  not (overlay not retained). Absent-page cache also never
  rechecks within a session. Fine today (no art), note for
  the art tickets.

## CAST8-07 — validator PASS, cast FAIL, gate wiring FAIL/NOT RUN

Definition calls, QC-confirmed:

- **Palette alpha** (`sprite_validator.py:165-182`): palette/
  tRNS atlases count alpha ≥250 opaque, RGBA keeps census
  semi = 1–253. QC verified PIL crop preserves palette
  `transparency` info, so the rule works through the `.tres`
  atlas route (alba/remnant atlases are mode P; Elyra body is
  RGBA). `crystal_shard_2d.png` does carry alpha (P+tRNS) —
  cycle3 correction correct; still FAILs cell 44×88 + padding
  + count 1≠12 (QC re-ran, exit 1).
- **Baseline** (`:206`): opaque bbox (alpha >128) defines
  feet bottom/edge contact, so baked shadow/glow does not
  move the baseline. Pivot y=368 at 384 cell, scaled by cell
  height (`:222-266`); FAIL >12px, WARN >4px per 121 §1 band.
- **Death downgrade** (`:192-266`): semi share, transparent
  fade endpoint, baseline and feet-centre FAIL→WARN for
  state `death` only; edge contact/corners/navy still FAIL.
  Matches 121 §3 death=fade. Limitation: phase deaths
  (`death_p2/p3`) and loose `death_s.png` (no `_death_` token)
  do not get the downgrade — boss phases census semi_max
  90.1% is partly this.
- **Navy G>R** (`colour_counts` `:140-155`): navy/blue require
  G>R (blue hue); R≥G is the purple family. Correct call —
  without it Elyra's purple cloak false-flags; with it Elyra
  body navy total = 331px/376 frames, no frame over threshold
  (QC reproduced). True-blue mass in remnant_soldier
  (85,259px, ×123 frames) and standard_remnant (194,758px,
  ×80) is real, not purple bleed.
- Direction/state completeness (`check_tres` `:358-475`):
  8-dir per state, tier-required states, contract exceptions
  (Elyra death s-only, interact/named-talk s/se/sw, bare
  talk/portrait/work), alias dedupe, portrait skip. Structural
  census matches cycle3 exactly, which cross-validates wiring.

Census spot-checks re-run by QC (all exact vs maker table):
smith semi **6.6%**, guard_captain **9.7%**; Elyra body 376
frames, semi ×344 max 28.7%, edge ×28, baseline ×20, centre
×2, navy 331; shard manifest PASS (376 entries × 12); Alba 80
frames semi ×80 max 13.0%, missing walk, bottom 366–369,
navy 0; remnant_soldier/standard_remnant/banner_warden,
grave_mite (cell ×192 + semi ×152), boss phases (cell ×48,
semi ×48, 10 single-dir phase states), smith/shrine_keeper
detailed (walk missing nw/w/sw, edge ×8/×7, shrine centre
×10) — all reproduced. Minor maker-table slips: banner_warden
bottom range is [239,369] incl. death-fade frames (README
"feet 365–369" holds for idle/walk only); boss phases also
has opaque-fraction ×3 unlisted.
Validator unit tests re-run: **17/17 PASS** (~4s).

Findings:

- **V1 (P1) Duplication / documented gate diverges.**
  `tools/studio/sprite_validator.py` (198 lines, staged) vs
  `game/tools/sprite_validator.py` (665 lines) now disagree on
  verdicts for the same file: staged has no palette-alpha
  (crystal_shard = "no alpha"), no navy G>R (Elyra purple
  false-flags), semi = 1–254, any-alpha bbox, no death
  downgrade, no `.tres`/required-state checks, fewer tiers.
  121 §9 still names the staged path as the gate command, so
  following the contract runs the wrong validator. Maker
  disclosed retire/sync + CI as owed; until integrator/
  workflows lane resolves it, CAST8-07 "gate" is not wired —
  FAIL/NOT RUN as a gate, PASS as code+census.
- **V2 (P2) Definition deviations from 120 M8/M6 need contract
  sync.** 120 M8 literally defines semi = alpha 1–254 share of
  opaque+edge; validator uses 1–253 (RGBA) / ≥250-opaque
  (palette) and denominator opaque(>128)+semi (double-counts
  129–253). Engineering-sound (alpha 254 is opaque under the
  0.5 scissor; palette quantisation is an artefact; census
  continuity), but it is a deviation from the locked metric
  text — amend 120/121 or record a waiver, do not let it pass
  as literal M8. Likewise M6/121 §1 padding ≥4px (2–3px WARN)
  is not implemented: validator FAILs <2px only, 2–3px passes
  silently (`:210-211`).
- **V3 (P3) Required-state gaps vs 121 §3.** Boss requires
  exact `attack` (attack A/B/C naming would FAIL missing
  attack; phase-transition not required); Elyra cast/form-swap
  and interact presence not required; named work not required.
  Damage-variant anims (`idle_s_d1`) would parse as bare
  state `idle_s_d1` and batch-FAIL completeness — validator
  needs a damage-tier rule before CAST8-03 art lands.

## NPC routes — FAIL (scout), other 5 PASS

- Routes as tabled (`npc_staging.gd:113-145` ROUTES,
  WALK_SPEED `:146-149`); first POI = DETAILED_STAGED home
  with longest dwell. QC recomputed periods: shrine 29.7,
  guard 28.0, innkeeper 40.7, scout 34.7, messenger 36.5s —
  match; **smith 41.2s vs README 41.9s** (doc slip). Bounds:
  max POI-from-home 4.33m (messenger; README ≤4.3, test
  ≤4.5), max POI-from-plaza 15.21m (scout; README ≤15.2) —
  both inside the 16m bind radius, claims off by rounding.
- Talk-freeze: detailed ids + `"all"` hold mid-leg
  (`set_talk_freeze` `:517-531`, `ambient_pose` `:471-484`
  frozen pos + zero speed); `npc_world_pos` returns live
  ambient pose for detailed/route ids, never origin
  (`:541-549`). Release resumes loop in phase (clock kept
  running — sprite snaps to current pose; kit parity, noted
  not a finding). Sidestep offset decays to zero under freeze
  (`npc_sprite_layer.gd:881-887`), so a frozen walker glides
  back to the route line ≤0.55m during dialogue — README
  "talk-frozen holds" is true of the pose, not the visual
  offset (P3).
- Lazy-bind by live pose: `_live_ground`
  (`npc_sprite_layer.gd:655-659`) feeds proximity
  (`update_proximity` `:420-439`, bind ≤16m / unbind >20m
  hysteresis) and spawn placement, so mid-route rebind spawns
  at the pose with no home-pop. Test geometry (binds 15m from
  POI / 17.6m from home; releases 21m from POI / ~18m from
  home) is the right discriminating shape. Dwell facing:
  player inside FACE_RANGE, else home_target at home POI,
  else plaza yaw (`tick` `:867-935`) — as claimed.
- **Collision probe independently replicated by QC** (temp
  autowork probe, town + AuthoredDressing, sphere r0.30 at
  y0.9, 41 samples/leg, deleted after): **22/24 legs zero
  hits; scout exit leg 8/41 and return leg 16/41 hit
  `cottage_a_LOD0_7/.../cottage_main_collision`** — exact
  maker numbers. Scout home (10.8,7.8)
  (`npc_staging.gd:90,132`) sits inside cottage_a main
  collision; he dwells there 7s/period and walks through the
  wall twice per loop. Pre-existing placement, but routes
  make it traversed — **lane FAIL until home/POI or cottage
  moves, or integrator records an accept**. Note the curated
  clearance table in the test (building centre radius 1.4m)
  passes scout legs (home is 1.90m from cottage centre), so
  the drift guard does not catch this class of rect-footprint
  collision.
- Re-runs (QC): `test_npc_routes_cycle6` alone **5 tests,
  1,032 asserts, 0 failing, exit 0**; combined targeted
  (cast8-03 + routes + cast8-04 + lazybind + cycle9)
  **27 tests, 4,721 asserts, 0 failing, exit 0**. New test
  file still has no `.uid` sidecar (maker-disclosed).

## NOT RUN / owed

- Visual look (damage fallback read, walk-in-town, dwell
  facing, sidestep, scout vs cottage eave), device, playtest,
  listening, engine capture: NOT RUN, all lanes.
- Full suite NOT RUN by QC; maker NPC-routes full-suite PASS
  (42,590 asserts) not re-verified.
- Owed: CAST8-03 art tickets (Elyra D1/D2 pages, enemy
  overlays, boss 8-dir phases — D1 threshold call first);
  CAST8-07 CI wiring + staged-validator retire/sync (V1) +
  120/121 definition sync (V2); scout home placement fix;
  authored walk_sw/w/nw + idle 2f/dir (CAST8-04 remainder).
