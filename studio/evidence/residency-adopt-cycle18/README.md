# Residency adoption EXECUTE — cycle18 — 2026-12-28

User GO executed per cycle16 8-step sequence, recommended
scope cast + Elyra-body only. No `workflows/` touched by this
lane, no push (integrator lane owns push), no APK.

## Steps

1. **Freeze + re-verify — PASS (targeted).** Tree was NOT
   globally frozen (porcelain 649 at import, parallel lanes
   active), but sources were unchanged: dry-run integrator
   19/19 PASS (log 01), `page_split.py verify` PASS 0
   failures (log 02). No re-split needed.
2. **Place pages — PASS.** 88 PNG + 46 .tres copied from
   `studio/evidence/residency-cycle14/split/` to
   `game/assets/characters/split/`, hash-verified (log 03).
   Elyra-shards + boss-phases NOT placed (no planner gids,
   cycle16 scope).
3. **`.import` engine-generated — PASS.** Headless import
   exit 0 (log 04); 88/88 sidecars `compress/mode=0`,
   `mipmaps/generate=false`, uid present (log 05). No
   hand-written uid/ctex. Import also generated a few
   tree-wide `.uid` files for parallel lanes' new scripts;
   only the split set is this lane's.
4. **Export excludes — PASS.** All 10 cycle16 additions
   appended to `exclude_filter` in `game/export_presets.cfg`
   (cast cast8dir/core8dir atlas+tres, boss phases, Elyra
   body/shards pages + spriteframes). Split dest not
   excluded; `crystal_shard_2d.png` still ships.
5. **Loader rewire — PASS (headless).**
   - Enemy: bind acquires `cast:<set>:idle`; visual-state
     change swaps acquire/release per state (attack/hurt/
     death/walk), unavailable optional state maps to
     idle/walk, swap failure keeps current state + records
     `swap_fallback`. Per-state validation replaces
     whole-set when flag-on. Damage overlay re-merged after
     swaps; unaccounted overlay still skipped flag-on.
   - NPC: named Alba/Nia/Maren bind `cast:<id>:idle`, talk
     swaps `cast:<id>:talk`; detailed sets keep
     `page:detailed_npc` whole-page group (no split rows).
   - Elyra: body anims merged from split SpriteFrames
     acquired as `elyra:<action>`; form attacks share
     `elyra:attack` + canonical halves, alias speeds kept
     (14/11/9 via ACTION_SPEC). Baked shards are now
     export-excluded: per-crystal is the shipped mode,
     baked fallback is dev-tree only pending the
     retire/keep decision (cycle16).
   - Flag-off legacy whole-page paths retained in all three
     loaders; rollback = flag off + revert excludes.
6. **Flag flip — PASS.** `DEFAULT_ENABLED := true` in
   `cast_residency_adapter.gd`. main_3d call sites landed:
   adapter `poll(2)` per physics tick, spawn prefetch,
   aggro-edge `request_encounter()` + per-archetype
   prefetch.
7. **Audit credit lossless — PASS as coded, audit still
   FAIL overall.** `runtime_credit_active` now credits
   lossless adoption (flag on + >=88 split pages shipped +
   loaders point at split + no shipped oversize page + S2
   163.47 <= D27 guide 512) OR the ASTC allowlist path.
   Frozen-targeted rerun (log 08): **14/15 hard PASS,
   guide 3/5**. `shipped_page_le_2048` PASS oversize 0
   (was 36), `runtime_credit_active` PASS lossless.
   Remaining: static worst **731.23 MiB WARN** vs D27
   ~512 guide (guide, not hard gate; static model prices
   every split page always-resident — exactly the cycle16
   projection), `duplicate_shipped_waste` **FAIL 12.54
   MiB** (shared-canonical/UI, separate tickets, exactly
   projected). S2 bound 163.47, headroom 348.53 vs 512.
8. **Proof — targeted PASS, rest NOT RUN.** New
   `test_residency_adopt_cycle18` 4 tests/37 asserts PASS
   (log 06). Targeted suites all PASS (logs 07/09):
   cast_residency cycle11/12/14, cast8 01/02/03/05/06,
   elyra_residency_cycle3, npc_lazybind_cycle4 (named far
   residency now 36.0 MiB/6 pages, was 90.0/3),
   main_integration. Test contracts updated for split
   page counts/groups/flag (same MiB, more half pages).

## PASS / FAIL / NOT RUN

- Adoption steps 1-7 + targeted suites: **PASS** (logs
  01-09). Residency audit: **FAIL** (duplicate hard check;
  static guide WARN) — **G6 not claimed**, Gate 1A /
  Chapter 1 readiness unchanged by this lane.
- Full Autowork, independent code QC (makers never
  self-QC — owed), device VRAM/FPS/thermal/touch, APK,
  playthrough, listening, Neonyne look verdict: **NOT RUN**.
- Known holes carried: all spawned enemies still bind idle
  at spawn (pinned; 8 sets x 12 MiB can exceed the 72 MiB
  cast cap, flagged over_budget, pre-existing shape);
  damage-overlay pages unaccounted; detailed-NPC sets
  unsplit; baked-shard retire/keep decision owed; ASTC
  Q-10 separate gate.
- Nothing staged/committed/pushed by this lane; porcelain
  659 at close under parallel lanes (shared files carry
  their uncommitted work too — integrator to disentangle).
