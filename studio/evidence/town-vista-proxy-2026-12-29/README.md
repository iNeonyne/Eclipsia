# Town/props — vista authored proxy (2026-12-29, maker, QC owed)

Highest-value Gate 1A town/props item from audits: G3 vista
collision debt (`GAP-VISTA-FALLBACK`, GATE-MAP G3, BORDER-VISTA
spec option V2 code-side proxy; V1 GLB COL needs asset approval,
V3 move needs look verdict). A-104 (prior lane, uncommitted) had
tightened the single fallback box to 78.0 m2 local; this lane
replaces it with authored per-grounded-mesh proxies.

## Change
- `game/scenes/world/briarford_models.gd`,
  `game/scripts/world/region_models.gd` (parity): no-COL tall
  placement gets one `AuthoredProxyCollision` box per grounded
  mesh node (bottom <0.8 m, top >0.8 m world, mesh-local AABB,
  height cap 3.0 m world). Unsafe shapes keep single
  `FallbackCollision`: no grounded mesh, >32 grounded (shape
  budget), or floating mesh bottom <2.0 m (capsule band).
  Counters `authored_proxy_collision` / `fallback_collision`.
- Vista GLB: 15 cube towers + cube wall + cube arch grounded
  (17 exact proxies), 5 domes + 4 spires float >3 m, no proxy.
  Summed footprint 71.9 m2 (union ~64.7), zero invisible
  overhang; inter-tower gaps walkable as they look.
- Tests updated: `test_briarford_vista_fallback_a104.gd`
  (census + proxy exactness/gap), `test_gate1a_cycle18_border_prep.gd`
  (vista proxy pin), `test_town_cycle2_lane.gd` (region parity).

## Results (headless Blazium 0.9.149, import first)
- A-104 census: **PASS** 1 test / 63 asserts, exit 0 —
  placements=136 authored_col=135 proxy=1 **fallback=0**
  low_unboxed_kinds=0 tall_unboxed=0.
- border-prep, town-cycle2, softgate-cycle18: **PASS** exit 0.
- Full suite, region-wide proxy census/perf, device camera/seam,
  human walk-test, Neonyne look, independent QC: **NOT RUN**.
- G3 / Gate 1A still **NOT PASS** (0/2); this closes the
  fallback-box leg only. No push/APK, no character files.
