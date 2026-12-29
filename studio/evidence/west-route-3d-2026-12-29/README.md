# West route 3D candidate — 2026-12-29

User: "Make it 3D then" (west route was 2D-scale layout data only).

## Built (candidate only, NOT final, NOT in main.tscn yet)

- `game/scenes/world/west_route_3d.tscn` + `game/scripts/world/west_route_3d.gd`
- Route: 1 Crater -> 2 Sanctuary -> 3 Gate -> 4 Remnant arena ->
  5 Resonance Gate -> 6 Briarford, from `WestLayout` data
  (3400x1500 px at 0.04 m/px = 136x60 m), simple layout.
- Grey, no textures: flat grey materials only. 91 M2 Chapter 1
  candidate mesh placements (crater rocks/crystals, shrine/altar/
  pillars, gate/tower, arena rim pillars, gatehouse, Briarford
  houses/inn/shop/stalls/well/lamps/trees), 47 COL trimesh bodies,
  layout blocker walls with collision, gate gap walkable.
- Placeholder characters only: MC capsule at spawn, Remnant capsule
  in arena, 4 villager capsules in Briarford. No character models.
- Briarford end is a grey plaza edge, not the full town scene;
  merging this route into main.tscn/town is the next step, not done.

## Proof

- Import exit 0 (`import.log`).
- Far screenshot real in-engine (Blazium Xvfb, 1280x720):
  `west_route_far_all.png` PASS, 376 draws; `west_route_west_half.png`
  PASS, 211 draws (`capture.log`).
- Route walk with physics collision along authored road centreline:
  WESTROUTE PASS, reached Briarford end (54.0, 1.05, 0.4), 361 steps,
  max step 0.40 m (no teleport).
- Targeted test `test_west_route_3d_20261229.gd`: PASS 2 tests /
  18 asserts / 0 failing (`targeted.log`).

## Honest limits

- Standalone candidate scene; main game still spawns in Briarford
  town, west route not wired into gameplay/quests/streaming yet.
- Road ribbon renders near-black vs grey ground (contrast reads,
  colour tuning owed). Walls are plain slabs. Labels are debug
  Label3D. Draw calls 376 far view — merge/LOD owed before phone.
- Independent QC NOT RUN (maker proof only). Device/FPS/touch,
  listening, playtest, user look verdict NOT RUN.
- Gate 1A still 0/18, Chapter 1 NOT READY, strictly-final art 0.
- No push, no APK, nothing deleted.
