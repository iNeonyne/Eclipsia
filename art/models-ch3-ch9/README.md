# Eclipsia Ch3 West delta + Ch9 church lands (candidates, not final)

Plan: `studio/MODELS-WHOLE-GAME.md` §5 (~12 groups) + §6d (~14 groups + 3 ground), budgets §1.
**31 groups** (13 Ch3 + 18 Ch9 incl. 3 ground tiles), 49 GLBs with LOD1s. No characters/enemies/
bosses/gods/humanoid statues — the eight god shrines are empty architecture niches; Hollow Choir
arena is architecture only. Registry checked first: no Ch3/Ch9 ids existed. Reused as language/
anchors, not remade: `briar_grave_stone_p22`, West fence/banner, Ch2 bell/niche language, K-SANCT
shrine (pool rings it), `ch2_gateroad_toll_waystation` (exodus waystation is a distinct open
arcade shelter). Registry NOT edited here — integrator registers from `manifest.json`
(id, path, tris, status=candidate for every GLB incl. LOD1).

## Contract
- `ch3/<id>.glb`, `ch9/<id>.glb`; LOD1 (`<id>_LOD1.glb`, ~50% tris) for buildings/landmarks/
  arena/bridge/pool/grave/ground; small props single LOD. glTF Y-up, metres, origin ground
  centre, front −Y.
- `COL_<id>` box proxies in every GLB (multi-box: gates, bridge deck stepped, arena, tents).
  Strip/convert on Blazium import.
- State variants are separate GLBs: pool corrupted/cleansed, grave fresh/revisited,
  records annex closed/opened. Specials: pool `CRYSTAL`, bell post/church `BELL`, annex
  `DOOR_L/DOOR_R`, arena `BELL_L/C/R`.
- One shared pixel atlas `textures/ch3_ch9_atlas_512.png` (32 cells, Closest, 64px/m intent) +
  3 ground textures 256px in `textures/`. Colour law: ≤1 navy banner + small red cross per prop
  (scout tents, church, church gate, arena); purple corruption only pool/arena cracks, never
  Briarford plaza (scorched set is village-edge); white crystal only cleansed sanctuary pool.
- Rebuild: `python3 make_textures.py`; Blender headless `--python build_ch3_ch9.py`;
  sheets `--python render_sheets.py [-- ch3|ch9|all]` (Cycles CPU, iso pitch −35.264 yaw 45,
  models scale-normalised per cell, true dims/tris in labels); verify `python3 verify_glbs.py`.

## Measured (visual tris, COL excluded) — all inside caps
| id | ch | LOD0 | cap | LOD1 | dims m | note |
|---|---|---:|---:|---:|---|---|
| ch3_sanctuary_pool_corrupted | ch3 | 1632 | 2500 | 976 | 5.97×5.37×2.33 | state pair 1/2; Severance pool, not Briarford plaza |
| ch3_sanctuary_pool_cleansed | ch3 | 1608 | 2500 | 828 | 5.36×5.3×2.74 | state pair 2/2; CRYSTAL special, white crystal sanctuary only |
| ch3_veywatch_scout_tents | ch3 | 608 | 900 | — | 7.22×4.2×3.05 | 1 navy banner+red cross |
| ch3_veywatch_register_desk | ch3 | 666 | 900 | — | 3.15×1.74×2.53 | ledger prop |
| ch3_veywatch_cordon | ch3 | 546 | 900 | — | 5.99×1.39×1.28 | posts+rope; church gate reuses language Ch9 |
| ch3_veywatch_signal_brazier | ch3 | 802 | 900 | — | 3.05×2.12×2.33 |  |
| ch3_briarford_edge_field | ch3 | 908 | 1500 | — | 6.81×3.6×1.27 | climax edge set, no corruption |
| ch3_briarford_bell_post | ch3 | 786 | 1500 | — | 4.59×2.56×3.74 | BELL special; bell+fire brands |
| ch3_scorched_ground_set | ch3 | 412 | 900 | — | 5.9×3.57×1.05 | decal geometry, edge only never plaza |
| ch3_nia_grave_fresh | ch3 | 788 | 900 | 400 | 4.63×4.83×1.81 | grave state 1/2, persists to Ch9 |
| ch3_poi_broken_plough | ch3 | 486 | 600 | — | 4.21×2.13×1.1 | POI fill new prop 1/3 |
| ch3_poi_beehives | ch3 | 868 | 900 | — | 3.97×3.43×1.68 | POI fill new prop 2/3 |
| ch3_poi_boundary_cairn | ch3 | 544 | 900 | — | 2.67×3.33×2.23 | POI fill new prop 3/3 |
| ch9_nia_grave_revisited | ch9 | 888 | 900 | 444 | 4.63×4.83×1.81 | grave state 2/2 |
| ch9_briarford_return_dressing | ch9 | 1090 | 1500 | — | 6.76×3.03×1.97 | village change props, West kit reuse |
| ch9_pantheon_church | ch9 | 4158 | 8000 | 2108 | 8.45×14.49×11.66 | landmark; 8 empty niches, 1 banner, BELL special |
| ch9_chapter_house | ch9 | 1980 | 4000 | 992 | 7.52×6.72×6.1 |  |
| ch9_records_annex_closed | ch9 | 628 | 4000 | 320 | 5.2×5.87×5.16 | records state 1/2 |
| ch9_records_annex_opened | ch9 | 1068 | 4000 | 552 | 5.2×6.26×5.16 | records state 2/2; DOOR_L/R specials |
| ch9_pilgrim_hostel_a | ch9 | 1704 | 4000 | 852 | 5.72×6.41×6.1 | K-CORE re-skin A |
| ch9_pilgrim_hostel_b | ch9 | 1612 | 4000 | 836 | 5.72×6.41×6.1 | K-CORE re-skin B |
| ch9_church_cordon_gate | ch9 | 1156 | 2500 | 588 | 11.15×2.61×5.59 | reuse Veywatch cordon language; 1 banner |
| ch9_register_office_dressing | ch9 | 2240 | 2500 | — | 4.63×2.6×2.6 | interior dressing set |
| ch9_exodus_waystation | ch9 | 1320 | 3000 | 664 | 7.71×7.96×5.21 | distinct from ch2 toll waystation |
| ch9_shrine_kitchen | ch9 | 1008 | 2500 | 512 | 6.19×5.96×4.12 | empty niche over hearth |
| ch9_bridge_camp | ch9 | 826 | 1500 | — | 7.01×5.0×1.91 |  |
| ch9_exodus_bridge | ch9 | 968 | 5000 | 492 | 10.6×4.6×3.63 | walkable deck COL stepped |
| ch9_hollow_choir_arena | ch9 | 3946 | 12000 | 1976 | 13.64×13.42×4.8 | arena architecture only, boss excluded; BELL_L/C/R |
| ch9_ground_church_plaza_tile | ch9 | 24 | 300 | 12 | 4.14×4.14×0.18 | ground set 1/3 |
| ch9_ground_pilgrim_road_tile | ch9 | 24 | 300 | 12 | 4.14×4.14×0.18 | ground set 2/3 |
| ch9_ground_graveyard_tile | ch9 | 24 | 300 | 12 | 4.14×4.14×0.18 | ground set 3/3 |

## Maker verdict log (not independent QC)
- Pass 1: FAILs — inverted cones (church spire/turret roofs/pier finials/apse = mushroom discs;
  brazier bowl, bowls, hive caps), ground-tile top UV showed only a corner of the texture,
  cleansed pool read as white cake, side-window glass offset into wall, church niches hidden
  under aisle roof, arena stall canopies blended slate-on-slate, grave-revisited/beehives/cairn
  over cap, sheet framing too loose.
- Pass 2: spire/turrets/tiles/windows/niches fixed, all caps pass. Remaining FAIL: cleansed-pool
  water disc hidden under solid ring cap (cream top, crystal floating on stone).
- Pass 3: water raised above ring cap, lilies lifted; re-rendered Ch3 + combined sheet. PASS
  (maker check): pool pair, church + 8 niches, gate, arena stalls/bells, bridge, hostels,
  annex states, grave states all read at iso; no blocker.
- Limits: contact sheets scale-normalise (church/arena shrunk); no in-engine/device proof;
  COL proxies are boxes (bridge deck stepped, arena one slab — refine on import); tent flap,
  plough and scorched patches are simple reads at distance; interiors not modelled (register
  office is a dressing set).
