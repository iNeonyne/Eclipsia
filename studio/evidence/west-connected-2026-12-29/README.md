# West route connected to Briarford/main — 2026-12-29

User: "Connect then" (west route was a standalone scene; its
Briarford end was a grey plaza edge, not the real town).

## Built (candidate only, NOT final, Gate 1A 0/18)

- `main_3d.gd` instances `west_route_3d.tscn` in connected mode
  (`connected_to_town=true`, Sun/Camera/WorldEnvironment copies
  dropped; main owns them). Grey, no textures on the route.
- Layout plaza aligns to the real town plaza (origin): route node
  offset (-50.4, 0, 0), crater at x~-103, resonance gate x~-20,
  road ends at town plaza east (3.6, 0.4).
- Connected mode skips the duplicate grey Briarford + placeholder
  capsules (real town/NPCs/enemies already there), clips north/
  south blocker cliffs at the resonance gate, drops EastGateWall
  (would seal ford street), skips east dressing/cliff rows.
- Entry bend: straight road hit a cottage west of plaza, so the
  connected road bends north (z~-3.7) around it into the plaza.
- Town placements moved off the entry: broken banner (-52,0)->z-4.5,
  orchard gate z5.6->2.6, orchard fence gap x-18..-13.5, vine
  (-12,-3.5)->z-6.5. Nothing deleted.

## Proof

- Import exit 0 (`import.log`).
- Targeted PASS 3 tests / 28 asserts / 0 failing (`targeted.log`):
  standalone route anchors+walk, plus new
  `test_west_route_connected_20261229.gd` — main loads route,
  plaza alignment <0.01 m, crater x<-90, physics walk crater ->
  town plaza reached, max step <=0.45 (sidesteps around poles).
- Neighbour main integration PASS 8 / 103 (`neighbour.log`).
- Screenshots real in-engine main.tscn (Xvfb 1280x720, UI hidden):
  `west_conn_far_crater_to_town.png` (221 draws),
  `west_conn_junction_town.png` (99 draws), `capture.log`.

## Honest limits

- Player still spawns in town (story staging); crater start /
  quest wiring to route beats NOT done. Route is walkable and
  visible in main, not yet quest-gated.
- Far view: town buildings culled by visibility ranges (plaza/
  streets only); west ground slab edge + debug labels visible;
  road near-black. Merge/LOD/colour owed.
- Independent QC NOT RUN (maker proof only). Full suite, gate1a
  route, device/FPS/touch, listening, playtest, user look verdict
  NOT RUN. Chapter 1 NOT READY, strictly-final art 0.
- No push, no APK, nothing deleted.
