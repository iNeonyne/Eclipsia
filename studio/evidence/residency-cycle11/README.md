# Residency streaming design + prototype — cycle11 — 2026-12-28

Lane scope: design + code-only prototype. No git add/commit/push,
`workflows/` untouched, no asset deletion/push, no `.import` flips,
no wiring into dirty parallel files (`main_3d.gd`,
`enemy_sprite_layer.gd`, `npc_sprite_layer.gd`,
`elyra_hd2d_controller.gd` all dirty/staged by other lanes).
New files only:

- `game/scripts/world/cast_residency.gd` — pure per-state loading
  planner (no ResourceLoader/nodes/art), same seam pattern as
  `resource_streaming.gd`.
- `game/tools/cast_residency_model.py` — read-only model verifying
  planner group costs against real `.tres`/PNG geometry and
  pricing scenarios per Q-10 option.
- `game/tests/gdscript/test_cast_residency_cycle11.gd` — Autowork
  test (full suite NOT RUN, see below; headless probe mirroring
  its asserts PASS, log 03).

Audit model: RGBA MiB = decoded w·h·4; **not** device VRAM.

## Verdict: residency still FAIL (914.23 vs 80 hard / 64 target)

Audit rerun (log 01) reproduces cycle10 exactly: **11/15 PASS**,
worst resident **914.23 MiB** (always 907.60 + Briarford registry
4.19 + west_ch1 2.44), shipped 570 tex / 934.78 MiB, oversize
pages 36 / 798.00 MiB, duplicate waste 48.54 MiB. Same 4 FAILs:
`worst_resident_le_hard`, `worst_resident_le_target`,
`shipped_page_le_2048`, `duplicate_shipped_waste_le_2mib`.
**G6 stays FAIL.** Tree not frozen (HEAD `6dff073…`, porcelain
565 → 566 during lane, logs 00/04).

## What the audit does not credit (runtime-credited bound S1)

The audit's "always" set is static. Current code already loads
less: Elyra resident body 75.00 MiB (7 loco/talk actions,
per-crystal shards; baked shard pages 141.01 not loaded by
default) + streamed distinct 42.00 on combat entry; enemies bind
one whole `.tres` page per spawned archetype; detailed NPCs
lazy-bind by proximity (but all 6 are in-town, so town residency
is unchanged by design). Model log 02 prices that honestly:

| Scenario (RGBA MiB, overhead 37.47 incl.) | Lossless | ASTC4/ETC2 ÷4 | ASTC6 ÷9 |
|---|---:|---:|---:|
| S0 audit static | 914.23 FAIL | 228.56 FAIL | 101.58 FAIL |
| S1 current code, town (Elyra 75 + named 90 + detailed 72) | 274.47 FAIL | 68.62 PASS-H | 30.50 PASS-T |
| S1 current code, combat 4 archetypes (117 + 204) | 358.47 FAIL | 89.62 FAIL | 39.83 PASS-T |
| S1 current code, boss only (117 + 30) | 184.47 FAIL | 46.12 PASS-T | 20.50 PASS-T |
| **S2 per-state caps (54 + 72 + 37.47)** | **163.47 FAIL** | **40.87 PASS-T** | 18.16 PASS-T |

Overhead 37.47 = UI always 18.40 + models/other 9.88 + world
2.50 + other 0.06 + Briarford registry 4.19 + worst region 2.44
(cycle10 breakdown; conservative — Briarford + west summed).
S1 is a bound from code reading + page math, **not** a measured
runtime residency; loader-cache/VRAM return on free is NOT RUN.

**Neither lever alone closes it.** Streaming/per-state lossless
(S2) is still 2.04× hard. Compression alone on the static set
(ASTC4) is 228.56, and even on S1 combat 89.62 FAIL. Only
per-state bounds **+** ASTC4-class compression passes, with
margin. ASTC8 (÷16) would pass S0 on paper (57.14) and is
rejected for pixel/alpha (roadmap Q-10) — shown only to bound
the argument.

## Design: per-state cast loading + streaming bounds

Per-state split is exact, not estimated (model 18/18 PASS, log
02): cell 256×384 = 0.375 MiB; idle 12 (32 cells), walk 18 (48),
attack 21 (56), hurt 6 (16), death 15 (40), talk 18 (48). Splits
sum to the whole pages they replace (30 / 72 MiB). Elyra is
already per-action (idle/walk/run/talk 12, dash/hurt/kneel 9,
attack 12 via alias, ultimate 18, death 12).

Caps (RGBA-equivalent, planner-enforced total, allocations
advisory): Elyra ≤54 (loco idle+walk+run 36 + ultimate 18 worst;
typical combat 48), cast cache ≤72, overhead reserve 37.47.
Planner guarantees: pinned (displayed) groups always load and
are never evicted — pinned overflow is flagged `over_budget`,
never hidden; unpinned evict LRU (deterministic tie-break);
excess prefetch defers in caller priority order with a named
reason. Probe (log 03): lossless combat request bounds at
78.00 ≤80 with second enemy type deferred; same class of
request at ÷4 fits 49.50 ≤64 with zero deferrals.

Known bound holes, stated not hidden:

- 4-archetype combat pinned worst (attack 21+21, walk 18+18 =
  78) exceeds the 72 cast allocation by 6. Total bound still
  holds under ASTC4 (40.87 vs 64 target absorbs it); lossless
  it defers prefetch and flags. Encounter rule owed: ≤3 distinct
  sprite types per encounter, or raise allocation from Elyra/
  overhead headroom explicitly.
- Town pinned worst (named idle ×3 = 36 + detailed on-screen
  subset) is not measured; cap defers prefetch, pinned overflow
  flags. On-screen subset measurement NOT RUN.
- Page rule: per-state tight packs idle/hurt/death ≤2048, but
  walk/talk 2048×2304 and attack 2048×2688 exceed it. Dir-half
  split (4 dirs/page) brings every state ≤2048 (log 02). Elyra
  pages (1024×3072 etc.) need the same dir-half treatment.
  Splitting pages is an art-pipeline/export change — **not done
  in this lane** (no asset changes); planner groups are the
  contract the split must satisfy.
- Integrator wiring owed: threaded load/free adapter behind the
  planner, enemy/NPC/Elyra loaders requesting per-state groups
  instead of whole `.tres`, encounter-type rule, audit update to
  credit bounded groups (audit currently cannot PASS residency
  no matter what runtime does — its always-set is static).

## Q-10 decision analysis: ASTC vs ETC2

Bytes are identical at the quality tier that matters: ASTC 4×4
and ETC2 RGBA8 are both 128-bit blocks per 4×4 px = 1 B/px =
÷4 vs RGBA. The decision is quality/support, not size.

- **ETC2 as primary: reject.** Prior measured palette
  destruction (56→1,029 colours, 44% px off ≥16;
  `game/docs/ASSET_OPTIMIZATION.md` research addendum) vs ASTC4
  3.9% px off. ETC2's only edge is universal GLES3/Android
  support.
- **ASTC 6×6 / 8×8 for cast: reject.** ASTC6 cast already FAIL
  (alpha leak, max-err 171–239, roadmap Q-10 D3); ASTC8 rejected
  for pixel/alpha. Their ÷9/÷16 numbers above must not be used
  to claim a pass.
- **ASTC 4×4 for cast/Elyra/enemy/boss: recommend, gated.**
  Prior trial: ASTC4 CONDITIONAL PASS, NOT LOCKED; zoom-contact
  evidence FAIL; adopting it overturns the uncompressed-pixel
  rule = Neonyne/skill-amendment gate. In Blazium terms:
  `compress/mode=2` (VRAM) + `compress/high_quality=true`
  (ASTC), `import_etc2_astc=true` already set in project.godot.
  No `.import` was flipped in this lane. Audit
  `pixel_lossless_mode0` would FAIL by design after adoption —
  it needs a per-class mode allowlist in the same integrator
  change, or the audit becomes the blocker.
- **Mixed adoption is the honest headline**, not 40.87: ASTC4 on
  cast/Elyra + model/registry/region, UI/world lossless =
  **56.59 MiB PASS-T**; cast-only ASTC4 with all overhead
  lossless = 68.97 PASS-H / FAIL-T (log 02). UI/telegraph stay
  lossless initially (small, palette-critical).
- Risks not yet measured: alpha-scissor (0.5) fringe/bleed under
  block compression, ASTC support + ETC2 fallback variant on the
  actual POCO (APK carries both variants if
  `import_etc2_astc` emits both — size cost unmeasured), mipmaps
  stay off for 2D (+33% if enabled; minification shimmer at
  billboard scale unmeasured), decode/upload hitch on streamed
  state pages.

Decision owed by Neonyne/integrator, in order: (1) ASTC4 gate
(device A/B capture + look verdict), (2) per-state page split
pipeline, (3) planner wiring + audit credit. Any one alone
leaves residency FAIL per the table.

## PASS / FAIL / NOT RUN

- Residency audit rerun: **FAIL 11/15**, 914.23 vs 80/64 (log 01).
- Model self-checks (geometry, caps sync, scenarios): **PASS
  18/18** (log 02). This is arithmetic, not residency proof.
- Planner probe headless: **PASS** (log 03). Full Autowork
  suite: **NOT RUN** (moving tree; new test file included for
  integrator/QC run). Independent QC: owed (maker lane).
- Device VRAM/FPS/thermal/touch, POCO ASTC/ETC2 A/B, APK
  rebuild/install, playthrough, listening, playtest, Neonyne
  look verdict: **NOT RUN**. No device claim made.
- **G6: FAIL** (residency hard/target FAIL + tree not frozen).

## Logs

`logs/00-git-status-before.txt`, `01-residency-audit.txt`,
`02-cast-residency-model.txt`, `03-planner-probe.txt`,
`04-git-status-after.txt`. Nothing staged/committed by this lane.
