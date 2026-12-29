# A-102 prep — perf / Gate 1A proof (2026-12-29, maker prep only)

Scope: perf/Gate1A proof prep only. No characters/art edited, no code
edited, no push, no APK. This packet passes no gate criterion:
**Gate 1A 0/18 (0/11 G1A-G + 0/7 G1A-P), Chapter 1 NOT READY, G6 NOT PASS.**

## Tree identity — NOT frozen (drift proven during prep)

- HEAD `1feeca8079351a354d2c731978db8a51cd4d2977`
- Dirty entries: **1640** at prep start (1551 M + 89 ??) →
  **1654** minutes later (1564 M + 90 ??). Other lanes are editing;
  any suite run now is a moving-tree snapshot, never frozen proof.
- Relevant-file hashes: `logs/00-tree-identity.txt`.

## Run this lane (targeted, OOM-avoiding)

| Check | Result | Denominator |
|---|---|---|
| `game/tools/residency_audit.py` (static, python) | **PASS** exit 0 | **15/15 hard checks; guide 3/5** within ~512 MiB (2 WARN, D27 guide not a hard gate) — `logs/01-residency-audit.txt` |
| Blazium targeted/full suite | **NOT RUN** | 0 run this lane: a concurrent lane Blazium (`test_main_integration`) was running with ~1.0 GiB available of 7.8 GiB; stacking a second engine risks the known OOM (earlier 2026-12-29 QC full-suite attempt OOM-killed exit 137). Import-before-autotest also forbids a bare `--aw-file` run without a preceding `--import`, which mutates the dirty tree. |
| Draw probe (`perf_worst_view.gd` / `town_perf_probe.gd`) | **NOT RUN** | needs Blazium (headless static) or Xvfb renderer; same OOM/freeze reasons |
| Device FPS/thermal/touch, listening, look, human playthrough | **NOT RUN** | owner/device gated |

### Residency numbers from the audit run above (moving tree)

- Textures 1991, shipped 624, missing-import 0, oversize (>2048) 0,
  mipmapped-2D 0, preview/capture shipped 0.
- Static worst resident **947.98 MiB** = always 941.35 + Briarford
  registry 4.19 + worst region west_ch1 2.44 → **WARN** vs D27
  ~512 MiB sprite guide (no hard RAM cap; 12 GB class, leave
  headroom; full-game guide ~1.5–2 GB). All-shipped 968.53 MiB is
  APK/streamed inventory, not resident.
- Runtime bound S2 **163.47 MiB** lossless (ASTC4 arithmetic 40.87),
  runtime credit active (split adopted, 120 split pages, flag on) —
  bound+adoption arithmetic only; device VRAM/FPS NOT RUN.
- Duplicate shipped waste **1.29 MiB** RGBA (≤2 MiB check PASS).
- Encounter archetypes: cap 3, pocket max distinct 3, chapter max 3.

### Residency caps of record (code, verified by reading)

- D27 guide: sprites ~512 MiB / full game ~1.5–2 GB, guides not
  hard gates (`cast_residency.gd GUIDE_MIB=512`, planner clamps
  budget to guide; pinned displayed groups still load, flagged
  `over_budget`).
- Planner design caps (RGBA MiB): Elyra 54, cast cache 72,
  overhead reserve 37.47; max encounter archetypes 3; cell
  256×384 = 0.375 MiB; compression divisor clamp 1–16.
- Chunk streaming: `max_resident_bytes` default 64 MiB
  (config clamp 1–512 MiB), `MAX_CHUNKS=512`, resident+inflight
  counted against budget.
- Resource streaming: `DEFAULT_MAX_RESIDENT=25`,
  `MAX_RESIDENT_CAP=81`, `DEFAULT_BYTE_BUDGET=64 MiB`.
- Draw budgets (`perf_budget.gd` / `PERF_BUDGETS`): design ≤120,
  review >150, ship-block >300; triangles 350k, lights 8,
  shadow lights 2, particles 4000, nodes 3000, mesh instances 1200.

### Leak / draw counts — last recorded, NOT current proof

- ObjectDB exit leaks: **249** (cycle-2 full suite, CURRENT.md;
  "unchanged and untriaged" at cycle 13). No leak count was
  recorded for the 2026-12-29 full suite in CURRENT.md, so the
  current leak denominator is **unknown / NOT RUN this lane**.
  Frozen run must grep `ObjectDB instances were leaked` and
  report the exact count; do not carry 249 forward as current.
- Draws: plaza static `total_est=69` (design tier ≤120,
  perf-2026-12-28); worst static 82 (CURRENT.md town collision);
  older culled plaza 164 / spawn 61 / ford 30 / alba 141 vs the
  superseded 180 budget (CHANGELOG, cycle 6) — 164 would be
  review tier (>150) under today's tiers, so a fresh
  `perf_worst_view` run on the frozen tree is required before
  any draw verdict. Renderer/device draws NOT RUN.

### Last full-suite denominator (moving tree, for scale only)

722 tests / 45,697 asserts / 0 failing + independent QC PASS
(2026-12-29, CURRENT.md). 104 `test_*.gd` files exist now; the
frozen run must report its own test/assert denominators, not
assume 722/45,697.

## Frozen-tree suite plan (run only on coordinator-declared freeze)

Preconditions (all required; any drift invalidates the proof):
1. Coordinator declares freeze window; all lanes stop editing.
2. Record HEAD + `git status --porcelain` count/list hash +
   sha256 of perf/streaming/residency files (as in
   `logs/00-tree-identity.txt`); re-check after every rung.
3. Exactly one Blazium process at a time: check `ps` + `free`
   first; abort/defer if another engine runs or available RAM
   is low (~<2.5 GiB on this 7.8 GiB VM) — OOM exit 137 history.
4. Unique save prefix per run (`ECLIPSIA_SAVE_SLOT_PREFIX`),
   as `run_blazium.sh` already sets.

Rungs (`game/tools/proof_ladder.sh`, no `--with-apk`):
1. STATIC `residency_audit.py` — PASS = exit 0, 15/15 hard;
   guide x/5 reported as WARN separately, never folded into PASS.
2. IMPORTED headless `--import` (1200 s ceiling; cold ≈615 s
   measured). If IMPORTED fails, AUTOTEST/RUNTIME = NOT RUN
   (import-before-autotest enforced in the ladder).
3. AUTOTEST full `--aw-dir=res://tests/gdscript` (600 s) —
   report tests/asserts/failing/SCRIPT ERROR counts exactly,
   plus ObjectDB leak count and orphan warnings from the log.
4. RUNTIME headless `--quit-after 180`.
5. BUILT **NOT RUN** (no APK without explicit approval);
   DEVICE **NOT RUN** (phone FPS/thermal/touch owner-gated).
6. Draws: `perf_worst_view.gd` headless (static total_est per
   spot: spawn/plaza/shrine/ford/alba_door; tier vs 120/150/300)
   and, only if RAM allows, Xvfb renderer run for submitted
   draws (llvmpipe counts, never device FPS).
7. Gate 1A route: `run_blazium.sh gate1a` (46 checks last run)
   on the same frozen tree if G1A evidence is to be refreshed.
8. Independent QC rerun by a non-maker lane on the identical
   frozen identity; maker ≠ checker.

Targeted fallback (only if full suite is OOM/time-blocked;
import first, one file at a time, `--aw-file=`):
`test_systems_perf_budget` 3, `test_residency_dup_cycle20` 3,
`test_residency_adopt_cycle18` 4,
`test_chunk_cast_residency_guards_20261229` 8,
`test_chunk_activation_delta_guard_20261229` 9,
`test_chunk_cache_hit_reinstantiate_20261229` 6,
`test_systems_streaming_lane` 10, `test_resource_streaming` 13,
`test_streaming_coordinator` 1, `test_gate1a_code_blockers` 9,
`test_cast_residency_cycle14` 4, `test_npc_lazybind_cycle4` 4
(test-function counts; assert denominators come from the run).
Targeted PASS never substitutes for the frozen full suite.

## Verdicts

- PASS: residency audit hard checks **15/15** (moving tree).
- WARN: residency guide **3/5** (static worst 947.98 vs ~512 guide).
- FAIL: none measured this lane.
- NOT RUN: frozen-tree suite, targeted Blazium, draw probe,
  leak recount, device/FPS/thermal/touch, listening, look,
  human playthrough, APK/BUILT.
- Gate 1A **0/18 (0/11 G + 0/7 P)**; Chapter 1 **NOT READY**;
  G6 **NOT PASS** (frozen Q-1/FPS/device owed).
