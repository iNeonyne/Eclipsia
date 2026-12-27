# Eclipsia Tools — Framework V2 greybox validators (ticket B)

Stdlib-only Python validators for the Western Awakening Battlefield
greybox. They check the authored data in `greybox.json`; they do not
prove anything about the Unity scene, device feel, or art. Static
pass ≠ runtime ≠ visual ≠ device.

## Run

```sh
cd ~/workspace/Eclipsia/Tools
python3 run_validators.py            # four greybox validators, exit 1 on any FAIL
python3 run_validators.py --all      # 22 validators: core 5 + dialogue/difficulty/gate1a/level-walk/shrine/west-map/west-placeholder-unreachable/candidate/material/architecture/walls/no-placeholders/iso-tiles/pixel-perfect/asset-naming/tiled/ch1-art256 (one-command gate, QC-09; validate_benchmark.py stays separate -- its FAILs are real Gate 1A gaps, not stale checks)
python3 validate_greybox.py          # each validator also runs alone
python3 validate_collision_sorting.py
python3 validate_camera.py
python3 validate_combat.py
python3 -m unittest test_validators -v   # negative tests: broken data must FAIL
python3 run_gate.py                      # TRUTH GATE (QA): validators + benchmark + negative tests + self-tests, WARN/GAP/FAIL never truncated, tree stamp before/after (exit 0 green / 2 green-with-gaps / 1 red / 3 unfrozen)
python3 qa_perf_accessibility_audit.py   # QA headless perf + accessibility audit (budget arithmetic, texture memory, touch/text dp; findings, not a gate, never a device verdict)
python3 validate_asset_naming.py --prune-stale-grandfather  # drop grandfather entries for deleted files; refuses while any asset is unregistered
python3 validate_material_env.py --self-test                # mutation tests: stale/renamed sample paths must be caught
python3 validate_ch1_art256.py        # Production256/cast256 pixel QC: all 35 pair-tree sheets, streaming stats (candidate != final)
python3 validate_benchmark.py         # benchmark gate incl. Production256 8-dir scan (30P/11W/5F, 2026-12-27)
```

`production256_scan.py` is the shared read-only Production256/cast256
scanner (manifest + both pair trees + runtime wiring, no pixel
decode) used by `validate_ch1_art256.py`, `validate_no_placeholders.py`
and `validate_benchmark.py`; its mutation/negative proof lives in
`test_validators.py` (`Production256ScanTests`).

Every validator accepts an optional path argument to validate a
different data file with the same format.

## Data format (`greybox.json`, schema_version 1)

Working data, not canon. It mirrors the S-curve route
crater → south road → east rise → middle road → west rise → north road
→ sanctuary → clearing (boss), with the Dawnbrand-resonance gate on the
sanctuary → clearing exit and a one-way shortcut drop clearing → crater.

Coordinates: 1 tile = 1 world unit, `x` east, `y` south (foot-Y
increases toward the viewer, matching isometric sorting). Tile
`(x, y)` covers `[x, x+1] × [y, y+1]`; its centre is `(x+0.5, y+0.5)`.
48 PPU.

| Key | Meaning |
|---|---|
| `grid` | `width`, `height`, `rows` of strings: `#` blocker, `.` floor, `~` corruption hazard floor (walkable, damaging, never on critical path) |
| `metrics` | hero foot radius/diameter, walk/run speed, dash, melee range, min corridor width, reaction allowance, `camera` (half-view, deadzone, lookahead, follow rate), `level_bounds_u` |
| `spawn`, `critical_path_waypoints`, `pois` | tile coordinates; waypoints are the authored path centreline |
| `nodes` / `exits` | room graph: node `kind`/`intensity`/`grants`/`optional`; exit `from`/`to`/`needs`/`one_way` |
| `start_node`, `goal_node`, `safe_nodes` | graph search endpoints |
| `decision_points` / `landmarks` | each decision point names the landmark that must be visible there |
| `depth_bands` | contracted draw order: floor, telegraph, decal, ysorted, vfx, floating_text, ui |
| `props` | `id`, `kind`, `role` (walkable/blocking/occluder), foot centre `at`, `foot_w`/`foot_d` (foot box only, never sprite bounds), `height_u`, occupied `tiles` |
| `encounters` | per-node live count, simultaneous telegraphs, melee tokens, boss adds, spawn tiles |
| `combat` | Elyra HP, basic chain (damage + startup/active/recovery ms), 3 skills + ultimate, loadouts, enemy HP/TTK bands/attacks (shape, radius/width/angle, windup, recovery, damage, big), arena rect, caps, min hits survived |

## What each validator proves

- **validate_greybox** — grid/POI sanity; 4-direction BFS (no corner
  cutting) spawn → sanctuary → boss and to every POI; authored-path
  clearance ≥ half the minimum corridor width (1.5u = 2.5× hero
  diameter); hazards off the path; room-graph state-space search over
  (node, held grants) — goal reachable, no grant behind its own gate,
  optional branches never gate the goal; soft-lock sweep (every
  reachable state can return to a safe node, one-way landings
  included); pacing lint (teach opening, ≤2 consecutive beats ≥0.7,
  rest immediately before climax).
- **validate_collision_sorting** — every prop declares a role and a
  positive foot box; blocking/occluder tiles are `#` in the grid so BFS
  respects them; no blocker foot box intrudes on the critical path
  (hero foot circle swept along the centreline) or covers spawn/POI/
  encounter spawns; encounter spawns off the path/door lane (boss
  itself exempt); depth bands in contracted order; sort keys
  (band, front-most foot-Y, id) unique/deterministic; multi-tile props
  sort by front-most tile; walk-behind/in-front probe for tall props.
- **validate_camera** — clamp the view, not the centre (centre limits =
  level rect shrunk by half-view; centre on any axis where the level is
  smaller than the view); deadzone holds focus, moves by overflow only;
  follow simulation at run speed (deadzone + eased lookahead +
  `1-exp(-rate·dt)` smoothing, clamp last) at 30/60/120 FPS with trail
  spread < 0.1u (4.8px @ 48 PPU); landmark visible at every decision
  point under the clamped camera. This is the reference model the Unity
  Cinemachine rig must match, not a substitute for device checks.
- **validate_combat** — exactly 3 skills + 1 ultimate, fixed elements,
  three separate resources, ultimate never below 1 HP; cooldowns 4–14s;
  realised DPS model (basic chain damage/time × uptime + Σ skill
  damage/cooldown × cast efficiency; first-area TTK uses the
  Dawnbrand-only loadout); per-enemy TTK in band; telegraph fairness
  (windup in spec band and a player at the shape's worst point can run
  out within windup − reaction allowance, dash never required);
  recovery punish windows; hits survived; boss telegraph safe-floor
  fraction and arena width ≥ dash + slam radius + hero width;
  encounter caps (≤6 live, ≤3 telegraphs, ≤4 boss adds, ≤2 tokens).

## Assumptions (labelled, not canon)

Hero foot radius 0.30u, walk 3.2 / run 5.0 u/s, camera half-view
9 × 4.05u (20:9), deadzone 1.2 × 0.7u, lookahead 1.6u, follow rate
6/s, reaction allowance 0.15s, enemy HP/damage and skill 2/3 +
ultimate placeholder numbers. Anchored to design-specs where it gives
numbers (basic chain timings, dash, windup/recovery bands, cooldowns,
caps, corridor width). Re-measure from the real controller and update
`metrics` when it exists; re-run after any geometry/gate/number change.
