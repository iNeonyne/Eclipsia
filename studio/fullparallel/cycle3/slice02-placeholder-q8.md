# SLICE-02 — Placeholder inventory + Q-8 border register (2026-12-28, read-only)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Scope/method: Ch1 slice path = `scenes/main.tscn`→`scripts/main_3d.gd`
runtime composition (greybox, Briarford models, ModelStreaming,
NpcStaging, AuthoredDressing, WorldSystems, HUD/front-end/dialogue/
quest/save/audio/VFX/systems), traced by `res://` + `class_name`
closure (89 text files; Ch2/Ch3/legacy-2D refs in closure noted, not
counted as Ch1 art). Static/headless derivation only; no run, no
capture, no fixes. Gate context: Ch1 NOT READY, Gate 1A 0/2
(CURRENT/GATE-MAP/LEDGER/GATE1A-AUDIT 2026-12-28); this file is the
G9/G10 evidence artefact, it passes nothing. Playbooks 10 §3/§7
(slice = near-final every discipline; gate = counted PASS/FAIL/
NOT RUN), 27 §1/§7.3/§8/§13 (proof ladder; map-edge/streaming/
landmark checks; uncoached probe still owed).
Classes: **B** blocker (visible placeholder / gate-failing),
**C** candidate (real but not final/verdicted), **A** acceptable
(invisible, fallback-only, or technique by design).
**Count: 30 rows = 10 B / 12 C / 8 A. Strictly-final art: 0.**

## Inventory (owner + ticket each)

| # | Item (evidence) | Class | Owner → ticket |
|---|---|---|---|
| B1 | MC Elyra: capsule proto + HQ socket (`player_proto.gd:3,33-45,83-99`; `main.tscn` ElyraProto). **Blocked-on-verdict only — MC model work stopped by Neonyne, no action proposed.** Note: `assets/models/elyra/elyra_hq{,_lod1}.glb` exist on disk while CURRENT says no body integrated/verdict pending — reconcile on resume, not here. | B | Neonyne gate → PH-01 (hold) |
| B2 | Enemies: flat-colour capsules + primitive crystal spikes/eyes/HP bar (`remnant_dummy.gd:3,118-180`); 3 Ch1 spawns ford/rusher/caster + boss reconfigure (`region_authoring.gd` ENEMY_SPAWNS, `main_3d.gd:356-395`) | B | Lead B combat → PH-02 cast/enemy bodies |
| B3 | NPCs: 8 one-frame Sprite3D billboards, procedural bob, no collision/animation (`npc_staging.gd:3-12,30-42`) | B | Lead D cast → PH-03 |
| B4 | Story geography is coordinates: Millow/ford/cart staging points, Alba-door + combat-pocket fallbacks, "world lane replaces" (`main_3d.gd:69-81`); Millow repairer staged in orchard (-14,10) | B | Lead A world + writers → PH-04 |
| B5 | Only surviving greybox visual: ROUTE01 shrine ramp/cheeks/treads/landing/apron, flat colour, names dodge hide-prefixes (`greybox_briarford.gd` `_shrine_ramp`) | B | Lead A town → PH-05 |
| B6 | Flat-colour grounds: BridgeGround 1100×1100 box (`model_streaming.gd` `_bridge_ground`), per-region flat box + Label3D region sign (`region_models.gd:715-751`) | B | Lead A world → PH-06 |
| B7 | `west_ch1` streamed region: algorithmic ring town (28 catalog "placed", plaza tiles/buildings ring/scatter, `region_models.gd:86-136`) — second, unauthored Briarford-like settlement reachable west; not Ch1 authored geography | B | Lead A + coordinator → PH-07 decide keep/cut |
| B8 | Healing consumable UNDECIDED, field healing refused (`balance_tables.gd`, `recovery.gd`, LEDGER D1) | B | Neonyne/studio → PH-08 decision |
| B9 | Portraits: candidate Elyra/Nia/Maren only; Alba/remnant none, expressions missing, legacy 96px set must not mix (`data/portraits.json:4-74`) | B | Lead D UI/art → PH-09 |
| B10 | Gate interactables ≠ gate models: `veywatch.gate` (18,-14) vs post model (48,-36); `aldenmere.gate` (0,-7) vs east gate (42,2)/sealed gate (64,0) (`interactable_registry.gd:312-317`, `briarford_models.gd` `_outskirts`) | B | Lead A → PH-10 (Q-8) |
| C1 | Briarford 127 candidate GLB placements (13 buildings/18 trees/26 props/70 outskirts, loop-expanded; matches audit 127), candidate NOT final (`briarford_models.gd:1-7`) | C | Lead A → PH-11 maker-check + verdict pack |
| C2 | Authored ground: vertex-colour zones, 1.4 m cells, no texture (`briarford_models.gd` `_ground/ground_colour`) | C | Lead A → PH-12 |
| C3 | Dressing: 26 authored Ch1 + 96 scatter + 6 flat tint discs, existing GLBs only (`authored_dressing.gd`) | C | Lead A → PH-11 |
| C4 | Ch1 dialogue candidate writer text (`dialogue.gd:3-6`, data/*.json); no placeholder/lorem strings found | C | Writers → PH-13 |
| C5 | Audio candidate, 111 cues wired, listening/mix NOT RUN (`audio_wiring.gd:3-6`) | C | Lead D + Neonyne ear → PH-14 |
| C6 | HUD/front-end/service screens candidate; touch/safe-area NOT RUN (`mobile_hud.gd`, `front_end_flow.gd`, `service_screen.gd`) | C | Lead D UI → PH-15 device pack |
| C7 | Map screen data-bound stub; pause/settings skeleton (`map_objective_journal_screen.gd:4`, `pause_settings_panel.gd:3`) | C | Lead D UI → PH-16 |
| C8 | Balance/archetype numbers are proposals; 3 forms integrated vs CF-1 Dual-only unreconciled, G4 FAIL (LEDGER D2) | C | Lead B + coordinator → PH-17 |
| C9 | Shard rig: 12 white flat-colour ArrayMesh crystals, 1 MultiMesh (`shard_rig.gd:27-47,174-195`) | C | Lead B/VFX → PH-18 |
| C10 | VFX primitives: telegraph/hit-sparks/sanctuary-glow/transform (`scripts/vfx/*_3d.gd`) | C | Lead B/VFX → PH-18 |
| C11 | Ch2 content inside Ch1 slice: quest machine, 5 enemies, zones, dressing to x=226 instantiated from main (`main_3d.gd:577`, `region_authoring.gd`) — scope, not Ch1 quality | C | Coordinator → PH-19 scope ruling |
| C12 | Sky = flat background colour, one sun, no day/night/dynamic lights (roadmap only) (`main.tscn` Environment, `main_3d.gd:36`) | C | Lead A → PH-20 |
| A1 | Hidden greybox: ~275 flat primitives built, all PROTO_* replaced prefixes hidden+de-collided at runtime except B5 (`main_3d.gd:115-127,307-343`); layout/marker source only | A | Lead A → PH-21 delete-or-keep ruling at P4 |
| A2 | Marker beads/poles hidden, Marker3D anchors kept (`main_3d.gd:324-330`) | A | — none |
| A3 | `_proto_ground()` 80×80 fallback, only if greybox AND models both missing (`main_3d.gd:274-275,344-355`) | A | — none |
| A4 | Collision capsules/boxes/trimesh COL_* conversion (invisible) | A | Role 11 → G3 walk-test |
| A5 | Telegraph flat mesh = exact damage area by design (`telegraph_marker_3d.gd:3-8`); phone readability still NOT RUN | A | Lead B → PH-22 measure drawn=strike |
| A6 | Fake halo billboard, no post-glow/dynamic light by design (`fake_halo_3d.gd:3-6`) | A | — none |
| A7 | NPC shadow discs, enemy HP bar, nameplates (presentation aids) | A | — none |
| A8 | Pure contracts: ChunkStreaming/SanctuaryLedger/TraversalWater analytic fields, no visuals | A | Role 11 → PH-23 wiring (below) |

## Q-8 border register

| Border/seam | Finding (headless-derived) |
|---|---|
| Briarford ground edge | Authored ground/collision 140×110 (x±70, z±55, top y≈0) ends with no diegetic edge; step off = drop ~1.1 m to BridgeGround top y=-1.11. No invisible wall, no movement clamp in main — open, but reads as unfinished void (27 §7.3 map-edge FAIL risk, visual NOT RUN). |
| Bridge plain | One flat 1100×1100 box centred (95,0): x[-455,645], z[-550,550]. Beyond it: no ground/collision at all. All inter-region travel crosses this placeholder (B6). |
| Region streaming | 9 regions, 190 m compass (`model_streaming.gd:12-21`); load ≤155 m, unload >225 m (70 m hysteresis), 0.25 s tick, 6 builds/frame, threaded load. At Briarford origin nearest centre is 190 m → **no region resident**; Briarford itself is always-resident, never streamed. `west_ch1` loads at x≤-35 (axis), `ch2` at x≥35; centres 380 m apart > 2×155, so adjacent regions never co-resident; band x(-35,35) has neither. Unload west at x>35. |
| Region seams | Region ground 164×164: west_ch1 x[-272,-108], ch2 x[108,272] → **38 m bridge-only gap** each side of Briarford ground edge; same pattern N/S/diagonals. Pop-in risk: load trigger (155 m from centre) fires ~73 m before region ground edge; build budget spreads instancing — hitch/pop NOT RUN on device. |
| Chunk contract | `ChunkStreaming.default_west` bounds Rect2(-32,-28,72,56) ≠ actual 140×110 town; radii load 96/unload 160/active 80. Plans emitted only: main stores `last_chunk_plan`, StreamingCoordinator never wired/opted-in (`main_3d.gd:1016`) — decision contract, not executor. ModelStreaming is the real executor; two systems, one dormant. |
| Merge/LOD seams | Static-merge cells 40 m repeated / 20 m unique, offset half-cell; LOD visibility bands camera-distance, fade off (`briarford_models.gd:14-27`). Culling seams only; every-prop/camera seam matrix NOT RUN (G3). |
| Diegetic gates | Veywatch/Aldenmere sealed-by-story interactables misplaced vs models (B10); orchard fence+gate (-13.5,5.6) and ford water (depth>0.50 blocks by contour slide, `traversal_water.gd`) are the only correctly-placed soft borders found. Sanctuary ID drift (D4) unresolved. |
| Enemy borders | Aggro 11-16 m / leash 18-24 m per spawn; arena clamp cleared for authored spawns. No region-boundary enemy behaviour defined. |

### Heatmap / cadence (derivable proxy, not a census)
205 literal `Vector3` positions in Ch1 bounds across 6 placement
files (loop-expanded placements are denser; sizes/offsets included,
so treat as density proxy). 20 m cells: centre cell (0,0)=77,
(-20,0)=26, (-20,-20)=21, (0,-20)=17, (20,0)=13; outskirts cells
mostly 1-7, far E/N/S =1. Density is plaza-concentrated, thinning
to single landmarks at gates/battlefield — cadence depends on
landmark legibility, unproven marker-off.
POI nearest-neighbour (straight-line @5.2 m/s): plaza↔Alba 7.0 m/
1.4 s, ford trader↔combat pocket 8.9/1.7, shrine↔rusher 15.0/2.9,
orchard↔plaza 17.2/3.3, spawn↔orchard 21.6/4.2, east↔sealed gate
22.1/4.2. All ≪ G2 p90 ≤45 s **if** routes are direct and legible;
route/marker-off/fresh-player proof NOT RUN (27 §8), so G2/G10
stay NOT RUN.

## Next tickets ranked
1. PH-07+PH-10+PH-06 (Lead A): rule on west_ch1 duplicate region,
   fix gate positions, replace bridge/region flat grounds — Q-8
   cannot pass while borders are placeholder void.
2. PH-02+PH-03 (Leads B/D): enemy + NPC bodies (B2/B3 are the
   largest visible placeholders after B1-hold).
3. PH-04 (Lead A/writers): real Millow/ford/cart geography.
4. PH-08 (Neonyne/studio): consumable decision (D1, blocks G1).
5. PH-23 (role 11/integrator): wire or retire ChunkStreaming
   contract; correct chunk bounds to 140×110.
6. PH-22+PH-15 (Lead B/D, role 11): telegraph measurement +
   touch/device pack. Then PLAY-01 uncoached probe (G9 diary).
B1/PH-01 stays held on Neonyne verdict; no MC work proposed.
