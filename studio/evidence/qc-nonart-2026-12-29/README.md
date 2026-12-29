# Independent QC (non-art) 2026-12-29 — lazybind / page_split alpha guard / systems hardening / playbook validator

Maker != QC. Read-only except this evidence folder. No art/sprites
edited, no push, no APK. Moving tree, HEAD `1feeca80`, branch
behind origin by 38 (not pulled; QC of working tree as-is).

## Verdicts

1. **Lazybind fix: PASS.** Targeted headless Autowork (symlinked
   test dir in /tmp, `--aw-dir=/tmp/...`): `test_npc_lazybind_cycle4`
   4 tests, far 60.000 MiB/10 pages -> plaza 127.500 MiB/184 pages
   (delta +67.500/+174), matching maker claim exactly. Pin change
   challenged: NAMED=5 matches `npc_sprite_layer.gd` SPECS (no
   `residency` key = "always" default for millow_repairer/
   ford_trader, cycle19 rows) and `NAMED_SPLIT_IDS` (5). Pin is
   faithful to current design, not weakened; making Millow/Ford
   lazy would be a design ticket. 0 missing `.ctex` for 120 split
   PNGs (checked via `.import` dest paths). 14 changed `.import`
   files differ only by `uid=` line (verified full diff).
   Boss-phase assert change: intent preserved — `set_phase` in
   `enemy_sprite_layer.gd:602` is record-only; new asserts still
   forbid the phases set and require a boss split set, stricter
   than a bare object-identity pin in the right dimension.
   `test_cast8_01_enemy_sprite` PASS in same run (15 tests).
2. **page_split alpha guard: PASS (guard); shipped atlas alpha
   still FAIL (art rebuild owed, unchanged).**
   `python3 -m unittest game.tools.tests.test_page_split`: 16/16 OK
   incl. 3 guard tests + planner alias-chain test. Real tree:
   `page_split.py split --out /tmp/...` plans 76 groups, S2 163.47
   vs D27 ~512 guide, then refuses exit 1 naming 24 quantized
   sources (mode=P, alpha254 >> alpha255), output dir never
   created — writes nothing. Signature (254>255) correctly spares
   genuine semi-alpha with opaque body (unit-tested); override
   `--allow-quantized-alpha` explicit only.
3. **Systems hardening: PASS.** `test_systems_hardening_20261229`
   8 tests PASS in targeted run (combined 27 tests / 578 asserts /
   0 failing / exit 0; 464+83+31). Diff review: corrupt-save inner
   types fail closed (inventory/cooking/crafting/progression/
   main_3d systems slot), stock_left clamped 0..limit and staple
   lines dropped from saved stock (never infinite), negative
   service price cannot mint coin, buff clamped to one meal,
   negative XP/resonance gains ignored, chunk-streaming config
   rejects NaN/INF/string and clamps 1e308 without int overflow,
   NaN/non-Rect2 bounds rejected, balance validator extended
   (limit 0/<-1, price_override<=0, negative service, craft
   count/chapter) with authored tables still clean. Notes (not
   blockers): `chunk_streaming.register` still casts
   `neighbours` with `as Array` unguarded (pre-existing, outside
   this diff); `main_3d` guards inner `systems` types but
   `state`/`world_deltas` typed-Dictionary assignment still relies
   on the save sanitiser upstream.
4. **Playbook validator: PASS.** `python3 tools/studio/validate_studio.py`
   exit 0: 135 topics / 16 roles / 28 tool files, finder routes
   149, missing targets 0, tickets 4 Ready schema-enforced.
   `python3 workflows/test_find_playbook.py`: 53 tests OK.
   Blue/navy-allowed (PB-D4) negative checks updated consistently
   (blue/navy not fenced, purple telegraph still fenced).

## NOT RUN / caveats

- Full Autowork suite: attempted, OOM-killed (exit 137) at
  `test_integrator_cycle2` after ~520 script-sections with 0 FAIL
  lines before the kill; suite verdict NOT RUN. Targeted run
  above covers the four lanes in scope.
- gdlint on changed files: 61 pre-existing style problems
  (class-definitions-order etc.), none on changed lines.
- Device/FPS/listening/playtest/look: NOT RUN. Gate 1A unchanged
  (0/2); this QC passes no gate. Enemy/cast atlas alpha in
  shipped PNGs remains FAIL until alpha-exact art rebuild.

Logs: `logs/` (targeted, page_split, split_real, find_playbook,
validate_studio).
