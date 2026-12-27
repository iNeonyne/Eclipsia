# Q-8 geometry fix round — INDEPENDENT re-QC (cycle 1, delta only)

Checker did not make the pack or the fix round (maker never self-QC).
Scope: prior `QC-VERDICT-CYCLE1.md` findings 1–9 only; the border/
crossing/cadence geometry itself already passed independent re-run in
that verdict and was not re-litigated, beyond re-running both
validators end-to-end (below). Live tree read-only; only this file
written in the pack. No integration, screenshots, publish, delete or
GitHub action. Board truth held: Q-8 exit FAIL (built), Gate 1A 0/2,
probe/in-engine/compile/device NOT RUN. Nothing below upgrades that.

## Verdict

**PASS-for-integration (with conditions C1–C5 below).** All four prior
BLOCKERs (findings 1–4) are fixed in the patch itself, and findings
5–9 are honestly labelled / parameterised as required. This is
**not** a Q-8 exit pass: PASS-for-integration ≠ Q-8 exit. Q-8 exit
still requires integration on the live tree, Unity compile + full
self-test suites in-engine, in-engine border hug, and the uncoached
open-region probe, followed by independent re-QC on the integrated
revision.

## Independent evidence re-run (QC, /tmp only)

- **No live drift.** All 14 `copy/` files byte-identical to live
  (`cmp`-equivalent), before and after QC runs. Live hashes match
  INTEGRATION stamps incl. fix-round files: VisualKeyMap
  `2b3c9a1536a0`, VisualKeySelfTests `2053ca3020b4`, EnemySelfTests
  `f4db3dcab13c`, WestMapLevel `e3bbd296e1ba`, TiledWestMap
  `3887306a76df`, validate_west_map `6b968d27c10e`.
- **Patch shape.** 9 files, 652 lines (was 6/559): the original six
  plus `Assets/Data/VisualKeyMap.cs`,
  `Assets/Data/VisualKeySelfTests.cs`,
  `Assets/Gameplay/Enemies/EnemySelfTests.cs` — exactly the three
  files findings 1–4 required. `generate_patch.py` FILES list covers
  all nine, so a drift regeneration would not silently drop the fix.
- **Pristine apply.** Fresh `/tmp` copy of `copy/`:
  `git apply --check` + apply OK, resulting tree identical to
  `patched/` (`diff -r` clean). `git apply --check` against the live
  tree exits 0 (check only, nothing applied).
- **Maker validator re-run** against the pristine-applied tree via
  parameterised ROOT (`validate_q8_geometry.py /tmp/.../pristine
  --out-dir /tmp/...`): exit 0, **80 PASS / 0 FAIL** as claimed; log
  matches `validation.log` modulo the INFO ROOT line; regenerated
  register/pockets/route-graph/cadence files byte-identical to pack
  copies. Env form (`Q8_ROOT`/`Q8_OUT_DIR`) also 80 PASS.
- **Patched `Tools/validate_west_map.py`** on the pristine-applied
  tree: exit 0, ALL PASS, 412 PASS checks (+ the ALL PASS line = the
  413 PASS-containing lines INTEGRATION cites); sole log difference
  from maker log is dict ordering on one POI-count line, substance
  identical. Props 591, zones 13, POIs 17.

## Findings 1–9, verified one by one

1. **FIXED — VisualKeySelfTests in patch.** Deleted
   `west_edge_n_0` → `prop_wall_marble` expectation replaced by
   surviving `west_edge_n_2_a` + `west_edge_n_1_a`, plus 14 new
   assertions (corruption crystals ×6, lore markers ×3, crossing
   closures ×5). QC independently extracted all 44 west `ExpectProp`
   ids from the patched suite: every id exists in the patched prop
   set, none missing. Live-tree grep confirms the deleted id's only
   consumer outside the map data was this suite.
2. **FIXED — lore marker sprite keys.** Explicit VisualKeyMap
   `_lore` case → existing registry key `prop_white_crystal_secret`
   (verified present in `ProductionArt.cs`); unknown markers still
   return null (no generic substitution). Validator mirror of
   `PropKeyFor`/`ZoneIdAt` — QC read the patched C# in full and the
   mirror is faithful, including smallest-area zone resolution and
   inclusive rect containment — resolves **591/591 props non-null**,
   so the in-engine `CheckCoverage` loop has no null to report
   (source-level proof; compile itself NOT RUN).
3. **FIXED — EnemySelfTests packs == 7.** `packs.Count == 5` → `7`
   in-patch, the only changed line in that file; live grep confirms
   no other `packs == 5` consumer. Validator recount: 7 packs /
   33 homes, new packs threat 8/9 within caps (prior QC already
   recomputed separation/zone/home checks for the new packs).
4. **FIXED — corruption crystals purple, never Elyra-white.**
   Explicit VisualKeyMap border-crystal case (`west_edge_n_0*`,
   `west_edge_w_3*`, `crystal_a2*`, `crystal_s2_tendril`,
   `crystal_border_w3_a`, plus pre-existing corruption/zone rules
   covering the A2 seal) → existing registry key
   `prop_crystal_corruption` (verified in `ProductionArt.cs`).
   Validator enumerates all 11 corruption-ridge crystals and keys
   every one purple; QC's own crystal inventory (22 crystal props)
   shows the remaining white-keyed ones are the intended secret
   glints / wilds cluster, not border corruption. Not deferred to
   Q-2. Greybox element read is now correct at data level; final
   art read remains Q-2.
5. **CONDITION HELD — marsh honesty.** INTEGRATION wording corrected
   ("tall **flag** + blocking, but height 0.05"), explicit Q-2
   condition paragraph, and a validator check that asserts the debt
   itself: 25 border marsh pools, tall-flag/blocking, height 0.05,
   `pool` → `prop_corruption_pool`, "diegetic marsh read unproven
   until Q-2". Literal zero-invisible-walls holds; visual marsh
   read is **not** claimed and not passed. Carried as condition C1.
6. **FIXED as labelled — leg-content path proof.** Validator now
   BFS-proves each of 6 legs and measures Euclidean distance from
   content anchors (prop centres / pack homes) to the shortest-leg
   path cells: primary (nearest) anchor ≤8u and every anchor ≤10u
   on all 6 legs (e.g. briarford→millow 0.3u/1.0u; sanctuary→millow
   pack 7.0u with the Millow lore marker a disclosed 9.8u detour).
   `cadence-recompute.json` records the distances and states felt
   non-emptiness remains a probe/playtest judgement, not a sim
   result. Caveat, honestly bounded: anchor distance is to the
   shortest path, not a measured detour cost — sufficient for the
   proximity claim made, not for a felt claim. Carried as C2.
7. **FIXED — rollback includes west.tmx.** Rollback text now: revert
   the 9-file hunk set **plus `Maps/west.tmx`** and any tileset
   outputs (`Maps/eclipsia_ground.tsx` / tiles PNG — QC confirmed
   these are exactly `tiled_pipeline.py export`'s outputs), then
   re-run export→import→validate so the mirror cannot diverge.
8. **FIXED — validator ROOT parameterised.** argv[1] or `Q8_ROOT`,
   outputs `--out-dir`/`Q8_OUT_DIR`, INFO line prints the ROOT
   actually validated; INTEGRATION integration steps pass the
   integrated root explicitly with the warning. QC negative control:
   run against the unpatched live tree it fails (exit 1) instead of
   re-validating prep `patched/` — though it fails by traceback
   (missing crossing closure) after the first FAIL line rather than
   a graceful summary. Fail-closed is acceptable; a graceful exit
   would be nicer. Carried as condition C3 (integrator must pass
   ROOT; default still points at prep `patched/`).
9. **CONDITION HELD — marble-gate debt labelled.** INTEGRATION §1
   and a validator check both label `crossing_e1_cordon` +
   `gate_s1_causeway_barrier` kind `gate` → `prop_gate_marble`
   (Aldenmere read) as Q-2/Phase-B read debt, acceptable greybox
   only; VisualKeySelfTests asserts the current key with the debt
   noted in a comment. Carried as condition C1 with finding 5.

## Conditions on integration

- **C1 (Q-2 read debt, findings 5+9):** marsh pools (25, height
  0.05, corruption-pool sprite) and marble-gate cordon/barrier are
  greybox reads only. No final border-art claim from this pack;
  Q-2 owns water/marsh key, cordon/barrier kinds, cliff kit.
- **C2 (probe judgement, finding 6):** leg content is
  path-proximity-proven only. "Legs are not empty walking" and the
  cadence claim (numeric pass vacuous at 128u) stand or fall on the
  uncoached probe / playtest.
- **C3 (validator ROOT, finding 8):** post-integration validation
  MUST pass the integrated root explicitly
  (`validate_q8_geometry.py ~/workspace/Eclipsia --out-dir /tmp/...`);
  a bare run still validates prep `patched/` by default.
- **C4 (integration sequence):** apply only after re-verifying live
  hashes (regenerate via `generate_patch.py` on drift, never force);
  then validate_west_map ALL PASS, tiled export→import→validate,
  full self-test suites in-engine (VisualKey/Enemy/WestMap/SaveLos),
  and the parameterised Q-8 validator against the integrated tree.
  Minor, same-commit: `validate_west_map.py` module docstring still
  says the vista precinct is "sealed pre-boss" — stale text, the
  checks themselves assert Q-8b open; fix the docstring when
  integrating.
- **C5 (rollback):** 9-file hunk set + `Maps/west.tmx` + tileset
  outputs, then export→import→validate (finding 7).

## NOT RUN (never PASS)

Uncoached open-region probe (n≥3, marker-off, diary) — Q-8 cannot
exit without it; in-engine border hug walk-test incl. dash (all 16
segments); camera-clamp corners; Unity compile + full self-test
suites in-engine (C# not compiled by maker or QC — findings 1–4 are
source/mirror-level proof, compile itself NOT RUN);
cliff/marsh/cordon final read (Q-2); corruption hazard Q-8c; patrol
behaviour (packs are static homes); guard-line/lore dialogue;
telegraph token behaviour in-engine; device/POCO proof. Gate 1A
remains 0/2; Q-8 exit remains FAIL (built) until integration +
compile/self-tests + hug + probe + independent re-QC on the
integrated revision.
