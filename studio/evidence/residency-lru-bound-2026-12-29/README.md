# Residency LRU bound — 2026-12-29 (Chapter 1 code, maker)

## Change
- `game/scripts/world/cast_residency.gd` `request()`:
  - Wanted ids deduped (priority order kept); a repeated id is
    one group and no longer defers twice. Invalid entries
    collapse to one `""` unknown_group deferral.
  - `_last_used` pruned to the resident set before return.
    Before: deferred / unknown / evicted group ids kept an LRU
    entry for the whole session (unbounded bookkeeping growth
    under varied ids). A later request that loads a group
    re-touches it, so LRU eviction order is unchanged.
- New test `game/tests/gdscript/test_residency_lru_bound_20261229.gd`
  (4 tests): deferred/unknown leave no bookkeeping, 50 varied
  deferred/unknown ids add no entries, evicted entry pruned +
  LRU victim still correct, duplicates defer once.

Note: `cast_residency.gd` also carries an earlier uncommitted
lane's invalid-id hardening (`_gid`, empty set-id rejection);
this lane's delta is dedupe + prune only. Moving tree, HEAD
`1feeca80` + uncommitted lanes. No commit/push/APK.

## Proof (maker, headless)
- Import first (exit 0), then targeted Autowork over copies in
  `/tmp/residency-lru-tests`: new test + cycle11/12/14 +
  adopt-cycle18 + dup-cycle20.
  **PASS: 30 tests / 357 asserts / 0 failing, 0 SCRIPT ERROR,
  0 [FAIL]** (`targeted-tests.log`). Orphaned Objects 22
  (pre-existing baseline class, not triaged here).
- Residency audit rerun (`game/tools/residency_audit.py`):
  **15/15 hard PASS**, guide 3/5 within ~512 MiB; static worst
  947.98 MiB WARN vs D27 guide (not a hard gate), S2 lossless
  bound 163.47 MiB, duplicate waste 1.29 MiB, 120 split pages,
  encounter pocket max 3 archetypes.

## Honest state
- Maker proof only; independent QC **NOT RUN** (makers never
  self-QC — QC owed by another lane/M2).
- Full suite **NOT RUN** by this lane. Device/FPS/VRAM
  **NOT RUN**. G6 still **NOT PASS**, Gate 1A still **0/18**,
  Chapter 1 **NOT READY**, strictly-final art 0.
- Static worst-resident over guide remains optimization debt;
  ASTC/device decision still owed. This change bounds planner
  bookkeeping only; it does not reduce texture residency.
