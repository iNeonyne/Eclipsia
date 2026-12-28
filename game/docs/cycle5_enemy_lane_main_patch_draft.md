# Cycle5 gameplay prep — enemy lane shape on main path (PATCH DRAFT, not applied)

Playbooks: 07 combat, 15 vfx, 17 enemy-ai, 18 boss. Role: 04-gameplay-combat.
Status: **draft only — `scripts/main_3d.gd` NOT edited** (md5 f374f2c9… at draft time).
Apply: `git apply docs/cycle5_enemy_lane_main.patch` (integrator, after re-checking context drift).

## Gap (verified in tree)
`Combat3DRemnantDummy.attack_params()` returns `shape="lane"` for rusher and
boss phase 2 (r=2.8, telegraph 0.7), and the arena strikes/draws that lane
exactly. The main path (`main_3d.gd._tick_one_enemy`) ignores `shape`:
marker always `TelegraphMarker3D.Shape.CIRCLE` at the enemy, strike always
`flat.length() <= radius`. So in the real game rusher + boss-P2 telegraph
and hit as circles — drawn != designed, dash-out-sideways does not work.

## Draft change (119-line patch, 4 hunks, main_3d.gd only)
1. Entry dict gains `"strike": {}` snapshot slot; `_cancel_telegraph` clears it.
2. New static `_strike_contains(strike, point)`: lane = rectangle along dir
   from -0.2r to +1.8r, half-width 0.45r (arena/telegraph_decal geometry);
   circle = radius around snapshot origin.
3. Windup start snapshots shape/radius/damage/cooldown/telegraph/origin/dir;
   lane marker = `Shape.LINE` at `enemy - dir*0.2r`, length `2r`, width
   `0.9r`, yaw `atan2(-dir.z, dir.x)` (marker LINE is origin-at-start,
   +X forward). Circle marker unchanged.
4. Strike + fill progress read the snapshot, never re-read `attack_params()`:
   a boss phase swap after the marker spawns cannot move/rescale the hit
   area (swap also cancels via state leaving WINDUP). Legacy empty-snapshot
   fallback keeps old behaviour with enemy origin.

Reach after patch: rusher lane to 2.52 m (was circle 1.4), boss P2 lane to
5.04 m (was circle 2.8) but only 2.52 m wide — side-dash escapes. Numbers
are the existing arena numbers, no new tuning.

## Proof in this lane
`tests/gdscript/test_gameplay_cycle5_lane.gd`:
- boss phase swap params atomic / forward-only / no re-emit / any-state
  respite / revive re-arms / post-swap arena windup strikes as lane;
- marker LINE mapping == decal lane rect on a sampled grid (r=1.4/2.8,
  4 facings) — validates the draft constants without touching main.
NOT RUN until integrator applies: main-path in-game lane strike, capture,
device. After applying, add a main-integration assert (rusher marker shape
LINE + side-step miss) — cannot pass before the patch lands.
