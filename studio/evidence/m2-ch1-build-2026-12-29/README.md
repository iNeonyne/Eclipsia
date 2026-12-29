# M2 Chapter 1 meshes build — candidate only (2026-12-29)

Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. No push/APK.
Nothing deleted; old different = variant (old GLBs + variant placements kept).

## Done
- Copied 59 M2 candidate GLBs (35 props + 24 rest, test_crate excluded)
  from `art/m2-ch1-rest24/props/` to `game/assets/models/m2_ch1/` (2.1 MB).
  Import PASS, 59 `.import` files generated.
- `game/scenes/world/briarford_models.gd`: matched placements repointed
  to M2 (banner pole, market stall, lamp post, crate/barrel, table,
  fence/gate, signpost, hay bale, cart, counter, stairs, gatehouse,
  ruin/broken wall, pillar, fallen column, rock, 4 cottage slots ->
  house/shop/barn/inn, alternate trees -> tree/oak/pine).
- `_m2_dressing()`: remaining types placed contextually (shrine, market,
  farm, ford, battlefield edges), streets kept clear. All 59 types used.
- COL conversion extended to `*_COL` / `*convcolonly` node names.
- Shared grey candidate material (mesh-only, no textures yet); flat
  white blew out in town light, grey 0.32 reads as greybox.

## Proof
- Capture PASS 1280x720: town_plaza/market/east_gate/shrine.png
  (draws 81/82/47/62, placed=174, col_converted=129, occluders=93).
- Route FAIL (gate1a-route.log, exit 1, 26 PASS lines): walk_to_boss
  breaks on dialogue at (-13.9,-7.0) shrine street, boss pocket never
  reached. Earlier runs reached boss kill PASS then wedged at ford
  pocket (24.97,3.83); crate/barrel + lamp moved off path. Tree is
  moving (parallel NPC/main lanes editing during runs), so route
  verdict is FAIL on this tree, cause not isolated to M2 placements.
  Independent QC rerun owed on settled tree.

## FAIL / NOT RUN
- Look: grey untextured candidates beside textured old variants;
  user look verdict NOT RUN. Textures/UV/LOD owed (Lane A later).
- Device/FPS/touch/listening/playtest NOT RUN.
- Region catalog (west_ch1 scatter) unchanged; Briarford town only.
