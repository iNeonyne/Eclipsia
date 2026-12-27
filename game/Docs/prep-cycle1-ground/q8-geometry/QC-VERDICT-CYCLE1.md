# Q-8 geometry maker pack — INDEPENDENT QC verdict (cycle 1, Ground/Level)

Checker did not make this pack (maker never self-QC). Read-only live tree;
only this file written. No integration, screenshots, publish, delete or
GitHub action. Authority: `level_design` skill (collision contract: what
looks blocking must behave blocking; invisible collision = anti-pattern;
static ≠ runtime ≠ visual ≠ device), roadmap §5 Q-8 detail, prior prep
`~/workspace/studio-prep/q8-west-opening/{REPORT,QC-VERDICT}.md`.
Board truth held: Q-8 exit FAIL (built), 16-segment register conditional,
cadence leg-content FAIL (built), E2 unproven (built), probe/device NOT
RUN, Gate 1A 0/2. Nothing below upgrades any of that.

## Verdict

**FAIL — send back (small fix round). PASS-for-integration is NOT granted
as-is.** The border/crossing/cadence geometry itself passes independent
re-run (below); the pack fails integration readiness because applying the
6-file patch as written breaks two existing self-test suites that the
patch does not update, and keys the corruption-ridge crystals to the
white-crystal sprite. Fixes are small and named in findings 1–4; after
them, re-QC of the delta (not the whole geometry) should suffice.
PASS-for-integration, when granted, would still **not** be a Q-8 exit
pass: probe, in-engine hug, camera, compile and device remain NOT RUN.

## Evidence independently re-run (QC, /tmp copies only)

- **No live drift.** All 12 `copy/` files byte-identical to live
  (`cmp`); live hashes match INTEGRATION stamps (WestMapLevel
  `e3bbd296e1ba`, WestEncounterPlacement `2838097b1149`,
  validate_west_map `6b968d27c10e`, WestMapSelfTests `1117b009b6c3`,
  TiledWestMap `3887306a76df`). `git apply --check` against the live
  tree exits 0 (check only, nothing applied). Q-0 frozen stamp
  `d17bde29` could not be verified locally (no `.git` in
  `~/workspace/Eclipsia`); hash equality is the drift evidence held.
- **Patch on pristine copy:** `git apply --check` + apply in /tmp OK;
  resulting tree identical to `patched/` (`diff -r` clean). Patch =
  6 files, 559 lines, as claimed. Net props 495 → 591 (+112 added,
  −16 generic `west_edge_*`, checkpoint arch blocking→non-blocking;
  QC recount matches).
- **Maker validator re-run** (in /tmp, because it rewrites the CSV/JSON
  beside itself): exit 0, **72 PASS / 0 FAIL**, log identical to
  `validation.log`, regenerated register/pockets/route-graph/cadence
  files byte-identical to pack copies.
- **Patched `Tools/validate_west_map.py`** on the /tmp patched tree:
  ALL PASS, 412 PASS lines (one dict-ordering line differs from maker
  log; substance identical).
- **Border geometry:** 61 `west_edge_*` sub-props + 5 mouth closures;
  all 16 segments continuous, no gap/overlap; wall kind only on n_1
  (retaining) / n_2 (city). Mouths verified at corrected spans:
  E1 e_3 y34..38 (signpost 54,35.5), A2 n_0 x−38..−34, S1 s_3 x40..44
  (lane x42), S2 s_0 x−54..−50, E2 e_0 y−44..−41; rejected lead insets
  (52,61.2) / (−14,61.2) absent. A1 city gate retained locked, vista
  shelf reachable fresh, behind-gate (16,58) unreachable; checkpoint
  lane between pylons 14.3..17.7 = 3.4u, arch non-blocking ⇒ no
  CollisionWorld blocker and no LOS occluder, so ElyraController/
  bootstrap toggles are genuinely null-safe no-ops (verified in
  `GreyboxLevelBuilder.TryCollisionFootprint` + `LevelLineOfSight.Build`
  source, not just maker claim); city gate still occludes.
- **BFS/hug sim:** all 17 POIs reachable pre-boss; 13,975 reachable
  cells all return to First Sanctuary (stuck 0); perimeter ring has no
  walk-out gaps; all 5 crossing aprons reachable + return; E2 south
  lane y=−43 x54..60 contiguous, mouth cells blocked, BFS path never
  crosses `orchard_fence_e`, enters orchard terrace only via
  `stairs_orchard_bank` band-1 cells then south drop — prior QC's
  "E2 plausible, unproven" is now sim-proven at data level. Hug ring
  offset 2u: 439 reachable / 26 visible-blocked / 23 behind sealed A1 /
  0 unexplained. This is sim evidence only; in-engine hug NOT RUN.
- **Zero invisible walls (literal):** holds in data — every blocking
  prop of the 591 has a visible kind and height > 0. Read caveat in
  finding 5: 25 border marsh pools are `tall=true` but height 0.05
  rendering the corruption-pool sprite, so the *visual* claim is
  unproven until Q-2, exactly as prior QC conditioned.
- **Cadence:** micros excluded correctly — 3 road POIs remain
  (`banner_road_east/south`, `aldenmere_road`), meaningful 11 → 14 of
  17, no new anchor/major; meaningful-only BFS p50 3.85s / p90 6.92s /
  max 10.77s run (walk 6.25/11.25/17.5), honestly labelled vacuous at
  128u. Leg-content props/packs exist at the upgraded POIs
  (cart/memorial/scout-camp + spire signpost). Packs 7 / homes 33;
  new packs threat 8/9, 5 live each ≤6, ≤2/role, existing roles;
  QC-recomputed pack separation worst margin +1.3u over combined aggro
  (millow vs south_graves), homes in authored zone, none inside a
  blocking prop. Every combat-labelled zone holds a pack or authored
  beat (causeway/clearing exempt by design). Telegraphs ≤3: Ch.1
  attack-token cap 1 is real and wired (`AttackTokens.cs` reads
  `TelegraphRules.AttackTokensChapter1`), so ≤1 simultaneous by
  construction; in-engine token behaviour NOT RUN.
- **Route graph:** `route-graph-fixed.csv` single header, 43 directed
  edges, no duplicates, gated exactly 3 (resonance ×2,
  `clearing→aldenmere_approach remnant_broken` ×1); prior duplicate-
  header/42-row defect fixed. Note the remnant edge stays gated while
  the vista shelf opens pre-boss via Veywatch — graph and geometry are
  consistent (edge is the clearing drop, not the vista entry).
- **Tiled mirror:** TiledWestMap prop sequence == runtime (591),
  including heights (QC full-tuple compare; maker validator omits
  height from its tuple — harmless here, values match). Round-trip
  diff is comments-only in substance. `Maps/west.tmx` is **not** in the
  patch; INTEGRATION export→import→validate steps cover it (finding 7).
- **Dependency/rollback:** Q-8 greybox alongside Q-2, disjoint hunks,
  one integrator, Q-2 owns final border read — sound and unchanged
  from prior QC. `generate_patch.py` does fail closed on anchor drift
  (errs collected, non-zero exit). Stable ids/no save migration claim
  holds for POIs/zones/flags (ids/coords unchanged; kind/name only) —
  but see finding 1 for a deleted-id consumer.

## Findings (send-back)

1. **BLOCKER — patch breaks `VisualKeySelfTests` (not in patch).**
   `Assets/Data/VisualKeySelfTests.cs:81` expects prop `west_edge_n_0`
   → `prop_wall_marble`; the patch deletes that exact id (now
   `west_edge_n_0_a/b/c` crystal + A2 seal), so `ExpectProp` adds
   "prop not found: west_edge_n_0". INTEGRATION's "validator/self-test
   truth updated" and "run full self-tests" steps would fail on this
   suite. Fix: add VisualKeySelfTests to the patch (expect a surviving
   wall sub-prop, e.g. `west_edge_n_2_a`, and ideally the new crossing
   closures), regenerate, re-run.
2. **BLOCKER — three new lore markers have no sprite key.**
   `marker_millow_road_lore`, `marker_south_memorial_lore`,
   `marker_veywatch_scout_lore` (kind `marker`, id contains neither
   `secret`/`cache` nor a cast name) resolve to `null` in
   `VisualKeyMap.PropKeyFor`, failing VisualKeySelfTests coverage
   ("prop has no candidate sprite" ×3) and rendering as grey-quad
   fallback in-engine. Fix: rename ids to `*_secret` form or add an
   explicit VisualKeyMap case for lore markers (preferred: explicit
   case, ids are new and free to choose), plus a coverage assertion.
3. **BLOCKER — patch breaks `EnemySelfTests` (not in patch).**
   `Assets/Gameplay/Enemies/EnemySelfTests.cs:131` asserts
   `packs.Count == 5`; patch makes 7. (Its other placement checks —
   separation, zone, home-in-prop, spawn/respawn aggro — QC recomputed
   and they pass for the new packs.) Fix: add EnemySelfTests to the
   patch (count 7), regenerate, re-run.
4. **BLOCKER — corruption-ridge crystals key to white crystal.**
   `west_edge_n_0_a/b/c`, `west_edge_w_3_a..d`, `crystal_a2_a`,
   `crystal_s2_tendril`, `crystal_border_w3_a` are kind `crystal`
   outside `corruption_front` zone with no `corruption` in id, so
   PropKeyFor returns `prop_white_crystal_cluster` — Elyra-white, the
   opposite element read for a corruption front (only the A2 seal keys
   purple). INTEGRATION discloses the pool-sprite debt to Q-2 but not
   this one. Fix in-pack (id rule or VisualKeyMap border-crystal case);
   do not defer silently to Q-2, since greybox read is Q-8's own claim.
5. **MAJOR (condition, already partly disclosed) — marsh border read.**
   25 blocking border pools: height 0.05, `pool` kind =
   `prop_corruption_pool` sprite; only the two `*_deep_marsh` closures
   match the builder's clean-water id split. INTEGRATION §1 calling
   them "(tall, blocking…)" overstates: tall flag yes, visual height
   no. Literal zero-invisible-walls holds; diegetic marsh read does
   not until Q-2 water/marsh key + dressing. Keep as explicit
   integration condition; correct the wording.
6. **MINOR — leg-content evidence is asserted, not path-proven.**
   Validator leg checks only assert reachability; the content strings
   in `cadence-recompute.json` are hardcoded. QC verified the content
   exists at/near the upgraded POIs and packs separate correctly, so
   the claim is plausible, but "legs are not empty walking" remains a
   probe/playtest judgement, not a sim result. Label as such.
7. **MINOR — rollback omits `Maps/west.tmx`.** Integration steps
   regenerate west.tmx + TiledWestMap.cs (7th file changed);
   rollback text says "revert the 6-file hunk set". Add west.tmx (and
   any tileset outputs) to the rollback set, or the mirror diverges
   after a rollback.
8. **MINOR — post-integration validator still reads prep `patched/`.**
   INTEGRATION notes repointing ROOT, but ROOT is hardcoded and the
   script rewrites CSV/JSON beside itself; integrator must edit or
   copy it, and a naive re-run would re-validate the prep tree and
   report PASS regardless of integrated state. Parameterise ROOT
   (argv/env) in the fix round.
9. **MINOR — E1 cordon / S1 barrier key to marble gate.**
   `crossing_e1_cordon` and `gate_s1_causeway_barrier` kind `gate` →
   `prop_gate_marble` (Aldenmere read) for a church cordon/flood
   barrier. Acceptable greybox if labelled; record with finding 5 as
   Q-2/Phase-B read debt rather than leaving it implicit.

## NOT RUN (never PASS)

Uncoached open-region probe (n≥3, marker-off, diary) — Q-8 cannot exit
without it; in-engine border hug walk-test incl. dash (all 16 segments);
camera-clamp corners; Unity compile + full self-test suites in-engine
(C# not compiled by maker or QC — findings 1–3 are source-level proof
of failure, compile itself NOT RUN); cliff/marsh/cordon final read
(Q-2); corruption hazard Q-8c; patrol behaviour (packs are static
homes); guard-line/lore dialogue; telegraph token behaviour in-engine;
device/POCO proof. Gate 1A remains 0/2; Q-8 exit remains FAIL (built)
until integration + probe + independent re-QC on the integrated
revision.
